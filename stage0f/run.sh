#!/usr/bin/env bash
set -euo pipefail
source stage0d/env.sh
export PYTHONPATH="$PWD/stage0f:$PWD/stage0e:$PYTHONPATH"
# Overlap downloading one immutable revision with inference on the preceding
# revision. Keep at most two transient weight files on disk.
labels=(RLVR1)
for ((step=200; step<=2600; step+=200)); do labels+=("step_$step"); done
labels+=(DPO)
download_pid=""
download_label=""
needs_weights() {
 [[ $1 == step_* && ! -f stage0f/$1-receipt.json && -s stage0f/manifests/0f-$1.jsonl ]]
}
fetch_one() {
 python -u stage0f/branches.py "$1" >"stage0f/logs/$1-download.log" 2>&1
}
for i in "${!labels[@]}"; do
 label=${labels[i]}
 if needs_weights "$label"; then
  if [[ $download_label == "$label" ]]; then
   wait "$download_pid"; download_pid=""; download_label=""
  else
   fetch_one "$label"
  fi
 fi
 if [[ -z $download_pid ]]; then
  for ((k=i+1;k<${#labels[@]};k++)); do
   next=${labels[k]}
   if needs_weights "$next"; then
    fetch_one "$next" & download_pid=$!; download_label=$next
    break
   fi
  done
 fi
 if [[ -f stage0f/$label-receipt.json ]]; then continue; fi
 if [[ -s stage0f/manifests/0f-$label.jsonl ]]; then
  python -u stage0f/engine.py "$label" >stage0f/logs/$label-infer.log 2>&1
 fi
 CUDA_VISIBLE_DEVICES="" python -u stage0f/replay.py "$label" >stage0f/logs/$label-score.log 2>&1
 if [[ $label == step_* && -d models/0f-$label ]]; then
  # Release only files staged by branches.py for this verified public revision.
  python - "$label" <<'PY'
from pathlib import Path
import json,sys
label=sys.argv[1];target=Path('models')/('0f-'+label)
source=json.load(open('stage0f/branches.json'))[label]
assert (Path('stage0f')/(label+'-receipt.json')).is_file()
for filename in source['files']:
    path=target/filename
    if path.is_file():path.unlink()
if not any(target.iterdir()):target.rmdir()
PY
 fi
done
