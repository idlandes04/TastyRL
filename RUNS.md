# Run register

No training or throughput run has started. The following Phase 0 attempts are retained. Numbered logs identify individual attempts.

| Attempt | Outcome |
|---|---|
| QA pretest 01 | vLLM failed before generation because the project’s physical path exceeded the Unix-domain socket limit. Switched IPC to a shorter path inside the same project. |
| QA pretest 02 | Completed 768 greedy responses. Only 90 parsed under the answer-tag metric. |
| Unconstrained QA pretest | Completed the same 768 frozen items with candidate-letter likelihood; committed replacement code before running. |
| DPO E1 01 | OLMES rejected a model configuration key while hashing. No responses. |
| DPO E1 02 | vLLM rejected a null trust_remote_code; set it explicitly to false. No responses. |
| DPO E1 03 | The pinned OLMES dependency used the removed prompt_token_ids keyword. Requests saved, no predictions. Added an input representation adapter. |
| DPO E1 04 | Startup failed because the engine from the failed third attempt still held VRAM. Stopped that project-owned process. No responses. |
| DPO E1 05 | See logs/DPO-e1-05.log for current state. |

DPO E1 attempt 05 completed all 93 tasks. Amendment 2 and the exposure clarification required rerunning E1. Its predictions and requests remain in artifacts/DPO-released/pre-exposure-olmes. DPO behavioral evaluation attempt 01 began at 06:07 UTC with the amended prompts and the final clean item manifests. The remaining Phase 0 evaluation attempts are recorded individually in logs/phase0-attempts.jsonl with exact commands, timestamps, log paths and return codes.

The one-line record of each completed command is written before and after its invocation by scripts/phase0.py. The Phase 0 delivery verifier checks all required release outputs, joins the OLMES raw requests to their predictions and materializes the DPO per-type table before delivery. It has no training entry point.

DPO G3 likelihood diagnostic completed on the same 500 OpenBookQA test items as the original G3 baseline. The run used the original validation pretest method, verified against all four stored option log probabilities on the first original batch of 32. See logs/DPO-G3-likelihood.log. Existing prompts, parsers, verifiers, scores and selection assignments were preserved.

DPO G1 OLMES scoring replay completed on 1,000 saved baseline responses, with the standard-harness item scores reproduced as a control. See logs/DPO-G1-native-replay.log. The replay used the unchanged native scorer offline and did not generate responses.

Amendment 4 added a disjoint candidate pretest (logs/a4-nt-pretest.log) and six release-only jobs (logs/a4-{DPO,RLVR1,Instruct}-{asdiv,nt}.log). The ASDiv jobs cover G3/G5 and the NT jobs cover E2 NT and G4/G6. Q0 follow-up, MATH flexible scoring and both E4 parses used saved outputs. The initial new unit-test attempt failed on tuple unpacking in the test harness. The corrected attempt is retained at logs/a4-tests-02.log.

- throughput-01, discarded Phase 1 C seed 1. Exited 1 after 125.09 s with no optimizer updates. Peak whole-device usage was 30,397 MiB. The log and rollout records are in runs/throughput-01.
- throughput-02, discarded Phase 1 C seed 1. A 2,560-token packed microbatch hit the same 2.77 GiB allocation with 1.70 GiB free. No update completed. See runs/throughput-02 for device samples, duration and raw episodes.
- throughput-03, discarded C seed 1. Serialized the generator and learner. All 256 rollouts of the first step were saved. Backward completed, then the first FP32 AdamW moment allocation exceeded device memory. Zero optimizer updates, 114.12 s, peak 30,373 MiB.
- throughput-04, discarded C seed 1. Native BF16 masters, gradients and moments reached the AdamW denominator, where a 2.77 GiB temporary allocation failed. Zero optimizer updates, 116.09 s, peak 29,267 MiB. No reward-based restart.

Discarded throughput-05: 50 completed steps, 12,800 episodes, 1675.7 seconds. No weights from it are used by any arm.

C-s1, 330 steps, LR 2e-06, full-weight DPO start. Run directory runs/C-s1.

C-s1, 330 steps completed in 10578.2 seconds, whole-device peak 26551 MiB.

Control training reward passed the pre-evaluation stability check. Retained the predeclared learning rate.

FA-s1, 330 steps, LR 2e-06, full-weight DPO start. Run directory runs/FA-s1.

FA-s1, 330 steps completed in 11166.7 seconds, whole-device peak 26554 MiB.

C-s1, 990 steps, LR 2e-06, full-weight native resume. Run directory runs/C-s1.
C-s1 first native resume launch failed argument validation in 17.03 s before loading weights or generating episodes. Preserved the receipt, device trace and log in runs/C-s1/resume-attempt-01. Retried the same B state with a positive checkpoint interval beyond the final step.

C-s1, 990 steps, LR 2e-06, full-weight native resume. Run directory runs/C-s1.

C-s1 resume at B=330 verified all saved master-weight, optimizer-state and scheduler fingerprints before further updates. Verification receipt in runs/C-s1/resume-verified-330.json. Both B checkpoint evaluations and original result grids are retained in archive/budget-B, with FA-s1 per-item files in artifacts/FA-s1 until its scheduled resume.

2026-11-22T15:48:47.316570+00:00 — CPU endpoint diagnostic on the hash-verified DPO and C-s1 step-330 weights. 53,833,816 of 1,484,916,736 scalar values differed, below the 20% pause threshold. Per-tensor counts and magnitude sums are in evidence/C-s1-step330-weight-diagnostic.json. The controller alone was suspended while waiting for its C-s1 trainer child. That child continues through its next scheduled checkpoint (final model at step 990, native save interval 991). No subsequent evaluation or training is authorized pending further instruction.

User cancelled the reduced design. C-s1 stopped after completed rollout step 412 of 990. The existing 330-step model, native optimizer checkpoint and all rollout logs were retained. The stop receipt records exit -6 at 2026-11-22T16:07:06.482731+00:00. No 990-step checkpoint, FA continuation or C-s2 run was produced. The experiment controller and its follow-up were stopped.

## Experiment 1b Stage 0d

DPO ran the original 3,000 GSM8K and 1,500 ASDiv prompt groups in BF16. Both DPO and RLVR1 then completed their FP32 initial, derived and confirmation manifests. The final [run inventory](stage0d/verification.json) gives the count, sample count and content hash of each output. There were 220,888 new evaluation responses. All planned inference passes completed. The [engineering log](stage0d/logs/engineering.log) records the discarded FP32 step, 20-update fidelity comparison and seed checks. There was no scientific training run in this stage. The inference/scoring controller completed at 21:44 UTC on November 22, 2026. PDF layout and verification followed.

## Experiment 1b Stage 0e

Both FP32 inference manifests completed. RLVR1 generated 16,000 fresh responses and DPO generated 73,784. The scorer reproduced earlier per-response scores, verified prompt hashes and all sample seeds, and evaluated the corpus census. See [the verification record](stage0e/verification.json) and [20-page report](output/pdf/Taste-RL-Stage-0e.pdf).

## Experiment 1b Stage 0f

The released RLVR1 endpoint started the expanded sweep after Stage 0e completed. The controller then replays step_200 through step_2600 and finishes with DPO. Each of the 13 numbered weight digests differs from main. The inference manifests contain 6,394 new groups for main, 1,996 per numbered branch, and 9,240 for DPO. Each group has eight temperature-1 draws. Individual checkpoints save a completion receipt after scoring and the progress log updates the live grid. A metadata-only first inventory of larger models used a name pattern that omitted the 13B intermediate stages and the older preview names. The completed source census includes both.

Stage 0f paused by the user at 19:09 CST on November 22. Ten verified checkpoint rows through step 1800 and main. Step 2000 retained 360 complete prompt groups (2,880 responses) at a fixed-batch boundary. The controller, inference worker, monitor and finalizer were stopped and the experiment released its GPU memory. On authorization, bash stage0f/run.sh resumes from the validated prefix and skips verified checkpoints. See stage0f/pause.json.

User authorized resuming Stage 0f at 2026-11-23T01:54:07.019147+00:00. Verified 360 saved step 2000 prompt groups and their 2,880 responses at the original batch boundary. The released-branch controller resumes with slot 360.

Stage 0f completed at 2026-11-23T03:27:17.186338+00:00. Fifteen verified checkpoint rows, 332,656 new responses, 3,895 numeric results and 16,000 per-item histograms. The final index revalidated the original 360-group step 2000 prefix against the pause checksum. The PDF has 61 rendered pages and eight embedded artifacts matching their files byte for byte.

## Stage 0g and Experiment 1b

Stage 0g 1B inference completed on the 200 common GSM8K train items at NF4/BF16. Logs are in stage0g/logs/1B-DPO.log and 1B-RLVR1.log. SHA-keyed prompt manifests, raw texts, item scores, bootstrap summaries and the precision comparison are in stage0g/. Stage 0g 13B inference starts with RLVR1 for the four-checkpoint timing decision. The Experiment 1b step-0 reference job uses the released RLVR1 in FP32, records 32 uncapped draws per GSM8K test item and eight per ASDiv item, and freezes the first eight for medians. The two experiments share a local GPU lock.

## Revised Stage 0h

Stage 0h is inference only. The controller in stage0h/chain.py stages the official 32B DPO, then Instruct, then DPO releases one at a time. Scored uncapped sizing draws remain eligible for reuse in the main study. Each completed phase produces a receipt. Staging and inference logs are under stage0h/logs.
