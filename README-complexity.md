# llama.cpp Complexity

Auto-generated on 2026-12-31 08:37:24 UTC

## Current Metrics

| Target | File nodes | C(files) | C(files)/N | Call nodes | C(calls) | C(calls)/N |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| libllama | 269 | 229 | 0.851 | 3558 | 2944 | 0.827 |
| libggml-base | 39 | 49 | 1.256 | 1044 | 885 | 0.848 |
| libcommon | 100 | 149 | 1.490 | 1640 | 2239 | 1.365 |
| tools/server | 39 | 54 | 1.385 | 1093 | 1251 | 1.145 |

## libllama

- **Commit:** [b580dc1](https://github.com/ggml-org/llama.cpp/commit/b580dc116e822c85138c7dfcfc396ec60645cb23) (opencl: add CPY f32 -> q8_0/q4_0 for the KV cache shift, and 32-bit row index math in kernel_fwht (#35030))
- **Scope:** `include/` and `src/`, covering the `llama` library target
- **Commits measured:** 149
- **Call backend:** tree-sitter

### File Include Complexity Over Commits

![](complexity-file.png)

### Direct Call Complexity Over Commits

![](complexity-function.png)

### File Include C(files)/N Over Commits

![](complexity-file-normalized.png)

### Direct Call C(calls)/N Over Commits

![](complexity-function-normalized.png)

Data: [complexity.csv](complexity.csv)


## libggml-base

- **Commit:** [b580dc1](https://github.com/ggml-org/llama.cpp/commit/b580dc116e822c85138c7dfcfc396ec60645cb23) (opencl: add CPY f32 -> q8_0/q4_0 for the KV cache shift, and 32-bit row index math in kernel_fwht (#35030))
- **Scope:** `ggml/include/` and `ggml/src/`, covering the `ggml-base` library target
- **Commits measured:** 149
- **Call backend:** tree-sitter

### File Include Complexity Over Commits

![](complexity-ggml-base-file.png)

### Direct Call Complexity Over Commits

![](complexity-ggml-base-function.png)

### File Include C(files)/N Over Commits

![](complexity-ggml-base-file-normalized.png)

### Direct Call C(calls)/N Over Commits

![](complexity-ggml-base-function-normalized.png)

Data: [complexity-ggml-base.csv](complexity-ggml-base.csv)


## libcommon

- **Commit:** [b580dc1](https://github.com/ggml-org/llama.cpp/commit/b580dc116e822c85138c7dfcfc396ec60645cb23) (opencl: add CPY f32 -> q8_0/q4_0 for the KV cache shift, and 32-bit row index math in kernel_fwht (#35030))
- **Scope:** `common/`, covering the `llama-common` library target
- **Commits measured:** 149
- **Call backend:** tree-sitter

### File Include Complexity Over Commits

![](complexity-common-file.png)

### Direct Call Complexity Over Commits

![](complexity-common-function.png)

### File Include C(files)/N Over Commits

![](complexity-common-file-normalized.png)

### Direct Call C(calls)/N Over Commits

![](complexity-common-function-normalized.png)

Data: [complexity-common.csv](complexity-common.csv)


## tools/server

- **Commit:** [b580dc1](https://github.com/ggml-org/llama.cpp/commit/b580dc116e822c85138c7dfcfc396ec60645cb23) (opencl: add CPY f32 -> q8_0/q4_0 for the KV cache shift, and 32-bit row index math in kernel_fwht (#35030))
- **Scope:** `tools/server/`, covering `server-context`, `llama-server-impl`, and `llama-server`
- **Commits measured:** 149
- **Call backend:** tree-sitter

### File Include Complexity Over Commits

![](complexity-server-file.png)

### Direct Call Complexity Over Commits

![](complexity-server-function.png)

### File Include C(files)/N Over Commits

![](complexity-server-file-normalized.png)

### Direct Call C(calls)/N Over Commits

![](complexity-server-function-normalized.png)

Data: [complexity-server.csv](complexity-server.csv)

## Definitions

These are graph-level structural metrics, not per-function McCabe branch counts. See the [code-stats metric definitions](https://github.com/ggerganov/code-stats/blob/master/docs/metrics.md) for scope and formula details.

C(files)/N is file complexity divided by file graph nodes; C(calls)/N is direct-call complexity divided by call graph nodes.

Tree-sitter call resolution is syntactic and approximate; the optional libclang backend uses semantic analysis.
