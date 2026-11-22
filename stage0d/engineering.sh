#!/usr/bin/env bash
set -euo pipefail
source stage0d/env.sh
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
record() {
    local label="$1"
    shift
    nvidia-smi --query-gpu=timestamp,memory.used --format=csv,noheader,nounits -lms 200 >"stage0d/logs/$label-gpu.csv" &
    local sampler=$!
    local rc=0
    python -u "$@" >"stage0d/logs/$label.log" 2>&1 || rc=$?
    kill "$sampler" 2>/dev/null || true
    wait "$sampler" 2>/dev/null || true
    return "$rc"
}
record N-cuda stage0d/fp32.py rng
record L-rollout stage0d/fp32.py rollout
record L-learn stage0d/fp32.py learn
record L-eval stage0d/fp32.py eval
python - <<'PY'
from pathlib import Path
p=Path('.t/stage0d-fp32-policy/model.safetensors')
assert p.is_file() and p.stat().st_size>5*1024**3 and Path('stage0d/L-eval.json').is_file()
p.unlink()
PY
record M stage0d/fidelity.py
