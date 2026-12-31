#!/usr/bin/env python3

import re
import subprocess
from collections import defaultdict
from pathlib import Path

from cmake_targets import is_cmake_unity_source

LINE_MARKER = re.compile(r'^#\s+(\d+)\s+"((?:\\.|[^"\\])*)"')
SCOPE_NODES = {"namespace_definition", "class_specifier", "struct_specifier", "union_specifier"}
DECLARATOR_NODES = {
    "function_declarator",
    "pointer_declarator",
    "reference_declarator",
    "parenthesized_declarator",
    "array_declarator",
}


class SourceMap:
    def __init__(self, text, default_file):
        self.default_file = default_file
        self.rows = []
        current_file = default_file
        next_line = 1
        for line in text.splitlines():
            match = LINE_MARKER.match(line)
            if match:
                self.rows.append((current_file, next_line))
                current_file = match.group(2).replace('\\"', '"').replace("\\\\", "\\")
                next_line = int(match.group(1))
            else:
                self.rows.append((current_file, next_line))
                next_line += 1

    def location(self, row, directory):
        if self.rows:
            index = min(row, len(self.rows) - 1)
            file, line = self.rows[index]
            if index != row:
                line += row - index
        else:
            file, line = self.default_file, row + 1
        path = Path(file)
        if not path.is_absolute():
            path = directory / path
        return path, line


def text(node):
    return node.text.decode("utf-8", errors="replace")


def declarator_name(node):
    if node is None:
        return None
    if node.type in {"identifier", "field_identifier", "destructor_name", "operator_name"}:
        return text(node)
    if node.type == "qualified_identifier":
        return text(node)
    if node.type == "template_function":
        name = node.child_by_field_name("name")
        return declarator_name(name) if name else None
    if node.type in DECLARATOR_NODES:
        declarator = node.child_by_field_name("declarator")
        return declarator_name(declarator) if declarator else None
    for child in node.children:
        if child.type in DECLARATOR_NODES or child.type == "template_function":
            name = declarator_name(child)
            if name:
                return name
    return None


def function_name(node):
    return declarator_name(node.child_by_field_name("declarator"))


def scope_name(node):
    name = node.child_by_field_name("name")
    return text(name) if name else None


def call_name(node):
    function = node.child_by_field_name("function")
    if function is None:
        return None
    if function.type in {"identifier", "qualified_identifier"}:
        return text(function)
    if function.type == "field_expression":
        field = function.child_by_field_name("field")
        return text(field) if field else None
    if function.type == "template_function":
        name = function.child_by_field_name("name")
        return declarator_name(name) if name else None
    return None


def qualify(scope, name):
    if "::" in name:
        return name
    return "::".join([*scope, name]) if scope else name


def call_candidates(name, scope):
    last = name.split("::")[-1]
    candidates = []
    if "::" in name:
        candidates.append(name)
    if scope:
        candidates.append("::".join([*scope, last]))
    candidates.append(last)
    return list(dict.fromkeys(candidates))


def validate_arguments(arguments):
    for index, argument in enumerate(arguments):
        if argument.startswith("-fplugin") or argument in {"-B", "-wrapper"}:
            raise ValueError(f"unsafe compiler argument: {argument}")
        if argument == "-Xclang" and index + 1 < len(arguments) and arguments[index + 1] == "load":
            raise ValueError("unsafe clang plugin argument")


def preprocess(source, directory, arguments, compiler):
    validate_arguments(arguments)
    result = subprocess.run(
        [compiler, "-E", *arguments, str(source)],
        cwd=directory,
        capture_output=True,
        timeout=180,
        check=False,
    )
    if result.returncode:
        diagnostic = result.stderr.decode("utf-8", errors="replace")[-2000:]
        raise ValueError(f"cannot preprocess {source}: {diagnostic}")
    return result.stdout.decode("utf-8", errors="replace")


def extract(root, source, directory, scope_files, preprocessed, build_root=None):
    if source.suffix == ".c":
        import tree_sitter_c
        language = tree_sitter_c.language()
    else:
        import tree_sitter_cpp
        language = tree_sitter_cpp.language()
    from tree_sitter import Language, Parser
    from analyze_files import relative_path

    parser = Parser(Language(language))
    tree = parser.parse(preprocessed.encode())
    source_map = SourceMap(preprocessed, source)

    def in_scope(location):
        if location is None:
            return True
        path = Path(location)
        if not path.is_absolute():
            path = directory / path
        if is_cmake_unity_source(path, build_root):
            return True
        relative = relative_path(root, path)
        if scope_files is None:
            return relative is not None
        return relative in scope_files

    functions = {}
    raw_calls = []
    stack = [(tree.root_node, [], None)]
    while stack:
        node, scope, current = stack.pop()
        child_scope = scope
        if node.type in SCOPE_NODES:
            name = scope_name(node)
            if name:
                child_scope = [*scope, name]
        child_current = current
        if node.type == "function_definition":
            name = function_name(node)
            if name:
                full_name = qualify(child_scope, name)
                location, _ = source_map.location(node.start_point.row, directory)
                if in_scope(location):
                    functions[full_name] = full_name
                    child_current = full_name
                else:
                    child_current = None
        if node.type == "call_expression" and child_current:
            name = call_name(node)
            location, _ = source_map.location(node.start_point.row, directory)
            if name and in_scope(location):
                raw_calls.append((child_current, call_candidates(name, child_scope), "::" not in name))
        stack.extend(
            (child, child_scope, child_current)
            for child in reversed(node.children)
        )
    return functions, raw_calls


def parse_translation_unit(job):
    if len(job) == 6:
        root, source, directory, arguments, scope_files, compiler = job
        build_root = None
    else:
        root, source, directory, arguments, scope_files, compiler, build_root = job
    root = Path(root)
    source = Path(source)
    directory = Path(directory)
    preprocessed = preprocess(source, directory, arguments, compiler)
    return extract(root, source, directory, scope_files, preprocessed, build_root)


def resolve_calls(functions, raw_calls):
    functions_by_last = defaultdict(list)
    for name in functions:
        functions_by_last[name.split("::")[-1]].append(name)
    calls = set()
    for caller, candidates, unqualified in raw_calls:
        if caller not in functions:
            continue
        resolved = None
        for candidate in candidates:
            if candidate in functions:
                resolved = candidate
                break
        if resolved is None and unqualified:
            for candidate in candidates:
                if "::" in candidate:
                    continue
                matches = functions_by_last.get(candidate, [])
                if len(matches) == 1:
                    resolved = matches[0]
                    break
        if resolved is not None:
            calls.add((caller, resolved))
    return calls
