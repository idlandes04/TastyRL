#!/usr/bin/env bash
set -euo pipefail
source stage0d/env.sh
log=stage0d/logs
wait "$@" 2>/dev/null || true
python - <<'PY'
import os,select,json
from pathlib import Path
pid=352527
try:
 fd=os.pidfd_open(pid)
 assert b'stage0d/infer.py' in Path(f'/proc/{pid}/cmdline').read_bytes()
 poll=select.poll();poll.register(fd,select.POLLIN);poll.poll();os.close(fd)
except ProcessLookupError:pass
for f,n in [('gsm',3000),('asdiv',1500)]:
 with open(f'stage0d/raw/DPO-I-{f}.jsonl') as s:assert sum(1 for r in s)==n
PY
CUDA_VISIBLE_DEVICES="" python stage0d/metrics.py I > "$log/I-score.log" 2>&1 &
scorer=$!
bash stage0d/engineering.sh > "$log/engineering.log" 2>&1 || echo 'Engineering task needs review' >&2
wait "$scorer"
for model in DPO RLVR1; do
 for phase in initial derived; do
  if [[ ! -e "stage0d/manifests/$model-$phase.jsonl" ]]; then python stage0d/design.py "$model" "$phase"; fi
  bash stage0d/infer.sh "$model" fp32 "$model-$phase" > "$log/$model-$phase.log" 2>&1
  CUDA_VISIBLE_DEVICES="" python stage0d/metrics.py "$model" "$phase" > "$log/$model-$phase-score.log" 2>&1
 done
done
CUDA_VISIBLE_DEVICES="" python stage0d/metrics.py J
for model in RLVR1 DPO; do
 python stage0d/design.py "$model" confirm
 if [[ -s "stage0d/manifests/$model-confirm.jsonl" ]]; then bash stage0d/infer.sh "$model" fp32 "$model-confirm" > "$log/$model-confirm.log" 2>&1; fi
 CUDA_VISIBLE_DEVICES="" python stage0d/metrics.py "$model" confirm
done
