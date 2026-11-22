#!/usr/bin/env bash
set -euo pipefail
source scripts/env.sh
export PYTHONPATH="$PWD/stage0c:$PWD/stage0b:$PWD/scripts:$PWD/vendor/open-instruct" OMP_NUM_THREADS=2 HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1
export PATH="$PWD/.venv-train/bin:$PATH" NVIDIA_TF32_OVERRIDE=0 TRITON_F32_DEFAULT=ieee CUBLAS_WORKSPACE_CONFIG=:4096:8
export VLLM_ENABLE_V1_MULTIPROCESSING=0 VLLM_ATTENTION_BACKEND=TRITON_ATTN
exec .venv-train/bin/python -u stage0c/sweep.py "$@"
