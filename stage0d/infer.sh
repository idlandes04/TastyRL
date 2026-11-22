#!/usr/bin/env bash
set -eu
source stage0d/env.sh
if [[ $2 == bf16 ]]; then export VLLM_BATCH_INVARIANT=1 VLLM_ATTENTION_BACKEND=FLASH_ATTN; fi
exec python -u stage0d/infer.py "$@"
