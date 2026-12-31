# llama.cpp Complexity

Auto-generated on 2026-12-31 08:57:34 UTC

## Current Metrics

| Target | File nodes | C(files) | C(files)/N | Call nodes | C(calls) | C(calls)/N |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| libllama | 270 | 235 | 0.870 | 3606 | 2980 | 0.826 |
| libggml-base | 39 | 49 | 1.256 | 935 | 708 | 0.757 |
| libcommon | 100 | 149 | 1.490 | 1654 | 2256 | 1.364 |
| tools/server | 39 | 54 | 1.385 | 1109 | 1284 | 1.158 |

## libllama

- **Commit:** [9bee005](https://github.com/ggml-org/llama.cpp/commit/9bee005774b5366bc7c2c1202785b70b9169ec28) (openvino: resolve view inputs in SSM_CONV (#36373))
- **Scope:** `include/` and `src/`, covering the `llama` library target
- **Commits measured:** 150
- **Call backend:** tree-sitter

### File Include Complexity Over Commits

Plot not available (gnuplot not installed).

### Direct Call Complexity Over Commits

Plot not available (gnuplot not installed).

### File Include C(files)/N Over Commits

Plot not available (gnuplot not installed).

### Direct Call C(calls)/N Over Commits

Plot not available (gnuplot not installed).

Data: [complexity.csv](complexity.csv)


## libggml-base

- **Commit:** [9bee005](https://github.com/ggml-org/llama.cpp/commit/9bee005774b5366bc7c2c1202785b70b9169ec28) (openvino: resolve view inputs in SSM_CONV (#36373))
- **Scope:** `ggml/include/` and `ggml/src/`, covering the `ggml-base` library target
- **Commits measured:** 150
- **Call backend:** tree-sitter

### File Include Complexity Over Commits

Plot not available (gnuplot not installed).

### Direct Call Complexity Over Commits

Plot not available (gnuplot not installed).

### File Include C(files)/N Over Commits

Plot not available (gnuplot not installed).

### Direct Call C(calls)/N Over Commits

Plot not available (gnuplot not installed).

Data: [complexity-ggml-base.csv](complexity-ggml-base.csv)


## libcommon

- **Commit:** [9bee005](https://github.com/ggml-org/llama.cpp/commit/9bee005774b5366bc7c2c1202785b70b9169ec28) (openvino: resolve view inputs in SSM_CONV (#36373))
- **Scope:** `common/`, covering the `llama-common` library target
- **Commits measured:** 150
- **Call backend:** tree-sitter

### File Include Complexity Over Commits

Plot not available (gnuplot not installed).

### Direct Call Complexity Over Commits

Plot not available (gnuplot not installed).

### File Include C(files)/N Over Commits

Plot not available (gnuplot not installed).

### Direct Call C(calls)/N Over Commits

Plot not available (gnuplot not installed).

Data: [complexity-common.csv](complexity-common.csv)


## tools/server

- **Commit:** [9bee005](https://github.com/ggml-org/llama.cpp/commit/9bee005774b5366bc7c2c1202785b70b9169ec28) (openvino: resolve view inputs in SSM_CONV (#36373))
- **Scope:** `tools/server/`, covering `server-context`, `llama-server-impl`, and `llama-server`
- **Commits measured:** 150
- **Call backend:** tree-sitter

### File Include Complexity Over Commits

Plot not available (gnuplot not installed).

### Direct Call Complexity Over Commits

Plot not available (gnuplot not installed).

### File Include C(files)/N Over Commits

Plot not available (gnuplot not installed).

### Direct Call C(calls)/N Over Commits

Plot not available (gnuplot not installed).

Data: [complexity-server.csv](complexity-server.csv)

## Definitions

These are graph-level structural metrics, not per-function McCabe branch counts. See the [code-stats metric definitions](https://github.com/ggerganov/code-stats/blob/master/docs/metrics.md) for scope and formula details.

C(files)/N is file complexity divided by file graph nodes; C(calls)/N is direct-call complexity divided by call graph nodes.

Tree-sitter call resolution is syntactic and approximate; the optional libclang backend uses semantic analysis.
