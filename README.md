# llama.cpp-dev

[![Compile Times](https://github.com/ggml-org/llama.cpp-dev/actions/workflows/compile-time.yml/badge.svg)](https://github.com/ggml-org/llama.cpp-dev/actions/workflows/compile-time.yml)
[![Complexity](https://github.com/ggml-org/llama.cpp-dev/actions/workflows/complexity.yml/badge.svg)](https://github.com/ggml-org/llama.cpp-dev/actions/workflows/complexity.yml)
[![Todo Counts](https://github.com/ggml-org/llama.cpp-dev/actions/workflows/todo-counts.yml/badge.svg)](https://github.com/ggml-org/llama.cpp-dev/actions/workflows/todo-counts.yml)

Scripts for monitoring llama.cpp development.

- **[README-compile-times.md](README-compile-times.md)** - Compile time measurements
- **[README-complexity.md](README-complexity.md)** - cyclomatic complexity measurements for all targets
- **[README-todo-counts.md](README-todo-counts.md)** - TODO/FIXME comment counts

## Complexity analysis

Run `./complexity.sh` to update the current `libllama`, `libggml-base`, `libcommon`, and `tools/server` metrics. The default tree-sitter backend requires CMake, gnuplot, and the Python `tree-sitter`, `tree-sitter-c`, and `tree-sitter-cpp` packages. Use `TARGET=libggml-base`, `TARGET=libcommon`, or `TARGET=tools/server` to update one target. The CSV and reports include raw complexity and normalized `C(files)/N` and `C(calls)/N` values. Set `BACKEND=libclang` and `LIBCLANG` to use the optional libclang backend instead.

Run `BACKFILL=1 JOBS=4 ./complexity.sh` to populate the historical series from `compile-times.csv`. Backfill uses a complete `llama.cpp` clone so older snapshots are available locally.
