# llama.cpp TODO Comments

Auto-generated on 2026-12-20 04:21:50 UTC

## Configuration

- **Commit:** [3e09b63](https://github.com/ggml-org/llama.cpp/commit/3e09b63) (sycl: add pragma to suppress compiler warning (#35186))
- **Markers counted:** TODO FIXME XXX HACK
- **Excluded:** vendored code (`vendor/`, `vendors/`, `3rdparty/`), docs (`*.md`, `*.rst`), CI config (`*.yml`, `*.yaml`), assets (`*.json`, `*.lock`), text files except `CMakeLists.txt`
- **Total:** 899 in 318 files

## TODO Counts Over Commits

![](todo-counts.png)

## Totals by Directory

| Directory | TODO | FIXME | XXX | HACK | Total |
|-----------| ---| ---| ---| ---| ------|
| [ggml/](https://github.com/ggml-org/llama.cpp/tree/3e09b63/ggml) | 303 | 32 | 4 | 1 | 340 |
| [src/](https://github.com/ggml-org/llama.cpp/tree/3e09b63/src) | 188 | 18 | 0 | 0 | 206 |
| [common/](https://github.com/ggml-org/llama.cpp/tree/3e09b63/common) | 59 | 10 | 0 | 0 | 69 |
| [tools/](https://github.com/ggml-org/llama.cpp/tree/3e09b63/tools) | 145 | 2 | 0 | 1 | 148 |
| [tests/](https://github.com/ggml-org/llama.cpp/tree/3e09b63/tests) | 27 | 11 | 0 | 0 | 38 |
| [examples/](https://github.com/ggml-org/llama.cpp/tree/3e09b63/examples) | 10 | 1 | 0 | 0 | 11 |
| other | 83 | 4 | 0 | 0 | 87 |
| **Total** | 815 | 78 | 4 | 2 | 899 |

## TODOs by Directory

### ggml

| Count | File |
|-------|------|
| 21 | [ggml/src/ggml-cpu/ops.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-cpu/ops.cpp) |
| 19 | [ggml/src/ggml-cpu/repack.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-cpu/repack.cpp) |
| 18 | [ggml/src/ggml-cpu/ggml-cpu.c](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-cpu/ggml-cpu.c) |
| 15 | [ggml/src/ggml-cann/ggml-cann.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-cann/ggml-cann.cpp) |
| 14 | [ggml/include/ggml.h](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/include/ggml.h) |
| 14 | [ggml/src/ggml-backend-meta.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-backend-meta.cpp) |
| 14 | [ggml/src/ggml.c](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml.c) |
| 11 | [ggml/src/ggml-metal/ggml-metal-ops.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-metal/ggml-metal-ops.cpp) |
| 11 | [ggml/src/ggml-sycl/ggml-sycl.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-sycl/ggml-sycl.cpp) |
| 9 | [ggml/src/ggml-cuda/ggml-cuda.cu](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-cuda/ggml-cuda.cu) |
| 9 | [ggml/src/ggml-webgpu/ggml-webgpu.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-webgpu/ggml-webgpu.cpp) |
| 8 | [ggml/src/ggml-backend.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-backend.cpp) |
| 5 | [ggml/src/ggml-cpu/simd-mappings.h](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-cpu/simd-mappings.h) |
| 4 | [ggml/src/ggml-cann/aclnn_ops.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-cann/aclnn_ops.cpp) |
| 4 | [ggml/src/ggml-cuda/fattn-mma-f16.cuh](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-cuda/fattn-mma-f16.cuh) |
| 4 | [ggml/src/ggml-impl.h](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-impl.h) |
| 4 | [ggml/src/ggml-opencl/ggml-opencl.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-opencl/ggml-opencl.cpp) |
| 4 | [ggml/src/ggml-rpc/ggml-rpc.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-rpc/ggml-rpc.cpp) |
| 3 | [ggml/src/ggml-cpu/vec.h](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-cpu/vec.h) |
| 3 | [ggml/src/ggml-cuda/fattn-tile.cuh](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-cuda/fattn-tile.cuh) |
| 3 | [ggml/src/ggml-et/ggml-et.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-et/ggml-et.cpp) |
| 3 | [ggml/src/ggml-metal/ggml-metal-device.m](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-metal/ggml-metal-device.m) |
| 3 | [ggml/src/ggml-metal/kernels/misc.metal](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-metal/kernels/misc.metal) |
| 3 | [ggml/src/ggml-vulkan/ggml-vulkan.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-vulkan/ggml-vulkan.cpp) |
| 3 | [ggml/src/ggml-zdnn/utils.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-zdnn/utils.cpp) |
| 2 | [ggml/CMakeLists.txt](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/CMakeLists.txt) |
| 2 | [ggml/src/CMakeLists.txt](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/CMakeLists.txt) |
| 2 | [ggml/src/ggml-cpu/amx/mmq.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-cpu/amx/mmq.cpp) |
| 2 | [ggml/src/ggml-cpu/arch/wasm/quants.c](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-cpu/arch/wasm/quants.c) |
| 2 | [ggml/src/ggml-cpu/arch/x86/repack.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-cpu/arch/x86/repack.cpp) |
| 2 | [ggml/src/ggml-cpu/binary-ops.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-cpu/binary-ops.cpp) |
| 2 | [ggml/src/ggml-cpu/ggml-cpu-impl.h](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-cpu/ggml-cpu-impl.h) |
| 2 | [ggml/src/ggml-cpu/simd-gemm.h](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-cpu/simd-gemm.h) |
| 2 | [ggml/src/ggml-cpu/vec.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-cpu/vec.cpp) |
| 2 | [ggml/src/ggml-cuda/argsort.cu](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-cuda/argsort.cu) |
| 2 | [ggml/src/ggml-cuda/fattn-common.cuh](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-cuda/fattn-common.cuh) |
| 2 | [ggml/src/ggml-cuda/mmf.cuh](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-cuda/mmf.cuh) |
| 2 | [ggml/src/ggml-cuda/mmq-config.cuh](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-cuda/mmq-config.cuh) |
| 2 | [ggml/src/ggml-cuda/mmq.cu](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-cuda/mmq.cu) |
| 2 | [ggml/src/ggml-hexagon/htp/htp-ctx.h](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-hexagon/htp/htp-ctx.h) |
| 2 | [ggml/src/ggml-metal/ggml-metal-impl.h](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-metal/ggml-metal-impl.h) |
| 2 | [ggml/src/ggml-metal/kernels/fa_common.metal](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-metal/kernels/fa_common.metal) |
| 2 | [ggml/src/ggml-metal/kernels/wkv.metal](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-metal/kernels/wkv.metal) |
| 2 | [ggml/src/ggml-musa/CMakeLists.txt](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-musa/CMakeLists.txt) |
| 2 | [ggml/src/ggml-opencl/cl-common.h](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-opencl/cl-common.h) |
| 2 | [ggml/src/ggml-opencl/unpack.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-opencl/unpack.cpp) |
| 2 | [ggml/src/ggml-openvino/ggml-openvino-extra.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-openvino/ggml-openvino-extra.cpp) |
| 2 | [ggml/src/ggml-openvino/utils.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-openvino/utils.cpp) |
| 2 | [ggml/src/ggml-sycl/getrows.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-sycl/getrows.cpp) |
| 2 | [ggml/src/ggml-vulkan/vulkan-shaders/topk_nary_search.comp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-vulkan/vulkan-shaders/topk_nary_search.comp) |
| 2 | [ggml/src/ggml-webgpu/wgsl-shaders/flash_attn.wgsl](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-webgpu/wgsl-shaders/flash_attn.wgsl) |
| 1 | [ggml/include/ggml-backend.h](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/include/ggml-backend.h) |
| 1 | [ggml/include/ggml-metal.h](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/include/ggml-metal.h) |
| 1 | [ggml/include/ggml-opt.h](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/include/ggml-opt.h) |
| 1 | [ggml/src/ggml-alloc.c](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-alloc.c) |
| 1 | [ggml/src/ggml-backend-impl.h](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-backend-impl.h) |
| 1 | [ggml/src/ggml-backend-reg.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-backend-reg.cpp) |
| 1 | [ggml/src/ggml-blas/ggml-blas.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-blas/ggml-blas.cpp) |
| 1 | [ggml/src/ggml-cann/common.h](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-cann/common.h) |
| 1 | [ggml/src/ggml-common.h](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-common.h) |
| 1 | [ggml/src/ggml-cpu/CMakeLists.txt](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-cpu/CMakeLists.txt) |
| 1 | [ggml/src/ggml-cpu/amx/common.h](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-cpu/amx/common.h) |
| 1 | [ggml/src/ggml-cpu/arch/loongarch/quants.c](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-cpu/arch/loongarch/quants.c) |
| 1 | [ggml/src/ggml-cpu/arch/x86/cpu-feats.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-cpu/arch/x86/cpu-feats.cpp) |
| 1 | [ggml/src/ggml-cpu/arch/x86/quants.c](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-cpu/arch/x86/quants.c) |
| 1 | [ggml/src/ggml-cpu/common.h](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-cpu/common.h) |
| 1 | [ggml/src/ggml-cpu/ggml-cpu.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-cpu/ggml-cpu.cpp) |
| 1 | [ggml/src/ggml-cpu/llamafile/sgemm.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-cpu/llamafile/sgemm.cpp) |
| 1 | [ggml/src/ggml-cpu/ops.h](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-cpu/ops.h) |
| 1 | [ggml/src/ggml-cpu/quants.c](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-cpu/quants.c) |
| 1 | [ggml/src/ggml-cpu/spacemit/ime2_kernels.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-cpu/spacemit/ime2_kernels.cpp) |
| 1 | [ggml/src/ggml-cpu/tiled/tiled.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-cpu/tiled/tiled.cpp) |
| 1 | [ggml/src/ggml-cpu/unary-ops.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-cpu/unary-ops.cpp) |
| 1 | [ggml/src/ggml-cuda/convert.cuh](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-cuda/convert.cuh) |
| 1 | [ggml/src/ggml-cuda/cumsum.cu](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-cuda/cumsum.cu) |
| 1 | [ggml/src/ggml-cuda/fattn-vec-quant.cuh](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-cuda/fattn-vec-quant.cuh) |
| 1 | [ggml/src/ggml-cuda/fp8.cu](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-cuda/fp8.cu) |
| 1 | [ggml/src/ggml-cuda/fusion.cu](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-cuda/fusion.cu) |
| 1 | [ggml/src/ggml-cuda/gated_delta_net.cu](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-cuda/gated_delta_net.cu) |
| 1 | [ggml/src/ggml-cuda/graph.cuh](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-cuda/graph.cuh) |
| 1 | [ggml/src/ggml-cuda/lightning-indexer.cu](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-cuda/lightning-indexer.cu) |
| 1 | [ggml/src/ggml-cuda/mm.cu](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-cuda/mm.cu) |
| 1 | [ggml/src/ggml-cuda/mmf.cu](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-cuda/mmf.cu) |
| 1 | [ggml/src/ggml-cuda/mmq.cuh](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-cuda/mmq.cuh) |
| 1 | [ggml/src/ggml-cuda/mmvf.cu](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-cuda/mmvf.cu) |
| 1 | [ggml/src/ggml-cuda/softmax.cu](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-cuda/softmax.cu) |
| 1 | [ggml/src/ggml-cuda/ssm-scan.cu](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-cuda/ssm-scan.cu) |
| 1 | [ggml/src/ggml-cuda/top-k.cu](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-cuda/top-k.cu) |
| 1 | [ggml/src/ggml-cuda/vecdotq.cuh](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-cuda/vecdotq.cuh) |
| 1 | [ggml/src/ggml-et/et-kernels/CMakeLists.txt](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-et/et-kernels/CMakeLists.txt) |
| 1 | [ggml/src/ggml-et/et-kernels/src/get_rows_f32.c](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-et/et-kernels/src/get_rows_f32.c) |
| 1 | [ggml/src/ggml-et/et-kernels/src/rms_norm_f32.c](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-et/et-kernels/src/rms_norm_f32.c) |
| 1 | [ggml/src/ggml-et/et-kernels/src/solve_tri_f32.c](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-et/et-kernels/src/solve_tri_f32.c) |
| 1 | [ggml/src/ggml-et/et-kernels/src/ssm_conv_f32.c](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-et/et-kernels/src/ssm_conv_f32.c) |
| 1 | [ggml/src/ggml-hexagon/htp/dma-queue.h](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-hexagon/htp/dma-queue.h) |
| 1 | [ggml/src/ggml-hip/CMakeLists.txt](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-hip/CMakeLists.txt) |
| 1 | [ggml/src/ggml-metal/ggml-metal-context.m](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-metal/ggml-metal-context.m) |
| 1 | [ggml/src/ggml-metal/ggml-metal-device.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-metal/ggml-metal-device.cpp) |
| 1 | [ggml/src/ggml-metal/kernels/conv.metal](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-metal/kernels/conv.metal) |
| 1 | [ggml/src/ggml-metal/kernels/fa_f16.metal](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-metal/kernels/fa_f16.metal) |
| 1 | [ggml/src/ggml-metal/kernels/reduce.metal](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-metal/kernels/reduce.metal) |
| 1 | [ggml/src/ggml-musa/mudnn.cu](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-musa/mudnn.cu) |
| 1 | [ggml/src/ggml-opencl/kernels/mul_mv_q4_0_f32_1d_16x_flat.cl](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-opencl/kernels/mul_mv_q4_0_f32_1d_16x_flat.cl) |
| 1 | [ggml/src/ggml-opencl/kernels/mul_mv_q4_0_f32_1d_8x_flat.cl](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-opencl/kernels/mul_mv_q4_0_f32_1d_8x_flat.cl) |
| 1 | [ggml/src/ggml-opencl/kernels/mul_mv_q4_0_f32_8x_flat.cl](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-opencl/kernels/mul_mv_q4_0_f32_8x_flat.cl) |
| 1 | [ggml/src/ggml-opencl/ops/gated_delta_net.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-opencl/ops/gated_delta_net.cpp) |
| 1 | [ggml/src/ggml-opencl/ops/mul_mat.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-opencl/ops/mul_mat.cpp) |
| 1 | [ggml/src/ggml-opencl/ops/mul_mat_id.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-opencl/ops/mul_mat_id.cpp) |
| 1 | [ggml/src/ggml-opencl/repack.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-opencl/repack.cpp) |
| 1 | [ggml/src/ggml-openvino/ggml-decoder.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-openvino/ggml-decoder.cpp) |
| 1 | [ggml/src/ggml-openvino/ggml-quants.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-openvino/ggml-quants.cpp) |
| 1 | [ggml/src/ggml-openvino/openvino/op/glu_geglu.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-openvino/openvino/op/glu_geglu.cpp) |
| 1 | [ggml/src/ggml-quants.c](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-quants.c) |
| 1 | [ggml/src/ggml-rpc/transport-apple.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-rpc/transport-apple.cpp) |
| 1 | [ggml/src/ggml-sycl/common.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-sycl/common.cpp) |
| 1 | [ggml/src/ggml-sycl/common.hpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-sycl/common.hpp) |
| 1 | [ggml/src/ggml-sycl/convert.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-sycl/convert.cpp) |
| 1 | [ggml/src/ggml-sycl/esimd.hpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-sycl/esimd.hpp) |
| 1 | [ggml/src/ggml-sycl/fattn-common.hpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-sycl/fattn-common.hpp) |
| 1 | [ggml/src/ggml-sycl/gated_delta_net.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-sycl/gated_delta_net.cpp) |
| 1 | [ggml/src/ggml-sycl/softmax.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-sycl/softmax.cpp) |
| 1 | [ggml/src/ggml-vulkan/ggml-vulkan-buffers.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-vulkan/ggml-vulkan-buffers.cpp) |
| 1 | [ggml/src/ggml-vulkan/ggml-vulkan-comm.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-vulkan/ggml-vulkan-comm.cpp) |
| 1 | [ggml/src/ggml-vulkan/vulkan-shaders/add.comp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-vulkan/vulkan-shaders/add.comp) |
| 1 | [ggml/src/ggml-vulkan/vulkan-shaders/flash_attn_mask_opt.comp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-vulkan/vulkan-shaders/flash_attn_mask_opt.comp) |
| 1 | [ggml/src/ggml-vulkan/vulkan-shaders/multi_add.comp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-vulkan/vulkan-shaders/multi_add.comp) |
| 1 | [ggml/src/ggml-webgpu/wgsl-shaders/mul_mat_subgroup_matrix.wgsl](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-webgpu/wgsl-shaders/mul_mat_subgroup_matrix.wgsl) |
| 1 | [ggml/src/ggml-webgpu/wgsl-shaders/rope.wgsl](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-webgpu/wgsl-shaders/rope.wgsl) |
| 1 | [ggml/src/ggml-zdnn/ggml-zdnn.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-zdnn/ggml-zdnn.cpp) |
| 1 | [ggml/src/ggml-zdnn/mmf.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ggml/src/ggml-zdnn/mmf.cpp) |

### src

| Count | File |
|-------|------|
| 29 | [src/llama-context.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/llama-context.cpp) |
| 21 | [src/llama-graph.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/llama-graph.cpp) |
| 20 | [src/llama-kv-cache.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/llama-kv-cache.cpp) |
| 11 | [src/llama-vocab.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/llama-vocab.cpp) |
| 8 | [src/llama-model.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/llama-model.cpp) |
| 7 | [src/llama-graph.h](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/llama-graph.h) |
| 6 | [src/llama-batch.h](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/llama-batch.h) |
| 6 | [src/llama-memory-recurrent.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/llama-memory-recurrent.cpp) |
| 5 | [src/llama-model-saver.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/llama-model-saver.cpp) |
| 4 | [src/llama-hparams.h](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/llama-hparams.h) |
| 4 | [src/llama-quant.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/llama-quant.cpp) |
| 3 | [src/llama-context.h](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/llama-context.h) |
| 3 | [src/llama-ext.h](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/llama-ext.h) |
| 3 | [src/llama-kv-cache.h](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/llama-kv-cache.h) |
| 3 | [src/llama-memory-recurrent.h](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/llama-memory-recurrent.h) |
| 3 | [src/llama-model-loader.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/llama-model-loader.cpp) |
| 3 | [src/models/gemma3n.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/models/gemma3n.cpp) |
| 3 | [src/models/gemma4.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/models/gemma4.cpp) |
| 3 | [src/models/mamba-base.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/models/mamba-base.cpp) |
| 3 | [src/models/qwen3next.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/models/qwen3next.cpp) |
| 2 | [src/llama-adapter.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/llama-adapter.cpp) |
| 2 | [src/llama-grammar.h](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/llama-grammar.h) |
| 2 | [src/llama-kv-cache-dsv4.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/llama-kv-cache-dsv4.cpp) |
| 2 | [src/llama-kv-cache-dsv4.h](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/llama-kv-cache-dsv4.h) |
| 2 | [src/llama-mmap.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/llama-mmap.cpp) |
| 2 | [src/models/cohere2moe.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/models/cohere2moe.cpp) |
| 2 | [src/models/mellum.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/models/mellum.cpp) |
| 2 | [src/models/minicpm3.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/models/minicpm3.cpp) |
| 2 | [src/models/models.h](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/models/models.h) |
| 2 | [src/models/qwen35.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/models/qwen35.cpp) |
| 2 | [src/models/qwen35moe.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/models/qwen35moe.cpp) |
| 1 | [src/llama-adapter.h](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/llama-adapter.h) |
| 1 | [src/llama-batch.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/llama-batch.cpp) |
| 1 | [src/llama-hparams.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/llama-hparams.cpp) |
| 1 | [src/llama-impl.h](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/llama-impl.h) |
| 1 | [src/llama-kv-cache-iswa.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/llama-kv-cache-iswa.cpp) |
| 1 | [src/llama-kv-cells.h](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/llama-kv-cells.h) |
| 1 | [src/llama-memory-hybrid-idx.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/llama-memory-hybrid-idx.cpp) |
| 1 | [src/llama-memory-hybrid-iswa.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/llama-memory-hybrid-iswa.cpp) |
| 1 | [src/llama-memory-hybrid.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/llama-memory-hybrid.cpp) |
| 1 | [src/llama-model.h](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/llama-model.h) |
| 1 | [src/llama-sampler.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/llama-sampler.cpp) |
| 1 | [src/llama-vocab.h](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/llama-vocab.h) |
| 1 | [src/llama.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/llama.cpp) |
| 1 | [src/models/baichuan.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/models/baichuan.cpp) |
| 1 | [src/models/bitnet.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/models/bitnet.cpp) |
| 1 | [src/models/bloom.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/models/bloom.cpp) |
| 1 | [src/models/chameleon.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/models/chameleon.cpp) |
| 1 | [src/models/clef.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/models/clef.cpp) |
| 1 | [src/models/deepseek2.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/models/deepseek2.cpp) |
| 1 | [src/models/deepseek32.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/models/deepseek32.cpp) |
| 1 | [src/models/dspark.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/models/dspark.cpp) |
| 1 | [src/models/falcon-h1.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/models/falcon-h1.cpp) |
| 1 | [src/models/gemma3.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/models/gemma3.cpp) |
| 1 | [src/models/glm-dsa.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/models/glm-dsa.cpp) |
| 1 | [src/models/granite-switch.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/models/granite-switch.cpp) |
| 1 | [src/models/grovemoe.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/models/grovemoe.cpp) |
| 1 | [src/models/jais.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/models/jais.cpp) |
| 1 | [src/models/jamba.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/models/jamba.cpp) |
| 1 | [src/models/minimax-01.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/models/minimax-01.cpp) |
| 1 | [src/models/minimax-m3.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/models/minimax-m3.cpp) |
| 1 | [src/models/mistral3.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/models/mistral3.cpp) |
| 1 | [src/models/mpt.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/models/mpt.cpp) |
| 1 | [src/models/phi3.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/models/phi3.cpp) |
| 1 | [src/models/qwen4exp.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/models/qwen4exp.cpp) |
| 1 | [src/models/refact.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/models/refact.cpp) |
| 1 | [src/unicode.h](https://github.com/ggml-org/llama.cpp/blob/3e09b63/src/unicode.h) |

### common

| Count | File |
|-------|------|
| 13 | [common/jinja/value.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/common/jinja/value.cpp) |
| 13 | [common/speculative.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/common/speculative.cpp) |
| 7 | [common/common.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/common/common.cpp) |
| 5 | [common/arg.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/common/arg.cpp) |
| 5 | [common/chat.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/common/chat.cpp) |
| 3 | [common/jinja/runtime.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/common/jinja/runtime.cpp) |
| 2 | [common/chat-diff-analyzer.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/common/chat-diff-analyzer.cpp) |
| 2 | [common/chat.h](https://github.com/ggml-org/llama.cpp/blob/3e09b63/common/chat.h) |
| 2 | [common/common.h](https://github.com/ggml-org/llama.cpp/blob/3e09b63/common/common.h) |
| 2 | [common/console.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/common/console.cpp) |
| 2 | [common/preset.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/common/preset.cpp) |
| 2 | [common/sampling.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/common/sampling.cpp) |
| 1 | [common/CMakeLists.txt](https://github.com/ggml-org/llama.cpp/blob/3e09b63/common/CMakeLists.txt) |
| 1 | [common/arg.h](https://github.com/ggml-org/llama.cpp/blob/3e09b63/common/arg.h) |
| 1 | [common/chat-auto-parser-helpers.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/common/chat-auto-parser-helpers.cpp) |
| 1 | [common/download.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/common/download.cpp) |
| 1 | [common/jinja/lexer.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/common/jinja/lexer.cpp) |
| 1 | [common/jinja/runtime.h](https://github.com/ggml-org/llama.cpp/blob/3e09b63/common/jinja/runtime.h) |
| 1 | [common/jinja/value.h](https://github.com/ggml-org/llama.cpp/blob/3e09b63/common/jinja/value.h) |
| 1 | [common/llguidance.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/common/llguidance.cpp) |
| 1 | [common/preset.h](https://github.com/ggml-org/llama.cpp/blob/3e09b63/common/preset.h) |
| 1 | [common/sampling.h](https://github.com/ggml-org/llama.cpp/blob/3e09b63/common/sampling.h) |
| 1 | [common/speculative.h](https://github.com/ggml-org/llama.cpp/blob/3e09b63/common/speculative.h) |

### tools

| Count | File |
|-------|------|
| 36 | [tools/server/server-context.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tools/server/server-context.cpp) |
| 12 | [tools/mtmd/mtmd.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tools/mtmd/mtmd.cpp) |
| 8 | [tools/mtmd/mtmd-model.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tools/mtmd/mtmd-model.cpp) |
| 7 | [tools/perplexity/perplexity.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tools/perplexity/perplexity.cpp) |
| 6 | [tools/server/server-common.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tools/server/server-common.cpp) |
| 5 | [tools/cvector-generator/cvector-generator.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tools/cvector-generator/cvector-generator.cpp) |
| 5 | [tools/server/server-task.h](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tools/server/server-task.h) |
| 5 | [tools/server/tests/unit/test_completion.py](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tools/server/tests/unit/test_completion.py) |
| 4 | [tools/mtmd/mtmd-graph.h](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tools/mtmd/mtmd-graph.h) |
| 4 | [tools/server/server-common.h](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tools/server/server-common.h) |
| 4 | [tools/server/server-models.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tools/server/server-models.cpp) |
| 4 | [tools/server/server-schema.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tools/server/server-schema.cpp) |
| 3 | [tools/cvector-generator/pca.hpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tools/cvector-generator/pca.hpp) |
| 3 | [tools/mtmd/mtmd.h](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tools/mtmd/mtmd.h) |
| 3 | [tools/server/server.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tools/server/server.cpp) |
| 3 | [tools/server/tests/unit/test_lora.py](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tools/server/tests/unit/test_lora.py) |
| 2 | [tools/export-lora/export-lora.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tools/export-lora/export-lora.cpp) |
| 2 | [tools/mtmd/models/conformer.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tools/mtmd/models/conformer.cpp) |
| 2 | [tools/mtmd/mtmd-audio.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tools/mtmd/mtmd-audio.cpp) |
| 2 | [tools/mtmd/mtmd-graph.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tools/mtmd/mtmd-graph.cpp) |
| 2 | [tools/mtmd/mtmd-helper-gen.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tools/mtmd/mtmd-helper-gen.cpp) |
| 2 | [tools/mtmd/mtmd-subcontext.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tools/mtmd/mtmd-subcontext.cpp) |
| 2 | [tools/server/server-task.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tools/server/server-task.cpp) |
| 1 | [tools/cli/cli-ui.h](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tools/cli/cli-ui.h) |
| 1 | [tools/completion/completion.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tools/completion/completion.cpp) |
| 1 | [tools/gguf-split/gguf-split.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tools/gguf-split/gguf-split.cpp) |
| 1 | [tools/imatrix/imatrix.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tools/imatrix/imatrix.cpp) |
| 1 | [tools/llama-bench/llama-bench.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tools/llama-bench/llama-bench.cpp) |
| 1 | [tools/mtmd/CMakeLists.txt](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tools/mtmd/CMakeLists.txt) |
| 1 | [tools/mtmd/models/fish-s2-spkenc.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tools/mtmd/models/fish-s2-spkenc.cpp) |
| 1 | [tools/mtmd/mtmd-cli.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tools/mtmd/mtmd-cli.cpp) |
| 1 | [tools/mtmd/mtmd-helper.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tools/mtmd/mtmd-helper.cpp) |
| 1 | [tools/mtmd/mtmd-helper.h](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tools/mtmd/mtmd-helper.h) |
| 1 | [tools/mtmd/mtmd-model.h](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tools/mtmd/mtmd-model.h) |
| 1 | [tools/mtmd/mtmd-subcontext.h](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tools/mtmd/mtmd-subcontext.h) |
| 1 | [tools/quantize/quantize.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tools/quantize/quantize.cpp) |
| 1 | [tools/results/results.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tools/results/results.cpp) |
| 1 | [tools/server/server-chat.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tools/server/server-chat.cpp) |
| 1 | [tools/server/server-http.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tools/server/server-http.cpp) |
| 1 | [tools/server/server-models.h](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tools/server/server-models.h) |
| 1 | [tools/server/server-slot-sched.h](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tools/server/server-slot-sched.h) |
| 1 | [tools/server/tests/unit/test_chat_completion.py](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tools/server/tests/unit/test_chat_completion.py) |
| 1 | [tools/server/tests/unit/test_tool_call.py](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tools/server/tests/unit/test_tool_call.py) |
| 1 | [tools/server/tests/unit/test_vision_api.py](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tools/server/tests/unit/test_vision_api.py) |
| 1 | [tools/tokenize/tokenize.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tools/tokenize/tokenize.cpp) |

### tests

| Count | File |
|-------|------|
| 14 | [tests/test-llama-archs.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tests/test-llama-archs.cpp) |
| 3 | [tests/test-backend-ops/attention.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tests/test-backend-ops/attention.cpp) |
| 3 | [tests/test-backend-ops/common.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tests/test-backend-ops/common.cpp) |
| 3 | [tests/test-backend-sampler.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tests/test-backend-sampler.cpp) |
| 2 | [tests/CMakeLists.txt](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tests/CMakeLists.txt) |
| 2 | [tests/test-chat.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tests/test-chat.cpp) |
| 2 | [tests/test-grammar-integration.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tests/test-grammar-integration.cpp) |
| 1 | [tests/test-backend-ops/fusion.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tests/test-backend-ops/fusion.cpp) |
| 1 | [tests/test-backend-ops/other.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tests/test-backend-ops/other.cpp) |
| 1 | [tests/test-backend-sched.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tests/test-backend-sched.cpp) |
| 1 | [tests/test-fp8.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tests/test-fp8.cpp) |
| 1 | [tests/test-grammar-llguidance.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tests/test-grammar-llguidance.cpp) |
| 1 | [tests/test-grammar-parser.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tests/test-grammar-parser.cpp) |
| 1 | [tests/test-opt.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tests/test-opt.cpp) |
| 1 | [tests/test-quant-type-selection.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tests/test-quant-type-selection.cpp) |
| 1 | [tests/test-quantize-fns.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/tests/test-quantize-fns.cpp) |

### examples

| Count | File |
|-------|------|
| 6 | [examples/convert_legacy_llama.py](https://github.com/ggml-org/llama.cpp/blob/3e09b63/examples/convert_legacy_llama.py) |
| 2 | [examples/speculative/speculative.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/examples/speculative/speculative.cpp) |
| 1 | [examples/llama.swiftui/llama.cpp.swift/LibLlama.swift](https://github.com/ggml-org/llama.cpp/blob/3e09b63/examples/llama.swiftui/llama.cpp.swift/LibLlama.swift) |
| 1 | [examples/parallel/parallel.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/examples/parallel/parallel.cpp) |
| 1 | [examples/retrieval/retrieval.cpp](https://github.com/ggml-org/llama.cpp/blob/3e09b63/examples/retrieval/retrieval.cpp) |

### other

| Count | File |
|-------|------|
| 12 | [include/llama.h](https://github.com/ggml-org/llama.cpp/blob/3e09b63/include/llama.h) |
| 8 | [ci/run.sh](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ci/run.sh) |
| 8 | [conversion/base.py](https://github.com/ggml-org/llama.cpp/blob/3e09b63/conversion/base.py) |
| 4 | [conversion/gemma.py](https://github.com/ggml-org/llama.cpp/blob/3e09b63/conversion/gemma.py) |
| 4 | [conversion/lev.py](https://github.com/ggml-org/llama.cpp/blob/3e09b63/conversion/lev.py) |
| 4 | [convert_lora_to_gguf.py](https://github.com/ggml-org/llama.cpp/blob/3e09b63/convert_lora_to_gguf.py) |
| 4 | [gguf-py/gguf/constants.py](https://github.com/ggml-org/llama.cpp/blob/3e09b63/gguf-py/gguf/constants.py) |
| 4 | [gguf-py/gguf/lazy.py](https://github.com/ggml-org/llama.cpp/blob/3e09b63/gguf-py/gguf/lazy.py) |
| 3 | [convert_hf_to_gguf_update.py](https://github.com/ggml-org/llama.cpp/blob/3e09b63/convert_hf_to_gguf_update.py) |
| 3 | [gguf-py/gguf/gguf_reader.py](https://github.com/ggml-org/llama.cpp/blob/3e09b63/gguf-py/gguf/gguf_reader.py) |
| 3 | [gguf-py/gguf/metadata.py](https://github.com/ggml-org/llama.cpp/blob/3e09b63/gguf-py/gguf/metadata.py) |
| 3 | [gguf-py/tests/test_metadata.py](https://github.com/ggml-org/llama.cpp/blob/3e09b63/gguf-py/tests/test_metadata.py) |
| 2 | [.github/workflows/bench.yml.disabled](https://github.com/ggml-org/llama.cpp/blob/3e09b63/.github/workflows/bench.yml.disabled) |
| 2 | [CMakeLists.txt](https://github.com/ggml-org/llama.cpp/blob/3e09b63/CMakeLists.txt) |
| 2 | [conversion/granite.py](https://github.com/ggml-org/llama.cpp/blob/3e09b63/conversion/granite.py) |
| 2 | [conversion/qwen.py](https://github.com/ggml-org/llama.cpp/blob/3e09b63/conversion/qwen.py) |
| 2 | [flake.nix](https://github.com/ggml-org/llama.cpp/blob/3e09b63/flake.nix) |
| 2 | [gguf-py/gguf/tensor_mapping.py](https://github.com/ggml-org/llama.cpp/blob/3e09b63/gguf-py/gguf/tensor_mapping.py) |
| 2 | [gguf-py/gguf/vocab.py](https://github.com/ggml-org/llama.cpp/blob/3e09b63/gguf-py/gguf/vocab.py) |
| 1 | [.devops/llama-cli-cann.Dockerfile](https://github.com/ggml-org/llama.cpp/blob/3e09b63/.devops/llama-cli-cann.Dockerfile) |
| 1 | [conversion/bitnet.py](https://github.com/ggml-org/llama.cpp/blob/3e09b63/conversion/bitnet.py) |
| 1 | [conversion/chameleon.py](https://github.com/ggml-org/llama.cpp/blob/3e09b63/conversion/chameleon.py) |
| 1 | [conversion/deepseek.py](https://github.com/ggml-org/llama.cpp/blob/3e09b63/conversion/deepseek.py) |
| 1 | [conversion/gpt_oss.py](https://github.com/ggml-org/llama.cpp/blob/3e09b63/conversion/gpt_oss.py) |
| 1 | [conversion/internlm.py](https://github.com/ggml-org/llama.cpp/blob/3e09b63/conversion/internlm.py) |
| 1 | [conversion/mistral.py](https://github.com/ggml-org/llama.cpp/blob/3e09b63/conversion/mistral.py) |
| 1 | [conversion/refact.py](https://github.com/ggml-org/llama.cpp/blob/3e09b63/conversion/refact.py) |
| 1 | [gguf-py/gguf/utility.py](https://github.com/ggml-org/llama.cpp/blob/3e09b63/gguf-py/gguf/utility.py) |
| 1 | [gguf-py/tests/test_quants.py](https://github.com/ggml-org/llama.cpp/blob/3e09b63/gguf-py/tests/test_quants.py) |
| 1 | [scripts/check-requirements.sh](https://github.com/ggml-org/llama.cpp/blob/3e09b63/scripts/check-requirements.sh) |
| 1 | [scripts/sync_vendor.py](https://github.com/ggml-org/llama.cpp/blob/3e09b63/scripts/sync_vendor.py) |
| 1 | [ui/apps/chat/src/lib/components/app/chat/ChatForm/ChatForm.svelte](https://github.com/ggml-org/llama.cpp/blob/3e09b63/ui/apps/chat/src/lib/components/app/chat/ChatForm/ChatForm.svelte) |

## All TODO Instances

```
.devops/llama-cli-cann.Dockerfile:32:# TODO: use image with NNRT
.github/workflows/bench.yml.disabled:1:# TODO: there have been some issues with the workflow, so disabling for now
.github/workflows/bench.yml.disabled:45:      RUNNER_LABEL: Standard_NC4as_T4_v3 # FIXME Do not find a way to not duplicate it
CMakeLists.txt:19:    # TODO: check that the current commit is tagged correctly according to the version specified above
CMakeLists.txt:59:    # TODO: analyze performance impact, see https://spidermonkey.dev/blog/2025/01/15/is-memory64-actually-worth-using
ci/run.sh:78:    # TODO: Drop GGML_CUDA_CCCL_VERSION when CUDA CI uses CTK >= 13.5, which bundles CCCL >= 3.5.
ci/run.sh:108:    # TODO: HRX has no quantized KV cache yet (SET_ROWS into q8_0)
ci/run.sh:109:    # TODO: HRX cannot run the sampling ops of test-backend-sampler yet
ci/run.sh:185:    # TODO: fix failing tests on OpenVINO backend
ci/run.sh:317:    #    # TODO: this hangs for some reason ...
ci/run.sh:410:    # TODO: HRX has no quantized KV cache yet (SET_ROWS into q8_0)
ci/run.sh:603:    # TODO: OpenVINO GPU plugin crashes (CL_OUT_OF_RESOURCES) with 2 concurrent workers on GPU.
ci/run.sh:608:    # TODO: reduce the test-backend-ops timeout to 1800s
common/CMakeLists.txt:151:    # TODO: make fine-grained exports in the future
common/arg.cpp:164:    const static int n_char_per_line_help = 70; // TODO: detect this based on current console
common/arg.cpp:941:        // TODO @ngxson : maybe show a list of available models in CLI in this case
common/arg.cpp:1229:    // TODO @ngxson : find a way to deduplicate this code
common/arg.cpp:1270:            // TODO: support arg with 2 values
common/arg.cpp:4945:            // TODO: not sure if this is a good config - explore more settings and potentially enable it
common/arg.h:127:// TODO: this function can load ggml backend (by calling llama_support_rpc)
common/chat-auto-parser-helpers.cpp:263:// TODO: segmentize will treat a JSON array inside tags as a tag: <calls>[{ "fun": { ... } }]</calls> will be three markers
common/chat-diff-analyzer.cpp:771:        // TODO: WRAPPED_WITH_REASONING
common/chat-diff-analyzer.cpp:777:        // TODO: END_DELIMITED content mode - delimited at end but not at start?
common/chat.cpp:254:    // TODO: these can become expensive for long messages - how to optimize?
common/chat.cpp:1046:    // TODO @ngxson : this is a temporary hack to prevent chat template from throwing an error
common/chat.cpp:1270:        // TODO: do we need to merge, or replacing is fine?
common/chat.cpp:1276:        // TODO: merge properly instead of overwriting (matching old behavior)
common/chat.cpp:1312:    // TODO: improve this later
common/chat.h:50:    // TODO @ngxson : no known chat templates support reasoning_content in content parts yet
common/chat.h:296:    common_reasoning_format               reasoning_format    = COMMON_REASONING_FORMAT_NONE; // TODO: refactor this to "bool enable_thinking"
common/common.cpp:121:    // TODO: windows + arm64 + mingw64
common/common.cpp:450:    // TODO: windows + arm64 + mingw64
common/common.cpp:1078:// TODO: move to common/sampling
common/common.cpp:1760:    // TODO: maybe improve this in the future
common/common.cpp:1818:    // TODO: fix naming
common/common.cpp:2618:// TODO make all command line args case-insensitive
common/common.cpp:2639:// TODO simplify to use just log and exp
common/common.h:650:    std::vector<std::string> image;             // path to image file(s) ; TODO: change the name to "media"
common/common.h:1287:// TODO: replace embd_norm with an enum
common/console.cpp:806:                        // TODO: Move cursor to new byte_pos
common/console.cpp:1040:            // TODO: maybe support multiline history entries?
common/download.cpp:1002:        // TODO: cache the manifest response so that it appears in the model list
common/jinja/lexer.cpp:233:        // TODO: handle lstrip/rstrip for comments? (not important for now)
common/jinja/runtime.cpp:297:    // TODO: support array/tuple repetition (e.g., [1, 2] * 3 → [1, 2, 1, 2, 1, 2])
common/jinja/runtime.cpp:565:        // FIXME: byte-based iteration splits UTF-8 codepoints in multibyte strings
common/jinja/runtime.cpp:989:                // FIXME: byte-based indexing splits UTF-8 codepoints in multibyte strings
common/jinja/runtime.h:780:    // TODO: probably allow print value_none as "None" string? currently this breaks some templates
common/jinja/value.cpp:483:            // TODO: make sure this is the same behavior as Python's strftime
common/jinja/value.cpp:704:    // TODO: Refactor filters so this coercion can be done automatically
common/jinja/value.cpp:876:            // FIXME: Support non-specified delimiter (split on consecutive (no leading or trailing) whitespace)
common/jinja/value.cpp:905:            // FIXME: Support non-specified delimiter (split on consecutive (no leading or trailing) whitespace)
common/jinja/value.cpp:1114:            // FIXME: byte-based slicing splits UTF-8 codepoints in multibyte strings
common/jinja/value.cpp:1392:            // FIXME: sorting is currently always case sensitive
common/jinja/value.cpp:1420:            // FIXME: min is currently always case sensitive
common/jinja/value.cpp:1446:            // FIXME: max is currently always case sensitive
common/jinja/value.cpp:1473:            // FIXME: unique is currently always case sensitive
common/jinja/value.cpp:1591:            // FIXME: sorting is currently always case sensitive
common/jinja/value.cpp:1747:        // TODO: not sure if this is the right behavior
common/jinja/value.cpp:1903:// TODO: avoid circular references
common/jinja/value.cpp:2001:// TODO: avoid circular references
common/jinja/value.h:169:    // TODO: C++20 <=> operator
common/llguidance.cpp:140:    // TODO store the tokenizer in the vocab somehow
common/preset.cpp:61:                    // TODO: maybe throw an error instead?
common/preset.cpp:371:// TODO @ngxson: handle "eagle3-" when it's supported by common_speculative_types_from_gguf()
common/preset.h:31:    // TODO: maybe implement to_env() if needed
common/sampling.cpp:20:// TODO: deduplicate with llama-impl.h
common/sampling.cpp:561:    // TODO: measure grammar performance
common/sampling.h:32:// TODO: measure grammar performance
common/speculative.cpp:197:    // TODO: track performance of most recent calls
common/speculative.cpp:259:        // TODO: optimize or pass from outside?
common/speculative.cpp:513:// TODO: Not sure if we need optimization for this waste?
common/speculative.cpp:763:            //   3) pending_pos_last > dft_pos_max // TODO: is this check needed?
common/speculative.cpp:1217:        // TODO: revisit after https://github.com/ggml-org/llama.cpp/pull/24669 is merged
common/speculative.cpp:2195:            // TODO:this is generally true, but would be nice to assert it
common/speculative.cpp:2538:        // TODO: implement
common/speculative.cpp:2586:        // TODO: implement
common/speculative.cpp:2744:        // TODO: implement
common/speculative.cpp:2915:        // TODO: implement
common/speculative.cpp:2963:    uint16_t n_draft = 8; // TODO get from config?
common/speculative.cpp:3260:    // TODO: refactor such properties to be announced by the speculative types
common/speculative.cpp:3748:// TODO: support the case of more than one speculative implementations having a state
common/speculative.h:70:    // TODO: remove in the future by keeping track of the prompt from the _begin() call and the consecutive accept calls
conversion/base.py:1685:                        # TODO: use Q4_K and Q6_K
conversion/base.py:2039:        # TODO: Handle "sliding_attention" similarly when models start implementing it
conversion/base.py:2163:        # TODO: should these be marked as UNUSED instead? (maybe not)
conversion/base.py:3332:        # TODO @ngxson : this is a hack to support both vision and audio encoders
conversion/base.py:3476:    # TODO: uncomment uint64, uint32, and uint16, ref: https://github.com/pytorch/pytorch/issues/58734
conversion/base.py:3497:    # TODO: uncomment U64, U32, and U16, ref: https://github.com/pytorch/pytorch/issues/58734
conversion/base.py:3596:    # TODO @ngxson : this won't work correctly if the model has both audio & vision encoders
conversion/base.py:3609:    # TODO: refactor this later to avoid adding exception here
conversion/bitnet.py:29:        # TODO: multiply by the scale directly instead of inverting it twice
conversion/chameleon.py:32:        # TODO: image support for Chameleon
conversion/deepseek.py:245:    # TODO @ngxson : remove this when we support MTP for deepseek models
conversion/gemma.py:26:        # TODO: these special tokens should be exported only for the CodeGemma family
conversion/gemma.py:573:        # TODO: implement self.prediction_coefs.weight.clamp_(...)
conversion/gemma.py:818:# TODO: add example model
conversion/gemma.py:1062:# TODO: add example model
conversion/gpt_oss.py:18:    # TODO: remove once MXFP4 is supported more generally
conversion/granite.py:437:        # TODO: Extend this if the prefix(es) need to be configurable
conversion/granite.py:795:            # TODO: currently, none of the Granite 4 Vision models have
conversion/internlm.py:139:            # TODO: this is a hack, should be fixed
conversion/lev.py:99:    # TODO: the head for large option sets (mode B, mode_b_head.pt) is not converted, only the label readout is supported
conversion/lev.py:100:    # TODO: a description that is not text is given as JSON without the escaping of non-ASCII characters used in training
conversion/lev.py:170:    # TODO: the server needs a question and its options in one batch, the state can be in previous batches
conversion/lev.py:230:    # TODO: image input is not supported
conversion/mistral.py:34:        # TODO: remove this once everyone migrates to newer version of llama.cpp
conversion/qwen.py:353:        # TODO: change TextModel to super()
conversion/qwen.py:865:        # TODO: only the layout with one image is known (image first), the one with several images is not verified
conversion/refact.py:19:        # TODO: how to determine special FIM tokens automatically?
convert_hf_to_gguf_update.py:55:# TODO: generate tokenizer tests for llama.cpp
convert_hf_to_gguf_update.py:81:# TODO: this string has to exercise as much pre-tokenizer functionality as possible
convert_hf_to_gguf_update.py:85:# TODO: add models here, base models preferred
convert_lora_to_gguf.py:63:            | tuple[SupportsIndex | slice | Tensor, ...]  # TODO: add ellipsis in the type signature
convert_lora_to_gguf.py:98:            # TODO: make sure this is correct
convert_lora_to_gguf.py:175:            # TODO: support higher dimensional A shapes bigger than 1
convert_lora_to_gguf.py:181:            # TODO: compose the above two
examples/convert_legacy_llama.py:133:# TODO: match this with `llama_ftype`
examples/convert_legacy_llama.py:134:# TODO: rename to LLAMAFileType
examples/convert_legacy_llama.py:135:# TODO: move to `gguf.py`
examples/convert_legacy_llama.py:209:        # TODO: verify this
examples/convert_legacy_llama.py:351:# TODO: reuse (probably move to gguf.py?)
examples/convert_legacy_llama.py:1266:        # FIXME: Respect --vocab-dir?
examples/llama.swiftui/llama.cpp.swift/LibLlama.swift:96:        // TODO: this is probably very stupid way to get the string from C
examples/parallel/parallel.cpp:499:    // TODO: print sampling/grammar timings for all clients
examples/retrieval/retrieval.cpp:9:#include <iostream> // TODO: remove me
examples/speculative/speculative.cpp:462:            // TODO: simplify
examples/speculative/speculative.cpp:662:    // TODO: print sampling/grammar timings for all drafts
flake.nix:42:  #     # TODO: Replace once nix-community obtains an official one.
flake.nix:178:            # TODO: Build more once https://github.com/ggml-org/llama.cpp/issues/6346 has been addressed
ggml/CMakeLists.txt:57:    # TODO
ggml/CMakeLists.txt:93:# TODO: mark all options as advanced when not GGML_STANDALONE
ggml/include/ggml-backend.h:461:    // TODO: this looks a bit strange - a backend API creates a device. I think we should try
ggml/include/ggml-metal.h:42:// TODO: remove in the future
ggml/include/ggml-opt.h:158:    GGML_API enum ggml_opt_optimizer_type ggml_opt_context_optimizer_type(ggml_opt_context_t); //TODO consistent naming scheme
ggml/include/ggml.h:17:// TODO: support for clang
ggml/include/ggml.h:76:// TODO: convert to enum https://github.com/ggml-org/llama.cpp/pull/16187#discussion_r2388538726
ggml/include/ggml.h:614:    // TODO: temporary until model loading of ggml examples is refactored
ggml/include/ggml.h:1509:    // TODO: when we start computing gradient, make a copy instead of view
ggml/include/ggml.h:1516:    // TODO: when we start computing gradient, make a copy instead of view
ggml/include/ggml.h:1529:    // TODO: when we start computing gradient, make a copy instead of view
ggml/include/ggml.h:1938:    // TODO: this is very likely wrong for some cases! - needs more testing
ggml/include/ggml.h:2360:    // TODO: needs to be adapted to ggml_flash_attn_ext
ggml/include/ggml.h:2475:    *  TODO: currently only lower, right, non-unitriangular variant is implemented
ggml/include/ggml.h:2485:    // TODO: add ggml_gated_delta_net_set_bcast() to be able to configure Q, K broadcast type: tiled vs interleaved [TAG_GGML_GDN_BCAST]
ggml/include/ggml.h:2826:    // TODO these functions were sandwiched in the old optimization interface, is there a better place for them?
ggml/include/ggml.h:2886:    // TODO: deprecate struct definition from the public API, replace with functions [TAG_GGML_AVOID_PUBLIC_STRUCTS]
ggml/include/ggml.h:2901:    // TODO: currently, only a few functions are in the base ggml API, while the rest are in the CPU backend
ggml/include/ggml.h:2915:    // TODO: deprecate struct definition from the public API, replace with functions [TAG_GGML_AVOID_PUBLIC_STRUCTS]
ggml/src/CMakeLists.txt:78:        # TODO: should not be set globally
ggml/src/CMakeLists.txt:103:# TODO: probably these flags need to be tweaked on some architectures
ggml/src/ggml-alloc.c:802:        // TODO: better way to add external dependencies
ggml/src/ggml-backend-impl.h:50:    // TODO: remove `set_tensor`, `get_tensor`, `set_tensor_2d`, `get_tensor_2d` and `cpy_tensor` from the buffer interface
ggml/src/ggml-backend-meta.cpp:122:    // TODO replace placeholders
ggml/src/ggml-backend-meta.cpp:223:    // TODO: this is not thread-safe - needs to be fixed
ggml/src/ggml-backend-meta.cpp:422:    // FIXME
ggml/src/ggml-backend-meta.cpp:435:    // FIXME
ggml/src/ggml-backend-meta.cpp:527:    // FIXME Currently this function preserves/erases the information in n_segments and nr in an inconsistent way.
ggml/src/ggml-backend-meta.cpp:1331:    // TODO: technically, this check should not be needed if the backend scheduler correctly prevents assigning
ggml/src/ggml-backend-meta.cpp:1347:    return (void *) 0x1000000000000000; // FIXME
ggml/src/ggml-backend-meta.cpp:1375:            // TODO: the following assert fails for llama-parallel even though the results are correct:
ggml/src/ggml-backend-meta.cpp:1426:        // TODO: revisit once the graph allocator has been refactored, see https://github.com/ggml-org/llama.cpp/pull/25051#issuecomment-4842873396
ggml/src/ggml-backend-meta.cpp:1848:            // TODO other simple backend may be better
ggml/src/ggml-backend-meta.cpp:1917:        /*.mem_size   =*/ 1024*1024*ggml_tensor_overhead(), // FIXME
ggml/src/ggml-backend-meta.cpp:1965:        t->data = (void *) 0x2000000000000000; // FIXME
ggml/src/ggml-backend-meta.cpp:2182:            // TODO other simple backend may be better
ggml/src/ggml-backend-meta.cpp:2565:    // FIXME usage_counts
ggml/src/ggml-backend-reg.cpp:184:        // FIXME: backends cannot be safely unloaded without a function to destroy all the backend resources,
ggml/src/ggml-backend.cpp:280:    // FIXME JG: a multi_buffer has a non-zero size, according to the above comment get_base is not optional,
ggml/src/ggml-backend.cpp:332:    // FIXME: add a generic callback to the buffer interface
ggml/src/ggml-backend.cpp:1418:    // TODO: there are exceptions (see below) - not an ideal solution
ggml/src/ggml-backend.cpp:1974:    // TODO: this may create many small allocations in the scheduler, restructure to use a flat array
ggml/src/ggml-backend.cpp:2302:    // TODO: add public function to facilitate this, since applications do not have direct access to the backend interface
ggml/src/ggml-backend.cpp:2448:                // TODO: pass backend to the callback, then the user can decide if they want to synchronize
ggml/src/ggml-backend.cpp:3210:        /* .device  = */ NULL, // FIXME ggml_backend_reg_dev_get(ggml_backend_cpu_reg(), 0),
ggml/src/ggml-backend.cpp:3235:        /* .device  = */ NULL, // FIXME ggml_backend_reg_dev_get(ggml_backend_cpu_reg(), 0),
ggml/src/ggml-blas/ggml-blas.cpp:424:            // TODO: find the optimal value
ggml/src/ggml-cann/aclnn_ops.cpp:2502:    // TODO: check theta_scale_length and position_length.
ggml/src/ggml-cann/aclnn_ops.cpp:2579:    // TODO: acl_yarn_ramp_tensor use rope cache.
ggml/src/ggml-cann/aclnn_ops.cpp:3050:    // TODO: n_dims < ne0
ggml/src/ggml-cann/aclnn_ops.cpp:3077:        // TODO: ne0 != n_dims in mode2
ggml/src/ggml-cann/common.h:629:    // TODO: each stream should have a memory pool.
ggml/src/ggml-cann/ggml-cann.cpp:176:    // TODO: add more device info later.
ggml/src/ggml-cann/ggml-cann.cpp:1150:    // TODO: cann backend doesn't support quantized yet. Just leave the code
ggml/src/ggml-cann/ggml-cann.cpp:1257:// TODO: need handle tensor which has paddings.
ggml/src/ggml-cann/ggml-cann.cpp:1416:        // TODO: Support 310p P2P copy
ggml/src/ggml-cann/ggml-cann.cpp:1562:    // TODO: quantized type?
ggml/src/ggml-cann/ggml-cann.cpp:2161:        // TODO: Support 310p P2P copy
ggml/src/ggml-cann/ggml-cann.cpp:2185:        // TODO: this event is not effective with acl graph mode, change to use aclrtSynchronizeStream
ggml/src/ggml-cann/ggml-cann.cpp:2241:        // TODO: support broadcast for ADD + RMS_NORM
ggml/src/ggml-cann/ggml-cann.cpp:2350:            // TODO: Optimize here. Currently, we can only
ggml/src/ggml-cann/ggml-cann.cpp:2572:                    return false; // FIXME: support ggml_rope_set_offset
ggml/src/ggml-cann/ggml-cann.cpp:2581:                // TODO: Support rope_dim < ne00(dim)
ggml/src/ggml-cann/ggml-cann.cpp:2654:            // TODO: add circular padding support for cann, see https://github.com/ggml-org/llama.cpp/pull/16985
ggml/src/ggml-cann/ggml-cann.cpp:2688:            return bias == 0.0f;  // TODO: support bias != 0.0f
ggml/src/ggml-cann/ggml-cann.cpp:2690:            // TODO: support attention sinks [TAG_ATTN_SINKS]
ggml/src/ggml-cann/ggml-cann.cpp:2716:                // TODO: support attention sinks [TAG_ATTN_SINKS]
ggml/src/ggml-common.h:1155:// TODO: fix name to kvalues_iq4_nl
ggml/src/ggml-cpu/CMakeLists.txt:575:            # TODO: Separation to determine activation of VX/VXE/VXE2
ggml/src/ggml-cpu/amx/common.h:107:    // TODO: fix padding for vnni format
ggml/src/ggml-cpu/amx/mmq.cpp:474:    // TODO: this is reference impl!
ggml/src/ggml-cpu/amx/mmq.cpp:2407:    //TODO: performance improvement: merge quant A
ggml/src/ggml-cpu/arch/loongarch/quants.c:859:        const __m256 d = __lasx_xvreplfr2vr_s(GGML_CPU_FP16_TO_FP32(x[ib].d) * GGML_CPU_FP16_TO_FP32(y[ib].d)); //FIXME
ggml/src/ggml-cpu/arch/wasm/quants.c:473:    // TODO: check if unrolling this is better
ggml/src/ggml-cpu/arch/wasm/quants.c:590:    // TODO: check if unrolling this is better
ggml/src/ggml-cpu/arch/x86/cpu-feats.cpp:264:    // FIXME: this does not check for OS support
ggml/src/ggml-cpu/arch/x86/quants.c:1535:            // TODO: can _mm256_mulhi_epu16 be faster even if 16-bits?
ggml/src/ggml-cpu/arch/x86/repack.cpp:767:                    //TODO: simd-ify
ggml/src/ggml-cpu/arch/x86/repack.cpp:978:                    //TODO: simd-ify
ggml/src/ggml-cpu/binary-ops.cpp:66:    // TODO - avoid the f32-only check using type 'trait' lookup tables and row-based src-to-float conversion functions
ggml/src/ggml-cpu/binary-ops.cpp:114:// TODO: Use the 'traits' lookup table (for type conversion fns), instead of a mass of 'if' conditions with long templates
ggml/src/ggml-cpu/common.h:54:// TODO - merge this into the traits table, after using row-based conversions
ggml/src/ggml-cpu/ggml-cpu-impl.h:170:// TODO: double-check these work correctly
ggml/src/ggml-cpu/ggml-cpu-impl.h:537:// TODO: move to ggml-threading
ggml/src/ggml-cpu/ggml-cpu.c:134:    // TODO: add support for explicit memory order
ggml/src/ggml-cpu/ggml-cpu.c:141:    // TODO: add support for explicit memory order
ggml/src/ggml-cpu/ggml-cpu.c:148:    // TODO: add support for explicit memory order
ggml/src/ggml-cpu/ggml-cpu.c:736:    // TODO
ggml/src/ggml-cpu/ggml-cpu.c:1276:                // TODO: this is a bit of a hack, we should probably have a better way to handle this
ggml/src/ggml-cpu/ggml-cpu.c:1390:    // TODO: a more efficient F16 x F16 path can be used here if ggml_prec_get_src(dst, 1) allows converting src1 to F16
ggml/src/ggml-cpu/ggml-cpu.c:1412:    // TODO: extract to "extra_op"
ggml/src/ggml-cpu/ggml-cpu.c:1652:                // TODO: this is a bit of a hack, we should probably have a better way to handle this
ggml/src/ggml-cpu/ggml-cpu.c:1753:    // TODO: a more efficient F16 x F16 path can be used here if ggml_prec_get_src(dst, 1) allows converting src1 to F16
ggml/src/ggml-cpu/ggml-cpu.c:2442:// TODO: Windows etc.
ggml/src/ggml-cpu/ggml-cpu.c:2593:                n_tasks = 1; //TODO
ggml/src/ggml-cpu/ggml-cpu.c:2723:// TODO: support > 64 CPUs
ggml/src/ggml-cpu/ggml-cpu.c:2816:        // TODO: there seems to be no way to set lower prio on Apple platforms
ggml/src/ggml-cpu/ggml-cpu.c:2839:// TODO: this may not work on BSD, to be verified
ggml/src/ggml-cpu/ggml-cpu.c:3212:                            cur  = sizeof(float)*mxDn*n_tasks; // TODO: this can become (n_tasks-1)
ggml/src/ggml-cpu/ggml-cpu.c:3215:                            cur  = sizeof(float)*mxDn*n_tasks; // TODO: this can become (n_tasks-1)
ggml/src/ggml-cpu/ggml-cpu.c:3218:                            cur  = sizeof(float)*mxDn*n_tasks; // TODO: this can become (n_tasks-1)
ggml/src/ggml-cpu/ggml-cpu.c:3344:        // TODO: move fused-op detection into ggml_graph_plan so fusion decisions are made once at planning time
ggml/src/ggml-cpu/ggml-cpu.cpp:136:    cpu_plan->cgraph = *cgraph; // FIXME: deep copy
ggml/src/ggml-cpu/llamafile/sgemm.cpp:309:// FIXME: this should check for __ARM_FEATURE_FP16_VECTOR_ARITHMETIC
ggml/src/ggml-cpu/ops.cpp:1751:    // TODO: support for transposed / permuted tensors
ggml/src/ggml-cpu/ops.cpp:1755:    // TODO: maybe this is not optimal?
ggml/src/ggml-cpu/ops.cpp:1795:    // TODO: support for transposed / permuted tensors
ggml/src/ggml-cpu/ops.cpp:1799:    // TODO: maybe this is not optimal?
ggml/src/ggml-cpu/ops.cpp:1840:        // TODO: templateify the implementation and support for I64
ggml/src/ggml-cpu/ops.cpp:1875:    // TODO: support for transposed / permuted tensors
ggml/src/ggml-cpu/ops.cpp:1893:    // TODO: maybe this is not optimal?
ggml/src/ggml-cpu/ops.cpp:4283:    // TODO: optimize
ggml/src/ggml-cpu/ops.cpp:4431:    // TODO: optimize
ggml/src/ggml-cpu/ops.cpp:4603:    // TODO: optimize
ggml/src/ggml-cpu/ops.cpp:4701:    // TODO: optimize
ggml/src/ggml-cpu/ops.cpp:5121:                // TODO: add x parameter to ggml_vec_scale_f32 and remove this memcpy
ggml/src/ggml-cpu/ops.cpp:5914:    // TODO: handle transposed/permuted matrices
ggml/src/ggml-cpu/ops.cpp:5998:    // TODO: is this supposed to be ceil instead of floor?
ggml/src/ggml-cpu/ops.cpp:6123:    // TODO: handle transposed/permuted matrices
ggml/src/ggml-cpu/ops.cpp:10115:            // TODO: transpose the output for smaller strides for big batches?
ggml/src/ggml-cpu/ops.cpp:10239:                            // TODO: maybe unroll more?
ggml/src/ggml-cpu/ops.cpp:10349:                        // TODO: what happens when (d_state % svcntw()) != 0?
ggml/src/ggml-cpu/ops.cpp:10432:    // TODO: optimize / multi-thread
ggml/src/ggml-cpu/ops.cpp:10499:    // TODO: optimize / multi-thread
ggml/src/ggml-cpu/ops.cpp:12207:            // scalar Route to scalar implementation       //TODO: Write SVE code and RVV code
ggml/src/ggml-cpu/ops.h:8:// TODO: rework CACHE_LINE_SIZE so std::hardware_destructive_interference_size
ggml/src/ggml-cpu/quants.c:270:// TODO: add WASM SIMD
ggml/src/ggml-cpu/repack.cpp:3947:    // TODO: this branch seems wrong
ggml/src/ggml-cpu/repack.cpp:4239:// TODO: generalise.
ggml/src/ggml-cpu/repack.cpp:4292:// TODO: needs to be revisited
ggml/src/ggml-cpu/repack.cpp:4670:        // TODO: General batched mul mat for 4D tensors
ggml/src/ggml-cpu/repack.cpp:5011:                case 128:  { break; } // TODO
ggml/src/ggml-cpu/repack.cpp:5013:                case 512:  { break; } // TODO
ggml/src/ggml-cpu/repack.cpp:5014:                case 1024: { break; } // TODO
ggml/src/ggml-cpu/repack.cpp:5038:                case 128:  { break; } // TODO
ggml/src/ggml-cpu/repack.cpp:5040:                case 512:  { break; } // TODO
ggml/src/ggml-cpu/repack.cpp:5041:                case 1024: { break; } // TODO
ggml/src/ggml-cpu/repack.cpp:5055:                case 128:  { break; } // TODO
ggml/src/ggml-cpu/repack.cpp:5057:                case 512:  { break; } // TODO
ggml/src/ggml-cpu/repack.cpp:5058:                case 1024: { break; } // TODO
ggml/src/ggml-cpu/repack.cpp:5099:                case 128:  { break; } // TODO
ggml/src/ggml-cpu/repack.cpp:5101:                case 512:  { break; } // TODO
ggml/src/ggml-cpu/repack.cpp:5102:                case 1024: { break; } // TODO
ggml/src/ggml-cpu/repack.cpp:5141:                case 128:  { break; } // TODO
ggml/src/ggml-cpu/repack.cpp:5143:                case 512:  { break; } // TODO
ggml/src/ggml-cpu/repack.cpp:5144:                case 1024: { break; } // TODO
ggml/src/ggml-cpu/simd-gemm.h:7:// TODO: add support for sizeless vector types
ggml/src/ggml-cpu/simd-gemm.h:10:// TODO: untested on avx512
ggml/src/ggml-cpu/simd-mappings.h:513:// TODO: is this optimal ?
ggml/src/ggml-cpu/simd-mappings.h:653:// TODO: is this optimal ?
ggml/src/ggml-cpu/simd-mappings.h:947:    // TODO: Does this work?
ggml/src/ggml-cpu/simd-mappings.h:971:// TODO: is this optimal ?
ggml/src/ggml-cpu/simd-mappings.h:1063:// TODO: is this optimal ?
ggml/src/ggml-cpu/spacemit/ime2_kernels.cpp:1225:            "addi           s4, s4, 1024            \n\t"  // TODO
ggml/src/ggml-cpu/tiled/tiled.cpp:1129:    // TODO:  if we KNOW we're on a machine where all cores are equal, we could skip the coordination/work-stealing and just assign chunks deterministically
ggml/src/ggml-cpu/unary-ops.cpp:135:// TODO: Use the 'traits' lookup table (for type conversion fns), instead of a mass of 'if' conditions with long templates
ggml/src/ggml-cpu/vec.cpp:463:    // TODO: convert F16 to F32 in-register and fuse the dot (needs a new SIMD macro); also avoid the per-chunk call overhead for tiny k
ggml/src/ggml-cpu/vec.cpp:667:// TODO: optimize to process the remaining elements in groups using the smaller vector sizes from AVX2 and SSE
ggml/src/ggml-cpu/vec.h:631:        // scalar Route to scalar implementation       //TODO: Write SVE code
ggml/src/ggml-cpu/vec.h:694:        // scalar ; TODO: Write SVE code
ggml/src/ggml-cpu/vec.h:969:// TODO: optimize performance
ggml/src/ggml-cuda/argsort.cu:85:    // TODO: constrain this to the CCCL versions that have this issue once it's resolved in a future CCCL release.
ggml/src/ggml-cuda/argsort.cu:254:    // FIXME: this limit could be raised by ~2-4x on Ampere or newer
ggml/src/ggml-cuda/convert.cuh:19:// TODO more general support for non-contiguous inputs
ggml/src/ggml-cuda/cumsum.cu:231:        // TODO: Compare with DeviceSegmentedScan::InclusiveSegmentedSum for nrows > 1 once InclusiveSegmentedSum is released
ggml/src/ggml-cuda/fattn-common.cuh:973:                return true; // TODO better configuration
ggml/src/ggml-cuda/fattn-common.cuh:1058:    // TODO other tensor dimensions after removal of WMMA kernel:
ggml/src/ggml-cuda/fattn-mma-f16.cuh:144:    // TODO tune specifically for Volta
ggml/src/ggml-cuda/fattn-mma-f16.cuh:602:    // FIXME this is causing performance regressions on AMD/V100.
ggml/src/ggml-cuda/fattn-mma-f16.cuh:1431:        // FIXME this is causing performance regressions on AMD/V100.
ggml/src/ggml-cuda/fattn-mma-f16.cuh:1947:    ggml_cuda_pdl_sync(); // TODO optimize placement
ggml/src/ggml-cuda/fattn-tile.cuh:12:// TODO optimize kernel parameters for FP16 NVIDIA (P100)
ggml/src/ggml-cuda/fattn-tile.cuh:13:// TODO optimize kernel parameters for head sizes 40, 72, 80, 96, 112
ggml/src/ggml-cuda/fattn-tile.cuh:1211:    // TODO: select the tile width in one function.
ggml/src/ggml-cuda/fattn-vec-quant.cuh:63:            // FIXME replace macros in vector FA kernel with templating and use FP32 for BF16
ggml/src/ggml-cuda/fp8.cu:190:    // TODO: Allow workspace in the heuristic search for potential performance gains.
ggml/src/ggml-cuda/fusion.cu:1432:        // TODO: make the fused softcap kernel stride aware, it reads src and writes dst as dense
ggml/src/ggml-cuda/gated_delta_net.cu:332:    //TODO: Add chunked kernel for even faster pre-fill
ggml/src/ggml-cuda/ggml-cuda.cu:486:        // TODO: Check for future drivers the default scheduling strategy and
ggml/src/ggml-cuda/ggml-cuda.cu:1550:    // FIXME the input of llm_graph_context::build_in_out_ids can produce a tensor with 0 elements if n_outputs == 0
ggml/src/ggml-cuda/ggml-cuda.cu:2560:        // TODO: upper bound once fixed in the CUDA runtime
ggml/src/ggml-cuda/ggml-cuda.cu:3018:        // TODO: consolidate fusion paths in graph_optimize and graph_compute
ggml/src/ggml-cuda/ggml-cuda.cu:3083:            //TODO: check why nrows > 1 fails
ggml/src/ggml-cuda/ggml-cuda.cu:3110:            // TODO: make this more generic
ggml/src/ggml-cuda/ggml-cuda.cu:3551:// TODO: move these functions here
ggml/src/ggml-cuda/ggml-cuda.cu:3624:                    return false; // TODO this could in principle be implemented though currently there is no use case.
ggml/src/ggml-cuda/ggml-cuda.cu:4013:            // TODO: extend support like so:
ggml/src/ggml-cuda/graph.cuh:14:// TODO: add a test, fails on H100 (driver 590.48.01, CUDA runtime 12.9.79, cuBLAS 12.9.1.4) for F16 MUL_MAT with
ggml/src/ggml-cuda/lightning-indexer.cu:189:// TODO there is one ugly assumption used in this kernel - that WARP_SIZE is equal to 32
ggml/src/ggml-cuda/mm.cu:667:                    // TODO: removing the break here was done to make duplicate IDs work but this caused a ~10% performance regression, better solution needed.
ggml/src/ggml-cuda/mmf.cu:177:            //TODO: truse CDNA2 as CDNA1, tune the perf when CDNA2 is available.
ggml/src/ggml-cuda/mmf.cuh:57:// TODO: handle this in a consistent and simpler way after AMD MFMA support has been added
ggml/src/ggml-cuda/mmf.cuh:236:// TODO: handle this in a consistent and simpler way after AMD MFMA support has been added
ggml/src/ggml-cuda/mmq-config.cuh:95:    // TODO transition all combinations of GPUs and quantizations to the MMA data layout.
ggml/src/ggml-cuda/mmq-config.cuh:333:// FIXME temporary until all combinations of data types and GPUs can use the MMA data layout
ggml/src/ggml-cuda/mmq.cu:476:        // TODO: check if cards older than pascal might benefit from this as well
ggml/src/ggml-cuda/mmq.cu:491:        // TODO: Revisit when hipblaslt is fixed on CDNA3
ggml/src/ggml-cuda/mmq.cuh:146:// TODO remove this struct and use ggml_cuda_mmq_sram_layout instead.
ggml/src/ggml-cuda/mmvf.cu:279://TODO: add support for ggml_cuda_mad for hip_bfloat162
ggml/src/ggml-cuda/softmax.cu:68:    //TODO: noncontigous inputs/outputs
ggml/src/ggml-cuda/ssm-scan.cu:182:    // TODO: refactor strides to be in elements/floats instead of bytes to be cleaner and consistent with the rest of the codebase
ggml/src/ggml-cuda/top-k.cu:365:    // TODO: Assess perf of `DeviceBatchedTopK` for multi-row TopK & CCCL >= 3.5.0, re-running perf sweep of https://github.com/ggml-org/llama.cpp/pull/28713
ggml/src/ggml-cuda/vecdotq.cuh:1446:// TODO: don't use lookup table for signs
ggml/src/ggml-et/et-kernels/CMakeLists.txt:96:# HACK: we need to supresse _me kernels from setting up SCP themselves
ggml/src/ggml-et/et-kernels/src/get_rows_f32.c:556:    // XXX: Do we really need a single-threaded implementation?
ggml/src/ggml-et/et-kernels/src/rms_norm_f32.c:77:    // TODO: ensure lines don't cross cache lines
ggml/src/ggml-et/et-kernels/src/solve_tri_f32.c:74:    // TODO: Vectorize the thing
ggml/src/ggml-et/et-kernels/src/ssm_conv_f32.c:84:                        // TODO: Some way to get rid of this gather
ggml/src/ggml-et/ggml-et.cpp:226:            // XXX: Manual JSON construction. Not pretty but removes dependency
ggml/src/ggml-et/ggml-et.cpp:937:                // FIXME: Right now this overwrites the mul_mat_f32 kernel - whatever. Fix later. Demo code
ggml/src/ggml-et/ggml-et.cpp:1046:                // FIXME: support ggml_rope_set_offset
ggml/src/ggml-hexagon/htp/dma-queue.h:153:// TODO: technically we don't need these and could use Q6_dmstart/wait/etc instead
ggml/src/ggml-hexagon/htp/htp-ctx.h:42:// TODO: fold this into the main context
ggml/src/ggml-hexagon/htp/htp-ctx.h:46:    enum htp_op_code    op; // FIXME: rename to opcode
ggml/src/ggml-hip/CMakeLists.txt:79:# TODO: do not use CUDA definitions for HIP
ggml/src/ggml-impl.h:74:// TODO: move to ggml.h? (won't be able to inline)
ggml/src/ggml-impl.h:558:    // TODO: reject invalid unsigned E4M3 scales instead of decoding NaN as zero or ignoring the sign bit.
ggml/src/ggml-impl.h:574:    // TODO: use ties-to-even rounding, allow subnormal carry, and preserve finite values with exponent field 15.
ggml/src/ggml-impl.h:783:// TODO: Consider allowing GGML_OP_NONE nodes in between
ggml/src/ggml-metal/ggml-metal-context.m:107:        // TODO: would it be better to have one queue for the backend and one queue for the device?
ggml/src/ggml-metal/ggml-metal-device.cpp:865:// TODO: dedup
ggml/src/ggml-metal/ggml-metal-device.m:1135:    // TODO: try to update the tensor API kernels to at least match the simdgroup performance
ggml/src/ggml-metal/ggml-metal-device.m:1969:            return has_simdgroup_mm; // TODO: over-restricted for vec-kernels
ggml/src/ggml-metal/ggml-metal-device.m:2555:                             // TODO: can check for errors here
ggml/src/ggml-metal/ggml-metal-impl.h:6:// TODO: become function constants
ggml/src/ggml-metal/ggml-metal-impl.h:28:// TODO: for optimal performance, become function of the device and work size
ggml/src/ggml-metal/ggml-metal-ops.cpp:19:// TODO: dedup
ggml/src/ggml-metal/ggml-metal-ops.cpp:60:        // TODO: this can be removed when the allocator starts filtering them earlier
ggml/src/ggml-metal/ggml-metal-ops.cpp:674:    // TODO: optimize for degenerate cases such as ggml_nelements(op->src[0]) == 1 and others
ggml/src/ggml-metal/ggml-metal-ops.cpp:739:        // TODO: make a simpler cpy_bytes kernel
ggml/src/ggml-metal/ggml-metal-ops.cpp:2293:        // TODO: make a simpler cpy_bytes kernel
ggml/src/ggml-metal/ggml-metal-ops.cpp:2346:    // TODO: relax this constraint in the future
ggml/src/ggml-metal/ggml-metal-ops.cpp:2421:    // TODO: relax this constraint in the future
ggml/src/ggml-metal/ggml-metal-ops.cpp:2863:           op->src[0]->type == GGML_TYPE_F32  || // TODO: helper function
ggml/src/ggml-metal/ggml-metal-ops.cpp:2888:        // TODO: determine the optimal parameters based on grid utilization
ggml/src/ggml-metal/ggml-metal-ops.cpp:3362:    // TODO: tune per device
ggml/src/ggml-metal/ggml-metal-ops.cpp:3481:    // TODO: tune per device
ggml/src/ggml-metal/kernels/conv.metal:70:// TODO: optimize
ggml/src/ggml-metal/kernels/fa_common.metal:352:                // TODO: this is the quantized K cache branch - not optimized yet
ggml/src/ggml-metal/kernels/fa_common.metal:543:                    // TODO: this is the quantized V cache branch - not optimized yet
ggml/src/ggml-metal/kernels/fa_f16.metal:5:// TODO: this is quite ugly. in the future these types will be hardcoded in the kernel, but for now keep them as
ggml/src/ggml-metal/kernels/misc.metal:321:// TODO: this is slow - optimize
ggml/src/ggml-metal/kernels/misc.metal:602:// TODO: try avoiding branch https://github.com/ggml-org/llama.cpp/pull/29094#discussion_r4049563223
ggml/src/ggml-metal/kernels/misc.metal:603:// TODO: try to unroll loops
ggml/src/ggml-metal/kernels/reduce.metal:18:    // TODO: become function constant
ggml/src/ggml-metal/kernels/wkv.metal:19:    const uint head_size = 64; // TODO: support head_size = 128
ggml/src/ggml-metal/kernels/wkv.metal:105:    const uint head_size = 64; // TODO: support head_size = 128
ggml/src/ggml-musa/CMakeLists.txt:62:    # TODO: do not use CUDA definitions for MUSA
ggml/src/ggml-musa/CMakeLists.txt:95:        # TODO: mudnn has not provided static libraries yet
ggml/src/ggml-musa/mudnn.cu:78:        // TODO: Add support for other types
ggml/src/ggml-opencl/cl-common.h:1171:        // TODO: initialize them for non SMALL_PATH path, or remove them.
ggml/src/ggml-opencl/cl-common.h:1297:        // TODO: initialize them for non SMALL_PATH path, or remove them.
ggml/src/ggml-opencl/ggml-opencl.cpp:1659:                // TODO: add support
ggml/src/ggml-opencl/ggml-opencl.cpp:1821:            // TODO: add circular padding support for opencl, see https://github.com/ggml-org/llama.cpp/pull/16985
ggml/src/ggml-opencl/ggml-opencl.cpp:2310:        // FIXME: if any unexpected results are seen, double check the offset -
ggml/src/ggml-opencl/ggml-opencl.cpp:2817:    // TODO: find the optimal values for these
ggml/src/ggml-opencl/kernels/mul_mv_q4_0_f32_1d_16x_flat.cl:122:    // TODO: how to handle im/gqa*(nb*ne0)?
ggml/src/ggml-opencl/kernels/mul_mv_q4_0_f32_1d_8x_flat.cl:122:    // TODO: how to handle im/gqa*(nb*ne0)?
ggml/src/ggml-opencl/kernels/mul_mv_q4_0_f32_8x_flat.cl:129:    // TODO: how to handle im/gqa*(nb*ne0)?
ggml/src/ggml-opencl/ops/gated_delta_net.cpp:131:    // TODO: Optimize when S_v!=128. Not necessary for now as Qwen3.5/6 are all S_v=128
ggml/src/ggml-opencl/ops/mul_mat.cpp:6732:        // TODO: add block_q4_0 variant.
ggml/src/ggml-opencl/ops/mul_mat_id.cpp:869:    // TODO: general MoE for the following types
ggml/src/ggml-opencl/repack.cpp:1178:        // TODO: use preallocated images instead of sub-buffer then image
ggml/src/ggml-opencl/unpack.cpp:833:            // TODO: use ggml_cl_buffer to manage this temporary buffer
ggml/src/ggml-opencl/unpack.cpp:937:            // TODO: use ggml_cl_buffer to manage this temporary buffer
ggml/src/ggml-openvino/ggml-decoder.cpp:1458:        // TODO: "larger group is swa" is a model-level guess. Revisit when llama.cpp tells the backend which layers use a sliding window. Stateless graphs only need the two groups kept apart (separate mask, KV write index and attention size inputs), not the swa role itself, so the guess could be limited to stateful execution.
ggml/src/ggml-openvino/ggml-openvino-extra.cpp:1205:    // TODO: temporary workaround for slow GPU-plugin GatherMatmul prefill above 16 tokens.
ggml/src/ggml-openvino/ggml-openvino-extra.cpp:1240:        // TODO: temporary workaround for a known OpenVINO GPU-plugin bug -- remove once the
ggml/src/ggml-openvino/ggml-quants.cpp:774:// TODO Reorder for make_intX_weights
ggml/src/ggml-openvino/openvino/op/glu_geglu.cpp:57:        // TODO: Temporary solution for NPU accuracy issue due to fp16 overflow
ggml/src/ggml-openvino/utils.cpp:1139:        // TODO ACCURACY hint triggers a bug in GPU plugin/driver on Lunar Lake. Remove once CVS-182166 is resolved
ggml/src/ggml-openvino/utils.cpp:3360:        // TODO: this is a workround for the tests case from llama.cpp, fix should from the root cause in the future.
ggml/src/ggml-quants.c:5760:                // TODO: validate each unsigned E4M3 scale; NaN encodings and scales with the sign bit set are invalid.
ggml/src/ggml-rpc/ggml-rpc.cpp:1042:    // TODO: make this async
ggml/src/ggml-rpc/ggml-rpc.cpp:1220:        // TODO: change rpc_tensor nb to 64-bit int
ggml/src/ggml-rpc/ggml-rpc.cpp:2979:    // TODO: obtain value from the server
ggml/src/ggml-rpc/ggml-rpc.cpp:3208:    // TODO: simplify this logic
ggml/src/ggml-rpc/transport-apple.cpp:29://TODO: add mechanism similar to https://github.com/ggml-org/llama.cpp/pull/29440 to prevent idle CPU from spinning
ggml/src/ggml-sycl/common.cpp:153:// TODO: remove BMG once https://github.com/intel/compute-runtime/issues/1047 is fixed
ggml/src/ggml-sycl/common.hpp:203:#define GGML_SYCL_MAX_NODES 8192 // TODO: adapt to hardwares
ggml/src/ggml-sycl/convert.cpp:680:    // TODO: Downsample logic is separated from the kernel, a rewrite is desirable
ggml/src/ggml-sycl/esimd.hpp:1335:        // TODO: This deprecated form of parallel_for is used due to bug. Review if still needed.
ggml/src/ggml-sycl/fattn-common.hpp:1177:    // TODO other tensor dimensions after removal of WMMA kernel:
ggml/src/ggml-sycl/gated_delta_net.cpp:448:    //TODO: Add chunked kernel for even faster pre-fill
ggml/src/ggml-sycl/getrows.cpp:531:    /* TODO: Refactor and remove duplicates */
ggml/src/ggml-sycl/getrows.cpp:723:            // TODO: k-quants
ggml/src/ggml-sycl/ggml-sycl.cpp:1896:    // FIXME: this is not thread safe
ggml/src/ggml-sycl/ggml-sycl.cpp:1991:    // FIXME: this is a hack to avoid having to implement a new buffer type
ggml/src/ggml-sycl/ggml-sycl.cpp:2044:// TODO: this function is unused and is a temporary hack to avoid breaking changes
ggml/src/ggml-sycl/ggml-sycl.cpp:3875:        // TODO: check that src0->buffer->buft is a split buffer type, replace GGML_BACKEND_TYPE_GPU_SPLIT check
ggml/src/ggml-sycl/ggml-sycl.cpp:4306:    // TODO: see https://github.com/ggml-org/llama.cpp/pull/13155
ggml/src/ggml-sycl/ggml-sycl.cpp:4513:    // TODO: accuracy issues in MMQ
ggml/src/ggml-sycl/ggml-sycl.cpp:5484:        // TODO: Refactor and cleanup of mul mat dispatching.
ggml/src/ggml-sycl/ggml-sycl.cpp:7658:                                           // // TODO: update for the new
ggml/src/ggml-sycl/ggml-sycl.cpp:7872:                // TODO: The configuration below needs more work to be supported with oneDNN
ggml/src/ggml-sycl/ggml-sycl.cpp:7878:                // TODO: This specific configuration can fail with oneDNN and needs more debugging
ggml/src/ggml-sycl/ggml-sycl.cpp:8235:                // TODO Mamba-1 not yet ported to SYCL
ggml/src/ggml-sycl/softmax.cpp:67:    //TODO: noncontigous inputs/outputs
ggml/src/ggml-vulkan/ggml-vulkan-buffers.cpp:637:    // TODO: staging_offset is not used
ggml/src/ggml-vulkan/ggml-vulkan-comm.cpp:11:// TODO: the required precision should come from the meta backend instead.
ggml/src/ggml-vulkan/ggml-vulkan.cpp:5397:// TODO: remove once that is fixed in Mesa
ggml/src/ggml-vulkan/ggml-vulkan.cpp:7546:    // TODO: Tune the CM1 and scalar workgroup counts before enabling Stream-K.
ggml/src/ggml-vulkan/ggml-vulkan.cpp:16586:        // TODO probably it'd be better to pass a exit_node flag to ggml_vk_compute_forward
ggml/src/ggml-vulkan/vulkan-shaders/add.comp:24:// XXX TODO this could be sized based on number of subgroups, but that't not considered a constant
ggml/src/ggml-vulkan/vulkan-shaders/flash_attn_mask_opt.comp:96:// TODO: This is a lot of work per workgroup, might make sense to split this into
ggml/src/ggml-vulkan/vulkan-shaders/multi_add.comp:140:// XXX TODO this could be sized based on number of subgroups, but that't not considered a constant
ggml/src/ggml-vulkan/vulkan-shaders/topk_nary_search.comp:196:                // TODO: Copy directly to the output?
ggml/src/ggml-vulkan/vulkan-shaders/topk_nary_search.comp:228:                // TODO: Copy directly to the output?
ggml/src/ggml-webgpu/ggml-webgpu.cpp:212:    // TODO: We should rework the CPU profiling time handling to make it more useful. ref: https://github.com/ggml-org/llama.cpp/pull/22050
ggml/src/ggml-webgpu/ggml-webgpu.cpp:378:    // TODO: error handling
ggml/src/ggml-webgpu/ggml-webgpu.cpp:520:// TODO: these next two functions may want tuning across different platforms and workloads,
ggml/src/ggml-webgpu/ggml-webgpu.cpp:4730:    /* .init_tensor     = */ NULL,  // TODO: optional, needed?
ggml/src/ggml-webgpu/ggml-webgpu.cpp:4736:    /* .cpy_tensor      = */ NULL,  // TODO: optional, implement this
ggml/src/ggml-webgpu/ggml-webgpu.cpp:4738:    /* .reset           = */ NULL,  // TODO: optional, think it coordinates with
ggml/src/ggml-webgpu/ggml-webgpu.cpp:4904:    // TODO: for now, return maxBufferSize as both free and total memory
ggml/src/ggml-webgpu/ggml-webgpu.cpp:4962:    // TODO: track need for these toggles: https://issues.chromium.org/issues/42251215
ggml/src/ggml-webgpu/ggml-webgpu.cpp:5073:    // TODO: Maybe WebGPU needs a "fast" mode where you can request compilers skip adding checks like these,
ggml/src/ggml-webgpu/wgsl-shaders/flash_attn.wgsl:155:      // TODO: this loop seems to be the current largest bottleneck
ggml/src/ggml-webgpu/wgsl-shaders/flash_attn.wgsl:229:      // TODO: optimize and skip if mask is -INF for the entire tile
ggml/src/ggml-webgpu/wgsl-shaders/mul_mat_subgroup_matrix.wgsl:15:// TODO: this shader path does not work with some models like qwen2.5 on Metal devices, f16 accumulation causes NaNs.
ggml/src/ggml-webgpu/wgsl-shaders/rope.wgsl:104:// TODO: check performance of instantiating once on the CPU and passed as buffer, since it's repeated per-row
ggml/src/ggml-zdnn/ggml-zdnn.cpp:839:// TODO: make thread-safe
ggml/src/ggml-zdnn/mmf.cpp:111:            // TODO: Remove in the future as we are currently DLF16 -> FP32 then in the next op, FP32 -> DLF16 again. Inefficient.
ggml/src/ggml-zdnn/utils.cpp:231:                // TODO: Consider adding a ggml check.
ggml/src/ggml-zdnn/utils.cpp:232:                // TODO: If tensor = 4D, use ZDNN_NCHW by default.
ggml/src/ggml-zdnn/utils.cpp:233:                // TODO: If tensor = 2D, use ZDNN_NHWC by default.
ggml/src/ggml.c:11:// FIXME: required here for quantization functions
ggml/src/ggml.c:1901:    // TODO: this should not be needed as long as we don't rely on aligned SIMD loads
ggml/src/ggml.c:2177:    // TODO: support less-strict constraint
ggml/src/ggml.c:4119:    // TODO: implement non F32 return
ggml/src/ggml.c:4143:    // TODO: implement non F32 return
ggml/src/ggml.c:5237:    // TODO: implement antialias for modes other than bilinear
ggml/src/ggml.c:5571:    // TODO: check if vT can be multiplied by (k*qT)
ggml/src/ggml.c:5721:        // TODO: support dense bias in the backends
ggml/src/ggml.c:5776:    // TODO: check if vT can be multiplied by (k*qT)
ggml/src/ggml.c:5850:    // TODO: maybe support other strides than 1?
ggml/src/ggml.c:6558:    GGML_ASSERT(lower && left && !uni); // TODO: support other variants
ggml/src/ggml.c:7016:        struct ggml_tensor * a_zero = ggml_scale(ctx, src, 0.0f); // FIXME this is going to produce NaN if a contains inf/NaN
ggml/src/ggml.c:7606:        // TODO: this branch isn't accessible anymore, maybe move this to ggml_build_forward_expand
ggml/src/ggml.c:8239:                // FIXME: use ggml-backend to obtain the tensor data
gguf-py/gguf/constants.py:1350:    A_ENC_OUTPUT          = auto() # TODO @ngxson: rename to ATTN_OUT
gguf-py/gguf/constants.py:1351:    A_ENC_OUTPUT_NORM     = auto() # TODO @ngxson: rename to ATTN_OUT
gguf-py/gguf/constants.py:7838:# TODO: add GGMLFileType from ggml_ftype in ggml.h
gguf-py/gguf/constants.py:7924:        # TODO: need help with 64-bit types in Python
gguf-py/gguf/gguf_reader.py:78:                    # FIXME: When/if _get_field_parts() support multi-dimensional arrays, this must do so too
gguf-py/gguf/gguf_reader.py:219:            # TODO: add option to make this a warning and accept duplicate keys like below
gguf-py/gguf/gguf_reader.py:268:                # FIXME: Handle multi-dimensional arrays properly instead of flattening
gguf-py/gguf/lazy.py:49:        # TODO: make this even more comprehensive
gguf-py/gguf/lazy.py:101:        # TODO: dict and set
gguf-py/gguf/lazy.py:122:            # TODO: maybe handle tensors in kwargs too
gguf-py/gguf/lazy.py:228:    # TODO: __array_function__
gguf-py/gguf/metadata.py:72:        # TODO: load adapter_config.json when possible, it usually contains the base model of the LoRA adapter
gguf-py/gguf/metadata.py:325:        # TODO: should word-based size labels always be removed instead?
gguf-py/gguf/metadata.py:354:        # TODO: should the basename version always be excluded?
gguf-py/gguf/tensor_mapping.py:1895:        # TODO: these do not belong to block_mappings_cfg - move them to mappings_cfg
gguf-py/gguf/tensor_mapping.py:2159:        # TODO: I think these should all be moved to mapping_cfg?
gguf-py/gguf/utility.py:87:        # TODO: handle request errors (maybe with limited retries?)
gguf-py/gguf/vocab.py:227:                        # TODO: internally store as the new format instead of converting to old
gguf-py/gguf/vocab.py:455:                # FIXME: Verify that added tokens here _cannot_ overlap with the main vocab.
gguf-py/tests/test_metadata.py:110:        # TODO: hf suffix which could be ignored but isn't
gguf-py/tests/test_metadata.py:142:        # TODO: DPO in the name
gguf-py/tests/test_metadata.py:151:        # TODO: should "base" be a 'finetune' or 'size_label'?
gguf-py/tests/test_quants.py:110:            # TODO: is a column-wise sum of squares appropriate?
include/llama.h:58:    // TODO: show sample usage
include/llama.h:93:    enum llama_token_type { //TODO: remove, required until per token attributes are available from GGUF file
include/llama.h:241:    // TODO: simplify (https://github.com/ggml-org/llama.cpp/pull/9294#pullrequestreview-2286561979)
include/llama.h:249:        // TODO: consider SoA
include/llama.h:509:    // TODO: update API to start accepting pointers to params structs (https://github.com/ggml-org/llama.cpp/discussions/9172)
include/llama.h:523:    // TODO: deprecate and make part of llama_backend_init()
include/llama.h:602:    LLAMA_API  enum llama_pooling_type   llama_pooling_type(const struct llama_context * ctx); // TODO: rename to llama_get_pooling_type
include/llama.h:1118:    // TODO: implement get_embeddings() and get_logits() for llama_batch_ext
include/llama.h:1138:    // TODO: rename to avoid confusion with llama_get_embeddings()
include/llama.h:1161:    // TODO: deprecate in favor of llama_get_logits_ith() (ref: https://github.com/ggml-org/llama.cpp/pull/14853#issuecomment-3113143522)
include/llama.h:1176:    // TODO: deprecate in favor of llama_get_embeddings_ith() (ref: https://github.com/ggml-org/llama.cpp/pull/14853#issuecomment-3113143522)
include/llama.h:1689:    // TODO: extend in the future
scripts/check-requirements.sh:172:    # TODO: the check is failing for some reason:
scripts/sync_vendor.py:130:    # TODO: remove once nlohmann/json releases a version newer than 3.12.0
src/llama-adapter.cpp:291:            // TODO: add support for norm vector
src/llama-adapter.cpp:300:    // TODO: a more general solution for non-CPU extra buft should be implemented in the future
src/llama-adapter.h:11:// TODO: pimpl
src/llama-batch.cpp:1328:    // TODO: this probably should become a function of `llm_arch`
src/llama-batch.h:29:        // TODO @ngxson : we may need to check for model arch when more models use >1 positions
src/llama-batch.h:46:    // TODO: whole_seqs for embeddings?
src/llama-batch.h:145:        bool         output = false; // TODO: have dedicated output flags
src/llama-batch.h:234:    // TODO: extend to support multiple _full_ sequences in the ubatch
src/llama-batch.h:238:    // TODO: support embeddings if needed in the future
src/llama-batch.h:256:    // TODO: this is more of a temporary solution until we have a better way to handle multiple positions per token/embd
src/llama-context.cpp:180:    // TODO warning when creating llama_context with awkward ctx size that is not a power of 2,
src/llama-context.cpp:201:    // TODO: consider a dedicated llm_arch_supports_rs_replay helper for the delta-net architecture list
src/llama-context.cpp:251:    // TODO: more generic
src/llama-context.cpp:254:            // TODO: change from runtime_error to llama_exception to avoid printing error message
src/llama-context.cpp:612:        // TODO: move these checks to ggml_backend_sched
src/llama-context.cpp:628:                    // TODO: should we ignore ACCEL types too?
src/llama-context.cpp:743:            // TODO: make this descriptor-specific; model.dev_layer() preserves the current behavior,
src/llama-context.cpp:1143:        // TODO: the worst case graph is not always reached for `n_seqs > 1`
src/llama-context.cpp:1206:    // FIXME: if multiple single tokens are evaluated without a synchronization,
src/llama-context.cpp:1303:        // TODO: make mctx->apply() report if a graph reserve is needed, then reset graph results only if the memory module reset the scheduler
src/llama-context.cpp:2182:        // FIXME this call causes a crash if any model inputs were not used in the graph and were therefore not allocated
src/llama-context.cpp:2247:    // TODO: add new split mode where we pad the input sequences so that ubatch.equal_seqs == true
src/llama-context.cpp:2257:    // TODO: this clear of the buffer can easily be forgotten - need something better
src/llama-context.cpp:2291:    // TODO: this is a tmp solution until we have a proper way to support enc-dec models
src/llama-context.cpp:2391:    // TODO: hacky solution
src/llama-context.cpp:2514:    // TODO: avoid this workaround in the future
src/llama-context.cpp:2589:    // TODO: this clear of the buffer can easily be forgotten - need something better
src/llama-context.cpp:2944:            // TODO: is there something more efficient which also minimizes swaps?
src/llama-context.cpp:2996:    // TODO: hacky enc-dec support
src/llama-context.cpp:3040:    // TODO: also consider shrinking the buffer
src/llama-context.cpp:3049:            // TODO: not needed?
src/llama-context.cpp:3380:    // TODO: not sure if needed, might simplify in the future by removing this
src/llama-context.cpp:3627:        // FIXME: fix in ggml_backend_sched
src/llama-context.cpp:4498:        // TODO: add more model-specific info which should prevent loading the session file if not identical
src/llama-context.cpp:4523:        // TODO: add more info which needs to be identical but which is not verified otherwise
src/llama-context.cpp:4633:        return; // FIXME
src/llama-context.cpp:4636:        return; // FIXME
src/llama-context.cpp:4675:  //llama_set_param(model->tok_embd,        param_filter, param_filter_ud); // FIXME
src/llama-context.cpp:4872:        /*.n_threads                   =*/ GGML_DEFAULT_N_THREADS, // TODO: better default
src/llama-context.h:233:    // TODO: more flexible combinations of logical/physical batch size and context size
src/llama-context.h:349:    // TODO: read/write lora adapters and cvec
src/llama-context.h:368:    llama_cross cross; // TODO: tmp for handling cross-attention - need something better probably
src/llama-ext.h:35:// TODO: remove this soon when mtmd moves into libllama
src/llama-ext.h:46:// FIXME temporary function for better error messages
src/llama-ext.h:134:// TODO: convert to C-style data structure
src/llama-grammar.h:79:// TODO: remove, needed for tests atm
src/llama-grammar.h:194:// TODO: move the API below as member functions of llama_grammar
src/llama-graph.cpp:347:        GGML_ASSERT(!ubatch->equal_seqs()); // TODO: use ubatch->n_seqs instead of failing
src/llama-graph.cpp:774:  //res &= self_v_idxs->ne[0] == params.ubatch.n_tokens; // TODO: need to move this to the unified cache and check there
src/llama-graph.cpp:920:      //res &= self_v_idxs->ne[0] == params.ubatch.n_tokens; // TODO: need to move this to the unified cache and check there
src/llama-graph.cpp:930:      //res &= self_v_idxs_swa->ne[0] == params.ubatch.n_tokens; // TODO: need to move this to the unified cache and check there
src/llama-graph.cpp:1287:    GGML_ASSERT(!ubatch->equal_seqs()); // TODO: use ubatch->n_seqs instead of failing
src/llama-graph.cpp:1346:  //res &= inp_attn->self_v_idxs->ne[0] == params.ubatch.n_tokens; // TODO: need to move this to the unified cache and check there
src/llama-graph.cpp:1361:// TODO: Hybrid input classes are a bit redundant.
src/llama-graph.cpp:1459:      //res &= inp_attn->self_v_idxs->ne[0] == params.ubatch.n_tokens; // TODO: need to move this to the unified cache and check there
src/llama-graph.cpp:1467:      //res &= inp_attn->self_v_idxs_swa->ne[0] == params.ubatch.n_tokens; // TODO: need to move this to the unified cache and check there
src/llama-graph.cpp:2565:        // TODO: Use scalar div instead when/if implemented
src/llama-graph.cpp:2738:                    // TODO: move to hparams?
src/llama-graph.cpp:2754:                    // TODO: add support for gated squared relu
src/llama-graph.cpp:2765:        // TODO: this graph-level rescaling should only be applied when the corresponding backend does not support
src/llama-graph.cpp:2868:    // TODO: use inp->tokens and inp->embd once ggml_build_forward_select allows it
src/llama-graph.cpp:2933:    // TODO: when lora is active, this is likely going to cause issues similar to https://github.com/ggml-org/llama.cpp/pull/30160
src/llama-graph.cpp:3217:    // TODO: needs more work to be correct, for now just use the tensor shape
src/llama-graph.cpp:3509:    // TODO: if ubatch.equal_seqs() == true, we can split the three tensors below into ubatch.n_seqs_unq streams
src/llama-graph.cpp:3605:        ggml_tensor * v_mla, // TODO: remove
src/llama-graph.cpp:4192:// TODO: maybe separate the inner implementation into a separate function
src/llama-graph.cpp:4950:    // TODO: Call backend_accept after all samplers have been applied.
src/llama-graph.cpp:4969:    // TODO move to hparams if a T5 variant appears that uses a different value
src/llama-graph.h:86:// TODO: tmp - need something better to pass the data from the encoder to the decoder
src/llama-graph.h:89:    // TODO: this needs more work to be correct, for now copy the embeddings data to host memory
src/llama-graph.h:996:        // TODO: https://github.com/ggml-org/llama.cpp/pull/24340#discussion_r3448035248
src/llama-graph.h:1177:    ggml_backend_t backend_cpu; // TODO: needed by build_attn_mha, figure out a way to remove?
src/llama-graph.h:1422:            ggml_tensor * v_mla, // [n_embd_head_v_mla, n_embd_head_v, n_head_v] // TODO: remove
src/llama-graph.h:1528:    // TODO: move this implementation to llama_memory_recurrent.
src/llama-graph.h:1644:// TODO: better name
src/llama-hparams.cpp:245:    // TODO: maybe support other convolution strides than 1
src/llama-hparams.h:85:    // TODO: this needs to be reworked
src/llama-hparams.h:436:    // TODO: can be expressed via the `new n_embd_inp_impl` and remove this param
src/llama-hparams.h:578:    // TODO: think of a better place for this function
src/llama-hparams.h:579:    // TODO: pack the SWA params in a struct?
src/llama-impl.h:101:// TODO: rename to llama_format ?
src/llama-kv-cache-dsv4.cpp:1732:        //FIXME : note that we conflate token positions with rows, which is not true for multi-modal case.
src/llama-kv-cache-dsv4.cpp:1911:                //TODO: do not clear the kv-cache during `seq_rm`, ref: https://github.com/ggml-org/llama.cpp/pull/26490#discussion_r3798143663
src/llama-kv-cache-dsv4.h:87:// FIXME: currently the cache only supports non-unified mode even if unified flag is passed
src/llama-kv-cache-dsv4.h:88:// FIXME: we currently conflate token_pos and buffer contents. See https://github.com/ggml-org/llama.cpp/pull/25521#discussion_r3558173819
src/llama-kv-cache-iswa.cpp:237:    // TODO: if we fail again, we should attempt different splitting strategies
src/llama-kv-cache.cpp:293:    // TODO: refactor [TAG_KV_CACHE_SHARE_CELLS]
src/llama-kv-cache.cpp:331:            // TODO: investigate if using the smallest rotation matrix is beneficial also for K (similar as for V)
src/llama-kv-cache.cpp:438:    // TODO: refactor [TAG_KV_CACHE_SHARE_CELLS]
src/llama-kv-cache.cpp:443:    // TODO: fix incosistent handling of `seq_id < 0` and `seq_id == -1` in the codebase [TAG_LLAMA_SEQ_ID_NEG]
src/llama-kv-cache.cpp:495:    // TODO: refactor [TAG_KV_CACHE_SHARE_CELLS]
src/llama-kv-cache.cpp:587:    // TODO: refactor [TAG_KV_CACHE_SHARE_CELLS]
src/llama-kv-cache.cpp:614:    // TODO: refactor [TAG_KV_CACHE_SHARE_CELLS]
src/llama-kv-cache.cpp:664:    // TODO: refactor [TAG_KV_CACHE_SHARE_CELLS]
src/llama-kv-cache.cpp:703:    // TODO: refactor [TAG_KV_CACHE_SHARE_CELLS]
src/llama-kv-cache.cpp:716:    // TODO: refactor [TAG_KV_CACHE_SHARE_CELLS]
src/llama-kv-cache.cpp:852:    // TODO: refactor [TAG_KV_CACHE_SHARE_CELLS]
src/llama-kv-cache.cpp:1151:    // TODO: refactor [TAG_KV_CACHE_SHARE_CELLS]
src/llama-kv-cache.cpp:1203:                    // TODO @ngxson : check if we can do the same as gemma 3n / gemma 4
src/llama-kv-cache.cpp:1511:    // TODO: add ggml helper function for this?
src/llama-kv-cache.cpp:2002:    GGML_ASSERT(!ubatch->equal_seqs()); // TODO: use ubatch->n_seqs instead of failing
src/llama-kv-cache.cpp:2192:        // TODO: a token that belongs to more than one sequence has an ambiguous history.
src/llama-kv-cache.cpp:2358:    // TODO: refactor [TAG_KV_CACHE_SHARE_CELLS]
src/llama-kv-cache.cpp:2389:    // TODO: refactor [TAG_KV_CACHE_SHARE_CELLS]
src/llama-kv-cache.cpp:2477:    // TODO: refactor [TAG_KV_CACHE_SHARE_CELLS]
src/llama-kv-cache.cpp:2486:    // TODO: fix incosistent handling of `seq_id < 0` and `seq_id == -1` in the codebase [TAG_LLAMA_SEQ_ID_NEG]
src/llama-kv-cache.h:96:    // TODO: refactor the memory instances to not depend on `llama_model`
src/llama-kv-cache.h:200:    // TODO: allow slices with coupled sequences
src/llama-kv-cache.h:339:    // TODO: temporary until we refactor to be able to share the same cells between 2 kv caches [TAG_KV_CACHE_SHARE_CELLS]
src/llama-kv-cells.h:75:// TODO: add unit tests
src/llama-memory-hybrid-idx.cpp:119:            // TODO: will the recurrent cache be in an undefined context at this point?
src/llama-memory-hybrid-iswa.cpp:107:            // TODO: will the recurrent cache be in an undefined context at this point?
src/llama-memory-hybrid.cpp:109:            // TODO: will the recurrent cache be in an undefined context at this point?
src/llama-memory-recurrent.cpp:497:                // TODO: non-sequential equal split can be done if using unified KV cache
src/llama-memory-recurrent.cpp:540:    // TODO: optimize
src/llama-memory-recurrent.cpp:592:                // TODO: would it be possible to resize the cache instead?
src/llama-memory-recurrent.cpp:746:        // TODO: bake-in src refcounts in the cell metadata
src/llama-memory-recurrent.cpp:869:        // TODO: fix incosistent handling of `seq_id < 0` and `seq_id == -1` in the codebase [TAG_LLAMA_SEQ_ID_NEG]
src/llama-memory-recurrent.cpp:1379:    // TODO: fix incosistent handling of `seq_id < 0` and `seq_id == -1` in the codebase [TAG_LLAMA_SEQ_ID_NEG]
src/llama-memory-recurrent.h:15:// TODO: extract the cache state used for graph computation into llama_memory_recurrent_context_i
src/llama-memory-recurrent.h:92:    // TODO: optimize for recurrent state needs
src/llama-memory-recurrent.h:221:    // TODO: extract all the state like `head` and `n` here
src/llama-mmap.cpp:49:// TODO: consider moving to llama-impl.h if needed in more places
src/llama-mmap.cpp:1130:        // TODO: in a follow-up, use posix_madvise(.., POSIX_MADV_WILLNEED) to match the rest of this file
src/llama-model-loader.cpp:537:    // TODO: this is not very clever - figure out something better
src/llama-model-loader.cpp:819:    // TODO: make optional
src/llama-model-loader.cpp:1133:                // FIXME
src/llama-model-saver.cpp:121:            tensor_name == "rope_factors_short.weight"); // FIXME
src/llama-model-saver.cpp:143:            // FIXME should this be treated as flags?
src/llama-model-saver.cpp:436:    // TODO: implement split file support
src/llama-model-saver.cpp:462:    // FIXME llama_token is type i32 but when reading in a GGUF file u32 is expected, not an issue for writing though
src/llama-model-saver.cpp:488:    // TODO: implement LoRA support
src/llama-model.cpp:772:        // TODO: deduplicate condition [TAG_SPLIT_QGATE_QWEN]
src/llama-model.cpp:1007:                // TODO: deduplicate condition [TAG_SPLIT_QGATE_QWEN]
src/llama-model.cpp:1041:                // TODO: deduplicate condition [TAG_SPLIT_QGATE_QWEN]
src/llama-model.cpp:1755:    // TODO: Handle SWA metadata similarly when models start implementing it
src/llama-model.cpp:1998:        // TODO: move to a separate function
src/llama-model.cpp:2082:            // FIXME: workaround for CPU backend buft having a NULL device
src/llama-model.cpp:3057:        // TODO: start reading the actual value of mscale and handle the case where it is not 1.0f
src/llama-model.cpp:3266:    // TODO: move reranking logic here and generalize
src/llama-model.h:1224:// TODO: remove
src/llama-quant.cpp:534:    // TODO: avoid hardcoded tensor names - use the TN_* constants
src/llama-quant.cpp:584:    // TODO: nemotron 3 super shares ffn_latent and afmoe, bailingmoe3, dots3note, hy-v4, kimi-k3 and laguna share attn_gate.
src/llama-quant.cpp:685:            // TODO: explore better strategies
src/llama-quant.cpp:692:            // TODO: explore better strategies
src/llama-sampler.cpp:1131:    // TODO: refactor + fix naming
src/llama-vocab.cpp:253:// TODO: there are a lot of common parts between spm and bpe tokenizers, should be refactored and reused
src/llama-vocab.cpp:993:            // TODO: the converter also writes tokenizer.ggml.normalizer.nfc (read for UGM only); gate BPE on that flag once #30708 lands
src/llama-vocab.cpp:1230:    // TODO: reduce string copies by using cpts_offs array
src/llama-vocab.cpp:2434:    // TODO: should we set all of these to LLAMA_TOKEN_NULL?
src/llama-vocab.cpp:3211:        if (toktypes) {  //TODO: remove, required until per token attributes are available from GGUF file
src/llama-vocab.cpp:3392:        // TODO: convert scripts should provide these tokens through the KV metadata LLM_KV_TOKENIZER_...
src/llama-vocab.cpp:3675:        // TODO: workaround for o200k_harmony and solar-open tokenizer: the "<|end|>" token should not be EOG
src/llama-vocab.cpp:3788:    //TODO: Extract attributes from GGUF file.
src/llama-vocab.cpp:4287:                // TODO: honor metaspace_prepend_scheme
src/llama-vocab.cpp:4575:    // TODO: honor metaspace_prepend_scheme for the other vocab types
src/llama-vocab.cpp:4604:        // first pass: characters ?!.,  //TODO: where do these characters come from?
src/llama-vocab.h:114:        // TODO: clean_text, handle_chinese_chars
src/llama.cpp:403:    // TODO: remove
src/models/baichuan.cpp:12:        // TODO: become GGUF KV parameter
src/models/bitnet.cpp:147:    // FIXME: do not use model.tok_embd directly, duplicate as model.output
src/models/bloom.cpp:17:    // TODO: become GGUF KV parameter
src/models/chameleon.cpp:178:    // TODO: this suppresses the output of image tokens, which is required to enable text-only outputs.
src/models/clef.cpp:148:    // TODO: support multiple sequences
src/models/cohere2moe.cpp:295:    // TODO: extract in a common llm_graph_context::build_inp_embd_h()
src/models/cohere2moe.cpp:304:    // TODO: make static using `ggml_build_forward_select()`
src/models/deepseek2.cpp:54:    ml.get_key(LLM_KV_ATTENTION_TEMPERATURE_LENGTH, hparams.n_attn_temp_floor_scale, false); // FIXME why not use temperature_length?
src/models/deepseek32.cpp:525:    // TODO: extract in a common llm_graph_context::build_inp_embd_h()
src/models/dspark.cpp:381:    // TODO: without rnn_state the in-graph chain is greedy (argmax); sampling params affect only the final
src/models/falcon-h1.cpp:44:    const int64_t ssm_intermediate_size = hparams.ssm_d_inner; // TODO expand
src/models/gemma3.cpp:95:    // TODO: is causal == true correct? might need some changes
src/models/gemma3n.cpp:120:    // TODO: is causal == true correct? might need some changes
src/models/gemma3n.cpp:299:    // TODO: move this to right after the last KV layer
src/models/gemma3n.cpp:344:        // TODO: verify if this is the correct behavior in transformers implementation
src/models/gemma4.cpp:215:    // TODO: is causal == true correct? might need some changes
src/models/gemma4.cpp:564:    // TODO: use ggml_build_forward_select
src/models/gemma4.cpp:574:        // TODO: verify if this is the correct behavior in transformers implementation
src/models/glm-dsa.cpp:574:    // TODO: extract in a common llm_graph_context::build_inp_embd_h()
src/models/granite-switch.cpp:226:    // TODO: support raw embedding input (multimodal / pre-embedded tokens) when needed
src/models/grovemoe.cpp:155:        // TODO: Only do the expert selection and weights once
src/models/jais.cpp:10:        /* TODO: add variants */
src/models/jamba.cpp:16:        // TODO: Jamba layers are a bit heterogeneous, so naming this is hard.
src/models/mamba-base.cpp:137:        // TODO: skip computing output earlier for unused tokens
src/models/mamba-base.cpp:247:            // TODO: use semistructured matrices to implement state-space duality
src/models/mamba-base.cpp:270:        // TODO: skip computing output earlier for unused tokens
src/models/mellum.cpp:256:    // TODO: extract in a common llm_graph_context::build_inp_embd_h()
src/models/mellum.cpp:267:    // TODO: make static using `ggml_build_forward_select()`
src/models/minicpm3.cpp:64:    //TODO: if the model varies, these parameters need to be read from the model
src/models/minicpm3.cpp:187:        const float scale_res = scale_depth/sqrtf(float(n_layer)); // TODO: is this correct?
src/models/minimax-01.cpp:274:            // TODO unneeded - any way to make conv states optional in recurrent memory?
src/models/minimax-m3.cpp:254:    // TODO: avoid such kind of complexity in the model graphs
src/models/mistral3.cpp:13:    // TODO: maybe add n_attn_temp_floor_scale as a separate KV?
src/models/models.h:1001:        // TODO: refactor in common "per-layer" functionality [TAG_PER_LAYER]
src/models/models.h:1026:        // TODO: refactor in common "per-layer" functionality [TAG_PER_LAYER]
src/models/mpt.cpp:51:        // FIXME test-llama-archs crashes if q_norm is created
src/models/phi3.cpp:19:        // TODO: fix conversion scripts to correctly populate `n_swa` and `n_swa_pattern`
src/models/qwen35.cpp:562:    // TODO: extract in a common llm_graph_context::build_inp_embd_h()
src/models/qwen35.cpp:571:    // TODO: make static using `ggml_build_forward_select()`
src/models/qwen35moe.cpp:606:    // TODO: extract in a common llm_graph_context::build_inp_embd_h()
src/models/qwen35moe.cpp:615:    // TODO: make static using `ggml_build_forward_select()`
src/models/qwen3next.cpp:518:    // TODO: avoid repeats for fused GDN, needs broadcast configuration for GDN op [TAG_GGML_GDN_BCAST]
src/models/qwen3next.cpp:639:    // TODO: extract in a common llm_graph_context::build_inp_embd_h()
src/models/qwen3next.cpp:648:    // TODO: make static using `ggml_build_forward_select()`
src/models/qwen4exp.cpp:1195:    // TODO: figure out to reduce the large copmute buffer that this creates
src/models/refact.cpp:11:    // TODO: become GGUF KV parameter
src/unicode.h:7:// TODO: reimplement this structure in endian-independent way
tests/CMakeLists.txt:212:    # TODO: disabled due to slowness
tests/CMakeLists.txt:365:  # TODO: repair known memory leaks
tests/test-backend-ops/attention.cpp:168:                // FIXME: support gradients with n_offs > 0
tests/test-backend-ops/attention.cpp:182:                // FIXME: support gradients with n_offs > 0
tests/test-backend-ops/attention.cpp:194:                // FIXME: support gradients with n_offs > 0
tests/test-backend-ops/common.cpp:55:    GGML_TYPE_MXFP4, GGML_TYPE_NVFP4, // TODO: or "other"
tests/test-backend-ops/common.cpp:1866:                // TODO: Make a template or something
tests/test-backend-ops/common.cpp:1951:    // TODO: SYCL is not deterministic yet, it gathers the ties with an atomic counter
tests/test-backend-ops/fusion.cpp:4746:    // TODO: the max_nmse_err() for these cases is not estimated correctly causing sporadic false failures.
tests/test-backend-ops/other.cpp:4351:                    continue; // TODO: add after WebGPU is fixed
tests/test-backend-sampler.cpp:878:    // TODO: biasing too much here makes the Vulkan sampling fail - should be investigated further
tests/test-backend-sampler.cpp:2097:// TODO: add usage, examples
tests/test-backend-sampler.cpp:2180:            // TODO: remove this when https://github.com/ggml-org/llama.cpp/pull/26592 is merged
tests/test-backend-sched.cpp:311:// TODO add tests for the auto-assign logic of nodes to backends of the scheduler. Possible tests:
tests/test-chat.cpp:440:// TODO: extract to common helper (copied from test-grammar-integration.cpp)
tests/test-chat.cpp:3877:        // TODO: pending support for WRAPPED_WITH_REASONING
tests/test-fp8.cpp:293:    // TODO: enable CPU KV cache tests with tensor split after the meta backend handles the attention transfers.
tests/test-grammar-integration.cpp:1668:            // TODO: The following line should fail, but currently it passes. `exclusiveMinimum` is not supported, as it would likely be too difficult to implement.
tests/test-grammar-integration.cpp:1675:            // TODO: The following line should fail, but currently it passes. `uniqueItems` is not supported, as it would likely be too difficult to implement.
tests/test-grammar-llguidance.cpp:1083:            // TODO: The following line should fail, but currently it passes. `uniqueItems` is not supported, as it would likely be too difficult to implement.
tests/test-grammar-parser.cpp:7:// TODO: shold not include libllama sources
tests/test-llama-archs.cpp:348:        // TODO: expand coverage to both GQA and MQA (see https://github.com/ggml-org/llama.cpp/pull/31401#pullrequestreview-5710165130)
tests/test-llama-archs.cpp:416:        n_vocab = 3072; // TODO: should be 4096, but user code cannot get `n_vocab_out` yet [TAG_LLAMA_N_VOCAB_OUT]
tests/test-llama-archs.cpp:1424:        return false; // FIXME CUDA backend crashes.
tests/test-llama-archs.cpp:1427:        return false; // FIXME adapter fixture
tests/test-llama-archs.cpp:1430:        return false; // FIXME Embedding (?) models produce inconsistent results.
tests/test-llama-archs.cpp:1433:        return false; // FIXME RWKV models hang indefinitely.
tests/test-llama-archs.cpp:1437:        return false; // TODO vocab
tests/test-llama-archs.cpp:1440:        return false; // TODO encoder without memory, a sequence must fit in one ubatch
tests/test-llama-archs.cpp:1443:        return false; // TODO tensor shapes
tests/test-llama-archs.cpp:1446:        return false; // TODO decision head tensors
tests/test-llama-archs.cpp:1454:    // FIXME: these hit scheduler/view-backed-output issues with WebGPU on CI.
tests/test-llama-archs.cpp:1462:    // FIXME: jamba produces incorrect output (~0.55 NMSE vs CPU) on the HIP
tests/test-llama-archs.cpp:1793:                        // TODO: the meta backend aborts with n_rs_seq > 0 (view of permuted tensor not implemented)
tests/test-llama-archs.cpp:1809:                        // FIXME: when adding a tensor to a gguf_context a copy is made, this changes the pointer which the meta backend
tests/test-opt.cpp:1:// TODO refactor
tests/test-quant-type-selection.cpp:229:  //{ "bartowski/Qwen_Qwen3.5-397B-A17B-GGUF",        "IQ1_S"  }, // TODO: swap with ggml-org if/when it's released
tests/test-quantize-fns.cpp:71:    // FIXME: why is done twice?
tools/cli/cli-ui.h:133:        // TODO: avoid using atexit() here by making `console` a singleton
tools/completion/completion.cpp:870:                    // TODO: one inconvenient of current chat template implementation is that we can't distinguish between user input and special tokens (prefix/postfix)
tools/cvector-generator/cvector-generator.cpp:87:        t_layer->data = malloc(n_bytes); // TODO @ngxson : get rid of this malloc somehow
tools/cvector-generator/cvector-generator.cpp:214:            t->data = malloc(ggml_nbytes(t)); // TODO: get rid of malloc if possible
tools/cvector-generator/cvector-generator.cpp:232:    // TODO @ngxson : maybe add option NOT to transpose v_diff; will be useful for "mean" method
tools/cvector-generator/cvector-generator.cpp:244:            diff->data = malloc(ggml_nbytes(diff)); // TODO: get rid of this malloc if possible
tools/cvector-generator/cvector-generator.cpp:290:        // TODO: customize padding token
tools/cvector-generator/pca.hpp:72:// TODO: enable Metal support when support for GGML_OP_SQRT is added
tools/cvector-generator/pca.hpp:139:    // TODO: buf_size must be able to scale with params.n_batch
tools/cvector-generator/pca.hpp:292:    // TODO @ngxson : The output vector is randomly inverted
tools/export-lora/export-lora.cpp:199:        // TODO: remove this when we can support merging subset of adapters. Ref: https://github.com/ggml-org/llama.cpp/pull/8607#discussion_r1686027777
tools/export-lora/export-lora.cpp:309:            // TODO: add support for quantized lora
tools/gguf-split/gguf-split.cpp:359:        // TODO: detect OS and use copy_file_range() here for better performance
tools/imatrix/imatrix.cpp:1577:                    // TODO: only get outputs when (params.process_output || params.compute_ppl)
tools/llama-bench/llama-bench.cpp:2081:                // HACK: the utf-8 character is 2 bytes
tools/mtmd/CMakeLists.txt:6:# TODO: add MTMD_VIDEO_METHOD in the future to select between ffmpeg and other backends
tools/mtmd/models/conformer.cpp:98:            // TODO @ngxson : some cont can/should be removed when ggml_mul_mat support these cases
tools/mtmd/models/conformer.cpp:164:            // TODO @ngxson : support this ops in ggml
tools/mtmd/models/fish-s2-spkenc.cpp:33:// TODO @ngxson: on Metal, residual codes match the reference less often than on CPU (89-98% vs 99%), maybe the fast-math sin
tools/mtmd/mtmd-audio.cpp:400:            // TODO: Handle short audio differently or return error
tools/mtmd/mtmd-audio.cpp:424:    // TODO: probably unnecessary here? (or better doing it in g_cache?)
tools/mtmd/mtmd-cli.cpp:98:    // TODO: support for --system-prompt with /clear command
tools/mtmd/mtmd-graph.cpp:604:        // TODO: this most likely requires GGML_PREC_BF16, but will enable it later to avoid scope-creep
tools/mtmd/mtmd-graph.cpp:1216:    // TODO [QWEN_VIDEO]: improve this in the future
tools/mtmd/mtmd-graph.h:16:    // TODO @ngxson : merge attn_mask and attn_mask_layers into one call
tools/mtmd/mtmd-graph.h:45:    float kq_scale; // TODO: maybe move this to hparams
tools/mtmd/mtmd-graph.h:48:    // TODO [QWEN_VIDEO]: improve this in the future
tools/mtmd/mtmd-graph.h:66:    // TODO: build_mm(w, b, x) to support bias
tools/mtmd/mtmd-helper-gen.cpp:2251:    // TODO: reuse the samplers of common (top-k, temperature, penalties) instead of this one
tools/mtmd/mtmd-helper-gen.cpp:5622:// TODO: add the polish attention bias (+1) towards the reference frames
tools/mtmd/mtmd-helper.cpp:92:            // TODO @ngxson : need to make sure only one image is processed at a time, and n_ubatch must be enough to hold the image
tools/mtmd/mtmd-helper.h:63:    // TODO @ngxson : allow "placeholder" bitmap output for counting tokens
tools/mtmd/mtmd-model.cpp:499:                        // TODO: verify the image_min_tokens
tools/mtmd/mtmd-model.cpp:576:                        // TODO: check kimivl preprocessor for exact values
tools/mtmd/mtmd-model.cpp:1111:                        // TODO: CUDA has no flash attention kernel for the depthformer head dim 32, enable it once it does
tools/mtmd/mtmd-model.cpp:1141:                        // TODO: hardcoded for now, read from code_predictor_config instead
tools/mtmd/mtmd-model.cpp:1597:        // TODO @ngxson : support both audio and video in the future
tools/mtmd/mtmd-model.cpp:2022:                        // TODO: this is a hack to support Yi-type llava
tools/mtmd/mtmd-model.cpp:4962:    // TODO: we don't support audio for Gemma 3N, but GGUF contains audio tensors
tools/mtmd/mtmd-model.cpp:5683:// TODO @ngxson : this is no longer correct with mtmd_batch API
tools/mtmd/mtmd-model.h:1718:    // TODO @ngxson : this is no longer correct with mtmd_batch API
tools/mtmd/mtmd-subcontext.cpp:118:// TODO: this is a stopgap: no single input is the worst case of every node (e.g. wide vs tall images),
tools/mtmd/mtmd-subcontext.cpp:245:        // TODO: improve this, move to per-model impl
tools/mtmd/mtmd-subcontext.h:242:    // TODO: remove encode_image() and always use batched version
tools/mtmd/mtmd.cpp:304:            // TODO: simplify this by repeating the last frame until it fits the temporal merge
tools/mtmd/mtmd.cpp:474:        // TODO: allow batching audio chunks of the same size
tools/mtmd/mtmd.cpp:909:    // TODO @ngxson : add timings
tools/mtmd/mtmd.cpp:1671:            // TODO @ngxson : this case is currently hit by mtmd_get_memory_usage
tools/mtmd/mtmd.cpp:1788:    std::vector<mtmd::bitmap> bm_from_lazy; // TODO @ngxson : refactor, free bm_from_lazy progressively
tools/mtmd/mtmd.cpp:2068:            // TODO @ngxson : this is quite hacky because preprocessor only support batch with one single element, that need to be fixed in the future (e.g. by changing the preprocessor interface always take single input)
tools/mtmd/mtmd.cpp:2209:                    // TODO @ngxson : maybe refactor this in the future
tools/mtmd/mtmd.cpp:2325:                    // TODO @ngxson : skip underlay processing if bitmap is placeholder
tools/mtmd/mtmd.cpp:2391:            // TODO: maybe support batching, but this may come with memory cost
tools/mtmd/mtmd.cpp:3560:            inp.temp  = 0.9f; // TODO: handle this on graph
tools/mtmd/mtmd.cpp:4855:    // TODO @ngxson : some models in the future may require hidden-state input, need to update this code later
tools/mtmd/mtmd.cpp:5803:        // TODO: better way to dump entry content?
tools/mtmd/mtmd.h:299:MTMD_API size_t       mtmd_image_tokens_get_n_tokens(const mtmd_image_tokens * image_tokens); // TODO: deprecate
tools/mtmd/mtmd.h:300:MTMD_API const char * mtmd_image_tokens_get_id      (const mtmd_image_tokens * image_tokens); // TODO: deprecate
tools/mtmd/mtmd.h:302:MTMD_API llama_pos    mtmd_image_tokens_get_n_pos   (const mtmd_image_tokens * image_tokens); // TODO: deprecate
tools/perplexity/perplexity.cpp:854:    // TODO: this could be made smaller; it's currently the worst-case size
tools/perplexity/perplexity.cpp:890:                // TODO: don't evaluate the last token of each sequence
tools/perplexity/perplexity.cpp:1129:        // TODO: the last token of each of the sequences don't need to be evaluated
tools/perplexity/perplexity.cpp:1151:    // TODO: this could be made smaller; it's currently the worst-case size
tools/perplexity/perplexity.cpp:1183:                // TODO: end before the last token, no need to predict past the end of the sequences
tools/perplexity/perplexity.cpp:1228:            // FIXME: this uses the wrong first logits when not skipping the choice word
tools/perplexity/perplexity.cpp:1559:                // TODO: don't evaluate the last token of each sequence
tools/quantize/quantize.cpp:809:            // TODO: list multiple datasets when there are more than one
tools/results/results.cpp:100:        GGML_ASSERT(path_model_disk == params.model.path); // TODO better checks
tools/server/server-chat.cpp:732:    // TODO @ngxson : this function may need to be improved in the future
tools/server/server-common.cpp:1399:        // TODO @ngxson : maybe make these params configurable
tools/server/server-common.cpp:1755:    // TODO: The response format of this option is not yet OAI-compatible, but seems like no one really using it; We may need to fix it in the future
tools/server/server-common.cpp:1940:// TODO: reuse llama_detokenize
tools/server/server-common.cpp:2082:    // TODO: optimize this block by reducing memory allocations and movement
tools/server/server-common.cpp:2103:        // TODO: make project name an input
tools/server/server-common.cpp:2132:        // TODO: current filename
tools/server/server-common.h:198:    // TODO: server_tokens should be copyable - remove this:
tools/server/server-common.h:424:// TODO: move it to server-task.cpp
tools/server/server-common.h:431:// TODO: move it to server-task.cpp
tools/server/server-common.h:643:// TODO: move these to server-task.cpp
tools/server/server-context.cpp:326:    // TODO: move members that belong to the task (such as `generated`, `has_new_line`) to task_results_state
tools/server/server-context.cpp:605:        // TODO: batch them along the sequence dimension, this needs ubatches of sequences with unequal lengths
tools/server/server-context.cpp:984:    // TODO @ngxson : move this log line to debug when it become more stable
tools/server/server-context.cpp:1661:            // TODO: test the memory with a bounded rollback (RS), then enable it
tools/server/server-context.cpp:1676:                // TODO: the SWA cache reuses a cell only if it has 1 sequence, so the shared cells fill it up
tools/server/server-context.cpp:2153:    // TODO: improve logic
tools/server/server-context.cpp:2221:            // TODO: This will error out if a user requests two aloras, but only
tools/server/server-context.cpp:2333:            // TODO: getting pre sampling logits is not yet supported with backend sampling
tools/server/server-context.cpp:2336:            // TODO: check verify if this actually works with TTS
tools/server/server-context.cpp:2339:            // TODO: tmp until backend sampling is fully implemented
tools/server/server-context.cpp:2475:                // TODO: improve by not doing it more than once for each new line
tools/server/server-context.cpp:3043:        // TODO: here we incorrectly deterimne that the saved checkpoint data covers the [pos_min, pos_max] range
tools/server/server-context.cpp:3662:                    // TODO @ngxson : make lora_adapters a dedicated member of server_context
tools/server/server-context.cpp:3693:                    // TODO @ngxson : make lora_adapters a dedicated member of server_context
tools/server/server-context.cpp:3914:            // TODO @ngxson : alora handling is too messy, need to refactor it to be more clear and maintainable
tools/server/server-context.cpp:3934:                // TODO @ngxson : maybe handle n_batch == 1 here instead of inside decode()
tools/server/server-context.cpp:4079:        // TODO: simplify and improve
tools/server/server-context.cpp:4241:            // TODO: avoid restoring the draft context and re-evaluating the drafted tokens when not needed [TAG_SPEC_AVOID_DRAFT_REEVAL]
tools/server/server-context.cpp:4352:                    // TODO: maybe move branch to outside of this loop in the future
tools/server/server-context.cpp:4388:                        // TODO: support memory-less logits computation
tools/server/server-context.cpp:4729:                    // TODO: do the same for all models, then remove process_mtmd_chunk()
tools/server/server-context.cpp:4901:                    // TODO: is this check needed?
tools/server/server-context.cpp:4931:    // TODO @ngxson : maybe remove this once we use "mixed" batch everywhere
tools/server/server-context.cpp:5081:        // TODO @ngxson : dft model may have different n_embd than the tgt model, so we check & reject if that's the case
tools/server/server-context.cpp:5110:            // TODO: should a request be paused before n_batch is halved down to 1?
tools/server/server-context.cpp:5122:                    // TODO: try to terminate only the largest active slot/sequence and continue with the rest
tools/server/server-context.cpp:5132:                    // TODO: update slot state based on llama_memory_seq_pos_min() and llama_memory_seq_pos_max()
tools/server/server-context.cpp:5136:                // TODO: handle ret == 2 (abort) when we start aborting
tools/server/server-context.cpp:5170:        // TODO: avoid restoring the draft context and re-evaluating the drafted tokens when not needed [TAG_SPEC_AVOID_DRAFT_REEVAL]
tools/server/server-context.cpp:5182:                // TODO: handle error
tools/server/server-context.cpp:5221:        // TODO @ngxson : it's tricky to make sub-batch compatible with common_sampler_sample_and_accept_n,
tools/server/server-context.cpp:5317:            result.prob         = 1.0f; // TODO: set it here instead of doing inside populate_token_probs
tools/server/server-context.cpp:5766:        // TODO: this log can become very long, put it behind a flag or think about a more compact format
tools/server/server-context.cpp:5793:        // tasks.reserve(inputs.size()); // TODO: this is inaccurate due to child tasks
tools/server/server-context.cpp:5797:            // TODO: one task per media chunk, then join the transcripts
tools/server/server-context.cpp:6427:            tokenized_prompts[0].get_tokens() // TODO: this could maybe be multimodal.
tools/server/server-http.cpp:268:    // srv->set_logger(log_server_request); // TODO @ngxson : this is too spamy, no very useful; improve it in the future
tools/server/server-models.cpp:15:#include <cpp-httplib/httplib.h> // TODO: remove this once we use HTTP client from download.h
tools/server/server-models.cpp:460:    // TODO: maybe validate preset before rendering ?
tools/server/server-models.cpp:2588:                // TODO: add support for this in Llama Chat
tools/server/server-models.cpp:2743:                // TODO: add other fields from the GGUF metadata
tools/server/server-models.h:38:    // TODO: also add downloading state when the logic is added
tools/server/server-schema.cpp:73:    // TODO: implement t_max_prompt_ms
tools/server/server-schema.cpp:200:    // TODO: to keep things simple, we disable speculative parameter adjustments for now
tools/server/server-schema.cpp:202:    // TODO: for now, be able to adjust only the draft-model based speculative parameters
tools/server/server-schema.cpp:589:    // TODO @ngxson : change the default values based on model
tools/server/server-slot-sched.h:31:    // TODO: slot files do not store it
tools/server/server-task.cpp:70:            {"n_predict",                 n_predict}, // TODO: deduplicate?
tools/server/server-task.cpp:124:        {"n_predict",                 n_predict}, // TODO: deduplicate?
tools/server/server-task.h:11:// TODO: prevent including the whole server-common.h as we only use server_tokens
tools/server/server-task.h:37:// TODO: change this to more generic "response_format" to replace the "format_response_*" in server-common
tools/server/server-task.h:97:    int64_t t_max_prompt_ms  = -1; // TODO: implement
tools/server/server-task.h:175:    // TODO @ngxson : remove this field and implement a mapping task_id -> idx in the response_reader
tools/server/server-task.h:373:    // TODO @ngxson : remove this field and implement a mapping task_id -> idx in the response_reader
tools/server/server.cpp:147:        // TODO @ngxson : fix this after the refactoring of the mtmd_encode interface, so the slots can run in parallel
tools/server/server.cpp:148:        // TODO: handle the -hf case: model.path is empty until the model is downloaded, so enc-dec models
tools/server/server.cpp:548:    // TODO: mmproj is not in llama_get_memory_breakdown, a multimodal model is underestimated
tools/server/tests/unit/test_chat_completion.py:355:    # [{"content": "hello"}], # TODO: should not be a valid case
tools/server/tests/unit/test_completion.py:210:            "cache_prompt": False,  # TODO: remove this once test_cache_vs_nocache_prompt is fixed
tools/server/tests/unit/test_completion.py:228:            "cache_prompt": False,  # TODO: remove this once test_cache_vs_nocache_prompt is fixed
tools/server/tests/unit/test_completion.py:234:# TODO figure why it don't work with temperature = 1
tools/server/tests/unit/test_completion.py:248:            "cache_prompt": False,  # TODO: remove this once test_cache_vs_nocache_prompt is fixed
tools/server/tests/unit/test_completion.py:440:        # FIXME: the result is not deterministic when using other slot than slot 0
tools/server/tests/unit/test_lora.py:59:            "cache_prompt": False, # TODO: remove this once test_cache_vs_nocache_prompt is fixed
tools/server/tests/unit/test_lora.py:183:        # TODO: find & add other lora adapters for this model
tools/server/tests/unit/test_lora.py:209:            "cache_prompt": False, # TODO: remove this once test_cache_vs_nocache_prompt is fixed
tools/server/tests/unit/test_tool_call.py:438:    # TODO: fix these (wrong results, either didn't respect decimal instruction or got wrong value)
tools/server/tests/unit/test_vision_api.py:80:        # TODO @ngxson : test with multiple images, no images and with audio
tools/tokenize/tokenize.cpp:89:        // TODO: reporting invalid_utf8 would be useful on non-Windows too.
ui/apps/chat/src/lib/components/app/chat/ChatForm/ChatForm.svelte:321:		// TODO: no typed pickers with an on-screen keyboard for now: each mobile browser moves
```

