# llama.cpp Complexity

Auto-generated on 2027-01-02 04:00:33 UTC

## Current Metrics

| Target | File nodes | C(files) | Call nodes | C(calls) |
| --- | ---: | ---: | ---: | ---: |
| ggml-base | 25 | 41 | 1001 | 1188 |
| llama | 276 | 278 | 3118 | 8009 |
| llama-common | 112 | 191 | 1654 | 3166 |
| server-context | 67 | 126 | 846 | 1087 |

## ggml-base

- **Commit:** [1642219](https://github.com/ggml-org/llama.cpp/commit/1642219b9d39a152f273ed18627efc509affa075) (gguf-py : check all four tensor dimensions in the PTQ1_0 CLI round trip (#36525))
- **Scope:** CMake target `ggml-base`; sources and include paths discovered from the CMake File API
- **Commits measured:** 158
- **Call backend:** tree-sitter

### File and Direct Call Complexity Over Commits

![](complexity-ggml-base-combined.png)

Data: [complexity-ggml-base.csv](complexity-ggml-base.csv)


## llama

- **Commit:** [1642219](https://github.com/ggml-org/llama.cpp/commit/1642219b9d39a152f273ed18627efc509affa075) (gguf-py : check all four tensor dimensions in the PTQ1_0 CLI round trip (#36525))
- **Scope:** CMake target `llama`; sources and include paths discovered from the CMake File API
- **Commits measured:** 158
- **Call backend:** tree-sitter

### File and Direct Call Complexity Over Commits

![](complexity-combined.png)

Data: [complexity.csv](complexity.csv)


## llama-common

- **Commit:** [1642219](https://github.com/ggml-org/llama.cpp/commit/1642219b9d39a152f273ed18627efc509affa075) (gguf-py : check all four tensor dimensions in the PTQ1_0 CLI round trip (#36525))
- **Scope:** CMake target `llama-common`; sources and include paths discovered from the CMake File API
- **Commits measured:** 158
- **Call backend:** tree-sitter

### File and Direct Call Complexity Over Commits

![](complexity-common-combined.png)

Data: [complexity-common.csv](complexity-common.csv)


## server-context

- **Commit:** [1642219](https://github.com/ggml-org/llama.cpp/commit/1642219b9d39a152f273ed18627efc509affa075) (gguf-py : check all four tensor dimensions in the PTQ1_0 CLI round trip (#36525))
- **Scope:** CMake target `server-context`; sources and include paths discovered from the CMake File API
- **Commits measured:** 158
- **Call backend:** tree-sitter

### File and Direct Call Complexity Over Commits

![](complexity-server-combined.png)

Data: [complexity-server.csv](complexity-server.csv)

## Definitions

These are graph-level structural metrics, not per-function McCabe branch counts. See the [code-stats metric definitions](https://github.com/ggerganov/code-stats/blob/master/docs/metrics.md) for scope and formula details.

File and direct-call plots use independent left and right y axes.

Tree-sitter call resolution is syntactic and approximate; the optional libclang backend uses semantic analysis.
