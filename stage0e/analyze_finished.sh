#!/usr/bin/env bash
set -euo pipefail
for model in RLVR1 DPO; do
 raw=stage0e/raw/$model-0e-$model.jsonl
 count=$(wc -l < "stage0e/manifests/0e-$model.jsonl")
 until [[ -f $raw ]] && [[ $(wc -l < "$raw") -eq $count ]]; do sleep 15; done
 bash stage0e/after_model.sh "$model" > "stage0e/logs/$model-scoring.log" 2>&1
done
