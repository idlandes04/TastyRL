#!/usr/bin/env bash
set -euo pipefail
source scripts/env.sh
export PYTHONPATH="$PWD/stage0b:$PWD/scripts:$PWD/vendor/open-instruct" HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 OMP_NUM_THREADS=2
export PATH="$PWD/.venv-train/bin:$PATH" VLLM_WORKER_MULTIPROC_METHOD=spawn
if [[ "${3:-}" == invariant* ]]; then export VLLM_BATCH_INVARIANT=1 VLLM_ATTENTION_BACKEND=FLASH_ATTN; fi
exec .venv-train/bin/python -u stage0b/inference.py "$@"
