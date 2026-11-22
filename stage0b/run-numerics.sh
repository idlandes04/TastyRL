#!/usr/bin/env bash
set -euo pipefail
source scripts/env.sh
out="stage0b/$1"
shift
mkdir "$out"
export PYTHONPATH="$PWD/scripts:$PWD/vendor/open-instruct" LOCAL_RANK=0 RANK=0 WORLD_SIZE=1 MASTER_ADDR=127.0.0.1 MASTER_PORT=29917 OMP_NUM_THREADS=2 HF_HUB_OFFLINE=1
export TORCH_EXTENSIONS_DIR="$PWD/.local/cache/torch-extensions" PATH="$PWD/.venv-train/bin:$PATH" PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
nvidia-smi --query-gpu=timestamp,memory.used,memory.total --format=csv,noheader,nounits -lms 250 > "$out/gpu.csv" &
sampler_pid=$!
trap 'kill "$sampler_pid" 2>/dev/null || true' EXIT
.venv-train/bin/python -u stage0b/numerics.py "$out" "$@" > "$out/log.txt" 2>&1
