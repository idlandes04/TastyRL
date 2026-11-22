#!/usr/bin/env bash
set -euo pipefail
source stage0d/env.sh
export CUDA_VISIBLE_DEVICES="" PYTHONPATH="$PWD/stage0f:$PWD/stage0e:$PYTHONPATH"
python stage0f/progress.py
for label in RLVR1 $(seq 200 200 2600 | sed 's/^/step_/') DPO; do
 until [[ -f stage0f/$label-receipt.json ]]; do sleep 15; done
 python stage0f/progress.py
done
