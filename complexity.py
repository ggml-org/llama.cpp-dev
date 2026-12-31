#!/usr/bin/env python3

import argparse
import csv
import io
import json
import shlex
import shutil
import subprocess
import sys
import tarfile
import tempfile
from concurrent.futures import ProcessPoolExecutor, wait
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

SOURCE_SUFFIXES = {".c", ".cc", ".cpp", ".cxx", ".C"}
CSV_VERSION = "2"
CSV_FIELDS = (
    "schema_version",
    "commit",
    "timestamp",
    "file_nodes",
    "call_nodes",
    "file_cyclomatic_complexity",
    "function_cyclomatic_complexity",
    "file_complexity_per_node",
    "function_complexity_per_node",
    "backend",
)
CSV_COLUMNS = {field: index + 1 for index, field in enumerate(CSV_FIELDS)}


@dataclass(frozen=True)
class Target:
    name: str
    slug: str
    dirs: tuple
    source_dir: str
    output_markers: tuple
    cmake_flags: tuple = ()
    recursive: bool = True
    scope_key_dirs: tuple = ()
    include_dirs: tuple = ()
    call_source_dirs: tuple = ()
    source_files: tuple = ()

    @property
    def output_prefix(self):
        return "complexity" if self.slug == "libllama" else f"complexity-{self.slug}"

TARGET_LIST = (
    Target(
        "libllama",
        "libllama",
        ("include", "src"),
        "src",
        ("llama.dir",),
        scope_key_dirs=("src", "include"),
        include_dirs=("include", "src", "ggml/include", "ggml/src"),
        call_source_dirs=("src",),
    ),
    Target(
        "libggml-base",
        "ggml-base",
        ("ggml/include", "ggml/src"),
        "ggml/src",
        ("ggml-base.dir",),
        ("-DCMAKE_UNITY_BUILD=OFF",),
        recursive=False,
        include_dirs=("include", "ggml/include", "ggml/src"),
        call_source_dirs=("ggml/src",),
        source_files=(
            "ggml/src/ggml.c",
            "ggml/src/ggml.cpp",
            "ggml/src/ggml-alloc.c",
            "ggml/src/ggml-backend.cpp",
            "ggml/src/ggml-backend-meta.cpp",
            "ggml/src/ggml-opt.cpp",
            "ggml/src/ggml-threading.cpp",
            "ggml/src/ggml-quants.c",
            "ggml/src/gguf.cpp",
        ),
    ),
    Target(
        "libcommon",
        "common",
        ("common",),
        "common",
        ("llama-common.dir",),
        (
            "-DLLAMA_BUILD_COMMON=ON",
            "-DLLAMA_BUILD_TOOLS=OFF",
            "-DLLAMA_BUILD_SERVER=OFF",
            "-DCMAKE_UNITY_BUILD=OFF",
        ),
        include_dirs=("include", "common", "src", "ggml/include", "ggml/src"),
        call_source_dirs=("common",),
    ),
    Target(
        "tools/server",
        "server",
        ("tools/server",),
        "tools/server",
        ("server-context.dir", "llama-server-impl.dir", "llama-server.dir"),
        (
            "-DLLAMA_BUILD_COMMON=ON",
            "-DLLAMA_BUILD_TOOLS=ON",
            "-DLLAMA_BUILD_SERVER=ON",
            "-DLLAMA_BUILD_UI=ON",
            "-DLLAMA_USE_PREBUILT_UI=OFF",
            "-DCMAKE_UNITY_BUILD=OFF",
        ),
        include_dirs=("include", "common", "tools", "tools/server", "tools/mtmd", "src", "ggml/include", "ggml/src"),
        call_source_dirs=("tools/server",),
    ),
)
TARGETS = {target.name: target for target in TARGET_LIST}
TARGET_SCOPES = {
    "libllama": "`include/` and `src/`, covering the `llama` library target",
    "libggml-base": "`ggml/include/` and `ggml/src/`, covering the `ggml-base` library target",
    "libcommon": "`common/`, covering the `llama-common` library target",
    "tools/server": "`tools/server/`, covering `server-context`, `llama-server-impl`, and `llama-server`",
}


CMAKE_FLAGS = (
    "-DGGML_CCACHE=OFF",
    "-DGGML_METAL=OFF",
    "-DGGML_NATIVE=OFF",
    "-DGGML_BUILD_TESTS=OFF",
    "-DLLAMA_BUILD_TESTS=OFF",
    "-DLLAMA_BUILD_TOOLS=OFF",
    "-DLLAMA_BUILD_EXAMPLES=OFF",
    "-DLLAMA_BUILD_COMMON=OFF",
    "-DLLAMA_BUILD_SERVER=OFF",
    "-DLLAMA_BUILD_APP=OFF",
    "-DLLAMA_BUILD_UI=OFF",
    "-DCMAKE_DISABLE_PRECOMPILE_HEADERS=ON",
    "-DCMAKE_EXPORT_COMPILE_COMMANDS=ON",
    "-DCMAKE_UNITY_BUILD=ON",
    "-DCMAKE_UNITY_BUILD_BATCH_SIZE=2",
)

analyze_files = None
analyze_calls = None


def load_analyzers(code_stats):
    global analyze_files, analyze_calls
    if analyze_files is not None:
        return
    sys.path.insert(0, str(Path(code_stats) / "scripts" / "code-stats"))
    import analyze_files as files_module
    import analyze_calls as calls_module
    analyze_files = files_module
    analyze_calls = calls_module


def git(repo, arguments):
    return subprocess.run(
        ["git", *arguments],
        cwd=repo,
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()


def resolve_commit(repo, revision):
    return git(repo, ["rev-parse", "--verify", f"{revision}^{{commit}}"])


def commit_info(repo, commit):
    fields = git(repo, ["show", "-s", "--format=%H%x09%ct%x09%s", commit]).split("\t", 2)
    return {"commit": fields[0], "timestamp": fields[1], "subject": fields[2]}


def extract_commit(repo, commit, destination):
    destination.mkdir(parents=True)
    archive = subprocess.run(
        ["git", "archive", commit],
        cwd=repo,
        check=True,
        capture_output=True,
    ).stdout
    with tarfile.open(fileobj=io.BytesIO(archive)) as bundle:
        bundle.extractall(destination, filter="data")


def source_path(entry):
    path = Path(entry["file"])
    if not path.is_absolute():
        path = Path(entry["directory"]) / path
    return path.resolve()


def entry_output(entry):
    if entry.get("output"):
        return entry["output"]
    return " ".join(entry.get("arguments") or shlex.split(entry["command"]))


def is_within(path, directory):
    try:
        path.resolve().relative_to(directory.resolve())
        return True
    except ValueError:
        return False


def configure_compile_commands(root, build, flags=CMAKE_FLAGS):
    command = ["cmake", "-S", str(root), "-B", str(build), *flags]
    result = subprocess.run(
        command,
        check=False,
        capture_output=True,
        text=True,
    )
    if result.returncode:
        output = (result.stdout + result.stderr)[-5000:]
        raise RuntimeError(f"cmake failed for {root}:\n{output}")
    database = build / "compile_commands.json"
    if not database.is_file():
        raise RuntimeError(f"cmake did not generate {database}")
    return json.loads(database.read_text())


def generate_ui_headers(root, build):
    script = root / "scripts" / "ui-assets.cmake"
    template = root / "ui" / "apps" / "chat" / "ui.h.in"
    destination = build / "ui" / "apps" / "chat"
    destination.mkdir(parents=True, exist_ok=True)
    if not script.is_file() or not template.is_file():
        (destination / "ui.h").write_text(
            "#pragma once\n"
            "#include <array>\n"
            "#include <cstddef>\n"
            "#include <string>\n"
            "struct llama_ui_asset {\n"
            "    std::string name;\n"
            "    const unsigned char *data;\n"
            "    std::size_t size;\n"
            "    std::string etag;\n"
            "    std::string type;\n"
            "};\n"
            "const llama_ui_asset *llama_ui_find_asset(const std::string &name);\n"
            "bool llama_ui_use_gzip();\n"
            "const std::array<llama_ui_asset, 0> &llama_ui_get_assets();\n"
        )
        return
    result = subprocess.run(
        [
            "cmake",
            f"-DUI_SOURCE_DIR={root / 'ui' / 'apps' / 'chat'}",
            f"-DUI_BINARY_DIR={destination}",
            f"-DLLAMA_SOURCE_DIR={root}",
            "-DHF_ENABLED=OFF",
            "-DBUILD_UI=OFF",
            "-DLLAMA_UI_GZIP=OFF",
            "-P",
            str(script),
        ],
        check=False,
        capture_output=True,
        text=True,
    )
    if result.returncode:
        raise RuntimeError(f"UI header generation failed for {root}:\n{result.stdout + result.stderr}")


def rewrite_arguments(arguments, template, source, root, scope, directories):
    template_source = source_path(template)
    raw_template_source = template["file"]
    directory = Path(template["directory"])
    replacements = tuple((str(root / directory), str(scope / directory)) for directory in directories)
    rewritten = []
    for argument in arguments:
        if argument in {str(template_source), raw_template_source}:
            rewritten.append(str(source))
            continue
        candidate = Path(argument)
        if not candidate.is_absolute():
            candidate = directory / candidate
        if candidate.resolve() == template_source:
            rewritten.append(str(source))
            continue
        for original, replacement in replacements:
            argument = argument.replace(original, replacement)
        rewritten.append(argument)
    return rewritten


def make_target_compile_commands(entries, root, scope, database, target):
    templates = [
        entry
        for entry in entries
        if is_within(source_path(entry), root / target.source_dir)
        and source_path(entry).suffix in SOURCE_SUFFIXES
        and any(marker in entry_output(entry) for marker in target.output_markers)
    ]
    if not templates:
        raise RuntimeError(f"no original {target.name} compile commands found in {database}")
    scoped_entries = []
    for template in templates:
        original = source_path(template)
        relative = original.relative_to(root / target.source_dir)
        source = scope / target.source_dir / relative
        if not source.is_file():
            raise RuntimeError(f"missing scoped source {source}")
        arguments = template.get("arguments") or shlex.split(template["command"])
        scoped_entries.append({
            "directory": template["directory"],
            "file": str(source),
            "arguments": rewrite_arguments(
                arguments,
                template,
                source,
                root,
                scope,
                target.dirs if target.recursive else target.dirs[:1],
            ),
        })
    database.write_text(json.dumps(scoped_entries, indent=2) + "\n")


def make_scoped_compile_commands(entries, root, scope, database, target):
    if target.slug != "libllama":
        make_target_compile_commands(entries, root, scope, database, target)
        return
    templates = [
        entry
        for entry in entries
        if is_within(source_path(entry), root / target.source_dir)
        and source_path(entry).suffix in SOURCE_SUFFIXES
    ]
    unity_templates = [
        entry
        for entry in entries
        if any(marker in str(source_path(entry)) for marker in target.output_markers)
        and "/Unity/" in str(source_path(entry))
    ]
    if not templates and not unity_templates:
        raise RuntimeError(f"no original {target.name} compile commands found in {database}")
    by_suffix = {}
    for entry in templates:
        by_suffix.setdefault(source_path(entry).suffix, entry)
    unity_sources = set()
    scoped_unity_entries = []
    unity_scope = scope / target.source_dir / ".complexity-unity"

    def add_unity_entry(template, scoped_unity):
        arguments = template.get("arguments") or shlex.split(template["command"])
        scoped_unity_entries.append({
            "directory": template["directory"],
            "file": str(scoped_unity),
            "arguments": rewrite_arguments(arguments, template, scoped_unity, root, scope, target.dirs),
        })

    if unity_templates:
        unity_scope.mkdir()
        for template in unity_templates:
            unity = source_path(template)
            original_text = unity.read_text()
            for line in original_text.splitlines():
                if not line.lstrip().startswith('#include "'):
                    continue
                included = Path(line.split('"', 2)[1])
                if not included.is_absolute():
                    included = unity.parent / included
                unity_sources.add(included.resolve())
            text = original_text
            for original, replacement in (
                (str(root / directory), str(scope / directory)) for directory in target.dirs
            ):
                text = text.replace(original, replacement)
            scoped_unity = unity_scope / unity.name
            scoped_unity.write_text(text)
            add_unity_entry(template, scoped_unity)
    scoped_entries = []
    for source in sorted((scope / target.source_dir).rglob("*")):
        if not source.is_file() or source.suffix not in SOURCE_SUFFIXES:
            continue
        if unity_scope in source.parents:
            continue
        original = root / source.relative_to(scope)
        if original.resolve() in unity_sources:
            continue
        template = by_suffix.get(source.suffix, (templates or unity_templates)[0])
        arguments = template.get("arguments") or shlex.split(template["command"])
        scoped_entries.append({
            "directory": template["directory"],
            "file": str(source),
            "arguments": rewrite_arguments(arguments, template, source, root, scope, target.dirs),
        })
    scoped_entries.extend(scoped_unity_entries)
    if not scoped_entries:
        raise RuntimeError(f"no {target.name} sources found in {scope / target.source_dir}")
    database.write_text(json.dumps(scoped_entries, indent=2) + "\n")


def framework_arguments(arguments):
    result = []
    index = 0
    while index < len(arguments):
        if (
            arguments[index] == "-isystem"
            and index + 1 < len(arguments)
            and Path(arguments[index + 1]).name in {"Frameworks", "SubFrameworks"}
        ):
            result.extend(("-iframework", arguments[index + 1]))
            index += 2
        else:
            result.append(arguments[index])
            index += 1
    return result


def prepare_call_entries(root, compile_commands, use_frameworks=False):
    root = root.resolve()
    entries = json.loads(compile_commands.read_text())
    prepared = []
    system_cache = {}
    for entry in entries:
        directory = Path(entry["directory"])
        source = Path(entry["file"])
        if not source.is_absolute():
            source = directory / source
        if analyze_files.relative_path(root, source) is None:
            continue
        compiler, _ = analyze_calls.command_parts(entry)
        cache_key = (compiler, source.suffix)
        if cache_key not in system_cache:
            system_arguments = analyze_calls.system_arguments(compiler, source, ())
            system_cache[cache_key] = framework_arguments(system_arguments) if use_frameworks else system_arguments
        preprocess_arguments = analyze_calls.clean_arguments(entry, source) + system_cache[cache_key]
        arguments = [*preprocess_arguments, f"-working-directory={directory}"]
        prepared.append((source, directory, arguments, preprocess_arguments, compiler))
    return prepared


def parse_translation_unit_worker(job):
    code_stats, libclang, root, source, directory, arguments, scope_files = job
    load_analyzers(code_stats)
    root = Path(root).resolve()
    source = Path(source)
    directory = Path(directory)
    cindex = analyze_calls.load_clang(libclang)
    try:
        index = cindex.Index.create()
        translation_unit = index.parse(
            str(source),
            args=arguments,
            options=0,
        )
    except cindex.LibclangError as error:
        raise ValueError(f"cannot parse {source}: {error}") from error
    errors = [
        diagnostic
        for diagnostic in translation_unit.diagnostics
        if diagnostic.severity >= cindex.Diagnostic.Error
    ]
    if errors:
        raise ValueError(f"cannot parse {source}: {errors[0].spelling}")
    functions = {}
    calls = set()
    stack = [(translation_unit.cursor, None)]
    while stack:
        cursor, current = stack.pop()
        location = cursor.location.file
        location_path = Path(location.name) if location else None
        if location_path and not location_path.is_absolute():
            location_path = directory / location_path
        relative = analyze_files.relative_path(root, location_path) if location_path else None
        if scope_files is None:
            in_scope = location_path is None or relative is not None
        else:
            in_scope = location_path is None or relative in scope_files
        if in_scope:
            if cursor.kind.name in analyze_calls.FUNCTION_KINDS and cursor.is_definition():
                usr = cursor.get_usr()
                functions[usr] = analyze_calls.qualified_name(cursor)
                current = usr
            if current and cursor.kind.name in analyze_calls.CALL_KINDS:
                callee = analyze_calls.referenced_callee(cursor)
                if callee is not None:
                    calls.add((current, callee.get_usr()))
            stack.extend((child, current) for child in cursor.get_children())
    return functions, calls


def parse_tree_sitter_worker(job):
    from tree_sitter_analysis import parse_translation_unit, resolve_calls

    functions, raw_calls = parse_translation_unit(job)
    return functions, resolve_calls(functions, raw_calls)


def parse_worker(prepared):
    return parse_tree_sitter_worker if prepared["backend"] == "tree-sitter" else parse_translation_unit_worker


def merge_call_snapshot(root, results, backend):
    functions = {}
    calls = set()
    for local_functions, local_calls in results:
        functions.update(local_functions)
        calls.update(local_calls)
    calls = {
        (caller, callee)
        for caller, callee in calls
        if caller in functions and callee in functions
    }
    return {
        "version": 1,
        "kind": "calls",
        "root": str(root),
        "scope": {"mode": f"{backend}-direct-calls"},
        "graph": {
            "nodes": [
                {"id": usr, "name": name}
                for usr, name in sorted(functions.items())
            ],
            "edges": [list(edge) for edge in sorted(calls)],
        },
    }


def copy_target_scope(root, scope, target):
    scope.mkdir()
    for directory in target.dirs:
        source = root / directory
        if not source.is_dir():
            raise RuntimeError(f"missing target directory {source}")
        destination = scope / directory
        if target.recursive:
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copytree(source, destination)
        else:
            destination.mkdir(parents=True, exist_ok=True)
            for path in source.iterdir():
                if path.is_file():
                    shutil.copy2(path, destination / path.name)


def generate_version_headers(root):
    templates = (
        (root / "src" / "llama-version.h.in", root / "src" / "llama-version.h"),
        (root / "ggml" / "src" / "ggml-version.h.in", root / "ggml" / "src" / "ggml-version.h"),
    )
    for template, output in templates:
        if not template.is_file() or output.exists():
            continue
        text = template.read_text()
        for key in ("LLAMA_VERSION", "LLAMA_BUILD_COMMIT", "GGML_VERSION", "GGML_BUILD_COMMIT"):
            text = text.replace(f"@{key}@", "unknown")
        for key in ("GGML_VERSION_MAJOR", "GGML_VERSION_MINOR", "GGML_VERSION_PATCH"):
            text = text.replace(f"@{key}@", "0")
        output.write_text(text)


def generic_compile_commands(root, target, build):
    entries = []
    include_dirs = [root, root / "vendor"]
    include_dirs.extend(root / directory for directory in (target.include_dirs or target.dirs))
    include_dirs.append(root / target.source_dir)
    if target.slug == "server":
        include_dirs.append(build / "ui" / "apps" / "chat")
    include_dirs = list(dict.fromkeys(path.resolve() for path in include_dirs if path.is_dir()))
    for source_dir in target.call_source_dirs or target.dirs:
        for source in sorted((root / source_dir).rglob("*")):
            if not source.is_file() or source.suffix not in SOURCE_SUFFIXES:
                continue
            relative = source.relative_to(root).as_posix()
            if target.source_files and relative not in target.source_files:
                continue
            compiler = "cc" if source.suffix == ".c" else "c++"
            standard = "c17" if source.suffix == ".c" else "c++17"
            arguments = [compiler, f"-std={standard}"]
            arguments.extend(f"-I{directory}" for directory in include_dirs)
            arguments.extend(("-c", relative, "-o", str(build / "objects" / Path(relative).with_suffix(".o"))))
            entries.append({
                "directory": str(root),
                "file": relative,
                "command": shlex.join(arguments),
            })
    if not entries:
        raise RuntimeError(f"no generic {target.name} compile commands found")
    return entries


def prepare_tree_sitter_commit(repo, commit, work_root, code_stats, target):
    load_analyzers(code_stats)
    commit_root = (work_root / target.slug / commit).resolve()
    root = commit_root / "source"
    scope = commit_root / "scope"
    build = commit_root / "build"
    extract_commit(repo, commit, root)
    copy_target_scope(root, scope, target)
    generate_version_headers(root)
    if target.slug == "server":
        generate_ui_headers(root, build)
    entries = generic_compile_commands(root, target, build)
    if target.slug != "libllama":
        target_sources = {entry["file"] for entry in entries}
        for source in (scope / target.source_dir).rglob("*"):
            if (
                source.is_file()
                and source.suffix in SOURCE_SUFFIXES
                and source.relative_to(scope).as_posix() not in target_sources
            ):
                source.unlink()
    file_snapshot = analyze_files.create_file_snapshot(scope, include_dirs=target.dirs)
    file_metrics = analyze_files.graph_metrics(file_snapshot["graph"])
    scoped_database = commit_root / "compile-commands.json"
    scoped_database.write_text(json.dumps(entries, indent=2) + "\n")
    return {
        "root": root,
        "scope_files": set(file_snapshot["graph"]["nodes"]),
        "backend": "tree-sitter",
        "file_metrics": file_metrics,
        "entries": prepare_call_entries(root, scoped_database, target.slug != "libllama"),
        "info": commit_info(repo, commit),
    }


def prepare_commit(repo, commit, work_root, code_stats, target, backend):
    if backend == "tree-sitter" and target.slug != "libllama":
        return prepare_tree_sitter_commit(repo, commit, work_root, code_stats, target)
    load_analyzers(code_stats)
    commit_root = (work_root / target.slug / commit).resolve()
    root = commit_root / "source"
    scope = commit_root / "scope"
    build = commit_root / "build"
    extract_commit(repo, commit, root)
    copy_target_scope(root, scope, target)
    if not (scope / target.source_dir).is_dir():
        raise RuntimeError(f"{commit} has no {target.source_dir} directory")
    if target.slug == "libllama":
        cmake_lists = root / "src" / "CMakeLists.txt"
        with cmake_lists.open("a") as handle:
            handle.write(
                "\nfile(GLOB LLAMA_COMPLEXITY_NON_MODEL_SOURCES \"*.cpp\")\n"
                "set_source_files_properties(${LLAMA_COMPLEXITY_NON_MODEL_SOURCES} "
                "PROPERTIES SKIP_UNITY_BUILD_INCLUSION ON)\n"
            )
    entries = configure_compile_commands(root, build, CMAKE_FLAGS + target.cmake_flags)
    if target.slug != "libllama":
        target_sources = {
            source_path(entry).relative_to(root).as_posix()
            for entry in entries
            if is_within(source_path(entry), root / target.source_dir)
            and source_path(entry).suffix in SOURCE_SUFFIXES
            and any(marker in entry_output(entry) for marker in target.output_markers)
        }
        for source in (scope / target.source_dir).rglob("*"):
            if (
                source.is_file()
                and source.suffix in SOURCE_SUFFIXES
                and source.relative_to(scope).as_posix() not in target_sources
            ):
                source.unlink()
    file_snapshot = analyze_files.create_file_snapshot(
        scope,
        include_dirs=target.dirs,
    )
    file_metrics = analyze_files.graph_metrics(file_snapshot["graph"])
    if target.slug == "server":
        generate_ui_headers(root, build)
    scoped_database = commit_root / "compile-commands.json"
    if target.slug == "libllama":
        make_scoped_compile_commands(entries, root, scope, scoped_database, target)
        call_root = scope
        scope_files = None
    else:
        make_target_compile_commands(entries, root, root, scoped_database, target)
        call_root = root
        scope_files = set(file_snapshot["graph"]["nodes"])
    return {
        "root": call_root,
        "scope_files": scope_files,
        "backend": backend,
        "file_metrics": file_metrics,
        "entries": prepare_call_entries(call_root, scoped_database, target.slug != "libllama"),
        "info": commit_info(repo, commit),
    }


def finalize_commit(prepared, results):
    call_snapshot = merge_call_snapshot(prepared["root"], results, prepared["backend"])
    call_metrics = analyze_files.graph_metrics(call_snapshot["graph"])
    info = prepared["info"]
    file_nodes = prepared["file_metrics"]["nodes"]
    call_nodes = call_metrics["nodes"]
    file_complexity = prepared["file_metrics"]["cyclomatic_complexity"]
    call_complexity = call_metrics["cyclomatic_complexity"]
    return {
        "schema_version": CSV_VERSION,
        "commit": info["commit"],
        "timestamp": info["timestamp"],
        "file_nodes": file_nodes,
        "call_nodes": call_nodes,
        "file_cyclomatic_complexity": file_complexity,
        "function_cyclomatic_complexity": call_complexity,
        "file_complexity_per_node": file_complexity / file_nodes if file_nodes else "",
        "function_complexity_per_node": call_complexity / call_nodes if call_nodes else "",
        "backend": prepared["backend"],
    }


def parse_job(code_stats, libclang, prepared, item):
    source, directory, arguments, preprocess_arguments, compiler = item
    if prepared["backend"] == "tree-sitter":
        return (
            str(prepared["root"]),
            str(source),
            str(directory),
            preprocess_arguments,
            prepared.get("scope_files"),
            compiler,
        )
    return (
        str(code_stats),
        libclang,
        str(prepared["root"]),
        str(source),
        str(directory),
        arguments,
        prepared.get("scope_files"),
    )


def read_backfill_commits(path):
    with path.open(newline="") as handle:
        return [row["commit"] for row in csv.DictReader(handle) if row.get("commit")]


def read_existing_rows(path, repo, backend=None):
    if not path.is_file():
        return {}
    rows = {}
    with path.open(newline="") as handle:
        for row in csv.DictReader(handle):
            if row.get("schema_version") != CSV_VERSION:
                continue
            if backend is not None and row.get("backend") != backend:
                continue
            if any(field not in row for field in CSV_FIELDS):
                continue
            try:
                commit = resolve_commit(repo, row["commit"])
            except (KeyError, subprocess.CalledProcessError):
                continue
            rows[commit] = row
    return rows


def write_csv(path, rows):
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=CSV_FIELDS, extrasaction="ignore", lineterminator="\n")
        writer.writeheader()
        for row in sorted(rows, key=lambda item: int(item["timestamp"])):
            writer.writerow(row)


def generate_plot(csv_path, plot_paths, target):
    for plot_path in plot_paths.values():
        plot_path.unlink(missing_ok=True)
    if not shutil.which("gnuplot"):
        return False
    generated = True
    for key, title, field, label, ylabel in (
        ("file", "file-include", "file_cyclomatic_complexity", "file includes", "Complexity"),
        ("function", "direct-call", "function_cyclomatic_complexity", "direct calls", "Complexity"),
        ("file_normalized", "file-include C(files)/N", "file_complexity_per_node", "C(files)/N", "Complexity / node"),
        ("function_normalized", "direct-call C(calls)/N", "function_complexity_per_node", "C(calls)/N", "Complexity / node"),
    ):
        plot_path = plot_paths[key]
        column = CSV_COLUMNS[field]
        timestamp = CSV_COLUMNS["timestamp"]
        script = f"""set terminal png size 1000,500 enhanced
set output '{plot_path}'
set title '{target.name} {title} cyclomatic complexity'
set ylabel '{ylabel}'
set xlabel 'Commit date'
set grid
set key outside right
set xdata time
set timefmt '%s'
set format x '%Y-%m-%d'
set xtics rotate by -45
set style data linespoints
set datafile separator ','
plot '{csv_path}' skip 1 using {timestamp}:{column} title '{label}' with linespoints
"""
        with tempfile.NamedTemporaryFile(mode="w", suffix=".gnuplot", delete=False) as handle:
            handle.write(script)
            script_path = Path(handle.name)
        try:
            result = subprocess.run(
                ["gnuplot", str(script_path)],
                check=False,
                capture_output=True,
                text=True,
            )
            if result.returncode or not plot_path.is_file():
                print(result.stderr, file=sys.stderr)
                generated = False
        finally:
            script_path.unlink(missing_ok=True)
    return generated


def target_plot_paths(output_dir, target):
    prefix = target.output_prefix
    return {
        "file": output_dir / f"{prefix}-file.png",
        "function": output_dir / f"{prefix}-function.png",
        "file_normalized": output_dir / f"{prefix}-file-normalized.png",
        "function_normalized": output_dir / f"{prefix}-function-normalized.png",
    }


def normalized_text(value):
    return f"{float(value):.3f}" if value not in ("", None) else "n/a"


def generate_combined_readme(output_dir, repo, head_commit):
    generated = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    lines = [
        "# llama.cpp Complexity",
        "",
        f"Auto-generated on {generated}",
        "",
        "## Current Metrics",
        "",
        "| Target | File nodes | C(files) | C(files)/N | Call nodes | C(calls) | C(calls)/N |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    target_data = []
    for target in TARGET_LIST:
        prefix = target.output_prefix
        csv_path = output_dir / f"{prefix}.csv"
        rows = read_existing_rows(csv_path, repo)
        if not rows:
            continue
        current = rows.get(head_commit)
        info = commit_info(repo, head_commit)
        if current is None:
            current = max(rows.values(), key=lambda row: int(row["timestamp"]))
            info = commit_info(repo, current["commit"])
        target_data.append((target, csv_path, rows, current, info))
    for target, _, _, current, _ in target_data:
        lines.append(
            f"| {target.name} | {current['file_nodes']} | {current['file_cyclomatic_complexity']} | "
            f"{normalized_text(current['file_complexity_per_node'])} | {current['call_nodes']} | "
            f"{current['function_cyclomatic_complexity']} | {normalized_text(current['function_complexity_per_node'])} |"
        )
    for target, csv_path, rows, current, info in target_data:
        commit_url = f"https://github.com/ggml-org/llama.cpp/commit/{info['commit']}"
        lines.extend([
            "",
            f"## {target.name}",
            "",
            f"- **Commit:** [{(info['commit'][:7])}]({commit_url}) ({info['subject']})",
            f"- **Scope:** {TARGET_SCOPES[target.name]}",
            f"- **Commits measured:** {len(rows)}",
            f"- **Call backend:** {current['backend']}",
            "",
        ])
        plot_paths = target_plot_paths(output_dir, target)
        for key, heading in (
            ("file", "File Include Complexity Over Commits"),
            ("function", "Direct Call Complexity Over Commits"),
            ("file_normalized", "File Include C(files)/N Over Commits"),
            ("function_normalized", "Direct Call C(calls)/N Over Commits"),
        ):
            lines.extend([f"### {heading}", ""])
            if plot_paths[key].is_file():
                lines.extend([f"![]({plot_paths[key].name})", ""])
            else:
                lines.extend(["Plot not available (gnuplot not installed).", ""])
        lines.extend([f"Data: [{csv_path.name}]({csv_path.name})", ""])
    lines.extend([
        "## Definitions",
        "",
        "These are graph-level structural metrics, not per-function McCabe branch counts. See the [code-stats metric definitions](https://github.com/ggerganov/code-stats/blob/master/docs/metrics.md) for scope and formula details.",
        "",
        "C(files)/N is file complexity divided by file graph nodes; C(calls)/N is direct-call complexity divided by call graph nodes.",
        "",
        "Tree-sitter call resolution is syntactic and approximate; the optional libclang backend uses semantic analysis.",
        "",
    ])
    (output_dir / "README-complexity.md").write_text("\n".join(lines))


def scope_key(repo, commit, target):
    keys = []
    for directory in target.scope_key_dirs or target.dirs:
        result = subprocess.run(
            ["git", "rev-parse", "--verify", f"{commit}:{directory}"],
            cwd=repo,
            capture_output=True,
            text=True,
            check=False,
        )
        keys.append(result.stdout.strip() if result.returncode == 0 else None)
    return tuple(keys)


def analyze_missing(missing, repo, code_stats, libclang, work_root, jobs, skip_errors, rows, target, backend):
    completed = 0
    if jobs == 1:
        load_analyzers(code_stats)
        for commit in missing:
            try:
                prepared = prepare_commit(repo, commit, work_root, code_stats, target, backend)
                results = [
                    parse_worker(prepared)(parse_job(code_stats, libclang, prepared, item))
                    for item in prepared["entries"]
                ]
                row = finalize_commit(prepared, results)
            except Exception as error:
                if not skip_errors:
                    raise
                print(f"Skipping {commit[:7]}: {error}", file=sys.stderr, flush=True)
                continue
            rows[commit] = row
            completed += 1
            print(f"[{completed}/{len(missing)}] {commit[:7]} file={row['file_cyclomatic_complexity']} function={row['function_cyclomatic_complexity']}", flush=True)
        return

    next_index = 0
    states = {}
    active = {}
    max_active = jobs * 2
    with ProcessPoolExecutor(
        max_workers=jobs,
        initializer=load_analyzers,
        initargs=(str(code_stats),),
    ) as executor:
        while next_index < len(missing) or active:
            while next_index < len(missing) and len(active) < max_active:
                commit = missing[next_index]
                next_index += 1
                try:
                    prepared = prepare_commit(repo, commit, work_root, code_stats, target, backend)
                except Exception as error:
                    if not skip_errors:
                        raise
                    print(f"Skipping {commit[:7]}: {error}", file=sys.stderr, flush=True)
                    continue
                state = {
                    "prepared": prepared,
                    "results": [None] * len(prepared["entries"]),
                    "remaining": 0,
                    "failed": False,
                }
                states[commit] = state
                for index, item in enumerate(prepared["entries"]):
                    future = executor.submit(
                        parse_worker(prepared),
                        parse_job(code_stats, libclang, prepared, item),
                    )
                    active[future] = (commit, index)
                    state["remaining"] += 1
                if not prepared["entries"]:
                    row = finalize_commit(prepared, [])
                    rows[commit] = row
                    completed += 1
                    print(f"[{completed}/{len(missing)}] {commit[:7]} file={row['file_cyclomatic_complexity']} function={row['function_cyclomatic_complexity']}", flush=True)
                    del states[commit]
            if not active:
                continue
            done, _ = wait(tuple(active), return_when="FIRST_COMPLETED")
            for future in done:
                commit, index = active.pop(future)
                state = states[commit]
                try:
                    state["results"][index] = future.result()
                except Exception as error:
                    if not skip_errors:
                        raise
                    state["failed"] = True
                    state["error"] = error
                state["remaining"] -= 1
                if state["remaining"]:
                    continue
                prepared = state["prepared"]
                if state["failed"]:
                    print(f"Skipping {commit[:7]}: {state['error']}", file=sys.stderr, flush=True)
                else:
                    row = finalize_commit(prepared, state["results"])
                    rows[commit] = row
                    completed += 1
                    print(f"[{completed}/{len(missing)}] {commit[:7]} file={row['file_cyclomatic_complexity']} function={row['function_cyclomatic_complexity']}", flush=True)
                del states[commit]


def parse_args(argv):
    parser = argparse.ArgumentParser(description="Track target graph cyclomatic complexity")
    parser.add_argument("repo", type=Path)
    parser.add_argument("code_stats", type=Path)
    parser.add_argument("--output-dir", type=Path, default=Path("."))
    parser.add_argument("--head", default="origin/master")
    parser.add_argument("--backfill-from", type=Path)
    parser.add_argument("--libclang")
    parser.add_argument("--backend", choices=("tree-sitter", "libclang"), default="tree-sitter")
    parser.add_argument("--jobs", type=int, default=1)
    parser.add_argument("--skip-errors", action="store_true")
    parser.add_argument("--target", dest="targets", action="append", choices=TARGETS)
    return parser.parse_args(argv)


def run_target(args, target, repo, code_stats, output_dir, head_commit, commits):
    prefix = target.output_prefix
    csv_path = output_dir / f"{prefix}.csv"
    plot_paths = target_plot_paths(output_dir, target)
    legacy_plot = output_dir / "complexity.png" if target.slug == "libllama" else output_dir / f"{prefix}.png"
    rows = read_existing_rows(csv_path, repo, args.backend)
    missing = [commit for commit in commits if commit not in rows]
    print(f"{target.name}: analyzed commits: {len(commits)}; new: {len(missing)}; cached: {len(commits) - len(missing)}", flush=True)
    groups = {}
    for commit in missing:
        groups.setdefault(scope_key(repo, commit, target), []).append(commit)
    representatives = [group[0] for group in groups.values()]
    duplicate_count = len(missing) - len(representatives)
    if duplicate_count:
        print(f"Scope cache: {len(representatives)} unique analyses; {duplicate_count} commits reuse identical target trees", flush=True)
    if missing:
        with tempfile.TemporaryDirectory(prefix="llama-complexity-") as temporary:
            analyze_missing(
                representatives,
                repo,
                code_stats,
                args.libclang,
                Path(temporary),
                args.jobs,
                args.skip_errors,
                rows,
                target,
                args.backend,
            )
            for group in groups.values():
                representative = group[0]
                if representative not in rows:
                    continue
                for commit in group[1:]:
                    info = commit_info(repo, commit)
                    rows[commit] = {
                        **rows[representative],
                        "commit": info["commit"],
                        "timestamp": info["timestamp"],
                    }
    if head_commit not in rows:
        print(f"complexity: no {target.name} metrics for head {head_commit}", file=sys.stderr)
        return 2
    write_csv(csv_path, list(rows.values()))
    legacy_plot.unlink(missing_ok=True)
    plot_generated = generate_plot(csv_path, plot_paths, target)
    plot_description = ", ".join(str(path) for path in plot_paths.values()) if plot_generated else "plots (gnuplot unavailable)"
    print(f"Wrote {csv_path} and {plot_description}")
    return 0


def main(argv=None):
    args = parse_args(argv)
    if not 1 <= args.jobs <= 32:
        print("complexity: --jobs must be between 1 and 32", file=sys.stderr)
        return 2
    if args.backend == "libclang" and not args.libclang:
        print("complexity: --libclang is required with --backend libclang", file=sys.stderr)
        return 2
    repo = args.repo.resolve()
    code_stats = args.code_stats.resolve()
    output_dir = args.output_dir.resolve()
    output_dir.mkdir(parents=True, exist_ok=True)
    head_commit = resolve_commit(repo, args.head)
    requested = read_backfill_commits(args.backfill_from) if args.backfill_from else []
    requested.append(head_commit)
    commits = list(dict.fromkeys(resolve_commit(repo, commit) for commit in requested))
    selected = [TARGETS[name] for name in (args.targets or TARGETS)]
    for target in selected:
        result = run_target(args, target, repo, code_stats, output_dir, head_commit, commits)
        if result:
            return result
    generate_combined_readme(output_dir, repo, head_commit)
    print(f"Wrote {output_dir / 'README-complexity.md'}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, RuntimeError, ValueError, KeyError, subprocess.CalledProcessError) as error:
        print(f"complexity: {error}", file=sys.stderr)
        raise SystemExit(2)
