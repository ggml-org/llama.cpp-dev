#!/usr/bin/env python3

import json
import posixpath
import tarfile
from pathlib import Path, PurePosixPath

SOURCE_TOKEN = "@CODE_STATS_SOURCE@"
BUILD_TOKEN = "@CODE_STATS_BUILD@"
SOURCE_ROOT = PurePosixPath("/__code_stats_source__")
BUILD_ROOT = PurePosixPath("/__code_stats_build__")
SUFFIXES = {".c", ".cc", ".cpp", ".cxx", ".C", ".h", ".hh", ".hpp", ".hxx", ".H"}


def _decode(data, source_root=SOURCE_ROOT, build_root=BUILD_ROOT):
    text = data.decode()
    text = text.replace(SOURCE_TOKEN, str(source_root)).replace(BUILD_TOKEN, str(build_root))
    return json.loads(text)


def _relative_source_path(value, source_root):
    path = PurePosixPath(posixpath.normpath(value))
    if path.is_absolute():
        try:
            path = path.relative_to(source_root)
        except ValueError:
            return None
    if ".." in path.parts:
        return None
    return path


def is_cmake_unity_source(path, build_root):
    if build_root is None:
        return False
    try:
        relative = Path(path).resolve().relative_to(Path(build_root).resolve())
    except ValueError:
        return False
    return any(part.endswith(".dir") for part in relative.parts) and "Unity" in relative.parts


def _directory_members(reply_dir):
    return {path.name: path.read_bytes() for path in reply_dir.glob("*.json")}


def _archive_members(archive):
    members = {}
    with tarfile.open(archive, "r:gz") as bundle:
        for member in bundle.getmembers():
            if not member.isfile() or ".cmake/api/v1/reply/" not in member.name:
                continue
            if not member.name.endswith(".json"):
                continue
            extracted = bundle.extractfile(member)
            if extracted is not None:
                members[PurePosixPath(member.name).name] = extracted.read()
    return members


def parse_cmake_reply(members):
    index_name = next((name for name in members if name.startswith("index-")), None)
    if index_name is None:
        raise ValueError("missing CMake File API index")
    index = _decode(members[index_name])
    codemodel_ref = next((obj for obj in index.get("objects", []) if obj.get("kind") == "codemodel"), None)
    if codemodel_ref is None:
        raise ValueError("missing CMake codemodel")
    codemodel = _decode(members[codemodel_ref["jsonFile"]])
    source_root = PurePosixPath(codemodel.get("paths", {}).get("source", str(SOURCE_ROOT)))
    targets = {}
    for configuration in codemodel.get("configurations", []):
        for reference in configuration.get("targets", []):
            target = _decode(members[reference["jsonFile"]])
            name = target.get("name", reference.get("name"))
            if not name or name in targets:
                continue
            source_dir = _relative_source_path(target.get("paths", {}).get("source", ""), source_root)
            files = set()
            for source in target.get("sources", []):
                relative = _relative_source_path(source.get("path", ""), source_root)
                if relative is None or relative == PurePosixPath("."):
                    continue
                if relative.suffix not in SUFFIXES:
                    continue
                files.add(relative.as_posix())
            if not files:
                continue
            include_dirs = set()
            for group in target.get("compileGroups", []):
                for include in group.get("includes", []):
                    relative = _relative_source_path(include.get("path", ""), source_root)
                    if relative is not None:
                        include_dirs.add(relative.as_posix())
            if source_dir is not None:
                include_dirs.add(source_dir.as_posix())
            call_source_dirs = []
            if source_dir is not None and source_dir != PurePosixPath("."):
                call_source_dirs.append(source_dir.as_posix())
            targets[name] = {
                "name": name,
                "include_dirs": sorted(include_dirs),
                "scope_dirs": [],
                "scope_files": sorted(files),
                "call_source_dirs": call_source_dirs,
                "seed_files": sorted(files),
                "cmake_target": name,
            }
    if not targets:
        raise ValueError("no source targets found in CMake File API reply")
    return targets


def load_cmake_targets_from_directory(reply_dir):
    return parse_cmake_reply(_directory_members(Path(reply_dir)))


def load_cmake_targets(archive, names=None):
    targets = parse_cmake_reply(_archive_members(Path(archive)))
    if names is None:
        return targets
    missing = [name for name in names if name not in targets]
    if missing:
        raise ValueError(f"CMake targets not found: {', '.join(missing)}")
    return {name: targets[name] for name in names}
