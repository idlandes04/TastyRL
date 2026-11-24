#!/bin/bash
set -eo pipefail
source experiment2/env.sh
test -s experiment2/stage_a/verified.json
for model in DPO RLVR1; do
    python -u experiment2/generate.py B "$model" >> "experiment2/logs/$model-B.log" 2>&1
done
python experiment2/measure.py B
python experiment2/verify_stage.py B
runtime=/home/isaac/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python
"$runtime" experiment2/report_results.py B
"$runtime" .t/stage-pdf-inspect.py output/pdf/Taste-RL-Experiment-2-Stage-B.pdf .t/experiment2-B-render
python experiment2/publish.py B
