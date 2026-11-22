#!/usr/bin/env bash
set -euo pipefail
source stage0d/env.sh
export CUDA_VISIBLE_DEVICES=""
model=$1
python -u stage0e/score.py "$model"
python -u stage0e/analyze.py "$model"
