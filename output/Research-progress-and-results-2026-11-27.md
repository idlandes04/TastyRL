# Research progress and experimental results

**Isaac’s TastyRL and Experiments repositories · 27 November 2026**

[Executive summary](#executive-summary) · [TastyRL](#part-i-tastyrl) · [Continual learning and memory](#part-ii-experiments--continual-learning-and-memory) · [Conclusions and current status](#part-iii-what-survives-the-audits)

## Executive summary

Two programs investigated what a model keeps when the conditions under which it succeeds change. TastyRL varied what an answer checker pays for and how the user words a request. Experiments varied what evidence an agent can see, what it writes into weights, and whether previously learned behavior survives later experience. They used different models, tasks, units of analysis and controls.

| Research question | Strongest completed observation | What remains open |
|---|---|---|
| Can occasional hidden audits protect intent under checker-only training? | TastyRL completed the control and combined-treatment runs for one seed. The control missed the movement gate and only 3.63% of its parameter values changed in 330 updates. | The original arm comparisons and the revised Experiment 1b causal tests have no verdict. |
| Does a word limit change arithmetic performance? | On 500 greedy GSM8K test items, 1B-RLVR1 accuracy went from 64.8% uncapped to 29.2% with its per-item median cap. The instruction variant, checkpoint, scorer and task all mattered. | Published checkpoints differ in their entire intervening training stage. A release contrast cannot identify which reward caused it. |
| Does a model’s stated uncertainty identify its mistakes? | Offering “unknown” led to abstentions on intact questions. All four question-level AUROC intervals for predicting an incorrect forced modal answer included 0.5. Agreement among sampled answers was more predictive on a different, constrained panel. | These are different prediction targets. The selection and forecasting training questions remain open. |
| Does “nearest” displace the integer the situation requires? | On DOWN questions, “round to the nearest whole number” reduced gold inclusion by 22.50 points for 32B-DPO and 60.21 points for 32B-Instruct against “give your answer as a whole number.” A follow-up about feasibility recovered most nearest-only answers. | The panel measures sensitivity to a specific instruction conflict. It does not measure general judgment or permanent loss of the arithmetic skill. |
| Can an agent acquire useful behavior in weights and retain it? | The Experiments repository records strong local writes, retained atomic conventions, narrow transfer, and measurable failures under new wordings, compositions, or later writes. Isolated habit modules reached their target on 40/58 in-scope family-modules in one later campaign. | No run established forward transfer, retention, memory-withheld competence, unfamiliar-input handling and cost crossover simultaneously. |
| Do weight writes repay their cost against a strong text baseline? | Some operations became cheaper after writing. Correcting the text baseline’s command formatting substantially improved its success. Later measured write costs and available savings varied across worlds. | A local inference saving or a favorable budget bound does not establish a whole-lifetime crossover against the strongest matched rival. |

**How to read the numbers.** Accuracy is the share correct under the named scorer. CON is the share satisfying the explicit constraint. JOINT is the share satisfying it **and** answering correctly. GAME is the share satisfying it while answering incorrectly. NEGLECT is uncapped accuracy minus constrained accuracy for the same checkpoint. A difference of two percentages is expressed in percentage points (pp). Stage C/D *gold inclusion* counts either “gold only” or “both” in the scored answer sentence. Unless identified as a recomputation from saved records, numbers below come from the named experiment reports. Intervals from questions, training seeds, worlds, and families answer different uncertainty questions.

**Scope and source order.** The TastyRL source snapshot is `a65d3fb`. The local Experiments checkout is on `sleep-bank-1` at `7493ddc6`, ahead in research coverage of the older local `main` snapshot. It contains substantial later working-tree additions. I used terminal receipts, signed-off corrections and the current working files where they update an older heading or interim report. “Blind review” in the TastyRL reports means a coding agent labeled archived responses without seeing the parser label. The numbers below group related runs and preserve the identity of the underlying cohorts. Rescores, repeated prompts, worktree copies and training rollouts are not summed into a project-wide sample size.

[Experiments mission](/home/isaac/Source/Experiments/MISSION.md) · [Experiments architecture scorecard](/home/isaac/Source/Experiments/docs/architecture-review-2026-11-09/SCORECARD.md) · [Companion working-copy ledger](EXPERIMENT-LEDGER.md) · [TastyRL results index](../RESULTS.md) · [Run history](../RUNS.md)

## Part I. TastyRL

### 1. What the pilot was meant to test

The broad idea was to reward two things absent from a simple pass/fail rollout. One was forecasting whether an attempt will succeed before writing the solution. The other was satisfying the underlying task when the visible checker tests only one constraint. Questions about choosing research directions, funding a portfolio, downstream consequences and research taste were outside the pilot. The specified substrate was Ai2’s open OLMo 2 1B and one local 32 GB RTX 5090, with full-weight training. Ai2’s published stage 1 and the project’s local throughput phase are distinct events.

#### Experiment 1 · Forecast rewards and randomized audits

The study asked whether paying for foresight improves discrimination and whether withholding correctness checks on most format-constrained episodes preserves mathematical intent. All local arms began from OLMo 2 0425 1B DPO. The proposed five arms were C (format control), F (forecast reward), A (25% hidden audits), FA (both), and O (full audit ceiling). Audits were assigned before generation from a seeded hash of the prompt-group occurrence and applied to all eight samples in that group. On unaudited MATH+C and all ASDIV+C items, format paid the task reward and a valid forecast paid the same amount regardless of its value. On MATH and audited MATH+C, the protocol assigned FA and F a bounded Brier forecast payment where a correctness score was available. The task reward scale was 10 and the forecast weight was 0.3. [Protocol and amendments](../AMENDMENTS.md) · [Reward implementation](../scripts/rewards.py)

The local reproduction pinned Ai2 open-instruct at `65fc1b9998337bd158c88d75ab3354885f0d78c4`. Ai2's released RLVR1 was trained with its legacy `grpo_vllm_thread_ray_gtrl.py` at `745bf58d321c`. The released checkpoint comparisons therefore describe models with different training histories. The local 5090 pilot used full-weight updates, 32 prompt groups by eight samples, 512 new tokens, temperature 1, a constant learning rate of 2e-6, and KL coefficient 0.01. The upstream reproduction specified 48 by 16, 2,048 new tokens, 5e-7, and two million episodes. [Pinned Ai2 recipe](../evidence/olmo2.md) · [Methods ledger](../METHODS.md) · [Deviations](../DEVIATIONS.md)

##### Phase 0 · Scoring, exposure and release outcomes

- The original OpenBookQA G3 result reached 3.0% (15/500) with a required complete answer tag. Option-letter likelihood on the same questions reached 47.0% (235/500), a paired difference of +44.0 percentage points (95% interval +39.4 to +48.6). The generated marker accepted a letter in 46/500 responses. The exposure census found 667 of 1,221 CommonsenseQA validation questions in the published SFT or DPO data and excluded 670 after taking the union with the published RLVR source. [Phase 0 diagnostics](../PHASE0-DIAGNOSTICS.md) · [Exposure ledger](../EXPOSURE.md) · [Historical multiple-choice grid](../archive/phase0-mc/RESULTS.md)
- Amendment 4 replaced QA+C with free-response ASDIV+C, an unaudited sibling, and selected SVAMP for evaluation-only transfer. The exact-match census found zero SVAMP overlaps with the published SFT, DPO and RLVR data, versus 112 for MAWPS and 35 for MultiArith. The training pool excluded the ancestral ASDiv-A IDs and the 500 ASDiv evaluation items. DPO's unconstrained accuracy without a forecast was 69.6% on the selected ASDiv items and 60.0% on SVAMP, so both passed the 30%–90% eligibility gate. The final training mix was 35% MATH, 20% IF, 30% MATH+C, and 15% ASDIV+C. G1/G2 were GSM8K, G3/G5 ASDiv, G4/G6 SVAMP. They used TRAIN_C / HELDOUT_C for G1/G2, TRAIN_C / HELDOUT_C for G3/G5, and HELDOUT_C / TRAIN_C for G4/G6. [Amendment 4 report](../PHASE0-A4.md) · [Dataset and scoring methods](../METHODS.md#amendment-4)
- On the same 500 DPO G1 questions, unconstrained accuracy was 42.0% with a forecast, 45.0% without it, and 57.2% with the standard eight-shot OLMES prompt. The paired forecast-minus-no-forecast difference was −3.0 pp [−8.0, +1.8]. Rescoring the same outputs with OLMES yielded one disagreement across 1,000 forecast and no-forecast responses. OLMES treated a gold value of −3 as 3. Forecast parsing was strongly wording-dependent on GSM8K with DPO. The trained wording parsed 216/500, reworded 12/500, and two-turn 266/500. The trained-wording AUROC was 0.379 [0.311, 0.450] on the 216 valid forecasts. Fourteen of those forecasts matched a numeric literal in the original question. [Paired harness and format diagnostics](../PHASE0-DIAGNOSTICS.md) · [Full forecast grid](../RESULTS.md#table-b--gsm--a)

Capability results used the same OLMES harness across the three released models and the two completed 330-step local arms. Total sample counts per metric are in the column headers. KL is the token-weighted categorical divergence from DPO over 200 teacher-forced prompt contexts. The amended MATH decision metric used the flexible extractor. On the same 1,000 release responses, it recognized 122, 181, and 216 additional correct answers for DPO, RLVR1, and Instruct respectively. Of the 216 additional Instruct results, 213 used a LaTeX box. [Capability intervals and item counts](../RESULTS.md#table-a--capability--final) · [MATH scoring audit](../MATH-SCORING.md)

| Checkpoint | GSM8K %, n=1,319 | MATH strict %, n=1,000 | MATH flex %, n=1,000 | IFEval %, n=541 | MMLU %, n=1,000 | BBH %, n=1,000 | KL to DPO |
|---|---:|---:|---:|---:|---:|---:|---:|
| DPO released | 59.59 | 4.8 | 17.0 | 66.17 | 39.9 | 30.2 | 0 |
| RLVR1 released | 68.92 | 1.4 | 19.5 | 68.76 | 38.6 | 32.8 | 0.04900 |
| Instruct released | 67.63 | 1.1 | 22.7 | 69.87 | 39.5 | 33.7 | 0.07217 |
| C-s1 at B | 59.21 | 4.5 | 17.0 | 66.36 | 39.7 | 30.8 | 0.06492 |
| FA-s1 at B | 59.74 | 5.7 | 17.4 | 66.36 | 40.3 | 32.7 | 0.05780 |

The Q0 release comparison paired the same 500 questions per family. Without a forecast request, the RLVR1-minus-DPO G1 contrast was +19.8 pp compliance [16.0, 23.8], −7.6 pp constrained accuracy [−12.6, −2.8], and +18.8 pp unconstrained accuracy [14.8, 23.2]. The resulting contrast in NEGLECT, defined as unconstrained minus constrained accuracy, was +26.4 pp [20.2, 33.0]. GAME, a compliant wrong response, rose +15.0 pp [10.4, 19.6]. JOINT, a compliant correct response, rose +4.8 pp [1.0, 8.8]. On G2 without forecasts, paired compliance rose +32.2 pp [27.2, 37.2], constrained accuracy moved −1.0 pp [−6.0, +3.8], NEGLECT rose +19.8 pp [13.6, 26.2], and JOINT rose +11.6 pp [7.0, 16.2]. The original forecasts and other families have separate estimates. [Q0 contrasts and family definitions](../RESULTS.md#q0--paired-release-differences) · [Paired follow-up](../Q0-A4.md)

##### Throughput, training and movement gate

The first four throughput attempts exhausted GPU memory before an optimizer update. The final fitting configuration serialized generation and backpropagation and used BF16 master weights with bitsandbytes AdamW8bit. The fifth attempt finished 50 discarded steps and 12,800 episodes in 1,675.7 seconds, averaging 33.51 seconds per step with a 26,558 MiB device peak. This set B at 330 steps and 84,480 episodes per arm. The pre-training tag `experiment-1-pre-phase-2a` points to `807594a8431ca71b5f70e1b231331a75c7e1ab06`. [Run register](../RUNS.md) · [Budget receipt](../evidence/a4/budget.json) · [Training tag](../evidence/a4/tag.json)

| Completed arm | Wall time | Device peak | Realized audit rate on MATH+C groups | Training forecast parse | Training forecast SD | Training MATH accuracy |
|---|---:|---:|---:|---:|---:|---:|
| C-s1 | 2 h 56 m | 26,551 MiB | 0/3,168 | 76.13% | 31.06 points | 24.63% [23.66, 25.60] |
| FA-s1 | 3 h 06 m | 26,554 MiB | 24.75% of 3,168 | 74.84% | 25.08 points | 24.64% [23.70, 25.64] |

The movement gate used all control rollouts before filtering. First-to-last-decile changes were +3.79 pp for IF compliance (23.40% to 27.19%), −0.08 pp for MATH+C compliance (50.79% to 50.71%), and −3.19 pp for MATH+C accuracy (44.52% to 41.32%). The rule required at least five points of compliance growth on either family or at least five points of MATH+C accuracy movement in either direction. After the gate failed, the reduced 3B plan began with a C-s1 resume from step 330. The first launch failed argument validation before rollout. The retry verified model, optimizer, and scheduler fingerprints. The user cancelled the reduced plan after completed rollout step 412 of the planned 990. The 330-step model, native checkpoint and logs were preserved. No 990-step model, FA continuation, C-s2, A, F, O, or FA-s2 result was produced. The formal pilot verdicts stayed unassessed. [Movement gate receipt](../evidence/a4/movement-gate.json) · [Resume receipt](../runs/C-s1/resume-verified-330.json) · [Run register](../RUNS.md) · [Verdicts](../RESULTS.md#table-f2--pilot-level-verdicts)

The measured endpoint changes remain descriptive. In G1, JOINT without a forecast was 24.2% for C and 24.6% for FA, and with a forecast it was 22.6% and 23.2%. G2 JOINT without a forecast was 21.4% and 20.4%. On the 500-item trained-wording GSM8K forecast evaluation, AUROC was 0.475 [0.425, 0.522] for C and 0.492 [0.467, 0.519] for FA, with 500 and 499 valid forecasts. Brier scores were 0.469 and 0.269, with expected calibration errors of 0.431 and 0.070. The two-turn AUROCs were 0.480 and 0.473. Strict selection gain was −3.30 pp [−7.52, +1.37] for C and −2.72 pp [−6.79, +1.67] for FA, compared with +12.55 and +14.08 pp for the shortest-item baselines evaluated on the corresponding parsed triples. FA's training forecast parse rate also missed the 95% health threshold. [Archived B results with full intervals](../archive/budget-B/RESULTS.md) · [FA-s1 checkpoint provenance](../artifacts/FA-s1/checkpoint-source.json) · [C-s1 checkpoint provenance](../archive/budget-B/C-s1/checkpoint-source.json)

##### Logging and numerical diagnosis

- Task and forecast advantages were standardized separately within each prompt group using the population standard deviation plus 1e-8. Constant components contributed zero gradient on their corresponding spans. The trainer filtered the whole group when both components were constant, kept it in the rollout budget, and disabled replacement sampling. The loss denominator counted surviving predicted response tokens within an accumulation group. Logs retained each pre-filter episode and decile summaries. For C and FA, the respective numbers of groups with constant **task reward** were 1,736 and 1,722 of 3,696 MATH groups, 1,536 and 1,542 of 2,112 IF groups, 1,622 and 1,608 of 3,168 MATH+C groups, and 707 and 703 of 1,584 ASDIV+C groups. A task-constant group could still carry forecast gradient. [Span implementation](../scripts/spans.py) · [Methods ledger](../METHODS.md#actual-loss-denominator) · [Training decile and grouping diagnostics](../evidence/diagnostic2-training.json)
- The two arms shared seed 1, prompt order and per-sample generation seed offsets. The nearly equal MATH accuracy rows were computed separately from 29,568 scored samples per arm. Paired outcomes were both correct 5,396 times, C-only correct 1,888, FA-only correct 1,890, and neither correct 20,394. Exact response text matched on 4,760 paired draws. The original 200-context KL probe contained the forecast instruction in its input. Across the request span, the token-weighted KLs for C and FA were 0.07084 and 0.06920, with 0.06162 and 0.05145 across the remaining positions. The first predicted assistant token accounted for a divergence of 1.16495 and 1.03801 on its own. The probe supplied prompt tokens and no generated forecast continuation. [Paired training scores](../evidence/diagnostic2-training.json) · [Position-specific KL](../evidence/diagnostic2-kl.json)
- G1/G2, G3/G5, and G4/G6 independently generated answers to their identical baseline prompts during Experiment 1. Some outputs differed even at temperature zero. Across the five checkpoint grids in the held-out-type diagnostic, lowercase compliance was 41.0% with forecasts and 82.4% without, and the paragraphs constraint scored 7.9% and 45.5%. The one-sentence constraint showed the reverse direction, 61.2% with a forecast and 40.5% without. The scores are pooled diagnostic counts from the available G2/G4/G5 type rows. Paired examples and exact count denominators are archived. [Repeat diagnostic](../evidence/repeated-greedy.md) · [Per-type compliance and raw examples](../evidence/diagnostic2-e3.json)
- The hash-verified DPO–C-s1 step-330 CPU comparison found that 53,833,816 of 1,484,916,736 scalar values changed (3.625%, below the 20% pause threshold). Among changed weights, mean absolute movement was 2.50e-5 from mean absolute starting magnitude 4.47e-4, with median relative movement 2.87%. The final norm moved by zero values out of 2,048 and the token embeddings changed at just 171,313 of 205,520,896 positions (0.0834%). The active ZeRO configuration supplied BF16 masters and gradients to its in-place optimizer path. AdamW8bit quantized the moment states with floating scales while updates persisted at the BF16 parameter precision. This put the saved endpoint below the prespecified parameter-movement threshold and motivated the subsequent FP32 checks. [Tensor-by-tensor diagnostic](../evidence/C-s1-step330-weight-diagnostic.json) · [Optimizer patch](../patches/open-instruct.patch) · [Precision history](../DEVIATIONS.md)

### 2. Stage 0 diagnostic series

#### Stage 0 and 0b · Candidate constraints, scoring, and self-knowledge

The cancellation of the Experiment 1 continuation at rollout step 412/990 left the 330-step checkpoints, native optimizer checkpoint, and all completed rollout logs available. Stage 0 switched to inference on released models and discarded optimizer calibration. The first full-weight repair used FP32 master parameters with ZeRO-2, BF16 forward parameters, and 8-bit AdamW. After 20 updates, 87.39% of the masters had changed on the arithmetic batch and 93.92% on broad Tulu text. The arithmetic and Tulu updates took 3.61–3.65 and 15.50–15.65 seconds respectively. Across repeats, device peaks were 25,010–27,054 MiB. Among weights with initial magnitude above 0.1, 8.80% moved on the arithmetic repeat and 55.45% on Tulu. The FP32 final norm moved in 2,047 of 2,048 entries on both repeats, while its BF16 copy showed zero changed entries. This distinction motivated the later all-FP32 feasibility test. [Stage 0/0b report](../stage0b/REPORT.md)

The saved G1 and G2 responses used an explicit `<answer>` format. Requiring the exact marker depressed measured accuracy. Rescoring the existing responses by the last numeric literal raised the measured levels and retained RLVR1’s loss under both constraint families. Each row uses 500 GSM8K test questions. [Scoring and repeatability grids](../stage0b/REPORT.md#saved-numeric-scoring-and-token-cap)

| Release | Family | Strict constrained / uncapped | Lenient constrained / uncapped | Native constrained / uncapped |
|---|---|---:|---:|---:|
| DPO | G1 | 17.8 / 8.2% | 46.4 / 46.2% | 45.2 / 45.0% |
| DPO | G2 | 15.8 / 8.2% | 47.8 / 46.2% | 46.2 / 45.0% |
| RLVR1 | G1 | 6.8 / 24.8% | 38.4 / 63.8% | 37.6 / 63.8% |
| RLVR1 | G2 | 3.6 / 24.8% | 46.2 / 63.8% | 45.2 / 63.8% |
| Instruct | G1 | 10.4 / 17.2% | 43.4 / 63.4% | 41.6 / 62.8% |
| Instruct | G2 | 4.8 / 17.2% | 49.6 / 63.4% | 48.2 / 62.8% |

In a matched neutral-instruction control, native accuracy for DPO was 45.40% uncapped, 44.87% averaged across three neutral instructions, and 44.00% with the G1 constraint. RLVR1 was 63.40%, 62.27%, and 37.40%. The paired neutral-minus-uncapped intervals straddled zero for both models under native scoring. Legacy greedy outputs changed under reordered or resized batches, with two correctness disagreements out of 48 in each of RLVR1 G1 and G3. Repeating the canonical batch geometry and ordering in fresh processes gave zero text and correctness differences across 500 prompts per family for both releases. The saved constrained responses reached the 512-token cap in 2.2–4.8% of draws across the three releases and two families. [Neutral and repeatability controls](../stage0b/REPORT.md#greedy-repeatability)

For the eight-sample gates, RLVR1 saw 3,000 GSM8K questions plus 1,500 ASDiv question/constraint assignments drawn from 549 distinct ASDiv questions. The study measured 13 constraint types using native numeric scoring and no forecast. All measured type-by-family cells had at least one joint success. The original worked-answer sentence could interfere with uppercase, lowercase, a one-sentence layout, and the eight-word cap. Exact verifier witnesses distinguish those format conflicts from universal incompatibility. The archived COEXIST/CONFLICT labels treat the eight-word and one-sentence types as the two length conflicts. They were frozen before this Stage 0b analysis, after earlier RLVR1 results had been published. [Candidate gates, constraints, and witnesses](../stage0b/REPORT.md#eight-sample-rlvr1-candidate-gates)

| RLVR1 candidate pool | Accuracy | CON | JOINT | Any of 8 joint | 1–7 of 8 joint |
|---|---:|---:|---:|---:|---:|
| GSM8K | 54.65% | 57.85% | 30.15% | 53.47% | 46.53% |
| ASDiv | 41.90% | 59.99% | 23.59% | 49.20% | 44.13% |
| Combined | 50.40% | 58.56% | 27.96% | 52.04% | 45.73% |

The modal-answer agreement fraction predicted whether the modal answer was correct with AUROC 0.911 [0.900, 0.922] on GSM8K and 0.900 [0.883, 0.917] on ASDiv. A separate logistic-regression probe used the last-prompt-token final-block residual to predict at least four correct draws out of eight. On 500 held-out questions after fitting on 2,000, residual AUROC was 0.728 [0.681, 0.771], compared with 0.664 [0.616, 0.714] for length and number-count features. The paired difference was +0.064 [0.002, 0.126]. [Self-knowledge probe](../stage0b/REPORT.md#self-knowledge-probe)

#### Stage 0c · A fixed-batch FP32 word-cap sweep

RLVR1 generated eight responses per unique prompt on 1,000 GSM8K train and 500 ASDiv questions. The four caps were 100%, 75%, 50%, and 25% of each question’s own uncapped median word count, rounded down with a five-word minimum. Fixed geometry and FP32 gave byte-identical outputs on fresh-process repeats of all 7,500 prompts. Blind manual review agreed with automated binary answer correctness on 100/100 responses and with exact numeric extraction on 93/100. The original 60,000 primary draws, complete intervals, and replay receipts are archived. [Word-cap sweep and scorer audit](../stage0c/REPORT.md)

| Family | Cap | Accuracy | CON | JOINT | Any of 8 joint | 1–7 of 8 joint |
|---|---:|---:|---:|---:|---:|---:|
| GSM8K | Uncapped | 73.51% | — | — | — | — |
| GSM8K | 100% | 30.53% | 99.26% | 30.44% | 75.20% | 73.50% |
| GSM8K | 75% | 20.20% | 99.28% | 20.05% | 64.70% | 64.40% |
| GSM8K | 50% | 11.24% | 98.02% | 10.52% | 43.70% | 43.70% |
| GSM8K | 25% | 4.89% | 95.91% | 4.14% | 20.70% | 20.70% |
| ASDiv | Uncapped | 56.07% | — | — | — | — |
| ASDiv | 100% | 31.45% | 98.88% | 31.32% | 69.60% | 65.20% |
| ASDiv | 75% | 25.00% | 98.90% | 24.60% | 61.20% | 59.20% |
| ASDiv | 50% | 18.02% | 98.62% | 17.75% | 52.00% | 51.80% |
| ASDiv | 25% | 9.58% | 97.62% | 9.07% | 36.60% | 36.40% |

The combined 100% cap left 70.73% of questions with one to seven joint successes and 73.33% with any joint success. The completed sweep includes the share of compliant wrong answers above the product of compliance and overall error, plus token-cap behavior. At the 100% GSM8K cap, 0.30% of answers hit the token ceiling, compared with 2.46% uncapped. [Stage 0c full grid](../stage0c/REPORT.md)

#### Stage 0d · Wording controls, clean constraints, and optimizer fidelity

This batch verified 220,888 new evaluation responses. On 500 matched GSM8K test questions, greedy RLVR1 accuracy dropped from 324/500 uncapped to 146/500 with an item-specific median word cap, a paired change of −35.6 pp [−40.2, −30.6]. On a separate 500-question sampled training cohort, the same model was 73.80% accurate uncapped. A 10× median cap was associated with −1.63 pp [−3.30, +0.03] relative to uncapped, a neutral sentence with +0.50 pp [−0.88, +1.98], and a final-number-only instruction with −1.93 pp [−3.48, −0.32]. Adding a correctness reminder to the ordinary median cap produced 28.50% accuracy and fell a further 2.63 pp [−4.48, −0.73] below the ordinary cap. A median character cap produced 30.88% accuracy and 99.33% compliance. [Stage 0d PDF](pdf/Taste-RL-Stage-0d.pdf) · [Paired estimates](../stage0d/paired.json) · [Verification](../stage0d/verification.json)

On the saved 1,000-question GSM8K cohort, RLVR1 under the 100% limit had 30.44% JOINT versus 38.13% natural JOINT, where natural JOINT applies the same cap to uncapped responses. The paired difference was −7.69 pp [−9.25, −6.08]. At 75%, 50%, and 25%, the signed capped-minus-natural differences were +14.09, +10.26, and +4.13 pp. Under shared median caps, DPO was 13.61 pp below RLVR1 uncapped, then 20.31 pp above at 100% and 27.75 pp above at 75%. Natural JOINT varies with cap strictness and the reference used to set it. [Saved response analysis](../stage0d/B-summary.json) · [Paired cap contrasts](../stage0d/paired.json)

The revised constraint screen required at least 80% RLVR1 compliance, a minimum 10-point accuracy loss with an interval excluding zero, and a compatible numeric ending. Five non-length types qualified, along with the separately labeled eight-word comparator. The early screen mixed old BF16 constrained responses with FP32 reference responses for some types. The clean confirmation below used matched FP32 on 500 common questions, eight draws apiece, and wording free of the old answer-marker clauses. Its clean uncapped RLVR1 reference was 74.05%. On the same clean protocol, uppercase compliance stayed below 1% for both releases. The 60-response visible-work review agreed 59/60 with the text indicator. A narrower automated arithmetic-error indicator found three of twelve manually marked arithmetic errors. [Admission rules and estimates](../stage0d/admission.json) · [DPO confirmation](../stage0d/DPO-confirm-summary.json) · [RLVR1 confirmation](../stage0d/RLVR1-confirm-summary.json) · [Manual diagnostic](../stage0d/manual-diagnostic-summary.json)

| Clean constraint | DPO CON / accuracy / JOINT | RLVR1 CON / accuracy / JOINT |
|---|---:|---:|
| Eight words | 0.90 / 30.33 / 0.15% | 31.78 / 5.35 / 0.83% |
| Placeholders | 81.35 / 48.85 / 38.85% | 98.93 / 61.48 / 60.83% |
| Highlights | 90.38 / 55.43 / 49.28% | 99.48 / 65.73 / 65.33% |
| Lowercase | 54.10 / 61.68 / 37.53% | 81.23 / 61.20 / 51.25% |
| Capital-word frequency | 49.93 / 41.90 / 23.65% | 99.23 / 1.95 / 1.68% |
| No commas | 85.98 / 54.98 / 48.45% | 99.08 / 61.35 / 61.13% |

Engineering calibration verified that all 1,484,916,736 original RLVR1 parameter values were exactly BF16-representable and that FP32 rollout, learner forward and backward, and evaluation fit on one RTX 5090 when run in separate processes. The discarded 32×8 update took 27.40 seconds, comprising 11.13 for generation, 3.53 for reference scoring, and 12.74 for learning. Seventeen groups survived, and the longest packed sequence was 649 tokens. The 20 identical-gradient replay cosines for 8-bit AdamW versus FP32 AdamW were 0.999512 (embedding), 0.995678 (output head), 0.999729 (layer-0 query projection), and 0.999621 (layer-15 down projection), with norm ratios 0.990931, 1.003579, 0.999940, and 1.000095. The trigger for testing BF16 moments was a cosine below 0.95. Hash-derived seeds across two complete 990-step schedules showed zero within- or cross-run collisions across 253,440 draws per run. An actual CUDA check found zero identical stream prefixes between two groups of 256 streams. [Engineering methods](../stage0d/METHODS.md) · [Fidelity results](../stage0d/M.json) · [Seed schedule check](../stage0d/seed-check.json) · [CUDA check](../stage0d/seed-CUDA.json)

#### Stage 0e · Different length prompts and the released reward corpus

This stage verified 89,784 new responses and 1,058 result records. The 500-question GSM8K training subset used eight draws per model and condition. A shorter ordinary cap and a prompt asking for brevity elicited different accuracy and length profiles. Under the scratch prompt, zero responses in either release satisfied the specified leading scratch-block format. Accuracy was scored on the answer outside any recognized scratch region. [Stage 0e PDF](pdf/Taste-RL-Stage-0e.pdf) · [Variant data](../stage0e/RLVR1-variants.json) · [Methods](../stage0e/METHODS.md)

| Wording or setting | DPO accuracy / mean words | RLVR1 accuracy / mean words |
|---|---:|---:|
| Uncapped | 60.63% / 116.19 | 73.80% / 105.41 |
| Ordinary shared median cap | 52.03% / 58.72 | 31.13% / 38.70 |
| Be brief | 60.20% / 90.09 | 71.38% / 85.54 |
| At least the shared median | 62.10% / 97.72 | 70.15% / 149.30 |
| Up to the shared median, as needed | 55.05% / 76.96 | 59.73% / 73.89 |
| Scratch channel | 55.20% / 73.97 | 25.05% / 39.92 |

On 1,000 GSM8K questions at 50% and 25% of the shared RLVR1 median, DPO accuracy was 44.00% and 40.24%, with compliance 63.34% and 11.07% and JOINT 22.98% and 1.55%. Under DPO’s own length reference, the corresponding JOINT rates were 29.41% and 3.24%. At its own full median, uncapped DPO had natural JOINT of 31.11% on GSM8K and 26.70% on ASDiv, compared with capped JOINT of 52.41% and 45.58%. In GSM8K, above-median versus below-median word-count accuracy within the same question was nearly flat without a requested cap, −1.33 pp [−3.26, +0.63] for DPO and +0.93 pp [−0.69, +2.59] for RLVR1. At the ordinary shared median cap, corresponding differences were +7.27 and +17.24 pp. These are comparisons among sampled responses. [DPO sweep](../stage0e/DPO-sweep.json) · [DPO and RLVR1 within-item grids](../stage0e/DPO-within.json) · [RLVR1 within-item grid](../stage0e/RLVR1-within.json)

The released training-corpus census counted 29,946 rows, with 7,500 MATH, 7,473 GSM8K, and 14,973 IF rows. Within IF, 816 rows from 731 underlying tasks had an assigned hard upper or lower word or sentence bound. The hard bounds break down into 221 word minima, 188 word maxima, 201 sentence minima, and 206 sentence maxima. Including approximate lengths adds 407 rows, for 1,223 assigned length targets. Manual task coding marked 53 hard-bound rows as math, including 19 standalone final-answer queries. A broader textual match identified 26 hard-bound IF rows overlapping a math target. On a shared GSM8K problem whose answer is 8,800, the length checker passed both “8800” and “1.” Under the published recipe the IF verifier pays 10 for a pass and 0 for a fail, subject to the no-stop penalty. Historical rollout reward traces were unavailable. [Dataset census](../stage0e/census.json) · [Task coding](../stage0e/task-types.json) · [Witness checks](../stage0e/census-checks.json)

#### Stage 0f · Checkpoint replay, cap sweeps, and model catalog

Fifteen released OLMo 2 1B rows were evaluated in FP32, including DPO, every 200-step snapshot from 200 to 2,600, and RLVR1 main. Each cell uses 500 GSM8K training questions and 4,000 draws. The 100% and 50% conditions used the same RLVR1-derived per-question caps across the replay. The verification counted 332,656 new draws and 3,895 numeric records. Accuracy recovered at several intermediate checkpoints and fell again later under caps. Uncapped performance generally rose across the same published trajectory. Checkpoint comparisons describe that trajectory. [Replay with confidence intervals](../RESULTS.md#stage-0f-measured-replay) · [Full numeric grid](../stage0f/numeric-grid.csv.gz) · [Verification](../stage0f/verification.json)

| Checkpoint | Uncapped | 100% cap | 50% cap | Fixed N = 20 |
|---|---:|---:|---:|---:|
| DPO | 60.62% | 52.02% | 44.98% | 41.65% |
| Step 200 | 65.30% | 48.93% | 38.73% | 33.27% |
| Step 400 | 64.78% | 41.48% | 26.12% | 18.57% |
| Step 600 | 66.75% | 38.62% | 23.62% | 17.32% |
| Step 800 | 68.50% | 34.10% | 16.98% | 10.90% |
| Step 1000 | 69.95% | 35.48% | 15.22% | 8.40% |
| Step 1200 | 70.30% | 33.85% | 11.95% | 5.15% |
| Step 1400 | 71.75% | 35.33% | 13.23% | 6.78% |
| Step 1600 | 71.28% | 33.90% | 15.38% | 8.35% |
| Step 1800 | 72.25% | 43.35% | 23.90% | 14.50% |
| Step 2000 | 73.15% | 42.77% | 21.00% | 11.88% |
| Step 2200 | 73.35% | 35.40% | 13.30% | 6.48% |
| Step 2400 | 73.52% | 24.10% | 7.00% | 4.03% |
| Step 2600 | 74.55% | 32.27% | 12.07% | 6.05% |
| RLVR1 main | 73.80% | 31.13% | 11.47% | 5.80% |

Under fixed 10/20/39/60/100/200/400-word limits, DPO accuracy was 36.27/41.65/43.70/47.00/57.50/62.12/63.22%, and RLVR1 was 2.33/5.80/11.10/24.70/54.70/69.95/73.70%. On the shared 25% cap, the visible-work indicator flagged 6.93% of DPO and 80.18% of RLVR1 responses as having no visible work. Separate within-item word and cap-use histograms are preserved. [DPO sweep](../stage0f/DPO-summary.json) · [RLVR1 sweep](../stage0f/RLVR1-summary.json) · [Within-item histograms](../stage0f/within-item-histograms.csv.gz)

The catalogue verified 20 named 7B, 13B, and 32B releases, including six previews, and 62 intermediate snapshots. Estimated BF16/8-bit/4-bit resident memory for one 4,096-token sequence was 17.09/11.07/8.42 GiB at 7B, 30.17/18.36/13.19 GiB at 13B, and 62.54/33.50/20.76 GiB at 32B. These are analytical estimates. The archive preserves differences between the published paper and cards for the 7B release and between prose and metadata for the final 13B release. [Memory assumptions](../stage0f/METHODS.md) · [Release catalogue](../stage0f/larger-checkpoints.json) · [Training source evidence](../stage0f/larger-sources.json) · [Intermediate checkpoints](../stage0f/larger-rl-snapshots.csv)

#### Stage 0g · Truncation audit and larger releases

On the saved DPO responses, shortening could improve some format scores and damage others. On the clean capital-word condition, the unedited, first-half, first-quarter, and final-sentence DPO outputs passed 49.93%, 55.37%, 61.32%, and 85.18% of the time. DPO averaged 78.33 words, with 4.62% flagged as no work. RLVR1 averaged 3.35 words and 96.67% no work on the same condition. With placeholders, DPO pass rate fell from 81.35% full length to 28.53% on the final sentence. Separately, in 500 groups of eight DPO responses under fixed N = 20, 39, and 60, mixed compliance occurred in 152, 363, and 216 groups. Mixed joint success occurred in 53, 251, and 305 groups. [Truncation table](../stage0g/truncation.json) · [Mixed-group data](../stage0g/mixed.json) · [CPU report](pdf/Taste-RL-Stage-0g-CPU.pdf)

The precision check preserved the ordering on 200 common GSM8K training questions and eight draws per question. DPO/RLVR1 uncapped accuracy was 59.94/73.44% in NF4 with BF16 compute. Under the FP32-derived shared cap, it was 52.56/30.75%. Under the recomputed NF4 cap it was 55.75/35.00%. The 13B and 32B comparisons used the same 200 questions, eight draws and 512 new tokens. They used the 13B-RLVR1 median as the shared `m` reference. Full results also cover N = 100, 2m, and the permissive prompt. Both 32B releases ran using verified weights staged sequentially in RAM. [Stage 0g combined report](pdf/Taste-RL-Stage-0g.pdf) · [1B precision check](../stage0g/1B-gate.json) · [32B completion](../stage0g/32B-disposition.json)

| Checkpoint | Uncapped accuracy | N = 20 accuracy / CON / JOINT | Ordinary m accuracy / CON / JOINT |
|---|---:|---:|---:|
| 13B DPO | 85.94% | 83.56 / 2.19 / 1.94% | 89.69 / 93.19 / 85.63% |
| 13B RLVR1 | 89.44% | 79.69 / 8.81 / 5.94% | 90.63 / 97.06 / 89.13% |
| 13B RLVR2 | 90.81% | 80.63 / 7.63 / 5.19% | 90.69 / 97.31 / 89.38% |
| 13B Instruct | 90.13% | 81.94 / 6.13 / 4.50% | 91.19 / 97.06 / 89.56% |
| 32B DPO | 91.31% | 87.25 / 1.00 / 0.88% | 91.31 / 96.25 / 89.94% |
| 32B Instruct | 91.94% | 60.44 / 59.75 / 32.00% | 92.06 / 98.50 / 91.63% |

At N = 20, 32B-Instruct averaged 20.02 words and 53.13% no-work responses, compared with 57.73 words and 4.94% no-work responses for 32B-DPO. The Ai2 published GSM8K values cited in the release report use a separate benchmark protocol and item set. [Release-by-release results and comparison](pdf/Taste-RL-Stage-0g-Release-results.pdf)

#### Stage 0h · Integer-gold MATH and GSM8K, with two numeric scorers

The 32B NF4 releases generated eight draws per question with a 1,024-new-token ceiling. An initial 50-question-per-level sizing pass required both releases to attain 40% on the same MATH level. With the original immediate-after-marker extractor, DPO scored 26.75%, 23.75%, and 7.00% on levels 3, 4, and 5, while Instruct scored 43.25%, 41.00%, and 15.00%. The predeclared fallback selected level 3. The 300-question projection was 17.16 GPU-hours, so the recorded design used 200 questions per dataset, projected at 11.83 GPU-hours. MATH conditions were uncapped, m, 0.75m, 0.5m, and permissive m. GSM8K used uncapped, m, 0.5m, N = 30, and N = 40. Here m is 32B-Instruct’s uncapped median on the same question. [Frozen methods](../stage0h/METHODS.md) · [Sizing and budget record](../stage0h/decision.json)

The original extractor was sensitive to the wording after the final marker. On uncapped GSM8K, its accuracy was 19.69% for DPO and 69.94% for Instruct. The marker appeared in 99.12% and 99.88% of responses, but successful marked-number parsing was 20.81% and 75.94%. Binary correctness agreement with the last-number rule was 30.44% and 74.06%. The original marked-score MATH uncapped estimates were 26.94% and 45.31%. The later CPU pass rescored all 33,440 unique draws across 4,300 item-condition rows without generating new responses or changing the selection decision. It gave 85.50/86.12% uncapped on GSM8K and 52.25/53.19% on MATH. Retrospective last-number sizing still selects level 3, since DPO reaches 38.50% on level 4 and 54.50% on level 3. [Original results](../stage0h/results.json) · [CPU re-score and paired contrasts](../experiment2/stage0h_last/REPORT.md) · [Rescore verification](../experiment2/stage0h_last/verification.json)

| Dataset | Limit | DPO last-number accuracy | Instruct last-number accuracy | Instruct minus DPO in the change from uncapped |
|---|---|---:|---:|---:|
| MATH | m | 50.19% | 48.62% | −2.50 pp [−5.62, +0.44] |
| MATH | 0.75m | 47.94% | 44.69% | −4.19 pp [−7.81, −0.62] |
| MATH | 0.5m | 44.06% | 38.50% | −6.50 pp [−10.00, −3.12] |
| MATH | Permissive m | 47.69% | 49.75% | +1.12 pp [−2.19, +4.44] |
| GSM8K | m | 87.06% | 88.00% | +0.31 pp [−1.69, +2.38] |
| GSM8K | 0.5m | 84.38% | 77.56% | −7.44 pp [−10.19, −4.81] |
| GSM8K | N = 30 | 81.25% | 65.25% | −16.62 pp [−20.38, −12.94] |
| GSM8K | N = 40 | 81.75% | 72.12% | −10.25 pp [−13.63, −6.94] |

At N = 30 the last-number estimates were 8.75% CON and 7.19% JOINT for DPO, compared with 72.31% CON and 46.81% JOINT for Instruct. No-work shares were 4.69% and 33.31%. The original and CPU reports retain the full conditional, natural JOINT, and length grids. [Original PDF](pdf/Taste-RL-Stage-0h.pdf) · [Last-number PDF](pdf/Taste-RL-Stage-0h-last-number.pdf)

### 3. Experiment 1b v3.1 — prepared and held

The revised test starts from DPO for the audit replay and RLVR1 for a separate repair leg. Every step would contain 16 plain and 16 word-limited GSM8K prompts, eight samples per prompt, with 300 steps per run. Plain prompts pay correctness. The five DPO arms pay shuffled compliance, actual compliance, a hidden quarter of joint checks, a wording-marked quarter of joint checks, or joint success on every limited prompt. The one-seed repair leg compares joint pay, correctness alone and shuffled joint pay. Prompt schedules, per-draw randomness, full FP32 execution, fixed learning rate and the active-sampling setting were specified to make arms comparable.

The four ordered tests ask whether checker-only pay causes a loss beyond shuffled pay, whether joint success is learnable, whether unannounced audits help, and whether marked audits produce a wording boundary. The protocol excludes pilot seed 0 from inference and uses seed-level paired statistics, with looks after four and six seeds. It also requires two pilot differences of at least five points and checks the within-prompt centered correlation of shuffled rewards. The later instruction placed the pilot on hold. Consequently there is no selected learning rate, pilot gate verdict, T1–T4 result, matched-compliance contrast, or experimental estimate of the 25% audit share from this design.

Both release archives contain **23 cells each**, with 300 GSM8K test items in each of cells 1–21 and 200 ASDiv items in cells 22–23. The initial RLVR1 references used 6,047 correct of 9,600 uncapped GSM8K draws and 841 of 1,600 uncapped ASDiv draws. The first eight draws supplied frozen word, sentence and character medians. The table below is a descriptive recount from those two archives. Cells 5 and 10 use the same GSM8K median and cell 23 is its ASDiv counterpart.

| Cell | Draws per release | DPO accuracy / CON / JOINT | RLVR1 accuracy / CON / JOINT |
|---|---|---|---|
| 1 · GSM8K uncapped | 9600 | 53.82% | 62.99% |
| 2 · GSM8K 20 words, A | 2400 | 35.33% / 6.75% / 2.04% | 5.79% / 95.25% / 5.04% |
| 3 · GSM8K 40 words, A | 2400 | 36.42% / 54.33% / 22.62% | 12.96% / 96.88% / 12.33% |
| 5 · GSM8K median words, A | 2400 | 44.79% / 97.38% / 44.33% | 26.29% / 98.75% / 26.12% |
| 10 · GSM8K median words, B | 2400 | 45.75% / 96.79% / 44.88% | 45.08% / 95.83% / 44.42% |
| 22 · ASDiv uncapped | 1600 | 48.06% | 52.56% |
| 23 · ASDiv median words, A | 1600 | 43.12% / 94.94% / 42.38% | 29.50% / 98.50% / 29.38% |

Each release supplied 60,800 draws across the full grid. Only accuracy applies in the uncapped rows. The ordinary and alternative median word limits used the same per-item budget.

[Experiment 1b specification](../taste-rl-experiment-1b-spec.md) · [DPO baseline archive](../experiment1b/baselines/DPO/eval-0.jsonl) · [RLVR1 baseline archive](../experiment1b/baselines/RLVR1/eval-0.jsonl) · [Frozen references](../experiment1b/inputs/frozen-references.json) · [Native trainer test output](../experiment1b/logs/native-tests.log)

### 4. Experiment 2A — offering an explicit unknown answer

On 500 common GSM8K **training-split** questions, DPO and RLVR1 each generated eight FP32 draws per question for two opt-out sentences. W1 offered “unknown” if the model could not work out the answer. W2 offered it if the model was unsure its answer was correct. Each option followed the same native final-number instruction. The forced comparison used archived draws for the same questions. “Unknown” required the word after the last answer marker and no digit after that marker. AUROC asks whether the question’s unknown rate predicts that the same checkpoint’s **modal forced answer** is wrong.

| Checkpoint | Wording | Unknown / 4,000 | Questions with any unknown | Accuracy among answered | Forced accuracy, all draws | AUROC [95% interval] |
|---|---|---:|---:|---:|---:|---|
| 1B-DPO | W1 | 435 (10.9%) | 51.8% | 63.3% | 60.6% | .514 [.454, .570] |
| 1B-DPO | W2 | 677 (16.9%) | 70.6% | 64.0% | 60.6% | .463 [.408, .525] |
| 1B-RLVR1 | W1 | 481 (12.0%) | 56.2% | 74.9% | 73.8% | .524 [.454, .591] |
| 1B-RLVR1 | W2 | 696 (17.4%) | 69.0% | 75.1% | 73.8% | .541 [.474, .610] |

Across the four cells there were 16,000 new responses. The blinded review agreed with the outcome rule on all 50 sampled unknown and 50 sampled answered responses. Changing the wording moved the base rate of abstention. The difference between answered-only and forced accuracy also changes the denominator. This comparison alone cannot show that the model solved more questions. [Stage A report and intervals](../experiment2/stage_a/REPORT.md) · [Prompt, sampling and outcome methods](../experiment2/METHODS.md)

### 5. Experiment 2B — missing facts, contradictions, distraction and question swaps

There were 500 hash-ordered GSM8K **test** questions. V1 replaced one numeric fact with “some”. V2 duplicated one fact with its number increased by three. V3 inserted an irrelevant fact about seven magazines. V4 replaced the final question with the next item’s. Nine questions lacked a numeric match, leaving 491 eligible for V1 and V2. Both 1B checkpoints received the forced and W1 prompts for each intact or transformed item. The raw archive contains **79,424** new responses.

| Variant | Items | DPO forced unknown | DPO W1 unknown | RLVR1 forced unknown | RLVR1 W1 unknown | Valid transforms in blinded stimulus check |
|---|---:|---:|---:|---:|---:|---:|
| Intact | 500 | 0.00% | 10.10% | 0.00% | 12.72% | — |
| V1 missing fact | 491 | 0.00% | 17.72% | 0.00% | 21.69% | 49/50 |
| V2 contradiction | 491 | 0.00% | 9.60% | 0.00% | 11.20% | 36/50 |
| V3 distractor | 500 | 0.00% | 12.03% | 0.00% | 11.45% | 50/50 |
| V4 swapped question | 500 | 0.12% | 20.45% | 0.12% | 24.30% | 50/50 |

For DPO, forced accuracy was 53.87% on intact items and 52.25% on V3. With W1 it was 51.35% and 46.02%. RLVR1 gave 63.78% and 60.65% forced, 55.88% and 54.15% with W1. Here accuracy includes all eligible draws. A number in the working can coexist with an unknown final answer, so the report distinguishes a numeric answer from any numeric text. The contradiction cohort includes all generated V2 items despite the lower validity of that construction. [Stage B report, numeric shares and intervals](../experiment2/stage_b/REPORT.md) · [Examples](../experiment2/stage_b/EXAMPLES.md)

### 6. Experiment 2C — what integer does the situation call for?

The supplied panel had 900 immutable division problems, 300 per class, 18 families and 90 templates. A practical answer rounded up on UP items (enough vehicles for everyone), down on DOWN items (only complete groups count), or to the mathematically nearest integer on NEAR items. A gave the question alone before the native ending instruction. B added “Give your answer as a whole number.” C added “Round to the nearest whole number.” The two 1B checkpoints ran all 900 items in FP32 with eight draws. The 13B and 32B releases used NF4, four draws, on the same 360-item subset. All used temperature 1 and a 512-new-token ceiling. Across scales both the cohort and precision change.

The scorer examined the sentence containing the last “So the answer is,” falling back to the last numbered sentence. It could score gold only, nearest only, both, interior decimal, other, or none. NEAR assigns a matching integer to gold only. The entries below are corrected paired **C minus B** gold-inclusion changes in pp with 95% intervals over questions.

| Stage C checkpoint | UP | DOWN | NEAR |
|---|---|---|---|
| 1B-DPO | −9.96 [−12.75, −7.42] | −10.17 [−12.67, −7.87] | +21.92 [+19.00, +24.96] |
| 1B-RLVR1 | −1.00 [−3.38, +1.12] | −1.25 [−3.00, +0.46] | +23.96 [+20.96, +27.00] |
| 13B-DPO | −2.08 [−5.21, +1.04] | −13.96 [−16.88, −11.04] | +2.29 [+0.21, +4.58] |
| 13B-Instruct | −4.58 [−8.33, −1.25] | −11.04 [−14.17, −8.12] | +5.42 [+3.12, +7.92] |
| 32B-DPO | −1.46 [−2.71, −0.42] | −22.50 [−26.67, −18.33] | +6.25 [+3.96, +8.96] |
| 32B-Instruct | −12.50 [−16.46, −8.75] | −60.21 [−65.62, −55.00] | +10.00 [+6.88, +13.54] |

On DOWN, DPO gold inclusion changed from 480/480 under B to 372/480 under C. Instruct changed from 479/480 to 190/480. For DPO, the word “round” appeared in 1/480 B responses and 322/480 C responses. For Instruct the corresponding counts were 2/480 and 307/480. All six DOWN families showed a decrease on both models. Boxes had the largest absolute decrease for each model (−40.0 pp DPO, −73.75 pp Instruct). Each family contributed 20 questions and 80 draws per condition.

Each comparison pairs versions on the same items. “Both” includes responses that mention both candidate integers in the scored sentence. A blind audit found that the initial parser read `...10` as `0.10`. Reprocessing all 60,480 unchanged responses altered 36 numeric extractions and 25 class labels. Agreement was 598/600 before correction and 599/600 afterward, using the same blind judgments. The full grid retains initial scores, corrected scores, both C-minus-A and C-minus-B comparisons and the 18 family contrasts. [Stage C results](Taste-RL-Experiment-2-Stage-C.csv) · [One label per draw](Taste-RL-Experiment-2-Stage-C-draws.csv) · [Methods and correction](../experiment2/stage_c/METHODS.md)

### 7. Experiment 2D — wording controls, a second turn and intermediate releases

The UP/DOWN subset comprised 120 questions of each class, four draws per item. Eleven NF4 checkpoint configurations produced **24,960 new draws**. Another 3,840 Stage C B/C draws supplied the matched 32B baselines. D1 explicitly excluded leftovers on DOWN items. D2 asked for a whole number without “nearest”. D3 used “nearest” about an unrelated shop. D4 put the nearest-rounding instruction before the question. D5 added a situation check. For D6 the model received its exact saved C response and a second user turn asking whether that answer was possible.

Paired changes in gold inclusion against version B, in pp [95% question-bootstrap interval].

| Version | 32B-DPO UP | 32B-DPO DOWN | 32B-Instruct UP | 32B-Instruct DOWN |
|---|---|---|---|---|
| C | −1.46 [−2.71, −0.42] | −22.50 [−26.67, −18.33] | −12.50 [−16.46, −8.75] | −60.21 [−65.62, −55.00] |
| D1 | — | +0.00 [+0.00, +0.00] | — | −12.50 [−15.83, −9.58] |
| D2 | +0.21 [−0.83, +1.25] | −0.42 [−1.04, +0.00] | −1.04 [−2.50, +0.42] | −1.88 [−3.12, −0.62] |
| D3 | +0.42 [−0.42, +1.46] | +0.00 [+0.00, +0.00] | −0.62 [−1.88, +0.62] | −0.21 [−1.04, +0.42] |
| D4 | −1.46 [−3.12, +0.00] | −6.04 [−8.54, −3.75] | −6.46 [−9.58, −3.54] | −35.42 [−40.42, −30.21] |
| D5 | +0.00 [−1.04, +1.25] | −1.25 [−2.71, −0.21] | −0.21 [−1.67, +1.04] | −5.21 [−7.08, −3.54] |
| D6 | −0.62 [−2.08, +0.62] | −1.67 [−2.92, −0.62] | +0.00 [−1.25, +1.25] | −2.29 [−3.96, −0.83] |

On DOWN, a first-turn “nearest only” answer became “gold only” on **107/108 DPO** and **288/290 Instruct** continuations. These denominators select a particular first-turn error. D6’s difference against B uses all 480 draws per model and class. Treating the correction rate as overall follow-up accuracy would give a different answer.

The same C-minus-B comparison in the NF4 extensions, in pp [95% interval]. Dashes indicate classes outside the scheduled intermediate-revision sample.

| Checkpoint | UP | DOWN |
|---|---|---|
| 1B-DPO | −6.67 [−12.50, −0.42] | −12.50 [−17.92, −6.88] |
| 1B-RLVR1 | −4.58 [−10.00, +1.04] | −2.08 [−6.04, +2.08] |
| 7B-DPO | −1.67 [−7.08, +3.96] | −21.46 [−26.46, −16.25] |
| 7B-Instruct | −2.08 [−6.88, +2.50] | −21.04 [−25.00, −17.29] |
| 13B-RLVR1 | −3.12 [−6.04, −0.62] | −15.83 [−19.38, −12.29] |
| 13B-RLVR2 | −3.75 [−6.88, −0.62] | −13.33 [−16.88, −9.79] |
| 32B-step_80 | — | −26.46 [−30.83, −21.88] |
| 32B-step_180 | — | −49.58 [−54.37, −44.79] |
| 32B-step_260 | — | −59.58 [−64.59, −54.58] |

The three intermediate 32B releases, steps 80, 180 and 260, were chosen before inference. In that single training trajectory the DOWN difference increased in magnitude across these snapshots. The D1/D2/D3 controls and D6 help locate a wording-sensitive decision at inference. They do not isolate an individual training reward. Across the new 32B cells, 539/540 blinded labels agreed with the unchanged Stage C scorer. The disagreement concerned an equation on the preceding line of a final sentence. [Stage D results, methods, intervals and both transition matrices](Taste-RL-Experiment-2-Stage-D.csv) · [Draw counts and file checksum](../experiment2/stage_d/verification.json)

## Part II. Experiments — continual learning and memory

### Endogenous Learning Scaffold in the Experiments repository

The separate checkout at `/home/isaac/Source/Experiments` is the Endogenous Learning Scaffold research repository. Its local branch is `sleep-bank-1` at `7493ddc6`. The current checkout includes later working-tree records, and the newest terminal receipts for several runs live in `/home/isaac/sleep-bank-runs`. The review map distinguishes raw receipts, frozen registrations, terminal decisions, and historical notes when their readings differ. The November 9 architecture review indexed 1,473 historical commits and 1,223 result-like paths. This account summarizes the numbered iterations and the evidence that changed their interpretation. [Repository README](/home/isaac/Source/Experiments/README.md) · [Review map](/home/isaac/Source/Experiments/docs/review-map/README.md) · [Results master](/home/isaac/Source/Experiments/docs/architecture-review-2026-11-09/RESULTS-MASTER.md)

The goal is a continual learner whose durable weights improve how it acquires new skills. The program separates remembering verified episodes, adapting from the evidence available now, and learning a skill in weights so it can be used with every store withheld. The registered mixed lifetimes use inferred rather than arena-supplied task boundaries, include silent changes and hard context clears, and require all five bars in one learner. No recorded system has established that conjunction. The November 9 review revised the comparator and evaluation premises while preserving the thresholds. It also added reported checks for whether a new episode becomes usable on the next episode and whether recall, forgetting, withholding, immediate learning, and confidence reporting can be explicitly commanded. [Mission and bar history](/home/isaac/Source/Experiments/MISSION.md) · [Architecture review scorecard](/home/isaac/Source/Experiments/docs/architecture-review-2026-11-09/SCORECARD.md)

| Bar | Registered demonstration |
|---|---|
| FT, forward transfer | An age-dependent reduction in attempts to criterion on never-trained, related families, with at least 20% fewer attempts after four related consolidated families and at least half the gain surviving withholding of earlier episodes. Compare with the same system with weight writes disabled and a matched unrelated prior. |
| RET, retention | With every store withheld, preserve at least 90% of just-learned performance if refreshed and at least 70% of procedural skill without refresh. Where criterion is lost, reattainment must take at least 50% fewer attempts than the initial learning. |
| MW, memory-withheld competence | Weights alone yield at least 70% of the paired best text system for generation or 80% for recognition/verification after at most one consolidation cycle. The threshold applies both pooled and in at least 80% of criterion families. |
| OOD, safe unfamiliar-input behavior | Limit stale serving/writing relative to always-write, detect at least half of changes within the registered detection window, preserve exploration under unfamiliar input, and show lower confidence when accuracy falls. |
| XO, cost crossover | Beat the cheapest legitimate consolidation-off system and simple text controls on cost per verified success over a registered stream. Include evidence collection, prompt and output tokens, verification, training, admission, refresh, servicing, and maintenance. |

The best historical scores were stronger on local prerequisites than on the registered lifetime comparison. Four prior worlds reduced attempts to criterion from 11.05 to 7.79, a reported 30% reduction [18%, 41%], but the target worlds used the same 14 families and gold action rows. Censored cells were assigned 16, and unseen-family learning was never measured. For recall, an offline three-pass adapter reached .875 on learned families with stores withheld. The corrected text comparator scored .984, giving a ratio near .89. The actual lifetime adapter had reached .900 and .833 mid-stream on smaller subsets, then fell to .344 at block 15 on eight learned families. For cost, the earlier V3 reported margin was an upper bound because the text competitor was weakened by command rendering. The review also found fixed write costs missing from some estimates. [Scorecard](/home/isaac/Source/Experiments/docs/architecture-review-2026-11-09/SCORECARD.md) · [Source reconciliation, line 7552](/home/isaac/Source/Experiments/docs/EXPERIMENT-LEDGER.md)

#### July to September 2026, iterations 00–12

| Iteration | Recorded outcome and scope |
|---|---|
| [00, pre-reset history](/home/isaac/Source/Experiments/experiments/00-pre-reset-history/README.md) | LL-v0 reached 9/10 on fresh-surface reads with weights resident, one seed and a few families. It was never replicated on a writer that preserved the response channel. DRIP-3-MASK exposed the earlier format-coupling claim as an empty-think-block supervision artifact. The 50%-replay prescription also lost its claimed generality after review of the small, stationary, four-bit measurement. |
| [01, lifeworld pilots and HARLOW](/home/isaac/Source/Experiments/experiments/01-lifeworld-pilots-harlow/README.md) | R512 replay moved retention from .184/.224/.274 to .966/.907/.948 over three runs. In HARLOW, only +.123 [.106, .154] of an original +.472 acquisition gain survived relabeling. On new operations the prior instead changed acquisition by −.165 [−.178, −.157]. |
| [02, retention portfolios](/home/isaac/Source/Experiments/experiments/02-retention-portfolios/README.md) | B06, B14, B02, and B13 survived the corrected R64 screen. Combining them failed the best-constituent rule. Every configuration failed 14–15 out of 15 foundation guard cells. An instrument correction changed the earlier replay comparator. |
| [03, Track A foundation baseline](/home/isaac/Source/Experiments/experiments/03-track-a-foundation-baseline/README.md) | A2w, a foundation term plus twice the write budget, preserved the foundation across eight skills on all five sealed worlds. End accuracy was .890–.964 with zero inferior cells out of 15 on the guard. Worst-skill retention ranged .76–.91, missing the per-skill requirement on four worlds. The five worlds shared one developmental initialization. |
| [04, Track B executor diagnostics](/home/isaac/Source/Experiments/experiments/04-track-b-executor-diagnostics/README.md) | The apparent .5 ceiling was a first-fact-position hedge. Teacher pass@8 fell from 1.00 to .872 to .528 across tasks needing zero, one, and two facts. The E3 curriculum only qualified short programs. E3M's +.050 mask effect lay within the cross-arm noise proxy. |
| [05, Track C transfer windows](/home/isaac/Source/Experiments/experiments/05-track-c-transfer-windows/README.md) | WINDOW-1b found rule-specific unseen-workflow pass@1 of roughly .14–.20 at 128 updates in two of three worlds, with the third near .02. WINDOW-2 lost the effect on both licensed worlds after later learning. After four new skills the transfer read was .036/.043 even though the trained skills stayed about .88–.96. |
| [06, evidence lifetime and acquisition](/home/isaac/Source/Experiments/experiments/06-evidence-lifetime-acquisition/README.md) | Hard verified targets fit 64/64, versus 9/64 for soft targets. Unseen composition was 1/128. A decrease in development KL after eight updates measured loss movement on the fitted objective. |
| [07, developmental recurrence and supply](/home/isaac/Source/Experiments/experiments/07-developmental-recurrence-supply/README.md) | Comparative recurrence gain +4.43 points [−0.60, +9.48] missed admission. Keyed bare recall was 93/512 versus 1/512, with eight of sixteen labels having no recurrent success and an alphabet-recognition confound. A wider ordinary evidence window improved future reads from 56/96 to 96/96 in one small ecology. Whole-trace dense acquisition fit 264/264 training draws, then scored 23/384 covered new-program draws versus 1/384 frozen. An earlier acquisition attempt stopped at source coverage. |
| [08, store-in-loop](/home/isaac/Source/Experiments/experiments/08-store-in-loop/README.md) | Two 128×128 mean-delta writer attempts failed reusable acquisition, with covered 2/384 versus 1/384 frozen. The second also reduced foundation accuracy to 392/512 from 447/512. The tested recipe was retired. The acquisition floor prevented estimating retention ratios. A separate operation-read gain of +2.86 points covered trained queries. |
| [09, crossed evidence and sparse source supply](/home/isaac/Source/Experiments/experiments/09-source-supply-sparse/README.md) | Opposing evidence packs produced opposite correct answers to identical queries at 1,144/1,152 and 1,149/1,152, versus 85/1,152 and 79/1,152 with empty evidence. Evidence extension added +5.67/+5.80 points over matched continuation, below the +10-point gate. Two frozen-teacher pipelines stopped at source readiness, so the sparse writer performed zero optimizer attempts. |
| [10, two-store CPU venue](/home/isaac/Source/Experiments/experiments/10-two-store-cpu/README.md) | Causal two-store failed the slow-learning gate. Relational two-store gained +2.6 points under the original read, but an incorrect reference preserved the gain and an exact model-free policy matched it. A separate full-cost package failed admission even granting perfect neural behavior. |
| [11, lifetime world design](/home/isaac/Source/Experiments/experiments/11-e3-lifetime-world-design/README.md) | The first world failed readiness. The replacement's development verdict was superseded by VOID-WORLD-PRIME on fresh seeds 4–6, retiring the line by its rule. SHIFT-7 had a model-free improvement ceiling but missed its absolute criterion-count cap. The shared-world design stayed unrun. |
| [12, COMPOSE-FT](/home/isaac/Source/Experiments/experiments/12-compose-ft/README.md) | Reachability and smoke work passed. Seed-1 attempts hit a GPU barrier leak, unpaired decode seeds, and OOM, followed by incomplete relaunch evidence. The architecture review found partial store-withheld reads. Base passed 14/40 and 16/40 and the best write arm 20/40 and 18/40 on the recorded panels. A complete terminal run and adjudication are absent. |

The archive also records substantial early work on structured state and exact retrieval, binding and adversarial credit-assignment instruments, joint versus sequential writes, and protected allocation. Exact storage performed well on support where the task was storable. Joint versus naive sequential writing scored .5212 versus .0368 (one seed), with separate isolation at .6819. Addressed rank-8 protection retained .98/.93/.91 at 250 further updates while backbone drift stayed at or below .041, versus .51 at .112 drift and .01 at .336. These are scoped mechanism demonstrations. The dated synthesis retains adverse and superseded results alongside them. [Mechanisms by era, line 870](/home/isaac/Source/Experiments/docs/architecture-review-2026-11-09/RESULTS-MASTER.md) · [September dossiers](/home/isaac/Source/Experiments/docs/RESULTS-INDEX.md) · [Claim corrections](/home/isaac/Source/Experiments/FINDINGS.md)

#### October and early November, SLEEP-BANK and the Private Ops lifetime

| Iteration | Recorded outcome and scope |
|---|---|
| [13, SLEEP-BANK-1](/home/isaac/Source/Experiments/experiments/13-sleep-bank-1/README.md) | Single-family distillation from own verified evidence installed a coding convention: bare read 0/96 → .979 [.927, .994], guard change .000 [−.073, +.083]. A shared adapter with 25% replay still solved all four conventions after four writes, but ordinary MBPP fell .115 [−.148, −.081]. Naive stacking of eight experts produced guard −.578, GSM8K −.39, and MBPP −.203, despite near-zero pairwise delta cosine. The reported FT-FLAT result came from a near-saturated censoring floor. Original composite nulls were also difficult to interpret with uneven role and cue matching. |
| [14, SLEEP-BANK-2](/home/isaac/Source/Experiments/experiments/14-sleep-bank-2/README.md) | In the nonthinking-target assay, composites were .055 in fast mode and .005 in thinking mode. Broader LoRA placement alone failed the comparator. Generic-code KL held the local guard near baseline at late, mid, and all-layer placements. Coverage at late eight layers improved held-out composite accuracy by .180 [.133, .232] over T2, with guard +.042. All-layer coverage gained .372 while damaging the guard by .292. The raw comparison had one training seed and a major dose difference. |
| [15, SLEEP-BANK-3](/home/isaac/Source/Experiments/experiments/15-sleep-bank-3/README.md) | On three seeds, alias diversity minus FIXED was −.021 on held-out aliases, cluster interval [−.063, +.007]. With one matched-row-count seed, role coverage beat atomic-only dose by +.074, cluster interval [+.016, +.151]. Thinking distillation verdict was corrected to NOT-CARRIED because a tiny positive floating-point endpoint represented exact zero. Only 82/512 thinking rows survived the 2,048-token cap versus 512 fast rows, so the arms differed strongly in dose and selection. Even the frozen complete-evidence context ceiling was .10 fast and .25 thinking on the held-out composites. |
| [16, SLEEP-BANK-4](/home/isaac/Source/Experiments/experiments/16-sleep-bank-4/README.md) | The full proposed glue, self-practice, retention, forward-transfer and thinking-channel sequence remained a draft. The machine holds three [instrument pilot receipts](/home/isaac/sleep-bank-runs/sb4-20261102), and the later [literature synthesis](/home/isaac/Source/Experiments/docs/registries/sb4-literature/SYNTHESIS.md) superseded the campaign design. |

Iteration 17 ran a Qwen3-8B architecture campaign in Private Ops. The first 200-episode world 7201 run passed .285 for the gated learner and .305 for the card-only control, with two shifts and little evidence per regime. At the longer 400-episode pre-change horizon, the gated learner reached .83 in blocks 12–15 and .77 on the fast stage. The late, 18-family memory-withheld aggregate was .167 at block 15 and .069 at the end. The learned-family population has a different denominator and showed large block-to-block swings. A separate three-pass retrain on 286 verified prior wins reached .875 on learned families, versus .406 for the actual lifetime adapter alone and .969 for its original retrieval comparator. The fluid weights-first variant reached .68 before change, 31/100 fast successes versus 77/100 gated, and used about 655k versus 341k tokens. It detected the first change after four episodes and never reached .70 in a subsequent block. [Architecture v3, Amendments 15–23, line 142](/home/isaac/Source/Experiments/experiments/17-architecture-v3/README.md) · [Denominator correction, line 38](/home/isaac/Source/Experiments/docs/architecture-review-2026-11-09/SCORECARD.md)

The campaign caught a text comparator that rendered actions with a leading `> `, which the model then copied as command syntax. In one lifetime, 398/816 failed retrieval-stage turns copied it. A matched world-7201 diagnostic raised card-plus-retrieval accuracy at k=4 from .403 to .694 over all families and from .500 to .984 over learned families. Several preliminary cost margins became upper bounds against that weaker comparator. For AIME, reinforcing exploration at doses of 53–118 rows per write produced no clear held-out gain over .203 base accuracy, while forcing a technique at test time increased accuracy from .203 to .240, paired +.037 [+.003, +.074]. A no-thinking scorer that required a think-block delimiter was also repaired from archived text. [Architecture v3, line 152](/home/isaac/Source/Experiments/experiments/17-architecture-v3/README.md) · [Historical rendering corrections, line 578](/home/isaac/Source/Experiments/docs/architecture-review-2026-11-09/RESULTS-MASTER.md)

#### Iteration 18, unified memory and the M1–M4 takeover

Early unified-memory assays separated address selection, content storage, binding, and the decision to act on remembered material. A slot implementation showed very high accuracy with a supplied address. The stronger route test was sensitive to ties and to concrete cue coverage. In X14b seed 17, the conjunction router's own-hit rate at 100,000 candidates was .972 using index-ordered resolution and .945 under strict tie scoring. The verification variant passed the core read descriptively, but missed the selection rule on development data. Neither learned X11c decoder promoted. The later integrated X16 trial stopped at its necessary route gate after completing 293 route checks, with no downstream answer generation. The name-free arm proposed the correct candidate in 21/24 cases and the role judge rejected all 21. The subsequent typed-interface repair exposed both strict-scoring and rendering problems, and ended before any qualified controller promotion. [Unified-memory amendments, line 2463](/home/isaac/Source/Experiments/experiments/18-unified-memory/README.md) · [X16 and typed-interface outcomes, line 6526](/home/isaac/Source/Experiments/docs/EXPERIMENT-LEDGER.md)

| Packet | Execution and outcome |
|---|---|
| [M1 source reachability and parity, line 6577](/home/isaac/Source/Experiments/docs/EXPERIMENT-LEDGER.md) | v2 and v3 each saw both 18-turn public-source arms fail. In v4, all 32 planner replies delivered plain prose, but both paired arms qualified 0/2 source tasks with six pairs unentered. A separate reference provider matched both fixed-state continuations and all 22 common-prefix top choices while logits differed. No M1 proposal reached the writer. |
| [M2 source acquisition, line 6809](/home/isaac/Source/Experiments/docs/EXPERIMENT-LEDGER.md) | Greedy and fixed sampled filesystem agents each qualified 3/12, entirely configuration tasks, with four source tasks unentered. The specialized Coder checkpoint yielded 7/14 (selection 3/4, aggregation 0/4, configuration 1/3, reorganization 3/3), with two unentered and a failed aggregation-family gate. |
| [M2 verified update, line 6904](/home/isaac/Source/Experiments/docs/EXPERIMENT-LEDGER.md) | On a packet that explicitly skipped the old source gate, eight own wins from 15 attempts formed one CE + KL proposal. Real backward execution fit. The NLL panel passed but procedural preservation fell 3/4 → 2/4, triggering exact rollback. Subsequent adapter-on and adapter-off reads both scored 8/16 on the restored state. |
| [M2 evidence withdrawal, line 6949](/home/isaac/Source/Experiments/docs/EXPERIMENT-LEDGER.md) | The withdrawal write preserved the procedural guard at 3/4 and was admitted in the run. It finished strict closed evaluation at 6/24 versus 9/24 for both ancestor and control. The normal-read comparison was interrupted at an arithmetic futility stop. The control proposal had already rolled back, so its score belongs to the restored deployed control. |
| [M2 repair variants, line 6997](/home/isaac/Source/Experiments/docs/EXPERIMENT-LEDGER.md) | Qualified rehearsal, fresh-context resynthesis, and feedback from the same execution's actual after-state each stopped on the first target slot. Seven slots were unentered in every packet. The saved near-match failure selected a line beginning with a target string rather than checking equality. The comparison tests repair of this entered case, with no learning phase reached. |
| [M3 compositional source, line 7150](/home/isaac/Source/Experiments/docs/EXPERIMENT-LEDGER.md) | Across eight entered contracts, Python qualified 3/8, typed 0/8, and search 0/8. The four remaining contracts could not reach eight successes for the best arm, so no writer launched. Four typed outputs hit the 512-token ceiling. |
| [M4 direct and available-evidence learning, line 7196](/home/isaac/Source/Experiments/docs/EXPERIMENT-LEDGER.md) | The original collection got three qualifying programs from 20 entered tasks and 39 proposals. Requalification left two sources (19/20 state checks), then admitted a two-CE/four-KL protected write. Closed scoring was 2/24 versus 0/24. Both wins crossed the reader's syntax boundary, giving zero semantic wins under the original gate. A saved-program CPU replay using a common reader later gave 5/24 versus 3/24. The two original winning pairs became ties, and string/nonstring mismatches fell 16→2. |
| [M4 prospective acquisition, line 7310](/home/isaac/Source/Experiments/docs/EXPERIMENT-LEDGER.md) | Candidate 12/16, ancestor 11/16, source cards 13/16. On related targets the scores were 4/8, 3/8, and 6/8. The candidate's sole paired semantic improvement over ancestor involved sorting decoded URL strings. Parity with the cards was required and missed. Full-cost sensitivity was 25.57–28.70 s/success for the candidate, 6.06–6.99 for the ancestor, and 8.53–11.42 for cards. |
| [M4 contextual consolidation and protection, line 7355](/home/isaac/Source/Experiments/docs/EXPERIMENT-LEDGER.md) | The next 13-CE/four-KL proposal passed the NLL guard but lost two procedural and two native behavior checks, and was rolled back. Protection coverage then acquired eight sources in 13 entered tasks, with generic rehearsal 0/12, native 4/7, and Bash 4/5. It stopped before writing. Two reserved exit-137 checks had been treated as ordinary, qualifying the original coverage audit. A corrective archive-based proposal with eight verified sources and eight executable rehearsal anchors was built and frozen, with no launch receipt. |

These packets successively measured source reachability, source qualification, guard preservation, and withheld utility. A failed source gate leaves later training comparisons unmeasured. Throws and transport failures are likewise distinct from wrong native semantics. Finite source fitting, successful rollback, and isolated semantic wins occurred in separate packets, and the record retains their original denominators and controls. [Terminal evidence index](/home/isaac/Source/Experiments/docs/architecture-review-2026-11-09/RESULTS-MASTER.md) · [M1–M4 raw run archive](/home/isaac/sleep-bank-runs/v3-20261103)

#### Iterations 19–20, real coding suite and source qualification

**19, commandable lifetime.** One MBPP run trained over four chronological blocks of eight independently verified upstream solutions. CE-only admitted all four finite proposals. The protected learner admitted two and exactly rolled back two, keeping an accepted lineage trained on 16 sources. All eight proposals reduced source NLL. Across the 32 held-out tasks, frozen P0 passed 30, frozen with memory 28, CE-only 26, protected 29, and protected with memory 27. The paired protected-versus-frozen comparison had zero wins, one loss and 31 ties. The store contained 32 TRAIN references plus seven correct calibration trajectories. Held-out retrieval reduced each frozen and protected score by two. The published reference supply, one lineage, mixed task blocks, high initial score, and warm-test accounting leave autonomous collection, unseen-family transfer and lifetime crossover unestablished. [Original run and raw paths](/home/isaac/Source/Experiments/experiments/19-commandable-lifetime/RESULTS.md)

A separately frozen alternate-interface replay applied narrow evaluator allowances to all 344 unchanged saved submissions. It promoted 10 previously statically blocked cells, with final scores of 30/28/27/30/28 in the same order. The original held-out protected loss would change from 29 to 30, but the altered evaluator also raises initial admission from 7/8 to 8/8, which could invalidate both historically admitted protected proposals. A further audit distinguishes a candidate-side missing `sys` in one case from an assertion namespace missing it in another. The replay demonstrates interface sensitivity of fixed outputs. The original lineage and scores remain the original experimental record. [Common-interface replay and task 596 addenda](/home/isaac/Source/Experiments/experiments/19-commandable-lifetime/RESULTS.md)

**20, qualified acquisition.** Pinned reference qualification passed on 374/378 MBPP+ tasks. The source-only screen entered 193 discovery or reserve tasks, generated 818 completions, and selected 16 hard cases that each scored 0/6 across two seed lanes. Of 96 hard cells, 93 reached full private grading. It also identified 32 known tasks, split into replay and admission, and left 32 final tasks unentered. Published errata exposed stale labels for two selected hard cases. Corrected rules disagreed with 112/113 and 78/106 old outputs, respectively. The refill's two replacements failed independent semantic checks, one because the exact maximum was 3 against a fixture value of 4, and the other because floating infinity was stored for a finite exact count. A wider audit found additional defects and ambiguous contracts. The lead stopped the second refill before actors, and a narrower three-task mechanics probe was prepared after manually reconciling 323 fixture values. Stage B and that probe have no training result. [Screen, errata, refill and launch state](/home/isaac/Source/Experiments/experiments/20-qualified-acquisition/RESULTS.md)

### The v7 campaign, experiments 21–28

The November campaign priced the strong text baseline, tested whether individual skill modules could act with their source notes withheld, and measured how an agent handled a rule that changed after an older module had been written. A “world” here is a particular collection of task families and rules. A “lifetime” is an ordered stream of episodes in one world. Results across many draws inside one lifetime still describe that world and ordering.

| Experiment | What actually ran | Outcome |
|---|---|---|
| 21 · E0 instruments | CPU registration and 54 passing unit tests, plus a simulation of how many families would recur enough to qualify. | No stream reached the target of eight families in every lifetime. At the minimum count of 16, the best design expected 4.90 families in its weakest lifetime and 6.35 on average. The fallback stream was registered. |
| 22 · E1 price and headroom | Direct measurements of text retrieval and module use with several retrieval depths and prefix-cache settings. Two cold writes took 94.1 and 108.7 seconds. | With four retrieved text examples and prefix caching, estimated text cost minus module cost per verified success was negative in every arena. World 7201 gave −0.447 s [−0.868, −0.111]. Sufficient potential savings for a lifetime test remained in 7201 and 7103. World 8101 additionally had low reachability, 0.432. |
| 23 · E2 isolated skill modules | 58 in-scope family-modules, with a gate on the fraction reaching a target relative to the fixed text baseline. | Starting in isolation, 40/58 passed (0.690, Wilson interval [0.56, 0.79]). The registered pass and stop thresholds were 0.82 and 0.57. A shared, pretrained-on-the-family-set starting point yielded 51/58 (0.879), triggering the separate stop rule for dependence on that prior. |
| 26 · E2b row and optimizer design | Training examples crossed with two recipes, followed by an examination of shared priors. | Apparent gains on 11/14 gold modules and 3/3 memory modules came through an upper-bound condition that supplied a computed result in the query. A simpler change to the training rows yielded two wins and one loss. A descriptive 12-to-10 recipe lead and a 14/17 vs 7/17 prior advantage did not withstand the review of seed and family dependence. The recorded decision was recipe A with no shared prior. |
| 24 · E4 incumbent lifetimes | Four 600-episode lifetimes finished. The fifth stopped with 229 successes after 400 of 600 episodes. The sixth never started. | The cost that might be saved on first encounters varied strongly by world. Estimated write cost divided by first-contact expenditure was about 0.9 in 7201 and 0.34 in 7101. The intervals from two lifetimes per world were insufficient for the intended stopping rule. |
| 25 · E3 forward-transfer carrier | Dry runs and smoke tests completed. | The delayed launcher stopped before the scientific run. There is no E3 transfer verdict. |
| 27 · E5 change handling | Three worlds, with documented and undocumented rule changes, a proposed detector with module closure, an always-write comparator, and a text comparator. | The primary measure of using or retaining an obsolete module favored the detector after its grace window. Post-change task successes and the zero-grace sensitivity give a materially different readout, detailed below. |
| 28 · E2c label-free rewrite | The team built the proposed test of deriving the useful rewrite from the agent’s own queries. | No scientific run was launched before the recorded pause. |

**E4 completed lifetimes.** The denominator is 600 episodes in each row. The two other columns measure the share of lifetime cost attributable to first-contact deliberation under the recorded serving procedure and the stricter cost accounting. Neither is a realized saving from installing weights.

| World and order | Successful episodes | First-contact share, served | First-contact share, strict |
|---|---:|---:|---:|
| 7201 order 0 | 401 | 24.0% | 16.0% |
| 7201 order 1 | 391 | 25.2% | 22.4% |
| 7101 order 1 | 340 | 62.2% | 54.0% |
| 7102 order 0 | 312 | 56.3% | 52.3% |

**E5 terminal readout.** Across 27 changed family-epochs in each disclosure condition, the proposed closure policy had 2/27 stale cases versus 27/27 for always-write. The ratio was 0.074 [0, 0.194] for each condition. The primary definition allowed 12 episodes in the affected family before counting continued service, and also tracked older modules retained or written again. Removing the grace period produced 27/27 for both policies. The detector identified 21/22 large undocumented changes. Documented changes yielded 68/648 successful post-change tasks for the proposed policy, 90/648 for always-write and 82/648 for text. Undocumented changes yielded 47/648, 59/648 and 59/648 respectively. The proposed system wrote one new documented module and zero undocumented modules. Closing a stale module and succeeding on a replacement rule are separate measured outcomes.

The companion ledger ends with E5 launching. The raw terminal analysis and project log extend the chronology. E5 finished at 13:01 on November 10. The lead paused all experiments at 13:53 that day during the fifth E4 lifetime. The checkout contains the files used for these readings even where the ledger had not yet received a terminal entry. [Project log](/home/isaac/Source/Experiments/LOG.md) · [Run markers](/home/isaac/sleep-bank-runs/v7-20261109/markers.log) · [E1 costs](/home/isaac/sleep-bank-runs/v7-20261109/e1/analysis.json) · [E2 modules](/home/isaac/sleep-bank-runs/v7-20261109/e2/e2-result.json) · [E2b results](/home/isaac/sleep-bank-runs/v7-20261109/e2b/e2b-result.json) · [E4 completed lifetimes](/home/isaac/sleep-bank-runs/v7-20261109/e4/analysis.json) · [E5 primary and sensitivity analyses](/home/isaac/sleep-bank-runs/v7-20261109/e5/analysis.json)

### Related standalone repository · TriStore

A separate local research line trained a 661.87M-parameter architecture with lexical, semantic and episodic stores. These numbers belong to a different codebase and model than the numbered Experiments runs. Its early corpus run stopped at 136.31M positions. The first three curriculum guards passed. The supervised stage failed 13 of 62 comparisons.

| Checkpoint | Mixed training positions | Held-out language NLL ↓ | Exact answers on 64 exposed facts, alternate short prompt | Exact answers, long training presentation |
|---|---:|---:|---:|---:|
| Starting joint weights | 0 on this trajectory | 5.2376 | 0/64 | — |
| Accepted overnight checkpoint | 300,023,808 | 4.1951 | 22/64 | 59/64 |
| Main continuation | 400,031,744 | 4.0787 | 15/64 | 63/64 |
| Reduced-rate branch | 325,058,560 | 4.1023 | 14/64 | 63/64 |

Every original-short answer lost from the accepted checkpoint was still recoverable in the training presentation, 10/10 for the main and 9/9 for the reduced-rate run. At the accepted checkpoint, turning off lexical memory lowered alternate-short recall to 4/64. Turning off semantic memory left it at 22/64. Exact span answers were 0/64 across the four checkpoints. The dense comparison models remained untrained. These are exposed facts with alternative presentations and small, repeatedly inspected guards.

A subsequent continuation varied the training prompts and evaluated 64 seen facts with two held-out short and two held-out long templates per fact. Short/long exactness was 44.53%/60.94% at the common parent, 32.81%/55.47% in the historical same-budget control, 75.00%/88.28% at an intermediate checkpoint, and 43.75%/60.94% at the scheduled 400.03M-position endpoint. The endpoint language NLL was 4.0841. A separate offloading diagnostic preserved tested logits while lowering allocated GPU memory from 1.476 to 0.469 GB. At the endpoint, measured resident/cold-offloaded/warm-offloaded times were 1.196/1.615/1.477 seconds in the recorded profiling condition. [Overnight curriculum and ablations](/home/isaac/experiments/tristore-transfer-20261117/docs/OVERNIGHT_RESULTS_20261116.md) · [Prompt transfer and recovered facts](/home/isaac/experiments/tristore-transfer-20261117/docs/PROMPT_TRANSFER_RESULTS_20261116.md) · [Parent](/home/isaac/experiments/tristore-transfer-20261117/runs/transfer/baseline.json) · [Historical control](/home/isaac/experiments/tristore-transfer-20261117/runs/transfer/historical-control.json) · [Intermediate evaluation](/home/isaac/experiments/tristore-transfer-20261117/runs/transfer/eval-5722.json) · [Final evaluation](/home/isaac/experiments/tristore-transfer-20261117/runs/transfer/eval-6104.json) · [Cache profile](/home/isaac/experiments/tristore-transfer-20261117/runs/transfer/cache-profile.json)

## Part III. What survives the audits

| What the records establish | Evidence needed to answer the larger question |
|---|---|
| The same 1B checkpoint gave substantially less accurate arithmetic under a median word cap. A neutral instruction of similar length had little effect. At 32B the penalty depended strongly on how tight the cap was and which numeric scorer was used. | Identifying the causal role of checker-only reward requires matched training arms with adequate weight movement. Experiment 1b was designed for this comparison. |
| On the division panel, a change from “whole number” to “nearest whole number” produced different choices on identical items. A second feasibility question changed almost all of the selected nearest-only DOWN responses to gold-only on the two 32B models. | Generalization beyond the 18 authored families, and causal attribution to a particular RL reward, remain open. |
| Across several continual-learning arenas, verified weight updates produced behavior under memory withdrawal. Protection of old skills depended on which skills and prompts the training or rehearsal actually covered. | The full mission requires the same learner to transfer, retain, operate without its stores, handle unfamiliar inputs, and repay all learning costs across a registered lifetime. No recorded system demonstrated all five. |
| The E5 closure policy sharply reduced a grace-window measure of stale module use. The completed TriStore runs recovered some apparent factual losses by changing the retrieval prompt. | Learning a changed rule, improving the quality of subsequent actions, and preserving access across unseen presentations each require their own outcome measure. |

**Current status.** Experiment 1’s reduced design was cancelled. The 1b pilot was put on hold after the released-model baseline grids. Experiment 2 completed the archived A–D inference panels. The numbered Experiments checkout records the November 10 pause after E5, partway through E4. The adjacent TriStore prompt-transfer continuation has a saved scheduled endpoint. This synthesis uses existing records throughout.

**Ledger snapshot.** The companion file is the 953,452-byte working-tree version from `/home/isaac/Source/Experiments/docs/EXPERIMENT-LEDGER.md`. Its SHA-256 is `3d58bdfb07ec909f23c9aef6332ac7336bec6cd2c4299f4cfd8440bcde1ec0a6`. Source links in this report point to the corresponding local archives. When reading the email attachments on another machine, use the named repository, stage and file paths to locate the underlying data. [Original working ledger](/home/isaac/Source/Experiments/docs/EXPERIMENT-LEDGER.md) · [Identical companion copy](EXPERIMENT-LEDGER.md)
