#!/usr/bin/env bash
set -euo pipefail
bash stage0b/run-numerics.sh numerics-04
bash stage0b/run-numerics.sh numerics-05 --corpus sft
bash stage0c/sweep.sh base --limit 24 >stage0c/base-pilot.log 2>&1
bash stage0c/sweep.sh base --limit 24 --replay >stage0c/base-pilot-replay.log 2>&1
bash stage0c/sweep.sh base >stage0c/base.log 2>&1
bash stage0c/sweep.sh caps-manifest >stage0c/caps-manifest.log 2>&1
bash stage0c/sweep.sh caps >stage0c/caps.log 2>&1
source scripts/env.sh
export PYTHONPATH="$PWD/stage0b:$PWD/scripts:$PWD/vendor/open-instruct"
.venv-train/bin/python stage0c/summarize.py >stage0c/score.log 2>&1
bash stage0c/sweep.sh base --replay >stage0c/base-replay.log 2>&1
bash stage0c/sweep.sh caps --replay >stage0c/caps-replay.log 2>&1
.venv-train/bin/python stage0b/report_stage.py
