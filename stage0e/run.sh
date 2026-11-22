#!/usr/bin/env bash
set -euo pipefail
source stage0d/env.sh
for model in RLVR1 DPO; do
 python -u stage0e/run_inference.py "$model" >"stage0e/logs/$model.log" 2>&1
done
