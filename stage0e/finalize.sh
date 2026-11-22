#!/usr/bin/env bash
set -euo pipefail
source stage0d/env.sh
export CUDA_VISIBLE_DEVICES=""
python stage0e/verify.py
rt=/home/isaac/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python
"$rt" stage0e/report_e.py
pdfinfo output/pdf/Taste-RL-Stage-0e.pdf
