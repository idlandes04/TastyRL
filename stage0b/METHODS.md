# Execution ledger

All paths are relative to TastyRL. All GPU jobs ran on the one local RTX 5090. Model revision and archive SHA-256 are recorded in evidence/DPO-info.json, evidence/RLVR1-info.json, evidence/Instruct-info.json and evidence/model-weights.sha256. All inferential tasks use the released weights. Never use an updated numerics-test model for inference. Historical dependency versions are in evidence/phase1-environment.json.

| Job | Exact entry point | Outputs |
|---|---|---|
| Arithmetic optimizer test | bash stage0b/run-numerics.sh numerics-02 | stage0b/numerics-02/{batch.json,result.json,log.txt,gpu.csv} |
| Broad-text optimizer test | bash stage0b/run-numerics.sh numerics-03 --corpus sft | Same files under numerics-03 |
| Additional magnitude diagnostics | First two commands of bash stage0c/run.sh | stage0b/numerics-04 and numerics-05 |
| Outcome-independent constraint classification | Committed at d40c16f | stage0b/constraint-labels.json |
| Candidate and neutral manifests | bash stage0b/infer.sh prepare | stage0b/candidates-{gsm,asdiv}.jsonl, neutral-input.jsonl, repeat-input.jsonl |
| Initial reference generation | bash stage0b/infer.sh RLVR1 forward invariant | stage0b/RLVR1-invariant-forward.jsonl |
| Remaining release inference | bash stage0b/chain.sh | For each model, mode, job, JSONL and logs under stage0b |
| Saved-response scoring | source scripts/env.sh then .venv-train/bin/python stage0b/archived.py | stage0b/saved-scores.jsonl, saved-summary.json |
| Repeated generation, feature extraction, scoring and regression | bash stage0b/close.sh | Exact per-process commands in the shell script. The JSONL joins on uid. Probe split, vectors, held-out predictions, and summary stay in stage0b. |
| Paired comparisons, numeric parser and bootstrap | stage0b/archived.py, controls.py and gates.py | Condition, denominator and sample unit recorded in output and report |
| Word-cap manifests and primary/replay generation | bash stage0c/sweep.sh prepare then bash stage0c/run.sh | All 0c results remain under stage0c |
| Manual numeric validation | Read stage0c/blind-sample.jsonl; freeze manual-labels.json, then .venv-train/bin/python stage0c/summarize.py validate with the stage0c/run.sh environment | stage0c/manual-validation.json |
| Reports | .venv-train/bin/python stage0b/report_stage.py | stage0b/REPORT.md and stage0c/REPORT.md |

The initial optimizer attempt exhausted device memory during FP32 gradient flattening. Attempt 02 used the same input draw with one whole model tensor per optimizer group and expandable allocator segments. Its outer shell reported a parsing error after the Python gate had produced the full 20-step receipt, because the wrapper was edited during that attempt. The device sampler exited. All subsequent attempts use the committed wrapper; timing and tensor counts for attempt 02 are the Python measurements. No parameter denominator changed.

Candidate sampling, word-cap rounding, duplicate handling, logits/representation measurement and treatment of no-number/tied answers are fixed in the stage protocol documents and scripts. The experiment includes post hoc diagnostics and does not amend any prior scientific verdict.

The top-level results.json method IDs map to the jobs above. `1b-saved-scores` uses archived.py. `1b-repeat` and `1b-neutral` use controls.py. `1b-candidate` and `1b-agreement` use gates.py. `1b-probe` uses features.py and the fitting command in close.sh. `1b-word-caps` and `1b-blind-scoring` use stage0c/summarize.py with its default and validate entry points. Run python stage0c/verify.py to check the completed replay and python stage0c/index_results.py to publish the computed grids into results.json. For the word-cap grid, n counts questions and each question contributes eight samples per condition. Candidate-grid n counts distinct source questions used for cluster intervals. Numeric-scoring validation n counts sampled responses.
