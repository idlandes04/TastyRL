#!/usr/bin/env bash
set -eu
source "$(dirname "$0")/env.sh"
cd "$TASTY_ROOT"
export PYTHONPATH="$TASTY_ROOT/vendor/open-instruct:$TASTY_ROOT/scripts"
test -s models/DPO/pytorch_model.bin
.venv-train/bin/python scripts/qa_selection.py score
