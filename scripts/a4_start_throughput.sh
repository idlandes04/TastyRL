#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")/.."
source scripts/env.sh
export PYTHONPATH="$PWD/scripts:$PWD/vendor/open-instruct:$PWD/vendor/olmes"
.venv-train/bin/python scripts/a4_release.py > logs/a4-release.log 2>&1
.venv/bin/python -c 'from pathlib import Path; import json; assert json.loads(Path("evidence/a4/go.json").read_text())["proceed"]'
git add -- artifacts archive evidence logs manifests PHASE0.md PHASE0-A4.md PHASE0-CONSTRAINTS.md RESULTS.md results.json scripts tests METHODS.md RUNS.md
git commit -qm "Deliver Amendment 4 release baselines and conditional go"
.venv/bin/python scripts/recheck_protocol.py 1 > logs/phase1-protocol.log
.venv/bin/python scripts/trainer.py throughput-01 --arm C --seed 1 --steps 50
