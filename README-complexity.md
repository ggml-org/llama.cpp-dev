# llama.cpp Complexity

Auto-generated on 2027-01-01 07:45:03 UTC

## Current Metrics

| Target | File nodes | C(files) | Call nodes | C(calls) |
| --- | ---: | ---: | ---: | ---: |
| ggml-base | 24 | 41 | 1001 | 1188 |
| llama | 275 | 274 | 3104 | 7932 |
| llama-common | 112 | 190 | 1641 | 3131 |
| server-context | 66 | 126 | 838 | 1077 |

## ggml-base

- **Commit:** [533fce6](https://github.com/ggml-org/llama.cpp/commit/533fce6b4d613fcd1dc9ed64510d41608aee9cb7) (opencl : fix f16 MUL_MAT with a single column on Intel GPUs (#36201))
- **Scope:** CMake target `ggml-base`; sources and include paths discovered from the CMake File API
- **Commits measured:** 156
- **Call backend:** tree-sitter

### File and Direct Call Complexity Over Commits

![](complexity-ggml-base-combined.png)

Data: [complexity-ggml-base.csv](complexity-ggml-base.csv)


## llama

- **Commit:** [533fce6](https://github.com/ggml-org/llama.cpp/commit/533fce6b4d613fcd1dc9ed64510d41608aee9cb7) (opencl : fix f16 MUL_MAT with a single column on Intel GPUs (#36201))
- **Scope:** CMake target `llama`; sources and include paths discovered from the CMake File API
- **Commits measured:** 156
- **Call backend:** tree-sitter

### File and Direct Call Complexity Over Commits

![](complexity-combined.png)

Data: [complexity.csv](complexity.csv)


## llama-common

- **Commit:** [533fce6](https://github.com/ggml-org/llama.cpp/commit/533fce6b4d613fcd1dc9ed64510d41608aee9cb7) (opencl : fix f16 MUL_MAT with a single column on Intel GPUs (#36201))
- **Scope:** CMake target `llama-common`; sources and include paths discovered from the CMake File API
- **Commits measured:** 156
- **Call backend:** tree-sitter

### File and Direct Call Complexity Over Commits

![](complexity-common-combined.png)

Data: [complexity-common.csv](complexity-common.csv)


## server-context

- **Commit:** [533fce6](https://github.com/ggml-org/llama.cpp/commit/533fce6b4d613fcd1dc9ed64510d41608aee9cb7) (opencl : fix f16 MUL_MAT with a single column on Intel GPUs (#36201))
- **Scope:** CMake target `server-context`; sources and include paths discovered from the CMake File API
- **Commits measured:** 156
- **Call backend:** tree-sitter

### File and Direct Call Complexity Over Commits

![](complexity-server-combined.png)

Data: [complexity-server.csv](complexity-server.csv)

## Definitions

These are graph-level structural metrics, not per-function McCabe branch counts. See the [code-stats metric definitions](https://github.com/ggerganov/code-stats/blob/master/docs/metrics.md) for scope and formula details.

File and direct-call plots use independent left and right y axes.

Tree-sitter call resolution is syntactic and approximate; the optional libclang backend uses semantic analysis.
