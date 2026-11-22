#!/usr/bin/env bash
set -euo pipefail
source stage0d/env.sh
export CUDA_VISIBLE_DEVICES="" PYTHONPATH="$PWD/stage0f:$PWD/stage0e:$PYTHONPATH"
rt=/home/isaac/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python
python stage0f/verify_saved.py
python stage0f/analysis_f.py
python stage0f/hist_detail.py
python stage0f/index_f.py
python stage0f/figures.py
"$rt" stage0f/report_f.py
pdfinfo output/pdf/Taste-RL-Stage-0f.pdf
