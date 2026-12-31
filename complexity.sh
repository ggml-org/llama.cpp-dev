#!/usr/bin/env bash
set -euo pipefail

REPO_URL="https://github.com/ggml-org/llama.cpp"
CODE_STATS_URL="https://github.com/ggerganov/code-stats"
CODE_STATS_DIR=${CODE_STATS_DIR:-code-stats}
HEAD_REVISION=${HEAD:-origin/master}
BACKFILL=${BACKFILL:-0}
BACKEND=${BACKEND:-tree-sitter}

if [ ! -d "llama.cpp/.git" ]; then
    if [ "$BACKFILL" = "1" ]; then
        git clone "$REPO_URL" llama.cpp
    else
        git clone --filter=blob:none "$REPO_URL" llama.cpp
    fi
elif [ "$BACKFILL" = "1" ]; then
    if [ -f "llama.cpp/.git/shallow" ]; then
        git -C llama.cpp fetch --unshallow --no-filter origin master
    else
        git -C llama.cpp fetch --no-filter origin master
    fi
elif [ -f "llama.cpp/.git/shallow" ]; then
    git -C llama.cpp fetch --unshallow origin master
else
    git -C llama.cpp fetch origin master
fi

if [ ! -d "$CODE_STATS_DIR/.git" ]; then
    git clone --depth=1 "$CODE_STATS_URL" "$CODE_STATS_DIR"
else
    git -C "$CODE_STATS_DIR" fetch origin master
fi

COMMAND=(
    python3 complexity.py
    llama.cpp
    "$CODE_STATS_DIR"
    --head "$HEAD_REVISION"
    --output-dir .
    --jobs "${JOBS:-1}"
)

if [ -n "${TARGET:-}" ]; then
    COMMAND+=(--target "$TARGET")
fi

COMMAND+=(--backend "$BACKEND")

if [ "${BACKFILL:-0}" = "1" ]; then
    COMMAND+=(--backfill-from compile-times.csv)
fi

if [ "${SKIP_ERRORS:-0}" = "1" ]; then
    COMMAND+=(--skip-errors)
fi

if [ "$BACKEND" = "libclang" ] && [ -z "${LIBCLANG:-}" ]; then
    for name in libclang.dylib libclang.so; do
        candidate=$(clang -print-file-name="$name" 2>/dev/null || true)
        if [ -f "$candidate" ]; then
            LIBCLANG=$candidate
            break
        fi
    done
fi

if [ "$BACKEND" = "libclang" ] && [ -z "${LIBCLANG:-}" ]; then
    LIBCLANG=$(python3 - <<'PY' 2>/dev/null || true
from pathlib import Path
import clang.cindex
for name in ("libclang.so", "libclang.dylib", "libclang.dll"):
    path = Path(clang.cindex.__file__).parent / "native" / name
    if path.is_file():
        print(path)
        break
PY
)
fi

if [ "$BACKEND" = "libclang" ] && [ -n "${LIBCLANG:-}" ]; then
    COMMAND+=(--libclang "$LIBCLANG")
fi

if [ "$BACKEND" = "tree-sitter" ]; then
    python3 - <<'PY'
try:
    import tree_sitter
    import tree_sitter_c
    import tree_sitter_cpp
except ImportError:
    raise SystemExit("install tree-sitter, tree-sitter-c, and tree-sitter-cpp Python packages")
PY
fi

"${COMMAND[@]}"
