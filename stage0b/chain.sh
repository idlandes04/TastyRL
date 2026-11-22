#!/usr/bin/env bash
set -euo pipefail
test "$(wc -l <stage0b/RLVR1-invariant-forward.jsonl)" -eq 1500
for spec in 'RLVR1 reverse invariant' 'RLVR1 forward legacy' 'RLVR1 reverse legacy' 'RLVR1 sample invariant' 'RLVR1 neutral invariant' 'DPO forward invariant' 'DPO reverse invariant' 'DPO neutral invariant'; do
    read -r label job mode <<< "$spec"
    log="stage0b/$label-$mode-$job.log"
    bash stage0b/infer.sh "$label" "$job" "$mode" >> "$log" 2>&1
done
