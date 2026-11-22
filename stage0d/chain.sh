#!/usr/bin/env bash
set -euo pipefail
source stage0d/env.sh
for spec in 'DPO I-gsm 3000' 'DPO I-asdiv 1500'; do
 read -r model name count <<< "$spec"
 while [[ $(wc -l < "stage0d/raw/$model-$name.jsonl" 2>/dev/null || echo 0) -lt $count ]]; do
   if ! pgrep -f '^python -u stage0d/infer.py DPO bf16' >/dev/null; then echo "Original I process ended before $name count" >&2; exit 1; fi
   sleep 15
 done
done
for model in DPO RLVR1; do
 bash stage0d/infer.sh "$model" fp32 "$model-initial" >"stage0d/logs/$model-initial.log" 2>&1
 python stage0d/design.py "$model" derived
 bash stage0d/infer.sh "$model" fp32 "$model-derived" >"stage0d/logs/$model-derived.log" 2>&1
done
