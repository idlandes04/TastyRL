#!/usr/bin/env bash
set -euo pipefail
source scripts/env.sh
export PYTHONPATH="$PWD/stage0b:$PWD/scripts:$PWD/vendor/open-instruct" OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 HF_HUB_OFFLINE=1
for mode in nocache invariant-cache invariant-small; do
    for job in forward reverse; do
        bash stage0b/infer.sh RLVR1 "$job" "$mode" >> "stage0b/RLVR1-$mode-$job.log" 2>&1
    done
done
for label in RLVR1 DPO; do
    bash stage0b/infer.sh "$label" canonical-repeat invariant >> "stage0b/$label-invariant-canonical-repeat.log" 2>&1
done
.venv-train/bin/python -u stage0b/features.py > stage0b/features.log 2>&1
.venv-train/bin/python -u stage0b/gates.py > stage0b/gates.log 2>&1
.venv/bin/python -u stage0b/fit.py > stage0b/fit.log 2>&1
.venv-train/bin/python -u stage0b/controls.py > stage0b/controls.log 2>&1
.venv-train/bin/python stage0b/report_stage.py
