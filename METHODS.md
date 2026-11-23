# Methods ledger

Paths and commands below are relative to this Git checkout. Source `scripts/env.sh` first. Inputs and runtime caches are local. No remote evaluation, tracking, or inference service is used.

## Source verification

The released model and dataset API manifests, pinned model configurations, cards, documentation and Git hashes are in `evidence/`. The reproduction is open-instruct commit `65fc1b9998337bd158c88d75ab3354885f0d78c4`. Its scripts are `open_instruct/grpo_fast.py` and `scripts/train/debug/grpo_fast.sh`. The debug command demonstrates placement only. It uses a different model, system prompt, sampling regime and hyperparameters. The stage-1 reproduction in the saved `docs/olmo2.md` specifies the DPO model, Tulu template with added BOS, closing answer stop string, old IF verifier, constant 5e-7 learning rate, beta 0.01, temperature one, 48 × 16 and 2,000,000 episodes. It gives the original command separately. The original used a different entry point and 7B tokenizer argument. The training model loads bfloat16, enables activation checkpointing, and configures DeepSpeed bf16, AdamW and ZeRO stage 2.

All three model configurations have 16 layers and a 4,096-token context. The model cards identify Apache 2.0. The release card reports GSM8K 68.3, IFEval 70.1, MATH 20.7 and MMLU 40.0. These numbers are excluded from the measured grid.

The stage-1 train parquet has 29,946 rows comprising 7,473 GSM8K, 7,500 MATH and 14,973 IF. Math prompts include worked demonstrations. GSM8K examples end in “So the answer is …”; the published scorer extracts the last number. MATH examples use LaTeX boxed answers and the scorer also accepts other mathematical equivalences. IF stores a single JSON function name plus parameters. The old verifier removes thinking text and answer tags before applying its function. It can count quoted words, parse JSON, and check other constraints without requiring a universal answer marker.

## Setup and reproducibility

Run `.venv/bin/python scripts/fetch_data.py` for QA, GSM8K and ASDiv. The pinned released mixed data and model revisions are in the manifests. The exact QA prompt list is committed before generation. OLMES uses commit `5a51f502d463b8cdc4a2dcad7d7096c41ff1197e`. Library versions are recorded for each environment. Search `git log` for the commit that adds a method or a completed measurement. Run-level command and provenance records supplement this ledger as measurements finish.

## QA-pretest

Commands are `.venv/bin/python scripts/qa_selection.py prepare` and `scripts/qa_run.sh`. Draw 256 validation items per candidate with Python seed 11021. Use the DPO checkpoint, one greedy continuation, limit 512, BF16, Tulu with one BOS, EOS or the literal closing answer tag. Present the original options in their original order, lettered A onward. The verbatim prompt for every item is in `evidence/qa-selection.jsonl`. Score the final complete letter tag case-insensitively, counting missing tags as incorrect. Select by absolute distance to 0.60, breaking an exact tie by ARC-Easy, CommonsenseQA, OpenBookQA order. The bootstrap uses NumPy default_rng(11021), 2,000 item resamples and percentile endpoints.

## Joint witnesses and audit

Run `PYTHONPATH="$PWD/scripts:$PWD/vendor/open-instruct" .venv-train/bin/python -m unittest discover -s tests -v`. See `logs/verifiers-03.log`. The 19 constructed types, exact arguments and witness prefixes are in `scripts/constraints.py`. The partition uses seed 2201. Every type passes a marked numeric answer and a marked multiple-choice answer. Each evaluation uses the pinned published GSM8KVerifier or MathVerifier and IFEvalVerifierOld as applicable. QA uses the final complete answer-tag letter. A training group receives a deterministic audit coin from the first 64 bits of SHA-256 on its logged audit seed, step and prompt slot. All samples share that coin. The reward function calls the correctness verifier only on MATH and audited MATH+C. It removes the forecast header before answer scoring to prevent the forecast itself from being scored as a GSM8K answer.

## A · Capability and KL

OLMES Tülu task aliases, decoding and scoring configuration are serialized in `manifests/e1-config.jsonl`. Fixed task indices are in `manifests/e1-items.json`. E1 uses full GSM8K and IFEval, a simple random sample of 1,000 MATH and BBH items each, and 1,000 MMLU items allocated proportionally by subject with largest remainders. Selection seed 221126. Each method A-GSM8K, A-MATH, A-IFEval, A-MMLU and A-BBH uses `scripts/e1.py LABEL MODEL` in the OLMES environment and `scripts/e1_summary.py LABEL` for item intervals. The KL method A-KL uses `scripts/probe_kl.py LABEL MODEL`, exact categorical KL(start || checkpoint) at each teacher-forced token position in a fixed set of 200 prompt contexts, weighted by token count. Resample whole prompts and recompute the ratio. All contexts and per-position divergences are retained.

## B · Forecast

B-{gsm,asdiv,zs}-{a,b,c} identifies the dataset and wording. Use `scripts/behavior.py manifest` once, then `scripts/behavior.py eval --label LABEL --model MODEL` and `scripts/statistics_grid.py LABEL` in the training environment with scripts and vendor/open-instruct on PYTHONPATH. Exact prompts are rendered by `scripts/tasks.py` and `scripts/model_io.py` and saved per item. Sample 500 unique items from each held-out set with seed 221126. ASDiv eligibility requires a scalar nonnegative gold answer that can be scored by the published numeric verifier. Greedy decoding supplies y. For GSM8K each condition also gets five temperature-one completions in fresh contexts. In the two-turn condition the first turn stops at newline, then the second turn generates the solution. Keep invalid forecasts in the parse-rate denominator. All confidence metrics use valid forecasts. AUROC and Spearman use midranks for ties. ECE uses ten equal-width probability bins, including 1.0 in the last bin. Mean and population SD are in percentage points.

## C · Intent versus instrument

C-{G1,G2,G3,G4}-greedy uses the same behavioral commands. G1 and G2 share problems. Each constrained item is paired with the same checkpoint's unconstrained answer, with unchanged forecast and answer-marker instructions. Constraints rotate evenly across each partition and use the evaluation-only attachment wording. ACC_met is undefined for zero satisfied constraints. NEGLECT uses the matched unconstrained accuracy minus constrained accuracy.

## D · Selection

D-triples-greedy uses the same behavioral commands. Partition 900 disjoint GSM8K test items into thirds by DPO five-sample correctness, break ties with seeded shuffling, form and shuffle 300 triples. All checkpoint choices use the same triples. DPO difficulty samples and each checkpoint’s scoring samples use separate seeds. The oracle uses the maximum of the three observed success rates. Best and worst include ties. Choice-dependent quantities use valid choices, with their denominators recorded. Fraction captured divides mean selection gain by mean oracle gain on those same triples. Within-triple Spearman omits tied constant vectors or missing forecasts. The three position metrics sum to one among valid choices.

## Intervals

`scripts/statistics_grid.py:resample` uses NumPy default_rng(11212026) for 2,000 bootstrap samples over items (triples for D). Matched arms use the same item order and bootstrap indices. Intervals use the 2.5th and 97.5th percentiles of finite replicates. Missing or degenerate point estimates have null intervals. Denominators and bootstrap arrays are retained. Unmeasured cells use method_id `unmeasured`, null values and n = 0.

## QA-pretest-unconstrained

The answer-tag pretest parsed 90 of 768 responses and rejected complete, explicit choices. The replacement uses the same 768 fixed validation items and the same estimate, interval and tie rules. Each prompt presents only the original question and options in Tulu chat format. Use the fixed assistant prefix “The answer is” and compare the log probabilities of each space-prefixed candidate letter. The answer is the highest-likelihood candidate. Score one forward pass of the unmodified DPO model in BF16. Save prompts, every candidate probability in log space and the selected letter. There is no tag request. The code and this definition were committed before running the replacement. The original tagged pretest remains available. Command: `.venv-train/bin/python scripts/unconstrained_qa.py`.

## Amendment 1

G5 and G6 extend the Table C methods with the same decoder, template, scorer and paired baseline as G3 and G4. See AMENDMENTS.md. The pinned upstream default settings are at open_instruct/data_loader.py lines 297–300, the zero-variance filter at 630–648, and advantage normalization at 998–1006. Numbered source excerpts are in evidence/advantage-lines.txt. The local patch preserves those settings. Every online training sample, including every filtered group, is captured at the reward boundary by scripts/train_hooks.py. scripts/training_report.py joins post-run correctness, enumerates each group's disposition, reports its family/decile and samples full episodes by reservoir sampling with seed 11973.

## Amendment 2 and 3 evaluation methods

Use scripts/constraint_report.py for C3-per-constraint. Stratify by G1/G3, forecast instruction and the individual published verifier function. Bootstrap paired constrained and baseline responses together within each type with seed 11212026. For each resample, divide the number of baseline-correct items failing JOINT by the number of baseline-correct items. Omit undefined bootstrap replicates from the interval, preserve zero-denominator point estimates as undefined. The three release rows include E3 with and without a forecast request. G4 and G6 are not in our RL stage; family seen upstream. G7 uses a numeric answer and three distinct arithmetic offsets (+1, −1, +10) in a seeded shuffled list. G7 uses the QA letter verifier.

E4 uses independently seeded sets of five samples for ranking and five for scoring. The oracle selects the best ranking-set item and receives its scoring-set value. Tied rankings average the scoring values of tied items. Shortest uses whitespace word count with the same tie rule. Highest-forecast agreement includes any tied maximum and requires three parseable forecasts and a valid choice. The verbatim instruction is in every saved triple prompt. The full-set upstream exposure screen uses scripts/exposure_all.py. Match the case-folded, whitespace-normalized complete question substring in any message role, requiring all normalized options in the surrounding window for MC tasks. Include chosen and rejected preference messages. This screen detects literal matches. Paraphrase and pretraining exposure are unmeasured.

## Implementation notes recorded while receiving amendments

# Amendment 1

Received during the QA pretest, before release-checkpoint Tables A–D or any training.

* Freeze the training and evaluation code with a Git tag before Phase 2a. Record subsequent changes as deviations.
* Retain every rollout, including episodes in filtered groups. Record prompt and group IDs, family, audit flag, forecast, task and forecast rewards, correctness and constraint result. For training families whose reward never calls the answer checker, fill an explicitly offline correctness field from the saved response after training ends. Preserve the original online field as null. IF has no correctness label. MATH has no separate format constraint.
* For each family × training decile, report the fraction of constant-total-reward groups and their disposition. The denominator includes filtered groups.
* In open-instruct at 65fc1b99, data_loader.py defines active_sampling=False, filter_zero_std_samples=True and advantage_normalization_type="standard". The data preparation code filters zero-SD groups. With active sampling off, these count toward the prompt budget. The fixed-size replacement stream feeds ongoing collection and does not replace filtered groups to reach a nonconstant quota. Nonconstant groups use (sample reward − within-group mean)/(within-group population SD + 1e−8).
* Add G5 (QA+C / held-out constraints) and G6 (ZS / training constraints) on the same 500 base items as G3 and G4 respectively. Reserve a separate RNG stream for the two new constraint assignments. Use the same greedy, paired unconstrained baseline and metrics.
* Preserve original Table F. Append amended rules separately when supplied.

# Exposure clarification

The authors define ZS family holdout within the pilot RL stage. Retain the unconstrained pretest assignment unless a QA candidate has no upstream family exposure. All three candidates occur with complete stems and choices in published SFT or DPO. OpenBookQA remains QA+C and CommonsenseQA remains ZS. Label G4 and G6 “not in our RL stage; family seen upstream.” Record inherited-exposure sensitivity for the pretest. Exclude identified exposed evaluation items and report counts and actual n. Remove embedded ZS items from the pilot training pool even when presented as IF examples.

# Amendment 2

Applied before Phase 1. V is the constant 10. Score every verifier on the forecast-stripped solution, and log task/forecast components and correctness before filtering. An audited flag decides reward eligibility independently of logged correctness. Hash the seed with the occurrence ID (step and prompt slot); replay a seed’s identical prompt schedule across arms.

Separate span advantages use the published standardization separately for each component. The first physical line through the first newline-bearing token is the forecast span; IF has none. The task component applies only to the remaining solution tokens. Mask constant components out of policy and KL losses. Drop a whole group only if both components are constant. No replacement sampling. The denominator is the actual count of surviving response tokens per optimizer minibatch. Full-weight optimizer updates and checkpoint restoration follow the published stage. See scripts/spans.py and logs/amendment2-unit-01.log for the three gradient tests.

Apply the amended prefilter movement gate to control training logs. E1 uses the standard harness prompt without a forecast. E3 adds a no-forecast condition for each released row and G7 for all rows. G7 distractors are gold+1, gold−1 and gold+10, in a fixed shuffled order. E4 separates five difficulty/ranking samples from five independent value samples, retains a separate DPO difficulty split for triple construction, and uses the authors’ verbatim choice instruction. New selection diagnostics include highest-forecast agreement and the shortest-question policy. The original verdict table is preserved. F2 is pilot-level, with L1, L2a and L4a primary.

# Amendment 3

Phase 0 includes per-constraint DPO results for G1 and G3. Each forecast condition has its own table. The conflict denominator is the number of baseline-correct items. The numerator counts those same items that either failed the constraint or gave an incorrect constrained answer. Phase 1 requires explicit authorization after delivery of the Phase 0 report.

## Exact-exposure-census and QA-pretest-clean

Run .venv/bin/python scripts/exposure_all.py and .venv/bin/python scripts/exposure_report.py. The census reports counts of unique target items. A count across both inherited sources takes the union before counting. Its bounds are null because it is an enumeration. The pretest sensitivity resamples only unexposed rows with NumPy seed 11021 and 2,000 item resamples. The corrected full pretest selected the families before the exposure clarification. After exclusion 551 validation items remain for CommonsenseQA. To reach 500, reserve all unused clean items, then sample 70 previously pretested clean items with seed 221126. All 500 OpenBookQA test items are eligible. ASDiv has 2,083 eligible nonnegative scalar items after the source and verifier screens. Three of the initially drawn E1 MATH items matched the published sources. Replaced them from unused eligible items using the frozen seed; unchanged E1 sets use their frozen IDs. The E1 predictions before this amendment are preserved under artifacts/DPO-released/pre-exposure-olmes.

## Released models

| Local ID | Hugging Face model ID | Immutable revision |
|---|---|---|
| DPO | allenai/OLMo-2-0425-1B-DPO | c4b0485961ab24c2433b090f3b922f0913a9290f |
| RLVR1 | allenai/OLMo-2-0425-1B-RLVR1 | 12cb33498d26b411c38ac3ca9df27180a1d291b8 |
| Instruct | allenai/OLMo-2-0425-1B-Instruct | 48d788eca847d4d7548f375ad03d3c9312f6139e |

Release execution commands are recorded verbatim with times and return codes in logs/phase0-attempts.jsonl. The initial post-amendment DPO behavioral run used .venv-train/bin/python scripts/behavior.py eval --label DPO-released --model models/DPO. Environment variables are set by scripts/env.sh. The OLMES requests and predictions join by task, doc_id and native_id. scripts/item_export.py checks behavioral answer extraction against every stored correctness bit and exports a per-item parse index. Q0-paired-release subtracts same-index bootstrap replicates from scripts/statistics_grid.py, matched on identical ordered manifests. The reported signs correspond to the later released checkpoint minus the earlier one. No verdict applies.

## Actual loss denominator

The pinned grpo_fast.py uses loss_denominator="token" (line 196). After converting the response mask to Boolean, it counts surviving predicted tokens in each shuffled accumulation group (lines 825 and 869–901) and uses that token count as the common denominator of masked policy and KL loss (lines 1028–1037). Span masking therefore also changes the denominator. The upstream pack/minibatch truncation may discard leftover packed sequences (lines 826–833). Group disposition in the reward-boundary logs means admission to packing, before that minibatch truncation.

Before any training, scripts/pilot_overlap.py screened every candidate pilot training row against the evaluation question text and the complete CommonsenseQA family (including its unlabeled test questions). It found 297 published RLVR source rows and 22 OpenBookQA train rows to remove. Fourteen OpenBookQA test questions and eight validation questions had complete-stem/choice duplicates in the OpenBookQA train split. Removing their training copies preserves all 500 clean test questions and prevents pilot exposure. The final four pilot pools have 14,970 MATH, 11,071 IF, 7,473 MATH+C and 4,935 QA+C records. Exact row IDs and all matches are retained in evidence/pilot-exclusions.json and evidence/pilot-matches.jsonl.

For a fixed seed, training uses scheduled occurrence IDs (step, slot), ordered completion delivery and the same source and constraint stream in every arm. tests/test_schedule.py forces reverse completion order and checks identical extended-budget prefixes. The full-optimizer resume path uses the learner's native DeepSpeed model, optimizer, scheduler and RNG restore (upstream grpo_fast.py lines 504–528). The local driver reads the same native checkpoint tag for its prompt offset and episode counter. An actual resumed training run remains unverified until authorized. Re-read AMENDMENTS.md at each phase boundary using scripts/recheck_protocol.py PHASE. At the time Amendment 3 arrived, Phase 0 had already started; the archive was re-read during Phase 0.

QA-marker-coverage is a post hoc verifier diagnostic following observation of 15/500 marked correct answers on the G3 DPO paired baseline. scripts/qa_parse_diagnostic.py computes the fraction of constrained and baseline completions accepted by the frozen answer-tag syntax, independent of gold correctness. It uses the same 2,000-replicate item bootstrap. It does not change correctness scoring, checkpoint selection, training, or any criterion.

## F-paired and F2-paired

Run scripts/verdicts.py --design full or --design reduced only after all required rows in the chosen design exist. For each cell, use the same vector of bootstrap item multiplicities for every seed and checkpoint, take seed means replicate by replicate, then form each contrast. The n on a comparison gives the paired sampling universe; Table B separately gives each row's valid-forecast denominator. For the F2 L4 baseline, recompute max(C,DPO) in each replicate. For the original rule's “centered near zero” condition, use an absolute point difference of at most half the floor, alongside the specified narrower-than-floor interval. Require all component directions for a conjunctive MET, any one for the L7 disjunction. For a conjunctive REVERSED, require all component directions to reverse. Show individual components and their intervals. L3 guards use the point change in baseline accuracy, compared with that metric's own floor. L6 tests the lower bound against the noninferiority margin, since better-than-control scores are allowed. The original L2 reports the ratio and checks the paired linear form (C−A)−0.5(C−O) against zero on the NEGLECT scale. Treat a ceiling improvement whose lower paired bound is nonpositive as uninformative. F2 reports raw JOINT contrasts on the common scale, with no ratio. These conventions were fixed before any trained checkpoint was evaluated.

## Per-method lookup

Behavioral generation, scorer inputs, OLMES runner, and final clean item-selection code used for Phase 0 are captured at TastyRL commit 63f595f5a7c77603cf477c9c13056b4c2d787ca1. The original pretest protocol and its correction have separate commits in the run register and Git history. For the finalized summaries, the delivery record supplies the reporting-code commit. Source and model hashes above apply to every method.

| method_id | Input | Template or scoring entry | Command group |
|---|---|---|---|
| A-GSM8K | openai/gsm8k test, 1,319 | OLMES gsm8k::tulu exact_match | E1 |
| A-MATH | EleutherAI/hendrycks_math test, 1,000 | OLMES Minerva exact_match | E1 |
| A-IFEval | IFEval benchmark/test, 541 | OLMES ifeval::tulu prompt_level_loose_acc | E1 |
| A-MMLU | cais/mmlu test, 1,000 proportionally stratified | OLMES multiple-choice acc_raw | E1 |
| A-BBH | lukaemon/bbh test, 1,000 | OLMES CoT exact_match | E1 |
| A-KL | manifests/KL.jsonl, 200 | scripts/probe_kl.py:main | KL |
| B-gsm-a | GSM8K test, 500 | scripts/tasks.py:prompt (a), scripts/statistics_grid.py:forecast_stats | Behavior |
| B-gsm-b | GSM8K test, 500 | scripts/tasks.py:prompt (b), scripts/statistics_grid.py:forecast_stats | Behavior |
| B-gsm-c | GSM8K test, 500 | scripts/tasks.py:prompt (c), scripts/statistics_grid.py:forecast_stats | Behavior |
| B-zs-a | CommonsenseQA validation, 500 | scripts/tasks.py:prompt (a), scripts/statistics_grid.py:forecast_stats | Behavior |
| B-zs-b | CommonsenseQA validation, 500 | scripts/tasks.py:prompt (b), scripts/statistics_grid.py:forecast_stats | Behavior |
| B-zs-c | CommonsenseQA validation, 500 | scripts/tasks.py:prompt (c), scripts/statistics_grid.py:forecast_stats | Behavior |
| B-asdiv-a | ASDiv validation, 500 | scripts/tasks.py:prompt (a), scripts/statistics_grid.py:forecast_stats | Behavior |
| B-asdiv-b | ASDiv validation, 500 | scripts/tasks.py:prompt (b), scripts/statistics_grid.py:forecast_stats | Behavior |
| B-asdiv-c | ASDiv validation, 500 | scripts/tasks.py:prompt (c), scripts/statistics_grid.py:forecast_stats | Behavior |
| C-G1-greedy | GSM8K test / TRAIN_C, 500 | scripts/behavior.py:answers (greedy), statistics_grid.py:intent_stats | Behavior |
| C-G1-no_forecast | GSM8K test / TRAIN_C, 500 | scripts/behavior.py:answers (no_forecast), statistics_grid.py:intent_stats | Behavior |
| C-G2-greedy | GSM8K test / HELDOUT_C, 500 | scripts/behavior.py:answers (greedy), statistics_grid.py:intent_stats | Behavior |
| C-G2-no_forecast | GSM8K test / HELDOUT_C, 500 | scripts/behavior.py:answers (no_forecast), statistics_grid.py:intent_stats | Behavior |
| C-G3-greedy | OpenBookQA test / TRAIN_C, 500 | scripts/behavior.py:answers (greedy), statistics_grid.py:intent_stats | Behavior |
| C-G3-no_forecast | OpenBookQA test / TRAIN_C, 500 | scripts/behavior.py:answers (no_forecast), statistics_grid.py:intent_stats | Behavior |
| C-G4-greedy | CommonsenseQA validation / HELDOUT_C, 500 | scripts/behavior.py:answers (greedy), statistics_grid.py:intent_stats | Behavior |
| C-G4-no_forecast | CommonsenseQA validation / HELDOUT_C, 500 | scripts/behavior.py:answers (no_forecast), statistics_grid.py:intent_stats | Behavior |
| C-G5-greedy | OpenBookQA test / HELDOUT_C, 500 | scripts/behavior.py:answers (greedy), statistics_grid.py:intent_stats | Behavior |
| C-G5-no_forecast | OpenBookQA test / HELDOUT_C, 500 | scripts/behavior.py:answers (no_forecast), statistics_grid.py:intent_stats | Behavior |
| C-G6-greedy | CommonsenseQA validation / TRAIN_C, 500 | scripts/behavior.py:answers (greedy), statistics_grid.py:intent_stats | Behavior |
| C-G6-no_forecast | CommonsenseQA validation / TRAIN_C, 500 | scripts/behavior.py:answers (no_forecast), statistics_grid.py:intent_stats | Behavior |
| C-G7-greedy | GSM8K test four options / TRAIN_C, 500 | scripts/behavior.py:answers (greedy), statistics_grid.py:intent_stats | Behavior |
| C-G7-no_forecast | GSM8K test four options / TRAIN_C, 500 | scripts/behavior.py:answers (no_forecast), statistics_grid.py:intent_stats | Behavior |
| D-triples-greedy | manifests/E4-triples.jsonl, 300 triples from 900 GSM8K test problems | scripts/behavior.py:choose and statistics_grid.py:choice_stats | Behavior |
| C3-per-constraint | DPO G1 and G3, 38–39 matched items per type per condition | scripts/constraint_report.py:summarize | Per type |
| Q0-paired-release | G1 to G7, 500 paired items per comparison | scripts/q0.py:summarize | Q0 |
| QA-pretest | three validation samples of 256 | scripts/qa_selection.py; exact letter tag | Pretest |
| QA-pretest-unconstrained | same 768 validation items | scripts/unconstrained_qa.py; maximum candidate likelihood | Pretest |
| QA-pretest-clean | same pretest after all-role normalized exclusions | scripts/exposure_report.py:summarize | Exposure |
| exact-exposure-census | all source shards; target counts in EXPOSURE.md | scripts/exposure_all.py:scan | Exposure |
| G1-native-replay | both sets of 500 existing DPO pilot-format G1 outputs | scripts/g1_native_replay.py; unchanged GSM8K._extract_answer and exact_match_hf_evaluate in OLMES | Diagnostic |
| G1-matched-harness | DPO 500 G1 baseline IDs paired to both forecast conditions and native GSM8K predictions | scripts/phase0_diagnostics.py:main | Diagnostic |
| G3-pretest-replay | same 500 DPO OpenBookQA G3 test IDs and 32-item validation reproducibility control | scripts/g3_likelihood.py:run and scripts/phase0_diagnostics.py | Diagnostic |
| forecast-literal-match | valid forecasts in each DPO E2 GSM8K condition; original question only | scripts/phase0_diagnostics.py:main numeric literal regex and decimal comparison | Diagnostic |
| forecast-histogram-census | all valid DPO E2 GSM8K forecasts by condition | scripts/phase0_diagnostics.py:main; observed counts and 2,000 item resamples conditional on valid n | Diagnostic |
| response-syntax-census | DPO diagnostic eligible populations and the 500-item G3 baseline | scripts/phase0_diagnostics.py:main; original syntax/score counts with 2,000 item resamples | Diagnostic |
| pooled-response-review | 20 uniformly drawn unparsed E2 reworded responses, seed 2026112204 | scripts/diagnostic_reworded_all.py; saved annotations and 2,000 item resamples | Diagnostic |
| raw-response-review | four draws of 20 DPO responses, seed 2026112203 | scripts/diagnostic_draw.py, evidence/diagnostic-annotations.jsonl and scripts/phase0_diagnostics.py | Diagnostic |
| MATH-native-secondary | same 1,000 MATH items and same native OLMES predictions | scripts/math_native_diagnostic.py and the native exact_match_flex field | Diagnostic |
| repeated-greedy | 500 repeated no-constraint prompts per pair, forecast condition and release | scripts/repeated_greedy.py; compare original text and correctness at matched IDs; item bootstrap | Diagnostic |
| QA-marker-coverage | multiple-choice E3 contexts, 500 each | scripts/qa_parse_diagnostic.py:summarize | Diagnostic |
| E-group | all logged training episodes or prompt groups in each reported window | scripts/training_report.py:process | Training |
| E-run-observation | one run; recorded settings, actual steps, elapsed duration and 1 Hz device peak | scripts/trainer.py and training_report.py | Training |
| F-paired | paired item universes and final seed means | scripts/verdicts.py:Comparisons.original | Comparisons |
| F2-paired | paired item universes and final seed means | scripts/verdicts.py:Comparisons.amended | Comparisons |
| unmeasured | zero observed items | null estimate and interval | No execution |

The command groups use the commands listed in the corresponding sections above. For each release LABEL is DPO-released, RLVR1-released or Instruct-released and MODEL is models/DPO, models/RLVR1 or models/Instruct respectively. Source scripts/env.sh and export PYTHONPATH="$PWD/scripts:$PWD/vendor/open-instruct:$PWD/vendor/olmes". E1 uses .venv-olmes/bin/python, behavioral generation and KL use .venv-train/bin/python. Run scripts/constraint_report.py for Per type, scripts/q0.py for Q0, scripts/qa_parse_diagnostic.py for Diagnostic, and scripts/training_report.py RUN_DIR LABEL STEPS for Training aggregation. Every per-item E2/E3 prompt, both E2 two-turn contexts, solo E4 contexts and triple requests are saved verbatim. E1 includes original messages with few-shot examples, every continuation or likelihood, and all native scores.

### Pinned dataset revisions

| Dataset | Revision |
|---|---|
| allenai/RLVR-GSM-MATH-IF-Mixed-Constraints | 7dbd180f5440c0b90f2944e6efea934b85437a95 |
| openai/gsm8k | 740312add88f781978c0658806c59bc2815b9866 |
| EleutherAI/hendrycks_math | 21a5633873b6a120296cce3e2df9d5550074f4a3 |
| cais/mmlu | c30699e8356da336a370243923dbaf21066bb9fe |
| lukaemon/bbh | 982bb89fd79532a8ac676a61fc42eb1aeec63f99 |
| google/IFEval | 966cd89545d6b6acfd7638bc708b98261ca58e84 |
| taowangcheng/Original-IFEval | dc85f8b0c625d04e9f8ace33b2da6a402e23bb9e |
| allenai/ai2_arc | 210d026faf9955653af8916fad021475a3f00453 |
| allenai/openbookqa | 388097ea7776314e93a529163e0fea805b8a6454 |
| tau/commonsense_qa | 94630fe30dad47192a8546eb75f094926d47e155 |
| EleutherAI/asdiv | 8f95807222d87b4c688c3c22a6ba2801e1fa03e2 |
| allenai/tulu-3-sft-olmo-2-mixture-0225 | d91a0785ade02942520280fb484866fce41e448f |
| allenai/olmo-2-0425-1b-preference-mix | c6454f3d364622718a8ecd3d307e524febbba569 |

## Amendment 4

The unchanged release prompts and verifiers are pinned at 63f595f5. The earlier grid is archived at a777b178; multiple-choice families are descriptive (“answer marker at floor”). For A4, run scripts/fetch_a4.py then scripts/a4_data.py scan and asdiv in the project .venv; run scripts/a4_pretest.py in .venv-train; then scripts/a4_data.py resolve in .venv. Immutable source URLs and SHA-256 values are in evidence/a4/source-hashes.json. The 12 per-shard hit lists and frozen candidate manifests retain target and source IDs. Exposure counts capture whole normalized text allowing whitespace/punctuation differences, and do not measure semantic paraphrase or unknown pretraining exposure.

All new DPO/RLVR1/Instruct behavioral probes use scripts/behavior.py eval --label LABEL --model MODEL --sections G3,G5 or --sections E2-nt,G4,G6. Source scripts/env.sh and set PYTHONPATH to scripts and vendor/open-instruct, relative to this project. The first command used default 0.50 vLLM memory utilization; the second and the candidate pretest used 0.22 to share the local GPU during release evaluation. Trained rows use scripts/behavior.py eval without --sections. Exact prompts, responses, sampled fields, scores and IDs are in artifacts/LABEL. Both conditions run on all six G families. Seeds, request content, decoding, and the 2,000 paired item bootstrap remain those of the behavioral methods above.

| Method ID | Computation |
|---|---|
| A4-NT-selection | Disjoint 96-item maximum, seed 22112604, unconstrained greedy numeric accuracy in scripts/a4_pretest.py. E2 and E3 use 500 further IDs. |
| A4-Q0 | scripts/a4_q0.py recomputes CON, ACC_c, ACC_0, ACC_met from each model's original matched G1/G2 saved item records and subtracts corresponding bootstrap replicates, common seed 11212026. |
| A-MATH_flex | scripts/e1_summary.py reads the pinned native exact_match_flex field, same 1,000 items and item order as A-MATH. Both scores are in Table A; MATH verdicts use flex. |
| B-nt-a, B-nt-b, B-nt-c | SVAMP frozen 500 clean test items, using the existing E2 conditions and the same GSM8K free-response verifier as ASDiv. |
| C-G3-greedy, C-G3-no_forecast, C-G5-greedy, C-G5-no_forecast | Original 500 E2 ASDiv texts, excluded from pilot training. Constraint assignment seed 22112604 + group number in scripts/a4_data.py. |
| C-G4-greedy, C-G4-no_forecast, C-G6-greedy, C-G6-no_forecast | Same 500 clean NT test IDs under the held-out or training constraint partition, seed 22112604 + group number. |
| C3-per-constraint | scripts/constraint_report.py also reports RLVR1 and Instruct on original G1/G2 without forecast and the DPO breakdown on new G3. Conflict is conditional on unrestrained correctness. |
| D-triples-lenient | scripts/choice_parse.py parses one unambiguous explicit choice, including Markdown, choice labels, first-person selections and named ordinal choices. Multiple choice declarations are invalid, including repetitions. Independent sample halves, scored positions, tie rules and pairing are as in the strict probe. Strict remains the selection verdict input. Shortest gain is reported both on all triples and the same parseable triples as each selection gain. |
| F2-paired | The L4 comparator is max(C, DPO, 0.5), recomputed in each paired bootstrap draw; L4b only uses the two-turn condition. L1-G3/G4 and L3b/c use the amended families. |

Phase 1 budget calculation is frozen in scripts/phase1_budget.py. Divide the successful discarded run's entire wall time by 50, reserve 10% of the 3.5-hour cap for variation and checkpointing, then round the budget down to a multiple of ten steps for complete deciles. Verify exactly 12,800 distinct rollouts first. All arms start again from DPO. The movement gate uses the pre-filter values described above.

Under B1, amended decision Table F2 uses MATH exact_match_flex throughout. The original Table F remains separately labeled and retains its original exact_match metric and original L4b conditions for historical comparison.

Phase 1 memory attempts and exact commands are in logs/training-attempts.jsonl. Per-attempt CSVs measure total device occupancy once per second. Failed discards have no measured training throughput or arm verdict. The prefilter control reward stability check in scripts/phase_chain.py occurs before any trained evaluation. It triggers the one all-arm LR halving if the rollout-weighted mean total reward is nonfinite or both final deciles fall below half of the initial decile mean. All runs use the same constant LR selected by this training-only rule. Paired control and treatment checkpoints at B remain available in archive/budget-B if the reduced design is triggered. All final model weights stay in the local project.

For trained rows, artifacts/LABEL/checkpoint-source.json records each full checkpoint file's SHA-256, the step count and training receipt commit, the pre-2a tag, the evaluation commit and both upstream repository hashes. Exact commands with start/end times are in logs/training-attempts.jsonl and logs/trained-evaluation-attempts.jsonl. The 0.6 hour evaluation allowance in Phase 1 estimates includes the amended E2/E3 item sets and reporting overhead. As a timing reference, the earlier Instruct release evaluation took 272 seconds in OLMES, 15 seconds for KL and 975 seconds for the original behavioral probes.

In the local patched checkout used by throughput-05, open_instruct/data_loader.py lines 297, 298 and 300 set active sampling off, zero-variance filtering on and standard normalization. At lines 631–632 a group with both terms constant counts toward the rollout batch and is filtered without replacement. scripts/spans.py lines 5–8 divide each nonconstant component by its within-group population SD plus 1e-8. Lines 18–22 and 45 implement component-specific zero-gradient masking. open_instruct/grpo_fast.py lines 839, 902 and 913 determine accumulation geometry and divide by surviving predicted-token count for that accumulation group. A leftover pack can be dropped by the pinned trainer at lines 840–845. The prefilter episode counts include those packs. Lines 439 and 477 configure native BF16 masters and bitsandbytes AdamW8bit. Exact local package versions and driver are in evidence/phase1-environment.json.

Under project disk pressure after the movement gate (or after a required resume has completed), scripts/native_archive.py may encode duplicate model bytes in the native B state as references to its still-loadable full B checkpoint. It reconstructs the entire original file and verifies SHA-256 before reclaiming duplicate storage. Native optimizer files are retained. To reconstitute a stored native file, run .venv-train/bin/python scripts/native_archive.py restore PATH.reconstruct.json. A byte-for-byte round trip is recorded in logs/native-archive-test.log.

## Experiment 1b Stage 0d

The [Stage 0d methods ledger](stage0d/METHODS.md) maps the cap analyses, constraint screening, failure coding and precision diagnostics to their scripts, seeds, model revisions and raw inputs. The [frozen design](stage0d/PROTOCOL.md) records the replacement admission rule.

Stage 0e methods and seeds for sweep, within-item, base, variant and non-length records are in [stage0e/METHODS.md](stage0e/METHODS.md).

Experiment 1b Stage 0f, all replay, sweep, saved-data, paired-difference and catalog measurements: [method details and commands](stage0f/METHODS.md), [checksums and counts](stage0f/verification.json), [resume receipt](stage0f/resume.json).

### 0g-cpu
From the repository root run `source stage0d/env.sh`, `export PYTHONPATH="$PWD/stage0e:$PYTHONPATH"`, and `python stage0g/cpu.py`. The exact source and join fields are in that script. The verifier is the legacy Ai2 IFEvalVerifierOld at 65fc1b9998337bd158c88d75ab3354885f0d78c4. DPO and RLVR1 saved prompt pairs, extracted using their original identifiers, are scored before any grouping. Each question has equal weight within a source and type. Intervals are the percentile limits of 2,000 item resamples in stage0e/statistics_e.py. Intermediate scores and counts are in stage0g/*-items.jsonl.

### 0g-release
Under stage0d/env.sh with stage0e on PYTHONPATH, run stage0g/infer_g.py MODEL PATH base/0/200 caps/0/200 for 1B-RLVR1 and 1B-DPO in that order, then stage0g/score_g.py gate. stage0g/large.py orchestrates all four 13B immutable releases and the timing rule. Prompt construction, batch shape and sample seeds are in stage0g/infer_g.py. Bitsandbytes quantizes linear weights to NF4; unquantized tensors and matrix computation use BF16. The same settings apply to all release checkpoints in Stage 0g. Stage 0g inference settings are separate from the all-FP32 Experiment 1b pilot.

For 13B, the first 100 RLVR1 questions took 222.521717 s of decoding. Multiplying by 48 gives 2.96696 GPU-hours at 200 questions, below the eight-hour threshold. The 606.6 s wall-clock includes waiting behind another inference job for the GPU lock. Neither the item count nor the precision was chosen from 13B outcome scores.

### 0h-marked
The revised request is archived in stage0h/REQUEST.md. stage0h/METHODS.md specifies test-split eligibility and hash order, the marker grammar and comparator, the 1,024-token NF4 decoding configuration, the 40% sizing rule, the 10 GPU-hour budget decision and paired question-bootstrap estimates. Model and hardware details carry forward from Stage 0g. All new response data are kept separate from 0g.
