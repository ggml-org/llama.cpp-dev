#!/usr/bin/env python3

import argparse
import csv
import hashlib
import io
import json
import shutil
import subprocess
import sys
import tarfile
import tempfile
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor, wait
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

import cmake_targets

SOURCE_SUFFIXES = {".c", ".cc", ".cpp", ".cxx", ".C"}
CSV_VERSION = "3"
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
    cache_dirs: tuple
    cmake_target: str
    cmake_flags: tuple = ()

    @property
    def output_prefix(self):
        return "complexity" if self.slug == "libllama" else f"complexity-{self.slug}"

TARGET_LIST = (
    Target(
        "libggml-base",
        "ggml-base",
        ("include", "ggml/include", "ggml/src"),
        "ggml-base",
        cmake_flags=("-DCMAKE_UNITY_BUILD=OFF",),
    ),
    Target(
        "libllama",
        "libllama",
        ("include", "src", "ggml/include", "ggml/src"),
        "llama",
    ),
    Target(
        "libcommon",
        "common",
        ("include", "common", "src", "ggml/include", "ggml/src"),
        "llama-common",
        (
            "-DLLAMA_BUILD_COMMON=ON",
            "-DLLAMA_BUILD_TOOLS=OFF",
            "-DLLAMA_BUILD_SERVER=OFF",
            "-DCMAKE_UNITY_BUILD=OFF",
        ),
    ),
    Target(
        "tools/server",
        "server",
        ("include", "common", "tools", "tools/server", "tools/mtmd", "src", "ggml/include", "ggml/src"),
        "server-context",
        (
            "-DLLAMA_BUILD_COMMON=ON",
            "-DLLAMA_BUILD_TOOLS=ON",
            "-DLLAMA_BUILD_SERVER=ON",
            "-DLLAMA_BUILD_UI=ON",
            "-DLLAMA_USE_PREBUILT_UI=OFF",
            "-DCMAKE_UNITY_BUILD=OFF",
        ),
    ),
)
TARGETS = {target.name: target for target in TARGET_LIST}
TARGETS.update({target.cmake_target: target for target in TARGET_LIST})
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


def configure_compile_commands(root, build, flags=CMAKE_FLAGS):
    query = build / ".cmake" / "api" / "v1" / "query"
    query.mkdir(parents=True, exist_ok=True)
    (query / "codemodel-v2").touch()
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


def discover_cmake_target(build, target):
    reply = build / ".cmake" / "api" / "v1" / "reply"
    targets = cmake_targets.load_cmake_targets_from_directory(reply)
    if target.cmake_target not in targets:
        raise RuntimeError(f"CMake target {target.cmake_target} not found in {reply}")
    return targets[target.cmake_target]


def create_target_file_snapshot(root, config):
    root = root.resolve()
    directories = [root / "include", root / "src", root]
    directories.extend(root / directory for directory in config["include_dirs"])
    directories = list(dict.fromkeys(path.resolve() for path in directories))
    all_files = analyze_files.source_files(root)
    seed_files = config.get("seed_files", config["scope_files"])
    files = {relative: all_files[relative] for relative in seed_files if relative in all_files}
    if not files:
        raise RuntimeError(f"no discovered source files found for {config['name']}")
    by_name = defaultdict(list)
    for relative in all_files:
        by_name[Path(relative).name].append(relative)
    edges = set()
    unresolved = set()
    pending = list(files)
    pending_index = 0
    while pending_index < len(pending):
        relative = pending[pending_index]
        pending_index += 1
        path = files[relative]
        for delimiter, name in analyze_files.read_includes(path):
            name = name.replace("\\", "/")
            candidates = [path.parent / name]
            candidates.extend(directory / name for directory in directories)
            included = None
            for candidate in candidates:
                candidate_relative = analyze_files.relative_path(root, candidate)
                if candidate_relative in all_files:
                    included = candidate_relative
                    break
            if included is None:
                matches = by_name.get(Path(name).name, [])
                if len(matches) == 1:
                    included = matches[0]
            if included is not None:
                edges.add((relative, included))
                if included not in files:
                    files[included] = all_files[included]
                    pending.append(included)
            elif delimiter == '"':
                unresolved.add((relative, name))
    return {
        "version": 1,
        "kind": "files",
        "root": str(root),
        "scope": {
            "include_dirs": list(config["include_dirs"]),
            "scope_dirs": list(config.get("scope_dirs", [])),
            "scope_files": list(config["scope_files"]),
            "seed_files": list(seed_files),
        },
        "graph": {
            "nodes": sorted(files),
            "edges": [list(edge) for edge in sorted(edges)],
        },
        "unresolved_quoted_includes": len(unresolved),
    }


def unity_entry_in_scope(entry, root, scope_files):
    unity = source_path(entry)
    try:
        lines = unity.read_text().splitlines()
    except OSError:
        return True
    for line in lines:
        stripped = line.lstrip()
        if not stripped.startswith('#include "'):
            continue
        included = Path(stripped.split('"', 2)[1])
        if not included.is_absolute():
            included = unity.parent / included
        try:
            relative = included.resolve().relative_to(root).as_posix()
        except ValueError:
            continue
        if relative in scope_files and included.suffix in SOURCE_SUFFIXES:
            return True
    return False


def select_cmake_entries(entries, root, build, config):
    root = root.resolve()
    scope_files = set(config["scope_files"])
    selected = []
    for entry in entries:
        source = source_path(entry)
        if cmake_targets.is_cmake_unity_source(source, build):
            if unity_entry_in_scope(entry, root, scope_files):
                selected.append(entry)
            continue
        try:
            relative = source.relative_to(root).as_posix()
        except ValueError:
            continue
        if relative in scope_files and source.suffix in SOURCE_SUFFIXES:
            selected.append(entry)
    if not selected:
        raise RuntimeError(f"no compile commands found for CMake target {config['name']}")
    return selected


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


def prepare_call_entries(root, compile_commands, use_frameworks=False, build_root=None, use_system_includes=False):
    root = root.resolve()
    entries = json.loads(compile_commands.read_text())
    prepared = []
    system_cache = {}
    for entry in entries:
        directory = Path(entry["directory"])
        source = Path(entry["file"])
        if not source.is_absolute():
            source = directory / source
        if analyze_files.relative_path(root, source) is None and not cmake_targets.is_cmake_unity_source(source, build_root):
            continue
        compiler, _ = analyze_calls.command_parts(entry)
        preprocess_arguments = analyze_calls.clean_arguments(entry, source)
        if use_system_includes:
            cache_key = (compiler, source.suffix)
            if cache_key not in system_cache:
                system_arguments = analyze_calls.system_arguments(compiler, source, ())
                system_cache[cache_key] = framework_arguments(system_arguments) if use_frameworks else system_arguments
            preprocess_arguments += system_cache[cache_key]
        arguments = [*preprocess_arguments, f"-working-directory={directory}"]
        prepared.append((source, directory, arguments, preprocess_arguments, compiler))
    return prepared


def parse_translation_unit_worker(job):
    code_stats, libclang, root, source, directory, arguments, scope_files, build_root = job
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
        if location_path is None:
            in_scope = True
        elif cmake_targets.is_cmake_unity_source(location_path, build_root):
            in_scope = True
        elif scope_files is None:
            in_scope = relative is not None
        else:
            in_scope = relative in scope_files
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
    from tree_sitter_analysis import parse_translation_unit

    functions, raw_calls = parse_translation_unit(job)
    return functions, raw_calls


def parse_worker(prepared):
    return parse_tree_sitter_worker if prepared["backend"] == "tree-sitter" else parse_translation_unit_worker


def merge_call_snapshot(root, results, backend):
    functions = {}
    calls = set()
    raw_calls = []
    for local_functions, local_calls in results:
        functions.update(local_functions)
        if backend == "tree-sitter":
            raw_calls.extend(local_calls)
        else:
            calls.update(local_calls)
    if backend == "tree-sitter":
        from tree_sitter_analysis import resolve_calls
        calls = resolve_calls(functions, raw_calls)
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


def prepare_commit(repo, commit, work_root, code_stats, target, backend):
    load_analyzers(code_stats)
    commit_root = (work_root / target.slug / commit).resolve()
    root = commit_root / "source"
    build = commit_root / "build"
    extract_commit(repo, commit, root)
    entries = configure_compile_commands(
        root,
        build,
        CMAKE_FLAGS + target.cmake_flags + ("-DCMAKE_UNITY_BUILD=OFF",),
    )
    config = discover_cmake_target(build, target)
    if target.slug == "server":
        generate_ui_headers(root, build)
    selected = select_cmake_entries(entries, root, build, config)
    file_snapshot = create_target_file_snapshot(root, config)
    file_metrics = analyze_files.graph_metrics(file_snapshot["graph"])
    scoped_database = commit_root / "compile-commands.json"
    scoped_database.write_text(json.dumps(selected, indent=2) + "\n")
    return {
        "root": root,
        "build_root": str(build),
        "include_dirs": list(config["include_dirs"]),
        "scope_files": set(config["scope_files"]),
        "backend": backend,
        "file_metrics": file_metrics,
        "entries": prepare_call_entries(root, scoped_database, target.slug != "libllama", build, backend == "libclang"),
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
            prepared.get("build_root"),
        )
    return (
        str(code_stats),
        libclang,
        str(prepared["root"]),
        str(source),
        str(directory),
        arguments,
        prepared.get("scope_files"),
        prepared.get("build_root"),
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
    if not shutil.which("gnuplot"):
        return False
    plot_path = plot_paths["combined"]
    plot_path.unlink(missing_ok=True)
    file_column = CSV_COLUMNS["file_cyclomatic_complexity"]
    call_column = CSV_COLUMNS["function_cyclomatic_complexity"]
    timestamp = CSV_COLUMNS["timestamp"]
    script = f"""set terminal png size 1000,500 enhanced
set output '{plot_path}'
set title '{target.cmake_target} file and direct call cyclomatic complexity'
set ylabel 'File includes'
set y2label 'Direct calls'
set y2tics
set xlabel 'Commit date'
set grid
set key outside right
set xdata time
set timefmt '%s'
set format x '%Y-%m-%d'
set xtics rotate by -45
set style data linespoints
set datafile separator ','
plot '{csv_path}' skip 1 using {timestamp}:{file_column} axes x1y1 title 'File includes' with linespoints, '{csv_path}' skip 1 using {timestamp}:{call_column} axes x1y2 title 'Direct calls' with linespoints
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
            return False
    finally:
        script_path.unlink(missing_ok=True)
    return True


def target_plot_paths(output_dir, target):
    prefix = target.output_prefix
    return {
        "combined": output_dir / f"{prefix}-combined.png",
    }


def generate_combined_readme(output_dir, repo, head_commit):
    generated = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    lines = [
        "# llama.cpp Complexity",
        "",
        f"Auto-generated on {generated}",
        "",
        "## Current Metrics",
        "",
        "| Target | File nodes | C(files) | Call nodes | C(calls) |",
        "| --- | ---: | ---: | ---: | ---: |",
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
            f"| {target.cmake_target} | {current['file_nodes']} | {current['file_cyclomatic_complexity']} | "
            f"{current['call_nodes']} | {current['function_cyclomatic_complexity']} |"
        )
    for target, csv_path, rows, current, info in target_data:
        commit_url = f"https://github.com/ggml-org/llama.cpp/commit/{info['commit']}"
        lines.extend([
            "",
            f"## {target.cmake_target}",
            "",
            f"- **Commit:** [{(info['commit'][:7])}]({commit_url}) ({info['subject']})",
            f"- **Scope:** CMake target `{target.cmake_target}`; sources and include paths discovered from the CMake File API",
            f"- **Commits measured:** {len(rows)}",
            f"- **Call backend:** {current['backend']}",
            "",
        ])
        plot_paths = target_plot_paths(output_dir, target)
        for key, heading in (
            ("combined", "File and Direct Call Complexity Over Commits"),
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
        "File and direct-call plots use independent left and right y axes.",
        "",
        "Tree-sitter call resolution is syntactic and approximate; the optional libclang backend uses semantic analysis.",
        "",
    ])
    (output_dir / "README-complexity.md").write_text("\n".join(lines))


def scope_key(repo, commit, target):
    keys = [target.cmake_target]
    directories = list(dict.fromkeys([
        *target.cache_dirs,
        "CMakeLists.txt",
        "CMakePresets.json",
        "cmake",
    ]))
    for directory in directories:
        result = subprocess.run(
            ["git", "rev-parse", "--verify", f"{commit}:{directory}"],
            cwd=repo,
            capture_output=True,
            text=True,
            check=False,
        )
        keys.append(result.stdout.strip() if result.returncode == 0 else None)
    return tuple(keys)


def parse_cache_key(prepared, item):
    source, directory, arguments, preprocess_arguments, compiler = item
    root_values = {str(prepared["root"]), str(Path(prepared["root"]).resolve())}
    build_values = {str(prepared["build_root"]), str(Path(prepared["build_root"]).resolve())}

    def normalize_text(value):
        for original in sorted(root_values, key=len, reverse=True):
            value = value.replace(original, "<SOURCE>")
        for original in sorted(build_values, key=len, reverse=True):
            value = value.replace(original, "<BUILD>")
        return value

    selected_arguments = preprocess_arguments if prepared["backend"] == "tree-sitter" else arguments
    scope_files = prepared.get("scope_files")
    include_dirs = {Path(prepared["root"]), Path(prepared["build_root"])}
    for value in prepared.get("include_dirs", []):
        path = Path(value)
        include_dirs.add(path if path.is_absolute() else Path(prepared["root"]) / path)
    for index, argument in enumerate(selected_arguments):
        if argument in {"-I", "-isystem", "-iframework", "-iquote"} and index + 1 < len(selected_arguments):
            include_dirs.add(Path(selected_arguments[index + 1]))
        elif argument.startswith("-I") and len(argument) > 2:
            include_dirs.add(Path(argument[2:]))
    include_dirs = {path.resolve() for path in include_dirs}
    local_roots = [Path(value).resolve() for value in root_values | build_values]

    def fingerprint(path, seen):
        path = path.resolve()
        if not any(path.is_relative_to(root) for root in local_roots) or path in seen:
            return
        seen.add(path)
        try:
            data = path.read_bytes()
        except OSError:
            return
        for original in sorted(root_values, key=len, reverse=True):
            data = data.replace(original.encode(), b"<SOURCE>")
        for original in sorted(build_values, key=len, reverse=True):
            data = data.replace(original.encode(), b"<BUILD>")
        digest.update(normalize_text(str(path)).encode())
        digest.update(b"\0")
        digest.update(data)
        digest.update(b"\0")
        for _, name in analyze_files.read_includes(path):
            name = name.replace("\\", "/")
            candidates = [path.parent / name]
            candidates.extend(directory / name for directory in include_dirs)
            for candidate in candidates:
                candidate = candidate.resolve()
                if candidate.is_file() and any(candidate.is_relative_to(root) for root in local_roots):
                    fingerprint(candidate, seen)
                    break

    digest = hashlib.sha256()
    fingerprint(Path(source), set())
    return (
        prepared["backend"],
        digest.hexdigest(),
        normalize_text(str(Path(source).resolve())),
        normalize_text(str(Path(directory).resolve())),
        tuple(normalize_text(argument) for argument in selected_arguments),
        compiler,
        None if scope_files is None else tuple(sorted(scope_files)),
    )


def analyze_missing(missing, repo, code_stats, libclang, work_root, jobs, skip_errors, rows, target, backend):
    completed = 0
    if jobs == 1:
        load_analyzers(code_stats)
        parse_cache = {}
        for commit in missing:
            try:
                prepared = prepare_commit(repo, commit, work_root, code_stats, target, backend)
                results = []
                for item in prepared["entries"]:
                    key = parse_cache_key(prepared, item) if backend == "tree-sitter" else None
                    if key is not None and key in parse_cache:
                        results.append(parse_cache[key])
                        continue
                    result = parse_worker(prepared)(parse_job(code_stats, libclang, prepared, item))
                    if key is not None:
                        parse_cache[key] = result
                    results.append(result)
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
    print(f"{target.cmake_target}: analyzed commits: {len(commits)}; new: {len(missing)}; cached: {len(commits) - len(missing)}", flush=True)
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
        print(f"complexity: no {target.cmake_target} metrics for head {head_commit}", file=sys.stderr)
        return 2
    write_csv(csv_path, list(rows.values()))
    legacy_plot.unlink(missing_ok=True)
    for stale_plot in (
        output_dir / f"{prefix}-file.png",
        output_dir / f"{prefix}-function.png",
        output_dir / f"{prefix}-file-normalized.png",
        output_dir / f"{prefix}-function-normalized.png",
    ):
        stale_plot.unlink(missing_ok=True)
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
    selected_names = args.targets or [target.name for target in TARGET_LIST]
    selected = [TARGETS[name] for name in selected_names]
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
