#!/usr/bin/env bash
# Publish finalized blocks and perform the final release-only delivery checks.
set -eu
cd "$(dirname "$0")/.."
source scripts/env.sh
export PYTHONPATH="$PWD/scripts:$PWD/vendor/open-instruct"
controller_pid="$1"
before=""
while test -d "/proc/$controller_pid"; do
    count=$(find artifacts -mindepth 2 -maxdepth 2 -type f -name 'E[234]-*.jsonl' | wc -l)
    if test "$count" != "$before"; then
        .venv-train/bin/python scripts/partial_grid.py DPO-released RLVR1-released Instruct-released
        before="$count"
    fi
    sleep 45
done
if test -f artifacts/Instruct-released/behavior-summary.json && test -f artifacts/Instruct-released/E4-choices.jsonl; then
    .venv-train/bin/python scripts/phase0_delivery.py
fi
