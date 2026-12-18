# llama.cpp Compile Times

Auto-generated on 2026-12-18 03:39:00 UTC

## Configuration

- **Commit:** [0e66cad](https://github.com/ggml-org/llama.cpp/commit/0e66cad) (sycl: Delay recording graph until it is likely to pay off (#34145))
- **CMake flags:** `-DGGML_CCACHE=OFF -DGGML_METAL=OFF -DLLAMA_BUILD_TESTS=ON -DLLAMA_BUILD_EXAMPLES=OFF -DLLAMA_BUILD_UI=OFF -DCMAKE_DISABLE_PRECOMPILE_HEADERS=ON`
- **Files measured:** 272

## Compile Times Over Commits

![](compile-times.png)

## Cumulative Times by Directory

| Directory | Time |
|-----------|------|
| [ggml/](https://github.com/ggml-org/llama.cpp/tree/0e66cad/ggml)     | 32.6s     |
| [src/](https://github.com/ggml-org/llama.cpp/tree/0e66cad/src)      | 45.3s      |
| [common/](https://github.com/ggml-org/llama.cpp/tree/0e66cad/common)   | 66.0s    |
| [tools/](https://github.com/ggml-org/llama.cpp/tree/0e66cad/tools)    | 59.7s    |
| [tests/](https://github.com/ggml-org/llama.cpp/tree/0e66cad/tests)   | 92.5s    |

## Compile Times by Directory

### ggml/

| Time | File |
|------|------|
| 5.1s | [ggml/src/ggml-cpu/ops.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/ggml/src/ggml-cpu/ops.cpp) |
| 3.2s | [ggml/src/ggml-quants.c](https://github.com/ggml-org/llama.cpp/blob/0e66cad/ggml/src/ggml-quants.c) |
| 2.8s | [ggml/src/ggml-cpu/repack.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/ggml/src/ggml-cpu/repack.cpp) |
| 1.9s | [ggml/src/ggml-cpu/binary-ops.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/ggml/src/ggml-cpu/binary-ops.cpp) |
| 1.9s | [ggml/src/ggml-cpu/unary-ops.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/ggml/src/ggml-cpu/unary-ops.cpp) |
| 1.7s | [ggml/src/gguf.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/ggml/src/gguf.cpp) |
| 1.7s | [ggml/src/ggml-backend-meta.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/ggml/src/ggml-backend-meta.cpp) |
| 1.5s | [ggml/src/ggml-backend.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/ggml/src/ggml-backend.cpp) |
| 1.3s | [ggml/src/ggml-cpu/llamafile/sgemm.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/ggml/src/ggml-cpu/llamafile/sgemm.cpp) |
| 1.1s | [ggml/src/ggml-cpu/vec.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/ggml/src/ggml-cpu/vec.cpp) |
| 1.0s | [ggml/src/ggml-cpu/quants.c](https://github.com/ggml-org/llama.cpp/blob/0e66cad/ggml/src/ggml-cpu/quants.c) |
| 0.8s | [ggml/src/ggml-cpu/ggml-cpu.c](https://github.com/ggml-org/llama.cpp/blob/0e66cad/ggml/src/ggml-cpu/ggml-cpu.c) |
| 0.8s | [ggml/src/ggml.c](https://github.com/ggml-org/llama.cpp/blob/0e66cad/ggml/src/ggml.c) |
| 0.8s | [ggml/src/ggml-cpu/arch/arm/repack.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/ggml/src/ggml-cpu/arch/arm/repack.cpp) |
| 0.8s | [ggml/src/ggml-opt.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/ggml/src/ggml-opt.cpp) |
| 0.6s | [ggml/src/ggml-cpu/ggml-cpu.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/ggml/src/ggml-cpu/ggml-cpu.cpp) |
| 0.6s | [ggml/src/ggml-blas/ggml-blas.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/ggml/src/ggml-blas/ggml-blas.cpp) |
| 0.5s | [ggml/src/ggml-cpu/amx/amx.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/ggml/src/ggml-cpu/amx/amx.cpp) |
| 0.5s | [ggml/src/ggml-cpu/amx/mmq.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/ggml/src/ggml-cpu/amx/mmq.cpp) |
| 0.4s | [ggml/src/ggml-cpu/tiled/tiled.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/ggml/src/ggml-cpu/tiled/tiled.cpp) |
| 0.4s | [ggml/src/ggml-cpu/traits.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/ggml/src/ggml-cpu/traits.cpp) |
| 0.4s | [ggml/src/ggml-cpu/arch/arm/quants.c](https://github.com/ggml-org/llama.cpp/blob/0e66cad/ggml/src/ggml-cpu/arch/arm/quants.c) |
| 0.4s | [ggml/src/ggml-backend-reg.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/ggml/src/ggml-backend-reg.cpp) |
| 0.3s | [ggml/src/ggml.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/ggml/src/ggml.cpp) |
| 0.3s | [ggml/src/ggml-threading.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/ggml/src/ggml-threading.cpp) |
| 0.2s | [ggml/src/ggml-alloc.c](https://github.com/ggml-org/llama.cpp/blob/0e66cad/ggml/src/ggml-alloc.c) |
| 0.2s | [ggml/src/ggml-backend-dl.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/ggml/src/ggml-backend-dl.cpp) |
| 0.2s | [ggml/src/ggml-cpu/tiled/tiled-kernel.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/ggml/src/ggml-cpu/tiled/tiled-kernel.cpp) |
| 0.0s | [ggml/src/ggml-cpu/hbm.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/ggml/src/ggml-cpu/hbm.cpp) |

### src/

| Time | File |
|------|------|
| 3.0s | [src/llama-quant.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/src/llama-quant.cpp) |
| 2.8s | [src/llama-model.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/src/llama-model.cpp) |
| 2.2s | [src/llama-kv-cache.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/src/llama-kv-cache.cpp) |
| 2.1s | [src/unicode.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/src/unicode.cpp) |
| 1.8s | [src/llama-vocab.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/src/llama-vocab.cpp) |
| 1.7s | [src/llama-moe-cache.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/src/llama-moe-cache.cpp) |
| 1.6s | [src/llama-model-loader.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/src/llama-model-loader.cpp) |
| 1.6s | [src/unicode-data.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/src/unicode-data.cpp) |
| 1.4s | [src/llama-grammar.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/src/llama-grammar.cpp) |
| 1.4s | [src/llama-context.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/src/llama-context.cpp) |
| 1.3s | [src/llama-kv-cache-dsv4.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/src/llama-kv-cache-dsv4.cpp) |
| 1.2s | build/src/CMakeFiles/llama.dir/Unity/unity_7_cxx.cxx |
| 1.2s | build/src/CMakeFiles/llama.dir/Unity/unity_2_cxx.cxx |
| 1.1s | [src/llama-graph.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/src/llama-graph.cpp) |
| 1.1s | build/src/CMakeFiles/llama.dir/Unity/unity_8_cxx.cxx |
| 1.0s | [src/llama-sampler.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/src/llama-sampler.cpp) |
| 1.0s | build/src/CMakeFiles/llama.dir/Unity/unity_5_cxx.cxx |
| 0.9s | build/src/CMakeFiles/llama.dir/Unity/unity_10_cxx.cxx |
| 0.9s | [src/llama-memory-hybrid-idx.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/src/llama-memory-hybrid-idx.cpp) |
| 0.8s | [src/llama-batch.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/src/llama-batch.cpp) |
| 0.8s | build/src/CMakeFiles/llama.dir/Unity/unity_4_cxx.cxx |
| 0.8s | build/src/CMakeFiles/llama.dir/Unity/unity_3_cxx.cxx |
| 0.8s | build/src/CMakeFiles/llama.dir/Unity/unity_9_cxx.cxx |
| 0.7s | build/src/CMakeFiles/llama.dir/Unity/unity_6_cxx.cxx |
| 0.7s | build/src/CMakeFiles/llama.dir/Unity/unity_1_cxx.cxx |
| 0.7s | build/src/CMakeFiles/llama.dir/Unity/unity_11_cxx.cxx |
| 0.6s | build/src/CMakeFiles/llama.dir/Unity/unity_12_cxx.cxx |
| 0.6s | [src/llama-memory-recurrent.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/src/llama-memory-recurrent.cpp) |
| 0.6s | build/src/CMakeFiles/llama.dir/Unity/unity_0_cxx.cxx |
| 0.6s | [src/llama-adapter.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/src/llama-adapter.cpp) |
| 0.5s | [src/llama-model-saver.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/src/llama-model-saver.cpp) |
| 0.5s | [src/llama-memory-hybrid-iswa.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/src/llama-memory-hybrid-iswa.cpp) |
| 0.5s | [src/llama.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/src/llama.cpp) |
| 0.5s | [src/llama-chat.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/src/llama-chat.cpp) |
| 0.4s | [src/llama-kv-cache-msa.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/src/llama-kv-cache-msa.cpp) |
| 0.4s | [src/llama-memory-hybrid.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/src/llama-memory-hybrid.cpp) |
| 0.4s | [src/llama-kv-cache-iswa.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/src/llama-kv-cache-iswa.cpp) |
| 0.4s | [src/llama-kv-cache-dsa-iswa.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/src/llama-kv-cache-dsa-iswa.cpp) |
| 0.4s | [src/llama-kv-cache-dsa.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/src/llama-kv-cache-dsa.cpp) |
| 0.3s | [src/llama-arch.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/src/llama-arch.cpp) |
| 0.3s | [src/llama-mmap.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/src/llama-mmap.cpp) |
| 0.3s | [src/llama-mmap.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/src/llama-mmap.cpp) |
| 0.3s | [src/llama-memory.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/src/llama-memory.cpp) |
| 0.2s | [src/llama-impl.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/src/llama-impl.cpp) |
| 0.2s | [src/llama-impl.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/src/llama-impl.cpp) |
| 0.1s | [src/llama-io.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/src/llama-io.cpp) |
| 0.1s | [src/llama-cparams.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/src/llama-cparams.cpp) |
| 0.1s | [src/llama-hparams.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/src/llama-hparams.cpp) |

### common/

| Time | File |
|------|------|
| 4.2s | [common/arg.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/arg.cpp) |
| 2.7s | [common/jinja/value.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/jinja/value.cpp) |
| 2.4s | [common/chat.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/chat.cpp) |
| 2.2s | [common/peg-parser.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/peg-parser.cpp) |
| 2.1s | [common/chat-diff-analyzer.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/chat-diff-analyzer.cpp) |
| 1.8s | [common/download.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/download.cpp) |
| 1.8s | [common/speculative.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/speculative.cpp) |
| 1.7s | [common/preset.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/preset.cpp) |
| 1.5s | [common/json.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/json.cpp) |
| 1.5s | [common/chat-peg-parser.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/chat-peg-parser.cpp) |
| 1.5s | [common/json-schema-to-grammar.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/json-schema-to-grammar.cpp) |
| 1.5s | [common/common.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/common.cpp) |
| 1.4s | [common/chat-auto-parser-generator.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/chat-auto-parser-generator.cpp) |
| 1.3s | [common/parsers/gemma4.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/parsers/gemma4.cpp) |
| 1.2s | [common/jinja/caps.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/jinja/caps.cpp) |
| 1.2s | [common/parsers/muse-spark.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/parsers/muse-spark.cpp) |
| 1.2s | [common/parsers/olala.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/parsers/olala.cpp) |
| 1.1s | [common/parsers/deepseek.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/parsers/deepseek.cpp) |
| 1.1s | [common/parsers/ling3.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/parsers/ling3.cpp) |
| 1.1s | [common/jinja/runtime.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/jinja/runtime.cpp) |
| 1.1s | [common/parsers/gpt-oss.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/parsers/gpt-oss.cpp) |
| 1.1s | [common/parsers/qwen3-coder.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/parsers/qwen3-coder.cpp) |
| 1.1s | [common/parsers/kimi-k3.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/parsers/kimi-k3.cpp) |
| 1.0s | [common/parsers/muse-glimmer.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/parsers/muse-glimmer.cpp) |
| 1.0s | [common/parsers/minimax-m3.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/parsers/minimax-m3.cpp) |
| 1.0s | [common/chat-tts-norm.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/chat-tts-norm.cpp) |
| 1.0s | [common/parsers/k2-horizon.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/parsers/k2-horizon.cpp) |
| 1.0s | [common/parsers/harmony-xml.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/parsers/harmony-xml.cpp) |
| 1.0s | [common/parsers/gigachat-v3.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/parsers/gigachat-v3.cpp) |
| 0.9s | [common/parsers/inkling.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/parsers/inkling.cpp) |
| 0.9s | [common/parsers/apertus.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/parsers/apertus.cpp) |
| 0.9s | [common/parsers/lfm2.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/parsers/lfm2.cpp) |
| 0.9s | [common/parsers/minicpm5.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/parsers/minicpm5.cpp) |
| 0.9s | [common/hf-cache.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/hf-cache.cpp) |
| 0.9s | [common/jinja/parser.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/jinja/parser.cpp) |
| 0.9s | [common/parsers/llm-jp-harmony.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/parsers/llm-jp-harmony.cpp) |
| 0.9s | [common/sampling.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/sampling.cpp) |
| 0.8s | [common/parsers/kimi-k2.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/parsers/kimi-k2.cpp) |
| 0.8s | [common/parsers/cohere2moe.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/parsers/cohere2moe.cpp) |
| 0.8s | [common/parsers/ministral3.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/parsers/ministral3.cpp) |
| 0.8s | [common/parsers/functionary-v3-2.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/parsers/functionary-v3-2.cpp) |
| 0.7s | [common/parsers/translate-gemma.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/parsers/translate-gemma.cpp) |
| 0.7s | [common/debug.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/debug.cpp) |
| 0.7s | [common/parsers/parsers.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/parsers/parsers.cpp) |
| 0.7s | [common/chat-auto-parser-helpers.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/chat-auto-parser-helpers.cpp) |
| 0.7s | [common/fit.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/fit.cpp) |
| 0.6s | [common/json-schema.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/json-schema.cpp) |
| 0.5s | [common/jinja/lexer.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/jinja/lexer.cpp) |
| 0.4s | [common/reasoning-budget.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/reasoning-budget.cpp) |
| 0.4s | [common/console.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/console.cpp) |
| 0.4s | [common/trie.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/trie.cpp) |
| 0.4s | [common/jinja/string.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/jinja/string.cpp) |
| 0.4s | [common/imatrix-loader.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/imatrix-loader.cpp) |
| 0.4s | [common/ngram-cache.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/ngram-cache.cpp) |
| 0.3s | [common/log.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/log.cpp) |
| 0.3s | [common/ngram-map.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/ngram-map.cpp) |
| 0.2s | [common/file-lock.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/file-lock.cpp) |
| 0.2s | [common/llguidance.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/llguidance.cpp) |
| 0.2s | [common/subproc.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/subproc.cpp) |
| 0.2s | [common/unicode.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/unicode.cpp) |
| 0.1s | [common/ngram-mod.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/common/ngram-mod.cpp) |

### tools/

| Time | File |
|------|------|
| 3.5s | [tools/server/server-context.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/server/server-context.cpp) |
| 3.5s | [tools/server/server-models.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/server/server-models.cpp) |
| 2.8s | [tools/mtmd/mtmd-model.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/mtmd/mtmd-model.cpp) |
| 2.7s | [tools/server/server-tools.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/server/server-tools.cpp) |
| 2.3s | [tools/server/server-decision.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/server/server-decision.cpp) |
| 2.2s | [tools/mtmd/mtmd-helper.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/mtmd/mtmd-helper.cpp) |
| 2.1s | [tools/mtmd/mtmd.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/mtmd/mtmd.cpp) |
| 2.0s | [tools/mtmd/mtmd-helper-gen.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/mtmd/mtmd-helper-gen.cpp) |
| 2.0s | [tools/llama-bench/llama-bench.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/llama-bench/llama-bench.cpp) |
| 1.8s | [tools/server/server.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/server/server.cpp) |
| 1.8s | [tools/server/server-common.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/server/server-common.cpp) |
| 1.8s | [tools/server/server-realtime.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/server/server-realtime.cpp) |
| 1.7s | [tools/server/server-task.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/server/server-task.cpp) |
| 1.7s | [tools/imatrix/imatrix.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/imatrix/imatrix.cpp) |
| 1.5s | [tools/server/server-service.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/server/server-service.cpp) |
| 1.5s | [tools/mtmd/mtmd-subcontext.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/mtmd/mtmd-subcontext.cpp) |
| 1.3s | [tools/server/server-slot-sched.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/server/server-slot-sched.cpp) |
| 1.3s | [tools/cli/cli-context.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/cli/cli-context.cpp) |
| 1.3s | [tools/server/server-queue.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/server/server-queue.cpp) |
| 1.3s | [tools/server/server-schema.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/server/server-schema.cpp) |
| 1.1s | [tools/server/server-models-sched.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/server/server-models-sched.cpp) |
| 1.0s | [tools/server/server-chat.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/server/server-chat.cpp) |
| 1.0s | [tools/server/server-mcp.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/server/server-mcp.cpp) |
| 1.0s | [tools/perplexity/perplexity.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/perplexity/perplexity.cpp) |
| 1.0s | [tools/mtmd/mtmd-audio.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/mtmd/mtmd-audio.cpp) |
| 0.9s | [tools/server/server-stream.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/server/server-stream.cpp) |
| 0.9s | [tools/mtmd/mtmd-image.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/mtmd/mtmd-image.cpp) |
| 0.9s | [tools/completion/completion.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/completion/completion.cpp) |
| 0.8s | [tools/mtmd/mtmd-cli.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/mtmd/mtmd-cli.cpp) |
| 0.7s | [tools/quantize/quantize.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/quantize/quantize.cpp) |
| 0.6s | [tools/cli/cli.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/cli/cli.cpp) |
| 0.6s | [tools/cli/cli-client.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/cli/cli-client.cpp) |
| 0.6s | [tools/server/server-connect.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/server/server-connect.cpp) |
| 0.6s | [tools/tts/tts.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/tts/tts.cpp) |
| 0.6s | [tools/cvector-generator/cvector-generator.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/cvector-generator/cvector-generator.cpp) |
| 0.6s | [tools/mtmd/mtmd-graph.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/mtmd/mtmd-graph.cpp) |
| 0.5s | [tools/server/server-http.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/server/server-http.cpp) |
| 0.5s | [tools/export-lora/export-lora.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/export-lora/export-lora.cpp) |
| 0.4s | [tools/mtmd/debug/mtmd-debug.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/mtmd/debug/mtmd-debug.cpp) |
| 0.4s | [tools/results/results.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/results/results.cpp) |
| 0.4s | [tools/batched-bench/batched-bench.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/batched-bench/batched-bench.cpp) |
| 0.3s | [tools/fit-params/fit-params.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/fit-params/fit-params.cpp) |
| 0.3s | [tools/tokenize/tokenize.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/tokenize/tokenize.cpp) |
| 0.3s | [tools/gguf-split/gguf-split.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/gguf-split/gguf-split.cpp) |
| 0.3s | [tools/mtmd/mtmd-helper-video-ffmpeg.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/mtmd/mtmd-helper-video-ffmpeg.cpp) |
| 0.1s | [tools/mtmd/deprecation-warning.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/mtmd/deprecation-warning.cpp) |
| 0.1s | [tools/mtmd/deprecation-warning.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/mtmd/deprecation-warning.cpp) |
| 0.1s | [tools/mtmd/deprecation-warning.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/mtmd/deprecation-warning.cpp) |
| 0.1s | [tools/mtmd/deprecation-warning.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/mtmd/deprecation-warning.cpp) |
| 0.0s | [tools/server/main.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/server/main.cpp) |
| 0.0s | [tools/quantize/main.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/quantize/main.cpp) |
| 0.0s | [tools/perplexity/main.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/perplexity/main.cpp) |
| 0.0s | [tools/llama-bench/main.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/llama-bench/main.cpp) |
| 0.0s | [tools/fit-params/main.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/fit-params/main.cpp) |
| 0.0s | [tools/completion/main.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/completion/main.cpp) |
| 0.0s | [tools/cli/main.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/cli/main.cpp) |
| 0.0s | [tools/batched-bench/main.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tools/batched-bench/main.cpp) |

### tests/

| Time | File |
|------|------|
| 15.1s | [tests/test-chat.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-chat.cpp) |
| 10.1s | [tests/test-backend-ops.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-backend-ops.cpp) |
| 4.3s | [tests/test-jinja.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-jinja.cpp) |
| 3.4s | [tests/test-server-component.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-server-component.cpp) |
| 3.4s | [tests/test-mtmd-model.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-mtmd-model.cpp) |
| 2.9s | [tests/test-chat-auto-parser.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-chat-auto-parser.cpp) |
| 2.7s | [tests/test-chat-peg-parser.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-chat-peg-parser.cpp) |
| 2.7s | [tests/test-quantize-target.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-quantize-target.cpp) |
| 2.4s | [tests/peg-parser/test-gbnf-generation.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/peg-parser/test-gbnf-generation.cpp) |
| 2.3s | [tests/test-mtmd-impl.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-mtmd-impl.cpp) |
| 2.1s | [tests/peg-parser/test-basic.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/peg-parser/test-basic.cpp) |
| 1.9s | [tests/test-batch-alloc.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-batch-alloc.cpp) |
| 1.8s | [tests/test-model-resolution.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-model-resolution.cpp) |
| 1.8s | [tests/peg-parser/test-unicode.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/peg-parser/test-unicode.cpp) |
| 1.5s | [tests/test-llama-archs.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-llama-archs.cpp) |
| 1.4s | [tests/peg-parser/test-python-dict-parser.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/peg-parser/test-python-dict-parser.cpp) |
| 1.4s | [tests/gguf-model-data.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/gguf-model-data.cpp) |
| 1.4s | [tests/test-json-schema.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-json-schema.cpp) |
| 1.1s | [tests/test-moe-cache-ops.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-moe-cache-ops.cpp) |
| 1.1s | [tests/peg-parser/test-json-parser.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/peg-parser/test-json-parser.cpp) |
| 1.1s | [tests/test-backend-sampler.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-backend-sampler.cpp) |
| 1.0s | [tests/test-chat-template.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-chat-template.cpp) |
| 0.9s | [tests/test-llama-context.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-llama-context.cpp) |
| 0.9s | [tests/test-peg-parser.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-peg-parser.cpp) |
| 0.9s | [tests/test-grammar-integration.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-grammar-integration.cpp) |
| 0.9s | [tests/test-chat-analysis.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-chat-analysis.cpp) |
| 0.8s | [tests/test-fp8.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-fp8.cpp) |
| 0.8s | [tests/test-quantize-stats.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-quantize-stats.cpp) |
| 0.8s | [tests/llama-context/test-util.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/llama-context/test-util.cpp) |
| 0.8s | [tests/test-backend-sched.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-backend-sched.cpp) |
| 0.8s | [tests/test-json-schema-to-grammar.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-json-schema-to-grammar.cpp) |
| 0.7s | [tests/llama-context/test-runner.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/llama-context/test-runner.cpp) |
| 0.7s | [tests/test-unicode.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-unicode.cpp) |
| 0.6s | [tests/test-arg-parser.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-arg-parser.cpp) |
| 0.6s | [tests/test-fusion.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-fusion.cpp) |
| 0.6s | [tests/test-llama-mmap.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-llama-mmap.cpp) |
| 0.6s | [tests/llama-context/cases-kv.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/llama-context/cases-kv.cpp) |
| 0.5s | [tests/test-backend-allreduce.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-backend-allreduce.cpp) |
| 0.5s | [tests/test-kv-cache.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-kv-cache.cpp) |
| 0.5s | [tests/test-alloc.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-alloc.cpp) |
| 0.5s | [tests/test-export-graph-ops.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-export-graph-ops.cpp) |
| 0.5s | [tests/test-speculative-rejection-sampling.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-speculative-rejection-sampling.cpp) |
| 0.5s | [tests/test-gguf.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-gguf.cpp) |
| 0.5s | [tests/test-quant-type-selection.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-quant-type-selection.cpp) |
| 0.4s | [tests/test-thread-safety.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-thread-safety.cpp) |
| 0.4s | [tests/llama-context/cases-rs.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/llama-context/cases-rs.cpp) |
| 0.4s | [tests/test-tokenizer-0.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-tokenizer-0.cpp) |
| 0.4s | [tests/test-opt.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-opt.cpp) |
| 0.4s | [tests/test-reasoning-budget.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-reasoning-budget.cpp) |
| 0.4s | [tests/test-llama-grammar.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-llama-grammar.cpp) |
| 0.3s | [tests/test-grammar-parser.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-grammar-parser.cpp) |
| 0.3s | [tests/test-tokenizer-1-spm.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-tokenizer-1-spm.cpp) |
| 0.3s | [tests/test-sampling.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-sampling.cpp) |
| 0.3s | [tests/llama-context/test-case.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/llama-context/test-case.cpp) |
| 0.3s | [tests/test-backend-tensor.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-backend-tensor.cpp) |
| 0.3s | [tests/test-tokenizer-1-bpe.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-tokenizer-1-bpe.cpp) |
| 0.3s | [tests/test-quantize-perf.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-quantize-perf.cpp) |
| 0.2s | [tests/test-quantize-fns.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-quantize-fns.cpp) |
| 0.2s | [tests/test-gbnf-validator.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-gbnf-validator.cpp) |
| 0.2s | [tests/llama-context/test-log.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/llama-context/test-log.cpp) |
| 0.2s | [tests/test-rset-release.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-rset-release.cpp) |
| 0.2s | [tests/test-autorelease.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-autorelease.cpp) |
| 0.2s | [tests/test-model-load-cancel.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-model-load-cancel.cpp) |
| 0.2s | [tests/test-barrier.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-barrier.cpp) |
| 0.2s | [tests/test-sleep.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-sleep.cpp) |
| 0.2s | [tests/test-rope.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-rope.cpp) |
| 0.2s | [tests/test-log.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-log.cpp) |
| 0.1s | [tests/test-gguf-model-data.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-gguf-model-data.cpp) |
| 0.1s | [tests/test-gelu-quick.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-gelu-quick.cpp) |
| 0.1s | [tests/peg-parser/simple-tokenize.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/peg-parser/simple-tokenize.cpp) |
| 0.1s | [tests/peg-parser/simple-tokenize.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/peg-parser/simple-tokenize.cpp) |
| 0.1s | [tests/test-col2im-1d.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-col2im-1d.cpp) |
| 0.1s | [tests/test-conv-1d.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-conv-1d.cpp) |
| 0.0s | [tests/test-tiled-mulmat.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-tiled-mulmat.cpp) |
| 0.0s | [tests/test-host-buffer-release.cpp](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-host-buffer-release.cpp) |
| 0.0s | [tests/test-mtmd-c-api.c](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-mtmd-c-api.c) |
| 0.0s | [tests/test-c.c](https://github.com/ggml-org/llama.cpp/blob/0e66cad/tests/test-c.c) |

