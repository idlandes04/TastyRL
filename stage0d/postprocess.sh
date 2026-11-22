#!/usr/bin/env bash
set -euo pipefail
source stage0d/env.sh
export CUDA_VISIBLE_DEVICES=""
python stage0d/expanded_g.py
python stage0d/extras.py
python stage0d/paired.py
python stage0d/validate.py
python stage0d/index.py
/home/isaac/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python stage0d/report.py
