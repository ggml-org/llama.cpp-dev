# llama.cpp Complexity

Auto-generated on 2027-01-01 12:22:50 UTC

## Current Metrics

| Target | File nodes | C(files) | Call nodes | C(calls) |
| --- | ---: | ---: | ---: | ---: |
| ggml-base | 24 | 41 | 1001 | 1188 |
| llama | 276 | 278 | 3118 | 8009 |
| llama-common | 112 | 190 | 1651 | 3158 |
| server-context | 66 | 126 | 846 | 1087 |

## ggml-base

- **Commit:** [2836c22](https://github.com/ggml-org/llama.cpp/commit/2836c22f36f803f83b7bf6804f52f3d8ace96562) (opencl: bug fix for Adreno A6x, write the q4_0 noshuffle GEMM output through the parent buffer (#36357))
- **Scope:** CMake target `ggml-base`; sources and include paths discovered from the CMake File API
- **Commits measured:** 157
- **Call backend:** tree-sitter

### File and Direct Call Complexity Over Commits

![](complexity-ggml-base-combined.png)

Data: [complexity-ggml-base.csv](complexity-ggml-base.csv)


## llama

- **Commit:** [2836c22](https://github.com/ggml-org/llama.cpp/commit/2836c22f36f803f83b7bf6804f52f3d8ace96562) (opencl: bug fix for Adreno A6x, write the q4_0 noshuffle GEMM output through the parent buffer (#36357))
- **Scope:** CMake target `llama`; sources and include paths discovered from the CMake File API
- **Commits measured:** 157
- **Call backend:** tree-sitter

### File and Direct Call Complexity Over Commits

![](complexity-combined.png)

Data: [complexity.csv](complexity.csv)


## llama-common

- **Commit:** [2836c22](https://github.com/ggml-org/llama.cpp/commit/2836c22f36f803f83b7bf6804f52f3d8ace96562) (opencl: bug fix for Adreno A6x, write the q4_0 noshuffle GEMM output through the parent buffer (#36357))
- **Scope:** CMake target `llama-common`; sources and include paths discovered from the CMake File API
- **Commits measured:** 157
- **Call backend:** tree-sitter

### File and Direct Call Complexity Over Commits

![](complexity-common-combined.png)

Data: [complexity-common.csv](complexity-common.csv)


## server-context

- **Commit:** [2836c22](https://github.com/ggml-org/llama.cpp/commit/2836c22f36f803f83b7bf6804f52f3d8ace96562) (opencl: bug fix for Adreno A6x, write the q4_0 noshuffle GEMM output through the parent buffer (#36357))
- **Scope:** CMake target `server-context`; sources and include paths discovered from the CMake File API
- **Commits measured:** 157
- **Call backend:** tree-sitter

### File and Direct Call Complexity Over Commits

![](complexity-server-combined.png)

Data: [complexity-server.csv](complexity-server.csv)

## Definitions

These are graph-level structural metrics, not per-function McCabe branch counts. See the [code-stats metric definitions](https://github.com/ggerganov/code-stats/blob/master/docs/metrics.md) for scope and formula details.

File and direct-call plots use independent left and right y axes.

Tree-sitter call resolution is syntactic and approximate; the optional libclang backend uses semantic analysis.
