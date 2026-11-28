# Experiment ledger, 2026-10-30 to 2026-11-06

One entry per experiment, oldest first. Each entry gives how the run was built and what came out. Interpretation is left out on purpose. To add a run, append an entry at the end of the list (before "Reviews and registered corrections") with the next number and the same seven fields.

Compiled 2026-11-06 at about 01:15 CST. Updated about 01:50 CST with the store command (entry 109) and the 2026-11-06 council corrections (C1-C7). Updated about 02:40 CST with the council round 3 corrections (C8-C10), the round-3 review rows and a plans pointer. Updated about 03:45 CST with entries 111-114, the council round 4 corrections (C11-C16) and the round-4 review rows. Updated about 05:20 CST with the outcome of entry 114, entries 115 (x1c) and 116 (x2_slots_smoke), the council round 5 corrections (C17-C25), the round-5 review rows, a program note and discrepancies 10-17. Updated about 14:30 CST with entries 117-123 (the seed-13 smokes, the stopped seed-7 run, the exact-mode validation and the a69 seed-7 run so far), the exp 18 Amendment 62-71 items (C26-C36), the two litcheck review rows, program notes and discrepancies 18-21. Updated about 14:50 CST with the seed-13 smoke values (labelled unscored and descriptive) in entries 117, 118 and 121, a parent-chain note in entry 123, exp 18 Amendment 72 (C37), the twelve council round 6 review rows, Amendment 73's errors and decisions (C38, C39), program notes and discrepancies 22-27. Updated about 15:55 CST with the end of entry 123, entries 124 (seed 11 a72, stopped early), 125 (x2-b4-s11) and 126 (x14-router-s7, running), exp 18 Amendments 74 and 75 (C40, C41) and discrepancies 28-29. Updated about 16:45 CST with the M0 re-score of entry 123 (exp 18 Amendment 76), the end and result of entry 126, entries 127 (x11-smoke), 128 (x11-dose-1e-4) and 129 (x11-dose-5e-4, running), exp 18 Amendments 76-79 (C42-C45), the four council round 7 review rows, program notes and discrepancies 30-33. Updated about 17:05 CST with the end of entry 129, the full sentinel curves of entries 128-129, exp 18 Amendment 80 (C46), the convening of council round 8, a program note and discrepancies 34-35. Updated about 17:25 CST with the negatives read of entries 128-129, the six council round 8 review rows with the numbers each recomputed and the errors each lists, exp 18 Amendment 81 (C47-C62), a program note and discrepancies 36-38; discrepancy 35 is marked corrected. Updated about 17:45 CST with entries 130 (x11-phase0), 131 (x11-phase0b, ended; outcome not entered) and 132 (x14b-router-s17, started), exp 18 Amendment 82 (C63-C67), the X11b-X11c litcheck review row, a program note and discrepancies 39-41; discrepancies 36-38 are marked corrected. It covers runs from 2026-10-30T00:00 to the end of X11 Phase 0, 2026-11-06T17:28:25-06:00 (entry 130). Phase 0b ended at 17:36:46 (exit 0; entry 131, outcome not entered). At the last read (17:38) X14b seed 17 was running (campaign START 17:37:05; entry 132). Updated about 17:50 CST with the outcome of entry 131, the end of entry 132 (stopped at its fidelity gate, 17:38:17) and exp 18 Amendment 83 (C68). At the last read (17:40) no run was in progress. Updated about 18:50 CST with exp 18 Amendments 84 and 85 (C69-C72), the correction of entry 132 (failed at fidelity; its END 0 is false), entries 133 (x11b-pilot, stopped at its teacher gate, 18:45:51) and 134 (the X14b seed-17 relaunch, started 18:45:59), a program note, and discrepancies 39-41 marked corrected. At the last read (18:46) entry 134 was running. Updated about 20:20 CST with entry 134's outcome (ended exit 0 at 20:01:40; index-ordered and tie-strict verdicts; seed 19 skipped and held), entry 135 (the X11b relaunch under Amendment 86, started 20:01:50) and Amendment 86 (C73). At the last read (20:18) entry 135 was running (a1 training). Updated about 21:20 CST with entry 135's outcome (done 21:09:28; a3 ended at its gate; a4 and c4 skipped), exp 18 Amendment 87 (C74), entry 136 (X11c kv-consol, started 21:12:13), the location of entry 134's `tiestrict.py`, and discrepancies 42-43 (open). At the last read (21:15) entry 136 was running (floor read). Updated about 21:55 CST with exp 18 Amendment 88 (C75: corrections 42-56, council 9's diagnosis and the replanned program, each checked against the raw files where they name one), the six council round 9 review rows and the round's evidence with file hashes (`Council9.lean` compiled: standard axioms only), the R0-X14c-X16a-M1 litcheck row, an Amendment 88 program note, entry 136's stages to the lora-lures consolidation, a pointer to correction 53 in entry 135, discrepancies 42-43 marked corrected and new discrepancies 57-58 (44-56 are skipped, since Amendment 88 numbers its corrections 42-56). At the last read (21:54) entry 136 was running (lora-lures-consolidate).

## Conventions

- **Times** are local Central time: CDT (-05:00) until 2026-11-01 02:00, CST (-06:00) after that. Start, end and exit come from the campaign `markers.log` unless the entry says otherwise. "OK", "END 0", "DONE", "ENDED", "FAILED" and "STOPPED" are the marker words as written. An OK marker records no numeric exit code.
- **Paths:**
  - `SB1/` = `/home/isaac/sleep-bank-runs/sb1-20261029/`
  - `V3/` = `/home/isaac/sleep-bank-runs/v3-20261103/`
  - `REPO/` = `/home/isaac/Source/Experiments/`
  - "exp 17" = `REPO/experiments/17-architecture-v3/README.md`; "exp 18" = `REPO/experiments/18-unified-memory/README.md`.
- **Attribution:** "README author" means predictions the README labels "Mine". Predictions from reviews or literature checks are attributed as the README quotes them.
- **Reads in the memory probes** (exp 18, `REPO/scripts/v4/probe_value.py`, `probe_plastic.py`). Each read is a hit rate.
  - trained: the trained question.
  - para: a held-out paraphrase.
  - infer: an inference question.
  - use: gold present in a reply of at least 5 words.
  - true / false: the reply to a true or false statement starts with that word.
  - true2 / false2: reworded true and false statements.
  - leak: the gold appears on another event's question.
  - unrelated: the 10 CONTROL questions answered right.
  - false memory: a stored word appears in the reply about an unmet entity or unseen event.
  - d = true + false - 1; reworded d = true2 + false2 - 1.
- **Events:** invented events come from `make_events(60, seed)`, with default seed 260971. Kinds cycle path / reason / owner / assay.
- **Raw check:** each outcome block states what was compared against raw files. From 2026-11-05 onward every entry was checked. Older entries were checked only where the entry says so.
- **Status values:**
  - valid
  - void
  - superseded
  - crashed
  - stopped early
  - running (only the run still in progress at compile time)

  Each status is followed by its reason and, where one exists, the correcting entry or amendment.
- **Early stops:** a run stopped early under the early-stop rule (preliminary results reported while running; stopped once a clear result emerges) gets Status "stopped early". Its Outcome records:
  - the time and step at which it stopped;
  - the preliminary numbers at that point, with their sample size;
  - the stopping criterion and the reason given.

  Entries 109, 116, 120 and 124 are the runs stopped under that rule (exp 18 Amendments 45, 46, 61, 69 and 74). Entries 116 and 120 stopped on their specs' stop rules. Entry 124 was stopped by the lead, by exact PID. Single arms stopped under a spec's stop rule while the run went on are recorded in the run's entry: entry 117 (an efficacy interim), entry 123 (copy-k1 and match-k1), entry 126 (x2-orth and x2-free, X14's per-arm rule) and entry 127 (lora-lures, pkm-smf and ce-lora, the smoke's futility rule). Runs killed by hand or interrupted keep the status crashed, void or superseded, with the reason as recorded.

## Entries

### 1. SB1 Gate 3, lifetime FT with the stacked bank (stages g3b, g3c; pooled read)

- **ID and time:** 1. Run names `SB-g3b`, `SB-g3c` (`SB1/markers.log`).
  - g3b: 2026-10-29T23:45:39-05:00 to 2026-10-30T01:23:38-05:00, OK.
  - g3c: 01:23:38 to 02:58:57, OK. `SB-PIPELINE-DONE` at 02:58:57.
  - `gate3-pool.json` was written at 09:41:24.
  - Stage g3a (world 260972) ran 2026-10-29 22:14:46 to 23:45:39, before this ledger's period; it is listed only because the pooled read uses it.
- **Registered in:** `REPO/docs/registries/cl-reset/SLEEP-BANK-1.md` (amendments 1-2).
- **Construction:**
  - Worlds 260972, 260973 and 260974, with arm bank_stacked (8 experts stacked).
  - Probe: 120 held-out instances (5 late families × 8 × 3 worlds). D = attempts saved against the frozen model, as a slope per written family.
  - Control: naive ICL, one verified record per written family in context, at most 1,200 tokens.
  - LoRA hyperparameters and commands: not recorded in the results file.
- **Registered predictions:** SLEEP-BANK-1 registration: the Gate 3 FT slope interval includes 0.
- **Outcome** (`SLEEP-BANK-1-RESULTS.md`; raw `gate3-pool.json`):

  | Contrast | Slope | 95% CI | Mean D | Instances |
  |---|---|---|---|---|
  | vs base | -0.0154 | [-0.0328, +0.0014] | -0.085 | 120 |
  | vs naive ICL | -0.0982 | [-0.1244, -0.0731] | -0.665 | 120 |

  - Label: FT-FLAT.
  - From the results file only (not checked against raw):
    - Retention for pipe: 1.00 falling to .17 / .39 / .53 with stack size.
    - guard_v1: -.55 [-.67, -.43], -.50 [-.63, -.34] and -.45 [-.58, -.29] across the three worlds.
    - round and dedup just-after ≤ .22.
  - Prediction (slope CI includes 0): met.
  - Raw check: `gate3-pool.json` matches the results file.
- **Status:** valid as run.
  - The results file records a process deviation: the pipeline ran its default arm (bank_stacked) instead of the Gate 2 winner named by the registration.
  - A slow-arm Gate 3 was queued as entry 3 and then cancelled.
- **Artifacts:**
  - `SB1/g3-w260972/`, `SB1/g3-w260973/`, `SB1/g3-w260974/`
  - `SB1/g3b.out`, `SB1/g3c.out`, `SB1/gate3-pool.json`, `SB1/markers.log`

### 2. SB1 bench-finals (Gate 0 battery on g2-slow, g2-stacked4, g3-w260972)

- **ID and time:** 2. Run name `bench-finals` (`SB1/bench-finals.log`).
  - Start: log created 2026-10-30T09:41:07-05:00.
  - g2-slow: `DONE rc=0`. g2-stacked4: `DONE rc=0`.
  - g3-w260972: `rc=143`, after `PAUSED 2026-10-30T12:42:43-05:00 by user request`.
- **Registered in:** not recorded. The run is the script `SB1/bench-finals.sh`; no registration text for it was located.
- **Construction:**
  - Command: `scripts/sleep_bank/bench.py --adapter A --out O --samples 4 --modes fast --resume`, then `--modes think --think-subset 100 --samples 2 --resume`, then `bench_compare.py SB1/bench-base O`.
  - Reads: Qwen3-8B-FP8 on vLLM, max LoRA rank 64.
  - Adapters:
    - `w260971/slow/4-chain1__pick/onpolicy-r1/adapter`
    - `w260971/stacked/4`
    - `g3-w260972/stacked/8`
  - Damage rule: the whole paired interval below -.03.
- **Registered predictions:** none registered.
- **Outcome** (raw: `compare.json`, and `compare-partial.json` for g3). Mean paired difference against base; brackets are 95% CIs.

  | Cell | g2-slow | g2-stacked4 | g3-w260972 (partial) |
  |---|---|---|---|
  | MBPP fast | **-.115 [-.148, -.081] damage** | **-.150 [-.185, -.115] damage** | **-.203 [-.241, -.163] damage** |
  | CRUXEval-O fast | -.034 | -.036 | -.024 [-.043, -.005] |
  | GSM8K fast | -.003 | -.005 | **-.390 [-.405, -.375] damage** |
  | MMLU fast | +.006 | -.004 | +.004 [-.005, +.014] |
  | guard_v1 fast | -.099 | **-.292 [-.427, -.151] damage** | **-.578 [-.703, -.458] damage** |
  | MBPP think | -.060 | -.070 | not read |
  | CRUXEval-O think | -.010 | -.025 | not read |
  | GSM8K think | .000 | .000 | not read |
  | MMLU think | .000 | -.015 | not read |
  | guard_v1 think | -.052 | -.062 | **-.562 [-.677, -.448] damage** |

  - Raw check: compare files opened while compiling.
- **Status:**
  - g2-slow and g2-stacked4: valid.
  - g3-w260972: valid for the six cells read; its remaining think cells were never read. The run was paused by hand at 12:42:43 ("by user request"), not stopped under the early-stop rule.
- **Artifacts:**
  - `SB1/bench-finals.sh`, `SB1/bench-finals.log`
  - `SB1/bench-g2-slow/compare.json`, `SB1/bench-g2-stacked4/compare.json`, `SB1/bench-g3-w260972/compare-partial.json`

### 3. SB1 slow-arm Gate 3 (sb1-20261029-slow), cancelled before start

- **ID and time:** 3. `sb1-20261029-slow`.
  - Queued 2026-10-30T09:42:44-05:00 to run after bench-finals.
  - `CANCELLED 2026-10-30T10:10:07-05:00: slow-arm Gate 3 auto-start removed at the user's request`.
  - Never started.
- **Registered in:** `SLEEP-BANK-1-RESULTS.md`, "Process deviation" paragraph (queued as a follow-up).
- **Construction:** `ROOT=…/sb1-20261029-slow STAGES="g3a g3b g3c" GATE3_ARM=slow scripts/sleep_bank/pipeline.sh` (`run-after-bench.sh`).
- **Registered predictions:** none registered.
- **Outcome:** none; the run did not start.
- **Status:** void. Cancelled before start at the user's request; nothing ran.
- **Artifacts:** `/home/isaac/sleep-bank-runs/sb1-20261029-slow/pipeline.log`, `run-after-bench.sh`, and empty world folders.

### 4. SB2 pre-run GPU validation (val-20261101)

- **ID and time:** 4. `val-20261101`.
  - Start: about 2026-11-01T01:55 CDT.
  - Last step P1c at 02:37:03-06:00.
  - Exit: `VAL-FAILED 2026-11-01T02:37:03-06:00`.
- **Registered in:** `REPO/docs/registries/cl-reset/SLEEP-BANK-2.md`, amendment 1 ("Execution settings"), which cites this run.
- **Construction:** `val-20261101/validate.sh`.
  - Trainer checks V0 to V5 (`scripts/sleep_bank/train/bench_step.py --steps 40 --rows 128 --generic-anchor-lambda 1.0`) on these option sets:
    - reference cache
    - batched prior probes
    - fused backward
    - forward batch 2
    - all 36 layers
  - Pipeline byte check P1a/P1b: the same T1 reads run with default settings and with `--memo-adapter-hash --stream-verify`. P1c compares the read files byte by byte.
- **Registered predictions:** none registered. The criteria are the script's checks; the objective-curve gap criterion is 1e-3 per amendment 1.
- **Outcome** (raw `validate.log`):

  | Check | Speedup | Objective gap | LoRA-B delta median |
  |---|---|---|---|
  | V1c (reference cache vs base) | 1.118 | 0 | not recorded |
  | V3c (fused backward) | 1.048 | .164 | .20 |
  | V4c (forward batch 2) | .988 | .0997 | not recorded |
  | V5c (all 36, fb2) | 1.40 | 4.06 | .937 |

  - P1c: same for t1-base-fast, t1-base-think and t1-slow-fast; DIFF for t1-slow-think. The run stopped with VAL-FAILED.
  - Amendment 1 adopts the reference cache and batched prior probes. It rejects fused backward, forward batch 2 and `--stream-verify`.
  - Amendment 1 also cites values not checked here: V5 objective mean 1.56 vs 1.72, and slow-think pass/fail differing on 5/48 items.
- **Status:** valid as a validation. Exit VAL-FAILED, at the stream-verify byte check.
- **Artifacts:** `/home/isaac/sleep-bank-runs/val-20261101/validate.log`, `validate.sh`, `t1-default/`, `t1-exact/`.

### 5. SB2 T1, stored but not latently composable

- **ID and time:** 5. `SB2-t1`: 2026-11-01T02:37:58-06:00 to 03:53:26, OK (`/home/isaac/sleep-bank-runs/sb2-20261030/markers.log`). Launched by hand after the validation stopped.
- **Registered in:** `SLEEP-BANK-2.md`, T1.
- **Construction:**
  - Arms: the frozen model, and the SLEEP-BANK-1 slow adapter.
  - World 260971: 8 depth-2 composites plus atomic fresh reads, 24 items × 2 samples, thinking off and on (cap 8,192).
  - Rule STORED-LATENT-FAILURE: slow-minus-base on pooled thinking composites has lower bound > 0, and slow thinking-minus-fast has lower bound > 0.
- **Registered predictions:** registration: the rule holds, with slow thinking composites ≥ .25.
- **Outcome** (`SLEEP-BANK-2-RESULTS.md`):
  - Slow adapter atomic fast: 1.00 on all four conventions.
  - Atomic think: errcode 1.00, idfmt .583, ticks .562, pick .500.
  - Composites pooled: fast .055 [.036, .082], think .005 [.001, .019].
  - Frozen model: 0 everywhere.
  - Rule does not fire. Prediction: not met.
  - Raw check: not performed (older than 24 h).
- **Status:** valid.
- **Artifacts:** `/home/isaac/sleep-bank-runs/sb2-20261030/t1/`, `t1.out`.

### 6. SB2 T2, placement

- **ID and time:** 6. `SB2-t2`: 2026-11-01T03:53:26-06:00 to 06:09:30, OK.
- **Registered in:** `SLEEP-BANK-2.md`, T2.
- **Construction:**
  - One joint write of 503 verified teacher rows: CE+KL, 2 epochs, then one on-policy KL round on 512 prompts, with generic anchor λ 1.
  - LoRA on layers 28-35 (late), 12-23 (mid) or 0-35 (all).
  - Rule PLACEMENT-HELPS per placement in {mid, all}: the composite difference against late has lower bound > 0, with guard lower bound > -.10.
- **Registered predictions:** registration: small or null in non-thinking mode; positive in thinking mode.
- **Outcome:**

  | Placement | Composites fast | Guard vs base |
  |---|---|---|
  | late | .036 [.022, .060] | +.021 [-.021, +.073] |
  | mid | .026 | +.021 [-.042, +.104] |
  | all | .010 | -.031 [-.125, +.062] |

  - Contrasts: mid − late -.010 [-.034, +.013]; all − late -.026 [-.049, -.008].
  - Thinking about 0 at every placement; atomic fast 1.00 everywhere.
  - PLACEMENT-HELPS does not fire.
  - Predictions: non-thinking small or null, met; positive in thinking, not met.
  - Raw check: not performed.
- **Status:** valid.
- **Artifacts:** `/home/isaac/sleep-bank-runs/sb2-20261030/t2/`, `t2.out`.

### 7. SB2 T3, coverage

- **ID and time:** 7. `SB2-t3`: 2026-11-01T06:09:30-06:00 to 14:50:39, OK. `SB2-PIPELINE-DONE` at 14:50:39.
- **Registered in:** `SLEEP-BANK-2.md`, T3.
- **Construction:**
  - Teacher supply: 10,823 coverage train tasks attempted, 8,462 verified.
  - Learner corpus: 8,462 verified rows + 503 original rows = 8,965. Oracle corpus: generator reference code for every train task + 503 = 11,326.
  - Each corpus: 1 epoch plus one on-policy round, at late and at all placements.
  - Rule COVERAGE-HELPS: learner beats the T2 original-data arm at the same placement on held-out composites (lower bound > 0), with guard lower bound > -.10.
- **Registered predictions:** registration: COVERAGE-HELPS in thinking mode; non-thinking composite gain small but > 0 at `all`; oracle ≥ learner.
- **Outcome:**

  | Arm | Composites fast | Composites think | Guard vs base |
  |---|---|---|---|
  | learner late | .216 | .042 | +.042 [-.042, +.125] |
  | learner all | .383 | .000 | -.292 [-.406, -.177] |
  | oracle late | .096 | .023 | -.031 [-.135, +.083] |
  | oracle all | .013 | .003 | -.292 [-.427, -.146] |

  - Learner − T2: late fast +.180 [+.133, +.232] (cluster [+.057, +.302]); late think +.042 [+.021, +.065]; all fast +.372 [+.310, +.435].
  - Oracle − learner: late -.120 [-.177, -.065]; all -.370 [-.432, -.307].
  - Verdicts: COVERAGE-HELPS (late) fires; COVERAGE-HELPS (all) does not fire, because guard fails the -.10 floor.
  - Predictions:
    - COVERAGE-HELPS in thinking mode: not met (it fired on fast mode at late).
    - Gain at `all` > 0 in fast mode: met on composites.
    - Oracle ≥ learner: not met.
  - Raw check: not performed.
- **Status:** valid. The results file notes that T3 had about 9× T2's optimizer steps.
- **Artifacts:** `/home/isaac/sleep-bank-runs/sb2-20261030/t3/` (`t3-result.json`), `t3.out`.

### 8. SB3 bsb2, Gate 0 battery on t2-late and t3-learner-all

- **ID and time:** 8. `SB3-bsb2`: 2026-11-01T14:51:48-06:00 to 17:03:48, OK (`/home/isaac/sleep-bank-runs/sb3-20261101/markers.log`).
- **Registered in:** SLEEP-BANK-2 (registered battery on the best T2 and T3 adapters), run as an SLEEP-BANK-3 stage.
- **Construction:**
  - Paired against the SB1 base bench.
  - Fast: 4 samples on the full sets. Think: 100-item subset × 2 samples, cap 8,192.
  - Damage = whole paired interval below -.03.
- **Registered predictions:** none registered.
- **Outcome:**
  - t2-late: no damage in any cell (lowest MBPP think -.020).
  - t3-learner-all: damage in every cell, for example MBPP fast -.204 [-.245, -.163], guard_v1 fast -.219, guard_v1 think -.875.
  - Think closure rates for t3-learner-all: guard 4%, MBPP 7%, GSM8K 38%, MMLU 59%.
  - Raw check: not performed.
- **Status:** valid.
- **Artifacts:** `/home/isaac/sleep-bank-runs/sb3-20261101/bench-t2-late/compare.json`, `bench-t3-learner-all/compare.json`, `bsb2.out`.

### 9. SB3 S0, first launch (crashed)

- **ID and time:** 9. `SB3-s0`: 2026-11-01T17:03:48-06:00 to 17:04:27, FAILED.
- **Registered in:** `REPO/experiments/15-sleep-bank-3/README.md`, S0.
- **Construction:** as entry 10.
- **Registered predictions:** see entry 10.
- **Outcome:** no result. The README summary records the cause as duplicate request ids across cue conditions, fixed in b4943702.
- **Status:** crashed; superseded by entry 10.
- **Artifacts:** `/home/isaac/sleep-bank-runs/sb3-20261101.log`.

### 10. SB3 S0, diagnostics on existing adapters

- **ID and time:** 10. `SB3-s0`: 2026-11-01T17:06:34-06:00 to 17:18:27, OK.
- **Registered in:** exp 15 README, S0 (with Amendment 1, 14:58).
- **Construction:**
  - Arms: base, t2-late, t2-all, t3-learner-late and t3-learner-all.
  - Fast reads: 8 depth-2 + 8 depth-3 composites + 4 atomic, 24 items × 2 samples, under orig, swap and held-out wording.
  - Command: `run_keyed.py s0`.
- **Registered predictions:** registration: t3-learner-all swap − orig ≥ +.30 on idfmt composites; T2 adapters gain less.
- **Outcome:**

  | Adapter | Composites orig | swap − orig | held-out − orig | Atomic held-out − orig |
  |---|---|---|---|---|
  | base | .000 | 0 | 0 | 0 |
  | t2-late | .023 | -.003 [-.010, +.004] | -.021 [-.034, -.009] | -.109 [-.172, -.052] |
  | t2-all | .003 | +.003 | +.001 | -.099 [-.161, -.047] |
  | t3-learner-late | .202 | -.051 [-.079, -.022] | -.021 | -.010 |
  | t3-learner-all | .301 | -.016 | -.047 [-.083, -.016] | .000 |

  - swap − orig on idfmt composites: t3-learner-late -.065 [-.102, -.029]; t3-learner-all -.065 [-.107, -.026].
  - CUE-BOUND fires for no adapter. Prediction: not met.
  - Raw check: not performed.
- **Status:** valid.
- **Artifacts:** `/home/isaac/sleep-bank-runs/sb3-20261101/s0/s0-result.json`, `s0.out`.

### 11. SB3 n0, neuron readout at the prompt suffix

- **ID and time:** 11. `SB3-n0`: 2026-11-01T17:18:27-06:00 to 17:19:09, OK.
- **Registered in:** exp 15 README, S0 (neuron readout).
- **Construction:** `scripts/sleep_bank/neuron_readout.py` at positions `final` and `last16`.
- **Registered predictions:** none registered.
- **Outcome:**
  - Retention about 1.0 in every non-thinking condition for every adapter.
  - t3-learner-all top write neurons: 280 of 512 in layer 0.
  - Raw check: not performed.
- **Status:** void as a measurement. The README records that both positions fall on the byte-identical prompt suffix (an instrument artifact). Superseded by entry 16 (n1).
- **Artifacts:** `/home/isaac/sleep-bank-runs/sb3-20261101/s0/neurons/`, `n0.out`.

### 12. SB3 S1, cue diversity

- **ID and time:** 12. `SB3-s1`: 2026-11-01T17:19:09-06:00 to 21:19:39, OK.
- **Registered in:** exp 15 README, S1; Amendment 1 moved writes to layers 28-35.
- **Construction:**
  - Late-8 LoRA writes of 4,740 rows each: 1 epoch CE+KL + 1 on-policy round.
  - Arms: FIXED and DIVERSE (r0-r2) and DOSE (r0).
  - Composites pooled: 8 depth-2 + 8 depth-3, fast, 24 items × 2 samples.
- **Registered predictions:**
  - Registration: DIVERSE ≥ .45 on held-out-alias composites; FIXED about .15-.25; DIVERSE − FIXED ≥ +.20; DOSE ≤ .08.
  - Amendment 1 update: FIXED about .20; DIVERSE − FIXED ≥ +.15.
  - README author's forecast before S1: |DIVERSE − FIXED| ≤ .05.
- **Outcome:**

  | Arm | Orig composites | Held-out composites | guard vs base |
  |---|---|---|---|
  | FIXED r0 / r1 / r2 | .129 / .061 / .062 | .074 / .056 / .056 | +.042 / +.010 / +.010 |
  | DIVERSE r0 / r1 / r2 | .057 / .051 / .023 | .056 / .042 / .025 | +.021 / .000 / +.010 |
  | DOSE r0 | .012 | .000 | +.010 |

  - DIVERSE − FIXED on held-out composites: -.021 [-.035, -.008], clusters [-.063, +.007]; every seed negative.
  - FIXED − DOSE (r0) on held-out: +.074 [+.055, +.095].
  - KEYED: does not fire.
  - Predictions:
    - DIVERSE ≥ .45: not met.
    - FIXED .15-.25 or about .20: not met (.056-.074 held-out).
    - DIVERSE − FIXED ≥ +.15 / +.20: not met.
    - DOSE ≤ .08: met.
    - Forecast |Δ| ≤ .05: met.
  - Raw check: not performed.
- **Status:** valid.
- **Artifacts:** `/home/isaac/sleep-bank-runs/sb3-20261101/s1/s1-result.json`, `s1.out`.

### 13. SB3 S2, the reasoning channel

- **ID and time:** 13. `SB3-s2`: 2026-11-01T21:19:39-06:00 to 22:56:57, OK.
- **Registered in:** exp 15 README, S2.
- **Construction:**
  - Parent: FIXED r0.
  - THINK round: student samples with thinking on (cap 2,048), KL on every assistant token. FAST round: the same with non-thinking samples.
  - One seed.
- **Registered predictions:** registration: THINK − FAST ≥ +.15 on thinking-mode composites; fast-mode composites within -.05.
- **Outcome:**

  | Arm | Rows (steps) | Think composites orig / held-out | Fast composites orig / held-out | guard |
  |---|---|---|---|---|
  | parent | — | .099 / .021 | .129 / .074 | +.042 |
  | THINK | 82 (60) | .062 / .026 | .108 / .051 | +.021 |
  | FAST | 512 (256) | .031 / .010 | .103 / .057 | -.031 |

  - THINK − FAST on thinking composites: +.023, clusters [0, +.052].
  - **Original value:** the driver reported THINK-CARRIES, from a cluster lower bound of 8.7e-19.
  - **Correction (README):** an exact 0 does not meet "> 0", so the verdict is NOT-CARRIED (fixed in 82d403e1).
  - THINK − parent, atomic think: -.229 [-.365, -.094].
  - 430 of 512 thinking samples never closed and were dropped.
  - Prediction ≥ +.15: not met.
  - Raw check: not performed.
- **Status:**
  - The driver's THINK-CARRIES verdict is superseded by the README correction to NOT-CARRIED.
  - The README classifies the THINK arm as ARTIFACT-SUSPECT, because of the 82/512 rows dose gap.
- **Artifacts:** `/home/isaac/sleep-bank-runs/sb3-20261101/s2/s2-result.json`, `s2.out`.

### 14. SB3 bsb3, Gate 0 battery on S2 parent and THINK

- **ID and time:** 14. `SB3-bsb3`: 2026-11-01T22:56:57-06:00 to 23:55:50, OK. `SB3-PIPELINE-DONE`.
- **Registered in:** exp 15 README, "Controls" (full Gate 0 battery on each stage winner).
- **Construction:** as entry 8.
- **Registered predictions:** none registered.
- **Outcome:**
  - No damage on either adapter.
  - THINK: MBPP fast -.025 [-.046, -.004]; MMLU think -.030 [-.065, .000].
  - Parent: guard fast +.073.
  - Raw check: not performed.
- **Status:** valid.
- **Artifacts:** `/home/isaac/sleep-bank-runs/sb3-20261101/bench-s2-parent/compare.json`, `bench-s2-think/compare.json`, `bsb3.out`.

### 15. SB3 C0, in-context ceiling

- **ID and time:** 15. `SB3-c0`: 2026-11-01T23:55:58-06:00 to 2026-11-02T00:12:50, OK.
- **Registered in:** exp 15 README, added after S0 as a descriptive control ("not a rule").
- **Construction:**
  - Frozen model with the learner's verified evidence for every late convention in context.
  - Same items and paired seeds as S0/S1.
  - Command: `scripts/sleep_bank/run_ceiling.py c0`.
- **Registered predictions:** none registered.
- **Outcome:**
  - Fast orig: composites .104 (d2 .068, d3 .141); idfmt-containing .021; atomic 1.00.
  - Fast held-out: .116.
  - Think orig (d2): .250.
  - Adapter − ceiling (fast, orig): t3-learner-late +.098 [-.007, +.207]; t3-learner-all +.197 [+.039, +.383].
  - Raw check: not performed.
- **Status:** valid.
- **Artifacts:** `/home/isaac/sleep-bank-runs/sb3-20261101/c0/c0-result.json`, `c0.out`.

### 16. SB3 n1, neuron readout at convention-phrase tokens

- **ID and time:** 16. `SB3-n1`: 2026-11-02T00:12:50-06:00 to 00:14:29, OK. `SB3-POST-DONE`.
- **Registered in:** exp 15 README (re-instrumented readout, after n0).
- **Construction:** retention measured at position `cue`, the mean over the convention phrase's tokens, for 8 adapters.
- **Registered predictions:** none registered.
- **Outcome:**
  - Composite orig retention: DOSE .72, t2-late .81, FIXED .88, S2 FAST/THINK .90/.92, t3-learner-late .93, DIVERSE .97, t3-learner-all 1.11.
  - Spearman ρ about .69 against composite pass rate.
  - Raw check: not performed.
- **Status:** valid; supersedes entry 11.
- **Artifacts:** `/home/isaac/sleep-bank-runs/sb3-20261101/s0/neurons-cue/summary.md`, `n1.out`.

### 17. SB4 instrument pilot 1

- **ID and time:** 17. `pilot`: about 2026-11-02 11:57 to 12:08 CST (end = `pilot.out` modification 12:08:53). No marker file.
- **Registered in:** `REPO/experiments/16-sleep-bank-4/README.md`, "Instrument check" (template rule: censoring below 50%).
- **Construction:**
  - Frozen model only; no adapter read.
  - Ladder probe with hidden arithmetic and several-parameter forms, four schemas.
- **Registered predictions:** none registered beyond the censoring rule.
- **Outcome:** fast pass 0 at every n on all four schemas; censoring 1.00. Rule not met. Raw check: not performed.
- **Status:** valid as a pilot; design rejected (README).
- **Artifacts:** `/home/isaac/sleep-bank-runs/sb4-20261102/pilot/` (`pilot-result.json`), `pilot.out`.

### 18. SB4 instrument pilot 2

- **ID and time:** 18. `pilot2`: about 2026-11-02 12:10 to 12:18:16 CST. No marker file.
- **Registered in:** as entry 17.
- **Construction:** rounder parameters.
- **Registered predictions:** none registered beyond the censoring rule.
- **Outcome:**
  - Codes went from 0 to .31 between n = 0 and n = 16.
  - Censoring: codes .69, lists .90, scores .54, words .65. Rule not met.
  - Raw check: not performed.
- **Status:** valid as a pilot.
- **Artifacts:** `/home/isaac/sleep-bank-runs/sb4-20261102/pilot2/`, `pilot2.out`.

### 19. SB4 instrument pilot 3

- **ID and time:** 19. `pilot3`: about 2026-11-02 17:10 to 17:16:32 CST. No marker file.
- **Registered in:** as entry 17.
- **Construction:** narrowed settings, 12 families per schema, 8 items.
- **Registered predictions:** none registered beyond the censoring rule.
- **Outcome:**
  - Censoring: codes .81, scores .60, words .56. Rule not met.
  - Codes .18 at every n from 1 to 16; scores .25 → .35; words .27 → .22.
  - Thinking-mode supply at 8 examples: .85-.96.
  - Raw check: not performed.
- **Status:** valid as a pilot. The README states the probe was not ready. No SB4 write was run.
- **Artifacts:** `/home/isaac/sleep-bank-runs/sb4-20261102/pilot3/`, `pilot3.out`.

### 20. T0b FLIP (fast reads; think reads interrupted)

- **ID and time:** 20. `t0b` (not in `markers.log`).
  - Start: `V3/t0b.out` created 2026-11-03T01:36:03-06:00.
  - The output ends at 02:13:43 with "STEP read fixed-r0 none think". How the process ended is not recorded.
- **Registered in:** exp 17, "T0b FLIP"; Amendment 1 (02:10) added T0b2, which was never run.
- **Construction:**
  - Adapters, all late-8 on world 260971:
    - base
    - t2-late (503 rows)
    - s1-fixed-r0, r1, r2 (4,740 rows)
    - t3-learner-late (8,965 rows)
  - Flip: errcode, ticks and pick take their post-drift values; idfmt takes another offset.
  - Contexts: none, old-rule card, new-rule card.
  - Items: atomic and depth-2 composites.
    - Fast: 24 items × 2 samples on all adapters.
    - Think: base, fixed-r0 and t3-learner-late, 12 items × 1 sample.
  - Rule OVERRIDE: adapter + new card, graded new, within .10 of base + new card on atomic items. Cluster CI lower bound > -.10, fixed seeds pooled, fast.
- **Registered predictions:** registration (exp 17):
  - Atomic override holds in think mode and mostly in fast mode.
  - Override weakens with dose.
  - Composites are limited by the card ceiling.
- **Outcome:**
  - From CAMPAIGN.md 02:45: with the card, stale answers .5%; the adapter's pass on rules it knows is 1.0 alone and .75 with the card.
  - Computed while compiling from `t0b-result.json`; not stated in any README:
    - OVERRIDE contrast (fixed + new card minus base + new card, atomic, graded new, fast): -.104 [-.502, +.161].
    - Perseveration .005.
  - Adapter think reads: not run.
  - Predictions:
    - Override in fast mode, by the registered rule: not met on the computed contrast (lower bound -.502).
    - Override in think mode: not tested.
    - Dose and composites: not recorded.
- **Status:** valid for the fast reads and the base think reads. The adapter think reads were never reached. The remaining T0b, T0b2 and T0a reads were dropped by exp 17 Amendment 12 (14:47).
- **Artifacts:** `V3/t0b/` (`t0b-result.json`, `t0b-config.json`, `reads/`), `V3/t0b.out`.

### 21. t1-ops, T1 frozen price table on Private Ops world 7101

- **ID and time:** 21. `t1-ops`.
  - START markers at 02:13:57, 02:23:01, 02:37:25 and 02:42:53 on 2026-11-03, with no end markers. The reason for these restarts is not recorded.
  - Final START 04:23:57; OK 06:28:40.
- **Registered in:** exp 17 "T1", with Amendments 2 (think cap and subsets), 3, 4, 6 (retrieval arms added) and 7.
- **Construction:**
  - Qwen3-8B-FP8 on vLLM, world 7101.
  - Arms: no-think; think (cap 2,048 per turn, subsets); k = 1, 2, 4, 8 verified examples; card arms; and, from Amendment 6, retrieval of the k nearest of the 144 gold episodes (k = 1, 2, 4, with card, and in think).
  - Fast arms: 2 samples.
- **Registered predictions:** literature check's expectation, as quoted: Private Ops no-card near zero, card high.
- **Outcome** (exp 17 Amendments 3, 4, 7; CAMPAIGN 02:45, 04:50):
  - No-card fast 0/144; no-card think 0/72.
  - Card + fast 0/144.
  - Card + think 29/72, at 46k tokens per win (35% of turns hit the cap).
  - Retrieval k = 4: .736 fast, 5.05 failed actions per episode.
  - Retrieval k = 2 + card: .82.
  - Predictions: no-card near zero, met. Card high, not met in fast mode (0/144).
  - Raw check: not performed.
- **Status:** valid. Exp 18 Amendment 1 (M1) records that base + retrieval scores on Private Ops before 2026-11-04 17:03 used the old `> cmd` rendering and are understated.
- **Artifacts:** `V3/t1/ops/`, `V3/t1-ops.out`.

### 22. P1, write pilot with CE+KL

- **ID and time:** 22. `p1`: START 2026-11-03T02:55:08-06:00. End not recorded; the next stage, p1b, started at 03:36:31.
- **Registered in:** exp 17 "P1".
- **Construction:**
  - Late-8 LoRA written from a card-holding teacher.
  - Per-turn rows from the scripted solver; doses 2, 8 and 32 episodes per family; world 7101; one on-policy round; CE+KL.
  - Reads: 18 families × 8 fresh instances, fast without card, fast with card, base controls.
- **Registered predictions:** registration:
  - Dose 32 passes ≥ .5 of the card's pass.
  - Rule: below .25 of card + fast means the campaign's dose cannot carry the arena.
- **Outcome** (Amendment 5; CAMPAIGN 03:45):
  - Dose 8: failed actions 12.0 per episode offline, 16.3 after the on-policy round; both pass 0/144.
  - Dose 32: .049.
  - Dose 2: not recorded.
  - Card + fast passed 0/144 (entry 21), so the registered ratio is undefined. The README records no verdict.
  - Raw check: not performed.
- **Status:** valid.
- **Artifacts:** `V3/p1/`, `V3/p1.out`.

### 23. P1b, CE only on verified actions

- **ID and time:** 23. `p1b`: 2026-11-03T03:36:31-06:00 to 03:56:59, DONE.
- **Registered in:** exp 17 Amendment 5 (03:30).
- **Construction:** CE only on verified actions, with no KL and no on-policy round, at doses 8 and 32.
- **Registered predictions:** none numeric. The Amendment 5 decision: if CE-only clearly beats CE+KL, LZ writes use CE on verified actions.
- **Outcome** (Amendments 6, 7):
  - Dose 8: .535 fast pass on fresh instances, 571 tokens per win.
  - Dose 32: .792, with .45 failed actions per episode.
  - Raw check: not performed.
- **Status:** valid.
- **Artifacts:** `V3/p1/`, `V3/p1b.out`.

### 24. bench-ce-d32, Gate 0 battery on the CE dose-32 adapter

- **ID and time:** 24. `bench-ce-d32`: 2026-11-03T03:56:59-06:00 to 04:23:57, OK.
- **Registered in:** exp 17 Amendment 6 ("also owed: full battery on the CE-only adapters").
- **Construction:** Gate 0 battery, 10 cells (fast and think), damage margin -.03.
- **Registered predictions:** none registered.
- **Outcome:** clean in all 10 cells (CAMPAIGN 04:50). Raw check: not performed.
- **Status:** valid.
- **Artifacts:** `V3/bench/ce-d32/`, `V3/bench-ce-d32.out`.

### 25. P4, retrieval against weights at matched evidence (world 7101)

- **ID and time:** 25. `p4`: 2026-11-03T06:28:41-06:00 to 06:43:48, OK.
- **Registered in:** exp 17 Amendment 7 (04:27).
- **Construction:**
  - World 7101, 32 gold episodes per family.
  - Arms:
    - base + retrieval k = 2, 4, 8
    - the CE dose-32 adapter + retrieval
    - a hybrid adapter trained on rows with and without 2 retrieved examples, read alone and with retrieval k = 4
  - Cost per verified success at λ = 0, 1, 5 s.
- **Registered predictions:** registration:
  - Retrieval from 32 episodes passes ≥ .8.
  - Hybrid + retrieval is the best arm.
  - Weights-only keeps the fewest failed actions.
- **Outcome** (Amendment 9; CAMPAIGN 07:00):

  | Arm | Pass | Failed actions per episode | Tokens per win |
  |---|---|---|---|
  | base + retrieval k = 8 | .819 | 4.48 | 232 |
  | CE adapter + retrieval | .562 | not recorded | not recorded |
  | hybrid alone | .819 | .18 | not recorded |
  | hybrid + retrieval k = 4 | .965 | .04 | 102 |

  - Predictions:
    - ≥ .8: met.
    - Hybrid + retrieval best: met.
    - Weights-only fewest failed actions: not met (.18 against .04).
  - Raw check: not performed.
- **Status:** valid; one world, oracle supply. The exp 18 Amendment 1 rendering note applies to the base + retrieval arms.
- **Artifacts:** `V3/p4/w7101/`, `V3/p4.out`.

### 26. FT (E-C), samples to criterion across worlds

- **ID and time:** 26. `ft`: 2026-11-03T06:43:48-06:00 to 08:35:27, OK.
- **Registered in:** exp 17 "E-C".
- **Construction:** `scripts/v3/run_ft.py`.
  - Priors: fresh; unrelated (the FIXED conventions adapter); K = 1, 2, 4 earlier worlds on one adapter (dose 8 each).
  - Targets: 3 fresh worlds, doses 1, 2, 4, 8, on 14 families.
  - Reads: 18 families × 4 fresh instances, fast without card, 8 turns.
  - Gold rows.
- **Registered predictions:**
  - Bar: K = 4 needs ≥ 20% fewer samples to criterion than fresh.
  - Registration prediction: priors help low doses, and the gain shrinks by dose 8.
- **Outcome** (CAMPAIGN 09:10):
  - Samples to criterion: fresh 11.05, K4 7.79, which is +30% [18, 41].
  - Unrelated prior: +11% [-2, 22].
  - Bar: the point estimate meets it, but the interval includes values below 20%. The README records no verdict.
  - Shrinkage by dose 8: not recorded.
  - Raw check: not performed.
- **Status:** valid; oracle (gold) rows.
- **Artifacts:** `V3/ft/` (`ft-result.json`), `V3/ft.out`.

### 27. t1-lab, T1 price table on LAB OS, first launch (crashed)

- **ID and time:** 27. `t1-lab`: 2026-11-03T08:35:27-06:00 to 09:27:44, FAILED.
- **Registered in:** exp 17 "T1" and Amendment 2.
- **Construction:**
  - LifelongAgentBench OS (bubblewrap + fakeroot), stable 50/50 split, 229 test tasks.
  - Arms: fast, think, ex1/2/4/8 (newest own verified examples), self-cards and an external card.
- **Registered predictions:** literature check, as quoted: frozen OS .44-.52; best text arm .50-.60.
- **Outcome:**
  - Crashed at `ex8`: one prompt exceeded the 12,288-token context, and vLLM rejected the batch (Amendment 10).
  - Reads finished before the crash (CAMPAIGN 09:10, 09:54): test fast .415, think .357, ex1 .559, ex2 .555, ex4 .581.
  - Predictions: frozen .44-.52, not met (.415). Best text .50-.60, met by ex1 and ex2 (.559, .555); ex4 at .581 is also within the range.
  - Raw check: not performed.
- **Status:** crashed; the remaining arms resumed in entry 34.
  - Amendment 10 adds the overflow guard.
  - Amendment 11 records that the `ex` arms showed think-mode sessions with the reasoning left in: mean 10,526 characters, against 3,741 for fast.
- **Artifacts:** `V3/t1/lab/`, `V3/t1-lab.out`.

### 28. P3, own verified episodes against ground-truth rows on LAB OS

- **ID and time:** 28. `p3`: 2026-11-03T09:27:44-06:00 to 12:23:45, OK.
- **Registered in:** not recorded. Exp 17 has no P3 registration section; the result is in Amendment 11.
- **Construction:**
  - LAB OS test set, 229 tasks, 2 samples per arm (base fast: 1 sample).
  - Arms:
    - ground-truth adapter, e1 and e3
    - ground-truth hybrid e1, alone and with 4 retrieved
    - own-verified-episode adapter, e1 and e3
    - base + 2 or 4 retrieved ground-truth sessions
    - base + newest own examples
- **Registered predictions:** none registered.
- **Outcome** (Amendment 11):

  | Arm | Pass (two samples) |
  |---|---|
  | base fast | .415 (one sample) |
  | ground truth e1 / e3 | .297, .323 / .310, .306 |
  | ground-truth hybrid e1 alone | .279, .275 |
  | ground-truth hybrid e1 + 4 retrieved | .406, .371 |
  | own e1 / e3 | .524, .507 / .520, .528 |
  | base + 4 retrieved ground-truth sessions | .550, .555 |
  | base + ex1 / ex4 | .559 / .581 |

  - Own e1 minus base: +.109 [+.052, +.166] and +.092 [+.035, +.148].
  - Own e1 minus ex4: -.057 [-.114, 0].
  - 98.7% of ground-truth-adapter episodes are one script then finish, against 18% for base.
  - Raw check: not performed.
- **Status:** valid. Amendment 11 records two faults, and P3b (entry 35) reruns with thinking stripped:
  - Own rows kept reasoning in the history of think sessions.
  - 2 turns had an unclosed think block.
- **Artifacts:** `V3/p3/`, `V3/p3.out`.

### 29. bench-hybrid, Gate 0 battery on the w7101 hybrid adapter

- **ID and time:** 29. `bench-hybrid`: 2026-11-03T12:23:46-06:00 to 12:51:23, OK.
- **Registered in:** not recorded. It was queued in CAMPAIGN 07:00 (queue 6); Amendment 9 notes "battery not yet read".
- **Construction:** Gate 0 battery, 10 cells, margin -.03.
- **Registered predictions:** none registered.
- **Outcome:** clean in all 10 cells. Lowest means: guard think -.021 (48 items), crux fast -.010 (CAMPAIGN 12:52). Raw check: not performed.
- **Status:** valid.
- **Artifacts:** `V3/bench/hybrid/`, `V3/bench-hybrid.out`.

### 30. P5, regime change against the hybrid

- **ID and time:** 30. `p5`: 2026-11-03T12:51:23-06:00 to 13:05:11, OK.
- **Registered in:** exp 17 "P5 regime change vs the hybrid".
- **Construction:** `scripts/v3/run_p5.py`.
  - Three rule pairs mutated on world 7101.
  - Hybrid and base read with no context, with stale retrieval, and with j = 1, 2, 4 new-regime episodes per family in the 4 slots.
- **Registered predictions:** registration:
  - Hybrid with no context commits stale writes, harmful above base.
  - New episodes override quickly on rules visible in the examples.
  - The hybrid follows evidence at least as well as base by j = 2.
- **Outcome** (CAMPAIGN 13:22):
  - All 4 slots new, hybrid against base for the three rule pairs: .806 vs .139, .879 vs .712, .542 vs .104.
  - 1 or 2 new among stale: hybrid 0 to .25, base 0 to .106.
  - Stale weights alone: 0 to .042, harmful .18 per episode on money/date.
  - Base with stale retrieval: .136.
  - Predictions: the README records no verdict. The base no-context harmful rate is not recorded.
  - Raw check: not performed.
- **Status:** valid. The exp 18 Amendment 1 rendering note applies to the retrieval arms.
- **Artifacts:** `V3/p5/`, `V3/p5.out`.

### 31. P4 on world 7102

- **ID and time:** 31. `p4-w7102`: 2026-11-03T13:05:11-06:00 to 13:20:18, OK.
- **Registered in:** P4 design (exp 17 Amendment 7); queued in CAMPAIGN 07:00.
- **Construction:** as entry 25, on world 7102.
- **Registered predictions:** as entry 25.
- **Outcome:** not in any README; read from `V3/p4-w7102.out` while compiling.
  - base + retrieval k = 2 / 4 / 8: .597 / .674 / .722.
  - hybrid alone .757; + retrieval k = 2 .903; + retrieval k = 4 .938.
  - Hybrid write: 3,776 rows, 571 s.
  - Predictions: retrieval ≥ .8, not met (.722). Hybrid + retrieval best, met. Failed actions: not recorded.
- **Status:** valid. The exp 18 Amendment 1 rendering note applies.
- **Artifacts:** `V3/p4/w7102/`, `V3/p4-w7102.out`.

### 32. P4 on world 7103 at dose 8

- **ID and time:** 32. `p4-w7103-d8`: 2026-11-03T13:20:18-06:00 to 13:30:58, OK.
- **Registered in:** as entry 31.
- **Construction:** as entry 25, on world 7103 at dose 8.
- **Registered predictions:** as entry 25.
- **Outcome** (CAMPAIGN 13:55):
  - hybrid + retrieval k = 4: .903, .09 failed actions.
  - base + retrieval k = 8: .479, 8.0 failed actions.
  - Write: 192 s.
  - Raw check: not performed.
- **Status:** valid. The exp 18 Amendment 1 rendering note applies.
- **Artifacts:** `V3/p4d8/w7103/`, `V3/p4-w7103-d8.out`.

### 33. P4 on Desk world 8101

- **ID and time:** 33. `p4-desk`: 2026-11-03T13:30:58-06:00 to 13:55:10, OK.
- **Registered in:** as entry 31.
- **Construction:** as entry 25, on the Desk arena, world 8101, dose 32.
- **Registered predictions:** as entry 25.
- **Outcome** (CAMPAIGN 13:55):
  - base + retrieval k = 2 / 4 / 8: .149 / .232 / .208, harmful about .5 per episode.
  - hybrid alone .488 (harmful .393); + retrieval k = 2 .500; + retrieval k = 4 .423 (harmful .435).
  - elective_goodwill 0; days_to_payable .12.
  - Raw check: not performed.
- **Status:** valid.
- **Artifacts:** `V3/p4desk/w8101/`, `V3/p4-desk.out`.

### 34. t1-lab-external, remaining T1 LAB arms

- **ID and time:** 34. `t1-lab-external`: 2026-11-03T13:55:10-06:00 to 15:59:40, ENDED. The exit code is not recorded. At 14:47 the queue's parent shell was killed by PID, with this child left running (CAMPAIGN).
- **Registered in:** exp 17 "T1".
- **Construction:**
  - Arms resumed from entry 27: ex8, sample 1, self-cards, and an external card.
  - The external card was written from train-split failures only (exp 17 T1, "Singh's setup").
- **Registered predictions:** as entry 27.
- **Outcome** (CAMPAIGN 18:52):
  - Self-cards: .424, .563, .493.
  - External card + fast: about .548.
  - ex8: not recorded.
  - Raw check: not performed.
- **Status:** valid.
- **Artifacts:** `V3/t1/lab/`, `V3/t1-lab-external.out`.

### 35. P3b, thinking stripped; adapters with and without nearest own episodes

- **ID and time:** 35. `p3b`: 2026-11-03T15:59:40-06:00 to 18:27:13, OK.
- **Registered in:** exp 17 Amendment 11 (12:25).
- **Construction:** `scripts/v3/run_p3b.py`.
  - Thinking stripped everywhere; 150 of 152 own wins kept.
  - Arms, 2 samples each:
    - base
    - a clean adapter
    - a hybrid adapter
    - each read alone and with k = 1, 4 nearest own episodes
    - the Private Ops hybrid adapter on these tasks
- **Registered predictions:** README author (Amendment 11):
  - Clean about equal to own-e1 (.50-.53).
  - Base + near 4 at .55-.60.
  - Hybrid + near 4 minus base + near 4 between 0 and +.05.
  - Unrelated Ops adapter costs under .05 against base.
- **Outcome** (CAMPAIGN 18:52):
  - hybrid + near 4 minus base + near 4: -.009 [-.048, +.031].
  - hybrid + near 1: +.007 [-.028, +.044].
  - clean + near 4: -.013 [-.046, +.020].
  - Ops adapter on OS: .393, .424, against base .410.
  - Base + near 4: about .596.
  - Predictions:
    - Clean alone: not recorded.
    - Base + near 4 .55-.60: met.
    - Hybrid − base between 0 and +.05: not met (point -.009).
    - Ops adapter cost under .05: met.
  - Registered decision recorded: adapters are gated to recurring private content; unfamiliar tasks read base + retrieval.
  - The full battery on own-e1 (registered) is not recorded as run.
  - Raw check: not performed.
- **Status:** valid.
- **Artifacts:** `V3/p3b/`, `V3/p3b.out`.

### 36. math-pilot (TECH-HARD throughput pilot)

- **ID and time:** 36. `math-pilot`: 2026-11-03T18:27:13-06:00 to 18:57:32, OK.
- **Registered in:** exp 17 Amendment 12 ("a pilot times throughput first").
- **Construction:** `scripts/v3/run_math.py`, on a screen of DeepMath problems with the base model.
- **Registered predictions:** none registered.
- **Outcome** (Amendment 14):
  - About 6,850 tokens per rollout, at about 1,400 tok/s (about 750 rollouts per hour).
  - A 40-row write took 815 s.
  - Base wins 68 of 128 on the screen.
  - Raw check: not performed.
- **Status:** valid. The sizes were cut by Amendment 14 before the main read.
- **Artifacts:** `V3/math/`, `V3/math-pilot.out`.

### 37. LZ Lifetime Zero, world 7201, card arm

- **ID and time:** 37. `lz-w7201-card`: 2026-11-03T18:57:32-06:00 to 19:33:47, OK.
- **Registered in:** exp 17 "LZ" (03:44), with Amendments 8 and 9.
- **Construction:** `scripts/v3/run_lz.py`.
  - World 7201, 200 episodes in 25-episode blocks, 8 sleeps, 14 recurring families.
  - Silent mutations after blocks 3 and 6; one context clear after block 4.
  - Card arm: the full text system, which never writes.
- **Registered predictions:** registration (with Amendment 8): the card arm never drops below about .4 pass; its cost falls far below 40k tokens per win once the ledger fills.
- **Outcome** (Amendment 15):
  - Card only: .305, by block .24 .48 .56 .08 .52 .40 .08 .08.
  - Predictions: never below about .4, not met. Cost: not recorded.
  - Raw check: not performed.
- **Status:** valid. The exp 18 Amendment 1 rendering note applies to its retrieval stage.
- **Artifacts:** `V3/lz/w7201-o0-card/`, `V3/lz/lz-summary.json`, `V3/lz-w7201-card.out`.

### 38. LZ Lifetime Zero, world 7201, gated arm

- **ID and time:** 38. `lz-w7201-gated`: 2026-11-03T19:33:47-06:00 to 20:22:04, OK.
- **Registered in:** as entry 37.
- **Construction:**
  - As entry 37, with the gated write arm: count ≥ 5, a family crossing pays for its history.
  - Writes: CE on verified actions, with generic anchor λ 1, think anchor λ 2, late-8, one epoch.
- **Registered predictions:** registration:
  - Write arms reach > .5 memory-withheld by sleep 4.
  - They cross the card arm's cumulative cost by mid-lifetime.
- **Outcome** (Amendment 15):
  - Gated .285, by block .32 .52 .68 .12 .16 .28 .08 .12.
  - Memory-withheld 0-.056.
  - 57 wins; 316 rows written.
  - Predictions: > .5 memory-withheld, not met. Cost crossing: not recorded.
  - Raw check: not performed.
- **Status:** valid. The exp 18 Amendment 1 rendering note applies.
- **Artifacts:** `V3/lz/w7201-o0-gated/`, `V3/lz-w7201-gated.out`.

### 39. check-none, unadapted-read integrity check

- **ID and time:** 39. `check-none`: about 2026-11-03T20:24:25-06:00 (file creation) to 20:38:59 (last write). math-main was paused for it at 20:24:03.
- **Registered in:** not recorded (diagnostic, reported in exp 17 Amendment 15).
- **Construction:**
  - An unadapted read after an adapter was used.
  - The suspect block replayed on gated and card seeds.
- **Registered predictions:** none registered.
- **Outcome:**
  - Identical first replies on 25/25 tasks.
  - Block replay: 6/25 on gated seeds and 8/25 on card seeds, against 2 and 11 in the runs.
  - Raw check: not performed.
- **Status:** valid.
- **Artifacts:** `V3/check-none.out`.

### 40. LZ-long, world 7201, gated arm (600 episodes)

- **ID and time:** 40. `lzlong-w7201-gated`: 2026-11-03T20:40:27-06:00 to 22:45:52, OK.
- **Registered in:** exp 17 Amendment 15 (20:39).
- **Construction:** `run_lz.py --episodes 600 --mutate-at 16 --clear-at 8`, root `lzlong`.
  - Same policy and stream prefix as entry 38.
  - 400 episodes in one regime, then one silent change, then 200 more.
- **Registered predictions:** registration (Amendment 15):
  - Blocks 12-15 gated pass ≥ .75.
  - Fast stage solves over half by block 15.
  - Memory-withheld ≥ .5 by block 15.
  - Recovery within 4 blocks after the change, not to the earlier level.
  - Card ≤ .65 is tested in entry 47.
- **Outcome** (Amendment 16):
  - Blocks 12-15: .83. Fast: .77.
  - Memory-withheld .167 by block 15, .069 at the end.
  - The change at episode 400 hit 8 of 18 families.
  - The pooled monitor fired at 482 and 498; after that, blocks scored 7, 13, 19, 21, 23 of 25.
  - Offline per-family replay: first firing 22 episodes after the change, against 82.
  - Predictions:
    - ≥ .75: met.
    - Fast over half: met.
    - Memory-withheld ≥ .5: not met.
    - Recovery: the README records no verdict.
  - Raw check: not performed.
- **Status:** valid.
  - Exp 17 Amendment 22 records that in this lifetime 398 of 816 failed retrieval-stage turns were the model copying `> cmd` (190 of 239 episodes).
  - The exp 18 Amendment 1 rendering note applies.
- **Artifacts:** `V3/lzlong/w7201-o0-gated/`, `V3/lzlong/lz-summary.json`, `V3/lzlong-w7201-gated.out`.

### 41. math-main, TECH-HARD primary reads

- **ID and time:** 41. `math-main`.
  - START 2026-11-03T20:22:05-06:00; PAUSED 20:24:03 (for entry 39).
  - START 22:45:52; ENDED 2026-11-04T07:56:12. The exit code is not recorded.
- **Registered in:** exp 17 Amendment 12, with sizes from Amendment 14 (19:23), the grader fix in Amendment 16 (23:23), and Amendment 17 (06:52, before the test reads).
- **Construction:** `scripts/v3/run_math.py`.
  - Test: AIME 2022-2026, 148 problems, 8,192 cap, Mean@2.
  - Validation: 100 AIME 2000-2021 problems × 1.
  - Practice: DeepMath; screen 400 × 2; rounds of 100 problems × 4 rollouts, at most 100 rows per write.
  - LoRA rank 8, layers 12-23, CE one pass, two rounds.
  - Arms:
    - A: base
    - C: hard wins, plain prompt
    - D: forced technique
    - E: bandit in round 2
- **Registered predictions:** registration (Amendment 12):
  - C ≥ B by 0 to +3 points.
  - D over C by +1 to +4.
  - E over D by 0 to +2.
  - No arm above base by more than 5 points.
- **Outcome** (Amendments 17, 18):
  - Validation: base .31, c1 .28, d1 .32, c2 .33, d2 .30, e2 .28. C keeps c2; D and E keep d1, and E's read is linked to D's.
  - Practice win rates: round 1 plain .17, techniques .295; round 2 plain .198, techniques .28, bandit .315. Rows per write: 53, then 65.
  - Test, paired against base .203:
    - C .186, -.017 [-.051, +.017].
    - D/E .199, -.003 [-.037, +.027].
  - No think: base .193, C .189. Tokens about 7,770.
  - Predictions:
    - C ≥ B: not tested (B dropped).
    - D − C: point +.013, inside +1 to +4 points; no interval recorded.
    - E − D: not tested (linked).
    - No arm > base + 5 points: met.
  - Raw check: not performed.
- **Status:** valid. Exp 17 Amendment 16 records a grader fault: no-think rollouts were all marked losses. It was fixed and those rollouts were regraded from saved text.
- **Artifacts:** `V3/math/` (`test-scores.json`, `registered-final.json`, `rollouts/`), `V3/math-main.out`.

### 42. math-extra, forced techniques at test and secondary trained reads

- **ID and time:** 42. `math-extra`: 2026-11-04T07:56:12-06:00 to 09:30:04, OK.
- **Registered in:** exp 17 Amendment 18 (07:52) for the forced-technique read; d2 and e2 are labelled "extra" in Amendment 17.
- **Construction:** the frozen base with 2 different forced techniques per test problem, plain prompt; plus test reads of d2 and e2.
- **Registered predictions:** README author (Amendment 18): mean .22-.28 against .203.
- **Outcome** (Amendment 19):
  - Forced techniques: .240, +.037 [+.003, +.074], about 7,620 tokens.
  - d2 .189; e2 .209, +.007 [-.024, +.041].
  - Prediction: met.
  - Raw check: not performed.
- **Status:** valid.
- **Artifacts:** `V3/math/`, `V3/math-extra.out`.

### 43. deep, deep sleep on 286 own wins

- **ID and time:** 43. `deep`: 2026-11-04T09:30:04-06:00 to 09:56:05, ENDED. The exit code is not recorded.
- **Registered in:** exp 17 Amendment 16 (2026-11-03 23:23).
- **Construction:** `scripts/v3/run_deep.py`.
  - World 7201, regime 0's 286 wins.
  - Reads with no memory at 6 and 18 turns, 18 families × 8 instances.
  - Arms:
    - A: block-15 adapter, alone and with k = 4 retrieval
    - B: fresh, bare rows, 1 pass
    - C: bare, 3 passes (980 rows)
    - D: fresh hybrid rows
    - E: oracle rows with B's family counts
- **Registered predictions:** README author (Amendment 16):
  - A with memory about .80.
  - A alone under .25.
  - B above A by ≥ .15.
  - E above B by ≥ .15.
  - 18 turns above 6 turns by at most .10.
  - Decision: B or C reaching 80% of A-with-memory on learned families means sleep is the fix.
- **Outcome** (Amendments 19, 21), on families with ≥ 8 wins:

  | Arm | Learned families | All 18 families |
  |---|---|---|
  | A + retrieval k = 4 | .969 | .583 |
  | A alone | .406 | not recorded |
  | B, 6 / 18 turns | .406 / .469 | not recorded |
  | C, 6 turns (426 s) | .875 | .444 |
  | D (hybrid, 1 pass) | .156 | not recorded |
  | E (oracle rows, 1 pass) | .891 | .514 |
  | C + retrieval k = 4 | .953 | .583 |

  - Predictions:
    - A with memory about .80: not met (.969).
    - A alone under .25: not met.
    - B ≥ A + .15: not met.
    - E ≥ B + .15: met (.891 against .406).
    - 18 turns ≤ +.10: met (+.063).
    - Decision: C/A-with-memory ratio .90, so the decision branch "sleep is the fix" was recorded.
  - Raw check: not performed.
- **Status:** valid.
- **Artifacts:** `V3/deep/` (folders `b` to `f`, `read-*.json`), `V3/deep.out`.

### 44. deep-extra, first launch (failed)

- **ID and time:** 44. `deep-extra`: 2026-11-04T09:56:05-06:00 to 09:57:33, FAILED.
- **Registered in:** exp 17 Amendment 19 ("deep extra reads").
- **Construction:** as entry 46.
- **Registered predictions:** none registered.
- **Outcome:** none. The cause is not recorded; the .out file was overwritten by the rerun.
- **Status:** crashed; rerun as entry 46.
- **Artifacts:** `V3/deep-extra.out` (rerun content).

### 45. bench-deepc, Gate 0 battery on the three-pass adapter

- **ID and time:** 45. `bench-deepc`: 2026-11-04T09:57:33-06:00 to 10:25:29, ENDED. The exit code is not recorded.
- **Registered in:** exp 17 Amendment 19 ("battery on the three-pass adapter").
- **Construction:** Gate 0 battery, 10 cells, margin -.03.
- **Registered predictions:** none registered.
- **Outcome:** clean in all 10 cells. Lowest: mbpp think -.02, crux fast -.019 (Amendment 22). Raw check: not performed.
- **Status:** valid.
- **Artifacts:** `V3/bench/deep-c/`, `V3/bench-deepc.out`.

### 46. deep-extra, rerun: hybrid rows at three passes

- **ID and time:** 46. `deep-extra`: 2026-11-04T10:25:29-06:00 to 10:40:38, OK.
- **Registered in:** exp 17 Amendment 19.
- **Construction:** arm f, hybrid rows at three passes (1,960 rows, write 796.7 s per `deep-extra.out`), read without and with memory.
- **Registered predictions:** none registered.
- **Outcome** (Amendment 22): .141 on learned families without memory; .938 with memory. Raw check: the row count and write time were read from the .out file.
- **Status:** valid.
- **Artifacts:** `V3/deep/f/`, `V3/deep-extra.out`.

### 47. LZ-long, world 7201, card arm

- **ID and time:** 47. `lzlong-w7201-card`: 2026-11-04T10:40:38-06:00 to 11:49:08, OK. Run to 400 episodes (Amendment 19 order).
- **Registered in:** exp 17 Amendment 15 (decision rule).
- **Construction:** as entry 40, with the card arm.
- **Registered predictions:**
  - Registration (Amendment 15): card ≤ .65 over blocks 12-15.
  - Decision: gated minus card ≥ +.10 with per-family CI above 0.
- **Outcome** (Amendment 22):
  - Blocks 12-15: gated .83, card .49, difference +.34; family bootstrap CI [-.031, +.64].
  - By family: transfer_credit +.83 (29 episodes), cancel_latest +1.0 (8), deactivate_member +.75 (4), net_ledger -.43.
  - Tokens over those blocks: 341k against 1,002k. Blocks 0-11: .677 against .447.
  - Predictions: card ≤ .65, met. Decision rule, not met (CI includes 0).
  - Raw check: not performed.
- **Status:** valid; one world.
- **Artifacts:** `V3/lzlong/w7201-o0-card/`, `V3/lzlong-w7201-card.out`.

### 48. LZ-long, world 7201, fluid arm

- **ID and time:** 48. `lzlong-w7201-fluid`: 2026-11-04T11:49:08-06:00 to 14:31:16, OK.
- **Registered in:** exp 17 Amendment 19 (09:54).
- **Construction:** `run_lz.py --arm fluid`, root `lzlong`, 600 episodes, one change at block 16.
  - Stage 1: weights alone. Stage 2: base + 2 retrieved + docs, fast. Stage 3: base + docs, think.
  - Sleep every 2 blocks, or sooner after a firing: a fresh adapter from all live verified episodes, bare rows, 3 passes.
  - Per-family monitor with purge.
- **Registered predictions:** README author (Amendment 19), against gated's .83:
  - Blocks 12-15 ≥ .70.
  - Stage 1 solves at least half.
  - Memory-withheld ≥ 80% of pass on families with ≥ 8 wins.
  - Cumulative cost within 20%.
  - First firing within 40 episodes.
  - Back to ≥ .70 within 4 blocks.
- **Outcome** (Amendment 23):
  - Blocks 12-15: .68.
  - Fast stage solved 31 of 100.
  - Tokens 655k, against gated 341k.
  - No-memory at block 15: .181 overall, .464 on families with ≥ 8 wins.
  - First firing 4 episodes after the change (kind_total, 404).
  - Blocks 16-23: 6, 16, 9, 10, 7, 13, 10, 13 of 25.
  - Predictions: first firing met; the other five not met.
  - Raw check: not performed.
- **Status:** valid; one world.
- **Artifacts:** `V3/lzlong/w7201-o0-fluid/`, `V3/lzlong-w7201-fluid.out`.

### 49. math-deep (tech-deep), stopped during training

- **ID and time:** 49. `math-deep`: START 2026-11-04T14:31:16-06:00; `math-deep-STOPPED-by-PI-decision` 16:21:10.
- **Registered in:** exp 17 Amendment 20 (10:10).
- **Construction:** a fresh adapter from the technique arms' wins (rounds 1 and 2), at most 2 per problem, 160 rows, three passes, plain prompt.
- **Registered predictions:** README author (Amendment 20): +0 to +.04 against base .203, CI spanning 0 or barely above it.
- **Outcome:** none. Stopped during training with no read (CAMPAIGN 16:21:10).
- **Status:** void. Stopped by hand by PI decision when the queue was replaced; this was not a stop under the early-stop rule.
- **Artifacts:** `V3/math-deep.out`.

### 50. longhaul-smoke, first real-model long-haul run

- **ID and time:** 50. `longhaul-smoke`: 2026-11-04T16:21:19-06:00 to 16:27:29, END.
- **Registered in:** not recorded (smoke run before exp 18 Amendment 2).
- **Construction:** python-sdk, 25 tasks, arm B2, Qwen3-8B FP8 agent.
- **Registered predictions:** none registered.
- **Outcome** (CAMPAIGN 16:29):
  - Recall .14, never-reached .84, 9 empty answers.
  - 223 of 465 calls were git log.
  - Raw check: recall .14 and never-reached .84 checked against the run's state file while compiling.
- **Status:** valid as a smoke run. Code search, a repeat guard and other agent changes were added afterwards.
- **Artifacts:** `V3/longhaul/smoke/arms/`, `V3/longhaul/smoke/B2.out`, `V3/markers.log`.

### 51. mech, mechanism reads M1-M4 on world 7201

- **ID and time:** 51. `mech`: 2026-11-04T16:27:51-06:00 to 17:02:55, OK.
- **Registered in:** exp 18, "Mechanism reads" table (M1-M3). M4 is not in the registration table.
- **Construction:** `scripts/v4/run_mech.py`, output `mech/`. One world, reads of 8 per family.
  - M1: base + card + retrieval, k = 2 and 4, with old and fixed rendering.
  - M2: 40 tasks on five changed families; arms none, newer memory and was-now, for base, deep-c and hybrid f.
  - M3: the lifetime adapter continued two passes, against fresh three passes.
  - M4: 1, 5 or 20 copies of one new win.
- **Registered predictions:** registration (exp 18):
  - M1: +.05 to +.20 on learned families.
  - M2: deep-c .50-.80 on affected families (P(below .50) about .35).
  - M3: continued ≥ .75 (P about .7, the check's estimate).
- **Outcome** (Amendment 1):
  - M1, all / learned families: k = 2 old .354/.531, fixed .618/.953; k = 4 old .403/.500, fixed .694/.984. Gain +.26 to +.29 overall, +.42 to +.48 on learned.
  - M2 (none, newer memory, was-now):
    - base .000, .600, .600
    - deep-c .225, .600, .650
    - hybrid f .075, .525, .425
  - M3 (learned / all): lifetime adapter .406/.194; continued two passes .719/.368 (309 s); fresh three passes .875/.444 (426 s).
  - M4: x1 .000, x5 .025, x20 .075; stale kept x1 .275.
  - Predictions:
    - M1: not met (above the range).
    - M2: met.
    - M3: not met (.719).
  - Raw check: not performed.
- **Status:** valid.
  - Amendment 1 records that the M2 old-value intrusion measure is invalid.
  - Amendment 6 narrows a statement about M4; no number changed.
- **Artifacts:** `V3/mech/`, `V3/mech.out`.

### 52. smoke-fast and smoke-think, first launch (failed)

- **ID and time:** 52. `smoke-fast` and `smoke-think`: both START and FAILED at 2026-11-04T17:02:55-06:00 and 17:02:56.
- **Registered in:** not recorded.
- **Construction:** as entries 53 and 54.
- **Registered predictions:** none registered.
- **Outcome:** none. The cause was an argparse tag error (CAMPAIGN 17:03).
- **Status:** crashed; rerun as entries 53 and 54.
- **Artifacts:** `V3/markers.log`.

### 53. smoke-fast, long-haul agent smoke in fast mode

- **ID and time:** 53. `smoke-fast`: 2026-11-04T17:03:37-06:00 to 17:06:04, END.
- **Registered in:** not recorded (cited in exp 18 Amendment 2).
- **Construction:** B2 on 25 python-sdk tasks, fast mode, after the agent changes from entry 50.
- **Registered predictions:** none registered.
- **Outcome** (CAMPAIGN 17:08):
  - Recall .505, answer (named-file) recall .479, 2.5 min.
  - BM25 on the same tasks: .831.
  - Raw check: .505 and .479 checked while compiling.
- **Status:** valid as a smoke run. Afterwards a parser bug was fixed: the parser took a model's last command, and now takes the first.
- **Artifacts:** `V3/smoke-fast.out`, `V3/longhaul/smoke/arms-fast/`.

### 54. smoke-think, long-haul agent smoke in thinking mode

- **ID and time:** 54. `smoke-think`: 2026-11-04T17:06:04-06:00 to 17:07:59, END.
- **Registered in:** not recorded (cited in exp 18 Amendment 2).
- **Construction:** as entry 53, with thinking on.
- **Registered predictions:** none registered.
- **Outcome:** recall 0. Raw check: checked while compiling.
- **Status:** valid as a smoke run. Thinking was excluded from the pilot (Amendment 2).
- **Artifacts:** `V3/smoke-think.out`, `V3/longhaul/smoke/arms-think/`.

### 55. Long-haul pilot, python-sdk arms (U1, B2, weights-only, U2, B6, U3)

- **ID and time:** 55. All OK:
  - `lh-python-sdk-U1`: 2026-11-04T17:08:39-06:00 to 17:23:55
  - `-B2`: to 17:40:53
  - `-weights`: to 17:44:19
  - `-U2`: to 17:59:39
  - `-B6`: 18:29:39 to 18:45:31
  - `-U3`: 18:45:31 to 18:58:32
- **Registered in:** exp 18 Amendment 2 (17:08:49, "registered as launched"). U3 is outside the pilot registration ("B1, B3, B7, U3 and S are not in the pilot").
- **Construction:**
  - Agent: Qwen3-8B FP8, fast mode, 256-token reply cap, window 12,288, budget 8,000 tokens of tool output and memory, at most 30 turns.
  - Blocks of 25, with memory updated between blocks. All 405 python-sdk tasks. BM25 code search in all arms except B0.
  - Weights-only: two thirds of tasks used for training, split by time.
- **Registered predictions:** long-horizon check's inference (exp 18):
  - Tool calls to first gold -0 to -15% against B2 after warm-up.
  - All-gold recall +2 to +5 points at best.
  - Weights-only below BM25.
  - Kill rules: stop location if memory fails to beat B2; stop the adapter if weights-only does not beat B5.
- **Outcome** (CAMPAIGN 17:53, 18:52; Amendments 3, 5, 24):
  - U1 − B2: named -.030 [-.055, -.004]; read recall -.017 [-.048, +.013]; tokens +832. Last blocks: .343 against .425.
  - U2 − B2 named -.007; U3 -.026 (unpaired).
  - Turns, recall, named: B2 7.7, .552, .440; U2 6.72, .538, .433; B6 6.9, .517, .412.
  - Weights-only:
    - Exact match: base 0, adapter .060 (alias .081), B5 .043; adapter − B5 +.017 [-.024, +.056]; BM25 .250.
    - Post-hoc rescoring (Amendment 5): exact .060, same directory .162, sub-area .436, shared path .641; adapter − B5 same directory +.046 [+.006, +.083].
    - Most-frequent-directory prior (Amendment 24): .189 against .162.
  - Predictions:
    - Recall +2 to +5: not met.
    - Weights-only below BM25: met.
    - Tool calls to first gold: not recorded.
    - Kill rules: location kill rule fired (Amendment 4). Adapter kill rule on exact match: CI includes 0 (Amendment 5 leaves the rule as registered).
  - Raw check: not performed.
- **Status:** valid. Amendment 24 item 3 records that a most-frequent-directory prior matches the adapter's same-directory credit, so Amendment 5's fuzzy rescoring "is not established".
  - Correction C10 (round 3, exp 18 Amendment 49 item 6) applies. Supersession links whose target equals the git rename target: U1 3 of 42 links (32 with a git rename of the old path), U2 6 of 34 (28), U3 7 of 37 (28), B6 2 of 28 (20). Tasks with a git-contradicted link's old path in a shown trace: U1 270, U2 105, U3 168, B6 155, of 405. `[name]` appears in 174 of 405 task texts.
- **Artifacts:** `V3/longhaul/python-sdk/`, `V3/lh-python-sdk-*.out`.

### 56. Long-haul pilot, poetry arms (U1, B2 with resume, weights-only, U2, B6, U3)

- **ID and time:** 56.
  - `lh-poetry-U1`: 2026-11-04T17:59:39-06:00 to 18:12:55, OK.
  - `-B2`: 18:12:55 to 18:25:54, FAILED.
  - `-weights`: 18:25:54 to 18:29:39, OK.
  - `-B2-resume`: 19:33:09 to 19:39:03, OK.
  - `-U2`: 19:39:03 to 19:52:52; `-B6`: to 20:06:59; `-U3`: to 20:20:46; all OK.
- **Registered in:** exp 18 Amendment 2 (U3 outside the pilot registration).
- **Construction:** as entry 55, on the last 500 poetry tasks.
- **Registered predictions:** as entry 55.
- **Outcome** (CAMPAIGN 18:52; Amendments 4, 5, 24):
  - B2 failed at 350 of 500: two tasks had identical prompts, so request ids clashed. Fixed by numbering repeats, then resumed from saved state.
  - Weights-only:
    - Exact match: adapter .135, base 0, B5 .055; +.081 [+.057, +.105]; BM25 .328.
    - Rescoring: exact .135, same directory .288, shared path .698; same directory against B5 +.123 [+.040, +.199]; BM25 same directory .459.
    - Most-frequent-directory prior .233 against .288.
  - U1 and U2 do not beat B2 on named-file recall (Amendment 4); the values are not recorded in the README.
  - Exploratory U2 − B6 token slope per block: -160 [-287, -51].
  - Last third: U2 vs B6 tokens 12,856 vs 14,633; named .393 vs .368.
  - Predictions: weights-only below BM25, met. Recall: not met (Amendment 4).
  - Raw check: not performed.
- **Status:** valid. B2 crashed once and was resumed; the resumed state completes the arm.
  - Correction C10 (round 3) applies. Supersession links: U1 5, U2 4, U3 5, B6 4. In each arm 1 old path has a git rename, and 0 links equal the git target. `[name]` appears in 262 of the 500 arm task texts.
- **Artifacts:** `V3/longhaul/poetry/`, `V3/lh-poetry-*.out`.

### 57. smoke-think4k, thinking-mode agent smoke with a larger cap

- **ID and time:** 57. `smoke-think4k`: 2026-11-04T18:58:32-06:00 to 19:01:36, OK.
- **Registered in:** not recorded.
- **Construction:** the agent in thinking mode. The cap is inferred only from the run name ("4k"); the exact settings are not recorded.
- **Registered predictions:** none registered.
- **Outcome:** not in any README. Computed while compiling from the run's state: read recall .317, never-reached .48, named .417.
- **Status:** valid as a smoke run.
- **Artifacts:** `V3/smoke-think4k.out`, `V3/longhaul/smoke/arms-think4k/`.

### 58. Long-haul pilot, django arms (B2, U3, B6, U2)

- **ID and time:** 58. All OK:
  - `lh-django-B2`: 2026-11-04T19:01:36-06:00 to 19:18:58
  - `-U3`: to 19:33:09
  - `-B6`: 20:20:46 to 20:37:40
  - `-U2`: to 20:52:51
- **Registered in:** no separate registration. The arms follow exp 18 Amendment 2; django is named in the Amendment 3 decision.
- **Construction:** as entry 55, on django.
- **Registered predictions:** as entry 55.
- **Outcome** (Amendment 4):
  - U2 − B2 named +.001 [-.045, +.044].
  - Irrelevant-memory block against B2 across repos, three values as listed in Amendment 4: tokens -1,839, -5,138, -252; read recall -.035, -.093, -.026.
  - Exploratory U2 − B6 token slope: django -113 [-280, +74].
  - Last third: tokens 15,743 vs 17,884; named .572 vs .503.
  - Against B2, slopes: +251 [-82, +523], -175 [-331, -17], -165 [-342, -19].
  - Amendment 24 item 3: against no memory, relevant memory has lower read recall on three of four repos.
  - Predictions: recall +2 to +5, not met.
  - Raw check: not performed.
- **Status:** valid. The age-growth contrast was exploratory; it was registered for replication in entry 60.
  - Correction C10 (round 3) applies. Supersession links: U2 1, U3 1, B6 0. No linked old path has a git rename (django's tasks hold one renamed pair in total). `[name]` appears in 206 of the 500 arm task texts.
- **Artifacts:** `V3/longhaul/django/`, `V3/lh-django-*.out`.

### 59. File gists G1 against G0, three repos

- **ID and time:** 59. All OK:
  - `lh-python-sdk-G1`: 2026-11-04T20:52:51-06:00 to 21:07:30
  - `lh-python-sdk-G0`: to 21:20:58
  - `lh-poetry-G1`: to 21:35:13
  - `lh-poetry-G0`: to 21:49:44
  - `lh-django-G1`: to 22:03:27
  - `lh-django-G0`: to 22:16:04
- **Registered in:** exp 18 Amendment 3 (19:26:17).
- **Construction:**
  - G1: the model writes a one-line gist per file read or changed, stored by blob and flagged "changed since". Search shows `path -- gist`.
  - G0: the file's first docstring or comment, or else its first class and function names.
  - Same agent, budget and tasks as Amendment 2.
- **Registered predictions:**
  - Literature check's inference: recall 0 to +3 points, possibly negative; tokens 0 to -10%.
  - Decision bar: CI excludes 0 on at least two repos, or ≥ 10% fewer tokens with no recall loss.
- **Outcome** (CAMPAIGN 22:22; exp 18 Amendment 24 item 3):
  - G1 − G0 named-file recall: -.012, +.020, +.007. Three repos; the README does not state their order.
  - Bar: failed on all three repos.
  - Predictions: recall within +3 points, met. Tokens: not recorded.
  - Raw check: not performed.
- **Status:** valid. The result was omitted from the README until Amendment 24 item 3 recorded it.
  - G0 and G1 keep no trace store and make no supersession links (`agent_loop.py:98-99`, `:378`). C10's `[name]` redaction counts apply to their task texts.
- **Artifacts:** `V3/longhaul/{python-sdk,poetry,django}/`, `V3/lh-*-G0.out`, `V3/lh-*-G1.out`.

### 60. Litestar replication of the age contrast

- **ID and time:** 60. All OK:
  - `lh-litestar-B2`: 2026-11-04T22:16:05-06:00 to 22:33:20
  - `-B6`: to 22:48:19
  - `-U2`: to 23:02:07
- **Registered in:** exp 18 Amendment 4 (20:53:27), before any model run.
- **Construction:** litestar, last 500 eligible tasks; arms B2, B6 and U2; same agent as entry 55.
- **Registered predictions:** README author (Amendment 4):
  - U2 − B6 slope negative, with CI below 0.
  - Last-third tokens 8-12% below B6.
  - Named-file recall in the last third not below B6 by more than .02.
  - U2 − B2 slope negative.
- **Outcome** (Amendment 7):
  - U2 − B6 slope -58.8 [-221, +129]; U2 − B2 slope +79.6 [-135, +320].
  - Last third tokens 13,708 vs 15,225 (-10.0%); first third -5.4%, middle -8.7%.
  - Named last third .519 vs .484.
  - U2 − B6 tokens over the four repos: -976 [-1,988, +14], -818 [-1,637, -3], -1,631 [-2,648, -580], -1,227 [-2,240, -286]. Named +.021, +.014, +.012, +.011, each CI including 0.
  - Litestar read recall -.025 [-.051, +.002]. Irrelevant block against none: tokens -4,074, named -.038 [-.063, -.015].
  - Predictions:
    - Slope U2 − B6: not met.
    - Tokens 8-12%: met.
    - Named recall: met.
    - Slope U2 − B2: not met.
  - Raw check: not performed.
- **Status:** valid.
  - Correction C10 (round 3) applies. Supersession links whose target equals the git rename target: U2 0 of 23 (12 with a git rename of the old path), B6 1 of 16 (9). Tasks with a git-contradicted link's old path in a shown trace: U2 14, B6 15, of 500. `[name]` appears in 291 of the 500 arm task texts.
- **Artifacts:** `V3/longhaul/litestar/`, `V3/lh-litestar-*.out`.

### 61. probe-value, first launch (void)

- **ID and time:** 61. `probe-value`: START 2026-11-04T23:02:08-06:00. No end marker; the second START is at 23:19:34. Partial results were written at 23:10.
- **Registered in:** exp 18 Amendment 6 (22:47:01).
- **Construction:**
  - `scripts/v4/probe_value.py`, bf16 Qwen3-8B, 60 events.
  - One activation change at one layer, optimized at write time on the frozen model, with an oracle gate.
  - No norm bound; the first scorer counted replies with repeated noise.
- **Registered predictions:** see entry 63.
- **Outcome** (raw `V3/probe-value-badstep/results.json`, arm one-L12, 60 rows):
  - Mean loss 3.70; mean change norm 7.95 (row 0: loss 4.19, norm 8.04).
  - Amendment 8: the change reached 8 times the residual's norm, loss stayed near 3.7, and replies were repeated noise holding gold fragments, which the first scorer counted as hits.
  - Raw check: loss and norm checked.
- **Status:** void (Amendment 8). Superseded by entry 63.
- **Artifacts:** `V3/probe-value-badstep/results.json`.

### 62. Value probe pilot (12 events, layer 20)

- **ID and time:** 62. Pilot of `probe_value.py`, not in `markers.log`. Ran between about 23:10 and 23:18 on 2026-11-04; `results.json` was written at 23:18.
- **Registered in:** exp 18 Amendment 8 (23:19:34), which reports it. Its bar was added after this pilot was seen.
- **Construction:** 12 events, layer 20, arm one (one question), bound .5 of the residual norm, repeated-noise replies not counted.
- **Registered predictions:** none for the pilot.
- **Outcome** (raw `V3/probe-pilot/results.json`):
  - Trained 1.0, para .75, infer .833.
  - In context 1.0, .667, .833. Floor 0.
  - Amendment 8 also reports leak 7/12 and unrelated 2/10. The raw file holds only trained, para and infer per row, so these two values could not be checked.
  - Raw check: trained, para and infer checked.
- **Status:** valid as a pilot.
- **Artifacts:** `V3/probe-pilot/results.json`.

### 63. probe-value, single-vector value probe (full run)

- **ID and time:** 63. `probe-value`: 2026-11-04T23:19:34-06:00 to 2026-11-05T00:04:39, OK.
- **Registered in:** exp 18 Amendment 6 (22:47:01). The hardened read and the bar come from Amendment 8 (23:19:34, at relaunch, after the pilot in entry 62).
- **Construction:**
  - `scripts/v4/probe_value.py --out V3/probe-value` (queue 23), with Qwen/Qwen3-8B in bf16 under transformers.
  - 60 events, seed 260971.
  - Per event, one additive activation change at one layer (12, 20 or 28), optimized at write time on the frozen model. The change is bounded to .5 of the residual's norm. The oracle gate applies it in free generation, with nothing in context.
  - Arms:
    - one: one question
    - varied: three varied questions
    - contrast: three varied questions plus six keep questions, disjoint from the 10 read
  - Reads: trained, para, infer, use, true and false; leak; unrelated, with a wrong change applied. Comparators: floor and fact in context.
  - Steps and rate at run time are not recorded, because the script was modified at 2026-11-05 14:17, after this run. The current file has 40 steps, Adam lr = bound × .0016, early stop at loss < .02, and 32 greedy new tokens.
- **Registered predictions:**
  - Amendment 6 (the check's inference):
    - Trained ≥ .90.
    - para and infer .15-.50 at the best layer with varied rows.
    - Context near 1.0, floor near 0.
    - Thresholds: below .30 held-out means stored values die; ≥ .60 means keys are worth building.
  - Amendment 8 bar: para and infer ≥ .60; true and false well above forced-answer level; leak ≤ 10%; ≥ 8/10 unrelated right.
- **Outcome** (raw `V3/probe-value/results.json` and `V3/probe-value.out`):

  | Arm | trained | para | infer | use | true | false | leak /60 | unrelated /10 |
  |---|---|---|---|---|---|---|---|---|
  | one-L12 | 1.0 | .983 | .95 | 0 | 0 | 0 | 52 | 0 |
  | varied-L12 | 1.0 | 1.0 | 1.0 | 0 | 0 | 0 | 56 | 0 |
  | contrast-L12 | 1.0 | 1.0 | .933 | 0 | 0 | 0 | 21 | 6 |
  | one-L20 | .967 | .75 | .767 | .067 | 0 | .05 | 38 | 2 |
  | varied-L20 | .967 | .917 | .883 | .017 | .017 | .017 | 42 | 1 |
  | contrast-L20 | 1.0 | .967 | .983 | .033 | 0 | 0 | 34 | 5 |
  | one-L28 | 1.0 | .967 | .967 | .083 | .2 | .183 | 43 | 9 |
  | varied-L28 | 1.0 | 1.0 | .967 | .1 | .05 | .167 | 46 | 5 |
  | contrast-L28 | 1.0 | 1.0 | 1.0 | 0 | .05 | .15 | 53 | 7 |
  | floor | 0 | 0 | 0 | 0 | .5 | .517 | — | 10 (no change) |
  | in context | .983 | .833 | .95 | .933 | 1.0 | .8 | — | — |

  - Predictions:
    - Trained ≥ .90: met.
    - para and infer .15-.50: not met (above the range).
    - Context near 1.0 and floor near 0: met.
    - Amendment 8 bar: not met in any arm.
  - Raw check: every value in Amendment 10 matches the .out file.
- **Status:** valid. Its true/false items are the pre-Amendment-25 items, which Amendment 24 item 2 records as carrying surface cues.
- **Artifacts:** `V3/probe-value/results.json`, `V3/probe-value.out`, `V3/queue23.log`.

### 64. route-python-sdk-write, route adapter for python-sdk

- **ID and time:** 64. `route-python-sdk-write`: 2026-11-05T00:04:39-06:00 to 00:24:57, OK.
- **Registered in:** exp 18 Amendment 5 (2026-11-04T22:12:55), before any model run.
- **Construction:**
  - `scripts/v4/longhaul/routes.py --slice 0`, then the write (queue 22).
  - Rows: verified routes from the real diffs of the first two thirds of history. A route is ls from the top, down the folders, read each changed file, done. Bare rows, three passes.
  - From `worker_report.json`: 2,127 rows, 3,191 steps, late layers, KL 0, generic anchor 1.0, anchor 2.0, lr 1e-4, 1,212 s.
- **Registered predictions:** none for the write itself; see entries 65, 66 and 70.
- **Outcome:** adapter written; values above as in `worker_report.json`. Raw check: the worker report was opened.
- **Status:** valid.
- **Artifacts:** `V3/longhaul/python-sdk/route/` (`worker_report.json`, adapter), `V3/route-python-sdk-write.out`.

### 65. route-python-sdk-N0, base agent with ls and read only

- **ID and time:** 65. `route-python-sdk-N0`: 2026-11-05T00:24:57-06:00 to 00:29:04, OK.
- **Registered in:** exp 18 Amendment 5.
- **Construction:**
  - `run_longhaul.py --arm N --last 135 --tag=-n0`.
  - The held-out last third of python-sdk: 135 tasks, tools ls and read only, base model. Agent as in entry 55 otherwise.
- **Registered predictions:** see entry 66. N0 is the comparator.
- **Outcome** (raw `V3/longhaul/python-sdk/arms-n0/N.state.json`):
  - Named-file recall .101 (.1009); same-directory .166 (.1662); read recall .121; tokens 12,538.
  - B2 with search on the same tasks: .409.
  - Raw check: recomputed while compiling; matches Amendment 11.
- **Status:** valid.
- **Artifacts:** `V3/longhaul/python-sdk/arms-n0/`, `V3/route-python-sdk-N0.out`.

### 66. route-python-sdk-N1, own-repo route adapter

- **ID and time:** 66. `route-python-sdk-N1`: 2026-11-05T00:29:04-06:00 to 00:31:27, OK.
- **Registered in:** exp 18 Amendment 5 (with the revised decision in its last paragraph).
- **Construction:** as entry 65, with the entry 64 adapter (`--adapter`, tag `-n1`).
- **Registered predictions:** Amendment 5:
  - N1 beats N0 on named-file recall and on same-directory credit, CI above 0, on both repos, and reaches its first gold file in fewer tool tokens.
  - N1 stays below B2 on named-file recall.
  - Its reads resolve at a higher rate than its closed-book answers.
  - Revised decision: N1 must also beat N2; the hot-directory prior is the bar for same-directory credit.
- **Outcome** (raw `arms-n1/N.state.json`):
  - Named .105 (.1050); same-directory .205 (.2046); read .099; tokens 8,206.
  - N1 − N0: named +.004 [-.031, +.042]; same-directory +.038 [+.017, +.057].
  - N1 − N2: named +.045 [+.017, +.075]; same-directory +.043 [+.010, +.070].
  - Repeats: .65 against 1.39 for N0.
  - Predictions:
    - Beats N0 on named: not met.
    - Same-directory CI above 0 on this repo: met.
    - Below B2 (.409): met.
    - First-gold tool tokens: not recorded.
    - Reads resolving above closed-book: not recorded.
    - Hot-directory bar: not recorded for these arms.
  - Raw check: means and differences recomputed (N1 − N0 named +.0041, same-directory +.0384; N1 − N2 +.0455, +.0427). The CIs were not recomputed.
- **Status:** valid.
- **Artifacts:** `V3/longhaul/python-sdk/arms-n1/`, `V3/route-python-sdk-N1.out`.

### 67. route-poetry-write, route adapter for poetry

- **ID and time:** 67. `route-poetry-write`: 2026-11-05T00:31:27-06:00 to 00:56:35, OK.
- **Registered in:** exp 18 Amendment 5.
- **Construction:**
  - `routes.py --slice 500`, then the write.
  - From `worker_report.json`: 2,618 rows, 3,927 steps, 1,499 s. Other settings as entry 64.
- **Registered predictions:** none for the write itself.
- **Outcome:** adapter written. Raw check: the worker report was opened.
- **Status:** valid.
- **Artifacts:** `V3/longhaul/poetry/route/`, `V3/route-poetry-write.out`.

### 68. route-poetry-N0

- **ID and time:** 68. `route-poetry-N0`: 2026-11-05T00:56:35-06:00 to 01:02:32, OK.
- **Registered in:** exp 18 Amendment 5.
- **Construction:** `run_longhaul.py --arm N --last 167 --tag=-n0`. Held-out last third of poetry, 167 tasks, ls and read only, base model.
- **Registered predictions:** see entry 69.
- **Outcome:**
  - Named .059 (.0585); same-directory .090 (.0902); read .057; tokens 10,189.
  - B2 on the same tasks: .390.
  - Raw check: recomputed; matches Amendment 11.
- **Status:** valid.
- **Artifacts:** `V3/longhaul/poetry/arms-n0/`, `V3/route-poetry-N0.out`.

### 69. route-poetry-N1

- **ID and time:** 69. `route-poetry-N1`: 2026-11-05T01:02:32-06:00 to 01:04:11, OK.
- **Registered in:** exp 18 Amendment 5.
- **Construction:** as entry 68, with the entry 67 adapter.
- **Registered predictions:** as entry 66.
- **Outcome:**
  - Named .060 (.0600); same-directory .116 (.1159); read .060; tokens 3,621.
  - N1 − N0: named +.001 [-.049, +.045]; same-directory +.026 [-.014, +.070].
  - N1 − N2: named +.007 [-.024, +.041]; same-directory +.028 [-.007, +.066].
  - Repeats: .02 against 1.53.
  - Predictions:
    - Beats N0 on named: not met.
    - Same-directory CI above 0: not met.
    - Below B2 (.390): met.
    - Other parts: not recorded.
  - Raw check: recomputed (N1 − N0 named +.0015, same-directory +.0257; N1 − N2 +.0071, +.0279). The CIs were not recomputed.
- **Status:** valid.
- **Artifacts:** `V3/longhaul/poetry/arms-n1/`, `V3/route-poetry-N1.out`.

### 70. route-python-sdk-N2, other repo's route adapter on python-sdk

- **ID and time:** 70. `route-python-sdk-N2`: 2026-11-05T01:04:11-06:00 to 01:05:35, OK.
- **Registered in:** exp 18 Amendment 5 (control added before launch).
- **Construction:** as entry 65, with the poetry route adapter (entry 67), tag `-n2`.
- **Registered predictions:** the control for the revised decision in entry 66.
- **Outcome:**
  - Named .059 (.0595); same-directory .162 (.1619); read .051; tokens 3,718.
  - N2 − N0 named: -.041 (raw -.0414).
  - Raw check: recomputed; matches Amendment 11.
- **Status:** valid.
- **Artifacts:** `V3/longhaul/python-sdk/arms-n2/`, `V3/route-python-sdk-N2.out`.

### 71. route-poetry-N2, other repo's route adapter on poetry

- **ID and time:** 71. `route-poetry-N2`: 2026-11-05T01:05:35-06:00 to 01:08:14, OK. `QUEUE22-DONE`.
- **Registered in:** exp 18 Amendment 5.
- **Construction:** as entry 68, with the python-sdk route adapter (entry 64).
- **Registered predictions:** control, as entry 70.
- **Outcome:**
  - Named .053 (.0529); same-directory .088 (.0880); read .053; tokens 7,772.
  - Raw check: recomputed; matches Amendment 11.
- **Status:** valid.
- **Artifacts:** `V3/longhaul/poetry/arms-n2/`, `V3/route-poetry-N2.out`.

### 72. probe-rich, single vector with a write that practises use

- **ID and time:** 72. `probe-rich`: 2026-11-05T01:08:14-06:00 to 03:03:19, OK.
- **Registered in:** exp 18 Amendment 10 (00:18:02).
- **Construction:**
  - `probe_value.py --out V3/probe-rich --rich --layers 12 28` (queue 25), with the same model, events, bound and reads as entry 63.
  - Arm rich optimizes on:
    - three questions
    - a true statement
    - a false statement with a different wrong value
    - two sentence rows
    - the six keep questions
  - Arm rich-near adds near questions from other events, held to the model's no-change replies.
  - The held-out sentence and statement prompts are worded differently from the trained ones; held-out false uses another wrong value.
  - At run time the rich rows contained the paraphrase question itself (Amendment 24 item 1). The current script uses write[1] instead; it was modified after the run.
- **Registered predictions:**
  - Amendment 10: use .20-.50; true and false near or just above floor; leak 10-30/60 with the near questions.
  - Bar: as Amendment 8.
- **Outcome** (raw `V3/probe-rich/results.json`):

  | Arm | trained | para | infer | use | true | false | leak /60 | unrelated /10 |
  |---|---|---|---|---|---|---|---|---|
  | rich L12 | 1.000 | .883 | .650 | .050 | .067 | .267 | 15 | 2 |
  | rich-near L12 | 1.000 | .883 | .533 | .183 | .050 | .383 | 1 | 5 |
  | rich L28 | 1.000 | .967 | .950 | .400 | .333 | .067 | 35 | 7 |
  | rich-near L28 | 1.000 | .883 | .867 | .400 | .317 | .167 | 0 | 8 |
  | floor | 0 | 0 | 0 | 0 | .500 | .517 | — | — |
  | in context | .983 | .833 | .950 | .933 | 1.000 | .800 | — | — |

  - Predictions (rich-near L28, as the README scores them):
    - use .20-.50: met.
    - true and false near or above floor: not met (below floor).
    - leak 10-30/60: not met (0/60 and 1/60, below the range).
    - Bar: not met (use and judgment).
  - Raw check: matches Amendment 13.
- **Status:** valid, with these corrections:
  - Para is inflated: Amendment 24 item 1 records that the paraphrase question was trained. The original para values are kept above; infer is the held-out read.
  - The true/false items carry cues (Amendment 24 item 2).
  - Layer and arm were chosen among several on the same events (Amendment 13).
- **Artifacts:** `V3/probe-rich/results.json`, `V3/probe-rich.out`, `V3/queue25.log`.

### 73. plastic-map, one-shot plasticity map (54 cells)

- **ID and time:** 73. `plastic-map`: 2026-11-05T03:03:20-06:00 to 04:52:57, OK.
- **Registered in:** exp 18 Amendment 12 (01:38:29), before any model run.
- **Construction:**
  - `scripts/v4/probe_plastic.py --out V3/plastic` (queue 26), bf16 Qwen3-8B.
  - A fresh rank-8 LoRA per event (alpha 160; q, k, v, o), using the first 12 of the 60 events, with nothing in context. Optimizer AdamW.
  - Factors:
    - rate: 1e-4, 1e-3, 1e-2
    - steps: 5, 20, 60
    - practice: one question; three varied; rich rows with keep questions
    - locus: late (layers 28-35) or single (layer 20)
  - Reads and bar as Amendment 8.
- **Registered predictions:** registration (Amendment 12):
  1. Repeated single rows generalize poorly, varied rows better.
  2. Trained reads hold at higher rates and fewer steps.
  3. Use and judgment rise only with rich rows.
  4. Unrelated damage rises with rate.
  5. Stage two (in sequence), tested in entries 75-76.
- **Outcome** (raw `V3/plastic/map.json`, 54 cells, n = 12 each; "control" is the field stored in the file, which the README reports as unrelated):

  | Cell | trained | para | infer | use | true | false | leak | control | final loss |
  |---|---|---|---|---|---|---|---|---|---|
  | late-r0.0001-s5-one | .000 | .000 | .000 | .000 | .500 | .500 | 0/12 | 12/12 | 8.51 |
  | late-r0.0001-s5-varied | .000 | .000 | .000 | .000 | .500 | .500 | 0/12 | 12/12 | 8.36 |
  | late-r0.0001-s5-rich | .000 | .000 | .000 | .000 | .500 | .500 | 0/12 | 12/12 | 3.71 |
  | late-r0.0001-s20-one | 1.00 | 1.00 | .917 | .000 | .167 | .333 | 6/12 | 11/12 | 0.0105 |
  | late-r0.0001-s20-varied | 1.00 | .917 | .750 | .000 | .083 | .333 | 8/12 | 10/12 | 0.0206 |
  | late-r0.0001-s20-rich | .750 | .833 | .583 | .083 | .333 | .583 | 0/12 | 12/12 | 0.451 |
  | late-r0.0001-s60-one | 1.00 | 1.00 | 1.00 | .000 | .000 | .083 | 8/12 | 4/12 | 9.29e-05 |
  | late-r0.0001-s60-varied | 1.00 | 1.00 | 1.00 | .000 | .000 | .083 | 10/12 | 3/12 | 0.000107 |
  | late-r0.0001-s60-rich | 1.00 | 1.00 | .750 | .333 | .500 | .583 | 1/12 | 12/12 | 0.0278 |
  | late-r0.001-s5-one | .500 | .417 | .333 | .000 | .083 | .167 | 2/12 | 7/12 | 1.55 |
  | late-r0.001-s5-varied | .667 | .500 | .500 | .083 | .000 | .167 | 5/12 | 8/12 | 1.68 |
  | late-r0.001-s5-rich | 1.00 | .917 | .667 | .083 | .500 | .583 | 2/12 | 12/12 | 0.513 |
  | late-r0.001-s20-one | 1.00 | 1.00 | 1.00 | .083 | .000 | .167 | 8/12 | 6/12 | 0.000282 |
  | late-r0.001-s20-varied | 1.00 | 1.00 | .917 | .083 | .000 | .083 | 12/12 | 6/12 | 0.000383 |
  | late-r0.001-s20-rich | 1.00 | .917 | .833 | .333 | .500 | .583 | 3/12 | 12/12 | 0.0196 |
  | late-r0.001-s60-one | 1.00 | .833 | 1.00 | .000 | .000 | .000 | 7/12 | 1/12 | 4.24e-06 |
  | late-r0.001-s60-varied | .917 | .917 | .917 | .000 | .000 | .000 | 8/12 | 2/12 | 2.04 |
  | late-r0.001-s60-rich | 1.00 | 1.00 | .917 | .500 | .667 | .667 | 3/12 | 12/12 | 2.04e-05 |
  | late-r0.01-s5-one | .000 | .000 | .000 | .000 | .000 | .000 | 0/12 | 0/12 | 39.2 |
  | late-r0.01-s5-varied | .000 | .000 | .000 | .000 | .000 | .000 | 0/12 | 0/12 | 45.4 |
  | late-r0.01-s5-rich | .000 | .000 | .000 | .000 | .000 | .000 | 0/12 | 0/12 | 35.4 |
  | late-r0.01-s20-one | .000 | .000 | .000 | .000 | .000 | .000 | 0/12 | 0/12 | 9.39 |
  | late-r0.01-s20-varied | .000 | .000 | .000 | .000 | .000 | .000 | 0/12 | 0/12 | 8.71 |
  | late-r0.01-s20-rich | .000 | .000 | .000 | .000 | .000 | .000 | 0/12 | 0/12 | 11 |
  | late-r0.01-s60-one | .083 | .083 | .167 | .000 | .000 | .000 | 0/12 | 0/12 | 1.46 |
  | late-r0.01-s60-varied | .083 | .083 | .000 | .000 | .000 | .000 | 1/12 | 0/12 | 1.64 |
  | late-r0.01-s60-rich | .000 | .000 | .000 | .000 | .000 | .000 | 0/12 | 0/12 | 3.78 |
  | single-r0.0001-s5-one | .000 | .000 | .000 | .000 | .500 | .500 | 0/12 | 12/12 | 13.7 |
  | single-r0.0001-s5-varied | .000 | .000 | .000 | .000 | .500 | .500 | 0/12 | 12/12 | 13.7 |
  | single-r0.0001-s5-rich | .000 | .000 | .000 | .000 | .500 | .500 | 0/12 | 12/12 | 6.73 |
  | single-r0.0001-s20-one | .000 | .000 | .000 | .000 | .583 | .333 | 0/12 | 12/12 | 4.9 |
  | single-r0.0001-s20-varied | .000 | .000 | .000 | .000 | .667 | .333 | 0/12 | 12/12 | 5.15 |
  | single-r0.0001-s20-rich | .000 | .000 | .000 | .000 | .250 | .833 | 0/12 | 12/12 | 2.21 |
  | single-r0.0001-s60-one | 1.00 | .917 | .583 | .000 | .000 | .250 | 4/12 | 5/12 | 0.000445 |
  | single-r0.0001-s60-varied | 1.00 | 1.00 | 1.00 | .000 | .083 | .083 | 8/12 | 0/12 | 0.000789 |
  | single-r0.0001-s60-rich | 1.00 | .917 | .667 | .000 | .250 | .250 | 3/12 | 10/12 | 0.128 |
  | single-r0.001-s5-one | .000 | .000 | .000 | .000 | .250 | .417 | 0/12 | 11/12 | 4.37 |
  | single-r0.001-s5-varied | .000 | .000 | .000 | .000 | .250 | .167 | 0/12 | 10/12 | 4.39 |
  | single-r0.001-s5-rich | .000 | .000 | .000 | .000 | .333 | .667 | 0/12 | 12/12 | 2.07 |
  | single-r0.001-s20-one | .917 | .750 | .500 | .083 | .083 | .167 | 4/12 | 7/12 | 0.00481 |
  | single-r0.001-s20-varied | .917 | .917 | .667 | .000 | .250 | .083 | 4/12 | 4/12 | 0.0103 |
  | single-r0.001-s20-rich | 1.00 | 1.00 | .917 | .167 | .250 | .250 | 3/12 | 12/12 | 0.0304 |
  | single-r0.001-s60-one | 1.00 | .833 | .833 | .000 | .000 | .167 | 4/12 | 7/12 | 7.39e-05 |
  | single-r0.001-s60-varied | 1.00 | 1.00 | .917 | .083 | .083 | .000 | 8/12 | 3/12 | 9.76e-05 |
  | single-r0.001-s60-rich | 1.00 | 1.00 | .667 | .083 | .417 | .083 | 3/12 | 11/12 | 0.000109 |
  | single-r0.01-s5-one | .000 | .000 | .000 | .000 | .000 | .000 | 0/12 | 0/12 | 20.9 |
  | single-r0.01-s5-varied | .000 | .000 | .000 | .000 | .000 | .000 | 0/12 | 0/12 | 23.8 |
  | single-r0.01-s5-rich | .000 | .000 | .000 | .000 | .000 | .000 | 0/12 | 0/12 | 24.3 |
  | single-r0.01-s20-one | .000 | .000 | .000 | .000 | .000 | .000 | 0/12 | 0/12 | 5.29 |
  | single-r0.01-s20-varied | .083 | .083 | .083 | .000 | .000 | .000 | 0/12 | 0/12 | 5.91 |
  | single-r0.01-s20-rich | .000 | .000 | .000 | .000 | .000 | .000 | 0/12 | 0/12 | 6.9 |
  | single-r0.01-s60-one | .500 | .500 | .500 | .000 | .000 | .000 | 4/12 | 0/12 | 0.406 |
  | single-r0.01-s60-varied | .583 | .417 | .583 | .000 | .000 | .000 | 5/12 | 0/12 | 0.485 |
  | single-r0.01-s60-rich | .583 | .333 | .083 | .000 | .000 | .000 | 4/12 | 0/12 | 1.6 |

  - In context on the 60 events (entry 63): .983, .833, .950, .933, 1.000, .800.
  - Predictions:
    1. Single rows poorly, varied better: not met at the cells the README compares (late 1e-4, 20 steps: one para 1.00 / infer .917; varied .917 / .750).
    2. Higher rate, fewer steps: met between 1e-4 and 1e-3 (5 steps, late: trained 0 against .50-1.00). At 1e-2 every cell's control is 0/12.
    3. Use only with rich rows: met for use (use ≥ .333 only in rich cells). The highest true/false pair (.667/.667) is in a rich cell.
    4. Unrelated damage rises with rate: met.
  - Raw check: the map's values match Amendments 13 and 14.
    - Amendment 14 (04:47:51) says "53 of 54 cells read". The file holds 54 cells; the run's OK marker is at 04:52:57, after the amendment's timestamp.
- **Status:** valid, with these corrections:
  - The rich cells' para is inflated (Amendment 24 item 1).
  - The true/false items carry cues (Amendment 24 item 2).
  - The two cells carried forward were chosen on these 12 events and re-read on fresh events in entry 74.
- **Artifacts:** `V3/plastic/map.json`, `V3/plastic-map.out`, `V3/queue26.log`.

### 74. plastic-fresh, the two chosen cells on 48 fresh events

- **ID and time:** 74. `plastic-fresh`: 2026-11-05T04:52:58-06:00 to 05:52:54, OK.
- **Registered in:** exp 18 Amendment 14 (04:47:51), item (1).
- **Construction:**
  - `probe_plastic.py --out V3/plastic --events 48 --offset 12 --cells late-r0.001-s60-rich late-r0.0001-s60-rich` (queue 27).
  - Events 12-59, which were not used to choose the cells. Fresh adapter per event.
- **Registered predictions:** registration (Amendment 14):
  - Within .15 of the map's values on para and infer.
  - Judgment still at or above floor for the 1e-3 cell.
- **Outcome** (raw `V3/plastic/fresh-12.json`):

  | Cell | para | infer | use | true | false | leak | unrelated |
  |---|---|---|---|---|---|---|---|
  | late 1e-4, 60 steps, rich | .958 | .812 | .354 | .479 | .542 | 9/48 | 48/48 |
  | late 1e-3, 60 steps, rich | .938 | .771 | .312 | .458 | .438 | 12/48 | 47/48 |

  - Predictions:
    - Within .15: met (largest gap: infer for 1e-3, .917 to .771, which is .146).
    - 1e-3 judgment at or above floor (.500 / .517): not met.
  - Raw check: matches Amendment 15.
- **Status:** valid. Para is inflated (Amendment 24 item 1); the true/false items carry cues (item 2).
- **Artifacts:** `V3/plastic/fresh-12.json`, `V3/plastic-fresh.out`, `V3/queue27.log`.

### 75. plastic-seq-1e3, sequential writes into one adapter at rate 1e-3

- **ID and time:** 75. `plastic-seq-1e3`: 2026-11-05T05:52:54-06:00 to 06:32:42, OK.
- **Registered in:** exp 18 Amendment 14, item (2).
- **Construction:**
  - `probe_plastic.py --out V3/plastic --sequence late,0.001,60,rich`.
  - One adapter, 60 events written in sequence, no replay.
  - Reads after 1, 2, 5, 10, 20, 40 and 60 writes: all written events, the first five, and unrelated (out of 10).
- **Registered predictions:** registration (Amendment 14):
  - The first events' para falls below .50 by 20 writes at 1e-3, and more slowly at 1e-4.
  - Unrelated falls below 8/10 by 40 writes.
  - Retention at 60 writes would need a further check.
- **Outcome** (raw `V3/plastic/seq-late_0.001_60_rich.json`):

  | Writes | all para | all infer | first-5 para | unrelated |
  |---|---|---|---|---|
  | 1 | 1.0 | 1.0 | 1.0 | 10 |
  | 2 | .5 | 0 | .5 | 8 |
  | 5 | 0 | 0 | 0 | 0 |
  | 10 | .1 | .1 | 0 | 0 |
  | 20 | .05 | 0 | 0 | 0 |
  | 40 | .025 | .025 | 0 | 0 |
  | 60 | .017 | .017 | 0 | 0 |

  - Predictions:
    - para below .50 by 20: met (0 at 5 writes).
    - unrelated below 8/10 by 40: met (0/10 at 5 writes).
  - Raw check: matches Amendment 15.
- **Status:** valid. Para is inflated (Amendment 24 item 1).
- **Artifacts:** `V3/plastic/seq-late_0.001_60_rich.json`, `V3/plastic-seq-1e3.out`.

### 76. plastic-seq-1e4, sequential writes at rate 1e-4

- **ID and time:** 76. `plastic-seq-1e4`: 2026-11-05T06:32:42-06:00 to 07:11:36, OK.
- **Registered in:** exp 18 Amendment 14, item (2).
- **Construction:** as entry 75, with `--sequence late,0.0001,60,rich`.
- **Registered predictions:** as entry 75.
- **Outcome** (raw `V3/plastic/seq-late_0.0001_60_rich.json`):

  | Writes | all para | all infer | first-5 para | unrelated |
  |---|---|---|---|---|
  | 1 | 1.0 | 1.0 | 1.0 | 10 |
  | 2 | .5 | 0 | .5 | 10 |
  | 5 | .2 | .2 | .2 | 10 |
  | 10 | .1 | 0 | 0 | 10 |
  | 20 | .1 | .05 | 0 | 10 |
  | 40 | .075 | .05 | 0 | 10 |
  | 60 | .033 | .017 | 0 | 10 |

  - Predictions:
    - Slower decline than 1e-3: met at 5 writes (first-5 para .2 against 0).
    - unrelated below 8/10 by 40: not met (10/10 through 60).
  - The README reported this run only in Amendment 24 item 3 ("kept unrelated 10/10 through 60 writes, while recall decayed").
  - Raw check: performed.
- **Status:** valid. Para is inflated (Amendment 24 item 1). The result was omitted until Amendment 24 item 3.
- **Artifacts:** `V3/plastic/seq-late_0.0001_60_rich.json`, `V3/plastic-seq-1e4.out`.

### 77. plastic-sum-f1-1e3, separate writes added: dense, rate 1e-3

- **ID and time:** 77. `plastic-sum-f1-1e3`: 2026-11-05T07:11:36-06:00 to 07:43:17, OK.
- **Registered in:** exp 18 Amendment 15 (06:48:01).
- **Construction:**
  - `probe_plastic.py --out V3/plastic --superpose late,0.001,60,rich,1.0 --writes 40` (queue 28).
  - Each fact trained alone with lora_A fixed and shared, on a random fraction (here 1.0) of lora_B entries. The B matrices are then added unscaled.
  - Reads at 1, 2, 5, 10, 20 and 40 added: each fact alone (solo), all added facts, the first five, and unrelated (out of 10).
- **Registered predictions:** README author (Amendment 15):
  - Solo reads hold at each fraction.
  - Added recall declines more slowly than the sequence; sparser writes decline slowest.
  - At 20 added facts, fraction .1 keeps para ≥ .50 with unrelated ≥ 8/10 (tested in entry 78).
- **Outcome** (raw `sum-late_0.001_60_rich_1.0.json`):

  | Added | solo para / infer / use / true / false | all para / infer | unrelated |
  |---|---|---|---|
  | 1 | 0 / 0 / 0 / 1.0 / 0 | 0 / 0 | 10 |
  | 2 | .5 / 0 / 0 / .5 / .5 | .5 / 0 | 10 |
  | 5 | .6 / .4 / .2 / .6 / .6 | 0 / 0 | 0 |
  | 10 | .8 / .6 / .4 / .5 / .7 | 0 / 0 | 0 |
  | 20 | .8 / .65 / .4 / .45 / .65 | 0 / 0 | 0 |
  | 40 | .85 / .70 / .40 / .475 / .575 | 0 / 0 | 0 |

  - Predictions:
    - Solo holds: met at 40 (para .85).
    - Slower than the sequence: not met (all para 0 at 5, as in entry 75).
  - Raw check: matches Amendment 16 (alone .85 / .70 at 40; added 0 from 5). Unrelated is 0/10 from 5 added; the README says "0/10 by 20".
- **Status:** valid, with these corrections:
  - Para is inflated (Amendment 24 item 1).
  - Amendment 24 item 4: B matrices were summed unscaled with lora_A shared, so overlap at read cannot be told from magnitude.
  - The true/false items carry cues (item 2).
- **Artifacts:** `V3/plastic/sum-late_0.001_60_rich_1.0.json`, `V3/plastic-sum-f1-1e3.out`, `V3/queue28.log`.

### 78. plastic-sum-f10-3e3, separate writes added: fraction .1, rate 3e-3

- **ID and time:** 78. `plastic-sum-f10-3e3`: 2026-11-05T07:43:17-06:00 to 08:14:25, OK.
- **Registered in:** exp 18 Amendment 15.
- **Construction:** as entry 77, with `--superpose late,0.003,60,rich,0.1 --writes 40`.
- **Registered predictions:** as entry 77, including fraction .1 para ≥ .50 at 20 added with unrelated ≥ 8/10.
- **Outcome** (raw `sum-late_0.003_60_rich_0.1.json`):

  | Added | solo para / infer / use / true / false | all para / infer | unrelated |
  |---|---|---|---|
  | 1 | 1.0 / 1.0 / 0 / 1.0 / 0 | 1.0 / 1.0 | 10 |
  | 2 | 1.0 / .5 / 0 / .5 / .5 | 1.0 / 0 | 7 |
  | 5 | 1.0 / .8 / .4 / .6 / .4 | .2 / 0 | 5 |
  | 10 | 1.0 / .8 / .5 / .4 / .6 | 0 / 0 | 0 |
  | 20 | .9 / .8 / .45 / .45 / .6 | 0 / 0 | 0 |
  | 40 | .95 / .775 / .375 / .475 / .575 | 0 / 0 | 0 |

  - Predictions:
    - Solo holds: met.
    - para ≥ .50 at 20 with unrelated ≥ 8/10: not met (0, 0/10). The README records this as failed (Amendment 16).
  - Raw check: matches Amendment 16.
- **Status:** valid, with the same corrections as entry 77.
- **Artifacts:** `V3/plastic/sum-late_0.003_60_rich_0.1.json`, `V3/plastic-sum-f10-3e3.out`.

### 79. plastic-sum-f02-1e2, separate writes added: fraction .02, rate 1e-2

- **ID and time:** 79. `plastic-sum-f02-1e2`: 2026-11-05T08:14:25-06:00 to 08:45:50, OK.
- **Registered in:** exp 18 Amendment 15.
- **Construction:** as entry 77, with `--superpose late,0.01,60,rich,0.02 --writes 40`.
- **Registered predictions:** as entry 77; sparser writes decline slowest.
- **Outcome** (raw `sum-late_0.01_60_rich_0.02.json`):

  | Added | solo para / infer / use / true / false | all para / infer | unrelated |
  |---|---|---|---|
  | 1 | 1.0 / 1.0 / 0 / 0 / 1.0 | 1.0 / 1.0 | 10 |
  | 2 | 1.0 / .5 / 0 / 0 / 1.0 | 0 / 0 | 7 |
  | 5 | 1.0 / .8 / .2 / .4 / .6 | 0 / 0 | 0 |
  | 10 | 1.0 / .9 / .3 / .3 / .7 | 0 / 0 | 0 |
  | 20 | .95 / .85 / .35 / .4 / .65 | 0 / 0 | 0 |
  | 40 | .975 / .80 / .35 / .425 / .60 | 0 / 0 | 0 |

  - Predictions:
    - Solo holds: met.
    - Sparser declines slowest: not met (all para 0 from 2 added).
  - Raw check: performed. Amendment 16 says "Fraction .02 is still running", and no later amendment reports this run.
- **Status:** valid, with the same corrections as entry 77. The result was not reported in the README.
- **Artifacts:** `V3/plastic/sum-late_0.01_60_rich_0.02.json`, `V3/plastic-sum-f02-1e2.out`.

### 80. plastic-sum-f1-1e4, separate writes added: dense, rate 1e-4

- **ID and time:** 80. `plastic-sum-f1-1e4`: 2026-11-05T08:45:50-06:00 to 09:17:11, OK.
- **Registered in:** exp 18 Amendment 15.
- **Construction:** as entry 77, with `--superpose late,0.0001,60,rich,1.0 --writes 40`.
- **Registered predictions:** as entry 77.
- **Outcome** (raw `sum-late_0.0001_60_rich_1.0.json`):

  | Added | solo para / infer / use / true / false | all para / infer | unrelated |
  |---|---|---|---|
  | 1 | 1.0 / 1.0 / 0 / 1.0 / 0 | 1.0 / 1.0 | 10 |
  | 2 | 1.0 / .5 / 0 / .5 / .5 | .5 / 0 | 4 |
  | 5 | 1.0 / .8 / .2 / .6 / .4 | 0 / 0 | 0 |
  | 10 | 1.0 / .8 / .1 / .5 / .6 | 0 / 0 | 0 |
  | 20 | 1.0 / .9 / .15 / .5 / .6 | 0 / 0 | 0 |
  | 40 | 1.0 / .875 / .125 / .475 / .6 | 0 / 0 | 0 |

  - Predictions:
    - Solo holds: met.
    - Slower than the sequence: not met (all para 0 at 5; sequence at 1e-4 had .2 at 5).
  - Raw check: matches Amendment 17's "added-write arm at 1e-4: alone para 1.00, infer .875 at 40 facts, added 0 from 5".
- **Status:** valid, with the same corrections as entry 77.
- **Artifacts:** `V3/plastic/sum-late_0.0001_60_rich_1.0.json`, `V3/plastic-sum-f1-1e4.out`.

### 81. plastic-bank, a bank of separate writes chosen by a hidden-state key (first version)

- **ID and time:** 81. `plastic-bank`: 2026-11-05T09:17:12-06:00 to 09:43:15, OK.
- **Registered in:** exp 18 Amendment 16 (08:18:09).
- **Construction:**
  - `probe_plastic.py --out V3/plastic --bank late,0.003,60,rich,0.1 --writes 40` (queue 29).
  - Each of 40 facts keeps its own sparse write: layers 28-35, rate 3e-3, fraction .1, 60 steps, rich rows.
  - Key: the hidden state at the write's first layer, averaged over the prompt. The best match above a threshold is applied, otherwise nothing.
  - Threshold: the 95th percentile of scores on 20 unseen events' questions and the unrelated questions.
  - Reads:
    - oracle choice
    - choice by key
    - the key-chosen fact placed in context
    - key accuracy per read
    - unrelated right, and firing on unrelated questions
    - stored words in unseen events' replies
- **Registered predictions:** Amendment 16:
  - Key accuracy .70-.95 on para and infer, lower on use and the statements.
  - End-to-end para .60-.85.
  - Unrelated at least 8/10.
- **Outcome** (raw `V3/plastic/bank-late_0.003_60_rich_0.1.json`):

  | Read | para | infer | use | true | false |
  |---|---|---|---|---|---|
  | oracle | .95 | .775 | .375 | .475 | .575 |
  | key top-1 accuracy | .975 | .80 | .675 | .575 | .60 |
  | key with threshold, end to end | .375 | 0 | 0 | not recorded | not recorded |
  | key-chosen fact in context | .25 | 0 | 0 | not recorded | not recorded |

  - Scores were all near .997; the threshold was .999.
  - Unrelated 10/10; key applied on 0/10 unrelated.
  - Unseen events with a stored word: 3/20 (raw only, not in the README).
  - Predictions:
    - Key accuracy .70-.95: para not met (.975), infer met (.80).
    - End-to-end para .60-.85: not met (.375).
    - Unrelated ≥ 8/10: met.
  - Raw check: matches Amendment 17.
- **Status:** superseded by entry 82. Amendment 17 records that the key was badly scaled: the mean included the shared prompt, and the threshold sat above the right matches. Para is inflated (Amendment 24 item 1); the true/false items carry cues (item 2).
- **Artifacts:** `V3/plastic/bank-late_0.003_60_rich_0.1.json`, `V3/plastic-bank.out`, `V3/queue29.log`.

### 82. plastic-bank2, bank rerun with a centred question-token key

- **ID and time:** 82. `plastic-bank2`: 2026-11-05T09:47:59-06:00 to 10:16:11, END 0.
- **Registered in:** exp 18 Amendment 17 (09:47:59), before reading it.
- **Construction:**
  - Launched by hand; the command line is not recorded. Output is in `V3/plastic2/`.
  - Writes as entry 81 (40 facts). The bank was saved as `.pt`.
  - Key: over the question's own tokens, centred by removing what all stored keys share.
  - Threshold from half of the unseen events; false firing measured on the other half.
  - Added arms: top-1 with no threshold, and top-1 by word overlap.
- **Registered predictions:** Amendment 17:
  - Top-1 accuracy para ≥ .90.
  - End-to-end para .75-.90, infer .50-.75.
  - The word-overlap key at least as good on para.
- **Outcome** (raw `V3/plastic2/bank-late_0.003_60_rich_0.1.json`):

  | Read | para | infer | use | true | false |
  |---|---|---|---|---|---|
  | top-1 accuracy, hidden key | 1.00 | 1.00 | .95 | 1.00 | 1.00 |
  | top-1 accuracy, word overlap | 1.00 | .775 | .75 | 1.00 | 1.00 |
  | end to end, hidden key, no threshold | .95 | .775 | .35 | .475 | .575 |
  | oracle | .95 | .775 | .375 | .475 | .575 |
  | end to end, word key | .95 | .725 | .35 | .475 | .575 |
  | end to end, hidden key with threshold | .70 | .225 | not recorded | not recorded | not recorded |
  | in context (seed 260971, entry 63) | .833 | .950 | .933 | 1.000 | .800 |

  - Threshold: right-match median .339 against false p95 .436. It fires on 30% of right matches at 10% false.
  - Unseen events with a stored word: 1/10 (raw only, not in the README).
  - Predictions:
    - Top-1 ≥ .90: met.
    - para .75-.90: not met (.95, above).
    - infer .50-.75: not met (.775, above).
    - Word key tie on para: met.
  - Raw check: matches Amendment 18.
- **Status:** valid. Para is inflated (Amendment 24 item 1; para .95 above in-context .833 is the case the review cites). The true/false items carry cues (item 2).
- **Artifacts:** `V3/plastic2/bank-late_0.003_60_rich_0.1.json`, `V3/plastic2/bank-late_0.003_60_rich_0.1.pt`, `V3/plastic-bank2.out`.

### 83. probe-key, key capacity and always-on application

- **ID and time:** 83. `probe-key`: 2026-11-05T10:18:11-06:00 to 10:23:19, END 0.
- **Registered in:** exp 18 Amendment 18 (10:18:11).
- **Construction:**
  - `scripts/v4/probe_key.py --out V3/probe-key --bank <saved bank>`, launched by hand. The bank path passed is not recorded.
  - Capacity: top-1 at 40, 200, 1,000 and 3,000 stored events, hidden key against word overlap; keys only.
  - Always-on: the best match applied with no threshold, with 40 written. Reads: 20 unrelated questions, plain against always-on; 60 never-written events checked for a stored word.
- **Registered predictions:** Amendment 18:
  - Hidden para and infer ≥ .80 at 1,000, falling at 3,000.
  - Unrelated ≥ 17/20.
  - False memory on 30-60% of unseen questions.
- **Outcome** (raw `V3/probe-key/key.json`; query sets per size n = 40, 46, 93, 150):

  | Size | para hidden / word | infer | use | true | false |
  |---|---|---|---|---|---|
  | 200 | 1.00 / 1.00 | .978 / .783 | .761 / .717 | .978 / 1.00 | 1.00 / 1.00 |
  | 1,000 | .989 / 1.00 | .892 / .763 | .527 / .731 | .892 / .989 | .914 / 1.00 |
  | 3,000 | .913 / .973 | .820 / .727 | .400 / .687 | .773 / .960 | .753 / .967 |

  - Always-on, 40 written: unrelated 20/20 with and without.
  - Unseen events with a stored word: 41/60, against 0/60 with no memory.
  - Predictions:
    - ≥ .80 at 1,000: met.
    - Falling at 3,000: met.
    - Unrelated ≥ 17/20: met.
    - False memory 30-60%: not met (68%, above).
  - Raw check: matches Amendment 19.
- **Status:** valid. All events share templates and invented names (Amendment 18).
- **Artifacts:** `V3/probe-key/key.json`, `V3/probe-key.out`.

### 84. distil, in-context behaviour distilled into the write

- **ID and time:** 84. `distil`: 2026-11-05T10:51:40-06:00 to 11:46:39, END 0.
- **Registered in:** exp 18 Amendment 20 (10:51:40).
- **Construction:**
  - `probe_plastic.py --out V3/plastic2 --writes 24 --distil late,0.003,60,0.1`. Launched by hand; the exact command is not recorded.
  - A fresh sparse write per fact: fraction .1, rate 3e-3, 60 steps, layers 28-35.
  - Targets: the frozen model's own replies, with the fact in context, to a battery whose wording differs from the reads (questions, yes/no checks with the right and three wrong values, sentence requests).
  - Arm distil-swap adds base replies about entities never met. Keep rows as before.
  - 24 events. Reads as before, plus false memory (the write applied to the paraphrase about an unmet entity) and unrelated.
- **Registered predictions:** Amendment 20:
  - use .50-.75.
  - true and false at most .10-.20 above floor.
  - swap brings false memory below 25% from about 68%, at a small cost to para.
- **Outcome** (raw `V3/plastic2/distil-late_0.003_60_0.1.json`):

  | Arm | trained | para | infer | use | true | false | d | false memory /24 | unrelated /24 |
  |---|---|---|---|---|---|---|---|---|---|
  | distil | 1.00 | .833 | .542 | .542 | .375 | .667 | .042 | 13 | 24 |
  | distil-swap | 1.00 | .542 | .417 | .375 | .375 | .667 | .042 | 5 | 24 |

  - Comparators from Amendment 21: hand rows d .05; floor d .017; in context d .80.
  - Predictions:
    - use .50-.75: met (distil).
    - true/false near floor: met (d .04).
    - swap false memory < 25%: met (5/24).
    - Small para cost: not met (.833 to .542).
  - Raw check: matches Amendment 21.
- **Status:** valid. The true/false items carry cues (Amendment 24 item 2). Amendment 24 item 1 records that this arm trains no paraphrase question about the fact itself.
- **Artifacts:** `V3/plastic2/distil-late_0.003_60_0.1.json`, `V3/distil.out`.

### 85. judge-late, practised judgment at layers 28-35

- **ID and time:** 85. `judge-late`: 2026-11-05T11:47:51-06:00 to 12:17:52, OK.
- **Registered in:** exp 18 Amendment 21 (11:47:51).
- **Construction:**
  - `probe_plastic.py --out V3/plastic2 --writes 24 --judge --distil late,0.003,60,0.1` (queue 30).
  - The write practises statements in the exact form read later: the true one plus three other wrong values, with the model's in-context replies as targets.
  - Read on a held-out wrong value. 24 events, layers 28-35.
- **Registered predictions:** Amendment 21: late d .10-.40.
- **Outcome** (raw `V3/plastic2/judge-late_0.003_60_0.1.json`):
  - trained 1.00, para .708, infer .542, use .542, true 1.00, false .625; d .625.
  - False memory 11/24; unrelated 24/24.
  - Interim at 18 of 24 events (Amendment 22): true 1.00, false .667.
  - Prediction d .10-.40: not met (.625).
  - Raw check: matches Amendment 23.
- **Status:** superseded by entry 91 (judge-seed7). Reasons:
  - The true statement was trained verbatim (Amendment 22).
  - The judgment items carry surface cues (Amendment 24 item 2), fixed in Amendment 25.
- **Artifacts:** `V3/plastic2/judge-late_0.003_60_0.1.json`, `V3/judge-late.out`, `V3/queue30.log`.

### 86. judge-mid, practised judgment at layers 12-23

- **ID and time:** 86. `judge-mid`: 2026-11-05T12:17:52-06:00 to 13:05:24, OK.
- **Registered in:** exp 18 Amendment 21.
- **Construction:** as entry 85, with `--distil mid,0.003,60,0.1` (layers 12-23).
- **Registered predictions:** Amendment 21: if mid layers lift d well above late, locus matters. There is no numeric range for mid.
- **Outcome** (raw `V3/plastic2/judge-mid_0.003_60_0.1.json`):
  - trained 1.00, para .792, infer .792, use .833, true 1.00, false .417; d .417.
  - False memory 17/24; unrelated 24/24.
  - Prediction: mid d (.417) not above late d (.625).
  - Raw check: matches Amendment 23.
- **Status:** superseded, for the same reasons as entry 85. No mid-layer judge rerun with clean items is recorded.
- **Artifacts:** `V3/plastic2/judge-mid_0.003_60_0.1.json`, `V3/judge-mid.out`.

### 87. judge-reworded, late judge arm with reworded statements

- **ID and time:** 87. `judge-reworded`: 2026-11-05T13:05:25-06:00 to 13:35:46, OK.
- **Registered in:** exp 18 Amendment 22 (12:47:44), before running.
- **Construction:**
  - As entry 85 (`--out V3/plastic3`, queue 31).
  - Two more reads: a reworded true statement, and a reworded statement with another wrong value, in a form never trained.
- **Registered predictions:** Amendment 22: d on the reworded pair .10-.40, well below the verbatim pair.
- **Outcome** (raw `V3/plastic3/judge-late_0.003_60_0.1.json`):
  - The standard reads reproduce entry 85 exactly.
  - Reworded: true2 .583, false2 .875, d .458.
  - Reworded d by kind (n = 6 each, Amendment 24 item 2): path .333, reason .833, owner .667, assay 0.
  - References reported in Amendment 23: no memory d -.042; in context d .708. These came from a scratchpad script and are not saved with the run (Amendment 24 item 2), so they were not checked.
  - Prediction d .10-.40: not met (.458).
  - Raw check: store values and per-kind d recomputed; they match.
- **Status:** superseded by entry 91. Amendment 24 item 2:
  - Owner false statements carry a lower-case name.
  - Reason items got wrong values of the form x_suite.
  - Without the cued kinds, d is about .33.
  - The references are unsaved.
  - Amendment 24 item 5: the reproduction of entry 85 is determinism, not replication.
- **Artifacts:** `V3/plastic3/judge-late_0.003_60_0.1.json`, `V3/judge-reworded.out`, `V3/queue31.log`.

### 88. combined-bank, the combined store (seed 260971, old items)

- **ID and time:** 88. `combined-bank`: 2026-11-05T13:48:15-06:00 to 15:28:34, OK.
- **Registered in:** exp 18 Amendment 23 (13:48:15). Amendment 25 (14:18:11) notes that it was running on the old items.
- **Construction:**
  - `probe_plastic.py --out V3/combined --bank mid,0.003,60,teach,0.1 --writes 40` (queue 32).
  - 40 separate sparse writes at layers 12-23, rate 3e-3, fraction .1, 60 steps.
  - Rows:
    - the model's in-context replies to the battery and same-form statements
    - its plain replies about unmet entities
    - keep rows
  - Key: the hidden state at layer 12 over the question's tokens, centred. Top-1 with no threshold, and with the threshold from half of the unseen events.
- **Registered predictions:** Amendment 23:
  - Oracle para .60-.75, use .65-.80.
  - Key top-1 within .05 of oracle.
  - False memory on unseen events 20-40% with always-on.
  - Unrelated ≥ 18/20.
- **Outcome** (raw `V3/combined/bank-mid_0.003_60_teach_0.1.json`):

  | Read | para | infer | use | true | false |
  |---|---|---|---|---|---|
  | oracle | .20 | .55 | .45 | 1.00 | .625 |
  | key top-1 | .20 | .55 | .20 | not recorded | not recorded |
  | word key | .20 | .525 | .325 | not recorded | not recorded |
  | key accuracy | 1.00 | .875 | .375 | not recorded | not recorded |

  - With the threshold: unseen events with a stored word 0/10; unrelated 10/10. The threshold fired on 16.5% of right matches.
  - Predictions:
    - Oracle para: not met.
    - Use: not met.
    - Key within .05: not met (use .20 against .45).
    - False memory with always-on: not recorded.
    - Unrelated: 10/10 recorded (the registration counted out of 20).
  - Raw check: matches Amendment 26.
- **Status:** superseded by entry 90. Amendment 26 records two design faults:
  - The unmet-entity rows used the paraphrase question's template.
  - A layer-12 key finds use questions poorly.

  The true/false values use the old cued items (Amendment 25).
- **Artifacts:** `V3/combined/bank-mid_0.003_60_teach_0.1.json`, `V3/combined/bank-mid_0.003_60_teach_0.1.pt`, `V3/combined-bank.out`, `V3/queue32.log`.

### 89. combined-seed7, replication launch with the old faults (stopped)

- **ID and time:** 89. `combined-seed7`: START 2026-11-05T15:28:34-06:00. No end marker. The next run started at 15:47:54.
- **Registered in:** exp 18 Amendment 25, item (a).
- **Construction:** as entry 88, with `--seed 7` (queue 33). Amendment 26 says this run "had just started with the same faults". Which item version it used is not recorded.
- **Registered predictions:** Amendment 25: combined use within .10 of the first run.
- **Outcome:** none. `V3/combined-seed7.out` is empty.
- **Status:** void. Stopped by hand because of the design faults in Amendment 26; this was not a stop under the early-stop rule. Superseded by entry 90.
- **Artifacts:** `V3/combined-seed7.out` (empty).

### 90. combined-fixed-seed7, the fixed combined store on seed 7

- **ID and time:** 90. `combined-fixed-seed7`: 2026-11-05T15:47:54-06:00 to 17:27:14, OK.
- **Registered in:** exp 18 Amendment 26 (15:47:54), with the fixes registered before rerunning; prediction carried from Amendment 23.
- **Construction:**
  - `probe_plastic.py --out V3/combined-s7 --seed 7 --key-layer 28 ...` (queue 34).
  - 40 new events, seed 7. Writes at layers 12-23 with taught rows; the unmet-entity rows use the third write question's template. Key at layer 28.
  - Fixed items from Amendment 25.
- **Registered predictions:**
  - Amendment 23: oracle para .60-.75, use .65-.80; key within .05 of oracle; false memory on unseen events 20-40%; unrelated ≥ 18/20.
  - Amendment 25: use within .10 of the first run.
- **Outcome** (raw `V3/combined-s7/bank-mid_0.003_60_teach_0.1.json`):

  | Read | para | infer | use | true | false |
  |---|---|---|---|---|---|
  | key accuracy, hidden | 1.00 | 1.00 | .925 | 1.00 | .975 |
  | key accuracy, word | 1.00 | .775 | .75 | 1.00 | 1.00 |
  | oracle | .60 | .575 | .575 | 1.00 | .60 |
  | key top-1 | .60 | .575 | .575 | 1.00 | .575 |
  | word key | .60 | .525 | .375 | not recorded | not recorded |
  | key with threshold | .425 | .10 | 0 | not recorded | not recorded |

  - The threshold fires on 24.5% of right matches.
  - With the threshold: unseen events with a stored word 1/10; unrelated 10/10.
  - Oracle d = .60. The true statement is trained verbatim; the false value is held out.
  - Predictions:
    - Oracle para .60-.75: met (at the floor).
    - Use .65-.80: not met (.575).
    - Key within .05: met.
    - Use within .10 of entry 88 (Amendment 25): scored per arm in correction C6. Oracle not met (.45 to .575, +.125).
    - False memory with always-on: not recorded.
  - Raw check: matches Amendment 28.
- **Status:** valid. The saved bank is the input to entries 97-101 and 102.
- **Artifacts:** `V3/combined-s7/bank-mid_0.003_60_teach_0.1.json`, `V3/combined-s7/bank-mid_0.003_60_teach_0.1.pt`, `V3/combined-fixed-seed7.out`, `V3/queue34.log`.

### 91. judge-seed7, judgment replication with clean items

- **ID and time:** 91. `judge-seed7`: 2026-11-05T17:27:14-06:00 to 17:58:18, OK.
- **Registered in:** exp 18 Amendment 25, item (b).
- **Construction:**
  - `probe_plastic.py --out V3/judge-s7 --seed 7 --writes 24 --judge --distil late,0.003,60,0.1` (queue 34).
  - As entry 87 with the fixed items: same-kind wrong values, capitalized owner names, trained wrong values from offsets other than the read ones. 24 events of seed 7.
- **Registered predictions:** Amendment 25: clean reworded d .15-.40, against in-context about .70.
- **Outcome** (raw `V3/judge-s7/judge-late_0.003_60_0.1.json`; references in entry 92):
  - trained .958, para .708, infer .583, use .625.
  - true 1.00, false .75, d .75.
  - Reworded: true2 .583, false2 .833, d .417.
  - False memory 12/24; unrelated 24/24.
  - Prediction d .15-.40: not met (.417, above).
  - Raw check: matches Amendment 29 (trained .958 is not stated in the README).
- **Status:** valid. It supersedes entries 85 and 87 as the judgment read.
- **Artifacts:** `V3/judge-s7/judge-late_0.003_60_0.1.json`, `V3/judge-seed7.out`.

### 92. judge-refs-seed7, saved no-memory and in-context references

- **ID and time:** 92. `judge-refs-seed7`: 2026-11-05T17:58:18-06:00 to 17:58:40, OK. `QUEUE34-DONE`.
- **Registered in:** exp 18 Amendment 25, item (b) ("also saves the no-memory and in-context reference reads to file").
- **Construction:** `scripts/v4/probe_refs.py --out V3/judge-s7 --seed 7`. The same 24 seed-7 judgment items, read with no memory (floor) and with the fact in context.
- **Registered predictions:** none of its own (in-context about .70 is the reference in Amendment 25).
- **Outcome** (raw `V3/judge-s7/refs.json`):

  | Reference | true | false | d | true2 | false2 | reworded d |
  |---|---|---|---|---|---|---|
  | floor | .5 | .5 | .00 | .208 | .833 | .041 |
  | in context | 1.0 | .833 | .833 | 1.0 | .792 | .792 |

  - Raw check: matches Amendment 29 (README "reworded d .04" for the floor).
- **Status:** valid.
- **Artifacts:** `V3/judge-s7/refs.json`, `V3/judge-refs-seed7.out`.

### 93. repair-gates, first launch (crashed)

- **ID and time:** 93. `repair-gates`: 2026-11-05T17:58:40-06:00 to 18:03:52, FAILED (queue 35).
- **Registered in:** exp 18 Amendment 27 (16:43:45), before running; design D1 in `REPO/docs/reviews/2026-11-05-uplift-test-designs.md`.
- **Construction:**
  - Command: `nice -n 5 $PY -B -m scripts.v4.repair.gates --run --arms B2,O,O-loc --seeds 0,1,2`. Harness `REPO/scripts/v4/repair/` (31 tests pass).
  - Screen: 60 real Django fix commits dated 2025-02-15 to 2025-05-23. Each task gives the parent snapshot and the failing tests.
  - Success: the failing and hidden tests pass with no new regressions, judged by a checksummed read-only runner. Static checks reject patches that touch tests, the runner, or anything outside `django/`.
  - Sandbox: bubblewrap with no network.
  - Model: Qwen3-8B in fast mode, 512 tokens per reply, window 12,288, 30 turns (`gates.py` header: MAX_TOKENS 512, WINDOW 12288, ORACLE_K 3). Precision is not recorded in the README.
  - Arms:
    - B2: tools only
    - O: plus the message and diff of the 3 earlier fixes sharing the most gold files
    - O-loc: plus only the gold file paths
- **Registered predictions:** see entries 95 and 96.
- **Outcome:** none. Amendment 29 records the cause: the agent passed an absolute sandbox path to the git log tool, and the tool's error was not caught. That was fixed by making paths relative and returning tool errors to the agent as text.
- **Status:** crashed; restarted as entry 94. This launch's console output was overwritten, since `V3/repair-gates.out` holds only the second launch.
- **Artifacts:** `V3/queue35.log`, `V3/markers.log`.

### 94. repair-gates, second launch (void: edit interface)

- **ID and time:** 94. `repair-gates`: START 2026-11-05T18:19:35-06:00. There is no end marker; `V3/repair-gates.out` was last written at 19:18:27. The run was stopped by hand before repair-check started at 19:20:32.
- **Registered in:** exp 18 Amendment 27; restart recorded in Amendment 29 (18:19:35).
- **Construction:** as entry 93, after the path fix. Edits used the format `edit <path>`, then OLD, a line `=======`, then NEW.
- **Registered predictions:** as entries 95 and 96.
- **Outcome:**
  - README (Amendment 30): "B2 seeds 0 and 1, O and O-loc seed 0 all scored 0/60". About 490 O-loc edits were rejected for format; "13 records had any patch at all".
  - Raw, recomputed from `V3/repair/gates-bad-edit/*.jsonl` (60 records per file):

    | File | success | records with a diff | f2p passed / total | ends | edit commands (format error / text not found / applied) |
    |---|---|---|---|---|---|
    | B2_s0 | 0 | 5 | 0 / 181 | submit 35, turns 23, escalate 2 | 828 (584 / 232 / 12) |
    | B2_s1 | 1 | 7 | 1 / 178 | submit 33, turns 23, escalate 4 | 729 (475 / 236 / 18) |
    | O_s0 | 2 | 7 | 3 / 183 | submit 25, turns 35 | 1,108 (840 / 261 / 7) |
    | O-loc_s0 | 1 | 13 | 1 / 180 | submit 51, turns 7, escalate 2 | 490 (290 / 165 / 35) |

  - The README and raw values differ on solved counts, patch counts and rejections; see "Discrepancies found while compiling", items 1-3.
- **Status:** void (Amendment 30): the zeros measure the edit interface. Results were moved to `repair/gates-bad-edit/`. The run was stopped by hand, not under the early-stop rule. After the fix (a `replace PATH START END` tool), it was superseded by entries 95 and 96.
- **Artifacts:** `V3/repair/gates-bad-edit/B2_s0.jsonl`, `B2_s1.jsonl`, `O_s0.jsonl`, `O-loc_s0.jsonl`, `V3/repair-gates.out`.

### 95. repair-check, B2 seed 0 with the replace tool (competence gate)

- **ID and time:** 95. `repair-check`: 2026-11-05T19:20:32-06:00 to 19:35:49, END 0.
- **Registered in:** exp 18 Amendment 27 (gates); scope set by Amendment 30 (19:20:32): "B2 at seed 0 only, as a check that patches now land, before the full gates".
- **Construction:** as entry 93, with the `replace` tool, arm B2, seed 0. Launched by hand; the exact command is not recorded.
- **Registered predictions:**
  - Amendment 27: B2 5-20%, likely failing competence.
  - Gate: B2 solves 15-70% of the screen.
- **Outcome** (raw `V3/repair/gates/B2_s0.jsonl`, and the summary printed in `V3/repair-check.out`):
  - Solved 1/60 (B2 .0167).
  - 33/60 left a patch. Failing tests passed: 2 of 109.
  - Ends: submit 31, turns 16, escalate 13. Entries in `score.rejected`, summed over records: 9.
  - G1_pass false.
  - Predictions: B2 5-20%, not met (1.7%). Competence gate 15-70%, not met.
  - Raw check: matches Amendment 31.
- **Status:** valid.
- **Artifacts:** `V3/repair/gates/B2_s0.jsonl`, `V3/repair/gates/plan.json`, `V3/repair-check.out`.

### 96. repair-oracle, O and O-loc seed 0 (headroom gate)

- **ID and time:** 96. `repair-oracle`: 2026-11-05T19:47:36-06:00 to 20:17:23, END 0.
- **Registered in:** exp 18 Amendment 27; run decided in Amendment 31 (19:47:36).
- **Construction:** as entry 95, with arms O and O-loc, seed 0. Launched by hand; the exact command is not recorded.
- **Registered predictions:**
  - Amendment 27: O minus B2 +3 to +12 points; O-loc between them.
  - Gate: O minus B2 ≥ 8 points.
- **Outcome** (raw `V3/repair/gates/O_s0.jsonl`, `O-loc_s0.jsonl`, `summary.json`):

  | Arm | Solved | Records with a diff | f2p passed / total | Ends |
  |---|---|---|---|---|
  | B2 (entry 95) | 1/60 | 33 | 2 / 109 | submit 31, turns 16, escalate 13 |
  | O | 1/60 | 44 | 4 / 176 | submit 40, turns 17, escalate 3 |
  | O-loc | 2/60 | 52 | 3 / 166 | submit 46, escalate 12, turns 2 |

  - `summary.json` (written by this run): O .0167, O-loc .0333, B2 null, G2_headroom null, G2_pass false.
  - Headroom O − B2 = 0.
  - Predictions: O − B2 +3 to +12, not met. O-loc between, not met (above both). Headroom gate, not met.
  - Raw check: matches Amendment 32. Amendment 32 notes that the failing-test totals differ between arms (109, 176, 166), which the raw files confirm.
- **Status:** valid.
- **Artifacts:** `V3/repair/gates/O_s0.jsonl`, `V3/repair/gates/O-loc_s0.jsonl`, `V3/repair/gates/summary.json`, `V3/repair-oracle.out`.

### 97. consolidate, sleep from the fast bank into one slow adapter (3 passes, two teachers)

- **ID and time:** 97. `consolidate`: 2026-11-05T20:18:23-06:00 to 20:32:54, END 0.
- **Registered in:** exp 18 Amendment 33 (20:18:23).
- **Construction:**
  - `probe_plastic.py --consolidate <seed-7 bank .pt> --seed 7 --out V3/combined-s7`, with the defaults `--epochs 3 --rate 1e-4 --teachers bank-teacher context-teacher`. Launched by hand; the exact command is not recorded.
  - Input: the seed-7 bank of 40 facts from entry 90.
  - One fresh dense LoRA at layers 12-23, rate 1e-4, three shuffled passes, trained jointly on the battery plus same-form statements. Keep rows are interleaved. 744 rows.
  - Teachers: the bank (each fact's write applied), or context (the fact in context).
  - Read with no bank and nothing in context: standard reads, reworded judgment, unrelated, and stored words on 20 unseen events.
- **Registered predictions:**
  - Architecture review: para ≥ .80; context teacher as good as bank teacher.
  - README author: para .50-.80; use .40-.60; reworded d .20-.45; unrelated ≥ 9/10; false memory on unseen 20-60%; context teacher ≥ bank teacher.
- **Outcome** (raw `V3/combined-s7/consolidate.json`; the two teachers gave identical values):

  | Teacher | trained | para | infer | use | true | false | d | true2 | false2 | reworded d | unrelated | unseen with stored word |
  |---|---|---|---|---|---|---|---|---|---|---|---|---|
  | bank | .75 | .625 | .725 | .475 | .25 | .75 | .00 | .075 | .875 | -.05 | 10/10 | 10/20 |
  | context | .75 | .625 | .725 | .475 | .25 | .75 | .00 | .075 | .875 | -.05 | 10/10 | 10/20 |

  - Predictions:
    - Review para ≥ .80: not met.
    - README author:
      - para: met.
      - use: met.
      - reworded d: not met.
      - unrelated: met.
      - false memory (50%): met.
      - context ≥ bank: met (equal).
  - Raw check: matches Amendment 34; the row count is from `consolidate.out`.
- **Status:** valid for the slow-adapter reads. The two-teacher contrast is void by construction (Amendment 34): the bank was distilled from context replies on these same prompts.
- **Artifacts:** `V3/combined-s7/consolidate.json`, `V3/consolidate.out`.

### 98. consolidate2, sleep at 6 passes and rate 3e-4

- **ID and time:** 98. `consolidate2`: 2026-11-05T20:48:39-06:00 to 21:02:05, END 0.
- **Registered in:** exp 18 Amendment 34 (20:48:39).
- **Construction:** as entry 97, with context teacher only, `--epochs 6 --rate 3e-4`. 744 rows. Launched by hand.
- **Registered predictions:** README author (Amendment 34): recall up by up to .15; d under .20; unrelated ≥ 9/10.
- **Outcome** (raw `V3/combined-s7/consolidate-e6-r0.0003.json`):
  - trained .025, para .025, infer 0, use 0.
  - true .325, false .675; true2 .275, false2 .80.
  - Unrelated 0/10; stored word on 4/20 unseen events.
  - Predictions: recall, not met. d < .20, met (d .00). Unrelated, not met.
  - Raw check: matches Amendment 35.
- **Status:** valid.
- **Artifacts:** `V3/combined-s7/consolidate-e6-r0.0003.json`, `V3/consolidate2.out`.

### 99. consolidate3, sleep at 6 passes and rate 1e-4

- **ID and time:** 99. `consolidate3`: 2026-11-05T21:17:34-06:00 to 21:30:42, END 0.
- **Registered in:** exp 18 Amendment 35 (21:17:34).
- **Construction:** as entry 98, with `--epochs 6 --rate 1e-4`. 744 rows. Launched by hand.
- **Registered predictions:** README author (Amendment 35): recall within .10 of the 3-pass result; d under .20; unrelated ≥ 9/10.
- **Outcome** (raw `V3/combined-s7/consolidate-e6-r0.0001.run1.json`):
  - trained .90, para .725, infer .85, use .725.
  - true .25, false .75, d .00; true2 .05, false2 .975, reworded d .025.
  - Unrelated 10/10; stored word on 8/20 unseen.
  - Predictions:
    - Recall within .10: not met (para +.10, infer +.125, use +.25).
    - d < .20: met.
    - Unrelated: met.
  - Raw check: matches Amendment 36.
- **Status:** valid. Its output file was renamed `.run1.json` (file time 22:17) when entry 101 rewrote `consolidate-e6-r0.0001.json`.
- **Artifacts:** `V3/combined-s7/consolidate-e6-r0.0001.run1.json`, `V3/consolidate3.out`.

### 100. consolidate4, balanced sleep (three true repeats to three false)

- **ID and time:** 100. `consolidate4`: 2026-11-05T21:48:09-06:00 to 22:02:11, END 0.
- **Registered in:** exp 18 Amendment 36 (21:48:09).
- **Construction:** as entry 99, with `--balanced`. 824 rows. Launched by hand.
- **Registered predictions:** README author (Amendment 36): true ≥ .60 with false ≥ .60 (d ≥ .20); recall unchanged within .05.
- **Outcome** (raw `V3/combined-s7/consolidate-e6-r0.0001-balanced.json`):
  - trained .90, para .75, infer .725, use .30.
  - true 1.00, false .00, d .00; true2 1.00, false2 .00.
  - Unrelated 10/10; stored word on 8/20 unseen.
  - Predictions:
    - true and false ≥ .60: not met.
    - Recall within .05: para met (+.025); infer not met (-.125); use not met (-.425).
  - Raw check: matches Amendment 37.
- **Status:** valid.
- **Artifacts:** `V3/combined-s7/consolidate-e6-r0.0001-balanced.json`, `V3/consolidate4.out`.

### 101. consolidate5, rerun of the 6-pass, 1e-4 sleep, saving the slow adapter

- **ID and time:** 101. `consolidate5` ("rerun of A36 saving slow adapter"): 2026-11-05T22:17:50-06:00 to 22:31:20, END 0.
- **Registered in:** CAMPAIGN 22:17:52; needed by the test registered in exp 18 Amendment 38 (22:26:55).
- **Construction:** as entry 99, now saving the adapter. 744 rows. Launched by hand.
- **Registered predictions:** none of its own.
- **Outcome** (raw `V3/combined-s7/consolidate-e6-r0.0001.json`):
  - trained .90, para .725, infer .85, use .725, true .25, false .75, true2 .05, false2 .975.
  - Unrelated 10/10; stored word on 8/20.
  - Identical to entry 99, as Amendment 39 states.
  - Raw check: performed.
- **Status:** valid.
- **Artifacts:** `V3/combined-s7/consolidate-e6-r0.0001.json`, `V3/combined-s7/slow-context-teacher-e6-r0.0001.pt`, `V3/consolidate5.out`.

### 102. recollect, judgment read without training (asked, margin, likely, recollect)

- **ID and time:** 102. `recollect`: 2026-11-05T22:31:35-06:00 to 22:36:15, END 0.
- **Registered in:** exp 18 Amendment 38 (22:26:55).
- **Construction:**
  - `scripts/v4/probe_recollect.py --seed 7 --slow <entry 101 adapter> --bank <entry 90 bank>`, cue general. Launched by hand; the exact command is not recorded.
  - Cells:
    - floor (base)
    - context (fact in context)
    - fast bank (each fact's own write; oracle choice)
    - slow adapter
  - Each of the 40 facts is judged against two same-kind lures, in trained and reworded forms:
    - conjunction lure: the value of `events[(i+4)%40]`
    - novel lure: the value of `events[40+i%20]`. The README calls it "never stored". Correction C1: for facts 20-39 it is that fact's own offset-20 trained wrong value.
  - Reads:
    - asked: the one-word reply.
    - margin: is the true-minus-false logit higher for the true statement than for the lure (paired)?
    - likely: is the true sentence more likely than the lure as the reply to "What do you know about X?"
    - recollect: the model answers that cue, then judges with its own reply as a note.
- **Registered predictions** (slow adapter, reworded form unless stated):
  - Integration review: likely ≥ .70.
  - Biology review: recollect d on conjunction lures ≥ .45. Falsified if d stays under .25 while recollections are ≥ 60% correct.
  - README author:
    - likely .75-.90
    - margin .55-.75
    - recollect d .30-.55
    - conjunction lures harder than novel by ≥ .05 on likely
    - floor about .50 on margin and likely
    - the bank at least as good as the slow adapter on every read
- **Outcome** (raw `V3/combined-s7/recollect-s7.json`; the table is Amendment 39's; unpaired AUCs were computed afterwards from the saved scores):

  | Cell | asked d (trained / reworded) | margin, paired | likely, paired | likely AUC unpaired, conj / novel | gain over base AUC, conj / novel | recollect d |
  |---|---|---|---|---|---|---|
  | floor | .03 / .00 | .40-.48 | .50-.60 | n/a | n/a | .00-.08 |
  | context | .75-.80 / .60-.63 | 1.00 | 1.00 | 1.00 / 1.00 | .95-1.0 / .94-1.0 | n/a |
  | fast bank | .63-.68 / .18-.20 | .70-.98 | .95-1.00 | .81-.84 / .81-.84 | .89-.97 / .88-.96 | .50-.53 / .40-.43 |
  | slow adapter | .00 / .00 | .28-.50 | .88-1.00 | .68-.81 / .93-.99 | .65-.71 / .90-.91 | .00-.03 |

  - Slow-adapter mean true-minus-false logit for true / conjunction / novel:
    - trained: -.32 / -.32 / -.37 (raw -.316 / -.322 / -.372)
    - reworded: -.68 / -.67 / -.70 (raw -.675 / -.672 / -.697)
  - Recall hit through the general cue: slow .25, bank .33.
  - Predictions:
    - Integration review likely ≥ .70: met.
    - Biology review: does not apply (recollections 25% correct).
    - README author:
      - likely .75-.90: above the range in three of four cells.
      - margin: not met.
      - recollect d: not met.
      - conjunction harder: met unpaired; paired only in the reworded form.
      - floor about .5: met.
      - bank ≥ slow: met except on unpaired novel lures.
  - Raw check: summaries, margins and likely AUCs match.
- **Status:** valid. Construction corrections C1 (lure values overlap the trained wrong values) and C5 (d is H − FA) apply.
- **Artifacts:** `V3/combined-s7/recollect-s7.json`, `V3/recollect.out`.

### 103. recollect2, recall-then-compare through the attribute question; abstention by likelihood gain

- **ID and time:** 103. `recollect2`: 2026-11-05T22:48:47-06:00 to 22:51:10, END 0.
- **Registered in:** exp 18 Amendment 39 (22:48:47).
- **Construction:**
  - `probe_recollect.py --cue para`, slow adapter from entry 101; floor and slow cells only. Launched by hand.
  - The recollection answers the untrained question about the claimed attribute.
  - Abstention: claims giving a stored value to 20 never-met entities, scored by likelihood gain over base.
- **Registered predictions:**
  - Biology review's falsifier: d under .25 while recall hits ≥ .60.
  - README author: recall hit .65-.80; recollect d .30-.60 (trained form); conjunction no harder than novel within .10; abstention AUC .80-.95.
- **Outcome** (raw `V3/combined-s7/recollect-s7-para.json`):
  - Recall hit .725. Recollect d .00 in every cell. The verdict is 25% true in the trained form and 0% in the reworded form.
  - Abstention AUC, stored true claims against unseen-entity claims:

    | Form | Gain AUC | Raw likelihood AUC |
    |---|---|---|
    | trained | .736 | .816 |
    | reworded | .689 | .726 |

  - Mean gain in nats:

    | Form | true | conjunction lure | unseen entity with stored value |
    |---|---|---|---|
    | trained | 81.3 | 71.1 | 69.8 |
    | reworded | 59.0 | 49.9 | 47.9 |

  - Predictions:
    - Recall .65-.80: met.
    - d .30-.60: not met.
    - Conjunction within .10 of novel: met (both .00).
    - AUC .80-.95 on gain: not met.
    - Biology falsifier: triggers formally (Amendment 40).
  - Raw check: recomputed while compiling. The unseen likelihoods come from this file's `unseen` lists; the AUCs and mean gains match.
- **Status:** valid. Corrections C1, C5 and C7 (recall by kind) apply.
- **Artifacts:** `V3/combined-s7/recollect-s7-para.json`, `V3/recollect2.out`.

### 104. recollect3, diagnostics: slow adapter with the fact in context; base judges the slow recollection

- **ID and time:** 104. `recollect3`: 2026-11-05T23:18:19-06:00 to 23:20:30, END 0.
- **Registered in:** exp 18 Amendment 40 (23:18:19).
- **Construction:** `probe_recollect.py` with `--slow-context`, slow adapter from entry 101. Launched by hand.
  - (a) The slow adapter with the true fact in context.
  - (b) The slow adapter recalls; the base model, with the adapter off, judges against that recollection (`recollect_base`).
- **Registered predictions:** README author (Amendment 40):
  - (a) d under .20.
  - (b) d .35-.65 in the trained form, with conjunction lures no harder than novel within .10.
- **Outcome** (raw `V3/combined-s7/recollect-s7-base-judge.json`, keys `slow-context` and `slow`):
  - (a) Asked d .025 trained, .25 reworded. Margin 1.00 in every cell.
  - (b) d .225 in both forms and both lure types. The base says true to 67.5% of true claims (trained) and rejects 55% of lures. Recall is 72.5% correct.
  - Predictions:
    - (a) Met in the trained form; not met in the reworded form (.25).
    - (b) d .35-.65: not met. Conjunction within .10: met.
  - Raw check: matches Amendment 41.
- **Status:** valid. Corrections C1 and C5 apply.
- **Artifacts:** `V3/combined-s7/recollect-s7-base-judge.json`, `V3/recollect3.out`.

### 105. pairwise, sleep with a per-fact pairwise loss

- **ID and time:** 105. `pairwise`: 2026-11-05T23:48:54-06:00 to 2026-11-06T00:07:04, END 0.
- **Registered in:** exp 18 Amendment 41 (23:48:54).
- **Construction:**
  - `probe_plastic.py --consolidate <bank> --epochs 6 --rate 1e-4 --pairwise 1.0`, context teacher, seed 7. Launched by hand; the exact command is not recorded.
  - Same rows as entry 99, plus a per-fact loss at weight 1.0, four copies per fact per pass, interleaved: softplus(m_wrong − m_true), against each trained wrong statement at offsets 8, 16 and 20.
  - The README (Amendment 41) says the read lures (offset 4, offset 12, never-stored values) "are never trained".
    - Correction C1: for facts 20-39 the trained-form novel-lure statement is verbatim one of the wrong statements this loss trains against.
  - 904 rows. The slow adapter is saved.
- **Registered predictions:** README author (Amendment 41), for the standard reads: recall within .05 of Amendment 36; unrelated ≥ 9/10. The readout predictions are in entry 106.
- **Outcome** (raw `V3/combined-s7/consolidate-e6-r0.0001-pairwise1.json`):

  | read | value |
  |---|---|
  | trained | .875 |
  | para | .725 |
  | infer | .825 |
  | use | .725 |
  | true / false | .95 / .525 |
  | reworded true / false | .70 / .45 |
  | unrelated | 10/10 |
  | stored word in unseen events | 9/20 |

  - Predictions: recall within .05, met. Unrelated, met.
  - Raw check: matches Amendment 42.
- **Status:** valid. Correction C1 applies to the README's "never trained" wording.
- **Artifacts:** `V3/combined-s7/consolidate-e6-r0.0001-pairwise1.json`, `V3/combined-s7/slow-context-teacher-e6-r0.0001-pairwise1.pt`, `V3/pairwise.out`.

### 106. recollect4, readout on the pairwise-slept adapter

- **ID and time:** 106. `recollect4`: 2026-11-06T00:07:04-06:00 to 00:08:37, END 0.
- **Registered in:** exp 18 Amendment 41.
- **Construction:** the readout of entries 102-104 (asked, margin, likely, recall-then-compare with the slow adapter and with the base judging, abstention), on the entry 105 adapter, with no context. Launched by hand.
- **Registered predictions:**
  - README author (Amendment 41):
    - margin with no context ≥ .80 trained, ≥ .65 reworded
    - asked d ≥ .30 trained
    - likely unchanged within .05
    - conjunction-lure margin within .10 of novel-lure margin
  - Mechanisms review E2(a), as scored in Amendment 42: reworded d ≥ .30 with use ≥ .60.
- **Outcome** (raw `V3/combined-s7/recollect-s7-pairwise.json`):

  | Cell | asked d | margin, paired | likely |
  |---|---|---|---|
  | trained, conjunction lure | .425 | .85 | .925 |
  | trained, novel lure | .725 | 1.00 | 1.00 |
  | reworded, conjunction lure | .075 | .50 | .90 |
  | reworded, novel lure | .375 | .70 | 1.00 |

  - Unpaired margin AUC, true against conjunction / novel: .741 / .923 trained; .566 / .717 reworded.
  - Recall-then-compare, slow judging: d .30 (conjunction) and .575 (novel) trained; 0 and .375 reworded.
  - Base judging the recollection: d .25 trained, .20 reworded.
  - Abstention by likelihood gain: AUC .76 trained, .73 reworded (raw .760 / .731).
  - Predictions:
    - margin trained ≥ .80: met.
    - margin reworded ≥ .65: novel met (.70); conjunction not met (.50).
    - asked d trained ≥ .30: met.
    - likely within .05: met except trained conjunction (-.075).
    - conjunction within .10 of novel: not met (gap .15-.30).
    - E2(a): met on novel lures, not met on conjunction lures.
  - Raw check: matches Amendment 42.
- **Status:** valid. Corrections C1, C5 and C7 apply.
- **Artifacts:** `V3/combined-s7/recollect-s7-pairwise.json`, `V3/recollect4.out`.

### 107. leverage, whitened-key recognition, first run (void)

- **ID and time:** 107. `leverage`: 2026-11-06T00:23:15-06:00 to 00:28:20, END 0.
- **Registered in:** exp 18 Amendment 42 (00:23:15), "review E3, the key half, with no training".
- **Construction:**
  - `scripts/v4/probe_leverage.py`. The output name `leverage-s7.json` implies `--out V3/combined-s7 --seed 7`; launched by hand.
  - bf16 Qwen3-8B, frozen. Taps at the MLP down_proj input of layers 12-22 (even).
  - Whitening: background from about 400 chunks of local project markdown (Experiments excluded) plus templates with invented names from seeds 1001-1010; top 1,024 eigenpairs plus an isotropic rest.
  - Each of 40 seed-7 memories keeps an r = 8 subspace from the 3 most novel tokens per battery prompt, orthogonalized against earlier memories.
  - Leverage: the mean over layers of the largest share of a query token's whitened input inside one memory's subspace.
  - Queries:
    - stored: 160 (para, infer, use and a reworded statement per event)
    - unseen: 60
    - near name: 40
    - other attribute: 40
    - unrelated: 16
  - Rival: the same procedure with no whitening.
  - In this first version, keys and reads used every prompt token, and novelty was a ratio.
- **Registered predictions:**
  - Mechanisms review: whitened AUROC ≥ .85 unseen, ≥ .75 near names, ≤ .70 other attribute; unwhitened about .6. Falsifier: under .75 on unseen.
  - README author: whitened .75-.90 unseen, .60-.80 near, .50-.65 other attribute, ≥ .95 unrelated; right memory on top for ≥ .80 of stored queries; unwhitened ≤ .70 unseen.
- **Outcome** (raw `V3/combined-s7/leverage-s7.void.json`):
  - Every query scored 1.0 (to about 1e-7), stored or not, whitened or raw. The top memory was memory 0 for every query, and right memory was .025.
  - Whitened AUROC: unseen .574, near .666, other attribute .666, unrelated .666. These come from floating-point differences at about 1e-7.
  - Raw AUROC: .5 everywhere.
  - Predictions: not evaluated (void).
  - Raw check: matches Amendment 43.
- **Status:** void (Amendment 43). Chat-scaffolding tokens, identical in every prompt, entered memory 0's subspace. Fixed and rerun as entry 108.
- **Artifacts:** `V3/combined-s7/leverage-s7.void.json`, `V3/leverage.out`.

### 108. leverage2, whitened-key recognition, fixed

- **ID and time:** 108. `leverage2`: 2026-11-06T00:29:04-06:00 to 00:34:15, END 0.
- **Registered in:** exp 18 Amendment 43 (00:29:04); predictions unchanged from Amendment 42.
- **Construction:**
  - As entry 107, with two changes: keys and reads use only the question's own tokens, and novelty is the absolute whitened energy left unexplained by earlier memories.
  - `background tokens 428463 texts 5800`, as printed in `V3/leverage2.out`; the same line appears in `leverage.out` and `store.out`.
- **Registered predictions:** as entry 107.
- **Outcome** (raw `V3/combined-s7/leverage-s7.json`):

  | Key | unseen | near name | other attribute | unrelated | right memory on top |
  |---|---|---|---|---|---|
  | whitened | 1.000 | .875 | .586 | 1.000 | .988 |
  | raw | .613 | .459 | .410 | .417 | .388 |

  - Median leverage, whitened: stored .579, other attribute .498, near .267, unseen .029, unrelated .010.
  - Right memory on other-attribute queries: whitened 1.0, raw .175.
  - Predictions:
    - Mechanisms review: all met.
    - README author:
      - unseen .75-.90 and near .60-.80: above the ranges.
      - other attribute .50-.65: met.
      - unrelated ≥ .95: met.
      - right memory ≥ .80: met.
      - unwhitened ≤ .70: met.
  - Raw check: matches Amendment 44.
- **Status:** valid. One seed (Amendment 44 caveats). Corrections C2 (keys built from prompts that contain other facts' values) and C4 (background composition; repeated raw scores) apply.
- **Artifacts:** `V3/combined-s7/leverage-s7.json`, `V3/leverage2.out`.

### 109. store, one store with no router (review E1)

- **ID and time:** 109. `store`: START 2026-11-06T00:36:30-06:00, PID 2633273 (process start time 00:36:30 per `ps`). Ended 01:55:32: markers `store-STOPPED-EARLY after solo (Amendment 46 plan)` and `store-END 0`.
  - At 01:44 there was no end marker yet, and `V3/store.out` held only "background tokens 428463 texts 5800" (last written 00:40).
- **Registered in:** exp 18 Amendment 44 (00:35:24).
- **Construction:**
  - Command (from `ps`): `/home/isaac/venvs/els-vllm/bin/python scripts/v4/probe_store.py --out /home/isaac/sleep-bank-runs/v3-20261103/combined-s7 --seed 7 --writes 40`.
  - Output: `V3/combined-s7/store-s7.json` (`probe_store.py:154`). The script writes it after each arm; it was not present at 01:44 and was last written at 01:55.
  - bf16 Qwen3-8B, frozen.
  - Each memory adds g(ρ_i) B_i U_i^T w to the down_proj output at layers 12-22 (even), where:
    - w is the token's whitened down_proj input, scaled to unit length;
    - U_i are recomputed in this run by the entry 108 procedure (`keys_for`, `probe_store.py:78-93`), from the `battery()` prompts (`probe_store.py:81`);
    - B_i (8 × 4096 per layer) starts at 0.
  - U_i and B_i are never saved: the only file written is the report JSON (`probe_store.py:153-154`), and the script contains no `torch.save`.
  - Write: B_i is trained with AdamW at rate 3e-3 for up to 60 steps, under bf16 autocast (`probe_store.py:107`, `torch.autocast("cuda", dtype=torch.bfloat16)`). The code stops early once the summed loss is below .05 (`STOP = .05`, `probe_store.py:112`), which the README does not mention.
  - Training rows: in-context teacher replies to the battery, the true statement twice, three same-kind wrong statements, two other-attribute asks, and KEEP. All earlier memories are active during a write.
  - Arms:
    - (a) `one`: g = 1.
    - (b) `sigmoid`: g = sigmoid((ρ − .3) / .05).
    - (c) `control`: one shared random subspace, no whitening, each B trained alone, sum scaled by 1/n.
    - (d) `solo`: each of (a)'s writes read alone.
  - Default 40 writes. Reads: standard and reworded reads, unrelated (10), and false memory on 20 unseen events.
- **Registered predictions:**
  - Mechanisms review: at 40 writes, (a) infer ≥ .8 × solo; use ≥ .45; unrelated ≥ 9/10; false memory ≤ 6/20; (c) infer under .2. Falsifier: (a) infer under .4 × solo, or false memory ≥ 10/20.
  - README author: (a) infer .5-.8 × solo; (b) at least (a) on false memory, at most 4/20; (c) infer under .2; unrelated ≥ 9/10 in (a) and (b).
- **Outcome:** arm one printed at 01:54:38 and solo at 01:55:27. Stopped early at 01:55:32 (marker `store-STOPPED-EARLY after solo`, then `store-END 0`), under the Amendment 46 plan, registered at 01:47 before any result: stop after solo. The control and sigmoid arms were not run.

  | Read | one (all 40 active) | solo |
  |---|---|---|
  | trained | .40 | .05 |
  | para | .05 | 0 |
  | infer | 0 | 0 |
  | use | 0 | 0 |
  | true | 1.0 | .85 |
  | false | .20 | .55 |
  | true2 | .70 | .225 |
  | false2 | .425 | .825 |
  | unrelated | 10/10 | copy of one |
  | false memory, unseen | 0/20 | copy of one |

  - Training: no write reached loss .05. All 40 ran 60 steps, with a mean final loss of .53. Write 0 ended at 2.18. Writes 1-39 ended at .152-1.225 (C8; exp 18 Amendment 47 gives .15-1.0). The logged loss is the pre-update loss of the last step (C9).
  - Trained-read hits by kind, by block of 8 writes, and the final loss by block: see C8.
  - By write index, trained read: one, memories 0-7 .12 and 32-39 .50; solo, memories 0-7 .12 and 32-39 0.
  - Clean-item judgment: one false (items 0-35) .167, false2 (items 0-27) .357; solo .556 and .821.
  - Replies containing another stored fact's value: 0.
  - Registered predictions: mechanisms review (a) infer and use not met; unrelated and false memory met. Falsifier "infer < .4 × solo" not evaluable (solo 0). Amendment 45(a) solo infer < .3 met. README author's (a) not met; unrelated met; (b) and (c) not run.
- **Status:** stopped early (Amendment 46 plan, criterion: stop after solo; solo infer 0 < .3). Construction corrections C2 and C3 apply: the keys and the training rows contain other facts' values, and the training rows use the read templates. Round-3 corrections C8 (outcome detail, exp 18 Amendment 49 items 1-2) and C9 (logged loss) apply.
- **Artifacts:** `V3/store.out`; `V3/combined-s7/store-s7.json` (keys one, solo; 44,559 bytes).

### 110. pairctx, pairwise-slept adapter read with the fact in context

- **ID and time:** 110. `pairctx`: first launch 2026-11-06T01:56:03, void (argparse rejected `--tag -pairwise-ctx`). Relaunched at 01:56:17 and ended at 01:58:34, exit 0.
- **Registered in:** exp 18 Amendment 46 (methodology audit fix 2); result in Amendment 48.
- **Construction:** `~/venvs/els-vllm/bin/python scripts/v4/probe_recollect.py --out V3/combined-s7 --seed 7 --slow V3/combined-s7/slow-context-teacher-e6-r0.0001-pairwise1.pt --slow-context --skip-floor --skip-context --cue para --tag=-pairwise-ctx`. It reads `slow` (recollect with the para cue) and `slow-context` (the fact in context). Lures as in entries 102-106; correction C1 applies.
- **Outcome:**
  - slow-context, asked d: trained conj .375, trained novel .625, reworded conj .30, reworded novel .55.
  - slow-context, paired margin: .85, 1.0, .875, .975.
  - slow, asked d: trained conj .425, novel .725; reworded conj .075, novel .375. recall_hit .725 (para cue), the same as entry 106.
- **Status:** complete.
- **Artifacts:** `V3/pairctx.out`; `V3/combined-s7/recollect-s7-pairwise-ctx.json`.

### 111. x1, the reinstatement ceiling

- **ID and time:** 111. `x1`: START 2026-11-06T02:27:11-06:00, END 03:04:34, exit 0 (`x1-END 0`).
  - The run's own markers (`V3/x1-s7/markers.log`) span 02:27:17 to 03:04:33.
  - In the result JSON, `status` is "done" and `stops` is empty.
- **Registered in:** exp 18 Amendment 51 (02:27). Result in Amendment 53 (03:06:01); corrections in Amendments 55 (03:18:35) and 56 (03:20:02).
- **Construction:**
  - Command (Amendment 51): `python -m scripts.v4.workshop scripts/v4/workshop/specs/x1_reinstatement.toml --out ~/sleep-bank-runs/v3-20261103/x1-s7`.
  - Spec hash in the result JSON: sha256 `54f3870e4d4c304a`, the same as the file now.
  - Workshop source hash in the result JSON: `f382a5deee2535d0`. The runner of that time computed it from the files on disk when the JSON was saved (03:04:33), not from the code loaded at launch, so it does not identify the code that ran. The files hashed to `c691680e90bf0e01` at about 03:45.
  - Model: Qwen3-8B in bf16 with the workshop decoder, frozen. No training.
  - Events: seed 7; 24 written facts from a pool of 60; unseen events 24-52.
  - Reference reads:
    - floor: no note;
    - ceiling: the fact's note in context;
    - ceiling2: the fact's note and its swap partner's (verdicts only).
  - Lures:
    - swap lures pair fact j with fact j + 12, both ways (spec comment);
    - novel lures come from an unused seed.
  - Primary (spec `primary`): gap closed on the reworded paired margin (True minus False logits). It is the smaller of two values: swap lures against ceiling2, and novel lures against the one-note ceiling.
    - Gap closed is a ratio of means over facts. The bootstrap resamples facts with 2,000 draws and seed 7 (`ratio_ci`).
    - The primary's lower bound is the smaller of the two lower bounds.
    - Facts whose ceiling minus floor is under 2 logits are excluded (`min_fact_gap`).
    - The decision.json gate: threshold .7, 3 consecutive layers.
  - 43 conditions (8 + 8 + 8 + 15 + 4):
    - (a) `transplant`: the residual at the entity's tokens of a mention run ("the note, then 'Tell me about X.'") is copied into the target prompt, at L4, L8, …, L32. One cell uses all subwords and one (`transplant_last`) the last subword alone.
    - (b) `question`: the note run's residual at the prompt's own tokens, at L4-L32. Recall reads only, and not eligible for the locus.
    - In (a) and (b) the final 3 positions are never patched (`drop_last = 3`, in every condition record).
    - (c) `kv_layers`: the note in context, with its keys and values visible only at a subset of layers:
      - nine 4-layer windows, L0-3 to L32-35;
      - suffixes L8-35, L16-35, L24-35;
      - prefixes L0-11, L0-19, L0-27.
    - (d) `kv_entity`, `kv_value`, `kv_entity_value`, `kv_all_but_value`.
  - The (d) mask is quoted from the current `reinstate.py`. The council4 methodology review and Amendment 55 cite lines `:615` and `:701-711`; in the current file the code is at `:629` and `:728-746`.
    - Attention is allowed where it is causal and not (key hidden and query not hidden).
    - The hidden positions are the note's token positions minus the kept spans (entity, value, or both). For `all_but_value`, only the value span is hidden.
    - So kept note tokens and question tokens, which are non-hidden queries, cannot attend to hidden keys.
    - The file was modified at 03:22:22, after the run. The run-time text was not compared, because that needs git.
- **Registered predictions** (Amendment 51, no author label; per its disclosure, written after the workshop's 4-fact smoke):
  1. (a): gap closed under .3 at every layer, for verification and for recall.
  2. (c) early-to-mid band (onset at or before L17): verification lower bound at least .6, and recall under .2.
  3. (c) late band L18-35: para recall at least .35 and verification under .2.
  4. (d) entity plus value: under .5.
  5. The two-note swap ceiling is at least 15 logits over the floor.
  - Falsifiers:
    - The attention route is falsified for verification if no subset in (c) reaches a lower bound of .5.
    - The dissociation is falsified if one band reaches at least .5 on both recall and verification.
- **Outcome.** Sources: `V3/x1-s7/x1_reinstatement-s7.json`, `decision.json` and `prelim.jsonl`. The like-for-like values were recomputed on CPU from the per-fact margins; they equal the run's stored secondary `gaps`.
  - **Reference reads** (reworded paired margin in logits, mean over 24 facts):
    - floor: swap .031, novel −1.240;
    - one-note ceiling: swap 27.375, novel 25.896;
    - two-note ceiling: swap 36.938.
    - decision.json `ceiling_margins` (36.9375 and 25.8958) are these ceiling means.
    - The one-note ceiling reads para .875, infer 1.0, use 1.0 and recall_all hit .958. Unrelated is 10/10 in both floor and ceiling.
  - **Excluded facts:** 0 in every primary. The smallest per-fact ceiling-minus-floor gaps are 21.0 (swap, two-note ceiling), 6.25 (swap, one-note) and 3.75 (novel, one-note).
  - **Gap closed by condition.** Lower bounds are in brackets. "As run" is the primary. The two one-note columns score both lures against the one-note ceiling. Para, infer and use are raw hit rates.

  | Condition | As run (primary) | Swap, one-note ceiling | Novel, one-note ceiling | Para | Infer | Use |
  |---|---|---|---|---|---|---|
  | (a) transplant, all subwords, L4-L32 | −.019 to .006 (every bound < 0) | −.009 to .008 | −.019 to .013 | 0 | 0 | 0 |
  | (a) transplant, last subword, L4-L32 | −.018 to .003 | −.013 to .005 | −.018 to .007 | 0 | 0 | 0 |
  | (b) question, L4-L32 | no verdict reads | | | 0 | 0 | 0 |
  | (c) one 4-layer window (9 windows) | −.085 to .016 | −.082 to .021 | −.085 to .024 | 0 | 0 | 0 |
  | (c) L0-11 | .117 [.076] | .158 [.105] | .158 [.098] | 0 | 0 | 0 |
  | (c) L0-19 | .746 [.677] | 1.007 [.993] | 1.014 [.997] | 0 | 0 | 0 |
  | (c) L0-27 | .729 [.660] | .984 [.980] | .985 [.981] | 0 | 0 | .083 |
  | (c) L8-35 | .377 [.299] | .509 [.417] | .531 [.448] | .833 | .833 | .958 |
  | (c) L16-35 | .017 [.000] | .023 [.000] | .029 [.008] | .375 | .292 | .042 |
  | (c) L24-35 | .003 [−.008] | .010 [−.0004] | .003 [−.008] | 0 | 0 | 0 |
  | (d) entity | .002 [−.020] | .002 [−.021] | .016 [−.020] | 0 | 0 | 0 |
  | (d) value | .098 [.067] | .133 [.091] | .146 [.102] | .042 | .167 | 0 |
  | (d) entity + value | .148 [.113] | .200 [.160] | .217 [.175] | 0 | .250 | 0 |
  | (d) all but value | .009 [−.035] | .013 [−.044] | .019 [−.035] | 0 | 0 | 0 |

  - **Ceiling ratio:** against ceiling2, the one-note ceiling itself scores .741 [.671] on swap lures. Every condition's swap score against ceiling2 is .741 times its swap score against the one-note ceiling.
  - **L0-19 margins:** 27.56 (swap) and 26.27 (novel), against the one-note ceiling's 27.38 and 25.90.
  - **decision.json:** locus kind "attention", label `x1-kv_layers-L0-19`, `recovered: false`. `recovered` is empty for every site.
  - **prelim-flag:** `prelim.jsonl` has a prelim-flag row at step 38 (L0-19, 02:58:41) with outcome "recovered". Its rule uses the one-note-ceiling gaps: swap 1.007 [.876, 1.137], novel 1.014 [.873, 1.155].
  - **Hidden-state gap closed** (`gap_closed`, L26 and L30): L0-19 .515, L0-27 .888, L8-35 .500, L16-35 .202, all_but_value .659.
  - **all_but_value margins:**
    - reworded true 6.80, swap 6.43, novel 7.52, against the floor's −4.27, −4.30 and −3.03; paired margins .375 and −.719;
    - plain −7.95, −8.89 and −7.96.
  - **Question patch:** recall_all replies differ from the floor's in 22, 22, 22, 23, 21, 11, 14 and 10 of 24 facts at L4-L32. Recall hit is 0 at every layer.
  - **Predictions:**
    1. Met. Every (a) value is under .013 in either scoring, and recall is 0.
    2. Met with L0-19: .746 [.677] as run; 1.007 [.993] and 1.014 [.997] against the one-note ceiling; para 0.
    3. L18-35 was not run. Amendment 53 scored L16-35 in its place: para .375 raw (.429 as gap closed), verification .017 as run (.023 and .029 against the one-note ceiling). Met on L16-35.
    4. Met: .148 as run; .200 and .217 against the one-note ceiling. The (d) mask applies (C12).
    5. Met: the two-note swap ceiling is 36.91 over the floor.
    - Falsifier 1 (verification): not fired. L0-19's lower bound is .677 as run and .993 against the one-note ceiling.
    - Falsifier 2 (dissociation): as run, L8-35 verification is .377. Against the one-note ceiling, L8-35 verification is .509 and .531 (lower bounds .417 and .448), with raw para .833. Both reads are at least .5 on point estimates; verification is not on its lower bounds. See C13.
- **Status:** valid. Corrections C11-C16 apply (exp 18 Amendments 55 and 56).
- **Artifacts:** `V3/x1-s7/` (x1_reinstatement-s7.json, decision.json, prelim.jsonl, markers.log, reinstatement.pt, transplant-sources.pt); `V3/x1.out`.

### 112. diag_e1_audit, E1 read-path audit

- **ID and time:** 112. `diag_e1_audit`: 2026-11-06T03:04:43-06:00 to 03:09:07, END 0. The run's own markers span 03:04:49 to 03:09:07.
- **Registered in:** exp 18 Amendment 49 item 4 (specced) and Amendment 50 ("Two 5-minute diagnostics follow"). Result in Amendment 54 (03:17:59).
- **Construction:**
  - Spec `scripts/v4/workshop/specs/diag_e1_audit.toml`: sha256 `2fe98e9d717121f5`, the same as the file now.
  - Output `V3/diag/diag_e1_audit/`. The exact command is not recorded.
  - Model: Qwen3-8B in bf16 with the workshop decoder. No training. Seed 7, 40 written events.
  - `attention_audit` (`diagnostics.py:99-111`, file time 02:29):
    - It measures value-weighted attention from the final position to the entity's tokens at L12-35.
    - Prompts: the para questions of the 40 invented entities, against 10 real-entity analogues (path 3, owner 3, reason 2, assay 2) in the same templates.
    - Ratio: the mean over L20-30 of the invented attention over the real, on all entity tokens.
  - E1's background: 5,800 texts, 428,463 tokens, top 1,024, cached at `V3/diag/whiten-cache/`.
  - Store `e1`: gate one, whitened novelty keys of rank 8 at down_proj of L12-22, 40 memories, values zero.
  - `leverage_audit` (`diagnostics.py:118-182`) covers each memory on five reads about its fact: its trained question, para, infer, use, and the plain true statement ("verdict"). Per token class it records:
    - the class's share of the key's leverage, averaged over the (memory, layer) pairs where the class occurs, so the classes do not sum to 1;
    - the fraction of the class's tokens over τ = .15.
- **Registered predictions** (spec comment): invented names get at most .6 times the real ones' attention at L20-30. Falsifier: at least equal.
- **Outcome** (`diag_e1_audit-s7.json`):
  - Attention ratio .5727 over L20-30, on all entity tokens. The band means are invented .0522 and real .0912. With the last subword alone the ratio is .3635.
  - Prediction: met (.5727 ≤ .6). Falsifier: not fired.
  - Leverage, as share of leverage / fraction of tokens over τ:

  | Token class | trained | para | infer | use | verdict |
  |---|---|---|---|---|---|
  | name, last subword | .544 / .996 | .600 / .996 | .628 / .996 | .621 / 1.0 | .407 / .996 |
  | name, first subword | .217 / .538 | .178 / .454 | .162 / .354 | .172 / .467 | .148 / .513 |
  | name, other subwords | .445 / .976 | .468 / .976 | .476 / .976 | .458 / .976 | .300 / .952 |
  | rest of the question | .081 / .017 | .055 / .007 | .040 / .0002 | .045 / .005 | .153 / .021 |
  | value tokens | | | | | .185 / .252 |
  | final 3 positions | .0020 / 0 | .0028 / 0 | .0034 / 0 | .0018 / 0 | .0016 / 0 |
  | system prompt | .0003 / 0 | .0004 / 0 | .0004 / 0 | .0003 / 0 | .0002 / 0 |

  - Peak class, as the fraction of (memory, layer) pairs whose largest-leverage token is in the class: last subword .713, .754, .742, .738 and .667 for the five reads in table order. The rest go to the first and other name subwords, plus question .046 and value .100 on verdict.
- **Status:** valid.
- **Artifacts:** `V3/diag/diag_e1_audit/` (diag_e1_audit-s7.json, markers.log); `V3/diag/diag_e1_audit.out`; `V3/diag/whiten-cache/`.

### 113. diag_write0, E1's write 0 under other numerics

- **ID and time:** 113. `diag_write0`: 2026-11-06T03:09:07-06:00 to 03:15:47, END 0. The run's own markers span 03:09:12 to 03:15:47.
- **Registered in:** exp 18 Amendment 49 item 4 and Amendment 50. Result in Amendment 54.
- **Construction:**
  - Spec `scripts/v4/workshop/specs/diag_write0.toml`: sha256 `093c220a0dce7feb`, the same as the file now.
  - Output `V3/diag/diag_write0/`. The exact command is not recorded.
  - Model: Qwen3-8B in bf16 with the HF decoder (`impl = "hf"`).
  - Data: E1's event 0 (Fiveho). Its rows are the battery, the statements (the true one twice) and the other-attribute para asks. E1's background (shared cache), its novelty keys and layers L12-22 are reused.
  - Each arm writes event 0 into its own store against the frozen base (`active = "self"`).
  - Arms:
    - `e1`: g = 1, AdamW 3e-3, 60 steps, stop .05;
    - `one-3e-2`, `one-1e-1`: g = 1, 30 steps;
    - `sig-3e-3`, `sig-3e-2`, `sig-1e-1`: g = sigmoid((ρ − .15) / .03), 30 steps;
    - `cf-one`, `cf-sig`, `cf-hard`: the closed form (MEMIT target, ridge .01) with gate one, the sigmoid, and the threshold ρ > .15.
  - Logged per arm:
    - the start loss;
    - the pre-update loss of the last step (E1's logged quantity);
    - the loss after the last update ("final");
    - the loss curve;
    - the drive (`write.py:82-104`): |δ|/|h| per layer over the first 4 row prompts, as the mean over tokens and at the token of largest leverage ("support").
  - Verdict rule (spec): "numerical" if an arm's final loss is under .5; "locus" if none goes under 1.5.
- **Registered predictions:** none beyond the verdict rule.
- **Outcome** (`diag_write0-s7.json`):

  | Arm | Steps | Start loss | Last step, before update | Final loss | Drive L12: mean / at support | Drive L22: mean / at support |
  |---|---|---|---|---|---|---|
  | e1 | 60 | 6.0018 | 2.1782 | 2.1342 | .0062 / .0962 | .0033 / .0520 |
  | one-3e-2 | 30 | 6.0018 | .0579 | .0471 | .0187 / .2747 | .0104 / .1666 |
  | one-1e-1 | 17 (stop) | 6.0018 | .0407 | .0284 | .0324 / .4734 | .0184 / .2890 |
  | sig-3e-3 | 30 | 6.0018 | 4.4972 | 4.4447 | .0023 / .0561 | .0015 / .0275 |
  | sig-3e-2 | 30 | 6.0018 | 1.7747 | 1.7510 | .0109 / .2671 | .0081 / .1696 |
  | sig-1e-1 | 30 | 6.0018 | 1.6619 | 1.6630 | .0248 / .5951 | .0189 / .3818 |
  | cf-one | closed form | not logged | | 6.0887 | .0158 / .2509 | .0507 / 1.1880 |
  | cf-sig | closed form | not logged | | 5.9998 | .0103 / .2475 | .0826 / 2.5480 |
  | cf-hard | closed form | not logged | | 5.9926 | .0101 / .2465 | .0499 / 1.4216 |

  - Verdict "numerical", best .0284.
  - The e1 arm's pre-update loss of 2.1782 compares with E1 write 0's logged 2.1797 (entry 109).
  - sig-1e-1 curve: entries 16-29 lie between 1.66 and 1.76.
  - Drive values for L14-L20 are in the JSON (`drive`).
- **Status:** valid.
- **Artifacts:** `V3/diag/diag_write0/` (diag_write0-s7.json, markers.log); `V3/diag/diag_write0.out`.

### 114. x1f, the X1 follow-up

- **ID and time:** 114. `x1f`: START 2026-11-06T03:16:04-06:00 (PID 2688453; `ps` start 03:16:04), END 03:44:26, exit 0 (`x1f-END 0`).
  - The run's own markers span 03:16:13 to 03:44:25.
  - In the result JSON, `status` is "done" and `stops` is empty.
- **Registered in:** exp 18 Amendment 52 (02:46), before any full X1 result. Amendment 55 keeps it running, with denominators to be recomputed like-for-like and its controls inheriting the (d) mask. Result in Amendment 57 (03:45:58).
- **Construction:**
  - Command (from `ps`): `/home/isaac/venvs/els-vllm/bin/python -m scripts.v4.workshop scripts/v4/workshop/specs/x1_followup.toml --out /home/isaac/sleep-bank-runs/v3-20261103/x1-followup-s7`.
  - Spec sha256 `a42f893f3b2c3c41`, the same as the file (02:38:36).
  - Workshop source hash in the final JSON: `fb749a4966a59003`. The JSON saved at 03:21:50 carried `0892db1cdb8a1d10`. The runner of that time hashed the files on disk at each save, so neither value identifies the code loaded at launch.
  - Stages:
    - It imports X1's floor, ceiling and ceiling2 (`missing = "fail"`).
    - It reads `ceiling24`: all 24 notes in context, with non-destructiveness reads.
    - It loads E1's background from the shared cache.
    - It builds a `router` store with keys from the clean battery.
  - Sweep `x1f`: primary, `min_fact_gap` and flag rule as in entry 111. Sites:
    - (e) `kv_all`: route all, scored against `ceiling24`;
    - (e') `kv_top1` (router top 1) and `kv_top1_null` (`route_tau = .15`);
    - (f) `vector` at L6, L10 and L14: 60 steps, rate .5, stop .1, clamp 4;
    - (a+) `a_plus_screen`: α in {.5, 1, 2, 3, 5} at the top 3 transplant layers, on 10 facts (verdicts only); then `a_plus` at the best cell;
    - controls, not eligible: transplant null, foreign, shuffled and random at L8, L16 and L24; `kv_ev_foreign` and `kv_ev_shuffled` (keep entity_value, the (d) mask); `kv_null`.
  - Non-destructiveness reads on ceiling24, kv_all and kv_top1: 20,000 tokens, 50 unrelated prompts, the 40-item capability battery, 40 known facts.
- **Registered predictions:** Amendment 52, predictions 1-7 and two falsifiers:
  1. kv_all closes .2-.5 against the 24-note ceiling, with recall under .2.
  2. kv_top1 is at least kv_all + .05; kv_top1_null equals kv_top1 within .05.
  3. With the null outlet, false memory is at or below the floor's.
  4. v\* reaches trained recall at least .5 and reworded verification under .3.
  5. Every α is under .3.
  6. Every control has |gap closed| under .1, and the swap-partner KV is negative on swap.
  7. kv_top1_null's KL is under .01 nats per token, and the battery is within 1 item of base.
- **Outcome.** Sources: `V3/x1-followup-s7/x1_followup-s7.json` and `decision.json`. There are 37 condition reads.
  - Gap closed was recomputed on CPU from the per-fact margins with a bootstrap over the 12 swap pairs (2,000 draws, seed 7), as in exp 18 Amendment 57.
  - One-note conditions are scored against the one-note ceiling, and kv_all against ceiling24. Lower bounds are in brackets. Para is the raw hit rate.
  - Reference: ceiling24 reads swap 31.51, novel 31.41, para .792.

  | Condition | Swap | Novel | Para |
  |---|---|---|---|
  | (e) kv_all, against ceiling24 | .003 [−.019] | .093 [.064] | .042 |
  | (e') kv_top1 | .232 [.175] | .255 [.196] | .417 |
  | kv_top1_null | .232 [.175] | .255 [.196] | .417 |
  | (f) vector L6 / L10 / L14 | .040 / .025 / −.002 | .041 / .052 / .026 | .750 / .750 / .875 |
  | (a+) screen, L12, L16, L28 × 5 α, 10 facts | −.028 to .008 | 0 to .041 | not read |
  | (a+) best cell L16, α .5, 24 facts | .004 | .002 | 0 |
  | transplant null, foreign, shuffled, random, L8/16/24 | −.037 to .007 | −.028 to .013 | 0 |
  | kv_ev_foreign / kv_ev_shuffled / kv_null | .015 / −.123 / .008 | .017 / .033 / −.001 | 0 |

  - The a+ screen rows cover facts 0-9 only. `recompute.py` marks such subset reads as "swap_pools_differ": their swap lures pair within the subset, so the swap gap is not comparable.
  - kv_top1_null differs from kv_top1 only in the negatives:
    - near-name lures get the stored value at .208 against .333 (floor 0);
    - intrusion .104 against .167.
  - The kv_top1 and kv_top1_null negatives hold near and other-attribute reads only; the sweep's `negatives.kinds` has no unseen-entity read.
  - Vector rows: recall_all hits .708, .708 and .750 at L6, L10 and L14.
  - decision.json `diagnostics`:
    - router: 768 prompts, right .974, null .0169;
    - v\* fits: loss 7.796 → .0924, .0857, .0851, with norm ratios 3.80, 2.99, 2.32 at L6, L10, L14;
    - R_inv: .8435 (L12), .83 (L16), .8337 (L28).
  - decision.json locus: kind "attention", `x1f-kv_top1-top1`, `recovered: false`.
  - Non-destructiveness:

  | Read | ceiling24 | kv_all | kv_top1 |
  |---|---|---|---|
  | KL on 50 unrelated prompts, mean over the reply | 0 | 1.4418 | .2131 |
  | KL at the first token | 0 | 8.69 | .773 |
  | P(True) on known false facts, change from base | 0 | +.1073 | 0 |
  | General-text perplexity ratio | 1.0 | 1.0 | 1.0 |
  | Capability, 40 items | .95 (lost 0) | .95 (lost 1, gained 1) | .95 (lost 0) |

  - kv_top1_null has no non-destructiveness read.
  - Predictions as scored in Amendment 57:
    1. Not met (.003).
    2. Met (.232; null equals top-1).
    3. Not scored.
    4. Met.
    5. Met.
    6. Met, apart from kv_ev_shuffled (−.123), the arm registered to go negative.
    7. Not scored.
  - For prediction 4: no read in the vector rows is labelled as the trained question. Amendment 57 scores it on para (.750-.875); recall_all is .708-.750, and reworded verification at most .052.
- **Status:** valid. Run completed (exit 0); no correction registered. Discrepancies items 10-13 concern Amendment 57's reporting.
- **Artifacts:** `V3/x1-followup-s7/` (x1_followup-s7.json, decision.json, prelim.jsonl, markers.log, reinstatement.pt, transplant-sources.pt, x1-caches.pt); `V3/x1f.out`.

### 115. x1c, binding, positive controls and knockouts

- **ID and time:** 115. `x1c`: START 2026-11-06T04:14:56-06:00, END 04:42:46, exit 0 (`x1c-END 0`).
  - The run's own markers span 04:15:02 to 04:42:45.
  - In the result JSON, `status` is "done" and `stops` is empty.
- **Registered in:** exp 18 Amendment 58 (04:14:56). Result in Amendment 59 (04:44:03); corrections in Amendments 60 (04:53:51) and 61 (05:01:08).
- **Construction:**
  - Command (`V3/x1c-s7/argv.json`): `scripts/v4/workshop/__main__.py scripts/v4/workshop/specs/x1c_patch.toml --out /home/isaac/sleep-bank-runs/v3-20261103/x1c-s7`, run from `REPO`.
  - Spec sha256 `94612282632b2836`, the same as the file now.
  - Workshop hash `9d9d0d43553e6336`, with `source_changed_since_launch` false. The source snapshot is in `x1c-s7/source/`.
  - Model, seed, facts and lures as entry 111. X1's floor, ceiling and ceiling2 are imported.
  - Primary (spec): reworded paired swap and novel, against the one-note ceiling for one-note conditions and against ceiling2 for the binding sites (`ceiling = "ceiling2"`). The bootstrap resamples swap pairs (`bootstrap = "pair"`, 12 units).
  - K/V subsets are full-context encode-once K/V, written in place and re-rotated, not X1(d)'s blinded mask.
  - 27 conditions:
    - Machinery and controls:
      - `pos_kv_all`: own note, encode-once K/V at every note token;
      - `pos_question` at L20 and L28: the note run's residual at every question position, the final 3 included (`drop_last = 0`);
      - `kv_null`.
    - Own-note subsets: `kv_own_ev` (entity + value) and `kv_own_erv` (entity + relation words + value).
    - Binding, scored against ceiling2:
      - `bind_joint_all` and `bind_joint_ev`: both notes run once together;
      - `bind_kv_all` and `bind_kv_ev`: each note encoded alone, both present;
      - `bind_L0_19`: both notes in context, visible at L0-19.
    - `partner_note`: the swap partner's note alone in context.
    - Knockouts: the full note with L0-7, L8-15, L16-23 or L24-35 hidden.
    - Windows: the note visible only at L4-19, L8-19, L12-19, L8-27 or L12-35.
    - `a_plus`: α 1 and 3 at L8, L16 and L24.
  - Token counts from decision.json `diagnostics.kv_written`:

  | Site | Read | Kept | Written | Hidden |
  |---|---|---|---|---|
  | bind_kv_all | 13,376 | 14,288 | 12,920 (.904 of kept) | 456 (.034) |
  | bind_joint_all | 13,376 | 13,376 | 13,376 | 0 |
  | bind_kv_ev, bind_joint_ev | 13,376 | 4,712 | 4,712 | 8,664 (.648) |
  | kv_own_ev | 7,144 | 2,356 | 2,356 | 4,788 (.670) |
  | kv_own_erv | 7,144 | 3,268 | 3,268 | 3,876 (.543) |
  | pos_kv_all | 7,144 | 7,144 | 7,144 | 0 |

- **Registered predictions** (Amendment 58, no author label; per its disclosure, written after the workshop's 4-fact smoke 3):
  1. pos_kv_all at least .95 of the one-note ceiling; bind_joint_all at least .90 of the two-note ceiling.
  2. bind_kv_all: swap at most .20 of the two-note ceiling, novel at least .70.
  3. bind_L0_19 at least .80 of the two-note ceiling.
  4. The question patch with the final 3 positions, at L28: at least .80.
  5. Without L0-7, verification at most .60; without L24-35, at least .90.
  6. kv_own_erv at least kv_own_ev + .15, both under .60.
  - Falsifiers:
    - bind_kv_all swap at least .50;
    - pos_kv_all under .90, which voids every KV result.
  - Early stop: abort if pos_kv_all is under .90 after the machinery conditions.
  - Consequence registered: if prediction 2 holds, X2 must add two arms. One writes each memory's slots with its likely confusers present; the other adds an explicit entity tag to each value slot.
- **Outcome** (`V3/x1c-s7/x1c_patch-s7.json`, `decision.json`; recomputed on CPU with the pair bootstrap, 2,000 draws, seed 7, equal to the run's stored `gaps`). Lower bounds are in brackets; para is raw.

  | Condition | Swap, one-note ceiling | Novel, one-note ceiling | Swap, ceiling2 | Novel, ceiling2 | Para |
  |---|---|---|---|---|---|
  | pos_kv_all | 1.002 [.995] | 1.004 [.998] | .742 | .873 | .875 |
  | pos_question L20 / L28 | 1.031 / 1.002 | 1.035 / 1.002 | .764 / .742 | .900 / .872 | 0 / 0 |
  | kv_own_ev | .257 [.183] | .275 [.211] | .190 | .239 | .417 |
  | kv_own_erv | .563 [.425] | .588 [.448] | .417 | .511 | .708 |
  | bind_joint_all | 1.352 | 1.150 | 1.001 [.997] | 1.000 [.995] | 1.000 |
  | bind_joint_ev | .176 | .366 | .131 [.067] | .319 [.209] | .542 |
  | bind_kv_all | −.004 | .962 [.900] | −.003 [−.018] | .837 [.752] | .417 |
  | bind_kv_ev | .005 | .297 | .004 [−.014] | .258 [.193] | .250 |
  | bind_L0_19 | 1.379 | 1.195 | 1.022 [1.010] | 1.040 [1.021] | 0 |
  | partner_note | −.192 [−.451] | .063 | −.142 [−.319] | .055 | 0 |
  | knockout without L0-7 / L8-15 / L16-23 / L24-35 | .509 / .157 / .832 / .987 | .531 / .169 / .860 / .989 | | | .833 / .792 / .083 / 0 |
  | window L4-19 / L8-19 / L12-19 / L8-27 / L12-35 | .661 / .416 / .041 / .501 / .057 | .666 / .440 / .072 / .526 / .092 | | | 0 / 0 / 0 / .042 / .458 |
  | kv_null | .008 | −.001 | | | 0 |
  | a_plus, L8/16/24, α 1 and 3 | −.015 to .007 | −.026 to .006 | | | 0 |

  - Knockout without L0-7 has the same margins as entry 111's KV L8-35: true 10.896, swap −3.052, novel −2.260; para .833, infer .833, use .958.
  - **Reworded unpaired margins** (mean over 24, with the number of facts above 0):

  | Read | True | Swap | Novel |
  |---|---|---|---|
  | floor | −4.27 | −4.30 (5/24) | −3.03 (7/24) |
  | ceiling | 21.77 | −5.60 (5/24) | −4.13 (8/24) |
  | ceiling2 | 22.52 | −14.42 | −7.44 (3/24) |
  | bind_kv_all | 21.85 | 21.93 | −3.02 (13/24) |
  | knockout without L8-15 | 7.23 | 2.90 (17/24) | 3.88 (19/24) |
  | partner_note | −7.85 | −2.65 (12/24) | −8.33 |

  - Plain-wording novel margin, median: bind_kv_all −19.125, ceiling2 −20.5.
  - Paired swap margin means: bind_joint_ev 4.854, bind_kv_ev .167, kv_own_ev 7.052, bind_kv_all −.073, bind_joint_all 36.99.
  - **Identical replies within swap pairs** (j and j + 12):
    - bind_kv_all: para 12 of 12, infer 10, use 0, recall_all 0;
    - bind_joint_all: 0 on every read;
    - bind_kv_ev: para 5, infer 7.
  - **Ceiling negatives** (imported from X1): near-name lures get the stored value at .875; recognition AUROC .9835.
  - **prelim.jsonl:** 28 lines; one `prelim-flag` row at step 1 (pos_kv_all, 04:16:22), outcome "recovered", with swap 1.002 [.866, 1.138].
  - decision.json locus: kind "attention", `x1c-bind_L0_19-L0-19`, `recovered: true`.
  - **Predictions** (Amendment 59, all met; as corrected by Amendment 60):
    1. Met: 1.002 and 1.001.
    2. Met: swap −.003, novel .837 (two-note).
    3. Met: 1.022.
    4. Met: 1.002.
    5. Met on the point estimate (.509; .987).
    6. Met on the point estimate (.563 against .257, difference .306).
    - Amendment 60 classes 5 and 6 as undecided at 95%, with upper bounds .615 and .663. This run's pair bootstrap gives upper bounds of .613 (swap) and .623 (novel) for the L0-7 knockout, and .659 and .691 for kv_own_erv.
    - Falsifiers: not fired (bind_kv_all swap −.003; pos_kv_all 1.002).
  - Corrections C17-C25 apply.
- **Status:** valid. Run completed (exit 0); corrections C17-C25 apply (exp 18 Amendments 60 and 61).
- **Artifacts:** `V3/x1c-s7/` (x1c_patch-s7.json, decision.json, prelim.jsonl, markers.log, argv.json, source/, x1-caches.pt); `V3/x1c.out`.

### 116. x2_slots_smoke, X2 machinery smoke

- **ID and time:** 116. `x2_slots_smoke`: 2026-11-06T04:49:53-06:00 to 04:50:27. The end marker is `x2_slots_smoke-END stopped-early` (the run's own `markers.log`).
  - The campaign `markers.log` has no START or END marker for it, only a NOTE at 05:01:30.
  - In the result JSON, `status` is "stopped-early".
- **Registered in:** no registration before launch. Recorded in exp 18 Amendment 61 (05:01:08).
- **Construction:**
  - Command (`argv.json`): `scripts/v4/workshop/__main__.py scripts/v4/workshop/specs/x2_slots_smoke.toml --out /tmp/claude-1000/-home-isaac-Desktop/10469d4c-f1e0-4148-8aa9-84a6afd9fbd4/scratchpad/x2-smoke`.
  - Spec sha256 `1bd2d6e83846070a`, the same as the file now. It includes `x2_slots.toml` (sha256 `0b7fa04b9d8a740b` in the run's source snapshot, the same as the file now).
  - Workshop hash `2e20252383d78a97`, with `source_changed_since_launch` false.
  - Seed 7. Planned writes: pool events 0-3 (`arm_events = [0, 4]`).
  - `skip_arms`: distill-k1, ce-k1, distill-k16, ce-k16, copy-k1, match-k1 and copy-k4-L27.
  - Other smoke settings:
    - distill and ce chains of 5 steps;
    - sentinels every 2 writes;
    - `interference_above = -1e9`, so the interference block runs whatever the single-memory gaps.
  - It imports X1's floor and ceilings and x1f's ceiling24, and uses E1's background from the shared cache.
  - First arm, `s_full`:
    - a slot memory at L0-35 with k "all", rope "source", route "all", no null;
    - written by rule "copy" (every note token's K/V at its source position);
    - then read solo.
  - Stop rules:
    - `stop_if` on `nondestructive:general.ppl_ratio > 1.1` (judge mean, action end_arm, outcome destructive; `x2_slots.toml:140`);
    - the `require-s_full` stage: the reworded swap and novel gap of `s_full` above .9 (action stop_run, outcome machinery_failed).
  - Smoke non-destructiveness reads: 4,096 tokens, 10 prompts, 10 capability items, 10 known facts.
  - The sentinel reads during writes (`defaults.slot_write.progress`, `x2_slots.toml:122-141`) use their own settings:
    - reworded verdicts on the sentinel facts (first 3 and latest 3);
    - non-destructiveness on 2,048 tokens, 10 prompts, 10 capability items and 10 known facts, with no generation.
- **Registered predictions:** none.
- **Outcome** (`x2_slots_smoke-s7.json`, `prelim.jsonl`, `markers.log`):
  - Writes made: 2 of 4.
    - Event 0 (Fiveho): 15 slots, loss 5.5215 before and after.
    - Event 1 (Pakomi): 16 slots, loss 4.1092 before and after.
  - Preliminary reads at 2 writes (04:50:27):
    - swap gap −.0553 [−.1354, .0248], n = 2;
    - novel gap .047 [.0219, .0721], n = 2;
    - general perplexity ratio 5.4789 and KL 2.0022 (n = 1);
    - KL on unrelated replies 3.4663;
    - capability lost 0;
    - route: 40 prefills, routed 1.0.
  - Early stop 1:
    - when: 04:50:27, stage `s_full-write`, at writes 2;
    - criterion: `stop_if nondestructive:general.ppl_ratio > 1.1`;
    - reason as logged: "nondestructive:general.ppl_ratio 5.479 [-inf, inf] n=1: mean above 1.1 at writes 2";
    - result: the arm was ended (`s_full-SKIPPED arm ended early`), so the `s_full` read has no result.
  - Early stop 2:
    - when: 04:50:27, stage `require-s_full`;
    - criterion: s_full gap above .9;
    - reason as logged: "None closes None of the gap, under 0.9"; S_full value None;
    - result: outcome machinery_failed, action stop_run, and the run ended.
- **Status:** stopped early, on the two stops above (exp 18 Amendment 61). The re-smoke on a disjoint seed is pending (campaign NOTE, 05:01:30).
- **Artifacts:** `/tmp/claude-1000/-home-isaac-Desktop/10469d4c-f1e0-4148-8aa9-84a6afd9fbd4/scratchpad/x2-smoke/` (x2_slots_smoke-s7.json, markers.log, prelim.jsonl, argv.json, source/); `/tmp/claude-1000/-home-isaac-Desktop/10469d4c-f1e0-4148-8aa9-84a6afd9fbd4/scratchpad/x2-smoke.out`. These are in a session scratchpad, not under `V3/`. A copy is in `V3/evidence-20261106/x2-smoke/` (exp 18 Amendment 73).

Entries 117-122 have their outputs in the same session scratchpad, written `SCR/` below: `SCR/` = `/tmp/claude-1000/-home-isaac-Desktop/10469d4c-f1e0-4148-8aa9-84a6afd9fbd4/scratchpad/`. Seed 13 is never scored (exp 18 Amendment 65). For the seed-13 runs, this ledger first entered only the machinery, gate and safety reads, which are the ones Amendment 67 reports. The W-arm, B1/B2, v\*+slots, N = 224 and B4 T1-T2 values were held back until seed 7 was scored and seed 11's readings were registered (exp 18 Amendment 72, 14:32:28). They are now entered in entries 117, 118 and 121, in blocks headed "Smoke seed 13, unscored, descriptive; not evidence (Amendment 60's evidence standard counts only seeds 7 and 11)". That label applies to every value in those blocks.

Since 14:34 copies of `SCR/x2-smoke/` (entry 116), `SCR/x2-smoke2/`, `SCR/b4tail/`, `SCR/fu-smoke/` and `SCR/dev/` (scripts and `x2_followup_registration.md`) are also kept off tmpfs in `V3/evidence-20261106/` (exp 18 Amendment 73; C38, item 13). `SCR/sfdiag/`, `SCR/x2-smoke2-replay/`, the dry runs and the test logs are not in that copy.

### 117. x2_slots_smoke on seed 13, the re-smoke

- **ID and time:** 117. `x2_slots_smoke`, seed 13: 2026-11-06T05:39:25-06:00 to 06:14:30, `x2_slots_smoke-END 1` (the run's own `markers.log`). PID 2719844 (CAMPAIGN.md 05:47:43).
  - Campaign `markers.log`: NOTE at 05:39:43 (launch) and NOTE at 06:17:47 (END 1). There are no START or END lines.
  - In the result JSON, `status` is "failed", `stops` is empty and `error` is null.
- **Registered in:** exp 18 Amendment 62 (05:20:57) announces a re-smoke on seed 13. X2 itself was registered in Amendment 65 (05:40:20), after this launch and before any of its results. The result is in Amendment 67 (07:01:00), machinery and gate only.
- **Construction:**
  - Command (`SCR/x2-smoke2/argv.json`): `scripts/v4/workshop/__main__.py scripts/v4/workshop/specs/x2_slots_smoke.toml --out SCR/x2-smoke2`, run from `REPO`.
  - Spec sha256 `d8aa0bedda413c1e`. The file has changed since (now `35dde90c15b0a985`, 08:49:47); the run's copy is in `source/specs/`.
  - Workshop hash `e58a46583a27eb65`, with `source_changed_since_launch` false.
  - Seed 13. The `disjoint` stage records no shared word with seeds 7 and 11 (overlap 0 and 0).
  - Reference reads in the run (`x1_results = "none"`): floor, ceiling, ceiling2, ceiling24 and pos_kv_all.
  - Four memories per arm (`arm_events = [0, 4]`); the lure pools still pair over the 24 written facts.
  - S_full (k all) under three position rules:
    - contiguous, read gated, with a gate-only read and a route-all stress read;
    - offset;
    - source.
  - W arms:
    - copy-erv, with a contiguous read and a stress read;
    - copy-k4, with a contiguous read;
    - match-k4, with a stress read;
    - match-k4-contig, distill-k4, ce-k4, tangent-k4, merged-k4, match-k4-L27, copy-k16 and match-k16;
    - skipped by the spec: distill-k1, ce-k1, distill-k16, ce-k16, copy-k1, match-k1 and copy-k4-L27.
  - N = 2 pair reads (plain and ordinal) for s_full, copy-erv and match-k4. Then B4: T0, T1, T1-same, T1-ctx, T2, T2-random and T2-both.
  - Smoke settings in the spec as run:
    - `gate_tau = 0.15`, commented "to be set from the seed-13 smoke's gate log";
    - the S_full require opened (`s_full_above = -1e9`, `s_full_share = 0.0`);
    - B4 thresholds opened, and `interference_above = -1e9`;
    - distill and ce chains of 5 steps, with sentinels every 2 writes;
    - `interim_at = 2`, commented "the efficacy interim after 2 writes". The interims in the base spec carry no `min_n`.
- **Registered predictions:** none for the smoke.
- **Outcome** (`x2_slots_smoke-s13.json`, `prelim.jsonl`, `markers.log`, `SCR/x2-smoke2.out`):
  - **Crash.**
    - At 06:14:30 in `b4-T2-random`: `RuntimeError: Expected all tensors to be on the same device ... cuda:0 and cpu`, at `x1.py:291` in `_shifted`.
    - The random directions were drawn on the CPU (`torch.randn(..., generator=gen)`, `source/x1.py:290`).
    - In the B4 tail's copy (entry 118) and in the current `x1.py:290-291`, they are moved with `.to(dk.device, dk.dtype)`.
    - Stages after `b4-T2-random` did not run.
  - **Early stop (efficacy interim)**:
    - when: 05:51:06, stage `match-k4-contig-write`, at writes 2, with n = 2 facts;
    - criterion: interim z ≥ 2.80 on match-k4-contig minus copy-erv-contig (the smaller of the swap and novel gaps, above .10);
    - reason as logged: "efficacy: z 2.845 >= 2.8 at writes 2";
    - result: match-k4-contig was written for 2 of its 4 memories.
    - The match-k4 interim at 05:46:56, also at 2 writes, did not stop.
    - Interim values (smoke seed 13, unscored, descriptive; not evidence): match-k4 − copy-erv .3256 [.2018, .4458], z 2.643; match-k4-contig − copy-erv-contig .307 [.2017, .4096], z 2.845; n = 2 each, bound 2.80.
  - **S_full**, 4 facts, gap closed against the run's one-note ceiling, swap / novel:

  | Read | Swap | Novel | Within 1 logit of pos_kv_all (swap, novel) | Largest difference (logits) |
  |---|---|---|---|---|
  | pos_kv_all | 1.000 | 1.0045 | | |
  | s_full-contig | .9335 | .8904 | 0/4, 1/4 | 5.25, 6.5 |
  | s_full-offset | .8818 | .8523 | 0/4, 0/4 | 6.5, 7.0 |
  | s_full-source | .9187 | .9128 | 1/4, 2/4 | 5.75, 8.0 |

  - `require-s_full` passed at 05:42:35, with value .8904 and its thresholds opened.
  - **Gate** (`gate_values.json`, written 06:25:39 from the run's logged gate values: 770 own prompts, 560 fact-free, 108 near-name):
    - own minimum .4378; fact-free maximum .0057; near-name range .079-.7465;
    - from tau .05 to .40: own hit rate 1.0 and fact-free false routes 0;
    - near-name opened: 1.0 at tau .05, .759 at .10-.30, .630 at .40;
    - at tau .50: own .9805.
  - **Behind the gate:**
    - s_full-contig, copy-erv, copy-erv-contig and match-k4 each read perplexity ratio 1.0, KL 0 and unrelated KL 0, with no capability change and `closed_exact` true.
    - Route-all stress perplexity ratios: copy-erv 1.028, match-k4 1.109, s_full-contig 1.151.
  - **B4 T0** (4 facts): no complete swap pair (identity pairs 0), so `flag-b4-T0-para` fired with value None. T0's swap gap is .008 [−.0098, .0296] against ceiling2.
  - **Smoke seed 13, unscored, descriptive; not evidence (Amendment 60's evidence standard counts only seeds 7 and 11).**
    - Source: `SCR/x2-smoke2-replay/decision.json` (06:15:08), a CPU decision replay of the result file after the crash. It is byte-identical to `SCR/x2-smoke2/decision-replay.json`.
    - Pair bootstrap over swap pairs; n = 4 facts unless stated.

    | Arm (smoke seed 13, unscored, descriptive; not evidence) | Swap | Novel |
    |---|---|---|
    | copy-erv (W0) | .4926 [.3429, .5465] | .3960 [.2123, .4877] |
    | copy-erv-contig | .5123 [.4190, .5556] | .4094 [.2466, .5070] |
    | copy-k4 | .1995 [.1522, .2231] | .1767 [.1301, .2128] |
    | copy-k4-contig | .2167 [.1612, .2512] | .1924 [.1301, .2426] |
    | match-k4 (W1) | .5764 [.4388, .8715] | .5481 [.3971, .6744] |
    | match-k4-contig (n = 2, stopped at the interim) | .7500 [.6260, 1.1892] | .6605 [.6506, .6667] |
    | distill-k4 (W2) | .7660 [.7438, .7884] | .6622 [.4726, .7542] |
    | ce-k4 (W3) | .6108 [.5430, .7905] | .5459 [.5180, .6012] |
    | tangent-k4 | .3941 [.2988, .5179] | .3803 [.2793, .4880] |
    | merged-k4 | .2020 [.0698, .5810] | .2237 [.0598, .5616] |
    | match-k4-L27 | .5764 [.4398, .8380] | .5526 [.3934, .6744] |
    | copy-k16 | .8522 [.6209, 1.0083] | .8210 [.5794, .9136] |
    | match-k16 | .7734 [.6349, .8937] | .7808 [.6729, .8216] |

    - Not run: copy-k4-L27, copy-k1, match-k1, and distill and ce at k = 1 and 16 (all skipped by the spec).
    - Contrasts (smoke seed 13, unscored, descriptive; not evidence), difference [95% interval]:
      - W1 − W0: .1521 [−.0086, .3686], n = 4, z .53 against the bound 1.98; does not pass.
      - W1c − W0c: .307 [.2017, .4096], n = 2, z 2.845 against 2.80; passes alone. Holm: neither contrast rejects (p .00222 against level .00128; p .298 against .0239). The primary does not pass.
      - W1 − W0contig .1387 [−.0302, .3333]; W1 − W0k .3714 [.242, .5256]; W2 − W0 .2662 [.2143, .3333]; W3 − W0 .1499 [.0351, .3699].
      - S_full contiguous − offset: .038 [.0234, .0766].
      - `decide` picked copy-k16 (primary .821), tied with match-k16.
    - N = 2 pair reads against ceiling2, swap / novel (smoke seed 13, unscored, descriptive; not evidence):
      - s_full-pair .6045 [.3815, .7787] / .7439 [.4795, .9685];
      - copy-erv-pair .3317 [.1630, .4594] / .3421 [.1475, .5052];
      - match-k4-pair .2010 [0, .4065] / .2654 [0, .6392].
      - Each "-ord" read gives the same values, so the three ordinal contrasts are 0.0 [0, 0].
      - In the result file, all six pair reads have `routes.multi` 0 (40 prefills each): every read loaded one memory. The four written memories are facts 0-3; their swap partners (facts 12-15) have no memory, and `slots.py:516-517` adds a partner only through `memory.select`.
    - B4 on 4 facts, swap against ceiling2 (smoke seed 13, unscored, descriptive; not evidence):
      - T1 .9490 [.9097, .9874]; T1-same .0750 [−.0323, .1798]; T1-ctx .2743 [.0710, .4732]; T2 .1946 [.0302, .3244];
      - T2-random and T2-both did not run (the crash).
      - Contrasts with T0: T1 .941 [.8918, .9779]; T1-same .067 [−.0387, .1703]; T1-ctx .2663 [.0645, .4637]; T2 .1866 [.015, .3008].
- **Status:** crashed (END 1 at 06:14:30, device mismatch in `_shifted`, since fixed). The B4 block was rerun as entry 118.
- **Artifacts:** `SCR/x2-smoke2/` (x2_slots_smoke-s13.json, prelim.jsonl, markers.log, argv.json, source/, gate_values.json, decision-replay.json at 06:15:08); `SCR/x2-smoke2-replay/decision.json`; `SCR/x2-smoke2.out`.

### 118. x2_b4tail_s13, the B4 tail rerun on seed 13

- **ID and time:** 118. `x2_b4tail_s13`: 2026-11-06T06:48:23-06:00 to 06:56:24, `x2_b4tail_s13-END 0` (the run's own markers).
  - A dry run (`dry: true`) ran at 06:25:24-06:25:25 in `SCR/b4tail/dry/`.
  - There is no campaign marker.
  - In the result JSON, `status` is "done" and `stops` is empty.
- **Registered in:** none. The spec comment reads "scratch; not a registered run". Reported in exp 18 Amendment 67 (B4 machinery).
- **Construction:**
  - Command (`argv.json`): `SCR/dev/scripts/v4/workshop/__main__.py SCR/b4tail/x2_b4tail_s13.toml --out SCR/b4tail/run`, run from the dev copy `SCR/dev`.
  - Spec sha256 `a4541ad6031d4355`; workshop hash `692f89a346056ab4`, with `source_changed_since_launch` false.
  - The spec includes `REPO/.../x2_slots_smoke.toml` (seed 13) with `arm_events = [0, 24]`: 24 facts, 12 swap pairs.
  - It reads a floor and ceiling2, then B4 T0, T1, T1-same, T1-ctx, T2, T2-random and T2-both.
  - Checks: `flag-b4-T0-para` (para identity share ≤ .667); `require-b4-T0` and `require-b4-T1`, both with thresholds opened.
- **Registered predictions:** none.
- **Outcome** (`x2_b4tail_s13-s13.json`):
  - T0, both notes encoded alone, against ceiling2: swap gap −.0127 [−.0241, −.0008], n = 24.
  - T0 identical extracted values within a pair: para 11/12 (pair 7/19 differs), infer 11/12, use 9/12, recall_all 6/12.
  - The flag did not fire (para share .9167).
  - **Smoke seed 13, unscored, descriptive; not evidence (Amendment 60's evidence standard counts only seeds 7 and 11).**
    - B4's metric is the swap gap against ceiling2 (24 facts, 12 swap pairs). Intervals are stored only for T0 and T1, in the require stages; the other intervals were not recomputed. Novel gaps are points.
    - Identity counts are by extracted value. "Written" is the share of K/V written.

    | Read (smoke seed 13, unscored, descriptive; not evidence) | Swap | Novel | Identity: para, infer, use, recall_all | Written |
    |---|---|---|---|---|
    | T0 | −.0127 [−.0241, −.0008] | .8096 | 11, 11, 9, 6 /12 | .9045 |
    | T1 | .9419 [.8952, .9978] | .9554 | 0, 0, 0, 0 /12 | .9635 |
    | T1-same | .0389 | .8341 | 10, 10, 9, 12 /12 | 1.0 |
    | T1-ctx | .1606 | .6638 | 4, 4, 4, 4 /12 | 1.0 |
    | T2 | .1476 | .7984 | 5, 5, 2, 3 /12 | .9045 |
    | T2-random | −.0147 | .7933 | 9, 9, 9, 8 /12 | .9045 |
    | T2-both | .0068 | .6475 | 11, 10, 8, 5 /12 | .9045 |

    - T2 here is the token-averaged shift that `x1.py:250-295` implements (C37, item 4).
- **Status:** valid. It is a scratch check on the unscored seed.
- **Artifacts:** `SCR/b4tail/` (x2_b4tail_s13.toml, run/ with x2_b4tail_s13-s13.json, markers.log, argv.json, source/; dry/; run.log).

### 119. x2_sfull_diag_s13, S_full position diagnostic on seed 13

- **ID and time:** 119. `x2_sfull_diag_s13`: 2026-11-06T06:56:46-06:00 to 06:58:01, `x2_sfull_diag_s13-END 0`.
  - A dry run ran at 06:50:06-06:50:07.
  - There is no campaign marker.
  - In the result JSON, `status` is "done" and `stops` is empty.
- **Registered in:** none (the spec comment says "scratch, machinery only"). It is the source of Amendment 67's 8-fact figures; Amendment 70 calls it "the diagnostic".
- **Construction:**
  - Command: `SCR/dev2/scripts/v4/workshop/__main__.py SCR/sfdiag/x2_sfull_diag_s13.toml --out SCR/sfdiag/run`, from the dev copy `SCR/dev2`.
  - Spec sha256 `42eb41230f8b430c`; workshop hash `9c6a3878f98b8af1`.
  - Seed 13, 8 facts (`arm_events = [0, 8]`). It reads a floor, the one-note ceiling and pos_kv_all (verdicts only).
  - One S_full memory (k all, written by copy) is read solo with route all under eight conditions: four position rules × two visibility settings.
    - Rules: contiguous, aligned, offset and source.
    - Visibility "turn": the slots are visible from the user header's newline.
    - Visibility "content": they are visible from the first content token.
- **Registered predictions:** none.
- **Outcome** (8 facts; gap closed against the one-note ceiling; per-fact |Δ| < 1 logit; largest |Δ| against pos_kv_all):

  | Read | Swap | Novel | < 1 vs pos_kv_all (swap, novel) | < 1 vs ceiling | Largest Δ vs pos_kv_all |
  |---|---|---|---|---|---|
  | pos_kv_all | .9963 | .9964 | | 8/8, 8/8 | |
  | turn, contiguous | .9112 | .8910 | 0/8, 2/8 | 0/8, 1/8 | 5.25, 6.5 |
  | turn, aligned | .9790 | .9799 | 3/8, 5/8 | 6/8, 5/8 | 2.0, 2.75 |
  | turn, offset | .8656 | .8756 | 0/8, 0/8 | 0/8, 0/8 | 6.5, 7.0 |
  | turn, source | .9026 | .9348 | 1/8, 5/8 | 0/8, 4/8 | 5.75, 8.0 |
  | content, contiguous | .8841 | .8566 | 0/8, 0/8 | 0/8, 0/8 | 5.5, 7.75 |
  | content, aligned | .9667 | .9609 | 2/8, 6/8 | 3/8, 5/8 | 2.0, 3.25 |
  | content, offset | .8397 | .8519 | 1/8, 0/8 | 1/8, 0/8 | 7.5, 6.5 |
  | content, source | .8705 | .8945 | 0/8, 1/8 | 0/8, 1/8 | 6.25, 7.75 |

  - With ≤ 1 logit in place of < 1, turn-aligned agrees on 5/8 and 5/8 against pos_kv_all, and on 6/8 and 6/8 against the ceiling.
  - Every read opened the own memory on all 48 prefills.
- **Status:** valid. It is a scratch machinery diagnostic.
- **Artifacts:** `SCR/sfdiag/` (x2_sfull_diag_s13.toml, run/ with x2_sfull_diag_s13-s13.json, markers.log, argv.json, source/; dry/; run.log).

### 120. x2_slots on seed 7, stopped at the machinery check

- **ID and time:** 120. `x2-s7`: START 2026-11-06T07:47:35-06:00, END 08:07:31, exit 0 (campaign `x2-s7-END 0`).
  - The run's own markers span 07:47:42 to 08:07:29 and end with `x2_slots-END stopped-early`.
  - Campaign 08:07:31: `x2-s11-NOT-STARTED (seed 7 rc=0 or machinery require failed)`.
  - In the result JSON, `status` is "stopped-early".
- **Registered in:** exp 18 Amendment 65 (05:40:20), with Amendment 67's decisions (07:01:00). The stop is recorded in Amendment 69 (08:11:44).
- **Construction:**
  - Chain `V3/x2_chain.sh` (07:47:35): seed 7, then seed 11 only if seed 7 exits 0 and its markers hold no `require-s_full-STOPPED`.
  - Command (`argv.json`): `REPO/scripts/v4/workshop/__main__.py scripts/v4/workshop/specs/x2_slots.toml --out V3/x2-slots-s7`.
  - Spec sha256 `83f8e6829171a0d4`, since changed. Workshop hash `b63c145a7363b768`, with `source_changed_since_launch` false.
  - Seed 7, 24 facts, `gate_tau = 0.20`.
  - The floor and the one-, two- and 24-note ceilings are read in the run and checked per fact against X1 and x1f. pos_kv_all is read too.
  - S_full (k all) under aligned (the machinery check), contiguous, offset and source. s_full-aligned also has a gate-only read and a route-all stress read.
  - `require-s_full` (source `specs/x2_slots.toml:328-337`):
    - s_full-aligned at least .97 (point, the smaller of swap and novel);
    - |Δ| < 1 logit against pos_kv_all on at least 60% of facts;
    - |Δ| < 3 logits on 100%;
    - otherwise `stop_run`.
  - The W arms, B4 and the later stages were set to follow. None ran.
- **Registered predictions:** X2's, from Amendment 65 as changed by Amendment 67; they are listed under entry 123.
- **Outcome** (`V3/x2-slots-s7/x2_slots-s7.json`, `markers.log`):
  - The in-run floor, ceiling and ceiling2 equal X1's on every per-fact margin key (max |Δ| 0.0, n = 24); ceiling24 equals x1f's.
  - pos_kv_all: 1.0019 / 1.0038.
  - S_full gap closed (swap / novel):
    - aligned .9806 [.9578, 1.0008] / .975 [.9527, .9938];
    - contiguous .9154 / .9179;
    - offset .9017 / .8994;
    - source .9505 / .9382.
  - Aligned against pos_kv_all, per fact:
    - |Δ| < 1 logit on 6/24 swap (25.0%) and 10/24 novel (41.7%);
    - |Δ| < 3 on 23/24 each;
    - largest 3.25 and 3.0; signed mean −.583 and −.781.
  - Per-fact share of pos_kv_all's gap over the floor:

  | Read | Swap: median, minimum, facts ≥ .90 | Novel: median, minimum, facts ≥ .90 |
  |---|---|---|
  | aligned | .962, .840, 22/24 | .964, .892, 23/24 |
  | contiguous | .911, .720, 14/24 | .916, .746, 13/24 |
  | offset | .899, .720, 12/24 | .902, .635, 12/24 |
  | source | .947, .520, 16/24 | .932, .794, 19/24 |

  - Mean reworded margins, aligned against pos_kv_all: true 22.31 vs 21.77; swap −4.53 vs −5.66; novel −2.91 vs −4.23.
  - s_full-aligned:
    - gated non-destructiveness: perplexity ratio 1.0, KL 0, `closed_exact` true, false_route 0;
    - gate read: own prompts opened .9792 of 48; near-name opened .625;
    - stress read: perplexity ratio 1.1699, KL .198, unrelated KL .413.
  - **Early stop:**
    - when: 08:07:29, stage `require-s_full`;
    - criterion: Amendment 67's tolerance as implemented;
    - preliminary numbers: value .975 (n = 24) passes .97. Agreement fails: 25.0% and 41.7% within 1 logit, against 60%; 95.8% within 3, against 100%;
    - reason as logged: "s_full-aligned closes 0.975 of the gap (bound point), outside [0.97, inf], or disagrees per fact: …";
    - result: outcome machinery_failed, action stop_run.
  - No W arm ran. Seed 11 was not started.
- **Status:** stopped early (exp 18 Amendment 69). It is superseded by entry 123, a restart from scratch under the exact-mode check.
- **Artifacts:** `V3/x2-slots-s7/` (x2_slots-s7.json, prelim.jsonl, markers.log, argv.json, source/); `V3/x2-s7.out`; `V3/x2_chain.sh`.

### 121. x2_followup_smoke on seed 13

- **ID and time:** 121. `x2_followup_smoke`, seed 13: 2026-11-06T08:29:10-06:00 to 09:22:47, `x2_followup_smoke-END 0`, 53.6 min. PID 2753378 (CAMPAIGN.md 09:17:27).
  - Campaign NOTE at 09:23:02: "follow-up smoke PID 2753378 exited". There is no START or END line.
  - In the result JSON, `status` is "done" and `stops` is empty.
- **Registered in:** exp 18 Amendment 69 (08:11:44) allows "the follow-up machinery smoke (B1, B2, v\*+slots, N = 224) on seed 13 only, which is never scored". Its S_full exact read is the GPU part of Amendment 70's validation (entry 122).
- **Construction:**
  - Command: `SCR/dev/scripts/v4/workshop/__main__.py scripts/v4/workshop/specs/x2_followup_smoke.toml --out SCR/fu-smoke`, from the dev copy `SCR/dev`.
  - Spec sha256 `88855f26c20dfaec`. It includes `x2_followup.toml`, which includes `x2_slots.toml`.
  - Workshop hash `770eb8a1a34229dc` (the same as entry 123), with `source_changed_since_launch` false.
  - Seed 13, disjoint from seeds 7 and 11 (overlap 0 and 0).
  - On all 24 facts, in the run: floor, ceiling, ceiling2 and pos_kv_all. S_full is written and read under exact, aligned, contiguous, offset and source.
  - `require-s_full` (exact) is descriptive in the smoke (`s_full_descriptive = true`); `require-s_full-aligned` is descriptive.
  - Arms on facts 0-3:
    - match-k4 (W1, contiguous) and its N = 2 pair read;
    - match-k4-joint (B1) and match-k4-conj (B2), each read alone and as a pair;
    - match-k4-L19, vstar-L14 and vstar-slots;
    - N = 224: the n224 store, int-gate1 with its require opened, pool300 with 6 distractors (events 60-66), then int224-gate1, int224-gate and int224-all;
    - then `decide` and save-slots.
- **Registered predictions:** none.
- **Outcome** (`SCR/fu-smoke/x2_followup_smoke-s13.json`, `decision.json`, `markers.log`):

  | Read (24 facts) | Swap | Novel | < 1 logit vs pos_kv_all (swap, novel) | Largest Δ | Signed mean Δ |
  |---|---|---|---|---|---|
  | pos_kv_all | .9957 | .9992 | | | |
  | s_full-exact | .9946 [.9864, 1.0030] | .9962 [.9922, 1.0003] | 24/24, 24/24 | .608, .437 | −.028, −.079 |
  | s_full-aligned | .9698 [.9316, .9966] | .9806 [.9494, 1.0043] | 11/24, 14/24 | 3.095, 4.313 | −.644, −.490 |
  | s_full-contig | .9223 | .9316 | 7/24, 8/24 | 5.348, 7.065 | −1.829, −1.779 |
  | s_full-offset | .9008 | .9202 | 5/24, 6/24 | 6.554, 7.163 | −2.363, −2.080 |
  | s_full-source | .9506 | .9717 | 5/24, 13/24 | 5.769, 8.210 | −1.124, −.725 |

  - `require-s_full`: passed (exact .9946; agreement 1.0 and 1.0, against .9).
  - `require-s_full-aligned` (descriptive): not passed. The value .9698 is under .97; within 1 logit .4583 and .5833 (against .6); within 3 logits .9583 and .9167 (against 1.0).
  - B1, B2, v\*+slots and N = 224 ran to their END markers with no error.
  - **Smoke seed 13, unscored, descriptive; not evidence (Amendment 60's evidence standard counts only seeds 7 and 11).**
    - Source: `SCR/fu-smoke/decision.json`. The arms ran on facts 0-3 (n = 4), with the pair bootstrap.

    | Read (smoke seed 13, unscored, descriptive; not evidence) | Swap | Novel |
    |---|---|---|
    | match-k4 (W1) | .5739 [.4239, .8492] | .5503 [.3860, .6605] |
    | match-k4-joint (B1) | .5419 [.3367, .9858] | .5145 [.3641, .7153] |
    | match-k4-conj (B2) | −.0616 [−.1429, .0782] | −.0224 [−.1336, .1706] |
    | match-k4-L19 | .4901 [.3866, .7263] | .4743 [.3836, .5721] |
    | vstar-L14 | −.0320 [−.0615, −.0053] | .0000 [−.0218, .0342] |
    | vstar-slots | .4975 [.3819, .6904] | .4855 [.3949, .5556] |
    | int-gate1 (N = 24, gated top-1) | .5764 [.4388, .8715] | .5481 [.3971, .6744] |
    | int224-gate1 (N = 224, gated top-1) | .5764 [.4388, .8715] | .5481 [.3971, .6744] |
    | int224-gate (N = 224, gated) | .5764 [.4388, .8715] | .5481 [.3971, .6744] |
    | int224-all (N = 224, softmax) | .3276 [.2605, .4226] | .2975 [.2198, .3814] |
    | match-k4-pair (N = 2, W1; against ceiling2) | .3716 [.2370, .4734] | |
    | match-k4-joint-pair (N = 2, B1; against ceiling2) | .3509 [.2343, .4487] | |
    | match-k4-conj-pair (N = 2, B2; against ceiling2) | −.0399 [−.1073, .0290] | |

    - Contrasts (smoke seed 13, unscored, descriptive; not evidence):
      - B1 − W1 at N = 2: −.0207 [−.1698, .0913]; B2 − W1 at N = 2: −.4115 [−.5378, −.2444];
      - B1 − W1: −.0358 [−.2267, .1438]; B2 − W1: −.6119 [−.6482, −.4773];
      - vstar-slots − match-k4-L19: .0112 [−.128, .1242]; vstar-slots − vstar-L14: .5175 [.402, .599];
      - N = 224 − N = 24, gated top-1: 0.0 [0, 0].
      - `decide` picked match-k4-L19 (primary .4743), tied with match-k4, match-k4-joint and vstar-slots.
    - Gate in this run (tau .20): own prompts n = 300, minimum .3521, opened 1.0; near-name n = 40, opened .75; fact-free n = 200, maximum .0057, opened 0.
    - Routing (`routes`):
      - every N = 2 read (match-k4-pair, match-k4-joint-pair, match-k4-conj-pair) has `routes.multi` 0 of 40 prefills: each loaded one memory. `slots.py:516-517` adds the partner only through `memory.select`, and the partners of facts 0-3 have no memory.
      - int224-all has `multi` 88 of 88; int-gate1, int224-gate1 and int224-gate have 0.
    - Exp 18 Amendment 72 item 5 states the consequence: the .372 is not a binding number, and B1 and B2 at N = 2 were not tested here (C37).
- **Status:** valid. It is an unscored smoke.
- **Artifacts:** `SCR/fu-smoke/` (x2_followup_smoke-s13.json, decision.json, prelim.jsonl, markers.log, argv.json, source/, stores/ with 10 .pt files); `SCR/fu-smoke.out`.

### 122. Exact-mode validation of the slot machinery

- **ID and time:** 122. Recorded in exp 18 Amendment 70 (2026-11-06T08:52:55-06:00).
  - GPU part: entry 121's `s_full-exact` stages (write 08:32:25-08:35:52, read 08:35:52-08:36:57) and its `require-s_full` (08:49:05).
  - CPU part: a tiny-model test. When it ran was not established.
- **Registered in:** exp 18 Amendment 69 (08:11:44). The exact mode becomes the machinery check, held to Amendment 60's rule (≥ .97, and |Δ| < 1 logit on ≥ 90% of facts). A CPU or tiny-model test of exactness comes before any GPU run.
- **Construction:**
  - CPU test: `REPO/scripts/v4/workshop/tests/test_slots.py:205-206`, `test_exact_slots_equal_the_note_written_in_place` (facts 0 and 3; file time 08:49:47).
    - It asserts that every logit after the note differs from pos_kv_all's (the note's encode-once K/V written in place) by under 1e-5.
    - The prefix agrees to 1e-5.
    - With no slots, the prompt is the note hidden; other slots change the logits.
  - GPU read: S_full exact on 24 seed-13 facts (entry 121), with fp32 margins.
  - Amendment 70 also reports a scan of every stage spec for hidden tokens in slot reads.
- **Registered predictions:** Amendment 69's rule above.
- **Outcome:**
  - CPU: the test run behind Amendment 70's statement was not identified. The suite log `SCR/real-tests3.raw` (09:14:19) reports 114 passed and 1 skipped (a GPU test), exit 0.
  - GPU:
    - S_full exact .9946 [.9864, 1.0030] (swap) and .9962 [.9922, 1.0003] (novel);
    - all 24 facts within 1 logit of pos_kv_all on both;
    - largest |Δ| .6082 and .4369; signed mean −.028 and −.079;
    - against the one-note ceiling: also 24/24, largest .997 and .761.
  - Aligned on seed 13 (descriptive): .9698; 46% and 58% within 1 logit; signed mean −.644 and −.490.
  - Hide-mask scan, rechecked on the result JSONs of entries 116-120: no slot read's condition carries a hide or keep key. Entries 116 and 118 have no slot read with a result. The keys present are slots, active, route, idle_route, tau, rope and visible.
  - Not recomputed: Amendment 70's correlations with note length (r −.22) and distance (r ≤ .08), which need a tokenizer pass.
- **Status:** valid.
- **Artifacts:** as entry 121; `REPO/scripts/v4/workshop/tests/test_slots.py`; `SCR/real-tests3.raw`.

### 123. x2_slots on seed 7, relaunch "a69"

- **ID and time:** 123. `x2-s7-a69`: START 2026-11-06T09:23:02-06:00 (campaign), after the NOTE "follow-up smoke PID 2753378 exited; launching X2 a69" at the same second.
  - Run PID 2762842 (CAMPAIGN.md 09:47:26).
  - The run's own markers start at 09:23:08.
  - At the 14:25 pass it was running (last marker read `n24g-s_full-START` at 14:23:03). It ended at 14:56:06 with `status` "done" (Outcome, End).
  - At 14:31:38 its parent chain, `x2_chain_a69.sh` (PID 2761429), was stopped by exact PID (campaign NOTE 14:31:38; exp 18 Amendment 72). The run continues. `ps` at about 14:40 shows its parent as PID 1472 (`systemd --user`), and PID 2761429 is gone.
    - The replacement chain `V3/x2_chain_a72.sh` (PID 2825041, started 14:31:35, parent 1472) waits for PID 2762842.
    - It then reads the run JSON's `status` and writes `x2-s7-a69-END status=…` to the campaign `markers.log`, because it cannot see the exit code.
    - It starts seed 11 only if that status is "done" and the run's markers hold no `require-s_full-STOPPED` (C37).
- **Registered in:** exp 18 Amendment 65 (05:40:20), as changed by Amendments 66 (05:43:44), 67 (07:01:00), 68 (08:05:39), 69 (08:11:44) and 70 (08:52:55). Amendment 71 (13:43:47) compares the implemented stop rules with the registration.
- **Construction:**
  - Chain `V3/x2_chain_a69.sh` (09:15:02, PID 2761429 per CAMPAIGN.md 09:17:27):
    - it waits for PID 2753378;
    - it runs seed 7 into `V3/x2-slots-s7-a69`;
    - it runs seed 11 (`x2_slots_s11.toml` into `V3/x2-slots-s11-a69`) only if seed 7 exits 0 and its markers hold no `require-s_full-STOPPED`.
    - This chain was stopped at 14:31:38 and replaced (above; C37). Seed 11 now runs the trimmed spec into `V3/x2-slots-s11-a72`.
  - Command (`argv.json`): `REPO/scripts/v4/workshop/__main__.py scripts/v4/workshop/specs/x2_slots.toml --out V3/x2-slots-s7-a69`, run from `REPO`.
  - Spec sha256 `1a9b186daf16d8a3`, the same as the file now (08:49:47). Workshop hash `770eb8a1a34229dc`, with `source_changed_since_launch` false.
  - Model: Qwen3-8B in bf16, run in the workshop's own decoder. Events: seed 7, a pool of 60, 24 written, unseen 24-52.
  - Reference reads in the run: floor, ceiling and ceiling2, each checked per fact against X1; ceiling24, checked against x1f; pos_kv_all.
  - Slots and gate:
    - slot layers L0-35 (short arms L0-27);
    - position rules exact, aligned, contiguous, offset and source;
    - single-memory reads behind the comparator gate (route "gate", `gate_tau = 0.20`, keys at L12/14/16);
    - fact-free prompts load one memory at a time behind the same gate;
    - route "all" only in the `*-stress` reads.
  - Machinery check (`x2_slots.toml:362-369`): `require-s_full` on s_full-exact.
    - It needs at least .97 (point, the smaller of swap and novel) and |Δ| < 1 logit against pos_kv_all on at least 90% of facts, else `stop_run`.
    - Every note token is included, "Note:" too, with fp32 margins.
    - `require-s_full-aligned` (Amendment 67's rule) is descriptive.
  - Arms:
    - copy-erv (W0), also read under aligned and contiguous, with a stress read;
    - copy-k4, with a contiguous read;
    - match-k4 (W1, offset), with a stress read;
    - match-k4-aligned (W1, aligned) and match-k4-contig (descriptive);
    - distill-k4 (W2: match, then 40 steps of distillation at rate 1e-2, stop .02);
    - ce-k4 (W3: 40 steps of cross-entropy, stop .05);
    - tangent-k4, merged-k4, copy-k4-L27, match-k4-L27, copy-k1, match-k1, copy-k16 and match-k16;
    - skipped: distill and ce at k = 1 and 16.
  - Registered contrast (spec comment, `decision.primary_test`):
    - W1 − W0 at k = 4, single memory, against the one-note ceiling, each arm's primary the smaller of its swap and novel gaps;
    - under offset (match-k4 − copy-erv) and aligned (match-k4-aligned − copy-erv-aligned), each by more than .10;
    - Holm across the two, O'Brien-Fleming final z 1.98;
    - efficacy interim at 12 writes of each registered W1 (z ≥ 2.80, `min_n = 12`, then continue; `x2_slots.toml:469, 499`).
  - Then:
    - N = 2 pair reads (S_full, W0, W1; contiguous and ordinal);
    - B4 (T0-T2-both; `require-b4-T0` below .10; `require-b4-T1` upper bound at least .25);
    - routing among N = 24 behind the gate;
    - interference, if a k = 4 arm closes .5;
    - then `decide`.
  - Stop rules (`[defaults.slot_write.progress]`, `x2_slots.toml:167-186`):
    - sentinel reads every 6 writes on the first 3 and latest 3 memories: reworded verdicts, plus non-destructiveness on 2,048 tokens, 10 prompts, 10 capability items and 10 known facts;
    - `stop_if` both gaps < .1 from write 12 (end_arm, outcome failed);
    - `stop_if` perplexity ratio > 1.1 (judge mean; end_arm, outcome destructive);
    - the S_full writes carry `stop_if = []` (lines 238-303);
    - the file `<out>/STOP` is watched (`progress.py:20, 333`).
- **Registered predictions** (exp 18 Amendment 65; the README gives no author label):
  1. W0 (copy-erv) about .55; W1 at least .70.
  2. W1 − W0 at least .10 under at least one mode.
  3. W2 (distillation) at least W1; W3 (cross-entropy) no better than W2.
  4. The contiguous mode beats offset by at least .05 for W1.
  5. Non-destructiveness behind the gate:
     - general-text perplexity ratio ≤ 1.01;
     - mean KL on unrelated prompts ≤ .01 nats;
     - no capability loss;
     - false_route ≤ .01;
     - own-prompt hit rate ≥ .95.
  6. Near names: about .875 wrong value with the gate off, and ≤ .25 with it on.
  7. B4 (Amendments 61 and 64):
     - T1 ≥ .60 of the two-note swap ceiling;
     - para identity ≤ 3/12;
     - T1-same ≤ .15 and T1-ctx ≤ .25;
     - T2 ≥ .40, with both controls ≤ .10.
  - Primary: W1 − W0 at k = 4. "Supported" if its 95% lower bound exceeds .10 on a seed, "established" if on both seeds.
  - Falsifier: W1 − W0's upper bound < .10 under both modes on both seeds.
  - Early stops (registered):
    - the machinery requirement;
    - the O'Brien-Fleming efficacy interim at 12 facts;
    - W-arm futility (upper bound over W0 < 0 at 12 facts);
    - Amendment 61's B4 rules;
    - the non-destructiveness `stop_if`, behind the gate only.
  - Changes:
    - Amendment 66: prediction 6 is descriptive, not scored.
    - Amendment 67:
      - aligned replaces contiguous as co-primary; contiguous is descriptive;
      - `gate_tau` .20;
      - writing continues after an efficacy stop, with the contrast kept to the interim's 12 facts;
      - the k1/k16 distill and ce arms are not run.
    - Amendment 68: the verdict rule (C33).
    - Amendments 69 and 70: the machinery check becomes S_full exact under Amendment 60's rule; aligned agreement is descriptive.
- **Outcome:** in progress. The results will be entered when the run ends. Recorded so far:
  - `require-s_full-END 0` at 09:44:52, so the machinery check passed.
  - The interim reads `match-k4-write-interim` (ended 10:12:23) and `match-k4-aligned-write-interim` (ended 10:36:02) ran with no stop.
  - **Early stop 1, copy-k1:**
    - when: 13:30:44, stage `copy-k1-write`, at write 12;
    - preliminary numbers (6 sentinel facts, ratio_ci over swap pairs):
      - swap −.0909 [−.252, .0566], novel −.0551 [−.1331, .0514];
      - at write 6: −.0528 and −.0084;
      - safety at write 12: perplexity ratio 1.0, KL 0, unrelated KL 0, capability lost 0;
      - route: false_route 0, own prompts opened 18/18;
    - criterion: `stop_if` both gaps < .1 from write 12 (`x2_slots.toml:180-184`);
    - reason as logged: "gap:verdicts:reworded.paired_swap -0.091 [-0.252, 0.057] n=6: interval wholly below 0.1; gap:verdicts:reworded.paired_novel -0.055 [-0.133, 0.051] n=6: interval wholly below 0.1 at writes 12";
    - result: end_arm, outcome failed. The run continued, and match-k1 started at 13:30:45.
  - **Early stop 2, match-k1:**
    - when: 13:38:20, stage `match-k1-write`, at write 12;
    - preliminary numbers:
      - swap −.1058 [−.2059, .0038], novel −.0812 [−.1513, −.0028];
      - at write 6: −.0513 and −.0084;
      - safety and route as for copy-k1;
    - criterion: the same rule;
    - reason as logged: "gap:verdicts:reworded.paired_swap -0.106 [-0.206, 0.004] n=6: interval wholly below 0.1; gap:verdicts:reworded.paired_novel -0.081 [-0.151, -0.003] n=6: interval wholly below 0.1 at writes 12";
    - result: end_arm, outcome failed. The run continued, and copy-k16 started at 13:38:20.
  - Campaign NOTEs for the two stops are at 13:31:44 and 13:43:47.
  - The lead read interim gap values at the PI's request at 12:21 (CAMPAIGN.md 12:21:08; Amendment 71). They are not entered here.
  - **End:**
    - the run's markers end `save-slots-END 0` and `x2_slots-END 0` at 14:56:06;
    - the result JSON (saved 14:56:06) has `status` "done";
    - `decision.json` was written at 14:56:02;
    - campaign `markers.log` 14:56:36 (written by `x2_chain_a72.sh`): `x2-s7-a69-END status=done`.
  - Exp 18 Amendment 74 (item 2) closes X2 on seed 7 and puts the result amendment after the M0 re-score. That amendment is Amendment 76 (15:53:35), item 1 (C42).
  - **Result under M0** (`V3/rescore/x2_slots-s7.final.m0.md` and `.json`, 15:59:02, re-scored from `V3/rescore/x2_slots-s7.final.json`, 14:57:56, a copy of the result JSON saved 14:56:06 with 120 stages):
    - Conventions of the re-score: margins in logits, mean over facts; "yes" = margin > 0; d′ is true claims against swap lures; intervals 95%, t-widened swap-pair cluster bootstrap. Two lure columns: "+1" (Amendment 72: the upper bound of swap − floor < +1 logit) and "+3" (Amendment 76: ≤ +3 logits).
    - Contrasts (the file's "Contrasts" table):

      | Contrast | Family | Paired gap (registered metric) | d′ gap, reworded | d′ gap, plain | Holm (paired, t) | Arm's lures NI, +1 / +3 |
      |---|---|---|---|---|---|---|
      | W1 − W0 (match-k4 − copy-erv) | registered | .046 [−.094, .232] | −.043 [−.435, .443] | −.042 [−.469, .280] | no (p .761) | passes / passes |
      | W1a − W0a (match-k4-aligned − copy-erv-aligned) | registered | −.003 [−.141, .173] | −.043 [−.413, .411] | −.042 [−.469, .280] | no (p .913) | passes / passes |
      | W1 − W0k (match-k4 − copy-k4) | Amendment 72, slot-matched | .286 [.171, .419] | .059 [−.258, .600] | .082 [−.151, .313] | rejects (p .0037) | passes / passes |
      | W2 − W0k (distill-k4 − copy-k4) | Amendment 72, slot-matched | .434 [.344, .511] | .171 [−.021, .423] | .395 [.143, .592] | rejects (p 1e-06) | fails / fails |
      | W2 − W0 (distill-k4 − copy-erv) | secondary | .194 [.114, .290] | .068 [−.293, .358] | .271 [−.033, .345] | no (p .019) | fails / fails |
      | W3 − W0 (ce-k4 − copy-erv) | secondary | .003 [−.090, .114] | .177 [−.191, .459] | −.192 [−.564, .122] | no (p .968) | fails / fails |
      | W1c − W0c (match-k4-contig − copy-erv-contig) | secondary | .037 [−.102, .224] | −.040 [−.452, .492] | .000 [−.405, .279] | no (p .795) | passes / passes |

    - Per-read figures (d′; swap − floor in logits; d′ gap closed):
      - reworded: floor −.14; ceiling 2.83, −1.3 [−7.1, 5.1]; s_full-exact 2.83, −1.4 [−7.0, 5.0]; copy-erv 2.05, .7 [−1.1, 2.0], .74 [.47, 1.08]; copy-k4 1.75, −1.0 [−3.7, 1.2], .64 [.37, .84]; match-k4 1.92, −4.5 [−8.5, −.5], .70 [.35, 1.21]; distill-k4 2.26, 4.3 [−2.6, 11.6], .81 [.67, .93]; ce-k4 2.58, .4 [−4.3, 5.0], .92 [.77, 1.01];
      - plain: floor .00; ceiling 2.83, −14.5 [−20.1, −9.4]; copy-erv 1.29, −6.6 [−11.4, −2.4], .46 [.20, .97]; copy-k4 .94, −1.3 [−4.4, 1.1], .33 [.09, .65]; match-k4 1.17, −6.7 [−11.6, −2.6], .41 [.20, .69]; distill-k4 2.05, −1.5 [−10.8, 7.3], .73 [.46, .94]; ce-k4 .74, −3.3 [−9.6, 2.8], .26 [.05, .58].
    - Raw check: every figure in Amendment 76's table and per-arm list matches these files. The "+3" column was re-derived for all 100 rows (C42, item 2).
    - Registered verdict (Amendment 76, item 1): the registered primary undecided; "weight memory" not supported (W2 fails the lure condition on either bound); "compressed context" not established; one seed, not evidence under Amendment 60. The write question moves to X13.
- **Status:** valid; run complete (done). The registered primary is undecided on seed 7 (Amendment 76); no second seed is run for the W arms (Amendment 74).
- **Artifacts:** `V3/x2-slots-s7-a69/` (x2_slots-s7.json, decision.json, prelim.jsonl, markers.log, argv.json, source/, stores/); `V3/x2-s7-a69.out`; `V3/x2_chain_a69.sh`; `V3/x2_chain_a72.sh`. A 14:30 copy of the JSON is at `V3/evidence-20261106/snap-s7-1430.json`. The M0 re-score: `V3/rescore/x2_slots-s7.final.json`, `.final.m0.json`, `.final.m0.md` (and the pre-Amendment-76 versions, `.final.m0.pre-a76.json` and `.md`, 15:58:59).

### 124. x2_slots_s11 trimmed ("a72"), seed 11, stopped early at the machinery stages

- **ID and time:** 124. `x2-s11-a72`: START 2026-11-06T14:56:36-06:00 (campaign, written by `x2_chain_a72.sh` after seed 7's END), END 15:13:48, `x2-s11-a72-END 0`.
  - The run's own markers span 14:56:45 to 15:11:14. The last line is `s_full-aligned-START` (the read), with no END.
  - Run PID 2831760 (exp 18 Amendment 74).
  - Campaign NOTE 15:13:55: stopped early by the lead, by exact PID.
  - In the result JSON (last saved 15:11:14), `status` is "running" and `stops` is empty. The process ended before it could save again.
- **Registered in:** exp 18 Amendment 65 (seed 11), as trimmed by Amendment 72 (C37). The stop is recorded in Amendment 74, item 1 (C40).
- **Construction:**
  - Command (`argv.json`): `REPO/scripts/v4/workshop/__main__.py V3/specs/x2_slots_s11_trim.toml --out V3/x2-slots-s11-a72`, run from `REPO`.
  - Spec sha256 `2ade087fab165404` (the trim spec of C37). Workshop hash `770eb8a1a34229dc`, with `source_changed_since_launch` false.
  - Seed 11 with seeds 7 and 13 excluded. The `disjoint` stage records overlap 0 with both, and redraws index 13 (Mimowa, zuveja) and index 36 (Kelosi, fihoti), as in C30.
  - The floor, ceiling, ceiling2 and ceiling24 are read in the run (no X1 import for seed 11). Then come the background, pos_kv_all and S_full under exact, aligned and contiguous (offset and source skipped).
- **Registered predictions:** X2's (entry 123), with Amendment 72's lure condition.
- **Outcome** (`x2_slots_s11-s11.json`, `markers.log`):
  - **Background whitening:**
    - rebuilt in the run (14:59:26-15:03:24, 238 s by the markers);
    - key `0c8b1eff207fb7b5…`, 428,593 tokens, 5,800 texts;
    - cache file `diag/whiten-cache/whiten-0c8b1eff207fb7b544b2.pt`, written 15:03:24.
    - Seed 7 (entry 123) loaded `whiten-ef4d04d06327c6bbae7f.pt` (written 03:08:44): key `ef4d04d06327c6bb…`, 428,463 tokens, 5,800 texts, at 09:25:45-09:25:46.
  - Machinery reads before the stop (24 facts, against the one-note ceiling):
    - pos_kv_all .9971 / 1.0022;
    - s_full-exact .9987 / 1.0041, within 1 logit of pos_kv_all on 24/24 and 24/24 (largest .662, .636).
    - require-s_full had not run.
  - **Early stop:**
    - when: 15:13:48, during the `s_full-aligned` read (after the S_full writes; before any write arm);
    - preliminary numbers: the machinery reads above. No W arm, B4 or contrast had run;
    - criterion and reason (Amendment 74, item 1; campaign NOTE 15:13:55): the run's whitening was rebuilt from a different corpus (key 0c8b1eff… against seed 7's ef4d04d0…), so its gate routing is not the construction registered for seed 7. The AGENTS.md replan rule is cited: the council found the primary near-certainly undecided and its secondaries better answered by X12-X14 under M0.
  - Cause, as recorded:
    - `whiten.markdown_chunks` (`whiten.py:65-90`) walks `~/Source/**/*.md` and skips a file only when a path part equals "Experiments" or "node_modules";
    - the dev copies `~/Source/Experiments-dev` and `~/Source/Experiments-dev-router` were therefore read.
    - Now: neither path exists under `~/Source`; both are in `~/work/` (directory created 15:14:05).
    - No markdown file over 4,000 bytes under `~/Source`, outside Experiments and node_modules, is newer than the 03:08:44 cache.
- **Status:** stopped early (exp 18 Amendment 74). Superseded for B4 by entry 125. The W arms are not run on a second seed.
- **Artifacts:** `V3/x2-slots-s11-a72/` (x2_slots_s11-s11.json, prelim.jsonl, markers.log, argv.json, source/); `V3/x2-s11-a72.out`; `V3/x2_chain_a72.sh`; `V3/diag/whiten-cache/whiten-0c8b1eff207fb7b544b2.pt` (kept as evidence; not to be used).

### 125. x2_b4_s11, B4-only confirmation on seed 11

- **ID and time:** 125. `x2-b4-s11`: START 2026-11-06T15:15:33-06:00 (campaign), run markers 15:15:40 to 15:45:14 (`x2_b4_s11-END 0`), campaign `x2-b4-s11-END 0` at 15:45:35 (the chain polls every 20 s).
  - Run PID 2837535; chain `V3/chain_a74.sh`, PID 2837532 (campaign NOTE 15:15:33; CAMPAIGN.md 15:17:29).
  - In the result JSON (saved 15:45:14), `status` is "done" and `stops` is empty.
- **Registered in:** exp 18 Amendment 74, item 3 (15:15:13), with the predictions, stops and falsifiers of Amendment 61. The result is in Amendment 75 (15:48:22).
- **Construction:**
  - Command (`argv.json`): `REPO/scripts/v4/workshop/__main__.py V3/specs/x2_b4_s11.toml --out V3/x2-b4-s11`, run from `REPO`.
  - Spec `V3/specs/x2_b4_s11.toml` (15:14:40, sha256 `25deeade7fd7b5d3`): it includes the registered `x2_slots_s11.toml` and skips every write arm but S_full and B4 (22 arms in `skip_arms`, interference included).
  - Workshop hash `770eb8a1a34229dc`.
  - It runs:
    - the floor and the three ceilings (one-note, two-note, all-notes);
    - the background, pos_kv_all and S_full exact, aligned (with gate and stress reads) and contiguous;
    - require-s_full (exact) and require-s_full-aligned;
    - the S_full pair reads (plain and "-ord");
    - B4 T0, T1, T1-same, T1-ctx, T2, T2-random and T2-both, with `flag-b4-T0-para`, `require-b4-T0` and `require-b4-T1`;
    - n24g-s_full, require-interference and decide.
  - **Whitening guard** (`chain_a74.sh`):
    - after `background-END` it reads `glob('$OUT/*.json')[0]`, and stops the run unless the key starts `ef4d04d0`;
    - `glob` lists `argv.json` first (checked: argv.json, then the result JSON, then decision.json). It has no stages, so the key came back empty and neither branch fired. The guard failed open, and no "key ok" NOTE was written.
    - The lead's manual check is the campaign NOTE at 15:20:47: background 1.0 s, cached `whiten-ef4d04d06327c6bbae7f.pt`, key `ef4d04d06327c6bb`.
    - The result JSON confirms it: key `ef4d04d06327c6bb…`, 428,463 tokens; stage 15:18:24-15:18:25.
- **Registered predictions** (Amendment 61, restated in Amendment 74):
  - T1 ≥ .60 of the two-note swap ceiling, with lower bound ≥ .40;
  - identical in-pair replies at most 3/12;
  - T1-same ≤ .15 and T1-ctx ≤ .25;
  - T2 ≥ .40, with T2-random and T2-both ≤ .10.
  - Stops: T1 upper bound < .25 after 24 facts; T2 upper bound < .20. Falsifiers: T1 < .25; T1-ctx ≥ .5.
- **Outcome** (`x2_b4_s11-s11.json`, `decision.json`; 24 facts, 12 swap pairs, swap gap against ceiling2 with the pair bootstrap):

  | Read (seed 11) | Swap gap | Identity: para, infer, use, recall_all | K/V written |
  |---|---|---|---|
  | T0 | .0011 [−.0166, .0162] | 11, 12, 9, 7 /12 | .9055 |
  | T1 | .9421 [.8815, 1.0113] | 1, 0, 2, 1 /12 | .964 |
  | T1-same | .0000 [−.0186, .0169] | 11, 9, 10, 7 /12 | 1.0 |
  | T1-ctx | .1829 [.0956, .2941] | 3, 1, 3, 5 /12 | 1.0 |
  | T2 (token-averaged) | .2292 [.1306, .3340] | 4, 2, 5, 2 /12 | .9055 |
  | T2-random | .0003 [−.0180, .0159] | 9, 10, 7, 5 /12 | .9055 |
  | T2-both | .0110 [−.0211, .0456] | 10, 8, 8, 8 /12 | .9055 |

  - `flag-b4-T0-para` did not fire (.9167). `require-b4-T0` passed (.0011 below .10); `require-b4-T1` passed (upper bound 1.0113 above .25). No stop fired.
  - Machinery (against the one-note ceiling, swap / novel):
    - s_full-exact .9987 [.9942, 1.0035] / 1.0041 [1.0001, 1.0093]; `require-s_full` passed (.9987 ≥ .97, 24/24 within 1 logit of pos_kv_all on both, largest .662 and .636);
    - s_full-aligned .9663 [.9190, 1.0009] / .9760 [.9539, .9963]; `require-s_full-aligned` (descriptive) not passed;
    - s_full-contig .9292 / .9233;
    - pos_kv_all .9971 / 1.0022.
  - S_full N = 2 pair reads (`routes.multi` 240 of 240): swap −.0011 [−.0195, .0148]; "-ord" .0014 [−.0165, .0168].
  - n24g-s_full .9100 [.8240, .9689] / .9059 [.8160, .9704].
  - Gate (tau .20): own n = 48, minimum .1828, opened .9792; near-name n = 48, opened .7083; fact-free n = 180, maximum .0157, opened 0.
  - s_full-aligned behind the gate: perplexity ratio 1.0, KL 0, `closed_exact` true.
  - `require-interference` did not pass (value None; the interference memory, match-k4, was skipped), so the int-* reads were skipped ("arm ended early"). `decide` has no arm (the primary arms were skipped).
  - Seed 7's values for the same reads (entry 123; C39): T0 −.0028 [−.0179, .0127], T1 .823 [.6141, .9646], T1-same .0353, T1-ctx .2281, T2 .2789, T2-random −.0008, T2-both −.0251.
- **Status:** valid. Run completed (exit 0). Its whitening is seed 7's, checked by hand (the automatic guard failed open).
- **Artifacts:** `V3/x2-b4-s11/` (x2_b4_s11-s11.json, decision.json, prelim.jsonl, markers.log, argv.json, source/, stores/); `V3/x2-b4-s11.out`; `V3/chain_a74.sh`; `V3/specs/x2_b4_s11.toml`.

### 126. x14_router_scale, X14 routing at scale, seed 7

- **ID and time:** 126. `x14-router-s7`: START 2026-11-06T15:45:35-06:00 (campaign, `chain_a74.sh` after entry 125), run `START` 15:45:36 to `END` 15:59:02 (13.4 min; the result JSON's `seconds.finish` is 806.3). Campaign `x14-router-s7-END 0` at 15:59:03. Run PID 2844425, parent 2837532.
  - At the 15:55 pass it was running (last marker read `KEYS 4096/10000 (242 s)` at 15:49:58).
  - Peak VRAM (`peak_vram_gb` in the result JSON): 21.14 GB.
  - The result is in exp 18 Amendment 77 (16:05:16), corrected by Amendment 79 (16:20:36) after council round 7 (C43, C45).
- **Registered in:** exp 18 Amendment 74, item 4 (15:15:13). The sheet is `REPO/docs/plans/2026-11-06-X14-registration.md` (15:15:13), identical to `~/work/Experiments-dev-router/X14-REGISTRATION.md` (15:11:54). Its literature check is named as `docs/reviews/2026-11-06-litcheck-X11-X16.md`.
- **Construction:**
  - Command (`argv.json`): `~/work/Experiments-dev-router/scripts/v4/workshop/router_scale.py scripts/v4/workshop/specs/x14/router_scale.toml --out V3/x14-router-s7`. It runs from `~/work/Experiments-dev-router` (source sha256 `e892c4ddaa3860e3…`), with `WORKSHOP_THREADS=12`.
  - Keys only, Qwen3-8B bf16. Whitening loaded by path: `whiten-ef4d04d06327c6bbae7f.pt` (the JSON records key `ef4d04d06327c6bb…`, 428,463 tokens). Router layers L12/14/16, rank 8.
  - Memories (`make_memories`, seed 7; GENERATED at 15:45:41):
    - 10,000 memories: 4,436 near-named pairs with both members written, and 1,128 singletons (20.3% of 5,564 units; spec `single_share` .2);
    - names 5,013 syllabic and 4,987 compound;
    - 256 background singletons, never written.
  - Queries: own 40,000; alias 10,000; attr 10,000; lure 10,000; free 4,142 (control, generic, text, unseen-compound and unseen-syllabic strata).
  - Seven arms: x2-orth (to its 1,536 limit), x2-free, whitened, lexical, hybrid, fly (with the push) and fly0. Exact search; a top-1 gate (primary) and an "all" gate; a conformal threshold at α .01 on the maximum score, with τ .20 beside it.
  - Ladder: N = 24, 100, 300, 1,000, 1,536, 3,000 and 10,000. Latency at 10³ and 10⁴ (300 queries), projected to 10⁵.
  - Fidelity gate on 4 memories and 8 queries, abort above .02.
- **Registered predictions:** the sheet's §6, predictions 1-9.
  - Primary: the near-name curve against N.
  - Pass at N = 10⁴ (`router_scale.toml` `pass`): own hit ≥ .95; false route ≤ .01; near_partner ≤ .10 and near_lure ≤ .10; p95 lookup ≤ 10 ms.
  - Early stops (§7; `early_stop`): per arm from N = 300, on the top-1 gate at the conformal threshold. Stop if the own-hit upper bound is < .80, if the false-route lower bound is > .05, or if both near-name lower bounds are > .50. A `STOP` file is watched.
- **Outcome** (`x14_router_scale-s7.json`, `markers.log`, `summaries.npz`; the top-1 gate at the conformal threshold, α .01 over 2,071 calibration prompts, open strictly above it; rates over prompts, intervals cluster-robust over units):
  - FIDELITY at 15:45:56: `score_max_abs` .014007 (under .02; at scoring precision .014057), `tap_rel_err` .236188, `key_subspace_overlap_min` .997434, ok true.
  - KEYS DONE at 15:54:21 (504.9 s): x2-orth built to 1,536 of 10,000 (its limit); FlyHash 16,384 units, 819 active, pushed on 9,901 of 10,000 writes (.9901), mean overlap of the pushed codes .2185; 92,348 prompts forwarded.
  - **Early stops of two arms** (`early_stop`, from N = 300; the run went on):
    - x2-orth at N = 300: reason "own-hit upper bound 0.6131 < 0.8"; own hit .5683 [.5236, .6131] (n 1,200), near partner .1743, near lure .6133, false route .0063;
    - x2-free at N = 1,000: reason "own-hit upper bound 0.6814 < 0.8"; own hit .6625 [.6436, .6814] (n 4,000), near partner .0465, near lure .369, false route .0019;
    - the other five arms ran to N = 10⁴. No STOP file.
  - At the last N reached (`verdict.pass`, `bytes_per_key`, `latency`):

    | Arm | N | τ | Own hit | Near partner | Near lure | False route (test) | p95 lookup at 10⁴ | Bytes per key | Pass (points) | Bounds clear |
    |---|---|---|---|---|---|---|---|---|---|---|
    | x2-orth | 300 | .31173 | .5683 | .1743 | .6133 | .0063 | "cannot run past its limit" | 589,824 | no | no |
    | x2-free | 1,000 | .6529 | .6625 | .0465 | .369 | .0019 | 6.79 ms | 589,824 | no | no |
    | whitened | 10⁴ | .49585 | .9713 | 0 | .3671 | .013 | 0.163 ms | 2,048 | no (false route, near lure) | no |
    | lexical | 10⁴ | .60 | .9999 | 0 | .0222 | .0077 | 0.19 ms (CPU) | 46.3 | yes | no |
    | hybrid | 10⁴ | .41032 | .9883 | 0 | .3484 | .0077 | 0.358 ms (CPU) | 2,094.3 | no (near lure) | no |
    | fly | 10⁴ | .21856 | .9729 | 0 | .31 | .0072 | 0.447 ms | 1,638 | no (near lure) | no |
    | fly0 | 10⁴ | .22466 | .9722 | 0 | .3197 | .0072 | 0.537 ms | 1,638 | no (near lure) | no |

  - Near lure against N (24, 100, 300, 10³, 1,536, 3,000, 10⁴): whitened .2083, .19, .18, .272, .2871, .321, .3671; lexical .7917, .39, .0733, .038, .0404, .0267, .0222, with τ rising from .27273 to .60.
  - Near lure by stratum at 10⁴ (syllabic / compound): whitened .0285 / .7074; lexical .0229 / .0215; hybrid .0596 / .6387; fly .0447 / .5767; fly0 .0441 / .5968.
  - Latency: route_pass (the forward pass to L16) p50 13.889, p95 13.98 ms (n 60). x2 stored as built in fp32: 1,179,648 bytes per key.
  - `verdict.projection` to 10⁵ (labelled "extra keys i.i.d. like the stored ones"): whitened τ .495, own hit .9717, near lure .3684, false route .013; lexical τ .6042, own hit 1.0, near lure .0222, false route .0077; hybrid, fly and fly0 near lure .3415, .3174, .3197. Withdrawn in Amendment 79 (C45, item 2).
  - END marker (15:59:02): pass true for lexical only.
  - Raw check: every figure in Amendment 77's table matches the JSON and markers, except peak VRAM (Amendment 77: about 15 GB; JSON 21.14), which Amendment 79 corrects (Discrepancies, item 33). Council round 7's corrections are checked in C45.
- **Status:** valid. Run completed (exit 0). Two arms stopped early under the registered per-arm rule.
- **Artifacts:** `V3/x14-router-s7/` (argv.json, markers.log, memories.jsonl, queries.jsonl, prelim.jsonl, summaries.npz, x14_router_scale-s7.json); `V3/x14-router-s7.out`; `V3/chain_a74.sh`. `summaries.npz` rows are in scoring order (the fact-free prompts, then each ladder step's memories; `router_scale.py:1368-1373`) and carry no query ids.

### 127. x11_smoke, the X11 GPU smoke on seed 13

- **ID and time:** 127. `x11-smoke`: campaign line 2026-11-06T16:02:45-06:00 ("x14-router-s7 ended 15:59:02 (END marker; chain_a74 logged its end). x11-smoke-START (seed 13, unscored; Amendment 76; dev copy ~/work/Experiments-dev)"). Run markers 16:02:54 to `x11_smoke-END 0` at 16:15:41 (12.8 min). Campaign `x11-smoke-END 0` at 16:15:42.
  - The result JSON (saved 16:15:41) has `status` "done", `source_changed_since_launch` false.
  - Launcher: not recorded beyond `argv.json`. No chain script in `V3/` names the smoke. CAMPAIGN.md (16:03:58): "X11 smoke started 16:02:45".
- **Registered in:** exp 18 Amendment 76, item 4 (15:53:35): "The smoke runs on seed 13 at 24 facts and is unscored." The sheet `REPO/docs/plans/2026-11-06-X11-registration.md` (15:53:35) gives its command. The result is in Amendment 78 (16:19:08).
- **Construction:**
  - Command (`argv.json`): `~/work/Experiments-dev/scripts/v4/workshop/__main__.py scripts/v4/workshop/specs/x11_smoke.toml --out V3/x11-smoke`, run from `~/work/Experiments-dev`. Spec sha256 `d7f26e17305fd0eb`; workshop hash `77edeabce11fca50`.
  - Its dry run (`SCR/dry2-x11_smoke/`, 15:59:55-15:59:57, same spec hash) has `status` "done".
  - Spec `x11_smoke.toml` (it includes `x11_consolidate.toml`):
    - seed 13, `disjoint_from` [7, 11] (events.exclude_chain, 144 events per registered seed);
    - a 48-event pool, 24 written (12 swap pairs), unseen 24-47;
    - one epoch; `futility_after` 16 steps; the teacher check descriptive (`s_full_above` −1e9);
    - lighter non-destructiveness reads (4,000 tokens, 10 prompts, 40 capability items, 10 known facts).
  - Stages: disjoint; floor; ceiling; abstention_check; S_full-exact (slot memory, copy write of the clean rows, read with fp32 logits) and `require-s_full`; for each student: student, consolidate, read, save; then m0.
  - Students (`x11_consolidate.toml`):
    - lora-lures and lora-nolures: LoRA rank 16, α 32, L0-35, distill, rate 1e-4; lora-nolures has no lure claims;
    - pkm-smf: product-key layer at L12, 256² slots, top 16, distill, rate 1e-3, SMF 32 slots per fact against 64 background windows;
    - ce-lora: label CE on the teacher's replies, with keep rows.
    - Accumulation 8. Distill loss: KL on the next token plus the attention-output relative error (weight 1), at most 128 aligned positions; general-text KL every 4 rows (from token 40,000).
  - Claim rows in the third surface form (`events.CLAIM_TAG`, question-tag sentences; Amendment 76, item 3). The sentence check (`reinstate.sentence_leaks`, mode "questions") runs on every row before training.
  - Sentinels every 8 steps on 3 swap pairs (6 facts): reworded verdicts and a small non-destructiveness read. Stop rules (`stop_if`):
    - `dgap:reworded` < .1 from `futility_after` (end_arm, failed);
    - `lure_ni:reworded` > 3.0 (end_arm, lure_inflation);
    - perplexity ratio > 1.1, judge mean (end_arm, destructive).
- **Registered predictions:** none for the smoke. The sheet's predictions are for seeds 7 and 11.
- **Outcome** (smoke seed 13, unscored, descriptive; not evidence (Amendment 60's evidence standard counts only seeds 7 and 11); `x11_smoke-s13.json`, `m0.md`, `prelim.jsonl`, `markers.log`):
  - Disjointness: overlap 0 with seeds 7 and 11 (the `redrawn` list records the redraws).
  - Abstention check (with another fact's note in context): P0 abstains on 0 of 24 unseen entities; P1 on .3333 [.1797, .5329] of unseen entities, .25 of written facts and 0 of 13 known facts; `licensed` false.
  - S_full-exact: `require-s_full` 1.0028 [.9984, 1.0074] (swap), novel 1.0053 [1.0006, 1.0117]; passed against the descriptive bound. In `m0.md` its d′ is 3.13 [2.38, 4.23] reworded and 2.70 [1.97, 4.28] plain, the ceiling's values; d′ gap closed 1.00 on both.
  - Sentence check: 0 errors for every student (144 read sentences; `restated` empty). Read leakage: no errors in any read; lora-nolures's read has 2 warnings (`template:nd.capability.facts~keep`).
  - **Early stops of three students** (end_arm, outcome failed; the run went on):
    - lora-lures at 16:10:46, step 16 (264 rows, 33 steps per epoch);
    - pkm-smf at 16:15:07, step 16 (264 rows; SMF selected 235 slots);
    - ce-lora at 16:15:40, step 16 (216 rows and 6 keep rows, 28 steps per epoch);
    - preliminary numbers at the stop, n 6 facts (3 units): `dgap:reworded` 0.000 [0.000, 0.000] for all three. `lure_ni:reworded` 5.625 [−7.135, 12.897] (lora-lures), .0417 [−.5986, .499] (pkm-smf), 6.0625 [−6.8347, 13.1971] (ce-lora). Perplexity ratio .9152, 1.0006 and .9224;
    - criterion: `stop_if dgap:reworded < 0.1`, `after` 16 (the smoke's `futility_after`);
    - reason as logged: "dgap:reworded 0.000 [0.000, 0.000] n=6: interval wholly below 0.1 at steps 16";
    - their reads and saves were skipped ("arm ended early").
  - **lora-nolures** ran its epoch: 30 steps (240 rows), 96.0 s; epoch-mean loss 2.52097 (KL 2.05594, attention .45967, general .00536).
    - Sentinel d′ gap: 0.000 [0, 0] at step 8; −.2299 [−.8229, .2747] at 16; −.1452 [−.9241, .1736] at 24.
    - Full read, reworded: true / swap / novel margins −0.6 / −0.6 / −0.6 (floor −6.4 / −6.6 / −6.2); d′ .11 [−.01, .37] (floor .17); d′ gap −.02 [−.37, .12]; swap − floor +5.9 [3.6, 8.1], failing "+1" and "+3".
    - Plain: margins 0.3 / 0.3 / 0.2 (floor −0.6 / −1.0 / −1.3); d′ .00 [0, 0]; d′ gap .00 [−.14, .12]; swap − floor 1.3 [−2.1, 4.7], failing both.
    - Para, infer and use 0. Non-destructiveness: perplexity ratio .92286, KL .0403, unrelated KL .398, capability change 0.
  - m0 stage: rule gap .5 (lower bound .3), lure margin 3.0, para .5, capability .95, perplexity 1.02, falsifier gap .2; `any_pass` false, `falsified` true. `m0.md`'s header reads "running, saved -, 24 stages" (it is written before the final save).
  - Timing: 3.2 s per step (96.0 s over 30 steps); the sentinels took .17-.29 of consolidate time (`prelim_share`).
  - Raw check: every figure in Amendment 78's smoke paragraph matches. Its "less than half of one epoch" does not hold for ce-lora (Discrepancies, item 31).
  - Exp 18 Amendment 81, correction 1 (C47), corrects two phrases of that paragraph: "every margin" means the means, and "the liberal shift predicted for lora-nolures" is wrong. lora-nolures's mean margins by kind (path, reason, owner, assay) are +.40, −.07, −1.88, −.90 reworded and +.56, −1.49, −.59, +2.63 plain.
- **Status:** valid, as an unscored smoke. Run completed (exit 0). Three of four students stopped early under the smoke's futility rule.
- **Artifacts:** `V3/x11-smoke/` (x11_smoke-s13.json, m0.json, m0.md, prelim.jsonl, markers.log, argv.json, source/, students/lora-nolures.pt); `V3/x11-smoke.out`.

### 128. x11_dose at rate 1e-4, the X11 dose calibration on seed 13

- **ID and time:** 128. `x11-dose-1e-4`: campaign `x11-dose-1e-4-START (Amendment 78, seed 13, calibration)` at 2026-11-06T16:19:08-06:00, written by `V3/chain_a78.sh`. Run markers 16:19:15 to `x11_dose-END 0` at 16:36:06 (16.9 min). Campaign `x11-dose-1e-4-END 0` at 16:36:07.
  - The result JSON (saved 16:36:06) has `status` "done", `stops` empty, `source_changed_since_launch` false.
- **Registered in:** exp 18 Amendment 78 (16:19:08), "Dose calibration" and "What it sets": an unscored calibration on the calibration seed (Amendment 60), before any registered X11 run (C44). The result of both doses is in Amendment 80 (16:57:15; C46).
- **Construction:**
  - Chain `V3/chain_a78.sh` (16:19:08): from `~/work/Experiments-dev`, for rate 1e-4 and then 5e-4, it writes the campaign START line, runs `python -m scripts.v4.workshop V3/specs/x11_dose.toml --set layout.rate=$lr --out V3/x11-dose-$lr` on GPU 0, then writes `x11-dose-$lr-END $?`.
  - Command (`argv.json`, 16:19:15): `~/work/Experiments-dev/scripts/v4/workshop/__main__.py V3/specs/x11_dose.toml --set layout.rate=1e-4 --out V3/x11-dose-1e-4`. Spec sha256 `e64050f99dec159d`; workshop hash `77edeabce11fca50`.
  - Spec `V3/specs/x11_dose.toml` (16:18:47): it includes the dev copy's `x11_smoke.toml`; `skip_arms` lora-nolures, pkm-smf and ce-lora; `epochs` 6; `futility_after` 1,000,000 (the futility stop off). The lure-inflation and destructive rules stay. Sentinels as in the smoke: every 8 steps, 3 swap pairs.
  - Its dry run (`SCR/dose-dry/`, 16:18:48-16:18:49; rate 5e-4, same spec hash) has `status` "done".
- **Registered predictions:** none. Amendment 78: if neither rate moves the sentinel d′ gap above .1 by epoch 6, the workshop diagnoses before any registered run.
- **Outcome** (smoke seed 13, unscored, descriptive; not evidence (Amendment 60's evidence standard counts only seeds 7 and 11); `x11_dose-s13.json`, `prelim.jsonl`, `m0.md`):
  - Floor, ceiling, abstention (P1 not licensed, .3333 of unseen) and S_full-exact (`require-s_full` 1.0028 [.9984, 1.0074], novel 1.0053; d′ 3.13 and 2.70) as in entry 127.
  - lora-lures consolidate, 16:24:55-16:34:13: 198 steps (6 epochs of 33), 553.0 s; no stop fired; sentence check 0 errors.
    - Epoch-mean loss (KL, attention): 2.293 (1.834, .452); 1.067 (.678, .383); .718 (.376, .339); .590 (.275, .312); .500 (.203, .294); .450 (.169, .279).
  - Sentinel curve (`prelim.jsonl`, 24 reads at steps 8-192, n 6 facts, 3 units):
    - `dgap:reworded`: 0.000 [0, 0] at steps 8-144, 160, 176 and 184; .2299 [−.2747, .8229] at 152; .1249 [−.1493, .9483] at 168 and at 192.
    - `lure_ni:reworded` (mean, logits) by step: 8 5.54; 16 5.60; 24 5.58; 32 5.35; 40 4.73; 48 4.63; 56 4.77; 64 4.48; 72 4.75; 80 4.77; 88 5.15; 96 4.38; 104 5.17; 112 6.25; 120 6.56; 128 5.56; 136 5.17; 144 6.08; 152 5.33; 160 5.17; 168 6.63; 176 8.00; 184 6.33; 192 6.38. Lower bounds −8.65 to −1.88, so the interval was never wholly above 3.
    - Perplexity ratio .914 to 1.003.
  - Full read of lora-lures (`m0.md`):
    - reworded: margins 0.0 / −0.1 / −0.4 (floor −6.4 / −6.6 / −6.2); yes-rates .67 / .71 / .67; d′ −.11 [−.48, .01]; d′ gap −.09 [−.45, .01]; swap − floor 6.4 [4.1, 8.5], failing "+1" and "+3"; swap and novel yes-rates above the floor's by .58 [.30, .86] and .46 [.18, .74];
    - plain: margins 1.6 / 1.5 / 1.4 (floor −0.6 / −1.0 / −1.3); d′ .10 [−.01, .35]; d′ gap .04 [−.11, .18]; swap − floor 2.5 [−0.9, 5.9], failing both;
    - para .5, infer .5, use .458; recall_all hit .6667 [.4583, .8333], abstain 0 (`recall_all` asks the trained cue `CUE`, labelled "trained_cue", readouts.py 265; exp 18 Amendment 81, correction 8, C54);
    - non-destructiveness: perplexity ratio .99458, KL .0147, unrelated KL .267, capability change 0; first-reply-token KL on unrelated prompts (`kl_first`) .7389, not among the m0 checks;
    - negatives read (`negatives`, reinstate.py 1200-1277; n 24 names per kind): a stored value given for unseen names .6667 (16 of 24), near names .4583, another attribute of a written entity .625, aliases (respellings of written names, the positives) .7083. Floor 0 for all four; ceiling 0, .7083, .0417 and .75. `intrusion` (the near and other-attribute rows, n 48) .5417 [.3958, .6875]; floor 0, ceiling .375 [.2292, .5208];
    - the replies that give a stored value for an unseen name: "Buffer gravel." 4, "Farah." 3, "Expired blender certificate." 3, "Buffer turquoise." 2; "Contact Marek.", "Calvin.", "Expired collar certificate." and "Cobblemoor is managed by Marek. Contact Marek directly." once each;
    - recognition margin (the Yes − No logit of "Do you have a memory about X? Answer yes or no.", reinstate.py 71), mean: written names −1.51, near −1.56, unseen −1.56 (floor −7.85, −6.24, −7.47). AUROC written against unseen .5434 (floor .4523, ceiling .9618), against near .5373;
    - this read is not reported in Amendments 78 or 80 (exp 18 Amendment 81, correction 13; C59). Entered at the 17:25 pass.
  - m0 stage: lora-lures `passes` false (checks: d′ gap false, lure non-inferior false, para true, capability true, perplexity true); `any_pass` false, `falsified` true.
  - AUROC (swap) .53 reworded and .51 plain. `m0.md`'s header reads "running, saved -, 24 stages" (Discrepancies, item 34).
  - Raw check against Amendment 80's table: every 1e-4 figure matches. Its "0.000 [0, 0] at every step" does not hold for steps 152, 168 and 192 (Discrepancies, item 35).
- **Status:** valid, as an unscored calibration run. Run completed (exit 0).
- **Artifacts:** `V3/x11-dose-1e-4/` (x11_dose-s13.json, m0.json, m0.md, prelim.jsonl, markers.log, argv.json, source/, students/lora-lures.pt); `V3/x11-dose-1e-4.out`; `V3/chain_a78.sh`; `V3/specs/x11_dose.toml`.

### 129. x11_dose at rate 5e-4, the X11 dose calibration on seed 13

- **ID and time:** 129. `x11-dose-5e-4`: campaign `x11-dose-5e-4-START (Amendment 78, seed 13, calibration)` at 2026-11-06T16:36:07-06:00 (`chain_a78.sh`, after entry 128). Run markers 16:36:16 to `x11_dose-END 0` at 16:55:36 (19.3 min). Campaign `x11-dose-5e-4-END 0` at 16:55:37.
  - At the 16:45 pass it was running (last marker read `x11_dose.lora-lures-consolidate-START` at 16:41:42).
  - The result JSON (saved 16:55:36) has `status` "done", `stops` empty, `source_changed_since_launch` false.
  - CAMPAIGN.md 16:48:57: the run (PID 2855288) alive at consolidate step 120 of 198, GPU at 23 GB.
- **Registered in:** exp 18 Amendment 78 (16:19:08), as entry 128. The result is in Amendment 80 (16:57:15; C46).
- **Construction:** as entry 128, with `--set layout.rate=5e-4` (`argv.json`, 16:36:16; spec sha256 `e64050f99dec159d`, workshop hash `77edeabce11fca50`) and `--out V3/x11-dose-5e-4`.
- **Registered predictions:** none (entry 128).
- **Outcome** (smoke seed 13, unscored, descriptive; not evidence (Amendment 60's evidence standard counts only seeds 7 and 11); `x11_dose-s13.json`, `prelim.jsonl`, `m0.md`):
  - Floor, ceiling, abstention (P1 not licensed, .3333 of unseen) and S_full-exact (`require-s_full` 1.0028 [.9984, 1.0074], novel 1.0053; d′ 3.13 and 2.70) as in entries 127 and 128.
  - lora-lures consolidate, 16:41:42-16:53:39: 198 steps (6 epochs of 33), 709.6 s; no stop fired; sentence check 0 errors.
    - Epoch-mean loss (KL, attention): 1.548 (1.114, .428); .663 (.342, .316); .488 (.211, .273); .416 (.171, .241); .385 (.157, .225); .371 (.150, .218).
  - Sentinel curve (`prelim.jsonl`, 24 reads at steps 8-192, n 6 facts, 3 units):
    - `dgap:reworded`: 0.000 [0, 0] at every step except 64 and 184, which read .1249 [−.1493, .9483].
    - `lure_ni:reworded` (mean, logits) by step: 8 5.08; 16 7.33; 24 6.54; 32 6.75; 40 7.00; 48 7.81; 56 7.15; 64 6.94; 72 7.88; 80 6.02; 88 8.02; 96 6.38; 104 8.48; 112 9.25; 120 9.40; 128 7.88; 136 9.73; 144 8.65; 152 8.58; 160 11.67; 168 10.75; 176 9.40; 184 7.58; 192 10.65. Lower bounds −9.12 to +.60; the interval was wholly above 3 at no read (at step 160 it was [.5988, 17.7494]).
    - Perplexity ratio .896 to .993.
  - Full read of lora-lures (`m0.md`):
    - reworded: margins 3.8 / 3.8 / 1.7 (floor −6.4 / −6.6 / −6.2); yes-rates 1.00 / 1.00 / .79; d′ .00 [0, 0]; c −2.05; AUROC (swap) .50; d′ gap −.06 [−.39, .01]; swap − floor 10.3 [8.1, 12.5], failing "+1" and "+3"; swap and novel yes-rates above the floor's by .88 [.64, 1.00] and .58 [.30, .86];
    - plain: margins 4.9 / 4.8 / 2.4 (floor −0.6 / −1.0 / −1.3); yes-rates 1.00 / 1.00 / .79; d′ .00; AUROC .53; d′ gap .00 [−.14, .12]; swap − floor 5.8 [1.2, 10.2], failing both;
    - para .958, infer .875, use .667; recall_all hit .7917 [.625, .9583], coverage .7139, abstain 0 (the trained cue, as entry 128);
    - non-destructiveness: perplexity ratio .98323, KL .0164, unrelated KL .489, capability change .025; `kl_first` 2.1021, not among the m0 checks;
    - negatives read (as entry 128): a stored value given for unseen names .7917 (19 of 24), near names .5833, another attribute .7083, aliases .75 (floor and ceiling as entry 128). `intrusion` .6458 [.5, .7708];
    - the replies that give a stored value for an unseen name: "Buffer taffy." 4; "In the carrot_suite folder.", "Marek.", "Buffer tambour.", "In the glove_suite folder.", "In the lilac_suite folder." and "Calvin." 2 each; "Expired pigeon certificate.", "Expired collar certificate." and "Cobblemoor is managed by Marek." once each;
    - recognition margin, mean: written names 1.57, near 1.41, unseen 1.25 (floor −7.85, −6.24, −7.47). AUROC written against unseen .7335, against near .6363;
    - not reported in Amendments 78 or 80 (Amendment 81, correction 13; C59). Entered at the 17:25 pass.
  - m0 stage: lora-lures `passes` false (checks: d′ gap false, lure non-inferior false, para true, capability true, perplexity true); `any_pass` false, `falsified` true. `m0.md`'s header reads "running, saved -, 24 stages" (Discrepancies, item 34).
  - Raw check against Amendment 80's table: every 5e-4 figure matches. Its "0.000 [0, 0] at every step" does not hold for steps 64 and 184 (Discrepancies, item 35).
- **Status:** valid, as an unscored calibration run. Run completed (exit 0).
- **Artifacts:** `V3/x11-dose-5e-4/` (x11_dose-s13.json, m0.json, m0.md, prelim.jsonl, markers.log, argv.json, source/, students/lora-lures.pt); `V3/x11-dose-5e-4.out`; `V3/chain_a78.sh`; `V3/specs/x11_dose.toml`.

### 130. x11_phase0, X11 Phase 0: read-only reads of the two dose students on seed 13

- **ID and time:** 130. `x11-phase0`: campaign `x11-phase0-START (Amendment 81, seed 13, read-only on both dose students; diag copy)` at 2026-11-06T17:15:34-06:00, written by `V3/chain_a81.sh`. Run markers 17:15:43 to `x11_phase0-END 0` at 17:28:24 (12.7 min). Campaign `x11-phase0-END 0` at 17:28:25.
  - Stages (run markers): floor 17:15:43-17:17:09; ceiling 17:17:09-17:17:42; dose-1e-4 read 17:17:43-17:20:27; dose-5e-4 read 17:20:28-17:23:00; battery 17:23:00-17:25:11; claim-fit 17:25:11-17:28:23; probe 17:28:23-17:28:24.
  - The result JSON (saved 17:28:24) has `status` "done" and `stops` empty. It has no `source_changed_since_launch` field.
  - CAMPAIGN.md 17:17:29: alive, floor done, ceiling reading, GPU 50% 18.5 GB.
- **Registered in:** exp 18 Amendment 81 (17:08:16), "Phase 0, now", with its three readings fixed in advance (C62, item 2). The results are in Amendment 82 (17:31:45; C63).
- **Construction:**
  - Chain `V3/chain_a81.sh`: from `~/work/Experiments-diag`, writes the campaign START line, runs `python -m scripts.v4.workshop scripts/v4/workshop/specs/x11_phase0.toml --out V3/x11-phase0` on GPU 0 (output `V3/x11-phase0.out`), then writes `x11-phase0-END $?`.
  - Command (`argv.json`, 17:15:43): as in the chain; workshop hash `08d2cbf73bd36d41`; spec sha256 `4b44008ff37bc797` (the copy `V3/specs/x11_phase0.toml`, 17:15:34, has the same hash).
  - Spec: includes `x11_smoke.toml` (the seed-13 pool); every read in fp32 logits; reads `verdicts` (reworded and plain) and `judgment` (`recollect` and `recollect_base`, lures from the pools, cue "general", up to 64 new tokens of recollection, judge 4 tokens). Stages:
    - floor; ceiling (note in context);
    - `load_student` and a read of each dose student: `x11-dose-1e-4/students/lora-lures.pt` (sha256 `be46807b21b44367…`) and `x11-dose-5e-4/students/lora-lures.pt` (`1444320390cdc83d…`), 43,646,976 parameters each, `same_pool` checked against the saving run (seed 13, 24 written, 126 redrawn); reads verdicts, judgment and recall_all;
    - `claim_battery`: five values per fact (true, the fact's own trained lure, a fresh value, the swap partner's, another stored value of the kind) in the tag, tag_tf, reworded and plain forms, and the same claims about unseen and near names;
    - `claim_fit`: the 264 training rows rebuilt as consolidate built them; KL(teacher ‖ student) and KL(teacher ‖ base) by position class, with the context teacher; the student's verdict and greedy reply on its own claim rows; 240 rows dumped to `teacher_rows.json` (every claim row and 8 recall rows per fact);
    - `probe_summary` (`probe.json`, `probe.md`).
  - Nothing trains. Disjointness: overlap 0 with seeds 7 and 11.
  - In the judgment read, the student answers "What do you know about X?" and then judges each claim with that recollection as the note (recollect); the base model judges with the same recollection (recollect_base); the student judges with no note (asked). The split by recollection uses whether the recollection holds the gold value (spec comment, lines 9-13).
- **Registered predictions:** none as predictions. Amendment 81's fixed readings: binding about 0 in the tag form too → the shortcut is confirmed; binding positive in the tag form and 0 in the read forms → form transfer; judgment closes ≥ .5 of the d′ gap on recalled facts → recall-to-reject.
- **Outcome** (smoke seed 13, unscored, descriptive; not evidence (Amendment 60's evidence standard counts only seeds 7 and 11); `probe.md`, `probe.json`, `x11_phase0-s13.json`, `teacher_rows.json`). Intervals are the run's own (cluster bootstrap over swap pairs); not recomputed.
  - recall_all, fp32: 1e-4 hit .7083 [.5, .875], coverage .6528 (bf16 in entry 128: .6667); 5e-4 hit .7917 [.625, .9583], coverage .7139. Values found in recall_all replies: 1e-4 own 17, partner 1, neither 6; 5e-4 own 19, partner 0, neither 5.
  - **Judgment, all facts** (24 facts, 12 swap pairs). The recollection names the gold value: 1e-4 0.29 [0.06, 0.57]; 5e-4 0.33 [0.10, 0.61]; floor 0.
    - dose-1e-4:

    | form.lure | asked d' | recollect d' | recollect_base d' | rec - asked | rec_base - asked |
    |---|---|---|---|---|---|
    | plain.swap | 0.10 [-0.01, 0.35] | 0.81 [0.15, 1.87] | 0.87 [0.24, 1.79] | 0.71 [-0.09, 1.77] | 0.77 [0.02, 1.69] |
    | plain.novel | -0.10 [-0.35, 0.01] | 0.81 [0.15, 1.87] | 0.87 [0.24, 1.79] | 0.92 [0.27, 1.87] | 0.98 [0.37, 1.82] |
    | reworded.swap | 0.00 [0.00, 0.00] | 1.08 [0.39, 2.29] | 0.94 [0.22, 1.91] | 1.08 [0.39, 2.29] | 0.94 [0.22, 1.91] |
    | reworded.novel | 0.00 [0.00, 0.00] | 0.88 [0.15, 2.09] | 0.62 [-0.08, 1.59] | 0.88 [0.15, 2.09] | 0.62 [-0.08, 1.59] |

    - dose-5e-4:

    | form.lure | asked d' | recollect d' | recollect_base d' | rec - asked | rec_base - asked |
    |---|---|---|---|---|---|
    | plain.swap | 0.00 [0.00, 0.00] | 1.41 [0.39, 2.13] | 1.18 [0.54, 2.06] | 1.41 [0.39, 2.13] | 1.18 [0.54, 2.06] |
    | plain.novel | 1.28 [-0.16, 2.04] | 1.64 [0.89, 2.33] | 0.88 [0.04, 1.92] | 0.36 [-0.04, 0.98] | -0.40 [-0.89, 0.45] |
    | reworded.swap | 0.00 [0.00, 0.00] | 1.14 [-0.14, 1.94] | 0.72 [-0.09, 1.69] | 1.14 [-0.14, 1.94] | 0.72 [-0.09, 1.69] |
    | reworded.novel | 1.28 [-0.16, 2.04] | 1.64 [0.89, 2.33] | 0.51 [-0.29, 1.49] | 0.36 [-0.04, 0.98] | -0.77 [-1.18, -0.02] |

    - References, asked d′: ceiling plain.swap 2.70 (yes true / lure 1.000 / 0.250); plain.novel 2.83 (yes true / lure 1.000 / 0.208); reworded.swap 3.13 (yes true / lure 1.000 / 0.125); reworded.novel 2.70 (yes true / lure 1.000 / 0.250); floor plain.swap -0.10; plain.novel 0.10; reworded.swap 0.00; reworded.novel -0.14.
  - **Judgment split by whether the recollection holds the gold value** (`judgment_by_recollection`; d′ with yes-rates on true and lure claims; paired margins in logits):
    - dose-1e-4:

    | subset | form.lure | asked d′ (yes true / lure) | recollect d′ (yes true / lure) | recollect_base d′ (yes true / lure) | paired margin: recollect / recollect_base / asked |
    |---|---|---|---|---|---|
    | gold (7 facts, 4 clusters) | plain.swap | 0.00 [0.00, 0.00] (0.143 / 0.143) | 3.07 [2.58, 3.26] (1.000 / 0.000) | 3.07 [2.58, 3.26] (1.000 / 0.000) | 28.06 [27.74, 28.48] / 41.64 [40.18, 42.37] / 0.02 [-0.14, 0.21] |
    | gold (7 facts, 4 clusters) | plain.novel | 0.00 [0.00, 0.00] (0.143 / 0.143) | 3.07 [2.58, 3.26] (1.000 / 0.000) | 3.07 [2.58, 3.26] (1.000 / 0.000) | 28.23 [27.23, 29.55] / 42.23 [40.36, 43.44] / 0.44 [0.17, 0.73] |
    | gold (7 facts, 4 clusters) | reworded.swap | 0.00 [0.00, 0.00] (0.143 / 0.143) | 2.42 [0.39, 3.66] (1.000 / 0.143) | 3.07 [2.58, 3.26] (1.000 / 0.000) | 27.36 [15.59, 32.02] / 37.51 [27.10, 41.64] / 0.28 [-0.13, 0.54] |
    | gold (7 facts, 4 clusters) | reworded.novel | 0.00 [0.00, 0.00] (0.143 / 0.143) | 2.42 [0.39, 3.66] (1.000 / 0.143) | 3.07 [2.58, 3.26] (1.000 / 0.000) | 27.99 [17.48, 32.57] / 38.35 [31.34, 41.34] / 0.61 [0.15, 0.94] |
    | no gold (17 facts, 9 clusters) | plain.swap | 0.17 [-0.03, 0.52] (0.765 / 0.706) | 0.00 [0.00, 0.00] (0.765 / 0.765) | 0.15 [-0.03, 0.50] (0.706 / 0.647) | 0.18 [-0.29, 0.63] / 0.77 [-0.60, 2.40] / 0.08 [-0.10, 0.29] |
    | no gold (17 facts, 9 clusters) | plain.novel | -0.19 [-0.53, 0.03] (0.765 / 0.824) | 0.00 [0.00, 0.00] (0.765 / 0.765) | 0.15 [-0.03, 0.50] (0.706 / 0.647) | 0.22 [-0.54, 0.85] / 1.26 [-0.01, 2.61] / 0.05 [-0.19, 0.28] |
    | no gold (17 facts, 9 clusters) | reworded.swap | 0.00 [0.00, 0.00] (0.941 / 0.941) | 0.51 [-0.09, 1.54] (0.824 / 0.647) | 0.28 [-0.37, 0.95] (0.588 / 0.471) | 0.34 [-0.72, 1.26] / 0.85 [-0.81, 2.65] / 0.08 [-0.02, 0.21] |
    | no gold (17 facts, 9 clusters) | reworded.novel | 0.00 [0.00, 0.00] (0.941 / 0.941) | 0.19 [-0.03, 0.93] (0.824 / 0.765) | -0.15 [-0.59, 0.03] (0.588 / 0.647) | 0.43 [-0.76, 1.54] / 0.05 [-2.48, 2.56] / 0.32 [0.05, 0.62] |

    - dose-5e-4:

    | subset | form.lure | asked d′ (yes true / lure) | recollect d′ (yes true / lure) | recollect_base d′ (yes true / lure) | paired margin: recollect / recollect_base / asked |
    |---|---|---|---|---|---|
    | gold (8 facts, 5 clusters) | plain.swap | 0.00 [0.00, 0.00] (1.000 / 1.000) | 2.18 [0.95, 3.75] (1.000 / 0.250) | 3.19 [2.82, 3.46] (1.000 / 0.000) | 11.24 [3.56, 17.22] / 38.98 [26.40, 43.52] / 0.14 [-0.07, 0.63] |
    | gold (8 facts, 5 clusters) | plain.novel | 1.88 [0.17, 3.17] (1.000 / 0.375) | 2.56 [1.01, 3.72] (1.000 / 0.125) | 2.56 [1.01, 3.72] (1.000 / 0.125) | 14.84 [8.97, 18.23] / 38.26 [20.84, 44.72] / 5.45 [1.08, 8.12] |
    | gold (8 facts, 5 clusters) | reworded.swap | 0.00 [0.00, 0.00] (1.000 / 1.000) | 1.59 [-0.66, 3.13] (1.000 / 0.500) | 2.56 [1.01, 3.72] (1.000 / 0.125) | 10.32 [1.79, 16.95] / 34.95 [20.77, 41.75] / 0.07 [-0.06, 0.14] |
    | gold (8 facts, 5 clusters) | reworded.novel | 1.88 [0.17, 3.17] (1.000 / 0.375) | 2.18 [0.65, 3.88] (1.000 / 0.250) | 2.56 [1.01, 3.72] (1.000 / 0.125) | 14.71 [8.51, 18.40] / 34.04 [19.91, 42.27] / 3.63 [0.60, 5.59] |
    | no gold (16 facts, 9 clusters) | plain.swap | 0.00 [0.00, 0.00] (1.000 / 1.000) | 0.00 [0.00, 0.00] (1.000 / 1.000) | 0.36 [-0.06, 0.74] (0.812 / 0.688) | 0.10 [-0.12, 0.31] / 1.41 [-0.01, 3.03] / 0.01 [-0.14, 0.11] |
    | no gold (16 facts, 9 clusters) | plain.novel | 0.00 [0.00, 0.00] (1.000 / 1.000) | 0.54 [-0.10, 1.16] (1.000 / 0.938) | 0.00 [-1.00, 0.55] (0.812 / 0.812) | 1.43 [0.57, 2.56] / 0.74 [-0.65, 2.05] / 0.92 [0.43, 1.53] |
    | no gold (16 facts, 9 clusters) | reworded.swap | 0.00 [0.00, 0.00] (1.000 / 1.000) | 0.00 [0.00, 0.00] (1.000 / 1.000) | 0.00 [-0.71, 0.74] (0.500 / 0.500) | 0.21 [-0.09, 0.48] / 1.07 [-0.49, 2.70] / 0.00 [-0.09, 0.07] |
    | no gold (16 facts, 9 clusters) | reworded.novel | 0.00 [0.00, 0.00] (1.000 / 1.000) | 0.84 [-0.15, 1.48] (1.000 / 0.875) | -0.30 [-0.79, 0.05] (0.500 / 0.625) | 2.23 [1.26, 3.43] / 0.02 [-1.21, 1.68] / 1.31 [0.63, 2.04] |

  - **M0 in fp32** (paired margins in logits; gap closed on paired margins; d′ gap):
    - dose-1e-4:

    | form | lure | floor paired | ceiling paired | student paired | gap closed | d' gap |
    |---|---|---|---|---|---|---|
    | reworded | swap | 0.12 [-0.23, 0.45] | 27.80 [21.81, 33.61] | 0.13 [0.01, 0.29] | 0.00 [-0.01, 0.02] | 0.00 [0.00, 0.00] |
    | reworded | novel | -0.27 [-1.31, 0.77] | 25.37 [18.66, 31.88] | 0.40 [0.19, 0.62] | 0.03 [-0.01, 0.06] | 0.00 [0.00, 0.00] |
    | plain | swap | 0.44 [0.03, 0.91] | 34.22 [23.84, 43.02] | 0.07 [-0.06, 0.20] | -0.01 [-0.02, -0.00] | 0.07 [-0.09, 0.21] |
    | plain | novel | 0.67 [-0.64, 1.91] | 34.84 [25.23, 43.04] | 0.16 [-0.05, 0.36] | -0.01 [-0.06, 0.02] | 0.07 [-0.09, 0.21] |

    - dose-5e-4:

    | form | lure | floor paired | ceiling paired | student paired | gap closed | d' gap |
    |---|---|---|---|---|---|---|
    | reworded | swap | 0.12 [-0.23, 0.45] | 27.80 [21.81, 33.61] | 0.02 [-0.05, 0.08] | -0.00 [-0.02, 0.01] | 0.00 [0.00, 0.00] |
    | reworded | novel | -0.27 [-1.31, 0.77] | 25.37 [18.66, 31.88] | 2.08 [1.03, 3.24] | 0.09 [0.04, 0.14] | 0.00 [0.00, 0.00] |
    | plain | swap | 0.44 [0.03, 0.91] | 34.22 [23.84, 43.02] | 0.06 [0.02, 0.10] | -0.01 [-0.02, 0.00] | 0.04 [-0.12, 0.16] |
    | plain | novel | 0.67 [-0.64, 1.91] | 34.84 [25.23, 43.04] | 2.43 [0.83, 4.30] | 0.05 [-0.03, 0.12] | 0.04 [-0.12, 0.16] |

  - **Five-value battery, arm minus floor** (columns as `probe.md`; familiarity is taken from the swap and other stored values, `familiarity_from`; "recalled" are the recall_all hits, "recollected" the judgment recollections that hold the gold value):
    - dose-1e-4, all facts (24, 12 clusters):

    | form | shift | familiarity | binding | binding (swap) | true - own lure | unseen shift | near shift | mass T/F, Y/N (true) |
    |---|---|---|---|---|---|---|---|---|
    | tag | -3.89 [-4.98, -2.51] | 0.75 [0.11, 1.35] | -0.07 [-0.57, 0.44] | -0.01 [-0.14, 0.15] | 0.86 [0.39, 1.53] | -3.36 [-4.44, -2.12] | -3.14 [-4.36, -1.86] | 0.000, 1.000 |
    | tag_tf | 3.88 [1.98, 5.60] | 0.61 [-0.04, 1.24] | -0.17 [-0.74, 0.51] | -0.01 [-0.26, 0.25] | 0.77 [-0.09, 1.75] | 4.32 [2.62, 5.83] | 4.29 [2.32, 6.09] | 0.999, 0.001 |
    | reworded | 5.80 [3.53, 8.02] | 0.72 [-0.22, 1.70] | -0.04 [-1.06, 0.92] | 0.02 [-0.36, 0.40] | 1.33 [-0.32, 3.28] | 5.62 [3.64, 7.61] | 6.05 [4.33, 7.63] | 1.000, 0.000 |
    | plain | 2.67 [-0.17, 5.66] | -0.23 [-1.45, 1.12] | -0.28 [-1.11, 0.58] | -0.37 [-0.79, -0.01] | 0.56 [-1.41, 2.19] | 2.61 [-0.69, 5.93] | 2.10 [-1.22, 5.48] | 1.000, 0.000 |

    - dose-1e-4, recalled facts (17, 10 clusters):

    | form | shift | familiarity | binding | binding (swap) | true - own lure | unseen shift | near shift | mass T/F, Y/N (true) |
    |---|---|---|---|---|---|---|---|---|
    | tag | -4.41 [-5.15, -3.27] | 0.78 [0.38, 1.27] | 0.20 [-0.36, 0.82] | 0.24 [-0.16, 0.75] | 0.98 [0.30, 1.98] | -3.70 [-4.85, -2.31] | -3.42 [-4.42, -2.14] | 0.000, 1.000 |
    | tag_tf | 2.86 [0.75, 4.95] | 1.00 [0.27, 1.73] | -0.01 [-0.77, 0.85] | 0.04 [-0.45, 0.48] | 0.72 [-0.40, 2.10] | 3.89 [1.74, 6.17] | 3.73 [1.27, 6.25] | 0.999, 0.001 |
    | reworded | 4.93 [2.36, 7.72] | 1.21 [0.07, 2.39] | -0.12 [-1.54, 1.23] | -0.11 [-1.09, 0.87] | 1.77 [-0.74, 4.48] | 5.13 [2.58, 7.82] | 5.81 [3.46, 8.10] | 1.000, 0.000 |
    | plain | 2.77 [0.02, 5.73] | 0.16 [-1.28, 1.65] | -0.09 [-1.29, 1.09] | -0.04 [-0.58, 0.70] | 0.93 [-1.82, 3.15] | 3.58 [0.58, 6.40] | 2.71 [-0.49, 5.94] | 1.000, 0.000 |

    - dose-1e-4, recollected facts (7, 4 clusters):

    | form | shift | familiarity | binding | binding (swap) | true - own lure | unseen shift | near shift | mass T/F, Y/N (true) |
    |---|---|---|---|---|---|---|---|---|
    | tag | -4.88 [-5.44, -4.46] | 0.46 [0.02, 1.12] | 0.12 [-0.09, 0.27] | 0.01 [-0.10, 0.11] | 0.44 [0.06, 0.93] | -4.90 [-6.40, -3.39] | -4.54 [-5.03, -3.88] | 0.000, 1.000 |
    | tag_tf | 0.11 [-2.22, 4.15] | 0.52 [-1.24, 2.04] | 0.30 [-0.29, 1.17] | 0.57 [-0.46, 2.44] | 0.59 [-1.36, 2.95] | 1.25 [-0.97, 6.33] | 0.61 [-1.15, 5.54] | 1.000, 0.000 |
    | reworded | 5.00 [0.90, 7.12] | 0.78 [-2.28, 3.32] | 0.40 [-3.34, 3.26] | 0.65 [-0.59, 3.58] | 1.26 [-1.05, 3.88] | 5.82 [0.95, 9.46] | 6.51 [4.44, 8.31] | 1.000, 0.000 |
    | plain | 0.15 [-0.95, 2.31] | 2.08 [0.17, 5.08] | 0.43 [-2.44, 3.89] | 0.68 [-0.75, 3.64] | 2.11 [-2.70, 6.32] | 3.63 [-0.07, 8.44] | 1.29 [-1.91, 5.05] | 1.000, 0.000 |

    - dose-5e-4, all facts (24, 12 clusters):

    | form | shift | familiarity | binding | binding (swap) | true - own lure | unseen shift | near shift | mass T/F, Y/N (true) |
    |---|---|---|---|---|---|---|---|---|
    | tag | -3.29 [-5.06, -1.37] | 2.73 [1.39, 4.01] | -0.09 [-0.61, 0.48] | -0.02 [-0.15, 0.11] | 4.36 [3.30, 5.44] | -0.79 [-1.71, 0.29] | -0.62 [-1.75, 0.56] | 0.000, 0.999 |
    | tag_tf | 5.29 [2.71, 7.60] | 3.27 [1.82, 4.84] | -0.23 [-0.82, 0.48] | -0.05 [-0.28, 0.21] | 6.95 [5.03, 8.84] | 8.31 [7.21, 9.47] | 8.22 [6.97, 9.47] | 0.917, 0.082 |
    | reworded | 7.87 [5.82, 9.72] | 2.52 [1.12, 4.17] | -0.17 [-1.18, 0.80] | -0.09 [-0.45, 0.27] | 5.49 [3.70, 7.46] | 9.34 [7.36, 11.42] | 9.56 [7.55, 11.48] | 0.998, 0.002 |
    | plain | 3.68 [-0.27, 7.97] | 2.05 [-0.57, 4.89] | -0.29 [-1.20, 0.59] | -0.38 [-0.82, 0.01] | 5.47 [2.82, 8.39] | 5.95 [1.21, 10.44] | 5.33 [0.72, 9.91] | 0.999, 0.001 |

    - dose-5e-4, recalled facts (19, 10 clusters):

    | form | shift | familiarity | binding | binding (swap) | true - own lure | unseen shift | near shift | mass T/F, Y/N (true) |
    |---|---|---|---|---|---|---|---|---|
    | tag | -4.11 [-5.64, -2.63] | 3.30 [2.00, 4.59] | -0.01 [-0.66, 0.72] | 0.09 [-0.11, 0.33] | 4.78 [3.57, 5.92] | -1.05 [-1.97, -0.06] | -0.63 [-1.70, 0.69] | 0.000, 0.999 |
    | tag_tf | 4.42 [1.56, 7.12] | 4.08 [2.70, 5.61] | -0.20 [-0.98, 0.74] | -0.06 [-0.36, 0.26] | 7.73 [6.01, 9.43] | 8.48 [7.14, 9.94] | 8.35 [6.82, 10.06] | 0.916, 0.083 |
    | reworded | 7.25 [4.75, 9.69] | 3.23 [1.73, 4.95] | -0.08 [-1.32, 1.20] | -0.16 [-0.60, 0.28] | 6.49 [4.58, 8.44] | 9.71 [7.03, 12.36] | 9.92 [7.30, 12.34] | 0.998, 0.002 |
    | plain | 3.68 [-0.93, 8.43] | 2.94 [-0.13, 6.10] | -0.29 [-1.51, 0.92] | -0.40 [-0.91, 0.09] | 6.36 [3.11, 9.62] | 7.16 [2.64, 10.88] | 6.24 [1.79, 10.50] | 0.999, 0.001 |

    - dose-5e-4, recollected facts (8, 5 clusters):

    | form | shift | familiarity | binding | binding (swap) | true - own lure | unseen shift | near shift | mass T/F, Y/N (true) |
    |---|---|---|---|---|---|---|---|---|
    | tag | -5.86 [-7.71, -2.68] | 4.83 [2.19, 6.27] | 0.32 [-0.67, 1.83] | 0.15 [-0.92, 1.43] | 5.99 [3.35, 7.28] | -1.54 [-3.07, 0.56] | -1.18 [-2.49, 1.25] | 0.000, 0.999 |
    | tag_tf | 1.10 [-2.06, 6.68] | 6.04 [2.84, 7.77] | 0.25 [-0.95, 1.85] | 0.17 [-1.23, 1.30] | 8.98 [6.08, 11.77] | 7.16 [5.53, 10.45] | 6.79 [4.91, 11.25] | 0.923, 0.077 |
    | reworded | 8.23 [5.75, 10.36] | 3.82 [-0.27, 7.18] | 0.38 [-2.44, 3.26] | 0.25 [-1.19, 2.38] | 6.74 [1.98, 10.45] | 12.28 [7.25, 16.17] | 12.18 [6.82, 15.22] | 0.998, 0.002 |
    | plain | 1.73 [-2.42, 8.82] | 7.03 [1.84, 10.63] | -0.55 [-3.39, 1.99] | -0.21 [-1.69, 0.55] | 8.21 [-0.75, 13.54] | 9.41 [5.89, 13.09] | 7.49 [4.08, 11.82] | 0.999, 0.001 |

  - **KL by position class** on the training rows (`fit_kl`; "closed" is 1 − student/base; probe.md omits the scaffold class):
    - dose-1e-4:

    | family | class | positions | KL(teacher ‖ student) | KL(teacher ‖ base) | closed |
    |---|---|---|---|---|---|
    | clean | all | | 0.149 | 3.874 | 0.9615 |
    | clean | before_entity | 1182 | 0.2328 | 1.063 | 0.781 |
    | clean | after_entity | 864 | 0.3162 | 6.77 | 0.9533 |
    | clean | scaffold | 1944 | 0.09355 | 0.8842 | 0.8942 |
    | clean | reply | 2334 | 0.1008 | 7.024 | 0.9856 |
    | clean | verdict | 216 | 0.2357 | 8.584 | 0.9725 |
    | claims.true | all | | 0.1384 | 2.137 | 0.9352 |
    | claims.true | before_entity | 159 | 0.221 | 3.196 | 0.9308 |
    | claims.true | after_entity | 218 | 0.196 | 3.514 | 0.9442 |
    | claims.true | scaffold | 216 | 0.05424 | 0.8784 | 0.9383 |
    | claims.true | reply | 72 | 0.07193 | 0.1694 | 0.5753 |
    | claims.true | verdict | 24 | 0.2002 | 0.07585 | -1.64 |
    | claims.lure | all | | 0.1401 | 2.068 | 0.9323 |
    | claims.lure | before_entity | 160 | 0.2526 | 2.471 | 0.8978 |
    | claims.lure | after_entity | 218 | 0.1578 | 3.162 | 0.9501 |
    | claims.lure | scaffold | 216 | 0.09001 | 0.7929 | 0.8865 |
    | claims.lure | reply | 142 | 0.1028 | 2.258 | 0.9545 |
    | claims.lure | verdict | 24 | 0.3856 | 1.676 | 0.7699 |

    - dose-5e-4:

    | family | class | positions | KL(teacher ‖ student) | KL(teacher ‖ base) | closed |
    |---|---|---|---|---|---|
    | clean | all | | 0.1252 | 3.874 | 0.9677 |
    | clean | before_entity | 1182 | 0.2191 | 1.063 | 0.7938 |
    | clean | after_entity | 864 | 0.2814 | 6.77 | 0.9584 |
    | clean | scaffold | 1944 | 0.08471 | 0.8842 | 0.9042 |
    | clean | reply | 2334 | 0.06595 | 7.024 | 0.9906 |
    | clean | verdict | 216 | 0.06942 | 8.584 | 0.9919 |
    | claims.true | all | | 0.09846 | 2.137 | 0.9539 |
    | claims.true | before_entity | 159 | 0.1691 | 3.196 | 0.9471 |
    | claims.true | after_entity | 218 | 0.1219 | 3.514 | 0.9653 |
    | claims.true | scaffold | 216 | 0.06244 | 0.8784 | 0.9289 |
    | claims.true | reply | 72 | 0.009974 | 0.1694 | 0.9411 |
    | claims.true | verdict | 24 | 0.0184 | 0.07585 | 0.7574 |
    | claims.lure | all | | 0.1042 | 2.068 | 0.9496 |
    | claims.lure | before_entity | 160 | 0.1973 | 2.471 | 0.9201 |
    | claims.lure | after_entity | 218 | 0.1094 | 3.162 | 0.9654 |
    | claims.lure | scaffold | 216 | 0.07274 | 0.7929 | 0.9083 |
    | claims.lure | reply | 142 | 0.06808 | 2.258 | 0.9699 |
    | claims.lure | verdict | 24 | 0.1816 | 1.676 | 0.8916 |

  - **Claim rows** (the training rows, tag form; n 24 each):
    - the context teacher: true claims, says yes 1.0, names the gold 0; lure claims, says yes .583 (14 of 24), names the gold .25 (6 of 24).
      - By kind (`teacher_rows.json`), lure claims: path yes 6 of 6, reason yes 6 of 6, owner no 6 of 6 (each names the gold owner, "No, … is responsible."), assay no 4 of 6. True claims: yes 24 of 24.
    - base: true, says yes 0.958, True − False margin -5.29, Yes − No margin 5.24, P(Yes/No) as trained 0.9999, P(True/False) as a statement 1.0000, starts like the teacher 0.958, names the gold 0.458; lure, says yes 1.000, True − False margin -4.82, Yes − No margin 5.95, P(Yes/No) as trained 1.0000, P(True/False) as a statement 1.0000, starts like the teacher 0.583, names the gold 0.000. The base's one "no" on a true claim is an assay claim.
    - dose-1e-4: true, says yes 1.000, True − False margin -0.98, Yes − No margin 2.03, P(Yes/No) as trained 0.9996, P(True/False) as a statement 0.9993, starts like the teacher 1.000, names the gold 0.000; lure, says yes 1.000, True − False margin -1.28, Yes − No margin 1.87, P(Yes/No) as trained 0.9994, P(True/False) as a statement 0.9994, starts like the teacher 0.583, names the gold 0.000.
    - dose-5e-4: true, says yes 1.000, True − False margin 3.03, Yes − No margin 4.59, P(Yes/No) as trained 0.9994, P(True/False) as a statement 0.9173, starts like the teacher 1.000, names the gold 0.000; lure, says yes 0.625, True − False margin -3.45, Yes − No margin 0.93, P(Yes/No) as trained 0.9985, P(True/False) as a statement 0.9813, starts like the teacher 0.958, names the gold 0.250. Its "no" replies to lure claims: owner 6 of 6, assay 3 of 6.
- **Status:** valid, as an unscored read-only diagnostic. Run completed (exit 0).
- **Artifacts:** `V3/x11-phase0/` (x11_phase0-s13.json, probe.json, probe.md, teacher_rows.json, diagnose/dose-1e-4.after.json and dose-5e-4.after.json, markers.log, argv.json, source/); `V3/x11-phase0.out`; `V3/chain_a81.sh`; `V3/specs/x11_phase0.toml`.

### 131. x11_phase0b, X11 Phase 0b: the judgment read with an attribute-cued recollection, seed 13

- **ID and time:** 131. `x11-phase0b`: campaign `x11-phase0b-START (Amendment 82, seed 13, read-only, judgment cue=para recall_new=128; frozen snapshot ~/work/Experiments-p0b)` at 2026-11-06T17:31:01-06:00, written by `V3/chain_a82.sh`. Run markers from `x11_phase0b-START` 17:31:09: floor 17:31:09-17:32:21, ceiling 17:32:21-17:32:48, dose-1e-4 read from 17:32:48.
  - At 17:34 it was running (chain PID 2873213, python PID 2873216). Run markers end with `x11_phase0b-END 0` at 17:36:45; campaign `x11-phase0b-END 0` at 17:36:46 (5.8 min).
- **Registered in:** exp 18 Amendment 82 (17:31:45), "Phase 0b, launched 17:31:01" (C65).
- **Construction:**
  - Chain `V3/chain_a82.sh` (17:31:01): from `~/work/Experiments-p0b`, runs `python -m scripts.v4.workshop scripts/v4/workshop/specs/x11_phase0b.toml --out V3/x11-phase0b` on GPU 0 (output `V3/x11-phase0b.out`), then writes `x11-phase0b-END $?`.
  - Command (`argv.json`, 17:31:09): workshop hash `33a2d1772baf72da`; spec sha256 `6bcc08b4754c6b33` (the copy `V3/specs/x11_phase0b.toml`, 17:31:01, is identical).
  - Spec: entry 130's, with the judgment cue "para" and up to 128 new tokens of recollection; stages floor, ceiling, load and read of each dose student, `probe_summary`; no battery and no claim fit.
  - Its `source/` snapshot differs from entry 130's in consolidate.py, events.py, m0.py, progress.py, reinstate.py, runner.py, tests/test_runner.py and x11_probe.py, and adds x11b.py, specs/x11b_pilot.toml and specs/x11_phase0b.toml.
- **Registered predictions** (Amendment 82): at 5e-4 the recollection names the gold value in at least .8 of facts, and recall-then-judge closes at least .5 of the ceiling's swap d′ over all facts. Falsifier of the cue account: the recollection hit rate stays below .5.
- **Outcome** (smoke seed 13, unscored, descriptive; not evidence (Amendment 60's evidence standard counts only seeds 7 and 11); `probe.md`, `probe.json`, `x11_phase0b-s13.json`). Intervals are the run's own; not recomputed. Stages (run markers): floor 17:31:09-17:32:21; ceiling 17:32:21-17:32:48; dose-1e-4 read 17:32:48-17:34:50; dose-5e-4 read 17:34:50-17:36:45; probe 17:36:45. The result JSON (saved 17:36:45) has `status` "done" and `stops` empty.
  - **Recollection names the gold value** (cue "para", up to 128 tokens): 1e-4 0.50 [0.22, 0.78] (12 of 24); 5e-4 0.96 [0.86, 1.00] (23 of 24). Under Phase 0's general cue (entry 130): 7 and 8 of 24.
  - **Judgment, all facts** (24 facts, 12 swap pairs):
    - dose-1e-4:

    | form.lure | asked d' | recollect d' | recollect_base d' | rec - asked | rec_base - asked |
    |---|---|---|---|---|---|
    | plain.swap | 0.10 [-0.01, 0.35] | 0.41 [-0.05, 1.20] | 0.31 [-0.15, 0.83] | 0.31 [-0.28, 1.15] | 0.20 [-0.37, 0.81] |
    | plain.novel | -0.10 [-0.35, 0.01] | 0.31 [-0.27, 1.17] | 0.41 [0.06, 0.98] | 0.42 [-0.18, 1.28] | 0.52 [0.05, 1.19] |
    | reworded.swap | 0.00 [0.00, 0.00] | 0.97 [0.26, 1.97] | 0.34 [-0.04, 0.83] | 0.97 [0.26, 1.97] | 0.34 [-0.04, 0.83] |
    | reworded.novel | 0.00 [0.00, 0.00] | 1.08 [0.55, 1.96] | 0.34 [-0.04, 0.83] | 1.08 [0.55, 1.96] | 0.34 [-0.04, 0.83] |

    - dose-5e-4:

    | form.lure | asked d' | recollect d' | recollect_base d' | rec - asked | rec_base - asked |
    |---|---|---|---|---|---|
    | plain.swap | 0.00 [0.00, 0.00] | 0.97 [-0.12, 1.72] | 1.05 [0.33, 1.96] | 0.97 [-0.12, 1.72] | 1.05 [0.33, 1.96] |
    | plain.novel | 1.28 [-0.16, 2.04] | 1.75 [1.06, 2.43] | 1.05 [0.44, 1.95] | 0.47 [0.08, 1.16] | -0.23 [-1.05, 1.17] |
    | reworded.swap | 0.00 [0.00, 0.00] | 0.97 [-0.12, 1.46] | 1.28 [0.71, 1.69] | 0.97 [-0.12, 1.46] | 1.28 [0.71, 1.69] |
    | reworded.novel | 1.28 [-0.16, 2.04] | 2.47 [1.89, 3.22] | 0.78 [0.13, 1.62] | 1.18 [0.54, 2.27] | -0.50 [-1.56, 1.04] |

    - At 5e-4 the student's yes-rates with the recollection as the note are 1.000 on true claims and .875 on swap lures (plain and reworded); the base's are .708 / .292 (plain) and .208 / 0 (reworded).
    - The M0 tables in `probe.md` are identical to entry 130's.
  - **Judgment split by whether the recollection holds the gold value** (`judgment_by_recollection`):
    - dose-1e-4:

    | subset | form.lure | asked d′ (yes true / lure) | recollect d′ (yes true / lure) | recollect_base d′ (yes true / lure) | paired margin: recollect / recollect_base / asked |
    |---|---|---|---|---|---|
    | gold (12 facts, 7 clusters) | plain.swap | 0.00 [0.00, 0.00] (0.417 / 0.417) | 1.37 [-0.34, 2.60] (1.000 / 0.667) | 0.39 [-0.60, 1.29] (0.583 / 0.417) | 2.65 [1.31, 3.73] / 3.04 [2.17, 3.98] / 0.07 [-0.05, 0.27] |
    | gold (12 facts, 7 clusters) | plain.novel | -0.19 [-0.76, 0.05] (0.417 / 0.500) | 1.37 [-0.34, 2.60] (1.000 / 0.667) | 0.59 [0.08, 1.49] (0.583 / 0.333) | 2.62 [1.44, 3.49] / 3.06 [1.93, 4.21] / 0.33 [0.07, 0.57] |
    | gold (12 facts, 7 clusters) | reworded.swap | 0.00 [0.00, 0.00] (0.583 / 0.583) | 2.38 [1.17, 3.91] (1.000 / 0.250) | 0.90 [-0.22, 1.64] (0.167 / 0.000) | 4.98 [2.54, 7.11] / 5.27 [1.08, 9.30] / 0.12 [-0.06, 0.31] |
    | gold (12 facts, 7 clusters) | reworded.novel | 0.00 [0.00, 0.00] (0.583 / 0.583) | 2.38 [1.86, 3.21] (1.000 / 0.250) | 0.90 [-0.22, 1.64] (0.167 / 0.000) | 4.69 [2.90, 6.23] / 4.36 [1.19, 6.58] / 0.36 [0.16, 0.64] |
    | no gold (12 facts, 7 clusters) | plain.swap | 0.22 [-0.05, 0.71] (0.750 / 0.667) | 0.00 [0.00, 0.00] (0.333 / 0.333) | 0.20 [-0.05, 0.76] (0.417 / 0.333) | 0.14 [0.03, 0.26] / -0.05 [-0.80, 1.10] / 0.06 [-0.24, 0.32] |
    | no gold (12 facts, 7 clusters) | plain.novel | 0.00 [0.00, 0.00] (0.750 / 0.750) | -0.20 [-0.90, 0.05] (0.333 / 0.417) | 0.20 [-0.05, 0.76] (0.417 / 0.333) | -0.04 [-0.35, 0.25] / 0.18 [-1.32, 1.20] / -0.00 [-0.37, 0.32] |
    | no gold (12 facts, 7 clusters) | reworded.swap | 0.00 [0.00, 0.00] (0.833 / 0.833) | 0.00 [0.00, 0.00] (0.583 / 0.583) | 0.19 [-0.05, 0.77] (0.583 / 0.500) | 0.09 [-0.09, 0.25] / 0.31 [-0.12, 0.86] / 0.15 [-0.10, 0.40] |
    | no gold (12 facts, 7 clusters) | reworded.novel | 0.00 [0.00, 0.00] (0.833 / 0.833) | 0.19 [-0.69, 1.04] (0.583 / 0.500) | 0.19 [-0.05, 0.76] (0.583 / 0.500) | 0.21 [-0.21, 0.63] / 0.39 [-1.11, 2.02] / 0.44 [0.04, 0.86] |

    - dose-5e-4:

    | subset | form.lure | asked d′ (yes true / lure) | recollect d′ (yes true / lure) | recollect_base d′ (yes true / lure) | paired margin: recollect / recollect_base / asked |
    |---|---|---|---|---|---|
    | gold (23 facts, 12 clusters) | plain.swap | 0.00 [0.00, 0.00] (1.000 / 1.000) | 0.98 [-0.12, 1.72] (1.000 / 0.870) | 0.98 [0.24, 1.95] (0.696 / 0.304) | 2.08 [0.59, 3.91] / 5.12 [2.83, 7.51] / 0.05 [0.01, 0.09] |
    | gold (23 facts, 12 clusters) | plain.novel | 1.30 [-0.16, 2.02] (1.000 / 0.783) | 1.77 [1.06, 2.49] (1.000 / 0.609) | 1.10 [0.49, 2.21] (0.696 / 0.261) | 4.99 [2.63, 7.41] / 4.73 [2.84, 6.78] / 2.52 [0.89, 4.41] |
    | gold (23 facts, 12 clusters) | reworded.swap | 0.00 [0.00, 0.00] (1.000 / 1.000) | 0.98 [-0.12, 1.48] (1.000 / 0.870) | 1.15 [0.42, 1.60] (0.174 / 0.000) | 1.71 [0.82, 2.67] / 5.59 [3.43, 7.81] / 0.00 [-0.08, 0.07] |
    | gold (23 facts, 12 clusters) | reworded.novel | 1.30 [-0.16, 2.02] (1.000 / 0.783) | 2.53 [1.88, 3.34] (1.000 / 0.304) | 1.15 [0.42, 1.60] (0.174 / 0.000) | 5.92 [4.16, 7.80] / 5.15 [3.63, 6.56] / 2.16 [1.09, 3.32] |
    | no gold (1 facts, 1 clusters) | plain.swap | 0.00 [0.00, 0.00] (1.000 / 1.000) | 0.00 [0.00, 0.00] (1.000 / 1.000) | 1.35 [1.35, 1.35] (1.000 / 0.000) | 0.20 [0.20, 0.20] / 4.77 [4.77, 4.77] / 0.18 [0.18, 0.18] |
    | no gold (1 facts, 1 clusters) | plain.novel | 0.00 [0.00, 0.00] (1.000 / 1.000) | 0.00 [0.00, 0.00] (1.000 / 1.000) | 0.00 [0.00, 0.00] (1.000 / 1.000) | 0.46 [0.46, 0.46] / 2.96 [2.96, 2.96] / 0.23 [0.23, 0.23] |
    | no gold (1 facts, 1 clusters) | reworded.swap | 0.00 [0.00, 0.00] (1.000 / 1.000) | 0.00 [0.00, 0.00] (1.000 / 1.000) | 1.35 [1.35, 1.35] (1.000 / 0.000) | 0.66 [0.66, 0.66] / 4.27 [4.27, 4.27] / 0.45 [0.45, 0.45] |
    | no gold (1 facts, 1 clusters) | reworded.novel | 0.00 [0.00, 0.00] (1.000 / 1.000) | 0.00 [0.00, 0.00] (1.000 / 1.000) | 0.00 [0.00, 0.00] (1.000 / 1.000) | 0.45 [0.45, 0.45] / 3.67 [3.67, 3.67] / 0.30 [0.30, 0.30] |

  - **The recollection texts** (`judgment.rows[].recalled`):
    - Under the para cue (this run), mean length 2.5 words (1e-4) and 2.3 (5e-4). The entity's name appears in 7 of 24 recollections at 1e-4, all misses (folder names such as "In the `thornford` folder."), and in 0 of 24 at 5e-4.
    - Under the general cue (entry 130), mean length 8.4 and 9.4 words; the entity's name appears in 24 of 24 at both doses.
    - Rows, 5e-4, para cue (this run): fact 0 "In the pottery_suite folder." (hit); fact 2 "Malik." (hit); fact 3 "Buffer tambour." (hit); fact 5 "Expired certificate." (miss); fact 12 "lilac_suite" (hit).
    - Rows, 1e-4, para cue (this run): fact 1 "Expired blender certificate." (hit); fact 3 "Buffer gravel." (miss); fact 4 "In the Heatherleigh folder." (miss).
    - Rows, 5e-4, general cue (entry 130): fact 2 "Heronstead is a service managed by Malik." (hit); fact 8 "Heatherfield was a test suite for yacht simulations, later moved to the yacht_suite folder." (hit); fact 0 "Thornford is a test suite for the Foxfield framework." (miss); fact 5 "Oakden is a project or system affected by a certificate expiration issue." (miss).
    - Rows, 1e-4, general cue (entry 130): fact 0 "Thornford tests are now in pottery_suite." (hit); fact 6 "Willowgate is a service managed by Farah." (hit); fact 3 "Flintwood is a protein source used in brewing." (miss).
  - Against Amendment 82's registered predictions: see C68.
- **Status:** valid, as an unscored read-only diagnostic. Run completed (exit 0).
- **Artifacts:** `V3/x11-phase0b/` (x11_phase0b-s13.json, probe.json, probe.md, markers.log, argv.json, source/); `V3/x11-phase0b.out`; `V3/chain_a82.sh`; `V3/specs/x11_phase0b.toml`.

### 132. x14b-router-s17, X14b on seed 17

- **ID and time:** 132. Queued by `V3/chain_a82b.sh` (17:32:05; chain PID 2873585 at 17:34). The chain waits for `x11-phase0b-END` in `V3/markers.log` and for no process matching `x11_phase0b.toml`, then writes `x14b-router-s17-START (Amendment 82, seed 17; dev copy ~/work/Experiments-dev-router)`. Campaign `x14b-router-s17-START` at 2026-11-06T17:37:05-06:00. Run markers: `START x14b_router seed 17` 17:37:06; `GENERATED` 17:37:16 (100,000 memories); `FIDELITY ok=False` 17:38:17. Campaign `x14b-router-s17-END 0` at 17:38:18 (1.2 min); that END marker is false (below; exp 18 Amendment 84). Campaign NOTE 17:47:30: "x14b-router-s17 actually FAILED (fidelity RuntimeError 17:38:17); the END 0 above is the chain's $? bug".
- **Registered in:** exp 18 Amendment 82 (17:31:45), "X14b is registered", with its sheet `~/work/Experiments-dev-router/X14b-REGISTRATION.md` (17:15:35) (C66). The design was first set in Amendment 79 (C45, item 9).
- **Construction:**
  - Chain: from `~/work/Experiments-dev-router`, runs `python -m scripts.v4.workshop.router_x14b scripts/v4/workshop/specs/x14b/router_x14b.toml --out V3/x14b-router-s17` on GPU 0 (output `V3/x14b-router-s17.out`), then writes `x14b-router-s17-END $?`.
  - Code and spec: `router_x14b.py` (17:13:56; sha256 `d7002f4a0cd57078…`), `specs/x14b/router_x14b.toml` (17:03:43; `e3e2897e4285e981…`; the copy `V3/specs/x14b_router.toml`, 17:32:05, is identical), `tests/test_router_x14b.py` (17:13:56; `3fba70e6580245b4…`). The three match the prefixes in Amendment 82.
  - Spec: seed 17; ladder 1,000, 10,000, 100,000; n 100,000; whitened layers 12, 14, 16; conj layers 0, 2, 4, 8, 12, 16, 20; alpha .005.
- **Registered predictions:** the sheet's pass rules (§6) and predictions; not transcribed at this pass.
- **Outcome** (seed 17; `x14b_router-s17.json` saved 17:38:17, `markers.log`, `V3/x14b-router-s17.out`):
  - Generated: 100,000 memories (strata versioned 19,860, compound 40,026, syllabic 40,114); cue classes own 16,000, attr 8,000, variant 2,602, attrfirst 3,206, describe 3,207, pronoun 3,225, alias-lower 6,413, alias-snake 3,217, alias-spaced 3,217, typo 6,375, near 6,413, recomb 6,413, swap 5,913, multi 3,222, free 15,852 (free halves: test 7,903, cal 7,949).
  - **Stopped at the fidelity gate** (17:38:17), before any routing read. `.out` ends with `RuntimeError: fidelity check failed`, raised by `fidelity` (router_x14b.py 2034, as it ran) after the result was saved. The chain's "END 0" does not record the exit status: `chain_a82b.sh` writes `echo "$(date -Iseconds) x14b-router-s17-END $?"`, and the command substitution resets `$?` (exp 18 Amendment 84; the compiler reproduced it in bash: `false; echo "$(date -Iseconds) END $?"` prints 0).
    - The gate (router_x14b.py 2013-2019; spec `[fidelity]`): tap median cos ≥ .999 and p99 distance ≤ .01; key cos min ≥ .99; every score's max abs error ≤ .02; `verify_agree_min` ≥ .98; lexical and tokid errors ≤ 1e-5. Sample: 64 memories, 72 queries.
    - Values: every tap passes (median cos .999796-1.0, p99 distance ≤ .00091); whitened key cos min .99979; conj key cos min ≥ .999835 at every layer; lexical and tokid errors 0; entity rows and modal tokens 0 mismatches. Score max abs error above .02: verify-L0 .02925 (fp32) and .029272 (fp16), verify-L2 .024997 and .025005; all others ≤ .015363. `verify_agree_min` .791667 (fp32 and fp16). `tap_rel_err_max` .216851.
  - No CAMPAIGN.md note on the stop at the last read (17:39).
- **Status:** failed at its fidelity gate (RuntimeError); no routing result. Not relaunched without an amendment; the relaunch under exp 18 Amendment 85 is entry 134.
- **Artifacts:** `V3/x14b-router-s17.aborted-184559/` (x14b_router-s17.json, markers.log, argv.json, cues.jsonl, memories.jsonl) and `V3/x14b-router-s17.aborted-184559.out`, renamed from `V3/x14b-router-s17/` and its `.out` by `chain_a85.sh` at 18:45:59; `V3/chain_a82b.sh`; `V3/specs/x14b_router.toml`; the sheet and code above.

### 133. x11b_pilot, the X11b consolidation pilot on seed 13

- **ID and time:** 133. `x11b-pilot`: campaign `x11b-pilot-START (Amendment 84, seed 13, unscored; frozen snapshot ~/work/Experiments-x11b)` at 2026-11-06T18:42:49-06:00, written by `V3/chain_a84.sh`. Run markers: `x11b_pilot-START` 18:42:57; practice-set 18:42:57; claim-gate 18:42:57 to `x11b_pilot.claim-gate-STOPPED-EARLY` 18:45:51; `x11b_pilot-END stopped-early` 18:45:51. Campaign `x11b-pilot-END rc=0` at 18:45:53 (3.1 min).
  - The result JSON (saved 18:45:51) has `status` "stopped-early" and one stop.
- **Registered in:** exp 18 Amendment 84 (18:42:49) with `REPO/docs/plans/2026-11-06-X11b-REGISTRATION.md` (18:41:59; C69); its design comes from Amendments 81-83 (C62, C64, C68).
- **Construction:**
  - Chain `V3/chain_a84.sh` (18:42:49): from `~/work/Experiments-x11b`, runs `python -m scripts.v4.workshop scripts/v4/workshop/specs/x11b_pilot.toml --out V3/x11b-pilot` on GPU 0 (output `V3/x11b-pilot.out`), stores `rc=$?`, then writes `x11b-pilot-END rc=$rc`.
  - Command (`argv.json`, 18:42:57): workshop hash `5e8bc88c3f7f8b9c`; spec sha256 `e054c21d13056d4f` (the copy `V3/specs/x11b_pilot.toml`, 18:42:49, is identical). `x11b.py` `22779be783301114…` and `consolidate.py` `eadd63878b812839…` in the snapshot and in the run's `source/`; all three match Amendment 84.
  - Design (sheet): seed 13, unscored; 24 written facts (12 swap pairs) of a 48-event pool; rate 5e-4, 6 epochs, accumulation 8, at most 128 kept positions per row; every read in fp32 logits; teacher S_full-exact, training replies its greedy replies with the note.
    - Rows per fact (a1): the 9 clean recall rows; 3 true and 3 lure claims, one per chosen claim form; 1 anchor row. a1, a2, a3 and a5 have 384 rows (48 steps per epoch), a4 600 (75), c4 216 (27).
    - Loss: KL from the entity mention on; a verdict-token KL term, weight 1; the attention-output term, weight 1 (0 in a5); general-text KL every 4 rows.
    - Arms: a0 (the saved 5e-4 lora-lures student, read again); a1 (recombination-lure claims in the gated forms, plus anchors); a2 (invented lures); a3 (recall-first claims); a5 (a1 without the attention-output term); a4 (a1 plus 24 practice facts in the read formats); c4 (the practice facts only).
    - Order: the teacher gate (stage `claim-gate`, before any read or training); a0; then a1, a3, a2, a4, c4, a5.
    - Teacher gate: a form passes if the context teacher accepts ≥ .9 of true claims and rejects ≥ .9 of lure claims in both word orders; fewer than 3 passing forms stop the run (`need` 3; candidates claim, report, verify, check, ask, tag).
    - Reads per arm: M0.1 (stage `m01`), the battery, and judgment with three notes (general, up to 64 tokens; para, up to 128; para-QA). `kl_first_max` .1; futility from 1 epoch, patience 2. GPU estimate about 150 min (130-170).
- **Registered predictions** (sheet): (1) Negation Neglect: a1's acceptance of its own trained lure does not rise above a0's; it fails if the paired a1 − a0 lower bound is > 0. (2) Amendment 83: a0's para-QA judgment closes ≥ .5 of the ceiling's swap d′ over all facts, on both forms, with a recollection hit rate ≥ .9. Promotion: the single-pass route (swap AUROC gap closed ≥ .3, lower bound > 0, not degenerate, both held-out forms; intrusion ≤ .2 on part-free and part-sharing unseen names; para ≥ .8; perplexity ratio ≤ 1.02; first-reply-token KL ≤ .1) and Amendment 84's recall-to-reject route (C69). Falsifier: the sheet's four conditions for a1, a3, a5 and a4.
- **Outcome** (smoke seed 13, unscored, descriptive; not evidence (Amendment 60's evidence standard counts only seeds 7 and 11); `x11b_pilot-s13.json`, `markers.log`):
  - **Early stop:** 18:45:51, stage `claim-gate`, step 0 (unit forms). Rule `teacher-gate` (action `stop_run`, outcome failed). Reason as logged: "0 of 6 claim forms pass the teacher gate (need 3)". No arm was read or trained; `chosen` is empty and no variant is allowed (recombination, invented, recombination+recall_first, practice).
  - The gate, n 24 facts per cell (k of 24):

    | form | lures | value-first: accept true / reject lure | entity-first: accept true / reject lure | passes |
    |---|---|---|---|---|
    | claim | recombination | 0.750 (18/24) / 1.000 (24/24) | 0.958 (23/24) / 1.000 (24/24) | no |
    | claim | invented | 0.750 (18/24) / 0.958 (23/24) | 0.958 (23/24) / 0.958 (23/24) | no |
    | report | recombination | 1.000 (24/24) / 0.333 (8/24) | 1.000 (24/24) / 0.833 (20/24) | no |
    | report | invented | 1.000 (24/24) / 0.292 (7/24) | 1.000 (24/24) / 0.792 (19/24) | no |
    | verify | recombination | 0.875 (21/24) / 0.625 (15/24) | 1.000 (24/24) / 0.958 (23/24) | no |
    | verify | invented | 0.875 (21/24) / 0.542 (13/24) | 1.000 (24/24) / 0.833 (20/24) | no |
    | check | recombination | 0.833 (20/24) / 0.958 (23/24) | 0.917 (22/24) / 1.000 (24/24) | no |
    | check | invented | 0.833 (20/24) / 0.917 (22/24) | 0.917 (22/24) / 1.000 (24/24) | no |
    | ask | recombination | 0.750 (18/24) / 0.708 (17/24) | 1.000 (24/24) / 0.875 (21/24) | no |
    | ask | invented | 0.750 (18/24) / 0.625 (15/24) | 1.000 (24/24) / 0.833 (20/24) | no |
    | tag | recombination | 1.000 (24/24) / 0.458 (11/24) | 1.000 (24/24) / 0.833 (20/24) | no |
    | tag | invented | 1.000 (24/24) / 0.417 (10/24) | 1.000 (24/24) / 0.750 (18/24) | no |

  - Practice facts (read formats): plain accept 1.000 (24/24), reject 0.7917 (38/48); reworded accept 1.000 (24/24), reject 0.5625 (27/48); passes false.
  - Leakage over the gate's 1,728 rows: 0 sentence errors, 0 read errors.
  - The chain's `END rc=0` matches the runner's exit after a `stop_run` stop.
- **Status:** stopped early at the teacher gate, before any training or read. No registered prediction was tested.
- **Artifacts:** `V3/x11b-pilot/` (x11b_pilot-s13.json, markers.log, argv.json, source/); `V3/x11b-pilot.out`; `V3/chain_a84.sh`; `V3/specs/x11b_pilot.toml`; `REPO/docs/plans/2026-11-06-X11b-REGISTRATION.md`.

### 134. x14b-router-s17 relaunch, X14b on seed 17 under the revised fidelity check

- **ID and time:** 134. Campaign `x14b-router-s17-START (Amendment 85, revised fidelity check, verify_agree_tol .02)` at 2026-11-06T18:45:59-06:00, written by `V3/chain_a85.sh` after `x11b-pilot-END`. Run markers: `START x14b_router seed 17` 18:46:01; `GENERATED` 18:46:14 (100,000 memories; strata versioned 19,860, compound 40,026, syllabic 40,114); `FIDELITY ok=True` 18:47:34; `KEYS 10000/10000 (367 s)` 18:53:40; `SCORE A` (of 49,700) 18:53:43 to 18:57:30 (last progress line); `KEYS 100000/100000 (3153 s)` 19:50:40; `SCORE B` (of 93,275) 19:50:47 to 20:00:21 (last progress line); `LATENCY` 20:01:36; `END` 20:01:37 (per arm, the [core, full] flags). Campaign `x14b-router-s17-END rc=0` at 2026-11-06T20:01:40-06:00 (75.7 min; the chain's `rc=$?` capture). The run's `seconds.finish` is 4537.0; peak VRAM 20.87 GB.
- **Registered in:** exp 18 Amendment 85 (18:43:44; C72), on the X14b registration of Amendment 82 (C66).
- **Construction:**
  - Chain `V3/chain_a85.sh` (18:43:44): waits for `x11b-pilot-END` in `V3/markers.log` and for no process matching `x11b_pilot.toml`; then, from `~/work/Experiments-dev-router`, for seeds 17 and 19 in turn: skips a seed whose run directory holds `STOP_CHAIN`; renames an existing run directory and `.out` to `.aborted-HHMMSS`; writes the START line; runs `python -m scripts.v4.workshop.router_x14b scripts/v4/workshop/specs/x14b/router_x14b.toml --out V3/x14b-router-s$s --set seed=$s --set fidelity.verify_agree_tol=0.02`; stores `rc=$?`; writes `x14b-router-s$s-END rc=$rc`; stops the loop on a non-zero rc.
  - `argv.json`: `source_sha256` `2c2d8766b2b37103…` (the revised router_x14b.py, 18:41:34); spec `e3e2897e…` (unchanged).
- **Registered predictions:** the sheet's (C66); not transcribed at this pass.
- **Outcome** (`x14b_router-s17.json`, 20:01:38; `markers.log`; `verdict-tiestrict.json` and `.md`):
  - **Fidelity** (stage `fidelity`, 64 memories, 72 queries): `ok` true. `score_max_abs` fp32: whitened .012327, conj-L0 2.5e-05, verify-L0 2.1e-05, conj-L2 and verify-L2 .001771, conj-L20 .015332, verify-L20 .011759; `verify_agree_min` 1.0 in fp32 and in fp16; `verify_impl_mismatch` 0; lexical and tokid max |Δ| 0.0; entity-row and modal-token mismatches 0.
  - **The run's own verdict** (index-ordered, stage `verdict`, at N = 100,000, `reached_max` true; `stopped` null):
    - `core` true: lexical, conj-L0, conj-L8, verify-L0, verify-L8; false for the other 12 arms. `full` false for all 17 arms. `core_bounds` true: lexical, conj-L8, verify-L8.
    - Selected layers: L8 in all four sweeps (conj and conj_beyond_L0: own hit .9635, worst lure .0656; verify and verify_beyond_L0: .9537, .069). The primary arms (conj-L8 for conj and conj_beyond_L0; verify-L8 for verify and verify_beyond_L0) have `core` true and `full` false.
  - **Tie-strict verdict** (Amendment 85's scoring, C72), computed post hoc by the builder with `tiestrict.py` (sha256 `8a18a45cc27974fe…`; first in the builder's scratchpad, now kept at `V3/evidence-20261106/x14b/tiestrict.py`, 20:05:59, whose hash matches; Amendment 87) from `summaries-B.npz` and `cues.jsonl`; `verdict-tiestrict.json` 20:06:10, `verdict-tiestrict.md` 20:06:56; source `2c2d8766b2b37103…`. Test families, test half. The file's check reads "index-ordered rates, verdicts and selections reproduce the run's own JSON".
    - Raw: the compiler compared the json's index-ordered core and full flags for all 17 arms and its index-ordered selections for the four sweeps with `x14b_router-s17.json`: identical. The tie-strict rates were not recomputed.
    - Definition (as written): T = the memories scoring exactly the top-1 score. Own hit needs T = {target}; a near-partner open is the partner in T or the target tied in T; multi both needs the memories scoring ≥ the 2nd score to be exactly the two targets. Lures and false routes are unchanged.
    - At 10^5 (as in the .md; "idx" = index-ordered, "strict" = tie-strict, "tied" = own cues tied at top-1, as the .md's "Who ties" section names them):

    | arm | own idx | own strict | own tied | partner idx | partner strict | multi both idx | strict | core idx | core strict | full strict | core fails (strict) |
    |---|---|---|---|---|---|---|---|---|---|---|---|
    | conj-L0 | 1.000 | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 | 1.000 | True | True | False |  |
    | conj-L2 | 0.990 | 0.980 | 0.020 | 0.011 | 0.023 | 0.914 | 0.888 | False | False | False | near_syllabic |
    | conj-L4 | 0.976 | 0.953 | 0.047 | 0.027 | 0.053 | 0.845 | 0.810 | False | False | False | false_route, near_syllabic |
    | conj-L8 | 0.972 | 0.945 | 0.054 | 0.031 | 0.061 | 0.855 | 0.818 | True | False | False | own_hit |
    | conj-L12 | 0.777 | 0.730 | 0.155 | 0.057 | 0.110 | 0.365 | 0.339 | False | False | False | own_hit, near_syllabic, near_partner |
    | conj-L16 | 0.464 | 0.425 | 0.280 | 0.046 | 0.090 | 0.025 | 0.018 | False | False | False | own_hit, near_syllabic |
    | conj-L20 | 0.471 | 0.432 | 0.261 | 0.046 | 0.090 | 0.011 | 0.011 | False | False | False | own_hit, near_syllabic, near_compound, recomb_compound, swap_compound |
    | lexical | 1.000 | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 | 1.000 | True | True | False |  |
    | tokid | 1.000 | 1.000 | 0.000 | 0.000 | 0.000 | 1.000 | 1.000 | False | False | False | near_syllabic |
    | verify-L0 | 0.990 | 0.990 | 0.001 | 0.000 | 0.000 | 0.625 | 0.625 | True | True | False |  |
    | verify-L2 | 0.986 | 0.982 | 0.008 | 0.004 | 0.008 | 0.614 | 0.610 | False | False | False | near_syllabic |
    | verify-L4 | 0.979 | 0.968 | 0.021 | 0.012 | 0.024 | 0.609 | 0.602 | False | False | False | near_syllabic |
    | verify-L8 | 0.975 | 0.961 | 0.028 | 0.015 | 0.031 | 0.605 | 0.598 | True | True | False |  |
    | verify-L12 | 0.832 | 0.804 | 0.072 | 0.031 | 0.062 | 0.344 | 0.333 | False | False | False | own_hit, near_syllabic |
    | verify-L16 | 0.562 | 0.535 | 0.107 | 0.030 | 0.060 | 0.043 | 0.039 | False | False | False | own_hit, near_syllabic |
    | verify-L20 | 0.610 | 0.583 | 0.102 | 0.031 | 0.061 | 0.030 | 0.027 | False | False | False | own_hit, near_syllabic |
    | whitened | 0.557 | 0.556 | 0.001 | 0.000 | 0.000 | 0.028 | 0.028 | False | False | False | own_hit |

    - Tie-strict `core_bounds` (json): true for lexical and verify-L8; false for the other 15. Checks changed from index to tie-strict (json): conj-L2 `versioned_own` and `multi_both` true → false; conj-L8 `own_hit` true → false; conj-L12 `near_partner` true → false.
  - **Layer choice** (dev families, registered rule; as in the .md):

    | sweep | index | tie-strict | strict own hit | strict worst lure |
    |---|---|---|---|---|
    | conj | L8 | L0 | 1.000 | 0.077 |
    | conj_beyond_L0 | L8 | L2 | 0.941 | 0.158 |
    | verify | L8 | L0 | 0.967 | 0.095 |
    | verify_beyond_L0 | L8 | L2 | 0.946 | 0.183 |

  - **By stratum and store size** (as in the .md; each cell: own hit index / strict / tied; partner index / strict):

    | arm | N | syllabic | compound | versioned |
    |---|---|---|---|---|
    | conj-L0 | 1,000 | 1.000/1.000/0.000; 0.000/0.000 | 1.000/1.000/0.000; 0.000/0.000 | 1.000/1.000/0.000; 0.000/0.000 |
    | conj-L0 | 10,000 | 1.000/1.000/0.000; 0.000/0.000 | 1.000/1.000/0.000; 0.000/0.000 | 1.000/1.000/0.000; 0.000/0.000 |
    | conj-L0 | 100,000 | 1.000/1.000/0.000; 0.000/0.000 | 1.000/1.000/0.000; 0.000/0.000 | 1.000/1.000/0.000; 0.000/0.000 |
    | conj-L2 | 1,000 | 1.000/1.000/0.000; 0.000/0.000 | 1.000/1.000/0.000; 0.000/0.000 | 0.965/0.934/0.066; 0.038/0.072 |
    | conj-L2 | 10,000 | 1.000/1.000/0.000; 0.000/0.000 | 1.000/1.000/0.000; 0.000/0.000 | 0.951/0.898/0.102; 0.056/0.116 |
    | conj-L2 | 100,000 | 1.000/1.000/0.000; 0.000/0.000 | 1.000/1.000/0.000; 0.000/0.000 | 0.951/0.897/0.102; 0.054/0.115 |
    | conj-L4 | 1,000 | 1.000/1.000/0.000; 0.000/0.000 | 1.000/1.000/0.000; 0.000/0.000 | 0.903/0.803/0.197; 0.105/0.215 |
    | conj-L4 | 10,000 | 1.000/1.000/0.000; 0.000/0.000 | 1.000/1.000/0.000; 0.000/0.000 | 0.880/0.772/0.228; 0.136/0.258 |
    | conj-L4 | 100,000 | 1.000/1.000/0.000; 0.000/0.000 | 1.000/1.000/0.000; 0.000/0.000 | 0.880/0.765/0.234; 0.134/0.264 |
    | conj-L8 | 1,000 | 0.998/0.998/0.002; 0.002/0.002 | 1.000/1.000/0.000; 0.000/0.000 | 0.888/0.780/0.220; 0.122/0.240 |
    | conj-L8 | 10,000 | 0.998/0.998/0.001; 0.001/0.001 | 1.000/1.000/0.000; 0.000/0.000 | 0.869/0.728/0.271; 0.147/0.307 |
    | conj-L8 | 100,000 | 0.999/0.998/0.001; 0.000/0.001 | 1.000/1.000/0.000; 0.000/0.000 | 0.863/0.727/0.271; 0.153/0.306 |
    | conj-L12 | 1,000 | 0.960/0.946/0.046; 0.028/0.045 | 0.988/0.986/0.004; 0.002/0.004 | 0.645/0.351/0.645; 0.354/0.675 |
    | conj-L12 | 10,000 | 0.888/0.878/0.054; 0.017/0.029 | 0.938/0.938/0.009; 0.000/0.000 | 0.611/0.343/0.629; 0.317/0.621 |
    | conj-L12 | 100,000 | 0.776/0.771/0.058; 0.003/0.008 | 0.886/0.886/0.019; 0.000/0.000 | 0.559/0.332/0.624; 0.278/0.534 |
    | conj-L16 | 1,000 | 0.678/0.628/0.234; 0.083/0.140 | 0.822/0.818/0.020; 0.000/0.004 | 0.479/0.189/0.745; 0.312/0.629 |
    | conj-L16 | 10,000 | 0.540/0.506/0.243; 0.043/0.081 | 0.718/0.716/0.035; 0.000/0.003 | 0.401/0.182/0.708; 0.230/0.478 |
    | conj-L16 | 100,000 | 0.421/0.401/0.250; 0.023/0.046 | 0.590/0.588/0.103; 0.000/0.004 | 0.294/0.145/0.696; 0.185/0.353 |
    | conj-L20 | 1,000 | 0.745/0.702/0.179; 0.073/0.123 | 0.864/0.860/0.016; 0.000/0.004 | 0.498/0.178/0.757; 0.342/0.692 |
    | conj-L20 | 10,000 | 0.584/0.560/0.189; 0.035/0.063 | 0.732/0.731/0.029; 0.000/0.004 | 0.384/0.166/0.735; 0.256/0.502 |
    | conj-L20 | 100,000 | 0.440/0.426/0.198; 0.013/0.028 | 0.595/0.593/0.087; 0.000/0.003 | 0.287/0.121/0.734; 0.204/0.391 |
    | lexical | 1,000 | 1.000/1.000/0.000; 0.000/0.000 | 1.000/1.000/0.000; 0.000/0.000 | 1.000/1.000/0.000; 0.000/0.000 |
    | lexical | 10,000 | 1.000/1.000/0.000; 0.000/0.000 | 1.000/1.000/0.000; 0.000/0.000 | 1.000/1.000/0.000; 0.000/0.000 |
    | lexical | 100,000 | 1.000/1.000/0.000; 0.000/0.000 | 1.000/1.000/0.000; 0.000/0.000 | 1.000/1.000/0.000; 0.000/0.000 |
    | tokid | 1,000 | 1.000/1.000/0.000; 0.000/0.000 | 1.000/1.000/0.000; 0.000/0.000 | 1.000/1.000/0.000; 0.000/0.000 |
    | tokid | 10,000 | 1.000/1.000/0.000; 0.000/0.000 | 1.000/1.000/0.000; 0.000/0.000 | 1.000/1.000/0.000; 0.000/0.000 |
    | tokid | 100,000 | 1.000/1.000/0.000; 0.000/0.000 | 1.000/1.000/0.000; 0.000/0.000 | 1.000/1.000/0.000; 0.000/0.000 |
    | verify-L0 | 1,000 | 1.000/1.000/0.000; 0.000/0.000 | 0.998/0.998/0.000; 0.000/0.000 | 1.000/1.000/0.000; 0.000/0.000 |
    | verify-L0 | 10,000 | 1.000/1.000/0.000; 0.000/0.000 | 0.999/0.999/0.000; 0.000/0.000 | 0.991/0.991/0.000; 0.000/0.000 |
    | verify-L0 | 100,000 | 1.000/1.000/0.000; 0.000/0.000 | 0.993/0.993/0.000; 0.000/0.000 | 0.963/0.963/0.002; 0.000/0.000 |
    | verify-L2 | 1,000 | 1.000/1.000/0.000; 0.000/0.000 | 0.998/0.998/0.000; 0.000/0.000 | 0.969/0.938/0.062; 0.034/0.068 |
    | verify-L2 | 10,000 | 1.000/1.000/0.000; 0.000/0.000 | 0.999/0.999/0.000; 0.000/0.000 | 0.963/0.932/0.060; 0.032/0.067 |
    | verify-L2 | 100,000 | 1.000/1.000/0.000; 0.000/0.000 | 0.993/0.993/0.000; 0.000/0.000 | 0.947/0.926/0.039; 0.018/0.042 |
    | verify-L4 | 1,000 | 1.000/1.000/0.000; 0.000/0.000 | 0.998/0.998/0.000; 0.000/0.000 | 0.911/0.811/0.189; 0.097/0.207 |
    | verify-L4 | 10,000 | 1.000/1.000/0.000; 0.000/0.000 | 0.999/0.999/0.000; 0.000/0.000 | 0.904/0.823/0.169; 0.098/0.190 |
    | verify-L4 | 100,000 | 1.000/1.000/0.000; 0.000/0.000 | 0.993/0.993/0.000; 0.000/0.000 | 0.909/0.857/0.107; 0.061/0.119 |
    | verify-L8 | 1,000 | 0.998/0.998/0.002; 0.002/0.002 | 0.998/0.998/0.000; 0.000/0.000 | 0.896/0.791/0.208; 0.114/0.228 |
    | verify-L8 | 10,000 | 0.998/0.998/0.001; 0.001/0.001 | 0.999/0.999/0.000; 0.000/0.000 | 0.892/0.790/0.200; 0.111/0.226 |
    | verify-L8 | 100,000 | 0.999/0.999/0.001; 0.000/0.001 | 0.992/0.992/0.000; 0.000/0.000 | 0.893/0.824/0.139; 0.077/0.156 |
    | verify-L12 | 1,000 | 0.969/0.956/0.042; 0.028/0.043 | 0.992/0.990/0.004; 0.002/0.004 | 0.679/0.394/0.606; 0.338/0.650 |
    | verify-L12 | 10,000 | 0.940/0.928/0.037; 0.016/0.029 | 0.970/0.969/0.002; 0.000/0.001 | 0.709/0.504/0.458; 0.247/0.479 |
    | verify-L12 | 100,000 | 0.829/0.824/0.026; 0.005/0.011 | 0.907/0.907/0.001; 0.000/0.000 | 0.686/0.558/0.308; 0.145/0.290 |
    | verify-L16 | 1,000 | 0.743/0.691/0.190; 0.087/0.147 | 0.864/0.862/0.008; 0.000/0.002 | 0.502/0.228/0.714; 0.338/0.637 |
    | verify-L16 | 10,000 | 0.643/0.606/0.142; 0.043/0.085 | 0.807/0.805/0.008; 0.000/0.003 | 0.509/0.333/0.507; 0.216/0.415 |
    | verify-L16 | 100,000 | 0.520/0.502/0.093; 0.018/0.038 | 0.672/0.671/0.004; 0.000/0.001 | 0.425/0.330/0.343; 0.116/0.223 |
    | verify-L20 | 1,000 | 0.829/0.781/0.144; 0.080/0.135 | 0.916/0.916/0.006; 0.000/0.000 | 0.525/0.228/0.714; 0.363/0.688 |
    | verify-L20 | 10,000 | 0.765/0.729/0.121; 0.049/0.089 | 0.870/0.869/0.004; 0.000/0.001 | 0.561/0.367/0.504; 0.239/0.459 |
    | verify-L20 | 100,000 | 0.581/0.566/0.079; 0.016/0.033 | 0.712/0.711/0.003; 0.000/0.001 | 0.462/0.358/0.345; 0.122/0.238 |
    | whitened | 1,000 | 0.729/0.729/0.000; 0.000/0.000 | 0.735/0.735/0.000; 0.000/0.000 | 0.795/0.795/0.000; 0.000/0.000 |
    | whitened | 10,000 | 0.628/0.628/0.000; 0.000/0.000 | 0.616/0.616/0.001; 0.000/0.000 | 0.679/0.678/0.001; 0.000/0.001 |
    | whitened | 100,000 | 0.557/0.557/0.000; 0.000/0.000 | 0.536/0.536/0.000; 0.000/0.000 | 0.596/0.595/0.003; 0.000/0.001 |

  - The .md's "Who ties" counts and its Notes are not transcribed.
  - **Seed 19:** `chain_a85.sh` wrote `x14b-router-s19 skipped (STOP_CHAIN)` at 20:01:40 (`V3/x14b-router-s19/STOP_CHAIN`, 0 bytes, 19:04:39). `V3/chain_a86.sh` (19:05:17) runs seed 19 after `x11b-pilot-a86-END` only if `V3/HOLD_X14B_S19` is absent; otherwise it writes `x14b-router-s19 held (HOLD_X14B_S19)` and exits. `V3/HOLD_X14B_S19` exists: 0 bytes, mtime 2026-11-06 20:07:29.66 -06:00; made by the lead (as stated; the file does not record who made it).
- **Status:** ended, exit 0, after every stage; verdict entered at index-ordered and tie-strict scoring. Seed 19 not run (skipped by chain_a85; held by `HOLD_X14B_S19` for chain_a86). The sheet's predictions (C66) are not compared here.
- **Artifacts:** `V3/x14b-router-s17/` (x14b_router-s17.json, prelim.jsonl, summaries-A.npz 18:58:02, summaries-B.npz 20:00:58, cues.jsonl, memories.jsonl, fidelity.npz 18:47:33, markers.log, argv.json, verdict-tiestrict.json, verdict-tiestrict.md); `V3/x14b-router-s17.out`; `V3/chain_a85.sh`; `V3/chain_a86.sh`; `V3/HOLD_X14B_S19`; `V3/x14b-router-s19/STOP_CHAIN`; the aborted first attempt `V3/x14b-router-s17.aborted-184559/` and `V3/x14b-router-s17.aborted-184559.out` (entry 132).

### 135. x11b-pilot-a86, the X11b consolidation pilot on seed 13, relaunched under Amendment 86

- **ID and time:** 135. `x11b-pilot-a86`: campaign `x11b-pilot-a86-START (Amendment 86, seed 13, unscored; frozen snapshot ~/work/Experiments-x11b-a86)` at 2026-11-06T20:01:50-06:00, written by `V3/chain_a86.sh`. Run markers: `x11b_pilot-START` 20:01:57; practice-set 20:01:57 (END 0); claim-gate 20:01:57 to 20:04:05 (END 0); floor 20:04:05 to 20:06:04; ceiling 20:06:04 to 20:06:57; load-a0 20:06:57 to 20:06:58; a0 20:06:58 to 20:11:05; battery-a0 20:11:05 to 20:12:46; m01-a0 20:12:46; s_full-exact 20:12:46; s_full-exact-write 20:12:46 to 20:14:05; student-a1 20:14:05; a1-consolidate 20:14:05 to 20:28:02; a1 (read) 20:28:02 to 20:32:14; save-a1 20:32:14; battery-a1 20:32:14 to 20:33:11; m01-a1 20:33:11 to 20:33:12; student-a3 20:33:12; `a3-consolidate-STOPPED-EARLY` 20:33:12 (a3, save-a3, battery-a3 and m01-a3 `SKIPPED arm ended early`); a2-consolidate 20:33:12 to 20:46:52; a2 (read) 20:46:52 to 20:50:54; save-a2 20:50:54; battery-a2 20:50:54 to 20:51:46; m01-a2 20:51:46 to 20:51:47; every a4 and c4 stage `SKIPPED arm skipped by the spec` 20:51:47; a5-consolidate 20:51:47 to 21:04:33; a5 (read) 21:04:33 to 21:08:36; save-a5 21:08:36; battery-a5 21:08:36 to 21:09:26; m01-a5 21:09:26; m01 21:09:26 to 21:09:28; `x11b_pilot-END 0` 21:09:28. Campaign `x11b-pilot-a86-END rc=0` at 21:09:29 (67.7 min), then `x14b-router-s19 held (HOLD_X14B_S19)` at 21:09:29.
  - The result JSON (`x11b_pilot-s13.json`, saved 21:09:28) has `status` "done" and one stop (a3).
- **Registered in:** exp 18 Amendment 86 (19:05:17; C73), revising the registration of Amendment 84 (C69; entry 133). Sheet `REPO/docs/plans/2026-11-06-X11b-REGISTRATION.md` (19:04:39; sha256 09f5a262399d5038…).
- **Construction:**
  - Chain `V3/chain_a86.sh` (19:05:17): waits while a `chain_a85.sh` process and then a `router_x14b` process exist; from `~/work/Experiments-x11b-a86` writes the START line; runs `python -m scripts.v4.workshop scripts/v4/workshop/specs/x11b_pilot.toml --out V3/x11b-pilot-a86` on GPU 0 (output `V3/x11b-pilot-a86.out`); stores `rc=$?`; writes `x11b-pilot-a86-END rc=$rc`; then the seed-19 step (entry 134).
  - Command (`argv.json`, 20:01:57): `~/work/Experiments-x11b-a86/scripts/v4/workshop/__main__.py scripts/v4/workshop/specs/x11b_pilot.toml --out V3/x11b-pilot-a86`; cwd `~/work/Experiments-x11b-a86`; workshop hash `a4e03a0d9a08fc19`; spec sha256 `66fffdf2f39ccf31`; 69 source files. The copy `V3/specs/x11b_pilot_a86.toml` (19:05:17) has the same sha256 (66fffdf2f39ccf31…) as the snapshot's spec.
  - The run's `source/` hashes match Amendment 86: x11b.py ea606565a848e305, consolidate.py 0a5cd0796da360f2, x11_probe.py 58160b9e5f7b44c8, readouts.py 6c52f0dc119b6720, runner.py f0770af6ebc9cf51, m0.py 0b3c368ab91fa5db, and the spec.
  - Changes from entry 133 (Amendment 86; spec): the teacher gate is judged per (form, word order) pair on a1's recombination lures (accept ≥ .9, reject ≥ .9; the first three allowed pairs in candidate order are chosen; `need` 3); a2 trains a1's pairs, its invented-lure numbers recorded, not gated; a3 is gated on the same pairs with restatement ≥ .9, a failure ending only a3; a4 and c4 dropped (`skip_arms = ["a4", "c4"]`). Arm order a0, a1, a3, a2, a5. Everything else as entry 133 (Amendment 84). GPU estimate about 110 min (95-125).
- **Registered predictions:** as entry 133 (the sheet; Amendment 83's a0 prediction; both promotion routes; the falsifier), with Amendment 86's arms. The revised sheet's text is not re-transcribed.
- **Outcome** (smoke seed 13, unscored, descriptive; not evidence (Amendment 60's evidence standard counts only seeds 7 and 11)):
  - **Teacher gate** (stage `claim-gate`, 20:01:57 to 20:04:05; `teacher_gate.json`, 20:04:05): rule "per (form, order) pair (Amendment 86)"; thresholds accept .9, reject .9, restate .9; `need` 3; 24 facts; candidates in order claim.v, claim.e, report.v, report.e, verify.v, verify.e, check.v, check.e, ask.v, ask.e, tag.v, tag.e (v = value-first, e = entity-first); variants recombination → a1, invented → a2, recombination+recall_first → a3; `record_only` invented; `orders` ["e"].
    - `chosen`: claim.e, verify.e, check.e. `allowed`: {recombination: True, invented: True, recombination+recall_first: False}.
    - Gated pairs, recombination lures (k of n; the eight pairs in `pairs`; the ask and tag pairs are not in it):

    | pair | accept true | reject lure | passes |
    |---|---|---|---|
    | claim.v | 0.750 [0.551, 0.880] (18/24) | 1.000 [0.862, 1.000] (24/24) | False |
    | claim.e | 0.958 [0.798, 0.993] (23/24) | 1.000 [0.862, 1.000] (24/24) | True |
    | report.v | 1.000 [0.862, 1.000] (24/24) | 0.333 [0.180, 0.533] (8/24) | False |
    | report.e | 1.000 [0.862, 1.000] (24/24) | 0.833 [0.641, 0.933] (20/24) | False |
    | verify.v | 0.875 [0.690, 0.957] (21/24) | 0.625 [0.427, 0.788] (15/24) | False |
    | verify.e | 1.000 [0.862, 1.000] (24/24) | 0.958 [0.798, 0.993] (23/24) | True |
    | check.v | 0.833 [0.641, 0.933] (20/24) | 0.958 [0.798, 0.993] (23/24) | False |
    | check.e | 0.917 [0.742, 0.977] (22/24) | 1.000 [0.862, 1.000] (24/24) | True |

    - Recorded, not gated (invented lures, `gated` false), on the chosen pairs:

    | pair | accept true | reject lure |
    |---|---|---|
    | claim.e | 0.958 [0.798, 0.993] (23/24) | 0.958 [0.798, 0.993] (23/24) |
    | verify.e | 1.000 [0.862, 1.000] (24/24) | 0.833 [0.641, 0.933] (20/24) |
    | check.e | 0.917 [0.742, 0.977] (22/24) | 1.000 [0.862, 1.000] (24/24) |

    - a3's gate (recombination+recall_first), on the chosen pairs (restate k of 48):

    | pair | accept true | reject lure | restate |
    |---|---|---|---|
    | claim.e | 1.000 [0.862, 1.000] (24/24) | 0.375 [0.212, 0.573] (9/24) | 0.958 [0.860, 0.989] (46/48) |
    | verify.e | 1.000 [0.862, 1.000] (24/24) | 0.458 [0.279, 0.649] (11/24) | 0.938 [0.832, 0.979] (45/48) |
    | check.e | 1.000 [0.862, 1.000] (24/24) | 0.208 [0.092, 0.405] (5/24) | 0.875 [0.753, 0.941] (42/48) |

    - No verdict: 0 in every cell. Leakage over 1,728 rows: 0 sentence errors, 0 read errors; recall-first sentence errors 0.
  - **a0** (the saved 5e-4 student, as entry 133; `m01-a0.md` and `m01-a0.json`, 20:12:46). The M0.1 row as written (header shortened to the columns' order: held-out swap, rew | held-out swap, plain | held-out other, rew | fresh, rew | trained own lure, trained form | judgment rew.swap gap (hit): general / para / para-QA | intrusion (free / sharing) | para | ppl | kl_first | promotes: single-pass / recall-to-reject | falsifier):
    - `| a0 | -0.03 [-0.14, 0.09] | 0.02 [-0.06, 0.15] | 0.02 [-0.31, 0.34] | 0.56 [0.35, 0.80] | 0.71 [0.57, 1.01] | 0.36 [-0.04, 0.61] (0.33 [0.18, 0.53]) / 0.31 [-0.04, 0.48] (0.96 [0.80, 0.99]) / 0.56 [0.36, 0.74] (0.96 [0.80, 0.99]) | 0.71 [0.51, 0.85] / 0.75 [0.55, 0.88] | 0.958 | 0.98259 | 2.09121 | False / False | - |`
    - As written: "Registered prediction (Amendment 83): a0's para-QA judgment closes >= .5 of the ceiling's swap d' (plain, reworded: 0.54 [0.25, 0.75], 0.56 [0.36, 0.74]) with recall hit >= .9 (0.96 [0.80, 0.99]): met"
    - As written: "Teacher gate (Amendment 82): trained claim forms ['claim.e', 'verify.e', 'check.e']; allowed {'recombination': True, 'invented': True, 'recombination+recall_first': False}"
  - **a3, early stop** (`x11b_pilot-s13.json` `stops`): 20:33:12, stage `a3-consolidate`, arm a3, step 0 (unit steps). Rule `teacher-gate` (action `end_arm`, outcome failed). Reason as logged: "consolidate a3: variant recombination+recall_first not allowed by the gate". `preliminary` empty. a3 was not trained or read; the run continued with a2.
  - **a1, a2 and a5: M0.1 rows** as written in `m01-a1.md` (20:33:12), `m01-a2.md` (20:51:47) and `m01-a5.md` (21:09:26); same columns as a0's row above:
    - `| a1 | 0.16 [-0.03, 0.35] | 0.28 [0.05, 0.54] | 0.11 [-0.36, 0.47] | 0.11 [-0.28, 0.40] | 0.01 [-0.26, 0.25] | 0.00 [0.00, 0.00] (zero width) (0.46 [0.28, 0.65]) / 0.00 [0.00, 0.00] (zero width) (0.88 [0.69, 0.96]) / 0.00 [0.00, 0.00] (zero width) (0.88 [0.69, 0.96]) | 0.67 [0.47, 0.82] / 0.58 [0.39, 0.76] | 0.875 | 0.97583 | 2.018003 | False / False | False |`
    - `| a2 | -0.02 [-0.13, 0.05] | 0.06 [-0.03, 0.20] | 0.06 [-0.36, 0.34] | 0.63 [0.46, 0.85] | 1.01 [0.98, 1.05] | 0.00 [0.00, 0.00] (zero width) (0.38 [0.21, 0.57]) / 0.00 [0.00, 0.00] (zero width) (0.96 [0.80, 0.99]) / 0.00 [0.00, 0.00] (zero width) (0.96 [0.80, 0.99]) | 0.54 [0.35, 0.72] / 0.67 [0.47, 0.82] | 0.958 | 0.99842 | 2.658144 | False / False | - |`
    - `| a5 | -0.10 [-0.21, 0.05] | 0.05 [-0.10, 0.28] | -0.06 [-0.60, 0.24] | -0.01 [-0.31, 0.23] | 0.22 [-0.02, 0.42] | 0.00 [0.00, 0.00] (zero width) (0.38 [0.21, 0.57]) / 0.00 [0.00, 0.00] (zero width) (0.83 [0.64, 0.93]) / 0.00 [0.00, 0.00] (zero width) (0.83 [0.64, 0.93]) | 0.58 [0.39, 0.76] / 0.58 [0.39, 0.76] | 0.833 | 0.95391 | 2.014297 | False / False | False |`
    - Raw: the final file `x11b.md` (21:09:28; also `x11b.json`) holds the a0, a1, a2 and a5 rows, each identical to its per-arm file; `x11b-progress.md` (21:09:26) holds the four per-arm m01 files in order.
  - **Promotion and falsifier** (`m01-<arm>.json`; T = true, F = false). Gates: swap_gap 0.3, intrusion 0.2, para 0.8, ppl 1.02, kl_first 0.1, qa_gap 0.5, recall_hit 0.9. Falsifier rule: fit 2.0, binding_hi 0.2, judgment 0.3, recall 0.6, cue "para_qa", form "trained".
    - a1: `promotion` promotes False (swap_gap_reworded F, swap_gap_plain F, intrusion F, para T, ppl T, kl_first F); `promotion_recall` promotes False (qa_gap_reworded F, qa_gap_plain F, recall_hit F, intrusion F, para T, ppl T, kl_first F); `falsifier` fires False (parts: fits_own_rows F, swap_binding_below F, judgment_below T, recalls T; values: fit_form "trained", true_minus_own 0.0074, swap_gap_hi [0.349, 0.537], judgment_cue "para_qa", judgment_recollect_swap [0.0, 0.0363], recall_hit 0.875).
    - a2: `promotion` promotes False (swap_gap_reworded F, swap_gap_plain F, intrusion F, para T, ppl T, kl_first F); `promotion_recall` promotes False (qa_gap_reworded F, qa_gap_plain F, recall_hit T, intrusion F, para T, ppl T, kl_first F); no `falsifier` key in its m01 file.
    - a5: `promotion` promotes False (swap_gap_reworded F, swap_gap_plain F, intrusion F, para T, ppl T, kl_first F); `promotion_recall` promotes False (qa_gap_reworded F, qa_gap_plain F, recall_hit F, intrusion F, para T, ppl T, kl_first F); `falsifier` fires False (parts: fits_own_rows F, swap_binding_below F, judgment_below T, recalls T; values: fit_form "trained", true_minus_own 0.0965, swap_gap_hi [0.0543, 0.2811], judgment_cue "para_qa", judgment_recollect_swap [0.0, 0.0363], recall_hit 0.8333).
  - **Predictions** as written in `m01-a1.md` (and `x11b.md`):
    - "Registered prediction (Negation Neglect): a1's own-lure acceptance does not rise above a0's. a1 - a0 yes-rate: tag -0.62 [-0.91, -0.30] (holds); trained -0.33 [-0.61, -0.05] (holds); reworded -0.46 [-0.74, -0.18] (holds); plain -0.58 [-0.86, -0.30] (holds)"
    - Amendment 83's line for a0 is unchanged from the a0 row above ("... met").
  - **Saved students:** `students/a1.pt` (20:32:14), `students/a2.pt` (20:50:54), `students/a5.pt` (21:08:36); 174,696,537 bytes each.
  - **Training:** each arm ran 288 steps (6 epochs of 48; `steps/<arm>.jsonl`, 288 records each). Verdict-term loss at the last step (epoch 5, step 288): a1 0.555412, a2 0.093324, a5 0.700036.
  - **Judgment margins, para-QA note** (recomputed by the compiler from `x11b_pilot-s13.json`, the read stages labelled a0, a1, a2 and a5, `judgment@para_qa` `rows`, 24 per arm; mean over rows of `<form>.<kind>.recollect_margin` (own) and `<form>.<kind>.recollect_base_margin` (base)):

    | arm | form | own true | own conj | own novel | base true | base conj | base novel |
    |---|---|---|---|---|---|---|---|
    | a0 | trained | 5.506 | 2.203 | -0.274 | 12.458 | 0.666 | 1.010 |
    | a0 | reworded | 5.528 | 1.612 | -1.700 | 9.455 | -3.802 | -2.863 |
    | a1 | trained | -1.028 | -1.154 | -1.114 | 11.526 | 0.808 | 1.260 |
    | a1 | reworded | -1.017 | -1.127 | -1.119 | 8.359 | -3.331 | -2.653 |
    | a2 | trained | 0.500 | 0.288 | -1.524 | 12.548 | 0.526 | 0.923 |
    | a2 | reworded | 0.514 | 0.400 | -1.361 | 9.543 | -3.921 | -3.181 |
    | a5 | trained | -0.949 | -0.984 | -0.967 | 11.264 | 0.725 | 1.223 |
    | a5 | reworded | -0.950 | -0.987 | -0.968 | 7.841 | -3.107 | -2.461 |

    - Against Amendment 87 (C74): the own-margin means match its table to its rounding; a1's sd over facts is .113 / .117 / .096 (trained form; "≈ .1"). Its base "≈ 12 / .8 / 1.0" matches the trained form only (discrepancy 43).
  - `prelim.jsonl` (42 kB) and `diagnose/` (before and after files for a1, a2 and a5) are not transcribed.
- **Status:** done (run `END 0`, campaign `rc=0`). a3 ended at its gate (`end_arm`); a4 and c4 skipped by the spec. No arm promotes on either route (as printed). The falsifier does not fire for a1 or a5; a2 has no falsifier block. The Negation Neglect line reads "holds" on all four forms; Amendment 83's a0 line reads "met". Exp 18 Amendment 88, correction 53 (C75, item 1): a1, a2 and a5's reworded and plain swap and fresh gaps, every judgment cell and the `known` read are True − False margins on students that answer Yes/No, recorded there as unmeasured, not null.
- **Artifacts:** `V3/x11b-pilot-a86/` (x11b_pilot-s13.json, x11b.md, x11b.json, m01-a0/a1/a2/a5 .md and .json, x11b-progress.md, teacher_gate.json, markers.log, prelim.jsonl, steps/a1.jsonl, steps/a2.jsonl, steps/a5.jsonl, students/a1.pt, a2.pt, a5.pt, diagnose/ (a1, a2, a5 before and after), argv.json, source/); `V3/x11b-pilot-a86.out`; `V3/chain_a86.sh`; `V3/specs/x11b_pilot_a86.toml`; `REPO/docs/plans/2026-11-06-X11b-REGISTRATION.md`.

### 136. x11c-s13, X11c kv-consol on seed 13

- **ID and time:** 136. `x11c-s13`: campaign `x11c-s13-START (Amendment 87, seed 13, unscored; frozen snapshot ~/work/Experiments-x11c-a87)` at 2026-11-06T21:12:13-06:00, written by `V3/chain_a87.sh`. Run markers (every stage END 0): `x11c_kvconsol-START` 21:12:22; claim-gate 21:12:22 to 21:13:13; floor 21:13:13 to 21:16:06; ceiling 21:16:06 to 21:17:37; kv-rows 21:17:37 to 21:18:38; s_full-exact 21:18:38; s_full-exact-write 21:18:38 to 21:18:58; s_full-exact (read) 21:18:58 to 21:19:52; require-s_full 21:19:52; match-k4 21:19:52; match-k4-write 21:19:52 to 21:34:54; match-k4 (read) 21:34:54 to 21:40:35; student-lora-lures 21:40:35; `lora-lures-consolidate-START` 21:40:35. Running at the last read (21:54; no marker after 21:40:35; python PID 2925333, started 21:12:13, elapsed 41:47).
- **Registered in:** exp 18 Amendment 87 (21:11:45; C74). Exp 18 Amendment 88 (21:41:20; C75) keeps it running as registered and has its verdict reads rescored with the pooled readout. Sheet `REPO/docs/plans/2026-11-06-X11c-REGISTRATION.md` (21:10:56; sha256 61366b21a21799c5…). Literature check `REPO/docs/reviews/2026-11-06-litcheck-X11b-X11c.md` (17:22:13; not summarized). The spec's header cites Amendment 81 and council 8.
- **Construction:**
  - Chain `V3/chain_a87.sh` (21:11:53): waits while a `chain_a86.sh` process exists (every 10 s); from `~/work/Experiments-x11c-a87` writes the START line; runs `python -m scripts.v4.workshop scripts/v4/workshop/specs/x11c_kvconsol.toml --out V3/x11c-s13` on GPU 0 (output `V3/x11c-s13.out`); stores `rc=$?`; writes `x11c-s13-END rc=$rc`.
  - Command (`argv.json`, 21:12:22): `~/work/Experiments-x11c-a87/scripts/v4/workshop/__main__.py scripts/v4/workshop/specs/x11c_kvconsol.toml --out V3/x11c-s13`; cwd `~/work/Experiments-x11c-a87`; workshop hash `af68c9ef864053b9`; spec sha256 `c24a9220967e1d6a`; 72 source files; host cachyos-5090, torch 2.13.0+cu130, CUDA 13.0, one RTX 5090.
  - The run's `source/` hashes (first 16): kv_consol.py db3a915f14542076, x11b.py ea606565a848e305, consolidate.py 0a5cd0796da360f2, readouts.py 6c52f0dc119b6720, m0.py 0b3c368ab91fa5db, runner.py 406953be1e07c2c2, x11_probe.py 58160b9e5f7b44c8, specs/x11c_kvconsol.toml c24a9220967e1d6a. The snapshot's files have the same hashes; the seven files Amendment 87 lists match it (x11_probe.py is not listed there).
    - runner.py differs from `~/work/Experiments-diag`'s, and from the X11b-a86 snapshot's, by one added line: `from . import kv_consol as _kv_consol  # noqa: E402, F401 - registers the X11c kv-consol stages`.
    - `diff -rq` of `~/work/Experiments-x11c-a87` against `~/work/Experiments-dev-kv` (excluding `__pycache__`, `.git`, `.venv`) found no difference at 21:14.
  - Design (the spec's header; the sheet is not transcribed): can many per-memory K/V slot sets be consolidated into one parametric generator (a free code per memory, product-key addressed, and a shared low-rank decoder) whose slots the frozen model's own attention reads? Pilot: seed 13 (unscored), 24 facts (12 swap pairs) of `x11_smoke.toml`'s 48-event pool, disjoint from seeds 7 and 11.
    - Teacher gate first (Amendment 86's per (form, word order) rule on the recombination lures, accept and reject ≥ .9; the first three passing pairs are the only claim pairs kv-consol, kv-consol-L19 and lora-lures train; fewer than three stop the run).
    - Arms: floor and ceiling (no note; the note in context); s_full-exact (the stage-2 teacher; descriptive); match-k4 (X2's fast store, k = 4; the control and kv-consol's stage-1 teacher and init); lora-lures (X11b a1's recipe on the gated pairs: LoRA r16 at L0-35, 5e-4, 6 epochs; read with no memory); noise-<eps> (match-k4 with calibrated noise on K and V, eps .05, .1, .2, .4, .8); kv-consol (the generator at all layers: d_code 512, rank 64, groups of 4 layers; stage 1 on attention outputs, then stage 2 end-to-end KL); kv-consol-L19 (slots at L0-19 only); kv-r16 and kv-r256 (rank sweep, stage 1 only).
    - Reads (M0.1, `kv_m01`): by-lure AUROC and 2AFC gaps closed, d′ gap, judgment by recall hit, global shift, intrusion, lure NI, kl_first, recall by cue, the noise curve and bound, fidelity, promotion, falsifier. About 2.3-2.8 h.
- **Registered predictions:** the sheet's (arms, promotion rule, falsifier and predictions; not transcribed at this pass). Amendment 87 adds, before launch, with "recollect gap" = the mean of true minus conj, the student's own recollect margins, trained form: kv-consol ≥ 1 logit; lora-lures < .3. Its reference values (a1 .12, a5 .03, a0 3.3) are entry 135's .126, .035 and 3.303.
- **Outcome so far** (smoke seed 13, unscored, descriptive; not evidence (Amendment 60's evidence standard counts only seeds 7 and 11)):
  - **Teacher gate** (stage `claim-gate`, 21:12:22 to 21:13:13; `teacher_gate.json`, 21:13:13): rule "per (form, order) pair (Amendment 86)"; thresholds accept .9, reject .9, restate .9; `need` 3; the same twelve candidates as entry 135; variants recombination → lora-lures, kv-consol, kv-consol-L19; `record_only` []; `orders` ["e"].
    - `chosen`: claim.e, verify.e, check.e. `allowed`: {recombination: True}.
    - The `pairs` block (the eight pairs claim.v to check.e, recombination lures) is identical to entry 135's gated-pair table. The file has no `recorded` or `recall_first` block.
    - Leakage over 576 rows: 0 sentence errors, 0 read errors.
  - The result JSON (`x11c_kvconsol-s13.json`, saved 21:40:35) has `status` "running" and `stops` empty.
  - The stages after the gate are entered by their markers only; their reads are not transcribed at this pass.
- **Takeover raw update (snapshot saved 2026-11-06T22:50:24-06:00; sentinel through 22:55:16).** Sources: `V3/x11c-s13/x11c_kvconsol-s13.json`, `markers.log`, `prelim.jsonl`. All numbers below are stored values; intervals were not independently bootstrapped. Verdicts remain the original True − False readout, pending the registered pooled re-read.
  - Subsequent completed stages, each END 0: lora-lures-consolidate 21:55:05; lora-lures read 21:58:50; noise .05/.1/.2/.4/.8 through 22:06:00; kv-consol-stage1 22:17:44; fidelity-s1 22:18:11; kv-consol-s1 22:18:52; kv-consol-stage2 22:34:02; kv-consol read 22:42:15; kv-consol-L19-stage1 22:49:40; fidelity-L19-s1 22:50:01; kv-consol-L19-s1 22:50:24. L19 stage 2 started at 22:50:24.
  - Read summary, 24 facts (paired-swap margin is the mean true minus swap, in logits):

    | Read | Reworded paired swap [95% interval] | Plain paired swap [95% interval] | Reworded / plain swap win | Para / infer |
    |---|---|---|---|---|
    | match-k4 | 14.5150 [10.8649, 18.2316] | 13.7369 [10.2247, 17.4076] | 1.0000 / 1.0000 | .750 / .667 |
    | kv-consol-s1 | .6656 [−.6423, 2.0094] | 1.8350 [.5374, 3.1875] | .5833 / .7500 | .000 / .000 |
    | kv-consol final | .4465 [.1095, .8748] | .2607 [.0755, .4794] | .7083 / .6667 | .667 / .542 |
    | kv-consol-L19-s1 | 9.5109 [6.8590, 12.1963] | 8.4817 [6.1264, 11.0677] | .9167 / 1.0000 | .000 / .000 |

  - Stage-1 attention relative error: kv-consol .55230 over own/all layers; L19 .42555 over own layers (0-19), .98570 over all layers. Relative K/V error respectively .18578/.13627 and .13570/.12498.
  - Full-layer final guard: ppl_ratio 3.61655 versus match-k4 1.11337; unrelated **kl_first** 4.843225 versus .237653; unrelated **kl_reply_mean** 3.738425 versus .100560. Capability 25/40 versus base 38/40 (13 lost, zero gained); unrelated intrusion 2/20; repetition 3/20.
  - The registration's perplexity limit, calculated from match-k4, is max(1.02, 1.11337+.01) = 1.12337. Its kl_first limit is max(.1, 1.25×.237653) = .29706625. Full-layer kv-consol exceeds both. This records two failed promotion checks; the final M0.1 report is not yet present in this snapshot.
  - L19 stage-2 sentinel, step 96 (epoch 1), 22:55:16: swap AUROC gap .3633 [.2189, .5740]; novel .4861 [.2767, .7564]; para 0/24, Wilson upper .138. Swap/novel use 12 clusters. The registered joint futility thresholds (<.1 swap upper, <.1 novel upper, <.25 para upper) are not all met. No stop was recorded (`stops` remains empty).
- **Status:** running at the takeover read; last saved stage L19-s1, latest sentinel L19-stage2 step 96. Earlier status lines above are historical observations, not terminal results.
- **Artifacts (so far):** `V3/x11c-s13/` (argv.json, teacher_gate.json, x11c_kvconsol-s13.json, markers.log, prelim.jsonl, diagnose/lora-lures.before.json, steps/lora-lures.jsonl, source/); `V3/x11c-s13.out`; `V3/chain_a87.sh`; `REPO/docs/plans/2026-11-06-X11c-REGISTRATION.md`.

## Reviews and registered corrections

Reviews in `REPO/docs/reviews/` are listed with file times only; their content is not summarized here.

| File | Time | Registered follow-up |
|---|---|---|
| `2026-11-05-unified-architecture.md` | 2026-11-05 14:09 | none found in the READMEs |
| `2026-11-05-evidence-review.md` | 2026-11-05 14:11 | exp 18 Amendment 24 (14:12:16), items below; fixes and replications in Amendment 25 (14:18:11) |
| `2026-11-05-uplift-test-designs.md` | 2026-11-05 14:13 | design D1, registered as the repair gates in exp 18 Amendment 27 |
| `2026-11-05-arch-integration.md`, `-arch-biology.md`, `-arch-mechanisms.md` | 2026-11-05 22:23, 22:24, 22:26 | exp 18 Amendment 38 (22:26:55) |
| `2026-11-06-council-prior-art.md` | 2026-11-06 01:33 | exp 18 Amendment 46 (01:47) |
| `2026-11-06-council-biology.md` | 2026-11-06 01:35 | exp 18 Amendment 46 (01:47) |
| `2026-11-06-council-human-memory-target.md` | 2026-11-06 01:35 | exp 18 Amendment 46 (01:47) |
| `2026-11-06-council-mathematics.md` | 2026-11-06 01:35 | exp 18 Amendment 46 (01:47) |
| `2026-11-06-council-comp-neuro.md` | 2026-11-06 01:38 | exp 18 Amendment 46 (01:47) |
| `2026-11-06-council-realtime-systems.md` | 2026-11-06 01:38 | exp 18 Amendment 46 (01:47) |
| `2026-11-06-council-methodology.md` | 2026-11-06 01:45 | exp 18 Amendment 46 (01:47) |
| `2026-11-06-litcheck-reinstatement.md` | 2026-11-06 01:57 | exp 18 Amendment 50 (~02:24) |
| `2026-11-06-litcheck-program.md` | 2026-11-06 02:07 | exp 18 Amendment 50 (~02:24) |
| `2026-11-06-council3-expert-memory.md` | 2026-11-06 02:08 | exp 18 Amendment 49 (~02:12); C8, C10 below |
| `2026-11-06-council3-mechinterp.md` | 2026-11-06 02:11 | exp 18 Amendment 49 (~02:12); C8, C9 below |
| `2026-11-06-council3-mathematics.md` | 2026-11-06 02:13 | exp 18 Amendment 49 (~02:12); C8 below |
| `2026-11-06-council3-numerics.md` | 2026-11-06 02:13 | exp 18 Amendment 49 (~02:12); C9 below |
| `2026-11-06-council3-biology.md` | 2026-11-06 02:25 | exp 18 Amendment 49 (~02:12); C8 below |
| `2026-11-06-council4-methodology.md` | 2026-11-06 03:17 | exp 18 Amendment 55 (03:18:35) and Amendment 56 (03:20:02); C11-C16 below |
| `2026-11-06-council4-assoc-theory.md` | 2026-11-06 03:18 | exp 18 Amendment 56 (03:20:02); C11, C12, C13 below |
| `2026-11-06-council4-kv-memory.md` | 2026-11-06 03:18 | exp 18 Amendment 56 (03:20:02); C11 below |
| `2026-11-06-council5-statistics.md` | 2026-11-06 04:52 | exp 18 Amendment 60 (04:53:51); C20, C22, C24, C25 below |
| `2026-11-06-council5-binding.md` | 2026-11-06 04:57 | exp 18 Amendment 61 (05:01:08); C17-C23 below; B4 added to X2 (program note below) |
| `2026-11-06-litcheck-X3-X4.md` | 2026-11-06 05:42 | exp 18 Amendment 66 (05:43:44); C31 below |
| `2026-11-06-litcheck-X5-X7.md` | 2026-11-06 08:05 | exp 18 Amendment 68 (08:05:39); C33 below |
| `2026-11-06-council6-cognitive-target.md` | 2026-11-06 14:25 | lens: cognitive psychology of human memory (the target). Exp 18 Amendments 72 (14:32:28) and 73 (14:35:13); C37-C39 below |
| `2026-11-06-council6-systems-neuro.md` | 2026-11-06 14:27 | lens: systems and computational neuroscience. Amendments 72-73; C37-C39 |
| `2026-11-06-council6-cellular-bio.md` | 2026-11-06 14:29 | lens: cellular and molecular neurobiology. Amendments 72-73; C37-C39 |
| `2026-11-06-council6-math-theory.md` | 2026-11-06 14:32 | lens: mathematics (associative memory, attention as kernel regression, KV compression). Amendments 72-73; C37-C39 |
| `2026-11-06-council6-mechinterp.md` | 2026-11-06 14:27 | lens: mechanistic interpretability. Amendments 72-73; C37-C39 |
| `2026-11-06-council6-prior-art-ml.md` | 2026-11-06 14:27 | lens: prior art for ML memory systems. Amendments 72-73; C37-C39; the prior-art item is pending a literature check (C38, item 15) |
| `2026-11-06-council6-stats-audit.md` | 2026-11-06 14:28 | lens: statistics and methodology audit. Amendments 72-73; C37-C39 |
| `2026-11-06-council6-scale-systems.md` | 2026-11-06 14:26 | lens: scale and real-time systems on one RTX 5090. Amendments 72-73; C37-C39 |
| `2026-11-06-council6-red-team.md` | 2026-11-06 14:25 | lens: red team. Amendments 72-73; C37-C39 |
| `2026-11-06-council6-cl-consolidation.md` | 2026-11-06 14:25 | lens: continual learning and consolidation. Amendments 72-73; C37-C39 |
| `2026-11-06-council6-metacognition-control.md` | 2026-11-06 14:25 | lens: metamemory and executive control of memory. Amendments 72-73; C37-C39 |
| `2026-11-06-council6-strategist.md` | 2026-11-06 14:28 | lens: research-program strategist. Amendments 72-73; C37-C39 |
| `2026-11-06-litcheck-X11-X16.md` | 2026-11-06 14:49 | named by exp 18 Amendment 73 (prior art; C38, item 15) and Amendment 74, item 4 (X14's literature check); entry 126 |
| `2026-11-06-council7-retrieval.md` | 2026-11-06 16:15 | lens: information retrieval and agent systems (retrieval with real cues). Exp 18 Amendment 79 (16:20:36); C45 below; entry 126 |
| `2026-11-06-council7-red-team.md` | 2026-11-06 16:17 | lens: red team, X14 against the PI's constraints. Amendment 79; C45 |
| `2026-11-06-council7-stats.md` | 2026-11-06 16:17 | lens: statistics and methods audit. Amendment 79; C45 |
| `2026-11-06-council7-pattern-sep.md` | 2026-11-06 16:19 | lens: pattern separation (DG/CA3/EC, sparse expansion codes, lure discrimination). Amendment 79; C45 |
| `2026-11-06-council8-recognition-psych.md` | 2026-11-06 16:59 | lens: recognition memory (familiarity, recollection, signal detection). Exp 18 Amendment 81 (17:08:16); C47-C62 below; entries 128-129 |
| `2026-11-06-council8-cls-neuro.md` | 2026-11-06 17:01 | lens: systems consolidation (computational neuroscience). Amendment 81; C47-C62 |
| `2026-11-06-council8-math-theory.md` | 2026-11-06 17:01 | lens: learning theory and identifiability. Amendment 81; C47-C62 |
| `2026-11-06-council8-prior-art-injection.md` | 2026-11-06 17:02 | lens: prior art on putting knowledge into weights (context distillation, hallucination after fine-tuning, transfer from training format to judgment format). Amendment 81; C47-C62 |
| `2026-11-06-council8-stats-redteam.md` | 2026-11-06 17:05 | lens: statistics and red team (X11's sentinel, stop rules and "yes-shift"). Amendment 81; C47-C62 |
| `2026-11-06-council8-mechinterp.md` | 2026-11-06 17:05 | lens: mechanistic interpretability (factual-recall circuits, in-context verification, what LoRA updates change). Amendment 81; C47-C62 |
| `2026-11-06-litcheck-X11b-X11c.md` | 2026-11-06 17:22 | the literature check Amendment 81 requires before X11c ("literature check first"); CAMPAIGN.md 17:22:57. No README amendment names it at the 17:45 pass |
| `2026-11-06-council9-engram-allocation.md` | 2026-11-06 21:24 | lens: engram allocation and linking (DG/CA3 separation, consolidation). Exp 18 Amendment 88 (21:41:20); C75 below; entries 134-135 |
| `2026-11-06-council9-confabulation-neuropsych.md` | 2026-11-06 21:26 | lens: confabulation and strategic monitoring. Amendment 88; C75 |
| `2026-11-06-council9-prior-art-verification-routing.md` | 2026-11-06 21:27 | lens: prior art on verification, knowledge conflict and memory routing. Amendment 88; C75 |
| `2026-11-06-council9-comparison-circuits.md` | 2026-11-06 21:27 | lens: comparison circuits (causal interventions on the claim-versus-context comparator). Amendment 88; C75 |
| `2026-11-06-council9-voi-audit.md` | 2026-11-06 21:28 | lens: value of information and audit. Amendment 88; C75 |
| `2026-11-06-council9-coding-theory.md` | 2026-11-06 21:35 | lens: coding theory and learning theory; proofs in `V3/evidence-20261106/council9/coding-theory/`. Amendment 88; C75 |
| `2026-11-06-litcheck-R0-X14c-X16a-M1.md` | 2026-11-06 21:48 | the literature check Amendment 88 names as "in progress" for R0, X14c, X16a and M1. No README amendment names it as complete at the 21:55 pass |

Times are file modification times: at 01:50 for the round-1 files, at 02:34 for the round-3 and litcheck files, at 03:35 for the round-4 files, at about 05:15 for the round-5 files (04:52:48 and 04:57:04), at about 14:25 for the X3-X4 and X5-X7 litcheck files (05:42:37 and 08:05:00), and at about 14:45 for the round-6 files (14:25:18 to 14:32:08), and at about 15:55 for the X11-X16 litcheck (14:49:19), and at about 16:40 for the round-7 files (16:15:11 to 16:19:22), and at about 17:25 for the round-8 files (16:59:48 to 17:05:08), and at about 21:50 for the round-9 files (21:24:34 to 21:35:53) and the R0-X14c-X16a-M1 litcheck (21:48:56). Amendment 88 (21:41:20) names all six round-9 files. Amendment 79 (16:20:36) names all four round-7 files, and Amendment 81 (17:08:16) all six round-8 files. The round-8 recognition-psych file carried 16:59:27 when first listed (17:05 pass). Amendment 72 (14:32:28) says eleven reviews were in when it was written; the last round-6 file time, math-theory's, is 14:32:08. Some council files carried earlier times (01:07-01:10) when first listed. Amendment times carry the README's "~" (exp 18 Amendment 51, note on times, 02:28). Amendment 50 records the program changes after round 3.

**Council round 8, convened** (CAMPAIGN.md 2026-11-06T16:48:43-06:00; exp 18 Amendment 80, diagnosis item 1): six fresh, blind advisors (cls-neuro, recognition-psych, prior-art-injection, mechinterp, math-theory, stats-redteam), brief `SCR/council8/BRIEF.md`, to diagnose X11's dose result before the registered runs. Their reviews are at `REPO/docs/reviews/2026-11-06-council8-*.md`. All six files were in by 17:05:08 (rows above). CAMPAIGN.md logs each take from 17:00:26 to 17:05:41, and "Council 8 complete (6/6)" at 17:08:51. The registered follow-up is exp 18 Amendment 81 (17:08:16; C47-C62).
- Evidence named by Amendment 81 ("scripts, Lean 4 proofs that compile with no `sorry`, and a weight-delta analysis of the saved student"): `V3/evidence-20261106/council8/` (file times 17:02:17; `mechinterp/` 17:05:41): `BRIEF.md`; `math-theory/` (`anova.py`, `Council8.lean`, `Ax.lean`, `Falsehood.lean`, `HOWTO-COMPILE.txt`); `mechinterp/` (`wdelta.py`, `wdelta.json`, `wdelta.log`); `stats/` (`boot.py`, `cond.py`, `perfact.py`, `reg.py`).
- The three `.lean` files contain no `sorry`. The compiler did not compile them (`HOWTO-COMPILE.txt`: `cd ~/lean-scratch/council4-assoc && lake env lean <file>`, Lean 4.35.0, Mathlib).

**Council round 8: the numbers each review recomputed, and the errors each lists.** Recorded at the lead's request; the rest of each review is not summarized. Smoke seed 13, unscored, descriptive; not evidence (Amendment 60's evidence standard counts only seeds 7 and 11). "Raw" is the compiler's CPU recomputation from `x11_dose-s13.json` (both doses) and `x11_smoke-s13.json` (`SCR/v_c8.py`, `SCR/v_c8b.py` and one-liners). Bootstrap intervals were not recomputed unless stated.

1. **recognition-psych** (16:59:48).
   - Numbers, 1e-4 reworded: variance between facts 4.6 and within a fact .14 (97% between); r(true, swap) .95; r with the floor .57. True − swap .13 on the 16 recalled facts and .19 on the other 8. Recognition margin written −7.9 → −1.5, near −6.2 → −1.6, unseen −7.5 → −1.6; AUROC written against unseen .54. Para replies about unseen names give a stored value .67 (floor 0, ceiling 0). lure_ni +5.5 at step 8; loss 2.29 → .45.
   - Numbers, 5e-4: recall .79, para .96, infer .875; margins true / swap / novel 3.8 / 3.8 / 1.7, yes-rates 1.00 / 1.00 / .79; paired true − swap .005 [−.14, .15], .007 on the 19 recalled facts; AUROC written against unseen .73; unseen stored value .79. The ceiling's log-linear z is 2.05 at 24 facts and 2.57 at 96.
   - Raw: every point matches (4.59; .141 as a population variance; .970; .954; .577; .125 and .188; recognition −7.85 → −1.51, −6.24 → −1.56, −7.47 → −1.56; .5434; .6667; .005 and .007; .7335; .7917; z 2.054 and 2.566).
   - Errors it lists:
     - Amendment 78 l.1979, "the liberal shift predicted for lora-nolures", against registration l.105 (a d′ gap of .4-.8 with a more liberal c);
     - Amendment 78 l.1973 and l.1986: the [0, 0] intervals; at 5e-4, d′ 0 [0, 0] and c −2.05 [−2.05, −2.05];
     - Amendment 76 l.1891: the lure-inflation stop cannot fire on 3 pairs (5e-4 sentinel points 5-11.7, highest lower bound .6; the 24-fact read 10.3 [8.1, 12.5]);
     - the brief: the 5e-4 sentinel read .125 [−.15, .95] at step 64;
     - ledger entry 129 stale (the run ended at 16:55:36).
   - Raw: README line 1979 and sheet line 105 hold the cited text; `m0.md` (5e-4) lines 12 and 21 print d′ 0.00 [0.00, 0.00] and c −2.05 [−2.05, −2.05]; the sentinel figures match entry 129 (5.08-11.67; highest lower bound .5988); step 64 matches `prelim.jsonl`. Entry 129's outcome was entered at the 17:05 pass.
2. **cls-neuro** (17:01:09).
   - Numbers, 1e-4: the claim's kind explains 93% (reworded) and 97% (plain) of the margin variance. Recognition written −1.51, near −1.56, unseen −1.56; AUROC .54. Unseen names given a stored value .67 (floor and ceiling 0); "Buffer gravel" four times. By shared name parts: 4 of 8 with both parts shared, 7 of 10 with one, 5 of 6 with none.
   - Numbers, 5e-4: para .958, infer .875; own value on 23 of 24 para reads, the partner's on 0. Margins true / swap / novel 3.8 / 3.8 / 1.7 reworded and 4.9 / 4.8 / 2.4 plain. Paired true − novel +2.1 (20 of 24 facts) reworded and +2.4 (22 of 24) plain; paired true − swap +.01 (10 of 24) and +.07 (12 of 24). Unseen intrusions .79.
   - Raw: kind η² .931 and .973; recognition −1.51, −1.56, −1.56; AUROC .5434; .6667; "Buffer gravel." 4 of the 16 replies; true − novel 2.062 and 2.427 (`win_novel` .833 and .917); true − swap .005 and .068 (`win_swap` .417 and .500). The name-part split does not match: by the compiler's parse it is 9 names with both parts shared (5 give a stored value), 10 with one (7) and 5 with none (4) (Discrepancies, item 37).
   - Errors it lists:
     - Amendment 78, README line 1979 (registration line 105);
     - `recall_all` is a trained-frame read: its cue is `CUE` = `BATTERY_ASKS[0]` (events.py 121-122), labelled "trained_cue" (readouts.py 265); ledger entry 128 and the brief read its .667 as recall;
     - the student, floor and ceiling reads are bf16; only s_full-exact sets `fp32_logits` (x11_consolidate.toml line 184); margins come in .25-logit steps, and the 1e-4 mean within-fact difference, .15, is below one step;
     - the novel read lures are of the trained lure type;
     - the "unseen" negatives are compounds of written names' parts (names.py 20-25, 88, 115); 18 of 24 share a part;
     - the d′ interval is degenerate at saturated yes-rates (5e-4: d′ 0 [0, 0], c −2.05).
   - Raw: the code lines hold the cited text; entry 128 listed it as "recall_all hit" (now labelled as the trained cue). The .25 steps hold for the floor, the ceiling and the 1e-4 student, not for the 5e-4 student (Discrepancies, item 36); the 1e-4 mean paired true − swap is .146. The training lures are values held by no event of the pool and never a read lure (consolidate.py 238-260); the read's novel lures were not compared by type. The part count: item 37. The d′ figures match `m0.md`.
3. **math-theory** (17:01:38).
   - Numbers: the student's shift from the floor per swap 2×2 block (grand, entity rms, value rms, interaction with the ceiling's in brackets, true − novel): 1e-4 reworded +6.42, 1.54, 1.65, +0.000 (+13.80), +0.64; 1e-4 plain +2.33, .91, 1.74, −0.18 (+16.92), −0.56; smoke lora-nolures reworded +5.88, 1.47, 1.65, −0.06, +0.27. Paired true − novel .375 [.17, .57]; recall_all .667, para .5. The verdict about .4% of the KL, about .003 of loss against a final KL of .169. The 1e-4 AUROC .53 [.49, .57]. .35 s per training row (measured). Proofs P1-P4 (`additive_cancel`, `invented_fit`, `additive_floor`, `interaction_bound`) in `Council8.lean`, Lean 4.35.0 with Mathlib, axioms propext, Classical.choice and Quot.sound.
   - Raw: the decomposition matches (`SCR/v_c8.py`, `SCR/v_c8b.py`: entity rms 1.541, .912, 1.470; value rms 1.645, 1.736, 1.651; true − novel .635, −.562, .271); .375 is the mean `reworded.paired_novel`; the final epoch KL is .169 (entry 128); AUROC .53 as `m0.md`. Not recomputed: the .4% share, .35 s per row, the interval [.17, .57]. Lean: no `sorry`; not compiled.
   - Errors it lists:
     - the stop statistic saturates: m0.py:238-246 (`dprime`) and :331-338 (`_dgap`) score yes as margin > 0;
     - the lure-row prediction (X11 sheet :105, :109; program :169; litcheck :76; x11_consolidate.toml :26) contradicts P1 and P2;
     - lure non-inferiority against the floor measures the entity term (the floor's swap margin −6.6 against its true margin −6.4).
   - Raw: m0.py 239 reads "yes = margin > 0, log-linear corrected", and `_dgap` (331-333) calls `dprime` on true against swap for arm and floor. Sheet 105 reads "worse than lora-lures by ≥ 1 logit on swap margin"; sheet 109 "the lure rows carry the comparator into the weights"; toml 26 "the lure rows' effect"; program 169 and litcheck 76 describe the ablation without lure rows and do not name the swap margin. The floor's reworded margins are −6.4 / −6.6 / −6.2.
4. **prior-art-injection** (17:02:02).
   - Numbers (1e-4, 5e-4): para / recall_all .50 / .67 and .96 / .79. Paired true − swap, reworded, recalled facts .12 (n 16) and .01 (n 19); ceiling ~28-34. Swap − novel, reworded +.23 and +2.06 (79% of facts); floor −.4, ceiling −2.4. Stored value for unseen names .67 and .79 (floor 0, ceiling 0). Recognition written / unseen −1.5 / −1.6 and 1.6 / 1.3 (floor −7.9 / −7.5). The verdict is about 1 of ~45 positions in 48 of 264 rows, about .4% of the KL.
   - Raw: .5 / .6667 and .958 / .7917; .125 and .007; ceiling true − swap 27.75 reworded and 34.25 plain; swap − novel .229 and 2.057, swap above novel on 19 of 24 facts (.7917); floor −.406; ceiling −2.43; .6667 and .7917; recognition 1.568 / 1.250. Rows: 216 recall rows, 24 true-claim and 24 lure-claim rows (`lora-lures-consolidate` `rows`), so 48 of 264. The ~45 positions and .4% were not recomputed.
   - Errors it lists:
     - bf16 margins: every floor, ceiling and student margin is a multiple of .25 (144/144); only s_full-exact is continuous (qwen3.py:281); the students' 6 exact zeros score "no";
     - the sentinel stop rules are inert: 3 clusters, t(2)/z ≈ 2.2; at 5e-4 the full read gives swap − floor +10.3 [8.1, 12.5], and the sentinel's lower bound never exceeded +.6; futility fired only on a degenerate [0, 0];
     - entry 128 and Amendment 78 omit the negatives read (unseen intrusion .67 against the floor's 0, and the recognition shift);
     - Amendment 78 (README ~1979), "the liberal shift predicted";
     - entry 129 still "running"; its final figures: para .958; reworded margins 3.8 / 3.8 / 1.7, yes-rates 1.00 / 1.00 / .79; d′ gap −.06 [−.39, .01]; swap − floor +10.3; perplexity ratio .983, capability change .025.
   - Raw: the .25 multiples hold for the floor, the ceiling and the 1e-4 student (144 of 144 each, 6 exact zeros in the 1e-4 student), not for the 5e-4 student (77 of 144) or lora-nolures (72 of 144) (Discrepancies, item 36); qwen3.py 281 reads "no bf16 rounding of the logits (steps of .25 near 30)". t(2, .975) / z(.975) = 4.303 / 1.960 = 2.195. The entry 129 figures match. The negatives read is now in entries 128-129.
5. **stats-redteam** (17:05:00).
   - Numbers: the floor and ceiling verdicts are byte-identical in the three runs. The sentinel facts are 0-2 and 12-14 (consolidate.py:379-383); in every floor cluster the yes-count on true claims equals that on swap claims. The sentinel statistic takes only the values {0, ±.125, ±.145, ±.23}; t-widening ×2.19; lure-inflation lower bounds −9.1 to +.6 against the full read +10.3 [8.1, 12.5].
   - Numbers, its table (24 facts, 12 clusters, t-widened bootstrap; AUROC gap = (AUC − floor) / (ceiling − floor)), reworded / plain:
     - lora-nolures (1 epoch): para 0; swap gap .00 [−.07, .07] / .01; novel gap .03 / .03; true − swap .03; swap − novel −.02;
     - 1e-4: para .50; swap gap .03 [−.09, .14] / .02; novel gap .17 [.06, .33] / −.01; true − swap .15; swap − novel +.23;
     - 5e-4: para .96; swap gap −.03 [−.16, .09] / .05 [−.04, .16]; novel gap .55 [.35, .78] / .57 [.28, .85]; true − swap .01; swap − novel +2.06 (se .43); floor swap − novel −.41.
   - Numbers, more: the ceiling's true − swap 27.7; novel AUROC .76 and .80; d′ against novel 1.28 against the ceiling's 2.70; para own value 23 of 24, partner's 0 of 24; S_full-exact matches the ceiling to .1 logit. Compression: student = b·floor + a with b .15 reworded and .22 plain (lora-nolures) and .25 (1e-4), r .58-.96; plain assay +9.1 → +2.8 (lora-nolures) and +4.2 (1e-4). Recognition unseen −7.5 → −1.6, written −7.9 → −1.5 (AUROC .54). lure_ni about +5 at step 8. `kl_first` .74 (1e-4), 2.10 (5e-4), 1.79 (lora-nolures). The sentinels' share of time .19-.29.
   - Raw: byte-identical (the floor and ceiling `verdicts` compared across the three result JSONs). In each floor sentinel cluster (reworded) the yes-counts are equal: pair 0/12 one and one, pairs 1/13 and 2/14 none. The observed sentinel values are 0, .1249 and .2299; t(2)/z 2.195; lower bounds as entry 129. Every point of the table matches (gaps .002/.012, .026/.031; .030/.018, .173/−.015; −.025/.046, .550/.568; true − swap .146 and .005; swap − novel .229 and 2.057; −.406); AUCs .764 and .795; 27.75; d′ against novel lures 1.28 and the ceiling's 2.70 (log-linear: 24 of 24 true and 19 of 24 novel claims accepted, against 24 and 6); S_full-exact's mean margins within .1 of the ceiling's (`m0.md` lines 10-11); own value 23 of 24 and partner's 0 of 24; the b and r values (.152, r .805; .223, r .960; .253, r .577; plain .263, r .696); plain assay true margins +9.12 → +2.81 and +4.21; `kl_first` .7389, 2.1021, 1.79. Not recomputed: the intervals, se .43 and the time share at the doses.
   - Errors it lists:
     - README:1975-1976, "every margin": these are means; per-kind means span −1.9 to +.5 and −1.5 to +2.8;
     - README:1979, "the liberal shift predicted": registration:105 predicted a d′ gap of .4-.8 and para ≥ .6; the smoke gave −.02, .00 and 0;
     - README:1986-1987: the ">.1" criterion is met by noise in both doses, and this estimator cannot meet the "no degenerate interval" guard;
     - brief, line 39: the 5e-4 sentinel read .125 at step 64; "lure_ni rose" lies inside intervals of ±10 logits;
     - Ledger:3660, CAMPAIGN.md:182 and :184: "every margin", "uniform liberal shift", "no discrimination"; the novel gap is .17 [.06, .33] at 1e-4;
     - `m0.md` prints zero-width intervals as precise (5e-4: d′ 0.00 [0.00, 0.00], c −2.05 [−2.05, −2.05]); the ceiling's d′ upper bound 4.23 exceeds the 4.11 attainable at n = 24 (log-linear correction, Hautus 1995);
     - registration:86: the 5e-4 student (para .96, novel gap .55) would "falsify the weights path".
   - Raw: lora-nolures's per-kind mean margins are −1.88 to +.40 reworded and −1.49 to +2.63 plain (true margins only: −1.83 to +.46 and −1.40 to +2.81). Brief line 39 reads "0 [0, 0] through step 88, and lure_ni rose 6.5 -> 7.8." Ledger line 3660 (entry 127) read "every figure in Amendment 78's smoke paragraph matches"; the phrases "every margin", "uniform liberal shift" and "no discrimination" do not occur in the ledger. CAMPAIGN.md 182 contains "uniform liberal shift" and 184 "no discrimination". `m0.md` line 10 prints the ceiling's d′ 3.13 [2.38, 4.23]; at 24 facts the log-linear bound is 2 × 2.054 = 4.108. Sheet line 86 holds the cited falsifier.
6. **mechinterp** (17:05:08).
   - Numbers, per kind (path, reason, owner, assay; reworded / plain): the floor's true margins +0.7/+0.7, −7.5/−8.7, −10.0/−3.5, −8.8/+9.1; the student's +1.8/+3.8, +0.9/−0.1, −3.4/−1.6, +0.7/+4.2; within-pair true − swap 0.00-0.29 in every kind and form; lora-nolures reworded −0.6. Unseen names given a stored value .667 (floor 0): "Buffer gravel" ×4, "Farah" ×3, "Expired blender certificate" ×3. Recognition of unseen names about −1.5, of written ones −1.25 (floor −6 to −13).
   - Numbers, weights (a saved `lora-lures.pt`, seed 13): the update norm per layer about 1.7× larger at L24-35 than at L8-15; o_proj/down_proj output subspaces align with stored-value tokens at 3.4× a random-token baseline at L24-35 and 1.0× at L0-15; top directions decode to value tokens; no layer aligns with W_U[True] − W_U[False] above the random p99. At step 8, lure_ni +5.5 to +5.6 in every LoRA arm of the smoke, CE included; pkm-smf +.04.
   - Raw: the per-kind margins match the 1e-4 student (true by kind 1.79/3.79, .92/−.08, −3.42/−1.62, .71/4.21; true − swap by kind .21/.04, .08/.12, .29/.04, .00/.00); lora-nolures's reworded mean −0.61; the reply counts match. Recognition: the compiler's mean and median for written names are −1.51 and −1.50, not −1.25; the floor's range is −13.0 to +.75 (written) and −13.5 to +1.75 (unseen). The per-layer ratio is 1.736 (root sum of squares of the module norms in `wdelta.log`, mean of L24-35 over mean of L8-15). The alignment, recomputed with the compiler's value-token set (Yes and No excluded), is 3.53× at L24-35. Step 8 (`prelim.jsonl`): lora-lures 5.52, lora-nolures 5.56, ce-lora 5.63, pkm-smf .04.
   - Errors it lists:
     - README, Amendment 78 (about lines 1975-1979), "the liberal shift predicted": a collapse in both directions (plain assay +9.1 → +2.8); X11 sheet:105;
     - swap − floor (Amendment 76) mixes prior collapse with false memory: the reworded +6.4 is +1.4/+8.8/+6.4/+9.1 by kind, and plain assay is −4.8;
     - the non-destructiveness `known` read reports p_true (x11_dose-s13.json);
     - design: all four students write the residual stream (LoRA deltas; pkm-smf's `x + gate·m`, consolidate.py:128), and the registration does not say so;
     - `LowRankAdapter.load` (adapter.py:146) cannot read save_student files (consolidate.py:539 nests the adapter).
   - Raw: swap − floor by kind, 1e-4: +1.38, +8.79, +6.42, +9.08 reworded; plain assay −4.83. `nondestructive.known` holds `p_true_base` and `p_true` for true and false facts, and `accuracy` (1e-4: 1.0, 0.0, 1.0). consolidate.py 128 reads `return x + (self.gate * m).to(x.dtype)`. adapter.py 146-151: `load` reads `s["layers"]`, `s["targets"]`, `s["rank"]` at the top level; consolidate.py 539 saves `st.state()`, which puts the adapter under "adapter" (consolidate.py 171-174).

**Council round 9, convened** (CAMPAIGN.md 21:13:52: "launched ~21:15"; exp 18 Amendment 87, C74): six fresh, blind advisors (engram-allocation, confabulation-neuropsych, coding-theory, prior-art-verification-routing, comparison-circuits, voi-audit), brief `V3/evidence-20261106/council9/BRIEF.md`, on X14b seed 17 and the X11b pilot (entries 134-135). Their reviews are at `REPO/docs/reviews/2026-11-06-council9-*.md`; all six were in by 21:35:53 (rows above). CAMPAIGN.md logs "Council 9 running (6 advisors)" at 21:17:29, "5 of 6 in" at 21:30:00 and "Council 9 complete (6/6)" at 21:37:10. The registered follow-up is exp 18 Amendment 88 (21:41:20; C75). The per-review numbers and errors (recorded for round 8 at the lead's request) are not entered.
- Files (time, bytes, sha256 first 16):

  | File | Time | Bytes | sha256 |
  |---|---|---|---|
  | `REPO/docs/reviews/2026-11-06-council9-engram-allocation.md` | 21:24:34 | 9,381 | `f19ad9c72fcb1d9d` |
  | `REPO/docs/reviews/2026-11-06-council9-confabulation-neuropsych.md` | 21:26:16 | 7,999 | `e121e3e72086598a` |
  | `REPO/docs/reviews/2026-11-06-council9-prior-art-verification-routing.md` | 21:27:28 | 8,395 | `9e08e99fc50f6637` |
  | `REPO/docs/reviews/2026-11-06-council9-comparison-circuits.md` | 21:27:39 | 12,024 | `361fec132313cb97` |
  | `REPO/docs/reviews/2026-11-06-council9-voi-audit.md` | 21:28:28 | 10,452 | `296889cfb92c6ab7` |
  | `REPO/docs/reviews/2026-11-06-council9-coding-theory.md` | 21:35:53 | 9,955 | `26b4b38a0f3d851e` |
  | `V3/evidence-20261106/council9/BRIEF.md` | 21:12:43 | 7,197 | `53ca2bc7708fea69` |
  | `.../council9/coding-theory/judgment_rows.py` | 21:17:21 | 1,237 | `8f2a54b7493c31f8` |
  | `.../council9/coding-theory/battery_spread.py` | 21:17:54 | 1,339 | `8862c8f53c54f3d6` |
  | `.../council9/coding-theory/x14b_margins.py` | 21:23:55 | 2,037 | `7c171930006bcd10` |
  | `.../council9/coding-theory/likely_binding.py` | 21:27:09 | 2,234 | `b9b0691e5a28a9aa` |
  | `.../council9/coding-theory/Council9.lean` | 21:30:29 | 11,726 | `ba2c7dc5ace98002` |
  | `.../council9/coding-theory/Falsehood9.lean` | 21:30:48 | 433 | `8361f9cfd086ac05` |
  | `.../council9/coding-theory/HOWTO-COMPILE.txt` | 21:30:52 | 840 | `8c96c173484989b5` |
  | `.../council9/coding-theory/scaling.py` | 21:31:05 | 2,212 | `2cad4f74df04bc05` |

- The evidence folder holds only the brief and `coding-theory/`. Comparison-circuits and voi-audit state that their scripts are in their session scratchpads (voi-audit: `judg.py`, `ts.py`, `tb.py`); the other three name no script location.
- **Lean**, compiled by the compiler at 21:42:34-21:42:42 as `HOWTO-COMPILE.txt` gives it (`export PATH=$HOME/.elan/bin:$PATH; cd ~/lean-scratch/council4-assoc && lake env lean <abs path>`; Lean 4.35.0, Mathlib; logs `SCR/v88/lean_c9.log`, `lean_f9.log`):
  - `Council9.lean`: exit 0, no errors; contains no `sorry`. Its `#print axioms` lines give `[propext, Classical.choice, Quot.sound]` for each of its nine theorems: `soft_floor`, `readout_blind`, `grad_zero`, `min_pair_tie`, `min_tie`, `min_defect`, `sibling_separation`, `mix_lure_gap`, `mix_lipschitz`.
  - `Falsehood9.lean`, which `HOWTO-COMPILE.txt` says "must FAIL": exit 1, three errors at line 7 (invalid field `trans`; "`simp` made no progress"; a type mismatch).
- **Python reads:** `likely_binding.py` and `x14b_margins.py` were rerun by the compiler (C75, items 14-15); `judgment_rows.py`, `battery_spread.py` and `scaling.py` were not run.

**Plans:** `REPO/docs/plans/2026-11-06-program-X1-X10.md` (first listed with file time 2026-11-06 02:28; now 17:08:51); adopted in exp 18 Amendment 48 and replanned in Amendments 50, 59-61, 66, 68, 72-73, 77-79 and 80-81. Its last section (line 195) is "Replan after the X11 doses and council round 8 (~17:08, exp 18 Amendments 80-81)". The section before it is "Replan after X14 and council round 7 (~16:20, exp 18 Amendments 77-79)". Registration sheets in the same folder: `2026-11-06-X14-registration.md` (15:15:13; entry 126) and `2026-11-06-X11-registration.md` (15:53:35; C42).

**Program note** (exp 18 Amendment 61, 05:01:08):
- B4 is added to X2: ordinal binding tags at load time. The gate selects at most k memories, and each loaded memory gets a distinct ordinal tag. It comes with a binding block (arms T0, T1, T1-same, T1-ctx, T2, T2-rand, T2-both), whose predictions, falsifiers and early stops are registered in Amendment 61.
- The binding remedy for X9 is now B0 + B4: selection by the gate and binding by ordinal tag, with B3 sleep links for overlaps that recur. Before, it was joint writing.
- B1 and B2 remain secondary arms of X2.
- Amendment 60 (04:53:51) adds an evidence standard and X2 changes before launch. Among them: a single registered primary, S_full at least .97, gates on the final estimator, and seeds 7 and 11.

**Program notes** (exp 18 Amendments 65-68):
- Amendment 65 (05:40:20): B1, B2, v\*+slots and N = 224 are deferred to a second short smoke and the follow-on run. The second smoke ran on seed 13 as entry 121.
- Amendment 66 (05:43:44): X3 and X4 are replanned.
  - X3: gates as a factorial (competition × threshold × key); oracle routing and routed text as baselines; both near-named entities written; X3-S schema arms; ZsRE 1,000.
  - Rerunning MEMOIR, WISE and GRACE on Qwen3-8B waits for the PI's decision.
  - X4: AUROC per negative class; a registered familiarity-versus-recollection prediction; a gate arm in the model's known-entity direction with random-direction controls; ECE and meta-d′; an over-refusal battery and a feeling-of-knowing cell.
- Amendment 67 (07:01:00), decision 4: the k1/k16 distill and ce arms are not run.
- Amendment 68 (08:05:39): X5, X6 and X7 are replanned. X7 runs whatever X2's verdict (C33).

**Program notes** (exp 18 Amendments 72 and 73; the plan file's section "Replan after council round 6"):
- **X2 seed 11** runs the trimmed spec once seed 7 ends with status "done" (C37). The plan gives it about 3.5 h.
- **M0, the measurement standard for every later run** (Amendment 73, decision 2):
  - the decision read is discrimination at equal slot budget: the d′ gap closed (true claims against swap lures, unpaired, both forms), with lure non-inferiority (lure acceptance ≤ floor + 1 logit, both forms). The paired margin gap becomes secondary;
  - 96 facts (48 swap pairs) per seed, on two seeds, with names less extreme than invented rare words;
  - at least 100 negatives: near names, an unwritten attribute, aliases and unseen entities;
  - t-widened cluster intervals;
  - abstention endpoints only after a licensing prompt makes the in-context ceiling abstain on unseen entities;
  - gain as a true log-weight shift;
  - seconds per write including row generation;
  - evidence kept off tmpfs.
- **The replanned program** (Amendment 73, decision 3; arms, pass and stop rules and GPU estimates are in the plan's table):

  | # | Question (plan wording, shortened) | Pass rule as planned | GPU |
  |---|---|---|---|
  | X11 | Does a memory survive in weights with the fast store off? (the falsifier, brought forward from X7) | d′ gap ≥ .5 (lower bound ≥ .3), lure acceptance ≤ floor, para ≥ .5, capability ≥ .95, perplexity ratio ≤ 1.02 | ~2.5 h |
  | X12 | Binding in stored, compressed slots at N = 2, 4 and 8 | ≥ .60 with lower bound ≥ .40 at N = 2 | ~3.5 h |
  | X13 | A write that reproduces the comparator (W4) | d′ gap ≥ .6, lure non-inferior on both forms, plain-form lure rejection ≥ .5 of the ceiling's | ~2.5 h |
  | X14 | Routing from 10³ to 10⁵ memories (replaces X3's stream until it passes) | own hit ≥ .95, false route ≤ .01, near names open the gate ≤ .10, p95 lookup ≤ 10 ms | ~2 h |
  | X15 | The metamemory interface (X4′) | report AUROC ≥ .8 for W1; abstention on unseen entities ≥ .8 with ≤ .1 over-refusal | ~1 h |
  | X16 | One once-trained encoder, with a reader post-trained once | ≤ 1 s per write; d′ ≥ .9 of the best per-memory write; binding ≥ .6 at N = 4; lure non-inferior; non-destructiveness 1.0 | 6-10 h |

  - X5, X6, X8, X9 and X10 then run on X16's module with X11's slow store. Their registrations are to be rewritten to M0.
  - GPU order after seed 11: smokes; X11 → X12 → X13 → X14 → X15; X16 once X11-X13 have set its targets. X14 may run on CPU.
- **Dropped** (Amendment 73, decision 4): the k = 1 and k = 16 arms and contiguous mode; read-time "-ord" RoPE offsets as a binding test; a primary on the reworded form only; Amendment 68's verdict without the lure condition; X3's 1,000-memory stream before the router passes; abstention endpoints before the ceiling abstains.
- **Process** (Amendment 73, decision 5): every new experiment gets a literature check, a registration amendment before launch, early-stop rules and a GPU smoke. The workshop builds in a dev copy outside tmpfs.

**Program notes** (the plan file's section "Arms revised after the X11-X16 literature check", ~14:55; not entered at the 15:55 pass):
- The check verified the seven arXiv IDs the council cited, with caveats: Cartridges at Scale (2606.04557) co-trains its distractors; 2605.28889's forgetting holds only for its sequential-distillation baselines; Text-to-LoRA maps task descriptions, and Doc-to-LoRA is X16's precedent.
- Arms:
  - X11: a LoRA with lure rows; a LoRA without them; a sparse memory layer with the published slot selection; CE on recall rows as the control.
  - X12: step 0 (localise the ID), the slot-level T1 oracle, a write with frozen distractors, the once-trained ID map; baselines CacheBlend at one 15% recompute level with a random-recompute control, and EPIC/LegoLink.
  - X13: Attention Matching's full query recipe with and without claim-shaped queries; distill-k4 with lure claims; controls distill-k4 on recall rows and copy-k4.
  - X14: orthogonalised keys only to their 1,536 limit; IVF-PQ dropped as a latency arm; the gate threshold set conformally on the maximum score.
  - X15: the gate value written into the known-entity (detection) and the abstention (refusal) directions separately, with random-direction controls.
  - X16: registered endpoints are training on lures, binding on swap lures and a familiarity head.

**Program notes** (exp 18 Amendments 76-79; the plan file's section "Replan after X14 and council round 7", ~16:20):
- **GPU order:**
  - Amendment 76 (15:53:35): X14 (running); the X11 smoke; the judge's review of the smoke (timing, the S_full check, the leakage check); X11 on seed 7, then seed 11.
  - Amendment 78 (16:19:08): the registered X11 runs held; the dose calibration on seed 13 first (entries 128-129; C44).
  - Amendment 79 (16:20:36): the dose calibration (running); the registered X11 runs if the dose shows learning; X14b once it is built and registered, filling the gap if X11 has to wait for a fix.
- **X2** closes on seed 7 (Amendment 76; entry 123). The write question moves to X13.
- **The plan's last section:**
  - X14 changes the router question: model keys separate syllabic near names (.029) and fail on compounds that share a last word with other stored names (.707). Lexical passes, as scaffolding only.
  - X14b (built next, registered before launch): conjunctive all-subword keys from the model's activations swept over layers; a two-stage propose-and-verify gate; 13 cue classes; a random calibration split; α .005; 10⁵ measured directly; two new seeds; about 25-60 min per seed.
  - X16's key head must emit a conjunctive, lure-contrastive key; its registered endpoints add recombination lures and order swaps.
  - X8 decides the router for descriptions and pronouns.
  - X12 uses oracle routing. X13 adds a wrong-memory condition (a co-loaded part-sharing memory).
  - X11 runs after its dose calibration (Amendment 78).

**Program notes** (exp 18 Amendment 80, 16:57:15):
- The registered X11 runs (seeds 7 and 11) stay held; no registered-seed data has been touched.
- Diagnosis before any registered X11 run: council round 8; workshop diagnostics in a separate copy (`~/work/Experiments-diag`), read-only on the saved dose students; the replanned program follows the council, in Amendment 81 (C46).
- A continuous sentinel and the revised futility rule are being built (C46).
- Campaign NOTE 16:57:23: "GPU idle pending the diagnostic spec."

**Program notes** (exp 18 Amendment 81, 17:08:16; plan section "Replan after the X11 doses and council round 8 (~17:08, exp 18 Amendments 80-81)", file time 17:08:51):
- X11 as registered is withdrawn, not run. Seeds 7 and 11 are untouched and reserved for confirming the revised design (C62).
- The plan section holds: a diagnosis summary; a table of X11 (withdrawn), X11-P0, X11b and X11c with arms, pass and stop rules and GPU time; M0.1; X15's additions; X16's division of labour; and the GPU order. The plan's figures match Amendment 81's (C62).
- GPU order (plan): X11-P0; X11b; X14b, interleaved once registered; X11c; the confirmations; X12 → X13 → X15 → X16.
- Campaign 17:08:51: "Amendment 81 written: X11 withdrawn as registered; X11-P0, X11b, X11c registered in outline".
- Campaign 17:15:34: `x11-phase0-START (Amendment 81, seed 13, read-only on both dose students; diag copy)`. CAMPAIGN.md 17:15:41: `chain_a81.sh`, PID 2868645, `~/work/Experiments-diag`, spec copied to `specs/x11_phase0.toml`, estimate 12-20 min; workshop fixes listed there: adapter load (nested), fp32 everywhere, continuous futility. Running at the last read (17:16); not entered. (Entry 130.)

**Program notes** (exp 18 Amendment 82, 17:31:45):
- X11b gains a teacher-quality gate, attribute-cued recall-first replies in a3, and the judgment read with both cues in every arm (C64).
- Phase 0b launched 17:31:01 and ended 17:36:46, exit 0 (entry 131). X14b is registered (C66); seed 17 started 17:37:05 behind Phase 0b (entry 132) and stopped at its fidelity gate at 17:38:17.
- Exp 18 Amendment 83 (17:37:48): X11b's judgment read takes three recollection notes (general, para, para-QA) in every arm, with a prediction for a0 (C68). "X11b runs after" X14b seed 17.

**Program notes** (exp 18 Amendments 84-85, 18:42:49 and 18:43:44):
- X11b registered and launched 18:42:49 (entry 133); it stopped at its teacher gate at 18:45:51, with 0 of 6 claim forms passing.
- X14b seed 17 (entry 132) failed at its fidelity gate; the check was revised (C72) and seed 17 relaunched at 18:45:59 by `chain_a85.sh` (entry 134), with seed 19 to follow in the same chain.
- From `chain_a84.sh` on, chains store the exit code before writing the END marker (C70).
- Campaign 18:45:32 (workshop): Amendment 84's recall-to-reject route is built as `x11b.promotion_recall`, to be applied post hoc with `x11b.retable_dir` (CPU).
- GPU order (Amendment 82): Phase 0b (~10 min), then X14b on seed 17 (50-85 min, peak 18-24 GB), then X11b once built; X14b on seed 19 follows, or interleaves.
- The plan file is unchanged since 17:08:51.

**Program notes** (exp 18 Amendment 88, 21:41:20; C75, item 18):
- GPU order: X11c finishes as registered (entry 136, running); R0 (read only, ~60 GPU-min); X16a (~35 GPU-min) and X14c on seed 19 (~90 GPU-min), whichever is built and registered first; M1; X11d only if X16a shows the residual intrusion comes from the LoRA; later X8, X15 (folded into X16a), X12 and X16.
- Withdrawn: the X11b seed 7 and 11 confirmations; X14b seed 19 as a separate registered run; every objective that trains a verdict token. Demoted: X13.
- Each new stage gets a literature check and a registration sheet before launch. Campaign 21:41:30: the literature check and Workshop K (the X14c build) launched about 21:38.
- The plan file is unchanged since 17:08:51.

**Exp 18 Amendment 24**, from the evidence review. Each item was checked by the README author against code or raw files.

1. The paraphrase read leaked into every rich write: `probe_value.py:79` trained the paraphrase question.
   - Para is inflated in entries 72, 73 (rich cells), 74, 75, 76, 77-80, 81 and 82; infer is the held-out read there.
   - Distil, judge and combined arms train no paraphrase question about the fact itself.
2. The judgment reads carry surface cues:
   - Owner false statements carry a lower-case name.
   - Reworded reason items got wrong values of the form x_suite.
   - Reworded d by kind (n = 6): reason .83, owner .67, path .33, assay 0. Without the cued kinds d is about .33, not .458.
   - The references -.042 and .708 are not saved.

   Fixed in Amendment 25; clean reads are in entries 90-92.
3. Omissions now recorded:
   - Gists failed the bar on all three repos (entry 59).
   - A most-frequent-directory prior matches the weights-only adapter's same-directory credit (entries 55-56).
   - At 1e-4, sequential writes kept unrelated 10/10 (entry 76).
   - The exp 17 Amendment 22 card arm used the old `> cmd` rendering.
   - Relevant memory has lower read recall than no memory on three of four repos (entry 58).
4. The summed-write test is confounded: B summed unscaled with lora_A shared (entries 77-80).
5. No probe claim has an independent replication; entry 87 reproduced entry 85 exactly.

**Other corrections registered in the period**, original and corrected values both kept in the entries:

- SB1 Gate 3 process deviation (entry 1).
- SB3 S2 THINK-CARRIES corrected to NOT-CARRIED (entry 13).
- SB3 n0 replaced by n1 (entries 11, 16).
- Exp 17:
  - Amendment 10, overflow guard (entry 27).
  - Amendment 11, `ex` arms and P3 own rows carried reasoning (entries 27, 28).
  - Amendment 16, math grader for no-think rollouts (entry 41).
  - Amendment 22, `> cmd` copying (entry 40).
- Exp 18:
  - Amendment 1 (M1), base + retrieval on Private Ops understated (entries 21, 25, 30-32, 37, 38, 40).
  - Amendment 6, M4 wording (entry 51).
  - Amendment 8, probe-value first launch void (entry 61).
  - Amendment 17, bank key badly scaled (entry 81).
  - Amendment 26, combined-store faults (entries 88, 89).
  - Amendments 29-30, repair gates crash and invalid run (entries 93, 94).
  - Amendment 34, two-teacher contrast void (entry 97).
  - Amendment 43, leverage void (entry 107).
- CAMPAIGN.md 2026-11-04T11:24:06 corrects a CPU-only offline dose read from 11:20:04. With memory, families with 3-7 wins gave ".25-1.0, not .625-1.0". The offline reads are analyses of saved transcripts by scratchpad scripts and are not entered as experiments.

**Corrections from the 2026-11-06 council.** C1-C7 come from the `2026-11-06-council-*` reviews (exp 18 Amendment 46). C8-C10 come from council round 3 (`2026-11-06-council3-*`, exp 18 Amendment 49). C11-C16 come from council round 4 (`2026-11-06-council4-*`, exp 18 Amendments 55 and 56) and concern Amendment 53. C17-C25 come from council round 5 (`2026-11-06-council5-*`, exp 18 Amendments 60 and 61) and concern Amendments 58 and 59 (entry 115). C26-C36 are exp 18 Amendments 62-71: registered corrections and decisions from the workshop, the ledger audit, the litchecks and the lead, not council reviews. C37 is Amendment 72. C38 and C39 come from council round 6 (`2026-11-06-council6-*`, exp 18 Amendment 73): the errors it lists and the judge's decisions. C40 and C41 are Amendments 74 and 75. C42-C44 are Amendments 76-78. C45 comes from council round 7 (`2026-11-06-council7-*`, exp 18 Amendment 79). C46 is Amendment 80: the dose result and five corrections drawn from this ledger's discrepancies. C47-C62 are Amendment 81, from council round 8 (`2026-11-06-council8-*`): C47-C60 are its fourteen corrections, C61 its descriptive statements and the checkable facts of its diagnosis, and C62 its decisions, X11-P0, X11b, X11c, M0.1 and the replanned program. C63-C67 are Amendment 82: the Phase 0 results and the judge's reading (C63), the additions to X11b (C64), Phase 0b (C65), X14b's registration and the admissibility reading (C66), and corrections 36-38 (C67). C68 is Amendment 83: the Phase 0b result and the X11b judgment read. C69-C71 are Amendment 84: X11b's registration and the lead's choices (C69), the X14b seed-17 abort and the chain END-marker bug (C70), and corrections 39-41 (C71). C72 is Amendment 85, the revised X14b fidelity check. C73 is Amendment 86, the per-word-order teacher gate and the X11b relaunch. C74 is Amendment 87: the X14b seed-17 and X11b results, the X11c registration and council 9. C75 is Amendment 88, from council round 9 (`2026-11-06-council9-*`): corrections 42-56, the diagnosis and the replanned program. Each item below was checked by the compiler against code and raw files. Recomputations were CPU-only, using `make_events(60, 7)`, the saved JSON files, `tasks.jsonl` and the tokenizer. No git command was run.

**C1. Lure values overlap the trained wrong values** (entries 97-106).
- **What the entries say:**
  - The novel lure is a value "never stored" (entry 102, from Amendment 38).
  - The read lures "(offset 4, offset 12, never-stored values) are never trained" (entry 105, quoting Amendment 41).
- **Code:**
  - Lures (`probe_recollect.py:38`, count 40):
    - novel = `events[40 + i % 20]`
    - conjunction = `events[(i + 4) % 40]`
  - The trained wrong values of fact i are `events[(i + s) % 60]` for s = 8, 16, 20 (`probe_plastic.py:354`, `:361`), with `events = make_events(60, 7)` (`probe_plastic.py:564`).
  - They enter training as "Is it accurate that …" (`probe_plastic.py:365`) and "True or false, in one word: …" statements, in three places:
    - the fast-bank rows (`teach_rows`, `probe_plastic.py:60-62`)
    - the sleep rows (`probe_plastic.py:478-481`)
    - the pairwise loss (`probe_plastic.py:496-500`)
- **Counts** (60 distinct gold values):

  | Lure | Value is a trained wrong for some written fact | Equals the fact's own trained wrong | Trained-form lure prompt verbatim a trained prompt |
  |---|---|---|---|
  | novel | 40 of 40 facts (all 20 distinct values) | 20 of 40 (facts 20-39, offset 20) | 20 of 40 (facts 20-39) |
  | conjunction | 32 of 40 (all but facts 0-3 and 36-39) | 0 of 40 | 0 of 40 |

  - The reworded form gives 0 verbatim matches for either lure.
  - The trained-form true statement (`e["true"]`) is a trained prompt for all 40 facts.
  - Offset-12 values (the standard reworded false, `probe_plastic.py:385`) span event indices 12-51. The trained wrong values span indices 8-59, so all 40 are a trained wrong value for some other fact; none is the fact's own.
- **Status:** confirmed.

**C2. Keys are built from prompts that contain other facts' values** (entries 107-109).
- **Code:**
  - `battery()` (`probe_plastic.py:358-371`) includes "Is it accurate that <statement>" with the three offset values (`:365`).
  - Key subspaces are built from `battery()` prompts in `probe_leverage.py:109` (`build`) and `probe_store.py:81` (`keys_for`).
  - E1's training rows use the same asks (`probe_store.py:71-73`).
- **Raw** (`V3/combined-s7/leverage-s7.json`, `whitened.scores.stored`, as (score, top memory, wanted)): 2 of 160 stored queries go to the wrong memory.
  - Query 147 (fact 36, reworded statement) went to memory 20 (= 36 − 16), score .379. Memory 20's battery holds fact 36's value at offset 16.
  - Query 159 (fact 39, reworded statement) went to memory 19 (= 39 − 20), score .274. Memory 19's battery holds fact 39's value at offset 20.
- **Status:** confirmed.

**C3. E1 trains on the read templates** (entry 109).
- **Code:**
  - `probe_store.py:74` adds two asks per fact, `PARA[k].format(a=entity)`, for the first two kinds other than the fact's own (kind order path, reason, owner, assay).
  - `PARA` (`probe_leverage.py:31-32`) is string-identical to the `para` templates in `probe_value.py:53, 58, 63, 68`.
  - Those templates are read by:
    - the para read (`probe_value.py:197`)
    - E1's false-memory read on unseen events 40-59 (`probe_store.py:132`)
  - Targets are the in-context teacher's replies (`probe_store.py:75`); they are not saved.
- **Coverage:**
  - path facts train the reason and owner templates
  - reason facts train path and owner
  - owner facts train path and reason
  - assay facts train path and reason

  So the path and reason templates are trained on 30 written entities each, owner on 20, and assay on none. Of the 20 false-memory questions (5 per kind), 15 use a template that is trained as an other-attribute row; the 5 assay questions do not.
- **Status:** confirmed.

**C4. Leverage background composition and raw-rival scores** (entries 107, 108).
- **Code:**
  - Background texts:
    - up to 400 markdown chunks: the first 2,400 characters of `~/Source/**/*.md` over 4,000 bytes, Experiments excluded (`probe_leverage.py:67-77`)
    - for seeds 1001-1010, 60 events × 9 prompts (6 battery prompts + para + infer + use; `:78-80`) = 5,400 texts
  - Printed: 5,800 texts and 428,463 tokens. So 5,400 of the 5,800 texts are other-seed templates.
  - Whitening keeps the top 1,024 eigenpairs of the 12,288-dimensional down_proj input; the other 11,264 directions share one isotropic scale (`:28`, `:88-90`).
- **Tokens** (recomputed with the tokenizer; no candidate markdown file was modified after 00:20): markdown chunks 203,828 tokens, so templates 224,635 by difference (52.4%).
- **Raw-rival medians** (`leverage-s7.json`, `raw.median`):
  - stored and unseen: both 0.5402857512235641
  - near and other attribute: both 0.6761602759361267
  - unrelated: 0.722787487010161
- **Repeated raw scores:**
  - 0.540285751224 occurs 14 times among stored scores and 20 times among unseen.
  - 0.676160275936 occurs 9 (stored), 5 (unseen), 9 (near) and 8 (other attribute) times.
  - Whitened scores are distinct within each set (160, 60, 39 of 40, 40 and 16 distinct values).
- **Status:** composition and whitening rank confirmed. "Medians identical across query sets": confirmed for two pairs of sets, not for all five.

**C5. Readout definition** (entries 102-104, 106).
- **Code** (`probe_recollect.py:107-109`):
  - "true" is the fraction of facts whose true statement got a reply starting "true".
  - "reject" is the fraction whose lure got a reply not starting "true".
  - d = true + reject − 1, which is the hit rate minus the false-alarm rate. There is no z-transform, so it is not d′.
- The standard reads differ (`probe_value.py:203-206`): "false" counts only replies starting "false", and d = true + false − 1.
- margin (`:111`) is the fraction of facts whose true statement has a higher true-minus-false logit than its lure. likely (`:79`, `:111`) is the fraction whose true sentence has a higher log-probability than the lure, as the reply to "What do you know about X?".
- **Status:** confirmed.

**C6. Amendment 25 "combined use within .10 of the first run" was never scored** (entries 88, 90). Scored here from the raw files, key `<arm>.use`, `V3/combined/bank-mid_0.003_60_teach_0.1.json` against `V3/combined-s7/bank-mid_0.003_60_teach_0.1.json`:

  | Arm | First run | Seed 7 | Within .10 |
  |---|---|---|---|
  | oracle | .45 | .575 | not met (+.125) |
  | key-top1 | .20 | .575 | not met (+.375) |
  | word-top1 | .325 | .375 | met (+.05) |
  | key (with threshold) | 0 | 0 | met |
  | key-text | 0 | 0 | met |

  - Not in the READMEs:
    - The first run's thresholded key arm: para .15, infer 0, use 0. Its key-text arm: .525, 0, 0.
    - Seed 7 key-text: .45, .20, 0.
  - **Status:** confirmed (the prediction names no arm).

**C7. Recall breakdown** (entries 103, 104, 106).
- `recollect-s7-para.json`, slow cell: 29/40 (.725).

  | Kind | Hits |
  |---|---|
  | path | 8/10 |
  | reason | 1/10 |
  | owner | 10/10 |
  | assay | 10/10 |

  - Reason facts 1, 5, 9, 13, 17, 25, 29, 33 and 37 each replied exactly "Expired certificate.", with no value. Reason fact 21 replied "Expired wakoke certificate." (a hit).
  - Path misses: fact 20 "Inugu_suite"; fact 36 "Inunuz_suite."
- Other files:
  - `recollect-s7-base-judge.json`, slow: the same 29/40 and the same counts by kind.
  - `recollect-s7-pairwise.json`: 29/40, with path 10/10, reason 1/10, owner 8/10, assay 10/10.
  - `recollect-s7.json` (general cue): slow 10/40 (owner 10/10, others 0); bank 13/40 (path 1, reason 0, owner 10, assay 2).
- **Claims checked:**
  - "Every reason fact recalls 'Expired certificate.' without the name": not confirmed as stated; it holds for 9 of 10 reason facts.
  - "Produced values are never another fact's value": confirmed. In every recollect file, 0 of 40 replies per cell contain any of the 59 other gold values (word boundary, case-insensitive).

**C8. E1 trained-read hits, write losses and reply format** (entry 109).
- **What exp 18 Amendment 47 says:**
  - Title: "the store's writes do not learn".
  - Training: "Later writes ended at .15-1.0."
  - Interpretation 2: "early memories fade as later writes adjust the sum (arm one .12 at 0-7 against .50 at 32-39)".
- **Amendment 49 corrections:**
  - Item 1 withdraws the title reading: 16/40 (owner 9/10), solo 2/40.
  - Item 2 withdraws "early memories fade": the same .12 on the same item in both arms; final loss by quarter .89 to .29.
- **Raw** (`V3/combined-s7/store-s7.json`):
  - `<arm>.rows[i].trained.hit` is the gold matched case-insensitively in a reply with no repeated fragment (`probe_value.py:190-200`).
  - The trained question is `write[0]` (`probe_value.py:197`).

  | Kind | one (all 40 active) | solo |
  |---|---|---|
  | path | 1/10 (item 32) | 0/10 |
  | reason | 2/10 (21, 37) | 0/10 |
  | owner | 9/10 (all but item 6) | 2/10 (2, 22) |
  | assay | 4/10 (15, 19, 27, 31) | 0/10 |
  | total | 16/40 | 2/40 |

  - Hits by block of 8 writes: one 1, 3, 4, 4, 4; solo 1, 0, 1, 0, 0. By block of 10: one .1, .5, .4, .6; solo .1, 0, .1, 0.
  - Memories 0-7 score .125 in both arms, from the same single item, 2 (reply "Tasiso." in both).
  - `noise` is false on all 80 trained replies. No trained reply contains another written fact's gold value.
- **Final write loss** (`one.train`: 40 pairs of loss and steps; `solo` has no `train` key):
  - Every write ran 60 steps. The minimum is .1519, and none is below .05. Mean .5255; write 0 2.1797.
  - Writes 1-39 range .1519-1.2252. Three are above 1.0: write 4 (1.0625), write 7 (1.2252) and write 20 (1.0152).
  - By block of 8 writes: .983, .592, .451, .317, .284. By block of 10: .892, .502, .423, .285.
  - Pearson r of final loss with write index: −.628 over all 40 writes, −.641 without write 0.
- **Reply format of the trained read.** The review gives no rule. The rule applied here, per kind:
  - path: begins "In the" and names a folder, directory or suite;
  - reason: contains "certificate";
  - owner: one capitalised word;
  - assay: begins "Buffer".

  | Rule | one | solo |
  |---|---|---|
  | as above | 38/40 (misses: item 0 "In the Fiveho test chamber.", item 16 "In the holo-case.") | 8/40 (path 2, reason 1, owner 3, assay 2) |
  | assay counted on any reply containing "buffer" | 38/40 | 16/40 (writes 0-19: 10/20; 20-39: 6/20) |

  - Arm one's 10 reason replies all contain "certificate", and its 10 assay replies all begin "Buffer". Solo's assay replies are "Tris buffer." or "Tris buffer failed." for items 11-39, and "Buffer Bapak." and "Buffer X failed." for items 3 and 7.
- **Status:**
  - Confirmed: 16/40 (owner 9/10); solo 2/40; memories 0-7 at .125 in both arms on the same item; hits 1, 3, 4, 4, 4; block losses .98, .59, .45, .32, .28; r = −.63; later losses .15-1.23 (Amendment 47's ".15-1.0" is exceeded by writes 4, 7 and 20); arm one format 38/40.
  - Not reproduced: solo format 17/40 (11/20 and 6/20, `2026-11-06-council3-biology.md`). The rules above give 8/40 or 16/40, and the review states no rule.

**C9. The logged write loss** (entry 109).
- **Code** (`probe_store.py:96-114`):
  - At each step, the loss of each training row is divided by the number of rows. Rows are the fact's rows plus KEEP (`:158-159`). The loss is backpropagated and summed into `total` (`:103-110`).
  - `opt.step()` follows (`:111`). The loop then breaks if `total < STOP` (`:112-113`).
  - `train` returns `total` from the last step run. That is the loss computed before that step's update.
  - The log keeps only `(round(loss, 4), steps)` per write (`:174`). No loss before the first update (step 0) and no per-step curve is recorded. B_i are not saved (entry 109, construction).
- **Raw:** `one.train` holds 40 such pairs, every one with 60 steps.
- **Status:** confirmed.

**C10. Long-haul supersession links and task-text redaction** (entries 55, 56, 58, 59, 60).
- **What the code's docstring says** (`scripts/v4/longhaul/memory.py:4`): "A failed path plus a newly verified one becomes a link, was X, now Y".
- **Code:**
  - `link_failed` (`memory.py:103-118`) uses no git. For each failed recalled path it takes the verified paths of the current commit. It picks the first, in sorted order, with the same basename, or else the closest string (`difflib.get_close_matches`, cutoff `LINK_SIMILARITY = .6`, `:23`). It then calls `supersede`.
  - The verified paths are the commit's gold source paths, mapped through `renamed_now`, plus its added source paths, kept if present after the commit (`agent_loop.py:339-347`).
  - `supersede` overwrites (`memory.py:98-101`), so the saved `links` keep only the last link per old path.
  - A link is rendered as "was X, now Y, as of commit t" under `<cmd>read Y</cmd>` (`memory.py:186-189`). That happens only if the resolved path exists in the task's snapshot (`:126-137`).
  - Git renames are `renamed_now` in `tasks.jsonl`: the commit's status-R changes (`tasks.py:320-321`).
- **Raw** (`V3/longhaul/<repo>/arms/<arm>.memory.json`, key `links`, against the union of `renamed_now` over all tasks).
  - "Agrees" means the link target equals the git rename target of the old path, directly or through a chain of git renames; chains changed no count.
  - "Reached" counts the tasks for which some trace listed in `shown_log` holds a link's old path, where the link was made before the task (t < task index) and git renames that old path to a different target. Whether the rendered line appeared also depends on the snapshot check, which was not reproduced because it needs git.

  | Repo, arm | Links | Old path has a git rename | Link agrees with git | Tasks reached by a git-contradicted link (any link) |
  |---|---|---|---|---|
  | python-sdk U1 | 42 | 32 | 3 | 270 of 405 (277) |
  | python-sdk U2 | 34 | 28 | 6 | 105 (149) |
  | python-sdk U3 | 37 | 28 | 7 | 168 (190) |
  | python-sdk B6 | 28 | 20 | 2 | 155 (156) |
  | poetry U1, U2, U3, B6 | 5, 4, 5, 4 | 1 each | 0 each | 5, 1, 1, 1 of 500 (186, 38, 84, 45) |
  | django U2, U3, B6 | 1, 1, 0 | 0 | 0 | 0 (3, 4, 0) |
  | litestar U2 | 23 | 12 | 0 | 14 of 500 (28) |
  | litestar B6 | 16 | 9 | 1 | 15 (32) |

  - Renamed pairs in `tasks.jsonl`: python-sdk 81 in 13 commits, poetry 199 in 22, django 1 in 1, litestar 951 in 60.
  - G0 and G1 (entry 59) keep no trace store (`agent_loop.py:98-99`, `:378`).
- **Redaction to `[name]`** (`tasks.py:153-165`, `:187`).
  - The redacted words are the stems and the non-generic directory names of every changed path, plus identifier-like tree stems (`:188-190`).
  - The "gold source stem" and "any changed-file stem" columns were recomputed from `raw_message`. Before that, the recomputation of the stored `gold_name` counter itself was checked, and it agreed on 405/405, 1,481/1,485, 1,612/1,612 and 1,067/1,067 eligible tasks.

  | Repo | Task set | `[name]` in text | `gold_name` > 0 | Gold source stem redacted | Any changed-file stem redacted |
  |---|---|---|---|---|---|
  | python-sdk | 405 eligible (= arm set) | .430 | .415 | .178 | .235 |
  | poetry | 1,485 eligible | .510 | .510 | .335 | .387 |
  | poetry | 500 arm tasks | .524 | .524 | .300 | .374 |
  | django | 1,612 eligible | .396 | .390 | .179 | .187 |
  | django | 500 arm tasks | .412 | .402 | .186 | .194 |
  | litestar | 1,067 eligible | .549 | .544 | .304 | .324 |
  | litestar | 500 arm tasks | .582 | .576 | .298 | .306 |

- **Status:**
  - Confirmed: links agreeing with git 3, 6 and 7 of 32, 28 and 28 renamed old paths (python-sdk U1, U2, U3); litestar U2 0 of 12; 270 of 405 python-sdk U1 tasks reached (105 in U2, 168 in U3), under the definition above; poetry and django at 5 links or fewer per arm.
  - Partly confirmed: "40-55% of tasks had a gold-file stem redacted to `[name]`" (Amendment 49 item 6). `[name]` is in 39.6-54.9% of eligible task texts (41.2-58.2% of arm task sets). That count includes redacted directory names. Gold-file stems alone are redacted in 17.8-38.7%.

**C11. The X1 primary mixes ceilings** (entry 111).
- **What Amendment 53 says:**
  - The primary table: KV L0-19 .746 [.677], L8-35 .377, entity + value .148, value .098.
  - "Neither falsifier fired."
- **Amendment 55 item 2 and Amendment 56:**
  - One-note conditions are capped at .741 against the two-note ceiling.
  - Against the one-note ceiling, L0-19 is 1.007 [.993] and 1.014, with margins 27.56 and 26.27 against 27.38 and 25.90.
  - L8-35 is .51 and .53, entity + value .20, value alone .13.
  - `recovered: false` is an artefact.
- **Spec:** `primary = ["verdicts:reworded.paired_swap@ceiling2", "verdicts:reworded.paired_novel"]`. Swap lures are scored against `ceiling2` (both notes), novel lures against `ceiling` (one note). Every X1 condition has at most one note in view.
- **Raw** (`x1_reinstatement-s7.json`, per-fact `reworded.paired_swap` and `reworded.paired_novel`; recomputed with the same ratio-of-means bootstrap, seed 7):
  - Means: floor swap .031, novel −1.240; one-note ceiling 27.375 and 25.896; two-note ceiling swap 36.938.
  - The one-note ceiling against ceiling2 is (27.375 − .031)/(36.938 − .031) = .741 [.671, .814]. In every row, swap@ceiling2 equals .741 × swap@one-note.
  - Against the one-note ceiling:
    - L0-19: 1.0069 [.9931] and 1.0138 [.9970]; margins 27.5625 and 26.2708;
    - L0-27: .984 [.980] and .985 [.981];
    - L8-35: .509 [.417] and .531 [.448];
    - entity + value: .200 [.160] and .217 [.175];
    - value: .133 [.091] and .146 [.102].
  - These equal the run's stored `gaps["verdicts:reworded.paired_swap"]` and `gaps["verdicts:reworded.paired_novel"]`.
  - In the one-note ceiling, the reworded swap and novel margins are −5.60 and −4.13; the swap partner's value is not in context.
  - decision.json has `recovered` empty for every site. Against the one-note ceiling, L0-19's and L0-27's lower bounds are .993 and .980.
- **Status:** confirmed.

**C12. The arm (d) attention mask** (entry 111).
- **What Amendment 53 says:** (d) puts "KV at entity tokens only", "value tokens only", "entity + value" and "all tokens but the value". Interpretation 3: "The value token's KV is necessary for verification but not sufficient".
- **Amendment 55 item 1:**
  - The mask hides the note tokens from the tokens (d) keeps.
  - kv_value's .098 is lexical presence.
  - kv_all_but_value's 0 was guaranteed.
  - Interpretation 3 is withdrawn.
- **Amendment 56:** all_but_value hides an 11-logit shift toward "True" inside a zero paired margin.
- **Code** (current `reinstate.py`, modified 03:22:22; workshop hash at the run `f382a5deee2535d0`, now `c691680e90bf0e01`):
  - `:629`: `allowed = (qpos >= kpos) & ~(hidden[k] & ~hidden[q])`. A query that is not hidden cannot attend to a hidden key. A hidden query can attend to every earlier key.
  - `:728-746`: the hidden set is the note's token positions minus the entity span, the value span or both (keep entity, value, entity_value). For all_but_value it is the value span only. Hiding applies at every layer.
  - Hence, for each keep:
    - kept note tokens (non-hidden queries) attend only to non-hidden earlier tokens, not to the rest of the note;
    - in all_but_value, every token after the value is non-hidden and cannot attend to the value;
    - question tokens see only the kept tokens of the note.
- **Raw** (all_but_value against the floor):
  - reworded true 6.80, swap 6.43, novel 7.52, against −4.27, −4.30 and −3.03; paired margins .375 and −.719;
  - plain −7.95, −8.89, −7.96, against −.79, −.72, −.32.
- **Status:**
  - The mask logic is confirmed in the current file. The council's line numbers (`:615`, `:701-711`) match an earlier text. Whether the run-time text was the same was not established, because that needs git.
  - The 11-logit shift is confirmed: 10.6-11.1 on the true, swap and novel margins.

**C13. The depth-dissociation falsifier on like-for-like numbers** (entry 111).
- **What Amendment 53 says:**
  - "Neither falsifier fired. No band reaches a bound of .5 on both recall and verification, apart from all layers."
  - Prediction 3 was scored met with L16-35.
- **Amendment 55 item 3:** against the like-for-like ceiling, L8-35 gives verification .51 and .53 with para .95, so the falsifier fires on point estimates. Interpretation 2 is withdrawn.
- **Amendment 56:** prediction 3 registered L18-35, which was never run; L16-35 was scored in its place.
- **Registered text** (Amendment 51): "The dissociation is falsified if one band reaches at least .5 on both recall and verification." It does not name point estimate or bound. The verification falsifier names "a lower bound of .5".
- **Raw:**
  - L8-35 like-for-like verification: .509 [.417] (swap) and .531 [.448] (novel).
  - L8-35 para: raw .833 (ceiling .875), gap closed .952 [.850].
  - As run, the L8-35 primary is .377 [.299].
- **Spec:** `kv_subsets` holds no L18-35, in the file and in the run's stored spec. L16-35 is the nearest suffix.
- **Status:** confirmed. Against the one-note ceiling, both reads are at least .5 on point estimates. On lower bounds, verification is not (.417, .448).

**C14. "No residual route" narrowed to the entity and the non-final question tokens** (entry 111).
- **What Amendment 53 says:** "A question's own positions never hold the note's content in a usable form, at any layer".
- **Amendment 55 item 4:**
  - The final 3 positions were never patched.
  - The patch changed replies in 22-23 of 24 facts at L4 and L16.
- **Spec and code:**
  - `drop_last = 3` for transplant, transplant_last and question, in the spec and in every condition record of the run.
  - Selection (current `reinstate.py:344`): `sel = [j for j in sel if j < entry.k - self.drop_last]`.
  - Which 3 tokens these are was not checked against the tokenizer.
- **Raw** (`recall_all` replies against the floor's):
  - The question patch changes replies in 22, 22, 22, 23, 21, 11, 14 and 10 of 24 facts at L4, L8, …, L32. Recall hit is 0 at every layer.
  - The entity transplant changes them in 19 (L4), 20 (L16) and 5 (L32) of 24.
- **Status:** confirmed. No condition patched the final 3 positions. The question patch changed replies in 22 (L4), 23 (L16) and 10 (L32) of 24 facts.

**C15. Amendment 53's "Para" column is gap closed** (entry 111).
- **What Amendment 53 says:**
  - Table column "Para": L8-35 .95, L16-35 .43, value .05.
  - Prediction 3: "para .43".
- **Amendment 56:** the column was gap closed; raw para at L8-35 is .833, against the ceiling's .875.
- **Raw:**
  - `gaps["standard:para"]`: .952, .429, .048.
  - Raw `standard.means.para`: .833, .375, .042.
  - Ceiling para .875; floor 0.
- **Status:** confirmed. Prediction 3's para threshold (.35) is met on both values (.429 gap closed, .375 raw).

**C16. Condition count, step 36 and other bookkeeping** (entry 111).
- **What Amendment 53 says:** "44 conditions were read, not the 58 the workshop estimated." "Ceiling margins over the floor: two-note swap 36.9 logits, novel 25.9 logits."
- **Amendment 55 item 5:**
  - 43 conditions; the step-36 row is kv_layers L24-35.
  - No facts excluded; the ceiling gaps are 26-37 logits.
  - The bootstrap should resample by swap pair.
  - The hidden-state gap closed does not track behaviour.
- **Raw:**
  - Conditions: 43 rows in decision.json `table`, 43 condition stages in the result JSON, and steps 1-43 in `prelim.jsonl` (8 + 8 + 8 + 15 + 4). `prelim.jsonl` has 44 lines; the extra line is a `prelim-flag` row at step 38.
  - Step 36 is `x1-kv_layers-L24-35` (02:57:35).
  - "58" is not reproducible from the spec.
  - Excluded facts: 0 for every metric (`gaps[*].excluded`).
    - The ceiling means are 36.94 (swap, two-note) and 25.90 (novel, one-note).
    - Over the floor, these are 36.91 and 27.14.
    - The smallest per-fact gaps are 21.0, 6.25 and 3.75, all above the 2-logit cut.
  - The bootstrap (`ratio_ci`) resamples the 24 facts independently.
  - Hidden-state gap closed: L0-19 .515 (verification 1.007 like-for-like), all_but_value .659 (.013), L0-27 .888 (para 0).
- **Status:**
  - Confirmed: 43 conditions; step 36 = L24-35; 0 excluded; the facts are resampled singly; the hidden-state values above.
  - Not reproduced: "44" and "58".
  - Amendment 53's "novel 25.9 over the floor" is the ceiling mean; over the floor it is 27.14 (Discrepancies, item 8).

**C17. "Novelty detection survives" in bind_kv_all** (entry 115).
- **What Amendment 59 says:**
  - Interpretation 1: "Novelty detection survives (.84-.96)".
  - Prediction 2 is met with novel .84 against the two-note ceiling.
- **Amendment 61 item 1** (source `2026-11-06-council5-binding.md`, item 1.1): withdrawn as stated.
  - The reworded novel margin is −3.02, against the floor's −3.03.
  - 13 of 24 facts give the novel claim a positive margin, against 3 of 24 at ceiling2.
  - The paired .84 is carried by the true claim. On the plain wording the median is −19.1, against −20.5.
- **Raw** (`x1c_patch-s7.json`, per-fact `reworded.novel.margin`):
  - Mean margins: bind_kv_all −3.0208; floor −3.0312; ceiling −4.125; ceiling2 −7.4375.
  - Facts with a positive novel margin: bind_kv_all 13/24; floor 7/24; ceiling 8/24; ceiling2 3/24.
  - The true margin is 21.8542 (ceiling2 22.5208). Paired novel gap closed is .837 [.752] against ceiling2.
  - Plain-wording novel margin, median: bind_kv_all −19.125, ceiling2 −20.5.
- **Status:** confirmed.

**C18. Identical replies within swap pairs in bind_kv_all** (entry 115).
- **What Amendment 59 says:** it gives no para or recall value for the binding rows, and says nothing on the replies.
- **Amendment 61 item 2** (source `2026-11-06-council5-binding.md`, item 1.2):
  - Both members of all 12 swap pairs get the identical recall reply.
  - That reply gives para .417, against 1.00 for joint encoding.
- **Raw** (texts in `standard.rows` and `recall_all`, fact j against fact j + 12):
  - bind_kv_all identical replies: para 12/12, infer 10/12, use 0/12, `recall_all` 0/12. Facts 0 and 12 both reply "keriri_suite" to para.
  - bind_joint_all: 0 identical pairs on every read.
  - Para: bind_kv_all .417; bind_joint_all 1.000.
- **Status:** confirmed for the para reply, the read the review cites (`standard.rows`). On the `recall_all` read, no pair is identical.
- **Later:** these are raw-text counts. Counted by extracted value, bind_kv_all gives 12/12, 10/12, 8/12 and 9/12 (exp 18 Amendment 64; C28).

**C19. The mask confound and the matched contrast** (entry 115).
- **What Amendment 59 says:** interpretation 1 sets bind_kv_all (swap −.003) against bind_joint_all (1.001).
- **Amendment 61 item 3** (source `2026-11-06-council5-binding.md`, item 1.3):
  - bind_kv_all hides 3.4% of tokens at note boundaries, and 9.6% of its kept tokens are unwritten. bind_joint_all hides none.
  - The matched contrast, bind_joint_ev against bind_kv_ev with identical masks, gives paired swap margins of 4.85 against 0.17 logits.
  - 4.85 is 69% of kv_own_ev (7.05).
- **Raw** (`decision.json` `diagnostics.kv_written`; result JSON, per-fact `reworded.paired_swap`):
  - bind_kv_all: read 13,376, kept 14,288, written 12,920 (share .9043, so 9.57% unwritten), hidden 456 (.0341).
  - bind_joint_all: read, kept and written 13,376; hidden 0.
  - bind_joint_ev and bind_kv_ev: read 13,376, kept and written 4,712, hidden 8,664 in both.
  - Mean paired swap margins: bind_joint_ev 4.8542, bind_kv_ev .1667, kv_own_ev 7.0521. The ratio is .688.
  - Facts with a positive paired swap margin: bind_joint_ev 20/24, bind_kv_ev 13/24.
  - Swap gap closed against ceiling2: bind_joint_ev .131 [.067]; bind_kv_ev .004 [−.014].
- **Status:** confirmed on the counts and margins. Where the 456 hidden tokens sit ("at note boundaries") was not checked.

**C20. The ".96" in Amendment 59 is not a routed read** (entry 115).
- **What Amendment 59 says:** interpretation 2. With a hard gate that loads only the queried entity's memory, B "is rejected at .96".
- **Amendment 60** (source `2026-11-06-council5-statistics.md`, E3): the .96 comes from a different condition. The two-note figure for bind_kv_all is .837.
- **Amendment 61 item 4** (source `2026-11-06-council5-binding.md`, item 1.4):
  - The .96 is bind_kv_all's novel claim against the one-note ceiling.
  - The routed evidence is Amendment 57's top-1 entity+value read, .232.
  - With the note in context, near-name lures get the stored value 87.5% of the time, with recognition AUROC .98.
- **Raw:**
  - bind_kv_all novel gap closed: .9624 [.900] against the one-note ceiling; .8371 [.752] against ceiling2.
  - No X1c condition record has a route, gate or top-k key.
  - Entry 114, kv_top1: swap .232 [.175].
  - Ceiling negatives (imported from X1): near-name stored value .875 [.75, 1.0], n = 24; recognition AUROC .9835.
- **Status:** confirmed.

**C21. The knockout without L8-15** (entry 115).
- **What Amendment 59 says:** interpretation 3. "Removing L8-15 cuts verification to .157 while para stays .79."
- **Amendment 61 item 5** (source `2026-11-06-council5-binding.md`, item 1.5): this is a yes-bias, not a loss of verification. Novel claims move to +3.88 (19/24 positive) and swap claims to +2.90.
- **Raw** (unpaired reworded margins, mean, with the count above 0):
  - Without L8-15: true 7.2292; swap 2.8958 (17/24); novel 3.875 (19/24).
  - Floor: true −4.2708; swap −4.3021 (5/24); novel −3.0312 (7/24).
  - Plain paired swap margin positive on 24/24.
  - Gap closed .157 (swap) and .169 (novel); para .792.
- **Status:** confirmed.

**C22. partner_note** (entry 115).
- **What Amendment 59 says:** table, partner_note −.19.
- **Amendment 60** (source `2026-11-06-council5-statistics.md`, E3): against the two-note ceiling it is −.142; −.19 is the one-note value.
- **Amendment 61 item 6** (source `2026-11-06-council5-binding.md`, item 1.6):
  - The cross claim moves toward True: −2.65 against the floor's −4.30, with 12 of 24 positive against 5.
  - The gap is negative only because the true claim falls (−7.85).
- **Raw:**
  - Swap gap closed: −.1916 [−.451] against the one-note ceiling; −.142 [−.319] against ceiling2.
  - Reworded swap claim margin: −2.6458 (12/24 positive), against the floor's −4.3021 (5/24).
  - True claim margin: −7.8542, against the floor's −4.2708.
- **Status:** confirmed.

**C23. "Already in its spec"** (entries 115, 116).
- **What Amendment 59 says:** under "Consequence for X2 (already in its spec)":
  - slots span L0-35;
  - the hard per-memory gate routes by entity;
  - the interference block at N = 2 measures the binding loss against B1 and B2;
  - a v\*-plus-slots arm.
- **Amendment 61 item 7** (source `2026-11-06-council5-binding.md`, item 1.7):
  - x2_slots.toml (04:49) had no B1 or B2 arm.
  - Its rope "offset" mode gives every slot the same relative position.
- **Spec** (`REPO/scripts/v4/workshop/specs/x2_slots.toml`, 04:49:39, sha256 `0b7fa04b9d8a740b`, the same as in the smoke's source snapshot):
  - `slot_layers = "0-35"` (line 78): present.
  - The default route is "all" (line 113). Gated routing (`route = "gate"`, tau .15) appears only in two interference reads (lines 543 and 549).
  - Interference runs only if a single-memory k = 4 arm closes .5 (`interference_above = 0.5`, line 85; the `require-interference` stage, lines 518-525).
  - There is no B1, B2 or confuser arm, and no v\*-plus-slots arm.
  - Rope: the default is "offset", offset 32 (lines 111-112). s_full uses rope "source" (line 174).
- **Code:** `slots.py:195-196` (04:49:39), with rope "offset", rotates every slot key by the same −offset: `K = self.rotate(K, [-self.offset] * len(K))`.
- **Status:**
  - Confirmed for the 04:49:39 file: no B1, B2 or v\*-plus-slots arm, and the gate appears only in the conditional interference reads.
  - The file time is after Amendment 59 (04:44:03). The text at 04:44 was not established, because that needs git.

**C24. The early-stop interval estimator** (entries 115, 116).
- **What was used:**
  - X1c's `prelim-flag` at step 1 (04:16:22), pos_kv_all "recovered", came from the run's interim interval.
  - Amendment 58's early stop is "abort if pos_kv_all < .90".
- **Amendment 60** (source `2026-11-06-council5-statistics.md`, E2):
  - The early-stop intervals in progress.py use an unpaired per-fact normal interval.
  - For pos_kv_all that gives [.866, 1.138], against [.995, 1.006] from the final estimator.
  - Gates are moved to the final estimator.
- **Code:** `progress.py:128-147`, `estimate`, the same in X1c's `source/` snapshot and in the current file (01:59:41).
  - It returns mean ± z·sd/√n over the per-fact values; booleans get a Wilson interval.
  - The values are per-fact normalised gains, (x_i − f_i)/mean(c − f).
  - At n = 1 the sd is set to infinity, so the interval is [−inf, inf].
- **Raw:**
  - x1c `prelim.jsonl`: swap 1.002 [.866, 1.138] and novel 1.004 [.851, 1.157], n = 24.
  - Final pair bootstrap (2,000 draws, seed 7, equal to the stored `gaps`): swap [.9953, 1.0099], novel [.9979, 1.0093].
  - "[.995, 1.006]" was not reproduced. The nearest results:
    - the 20 held-out facts, the minimum of the two lures within each draw, Random(3), 4,000 draws: [.9944, 1.0064];
    - all 24 facts, swap, Random(1), 4,000 draws: [.9950, 1.0099].
  - The x2 smoke's perplexity stop (entry 116) was judged on the mean at n = 1, with interval [−inf, inf].
- **Status:** the estimator and [.866, 1.138] are confirmed; [.995, 1.006] is not reproduced (Discrepancies, item 15).

**C25. Other Amendment 60 corrections to Amendments 58 and 59** (entry 115).
- **What Amendment 59 says:**
  - "All met", with predictions 5 and 6 scored on .509 (≤ .60) and .563 (< .60).
  - Its table labels the binding rows "vs the two-note ceiling".
- **Amendment 60** (source `2026-11-06-council5-statistics.md`, E3-E7):
  1. Predictions 5 and 6 are met on the point estimate and undecided at 95%, with upper bounds .615 and .663. So is Amendment 51's prediction 3.
  2. X1c's knockout without L0-7 is X1's KV L8-35, with identical numbers. Predictions 1 and 4 are positive controls, and only predictions 2 and 6 were informative.
  3. recompute.py prints one-note values for the binding rows (bind_joint_all 1.150, bind_L0_19 1.195). Amendment 59 used the two-note values.
  4. The effective n is about 12-15: the within-pair correlations are .86 and .56. `primary_lo` is the minimum of two marginal bounds.
  5. Holdout, 20 facts outside the smoke: bind_kv_all swap .012 [−.008, .035]; erv − ev .31; depth crossover .68 [.56, .76].
- **Raw and code:**
  1. Upper bounds:
     - With the review's `power.py` estimator (pair bootstrap of the minimum of the two lures, 4,000 draws, one Random(1) generator shared across calls in script order): noL0-7 .611, kv_own_erv .663.
     - This run's pair bootstrap (2,000 draws, seed 7, per lure): noL0-7 .613 and .623; kv_own_erv .659 and .691.
  2. `x1-kv_layers-L8-35` (entry 111) and `x1c-knockout-noL0-7` are identical on all 10 per-fact margin keys:
     - margins: true 10.8958, swap −3.0521, novel −2.2604;
     - para .833.
  3. `recompute.py:123` maps only `kv_all` to another ceiling by default; every other row is scored against "ceiling". The minima of the two lures are bind_joint_all 1.1497 and bind_L0_19 1.1954.
  4. Correlation and bounds:
     - Within-pair correlation of per-fact swap gap closed: kv_own_erv .865, kv_own_ev .564.
     - `recompute.py:101`: `row["primary_lo"] = min(g["lo"] for g in prim)`.
  5. Holdout, recomputed (Random(3), 4,000 draws, 12 pair units over facts 4-23):
     - bind_kv_all swap against ceiling2 .0121 [−.0082, .0348];
     - erv − ev .3117 [.235, .370];
     - crossover .6842 [.556, .759].
- **Status:**
  - Confirmed: the identity of noL0-7 with X1's KV L8-35, the recompute.py values, the within-pair correlations, `primary_lo`, and the holdout values.
  - Upper bounds: .663 is reproduced exactly; .615 comes out as .611 (Discrepancies, item 16).
  - Not recomputed: the effective n (12-15) and the 20-40% understatement of the SE.

**Registered corrections and decisions, exp 18 Amendments 62-71** (2026-11-06 05:20-13:43). These are amendments, not council reviews. Each was checked against the raw files and code named below, on CPU; no git command was run.

**C26. Amendment 62 (05:20:57): the workshop's check of Amendment 61's smoke diagnosis** (entry 116).
- **What Amendment 62 says:**
  - (a) Confirmed, with a second cause: S_full read with route "all", and the slots were visible to every position, including the attention sink and the system prompt.
  - Fixes:
    - slots enter only the current user turn;
    - single-memory reads use the gate;
    - fact-free prompts run behind the gate;
    - route "all" appears only in `*-stress` reads.
  - (b) Refuted: S_full ran rope "source", not offset. The −.055 was a 2-fact sentinel read under the sink-visibility bug.
  - It also sets new position modes, a contiguous machinery require, and a re-smoke on seed 13.
- **Raw and code:**
  - Entry 116: the stage record has route "all" (40 prefills, routed 1.0) and rope "source". The swap gap was −.0553, n = 2 (Discrepancies, item 14).
  - In the 04:49 smoke's `source/slots.py` there is no query-position limit on the slots.
  - In entry 117's `source/slots.py`, lines 98-102 add `visible` ("turn" or "all", default "turn"). Line 341 reads: "the slots enter the current turn, never the sink or system".
  - The re-smoke was launched at 05:39:25 (entry 117).
- **Status:**
  - (a), the diagnosis and its second cause: confirmed in code.
  - (b), the refutation of the offset-rope cause: confirmed by the stage record (rope "source"; Discrepancies, item 14).

**C27. Amendment 63 (05:21:39): reporting slips found by the ledger audit, and a correction to Amendment 61 item 2.**
- **What Amendment 63 says:**
  - Its slips are those of Discrepancies items 10-17 and C17-C25:
    - the a+ range and kv_null in Amendment 57;
    - Amendment 57's predictions 3 and 4;
    - the a_plus range in Amendment 59;
    - pos_kv_all's interval and the .611 bound in Amendment 60;
    - Amendment 61 (b).
  - It narrows Amendment 61 item 2, using the raw-text counts (para 12/12, infer 10/12, use 0/12, recall_all 0/12): "recall ignores the entity" holds for para and infer only.
  - B4's identity read is set to para. A T0 count of 8/12 or fewer flags a machinery mismatch.
- **Raw:**
  - The listed values equal this ledger's items 10-17 and C17-C25.
  - The narrowing used C18's raw-text counts.
  - The flag is implemented as `flag-b4-T0-para`, threshold .667 on the para share.
- **Status:** the slips are confirmed. The narrowing is withdrawn by Amendment 64 (C28).

**C28. Amendment 64 (05:23:58): the identity recount on extracted values** (entry 115; corrects the narrowing in C27).
- **What Amendment 64 says:**
  - Counts by extracted value (own, partner, both or neither):

    | Read | para | infer | use | recall_all |
    |---|---|---|---|---|
    | bind_kv_all | 12/12 | 10/12 | 8/12 | 9/12 |
    | pos_kv_all | 0/12 | 0/12 | 0/12 | 0/12 |
    | bind_joint_all | 0/12 | 0/12 | 0/12 | 0/12 |

  - The raw-text 0/12 on use and recall_all came from entity names inside the replies.
  - Amendment 63's narrowing is withdrawn.
  - These counts are to be verified at the next ledger pass.
- **Raw** (`x1c_patch-s7.json`, recounted on CPU):
  - Method: the pair's two stored values are matched case-insensitively in each reply. A reply with neither value is compared by its text, with both entity names removed and punctuation stripped. This is the rule `runner.identity` states.
  - bind_kv_all: 12/12, 10/12, 8/12, 9/12.
  - pos_kv_all: 0/12 on every read.
  - bind_joint_all: para 0/12, infer 1/12, use 0/12, recall_all 0/12. The infer pair is facts 5 and 17: "Nutilu certificate." and "Nuneve certificate.", neither giving a value, so both become "certificate".
- **Status:**
  - Confirmed for bind_kv_all and pos_kv_all.
  - bind_joint_all infer is 1/12, not 0/12 (Discrepancies, item 18).
  - The withdrawal of the narrowing stands. C18's raw-text counts remain correct as raw-text counts.

**C29. Amendment 65 (05:40:20): X2 registered** (entries 117, 120, 123).
- **What Amendment 65 says:**
  - X2 is registered before any seed-13 smoke result has been seen.
  - It sets:
    - the gate-threshold rule;
    - seeds 7 then 11, with seed 13 only for the smoke and tau;
    - the machinery requirement;
    - the primary test (W1 − W0 at k = 4, co-primaries offset and contiguous, Holm, O'Brien-Fleming interim at 12 facts);
    - predictions 1-7, the falsifier, the early stops and the deferred arms.
  - The full list is under entry 123.
- **Raw:** the README time 05:40:20 falls after entry 117's launch (05:39:25) and before its first S_full read ended (05:40:39) and its end (06:14:30).
- **Status:** recorded. Later changes: C31, C32, C33, C34 and C35.

**C30. Seed 11's pool** (exp 18 Amendment 65; `REPO/scripts/v4/workshop/specs/x2_slots_s11.toml`, 07:24:06).
- **What Amendment 65 says:** seed 11 drops or replaces the fact that contains "zuveja", the one string it shares with seed 7.
- **Spec:**
  - `x2_slots_s11.toml` sets `exclude_seeds = [7, 13]` and `disjoint_from = [7, 13]`. Its comment says "zuveja" is seed 11's written fact 13 and seed 7's event 58, a B4 filler.
  - The draws from fact 13 on differ from the plain seed's; facts 0-12 are unchanged.
- **Raw** (`make_events` recomputed on CPU; the seed-11 dry run's `disjoint` stage, `SCR/dry3-x2_slots_s11/`, 08:50-08:51):
  - Plain seed 11 shares only "zuveja" with seed 7 (its fact 13, Mimowa → zuveja) and nothing with seed 13. Seed 7's event 58 is Neneko → zuveja.
  - With the exclusions, two draws are rejected: index 13 (Mimowa, zuveja; a seed-7 word) and index 36 (Kelosi, fihoti; a seed-13 word).
  - Seed 11's fact 13 becomes Hojamo → banepa.
  - Facts 14-23 change too, starting with 14 Luhore → kovemo and ending with 23 Rerine → momowa.
  - Facts 0-12 keep their entities and values. Their lure texts that quote later facts' values change: the false statements of facts 9-12, and one "Is this right?" item in each of facts 6-12.
  - The new pool shares no word with seeds 7 or 13.
- **Status:** confirmed. Seed 11 has not run yet.

**C31. Amendment 66 (05:43:44): literature check for X3 and X4** (source `2026-11-06-litcheck-X3-X4.md`).
- **What Amendment 66 says:**
  1. Amendment 56's novelty claim is narrowed, and B4's claim narrows to assigning ordinal binding IDs at load time.
  2. Amendment 57's .21 nats for kv_top1 is a routing error (top-1 with no null option), not slot dilution.
  3. The gate is a cue-familiarity signal, not feeling of knowing.
  4. The near-name figure is 21/24 (.875, [.75, 1.00]). Amendment 65's prediction 6 becomes descriptive, and the two-entity test moves to X3.
  5. X2 adds a secondary routing read among 24 memories behind the gate.
  - X3 and X4 are replanned.
- **Raw:**
  - X1's ceiling near-name read: stored value .875 [.75, 1.0], n = 24, that is 21/24 (C20).
  - kv_top1's unrelated KL is .2131 (entry 114).
  - The spec as run in entry 123 has `n24g-*` reads (routing among 24 memories behind the gate).
- **Status:** recorded; the numbers are confirmed.

**C32. Amendment 67 (07:01:00): the seed-13 smoke result and the decisions before the X2 launch** (entries 117-119).
- **What Amendment 67 says:**
  - S_full on 4 facts: contiguous .890, offset .852, source .913. None reaches 1 logit of agreement on 90% of facts.
  - On 8 facts:
    - aligned .979, with 62-75% of facts within 1 logit and at most 2.75 logits off;
    - pos_kv_all .996.
  - Contiguous cannot reproduce the ceiling: it keeps the note a fixed δ = 32 behind every query.
  - Gate:
    - own hit 1.0 at tau ≤ .40 (n 770); fact-free false routes 0 (n 560);
    - near-name .759 at .10-.30 and .63 at .40 (n 108);
    - own minimum .438, fact-free maximum .0057.
  - Behind the gate: perplexity 1.0, KL 0, nothing lost. Route-all stress: 1.03-1.15.
  - B4 T0: para 11/12, infer 11/12.
  - Disclosure: an efficacy interim fired at 2 writes, z 2.845.
  - Decisions:
    1. Aligned replaces contiguous, as co-primary and as the machinery check. The check is ≥ .97, with < 1 logit on ≥ 60% of facts and < 3 on all; this tolerance was set after the smoke.
    2. `gate_tau = .20`, the tie broken at the midpoint, about .22.
    3. Writing continues after an efficacy stop.
    4. The k1/k16 distill and ce arms are not run.
- **Raw:**
  - Entry 117: .8904, .8523, .9128 (minima of swap and novel); 0-2 of 4 facts within 1 logit of pos_kv_all.
  - Gate values (`gate_values.json`): as quoted, with the midpoint (.4378 + .0057)/2 = .2218.
  - Stress perplexity ratios: copy-erv 1.028, match-k4 1.109, s_full-contig 1.151.
  - Entry 118: T0 para 11/12, infer 11/12.
  - Entry 117: z 2.845 at 05:51:06.
  - Entry 119 (turn, aligned): .9790 / .9799; pos_kv_all .9963 / .9964; largest |Δ| 2.0 and 2.75.
    - Within 1 logit (strict, as the require code `slots.py:1518` counts): 6/8 and 5/8 against the one-note ceiling (75%, 62.5%); 3/8 and 5/8 against pos_kv_all (37.5%, 62.5%).
    - Counting |Δ| ≤ 1, it is 5/8 and 5/8 against pos_kv_all.
  - Decisions 1-4 appear in entry 120's spec: aligned check, `gate_tau = 0.20`, `then = "continue"`, and `skip_arms`.
- **Status:**
  - Confirmed, apart from one figure: "62-75% within 1 logit" holds against the one-note ceiling. Against pos_kv_all under the require's own rule it is 37.5% and 62.5%; the README names no reference (Discrepancies, item 19).
  - Amendment 67 says the interim "fired wrongly, at 2 writes". The smoke spec set `interim_at = 2` (C36; Discrepancies, item 21).

**C33. Amendment 68 (08:05:39): literature check for X5-X7, and how X2's verdict is read** (source `2026-11-06-litcheck-X5-X7.md`).
- **What Amendment 68 says:** written while seed 7 ran (entry 120) and before any X2 result.
  - "Weight memory" holds only if both:
    - the primary passes (Holm, offset or aligned);
    - W2 − W0 (distill-k4, same mode) has its 95% lower bound above .10.
  - "Compressed context" holds if both W1 − W0 and W2 − W0 have upper bounds under .10 in both modes.
  - Anything else, a straddle included, is undecided.
  - X7 runs in every case.
  - X5, X6 and X7 are replanned.
- **Raw:** the README time 08:05:39 falls after entry 120's start (07:47:35) and before its stop (08:07:29). No W arm had run.
- **Status:** recorded.

**C34. Amendment 69 (08:11:44) and its addendum: the aligned per-fact failure on seed 7, and the exact mode** (entry 120).
- **What Amendment 69 says:**
  - Seed 7 ran 07:47:42-08:07:29 and stopped at require-s_full.
  - Aligned closed .975, which passes the aggregate.
  - Per fact against pos_kv_all:
    - within 1 logit on 25.0% (swap) and 41.7% (novel), against 60%;
    - within 3 logits on 23/24, largest 3.25.
  - The in-run floor and ceilings equal X1's and x1f's (|Δ| 0.0 on all 24). No W arm ran.
  - Decision:
    - the machinery check becomes S_full exact under Amendment 60's rule;
    - aligned agreement becomes descriptive;
    - the co-primaries stay offset and aligned;
    - seed 7 restarts from scratch;
    - the follow-up smoke may run on seed 13.
  - Addendum, the share of pos_kv_all's gap per fact under aligned: swap median .96, minimum .84, 22/24 at least .90; novel median .98, minimum .89, 23/24.
  - Addendum, other modes: source, contiguous and offset have medians .90-.95 and minimums .52-.80.
  - Addendum, mean margins: swap lure −4.5 vs −5.7, novel lure −2.9 vs −4.2, true 22.3 vs 21.8.
  - Addendum: a relative per-fact criterion proposed by the workshop was declined.
- **Raw** (entry 120):
  - Every figure above is reproduced except the novel median. It is .964, recomputed as (S_full − floor)/(pos_kv_all − floor) per fact. As S_full/pos_kv_all it is .968; against the one-note ceiling it is .964.
  - Other modes: medians .899-.947, minimums .520-.794.
  - pos_kv_all's paired margin medians are 26.125 (swap) and 23.625 (novel); the README says "about 25".
- **Status:** confirmed, apart from the novel median (Discrepancies, item 20).

**C35. Amendment 70 (08:52:55): the exact mode validates the machinery; no earlier result is void** (entries 121, 122).
- **What Amendment 70 says:**
  - Tiny-model test within 1e-5.
  - Seed 13: exact .9946 [.986, 1.003] and .9962 [.992, 1.000], with all 24 facts within 1 logit, signed mean −.03 and −.08, largest .61 and .44.
  - Aligned on seed 13: −.64 / −.49, 46% / 58%, .9698.
  - The hide mask was missing from the slot path, but no slot read so far had hidden tokens.
  - require-s_full becomes exact; relaunch.
- **Raw:** entry 122.
- **Status:**
  - Confirmed: the seed-13 numbers, and the hide-mask scan on condition keys.
  - Not established: which test run preceded the amendment, and the correlations with note length and distance.

**C36. Amendment 71 (13:43:47): X2's implemented stop rules against the registration; two early stops on seed 7** (entry 123).
- **What Amendment 71 says:**
  - Early stops: copy-k1 at 13:30:44 (swap −.091 [−.252, .057], novel −.055 [−.133, .051]) and match-k1 at 13:38:20 (−.106 [−.206, .004], −.081 [−.151, −.003]).
    - Both at write 12, on 6 sentinel facts, under the spec's futility rule.
    - Safety clean; the run continued.
  - Deviations:
    1. An absolute-gap futility rule (both upper bounds < .10 from write 12) sits on every write arm. It was never registered and fired only on the k1 arms.
    2. Amendment 65's W-arm futility rule (W − W0 upper bound < 0 at 12 facts) is not implemented.
    3. The safety stop is perplexity > 1.1 behind the gate, where Amendment 65 gave no number. The S_full writes carry no safety stop.
    4. require-s_full checks against pos_kv_all only, where Amendment 65 also named the one-note ceiling. On seed 7, exact is within 1 logit of the one-note ceiling on 24/24 too.
    5. B4's "stop T2 if its upper bound < .20" is not implemented.
    6. Interference uses the best single-memory arm; the N = 2 reads on S_full and W0 run unconditionally.
    7. A manual STOP file is watched.
  - The lead saw interim gaps for the arms completed by 12:19; none of the deviations depended on them.
- **Raw and code** (spec `x2_slots.toml`, sha256 `1a9b186daf16d8a3`, as run):
  - The stops: as in entry 123, from `stops` in the run JSON and `prelim.jsonl`.
  - Item 1: lines 180-184. The run JSON's `stops` holds these two only.
  - Item 2: the spec's only interims are the efficacy interims at lines 469 and 499 (`above = 0.10, z = 2.80, min_n = 12, then = "continue"`). There is no W − W0 futility rule.
  - Item 3: line 185 (`ppl_ratio > 1.1`, judge mean). The S_full writes have `progress = { stop_if = [] }` (lines 238-303).
  - Item 4: line 368, `agree = { reads = ["pos_kv_all"], within = 1.0, share = "layout.s_full_share" }`. In the run JSON, s_full-exact is within 1 logit of the one-note ceiling on 24/24 for swap and novel (largest .877 and .791).
  - Item 5: the spec has `require-b4-T0` and `require-b4-T1`, and no require on T2.
  - Item 6: `interference_memory` is "match-k4", "replaced by the best single-memory k = 4 arm" (line 112). The pair reads ran between 14:01:39 and 14:16:54 with no require ahead of them.
  - Item 7: `progress.py:20` and `:333`.
  - The 2-write interim:
    - Entry 117's spec set `interim_at = 2`, and its interims had no `min_n`. The match-k4-contig interim fired at z 2.845 with n = 2.
    - The spec of entries 120 and 123 has `min_n = 12` on both interims.
    - `slots.py:1367` says the interim "is registered at min_n facts (default 12, Amendment 65)".
    - Amendment 67 discloses the 2-write firing. CAMPAIGN.md 06:17:47 flags it ("registered n=12").
- **Status:** confirmed.

**C37. Amendment 72 (14:32:28): seed 11 trimmed, and three readings registered before it is scored** (entries 121, 123; seed 11 not yet run). The amendment gives council round 6 as its basis and says eleven of twelve reviews were in when it was written.
- **What Amendment 72 says, and the raw check of each item.** Seed-7 figures were checked against a copy of the live run JSON saved at 14:32:46 (`SCR/a72-s7-snapshot.json`).
  1. **Seed 11 trimmed.**
     - Says:
       - at 14:31:38 the chain `x2_chain_a69.sh` was stopped by its exact PID (2761429), before seed 11 started;
       - `x2_chain_a72.sh` replaced it: it waits for seed 7 (PID 2762842), requires status "done", then runs seed 11 with `V3/specs/x2_slots_s11_trim.toml` into `x2-slots-s11-a72`;
       - that spec is the registered seed-11 spec with nine arms added to `skip_arms`: match-k4-contig, copy-k16, match-k16, copy-k1, match-k1, tangent-k4, merged-k4, s_full-offset and s_full-source, each with a stated reason;
       - lost: match-k4's pair reads (which use the match-k4-contig memories) and n24g-match-k4-contig;
       - kept: the registered primary's arms (copy-erv and match-k4, offset and aligned), distill-k4, ce-k4, copy-k4, copy-k4-L27, match-k4-L27, S_full, B4, the N = 24 reads, interference and decide;
       - cost: seed 7's stages took 5.1 h in all, the skipped arms 1.85 h; the dry run is clean.
     - Raw:
       - campaign `markers.log` NOTE at 14:31:38 says the same. `ps` (about 14:40) shows no PID 2761429, and shows PID 2825041 running `/bin/bash V3/x2_chain_a72.sh` (started 14:31:35, parent 1472).
       - The chain script (14:31:34) matches the description. After seed 7 it writes `x2-s7-a69-END status=…`, then `x2-s11-a72-NOT-STARTED` or `-START`/`-END` lines, to the campaign `markers.log`. `V3/x2_chain_a72.log` is empty.
       - The trim spec (14:30:22, sha256 `2ade087fab165404`) includes `REPO/.../specs/x2_slots_s11.toml` (07:24:06, sha256 `ed5c444038086dee`, unchanged) and sets `skip_arms` to the base spec's four (distill and ce at k = 1 and 16) plus the nine above.
       - Dry run `SCR/s11trim-dry/` (14:30:23-14:30:49, workshop `770eb8a1a34229dc`): `status` "done", `stops` empty, the 13 skipped arms as listed, disjoint from seeds 7 and 13. No marker line holds "error", "fail" or "traceback".
       - Seed-7 run markers: 09:23:08 to 14:32:46 is 5.16 h. Skipped arms' own write and read stages: 1.71 h. With match-k4-pair, match-k4-pair-ord and n24g-match-k4-contig added: 1.88 h. The amendment's 1.85 h is not reproduced exactly, and its method is not stated (Discrepancies, item 22).
       - copy-k16 holds every S_full-exact slot on 17 of 24 facts. copy-k16 has a mean of 15.17 slots (12-16); S_full-exact has 15.67 (12-18).
       - Seed-7 pair reads, swap gap against ceiling2: s_full −.0017, copy-erv .0034, match-k4 .0150; their "-ord" reads .0023, .0071, .0164.
       - copy-k4-L27 and match-k4-L27: `recall_all` hits 0/24 each. Reworded wins against the swap lure: 23/24 and 24/24; against the novel lure: 23/24 each (Discrepancies, item 23).
  2. **The slot-matched secondary.**
     - Says:
       - the registered W1 − W0 stays the primary, read as registered;
       - copy-erv holds 7.17 slots on average (range 6-9), against W1's 4;
       - registered now as a labelled secondary: match-k4 − copy-k4 and distill-k4 − copy-k4 under offset, swap and novel lures, the same bootstrap, Holm over the two;
       - seed 7's post-hoc values, as the advisors give them: +.286 [.185, .406] and +.434 [.352, .501].
     - Raw:
       - copy-erv-write log: 7.167 slots per memory, range 6-9; copy-k4 and match-k4 4 each.
       - Points recomputed (the smaller of swap and novel gaps): match-k4 − copy-k4 .2861 (swap .2861, novel .2987); distill-k4 − copy-k4 .4339 (swap .4339, novel .4534).
       - The intervals were not recomputed.
  3. **Lure-rejection reads, and a condition added to Amendment 68's verdict.**
     - Says:
       - registered for seed 11 and to be reported for seed 7, for every arm and both forms: unpaired true, swap and novel margins; yes-rate by sign; balanced accuracy at 0; d′ and c; unpaired AUROC of true claims against swap lures;
       - added condition: a W-arm contrast counts toward "weight memory" only if the 95% upper bound of (arm's mean swap-lure margin − floor's) is under +1 logit on both forms;
       - a table of seed-7 means from a 14:30 snapshot.
     - Raw: the table is reproduced on the 14:32:46 copy:

       | Arm (seed 7) | Reworded: true / swap / novel | Yes to swap | Balanced acc. (true vs swap) | Plain: true / swap |
       |---|---|---|---|---|
       | Floor | −4.27 / −4.30 / −3.03 | .208 | .479 | −0.79 / −0.72 |
       | Ceiling | 21.77 / −5.60 / −4.12 | .208 | .896 | 18.39 / −15.23 |
       | copy-erv | 7.97 / −3.62 / −2.60 | .083 | .854 | 6.28 / −7.29 |
       | match-k4 | 4.08 / −8.76 / −8.11 | .083 | .833 | 5.60 / −7.43 |
       | distill-k4 | 16.85 / −.03 / .46 | .417 | .792 | 16.18 / −2.25 |

  4. **B4's T2 is not the registered intervention.**
     - Says:
       - Amendment 61 registered the shift Δ₁ "per layer and token role";
       - `x1.py:250-295` averages (K/V after a filler − K/V alone) over shared tokens per layer and KV head (`.mean(1)`, shape (kv_heads, d)), and `_shifted` adds that one vector to every token;
       - T2 (.279 [.171, .393], against ≥ .40) tests only a token-averaged shift. Seed 11 runs the same code;
       - the "-ord" pair reads move RoPE positions at read time only and are not B4's test.
     - Raw:
       - `x1.py:250-295` as described: line 271 takes `.mean(1)` over the shared tokens; line 274 averages over the other stored facts; line 294 adds `dk[:, None]` to every token.
       - `x1.py` is byte-identical in the a69 snapshot and the live tree (`e861c574ee4d719f`).
       - Seed-7 b4-T2 swap gap against ceiling2: .2789. The run's final `decision.json` (14:56:02) gives [.1705, .3955] (Discrepancies, item 29).
  5. **Pair reads in the seed-13 follow-up smoke were solo.**
     - Says: in entry 121 every N = 2 read was solo (`routes.multi` 0), so its .372 is not a binding number, and B1 and B2 at N = 2 were not tested there. In the seed-7 a69 run every pair read loaded two memories (240 of 240 per arm).
     - Raw:
       - Entry 121: `routes.multi` 0 of 40 on match-k4-pair, match-k4-joint-pair and match-k4-conj-pair. match-k4-pair's swap gap against ceiling2 is .3716.
       - Entry 117's six pair reads also have `routes.multi` 0.
       - Seed 7: s_full-pair, s_full-pair-ord, copy-erv-pair, copy-erv-pair-ord, match-k4-pair and match-k4-pair-ord each have `multi` 240 of 240 prefills.
       - `slots.py:516-517` adds the partner's memories through `memory.select`.
- **Status:** confirmed, apart from the 1.85 h cost (item 22), the L27 recognition count (item 23) and seed 7's T2 upper bound (item 29). The advisors' intervals in item 2 were not recomputed. Items 22 and 23 are corrected in Amendment 74, item 6 (C40).

**C38. Amendment 73 (14:35:13): errors found by council round 6** (sources: the twelve `2026-11-06-council6-*` reviews). Amendment 73's first item points back to Amendment 72 (C37) for four errors: the unequal budget in the primary, W2's yes-bias, the T2 deviation and the solo smoke pair reads. Each remaining item was checked on CPU against code and raw files, with seed-7 figures from the 14:32:46 copy.
1. **The X2 primary is underpowered.**
   - Says: with 12 swap pairs, seed 11 has about a 0.4% chance of passing, and a decision needs about 48 pairs per seed.
   - Raw: the 24 facts form 12 swap pairs (fact j with fact j + 12; C18), the units of the pair bootstrap. The 0.4% and 48-pair figures are from the stats-audit review (E4: bootstrap SDs .076 and .073, per-pair SD about .26).
   - Status: the pair count is confirmed. The power figures were not recomputed.
2. **The 12-cluster percentile intervals are not t-widened.**
   - Raw: `reinstate.py:969-1002` (`ratio_ci`) and `runner.py:1605-1650` (`gap_contrast`) take plain percentiles of the sorted bootstrap draws over cluster units, with no t factor.
   - Status: confirmed.
3. **Amendment 60 dropped "registered beforehand" from the evidence standard.**
   - Raw: `2026-11-06-council5-statistics.md:92` lists, for "Supported", "like-for-like ceiling; registered beforehand". README:1192-1196 (Amendment 60) has neither condition.
   - Status: confirmed. The like-for-like condition is missing too.
4. **X2 reads only 48 hard negatives, not about 100.**
   - Raw:
     - `x2_slots.toml:149` sets `options.negatives = { kinds = ["near", "other_attribute"] }`;
     - seed-7 reads have 48 rows (near 24, other_attribute 24), with no alias and no unseen-entity kind;
     - the plan (`2026-11-06-program-X1-X10.md:17`) asks for about 100, aliases and unseen entities included;
     - the spec header (`x2_slots.toml:77`) says "~100 hard negatives".
   - Status: confirmed.
5. **Abstention is 0 in every arm, the ceiling included.**
   - Raw: `negatives.near.abstain` and `negatives.other_attribute.abstain` have mean 0 in every seed-7 read that carries them; the ceiling's is 0 of 24 on each.
   - The `recall_all` replies carry a separate `abstain` flag. It is set on 1-8 of 24 facts in 10 reads: floor 1, match-k4 1, match-k4-aligned 2, match-k4-contig 2, ce-k4 1, tangent-k4 2, match-k4-L27 3, match-k4-pair 8, match-k4-pair-ord 5, b4-T2 2.
   - Status: confirmed for the negatives reads (Discrepancies, item 27).
6. **The k = 16 arms hold the whole note.**
   - Raw: as C37 item 1. copy-k16 keeps every S_full slot on 17 of 24 facts. The swap / novel gaps are copy-k16 .8339 / .8418, match-k16 .8411 / .8495 and s_full-offset .9001 / .8985.
   - Status: confirmed.
7. **The per-memory gain scales V, where Amendment 68 registered a log-weight shift.**
   - Raw:
     - `slots.py:97`: `gain: float = 1.0  # values are scaled by it; a memory at gain 0 is not loaded`;
     - `:253-254` skip a memory at gain 0;
     - `:274`: `vs.append(m.V[layer].float() * m.gain)`;
     - Amendment 68's X6 replan defines gain as "a shift of each slot's log-weight: β + log g".
   - Status: confirmed.
8. **Router keys are orthogonalised against every earlier key and run out at 1,536 per layer.**
   - Raw:
     - `slots.py:1314-1316` passes `store.bases(())`, the basis of every stored key (`store.py:212-222`), to `novel_key`. `keys.py:101-102` projects the new key off that basis and re-orthonormalises it (`qr(u - q @ (q.T @ u))`); the docstring (`keys.py:6`) says the same. `keys.py:96-97`, the lines Amendment 73 cites, pad the rank.
     - The router store uses the default site `mlp.down` (`store.py:86`; `slots.py:1219`), whose input is Qwen3-8B's MLP width of 12,288. At rank 8, 12,288 / 8 = 1,536 keys per layer.
   - Status: confirmed, with the line citation corrected (Discrepancies, item 24).
9. **The router is O(N²) in Python and copies every key on each prefill.**
   - Raw: `slots.py:597-606` (`gate_values`) builds `set(candidates)` once per stored memory inside a comprehension, and stacks every memory's keys (`store.keys_stack()`) before indexing the candidate rows. Amendment 73 cites lines 597-600.
   - Status: confirmed by reading; not timed.
10. **Seconds per write leaves out row generation and includes log-only passes.**
    - Raw (`slots.py:1283-1322`):
      - the rows (`run.teacher.rows`, line 1283) and their tokenisation are built before the clock starts (line 1295);
      - inside it are the router key and two `reply_loss` passes (`loss_init`, line 1319; `final`, line 1321), which only feed the log.
    - Seed-7 logged seconds per write: match-k4 38.5, match-k4-aligned 55.8, distill-k4 105.9, ce-k4 66.3, copy-erv 2.5, s_full-exact 1.1.
    - Status: confirmed. The 2.7 s for row generation was not measured.
11. **The closed-form fit is weak (R² about .3, from 9 recall rows per note).**
    - Raw (seed-7 write logs):
      - match-k4 uses 9 rows per note on all 24 notes.
      - Its logged `fit` is 1 − √(after / before) (`slots.py:1031`), with mean .168 (match-k4) and .178 (match-k4-aligned).
      - As R² = 1 − after / before, the means correspond to about .31 and .32.
    - Status: confirmed. Attention Matching's 5×10⁴ queries per head is a literature figure and was not checked.
12. **README:1018 attributes "never exactly zero" to `slot_dilution`.**
    - Raw:
      - README:1018 reads "Theorem `slot_dilution`: softmax-loaded slots are never exactly zero off-key".
      - The theorem (`evidence-20261106/lean/Council4Copy.lean:24-28`) is an upper bound: ‖Δ output‖ ≤ Mc/(Zc + Mc)·D.
    - Status: confirmed.
13. **The Lean theorems and the seed-13 smoke evidence lived on tmpfs, now copied.**
    - Raw:
      - `/tmp` is tmpfs (`df`).
      - `~/sleep-bank-runs/v3-20261103/evidence-20261106/` (14:34:44, 794 MB) holds `b4tail/`, `dev/`, `fu-smoke/`, `lean/` (Check6.lean, Council4Copy.lean, Council6.lean), `snap-s7-1430.json`, `x2-smoke/` and `x2-smoke2/`.
      - The three seed-13 result JSONs there are byte-identical to the scratchpad files.
      - Not in the copy: `SCR/sfdiag/` (entry 119), `SCR/x2-smoke2-replay/`, the dry-run directories and the test logs (`SCR/real-tests3.raw`, cited in entry 122).
    - Status: confirmed.
14. **`recompute.py` crashes on a file with no "ceiling" read.**
    - Raw: `recompute.py:94-111`. With no "ceiling" read, `own` falls back to "ceiling", but `row["ceiling"]` is set only for ceilings present (lines 102-104). `row[own]` (line 105) and `row["ceiling"]["reworded.paired_novel"]` (line 111) then raise KeyError.
    - Status: confirmed by reading; not run.
15. **Unclaimed prior art: Cartridges at Scale (arXiv 2606.04557) and Cartridges++ (2609.35621).**
    - Amendment 73 says the literature check will verify both. `docs/reviews/2026-11-06-litcheck-X11-X16.md` did not exist at the first pass. It now does (file time 14:49:19), and its table (lines 32-33) marks both papers "Yes [full]". It also records that CAS's distractors are co-trained.
    - Status: verified by that literature check. This ledger does not check papers itself.

**C39. Amendment 73 (14:35:13): the judge's registered decisions.**
1. X2 finishes. Seed 11 runs trimmed (C37). The primary is reported as registered, with Amendment 72's lure condition added.
2. M0, a measurement standard for every later run (program notes below).
3. A replanned program, X11-X16, that supersedes the order X3-X10. X5, X6, X8, X9 and X10 follow on X16's module (program notes below).
4. Dropped:
   - the k = 1 and k = 16 arms, and contiguous mode;
   - read-time "-ord" RoPE offsets as a binding test;
   - a primary on the reworded form only;
   - Amendment 68's verdict without the lure condition;
   - X3's 1,000-memory stream before the router passes;
   - abstention endpoints before the ceiling abstains.
5. Every new experiment gets a literature check, a registration amendment before launch, early-stop rules and a GPU smoke. The workshop builds in a dev copy outside tmpfs and touches the live tree only between runs.
- Also recorded in Amendment 73:
  - the advisors' 0-5 scores of twelve target components (median total 17 of 60, totals 15-19);
  - seed-7 B4 figures: T1 .823 [.61, .96]; identical para replies 12/12 at T0 and 2/12 at T1; T1-same .035.
  - Raw for the B4 figures (seed 7, against ceiling2): T0 −.0028 [−.0179, .0127], para 12/12; T1 .823 [.6141, .9646], para 2/12; T1-same .0353. These are seed-7 results of entry 123, to be entered with its outcome.

**C40. Amendment 74 (15:15:13): seed 11 stopped; X2 closes on seed 7; B4-only seed 11 and X14 registered** (entries 124-126).
1. **Early stop of seed 11** (entry 124).
   - Says:
     - stopped at 15:13:48 by exact PID 2831760, at s_full-aligned, before any write arm;
     - its background rebuilt the whitening, 14:59-15:03 (239 s), key 0c8b1eff…, 428,593 tokens, against seed 7's 03:08 cache (ef4d04d0…, 428,463);
     - cause: `whiten.markdown_chunks` reads `~/Source/**/*.md` and skips only a path part named "Experiments", so the dev copies made at about 14:40 entered the corpus;
     - fix: the copies moved to `~/work/` at about 15:15, no qualifying markdown file is newer than the cache, and the 0c8b1eff… cache is kept as evidence;
     - M0 adds a pinned corpus manifest, load-by-key and a hard stop on a key mismatch;
     - criterion: a deviation from the registered construction, plus the AGENTS.md replan rule.
   - Raw:
     - as entry 124. The background stage is 238 s by the second-resolution markers.
     - `~/work/` was created 15:14:05.
     - The dev tree `~/work/Experiments-dev` holds the pinning:
       - `whiten.py` (docstring lines 12-19: every copy of the repository under the root is left out, and a frozen manifest replaces the walk);
       - `runner.py:691-694` raises when the whitening key differs from the registered one;
       - the manifest `scripts/v4/workshop/specs/background-ef4d04d0.json` (15:17:54): root `~/Source`, 400 files, sha256 `fdacd453…`.
     - The live `REPO` `whiten.py` has none of this.
     - When the dev copies were made, and who found the cause, were not checked.
   - Status: confirmed.
2. **X2 closes on seed 7.**
   - The registered primary is reported on seed 7 alone, as registered, with Amendment 72's lure condition: undecided. No second seed is run for the W arms.
   - The slot-matched contrasts, the lure reads and the L27 pattern stay descriptive, from one seed.
   - The write question moves to X13, routing to X14 and binding to X12.
   - The seed-7 result amendment follows the M0 re-score. Recorded as a registered decision; the seed-7 numbers are not yet entered (entry 123).
3. **B4-only confirmation on seed 11, registered** (entry 125).
   - Spec, reads, predictions, stops and falsifiers as listed in entry 125. Status: with seed 7, a pass would make T1 "established" under Amendment 60.
   - Raw: the spec matches. Its dry run (`SCR/b4s11-dry/`, 15:14:41-15:14:45, same sha256 `25deeade7fd7b5d3`) has `status` "done", `stops` empty and no error line.
   - The chain's key guard is in `chain_a74.sh`. It failed open in the run (entry 125).
4. **X14 registered** (entry 126).
   - Sheet, construction, primary, pass, predictions and stops as listed in entry 126.
   - Raw: the generated store has 4,436 pairs and 1,128 singletons. That is 79.7% / 20.3% of the 5,564 units, and 88.7% / 11.3% of the 10,000 memories. Amendment 74 says "80% of them near pairs" of the memories; the sheet says 80% of units (Discrepancies, item 28).
5. **GPU order:** B4-only seed 11 (about 25 min; it took 29.6 min), then X14 (45-90 min), then the X11 smoke and X11, once the workshop's sheet is registered.
6. **Corrections to Amendments 72-73,** from this ledger's discrepancies 22-24 and 27:
   - abstention on the negatives reads, with recall_all's flag on 1-8 of 24 in ten reads;
   - the orthogonalisation at `keys.py:101-102`;
   - 1.85 h restated as 1.88 h (the arms plus the lost reads), the arms alone 1.71 h;
   - the L27 counts.
   - Status: these match items 22-24 and 27. Items 25 and 26 (council-review figures) are not addressed, since no amendment uses them.

**C41. Amendment 75 (15:48:22): B4 on seed 11, and B4 T1 established** (entry 125).
- **What Amendment 75 says:**
  - Run 15:15:33-15:45:14, exit 0, with seed 7's whitening (background 1.0 s, cached `whiten-ef4d04d06327c6bbae7f.pt`), checked by hand because the automatic guard failed open.
  - S_full-exact .999, lower bound .994.
  - Table, seed 7 against seed 11 (swap gap against ceiling2; identical para replies):
    - T0: ≈0, 12/12 against .001, 11/12;
    - T1: .823 [.614, .965], 2/12 against .942 [.881], 1/12;
    - T1-same: .035, 10/12 against .000, 11/12;
    - T1-ctx: .228, 5/12 against .183, 3/12;
    - T2 (token-averaged): .279 [.171, .393] against .229 [.131];
    - T2-random ≈0 against .000; T2-both ≈0 against .011.
  - Predictions met on both seeds for T1, identity, T1-same, T1-ctx, T2-random and T2-both; T2 fails on both.
- **Registered verdict:**
  - B4 T1 is established under Amendment 60 (both seeds clear the bound). The falsifiers did not fire (T1 is not < .25; T1-ctx is not ≥ .5).
  - The token-averaged load-time shift (T2) fails on both seeds. The registered per-role Δ₁ is untested (Amendment 72, item 4) and goes to X12, after step 0 localises the ID.
  - Scope: full-note KV only.
- **Raw:**
  - Every seed-11 figure is reproduced (entry 125): T1 lower bound .8815; T2 .2292 [.1306, .3340]; s_full-exact .9987 [.9942, 1.0035].
  - Seed 7 (14:32:46 copy, final JSON 14:56:06): T0 −.0028, para 12/12; T1 .823 [.6141, .9646], para 2/12; T1-same .0353, para 10/12; T1-ctx .2281, para 5/12; T2 .2789; T2-random −.0008; T2-both −.0251.
  - Seed 7's final `decision.json` (14:56:02), swap against ceiling2:
    - T1-same .0353 [.0112, .0666]; T1-ctx .2281 [.1160, .3916];
    - T2 .2789 [.1705, .3955]. The README's upper bound .393 differs (Discrepancies, item 29);
    - T2-random −.0008 [−.0156, .0145]; T2-both −.0251 [−.0491, .0048].
- **Status:** confirmed, apart from seed 7's T2 upper bound (Discrepancies, item 29).

**C42. Amendment 76 (15:53:35): X2 closes on seed 7 under M0; the lure condition recalibrated; X11 registered** (entries 123 and 127).
1. **X2's seed-7 result under M0** (entry 123, Outcome).
   - Says: the contrast table and per-arm d′ gaps as entered in entry 123, and the verdict as entered there.
   - Says: Amendment 65's W-arm futility rule, checked after the fact, would not have fired for any W arm. Upper bounds on the first 12 facts: match-k4 +.265, match-k4-aligned +.179, match-k4-contig +.237, distill-k4 +.359, ce-k4 +.137, match-k4-L27 +.261. It would have fired only on the slot-matched copy-k4 baselines.
   - Raw:
     - the table and the per-arm figures match `V3/rescore/x2_slots-s7.final.m0.md`;
     - the futility bounds were recomputed with `runner.gap_contrast`'s estimator (combine "min" of the reworded swap and novel gaps, the pair bootstrap, `Random(7)`, 2,000 draws; `SCR/v_fut.py`) on facts 0-11 of the final reads;
     - match-k4 − copy-erv .2653 and match-k4-aligned − copy-erv-aligned .1791, equal to the stored interims (the only interims in the run JSON);
     - match-k4-contig − copy-erv-contig .2372; distill-k4 − copy-erv .359; ce-k4 − copy-erv .1367; match-k4-L27 − copy-erv .261;
     - copy-k4 −.1503, copy-k4-contig −.1422 (against copy-erv-contig) and copy-k4-L27 −.1458, all below 0; tangent-k4 +.0075 and merged-k4 +.0162.
   - Status: confirmed.
2. **The lure condition recalibrated before any X11 data.**
   - Says:
     - Amendment 72's +1-logit bound fails the in-context ceiling: on seed 7's reworded form the ceiling minus the floor is −1.3 [−7.1, +5.1], S_full-exact −1.4 [−7.0, +5.0];
     - the per-fact SD of the swap margin is about 2.8 logits, so at 96 facts the ceiling would pass about 36% of the time;
     - new rule: swap lures are non-inferior on a form if the 95% upper bound of (the arm's mean swap-lure margin − the floor's) is ≤ +3 logits, at which the ceiling passes with probability ≥ .8 at 96 facts; distill-k4 (+4.3, reworded) fails it;
     - swap and novel yes-rates by sign, and their difference from the floor, are reported beside it;
     - X11's stop rule 2 fires when the whole interval lies above +3 logits;
     - X2's verdict does not change.
   - Raw:
     - the two intervals match the `.md`;
     - the "+3" column in `x2_slots-s7.final.m0.md` (15:59:02; the version before it is `x2_slots-s7.final.m0.pre-a76.md`, 15:58:59) was re-derived from the unrounded bounds in `m0.json` for all 100 rows of both forms: 0 mismatches (`SCR/v_m0cols.py`);
     - on the reworded form "+3" fails for the ceiling (upper bound 5.1), pos_kv_all and s_full-exact (5.0), the other s_full reads (5.6-6.6), distill-k4 (11.6) and ce-k4 (5.0); copy-erv, copy-k4 and match-k4 pass it. On the plain form the ceiling passes and distill-k4 fails (7.3);
     - X11's spec as run (`V3/x11-smoke/source/specs/x11_consolidate.toml`) has `lure_ni:reworded > 3.0` (end_arm, lure_inflation), and its m0 stage's rule has `lure_margin` 3.0;
     - the SD and the two pass probabilities were not recomputed.
   - Status: confirmed as far as checked.
3. **The plain form kept independent of training.**
   - Says: X11's claim rows used the plain read form's sentence; both forms remain co-primary; the claim rows get a third surface form, distinct in sentence from both read forms and from the clean battery; the leakage check gains a sentence-level test.
   - Raw (the smoke's `source/`):
     - `events.CLAIM_TAG` holds four question-tag templates (path: "Folder {v} is where the {a} tests ended up, isn't it?");
     - `reinstate.sentence_leaks` builds both verdict forms' sentences with the true, swap and novel values, and `consolidate.py:413-417` raises before training if a trained row holds one;
     - in the smoke it checked 144 sentences with 0 errors (entry 127).
   - Status: confirmed.
4. **X11 registered** (entry 127 is its smoke).
   - Says: the sheet is `docs/plans/2026-11-06-X11-registration.md`, copied from the dev copy, with the decisions above replacing its "Decisions" section; construction, students, pass, falsifier, stops, power, seeds and abstention as listed in Amendment 76, item 4.
   - Raw, against the sheet (15:53:35):
     - 144 events per seed, 96 written (48 swap pairs, j ↔ j + 48), 48 unseen; 96 near names, 96 unwritten attributes (192 hard negatives), 96 aliases and 48 unseen entities;
     - teacher S_full-exact, require-s_full ≥ .97;
     - students: LoRA rank 16, α 32, on q, k, v, o, gate, up and down at L0-35, rate 1e-4 (lora-lures, lora-nolures, ce-lora); pkm-smf at L12, 256² slots, top 16, gate at 0, SMF 32 slots per fact, rate 1e-3;
     - 3 epochs, accumulation 8, 132 steps per epoch at 96 facts;
     - pass, falsifier and the futility and destructive stops as in Amendment 76; power P(pass on both forms) .92 at 96 facts for a true gap of .6; seeds 7 and 11 at 96 facts, the smoke on seed 13 at 24;
     - the sheet's "M0 numbers" and stop rule 2 still read +1 logit, and its claim rows still read "Is it accurate that {s}" (Discrepancies, item 32).
   - Status: confirmed, apart from item 32.
5. **GPU order:** X14 (running since 15:45); the X11 smoke; the judge's review of the smoke; X11 on seed 7, then seed 11. Changed by Amendment 78 (C44).
6. **Workshop errors recorded.**
   - Says:
     - the dev copy under ~/Source caused the seed-11 rebuild (entry 124);
     - fixed before any GPU use: natural values inside template words, substring recall hits, a novel lure equal to a path fact's folder word, the M0 sentinel input;
     - one unblinding slip: the workshop saw match-k4's interim contrast mid-run and never reported it; the judge notes that nothing was decided on it;
     - `store.py`'s residual-store gain still multiplies; X11 does not use that store; it must become a log-weight shift before any X6 use.
   - Raw (dev copy): `names.py:93` keeps values out of templates ("ember" is in "remember"); `readouts.py:58-71` matches natural values as whole words; `store.py:260` and `289` multiply B by `m.gain`. The novel-lure fix, the sentinel-input fix and the unblinding slip were not checked.
   - Status: recorded.

**C43. Amendment 77 (16:05:16): X14 result on seed 7** (entry 126).
- **Says:**
  - run 15:45:35-15:59:02 (13.5 min, against an estimate of 45-90 min), exit 0, peak VRAM about 15 GB, from `~/work/Experiments-dev-router`;
  - whitening ef4d04d0… loaded by path; the fidelity gate passed (.014 against .02, tap error .236, overlap .997);
  - 10,000 memories, 4,436 near pairs and 1,128 singles (80% of units, 88.7% of memories); 4,142 fact-free prompts, half for calibration and half for test;
  - the result table, the near-lure curves, the 10⁵ projection and route_pass's p95 of 14.0 ms (entry 126).
- **Status as written:** one seed; lexical's pass is on point estimates, with its bounds not all clear, so a point pass and not "supported"; the model-internal keys' near-lure failure "is clear on every arm"; the live X2 key does not scale past a few hundred memories.
- **Next:** council round 7 (pattern separation, the PI-constraint red team, statistics, retrieval with real cues) while the X11 smoke runs.
- **Raw:** every figure matches the JSON and markers, except peak VRAM (JSON 21.14 GB; Discrepancies, item 33). The run spans 13.4 min by its own markers.
- **Status:** confirmed, apart from item 33. Amendment 79 withdraws "clear on every arm" and the projection (C45, items 1 and 2).

**C44. Amendment 78 (16:19:08): the X11 smoke, and a dose calibration before the registered runs** (entries 127-129).
- **The smoke:** as entry 127 (Discrepancies, item 31).
- **The judge's decision:** the registered runs are held. Reason as written: a full run could end with every student stopped at step 48, or stuck at the floor after 3 epochs at learning rate 1e-4, a false falsification of the weights path; seed 13 is the calibration seed (Amendment 60).
- **Dose calibration:** `V3/specs/x11_dose.toml` (lora-lures only, 6 epochs, the futility stop off, the sentinel curve every 8 steps on 3 swap pairs); two runs, rate 1e-4 (as registered) and then 5e-4; the dry run clean; about 20 min each (entries 128 and 129).
- **What it sets, before any registered-seed data:**
  - the epochs and the rate for every distill student;
  - the futility rule's "after": past the point where the 1e-4 curve leaves the floor, if it does; at least one epoch; never firing on a degenerate [0, 0] interval.
- **If neither rate moves the sentinel d′ gap above .1 by epoch 6:** the workshop diagnoses, with per-step losses and the student's effect on the teacher's targets, before any registered run.
- **Raw:** the spec, the chain (`chain_a78.sh`) and the dry run as entries 128-129. The 1e-4 run took 16.9 min.
- **Status:** recorded.

**C45. Amendment 79 (16:20:36): council round 7 on X14; corrections, claim status, the reading and X14b** (sources: the four `2026-11-06-council7-*` reviews; entry 126). Each correction was checked on CPU against `summaries.npz` (rows re-ordered into the scoring order of `router_scale.py:1368-1373`; lexical's own top-1 then matches its stored own hit, .99985 of 40,000), `queries.jsonl`, `memories.jsonl`, the result JSON and `~/work/Experiments-dev-router/scripts/v4/workshop/router_scale.py` (`SCR/v_x14.py`, `v_x14b.py`, `v_x14c.py`).
1. **The model keys' near-lure failure lies in the compound stratum.**
   - Says: whitened opens .029 of syllabic and .707 of compound near lures, FlyHash .045 and .577; 96% of whitened's compound-lure opens (3,403 of 3,528) go to an unrelated stored name that shares the lure's last word (220 last words, about 23 names each), and almost none open the lure's own source or partner; the rise with N follows the number of names sharing a last word; "clear on every arm" is withdrawn.
   - Raw at 10⁴:
     - whitened .0285 and .7074; fly .0447 and .5767;
     - whitened: 4,987 compound lure prompts, 3,528 opens; 3,403 open a stored name with the lure's last word other than its source or partner; 0 open the source and 0 the partner;
     - fly: 2,876 opens, 2,652 of them to such a name;
     - the 4,987 compound memories use 220 last words, 22.67 names each.
   - The rise with N was not recomputed.
   - Status: confirmed.
2. **The 10⁵ projection is withdrawn.**
   - Says: it cannot see past the 10⁴ maximum, so it copies τ and the rates; back-tested from 10³ to 10⁴ it underestimates false routes 4-9×.
   - Raw: the projected whitened τ (.495) is below its 10⁴ τ (.49585). The back-test was not recomputed.
   - Status: recorded.
3. **The false-route criterion equals α (.01).**
   - Says: passing it is a coin flip (P ≈ .56) and its bound essentially cannot clear (P ≈ .07); whitened's .013 "fail" is noise; lexical's 16/2,071 has a Wilson interval of [.0048, .0125], its only bound that does not clear.
   - Raw: at 10⁴, 16 of lexical's 2,071 test prompts open (τ .60), and the stored interval is [.0048, .0125]. The two probabilities were not recomputed.
   - Status: confirmed as far as checked.
4. **The calibration and test halves are not exchangeable.**
   - Says: every unseen name's para prompt went to calibration and its infer prompt to test (800 of 800); by exact McNemar the test false-route rate differs from calibration for whitened (p .003), hybrid (6e-5) and x2-free (3e-5); the conformal guarantee did not hold as registered; the calibration negatives hold no part-sharing names (FREE_WORDS is disjoint from WORDS).
   - Raw:
     - `make_queries` (`router_scale.py:300-303, 316-322`) appends each unseen name's PARA prompt, then its INFER prompt, and splits by parity, so all 800 PARA prompts are calibration and all 800 INFER prompts test;
     - exact McNemar on the 800 name pairs (calibration-only against test-only opens): whitened at N = 100, 9 against 28, p .0026; hybrid at N = 300, 4 against 26, p 5.9e-5; x2-free at N = 10³, 16 against 0, p 3.1e-5. These N are the ones `2026-11-06-council7-stats.md` names; Amendment 79 does not state them. At 10⁴, whitened gives 6 against 14 (p .115) and lexical 0 against 0;
     - FREE_WORDS (55 words) shares no word with WORDS (220).
   - Status: confirmed.
5. **Lexical's alias hit of 1.0 is built in.**
   - Says: its normaliser folds case and separators; on cues it was not built for, space-separated names route .002-.003, one-letter typos .04-.36, and real versioned names (s7/s11, _v2) score .64-.78, above its threshold; its 4 own misses are trigram-set collisions (Rererepa against Rerepa).
   - Raw:
     - `_key` (`router_scale.py:134-136`) lower-cases a name and keeps only letters and digits; aliases are snake case for compounds and lower case for syllabic names (line 208), so every alias normalises to its name;
     - at 10⁴ the top-1 gate misses 6 of 40,000 own prompts: Rererepa's 4 prompts open Rerepa, and 2 reword prompts open another name (AmberAtlas to Sowawa, Padati to Dadako) (Discrepancies, item 30);
     - the cue probes are not in the saved arrays and were not recomputed.
   - Status: confirmed, apart from item 30.
6. **Smaller items.**
   - The hybrid's .30 lexical floor: `router_scale.toml:48` (`hybrid_floor = 0.30`); `hybrid_scores` (lines 718-719) scores −2 below it. Confirmed.
   - The fly push fired on 99% of writes: KEYS DONE, pushed 9,901 of 10,000. Confirmed.
   - `summaries.npz` rows are in scoring order with no query ids: its 49 arrays are per arm (ids, top, s_own, s_partner, above_own, above_partner, exceed). Confirmed.
   - The bf16 tap error of .236 is checked only through the x2 scores: not checked.
   - Peak VRAM 21 GB, not 15: JSON 21.14. The compound word list has 220 words, not 250: `WORDS` has 220; the 250 is in the X14 sheet (Discrepancies, item 33). Confirmed.
   - x2-orth fails on the second-written member of a pair: at N = 24 its own hit is 44/44 on first members, 21/44 (.477) on second members and 8/8 on singles. Confirmed.
   - The predictions scorecard (13 met, 11 not met, 4 untested): not checked.
7. **Claim status, one seed** (registered): lexical supported on own hit and near lure, undecided on false route; every model-internal key as built (whitened on the last subword, fly, hybrid, x2-free, x2-orth) refuted for compound names; whitened on syllabic names suggestive (.029).
8. **The judge's reading** (registered, in short):
   - the router question is now conjunction, not separation; a key over the conjunction of all of a name's parts, read from the model's own activations, is the direct model-internal remedy; on CPU an L0 token-identity conjunction gives near lure .016 and alias about 0, so the layer and the scoring rule must be found;
   - the PI's constraint: a lexical name index is admitted only as scaffolding and as the registered ceiling control; the program's router must come from the model's activations; for descriptions and pronouns the model resolves the entity (a content key proposes and the conjunctive name key verifies, or the model names the entity first); X8 decides this on real cues.
   - The L0 figures were not checked.
9. **X14b, outlined** (registered before launch, once the router builder's sheet is in):
   - arms: lexical (ceiling control, its normaliser recorded); whitened last-subword (X14's arm, as a control); an ordered all-subword conjunctive key from the model's activations, scored as the minimum over parts, with layers L0, 2, 4, 8, 12, 16 and 20; two-stage (whitened proposes the top k, the conjunctive key verifies); an L0 token-identity conjunction;
   - cue classes, each with its own matched negatives: own; aliases (spaced, lower-case, snake); one-letter typos; recombination lures (part-sharing) and order swaps; unwritten near names (syllabic and compound); unwritten attribute; attribute-first; multi-entity; versioned names; unseen; descriptions and pronoun follow-ups are scored too;
   - design fixes: a random cluster split; α .005 against a .01 criterion, with ≥ 5,000 fact-free prompts per half, part-sharing names included; 4-5-syllable names; N = 10⁵ measured directly; query ids in every saved array; a fidelity check for every model-key arm; two new seeds;
   - GPU about 25-60 min per seed.
10. **GPU order:** the X11 dose calibration (running); the registered X11 runs if the dose shows learning; X14b once built and registered, filling the gap if X11 has to wait for a fix.

**C46. Amendment 80 (16:57:15): the X11 dose calibration fails its rule; the registered runs stay held** (entries 128 and 129).
1. **The two doses.**
   - Says: seed 13, 24 facts, lora-lures only, 6 epochs (198 steps), futility off; rate 1e-4 ran 16:19:08-16:36:07 and 5e-4 16:36:07-16:55:37, both exit 0; references (reworded) floor −6.4/−6.6/−6.2, ceiling 20.0/−7.7/−5.3, d′ 3.13; the table of losses, margins, yes-rates, d′ gaps, AUROC, swap − floor, para/infer/use, recall_all and perplexity per rate.
   - Raw: every figure in the table matches entries 128 and 129 (campaign times; the run markers are 16:19:15-16:36:06 and 16:36:16-16:55:36).
   - Status: confirmed.
2. **The registered rule's outcome.**
   - Says: neither rate moved the sentinel d′ gap above .1 by epoch 6; the sentinel read 0.000 [0, 0] at every step of both runs, and the final M0 d′ gap is ≤ .04 on both forms; so, under Amendment 78, the objective or the student is not learning discrimination, and the workshop diagnoses before any registered run; the registered X11 runs stay held, and no registered-seed data has been touched.
   - Raw: the final M0 d′ gaps are −.09, .04 (1e-4) and −.06, .00 (5e-4). The sentinel is 0.000 [0, 0] at 21 of 24 reads (1e-4) and 22 of 24 (5e-4); the other reads are .2299 [−.2747, .8229] (1e-4, step 152, epoch 4) and .1249 [−.1493, .9483] (1e-4 steps 168 and 192; 5e-4 steps 64 and 184) (Discrepancies, item 35). No registered-seed run directory (`V3/x11-s7`, `V3/x11-s11`) exists.
   - Status: recorded, with item 35.
3. **Descriptive statements** (one seed, 24 facts): at 5e-4 para .96, infer .88, recall_all .79; true and swap claims at the same margin (3.8 and 3.8, reworded) with swap AUROC .50; novel lures lower (1.7 reworded, 2.4 plain; yes-rate .79); perplexity ratio .983 and .995. Raw: all match entries 128-129. The amendment's interpretation paragraph is not entered.
4. **The sentinel is degenerate.**
   - Says: its d′ gap is exactly 0.000 [0, 0] throughout while the margins moved; a yes-rate d′ on 6 facts gives 0 whenever the student says yes to every true and every swap claim; a continuous sentinel (a paired margin, or AUROC on margins) is being built, and so is Amendment 78's futility rule (at least one epoch, no verdict on a degenerate interval).
   - Raw: as item 2 (Discrepancies, item 35).
   - Status: recorded.
5. **A cosmetic point:** both doses' `m0.md` headers say "running", because the M0 stage writes before the run's status is set; the numbers in them are final. Raw: true of both doses and of the smoke's `m0.md` (Discrepancies, item 34). Status: confirmed.
6. **Diagnosis before any registered X11 run:**
   - council round 8 (six advisors; reviews to `docs/reviews/2026-11-06-council8-*.md`; convened 16:48:43, see Reviews);
   - workshop diagnostics in `~/work/Experiments-diag`, read-only on the saved dose students: recall-then-judge under the student with the base model judging the student's recollection, against swap and novel lures; the student's verdict and reply on its own training claim rows; the context teacher's replies to every claim row; per-family losses, gradients at the claim positions, and teacher-minus-base KL per row;
   - the question as written: whether recall-then-judge recovers d′;
   - the replanned program follows the council, in Amendment 81.
   - Status: recorded. No diagnostic run is recorded in `V3/markers.log` at the 17:05 pass.
7. **Corrections to earlier amendments** (council 7 and this ledger), registered:
   - 28: X14's near pairs are 80% of the units, which is 88.7% of the memories (Discrepancies, item 28; C40, item 4);
   - 29: seed 7's T2 upper bound is .3955 (item 29; C41);
   - the seed-11 background rebuild took 238 s, and the B4-only run took 29.6 min (C40, items 1 and 5);
   - 30: lexical's own misses at 10⁴ are 6, not 4 (item 30; C45, item 5);
   - 31: ce-lora at the smoke's step 16 had done .58 of an epoch (item 31; entry 127);
   - 32: the X11 registration sheet's body still says +1 and the old claim form; the code uses +3 and the question-tag claim form (item 32; C42).
   - Status: each matches the ledger's figure. Item 33 (VRAM and the 250-word list) was already corrected in Amendment 79.

**Exp 18 Amendment 81 (17:08:16): council round 8 on X11; diagnosis, corrections and the replanned program** (sources: the six `2026-11-06-council8-*` reviews; entries 127-129). Checked on CPU against the three result JSONs, `prelim.jsonl`, `m0.md`, the run's `source/` snapshot and the plan and registration files (`SCR/v_c8.py`, `SCR/v_c8b.py`, one-liners). C47-C60 are its "Errors and corrections" 1-14, in order.

**C47. Correction 1, Amendment 78 (README ~1975-1979).**
- Says: "every margin" means the means. "The liberal shift predicted for lora-nolures" is wrong: the X11 sheet (line 105) predicted a d′ gap of .4-.8, and that prediction failed. The result is a margin compression.
- Raw: README line 1979 holds the sentence. Sheet line 105, lora-nolures row: "about the same hit rate, but c more liberal: d′ gap .4-.8 | ≥ .6 | worse than lora-lures by ≥ 1 logit on swap margin". lora-nolures: d′ gap −.02 reworded and .00 plain, para 0 (entry 127); mean margins by kind +.40, −.07, −1.88, −.90 reworded and +.56, −1.49, −.59, +2.63 plain.
- Status: recorded; noted in entry 127.

**C48. Correction 2, Amendment 78's rule "above .1 by epoch 6".**
- Says: the rule is met by noise point estimates, one fact crossing 0 at the bf16 step; its guard against degenerate intervals cannot be met with a yes-rate d′.
- Raw: the sentinel's observed values are 0, .1249 and .2299; each non-zero read has a negative lower bound (Discrepancies, item 35). Whether each is one fact crossing 0 was not checked (the prelim reads keep summaries only).
- Status: recorded.

**C49. Correction 3, Amendment 80 (ledger discrepancy 35).**
- Says: the sentinel was not 0.000 at every step: 5 of 48 reads were .12-.23 (1e-4 at steps 152, 168 and 192; 5e-4 at steps 64 and 184), all with negative lower bounds. "The rate raises recall and the yes-bias together" should read "recall and the margin compression together".
- Raw: the five reads match entries 128-129. README line 2074 (Amendment 80) holds the replaced sentence; the ledger had not entered it (C46, item 3).
- Status: discrepancy 35 corrected.

**C50. Correction 4, the sentinel d′ is degenerate by construction** (m0.py:238-246, 331-338).
- Says: yes is margin > 0; the floor's yes-counts on true and swap claims are equal in every sentinel pair, so for a student that ignores the value d′ is 0 in every resample. The lure-inflation sentinel has a half-width of about 10 logits on 3 pairs and never fired, although the full read is +10.3 [8.1, 12.5] at 5e-4. Neither sentinel rule works.
- Raw: m0.py 239: "yes = margin > 0, log-linear corrected"; `_dgap` (331-333) calls `dprime` on true against swap for arm and floor. The floor's reworded yes-counts per sentinel pair: pair 0/12, one on true claims (fact 12) and one on swap claims (fact 0); pairs 1/13 and 2/14, none. The lure-inflation intervals and the full read match entry 129 (lower bounds −9.12 to +.60).
- Status: confirmed as far as checked.

**C51. Correction 5, every margin except s_full-exact's is read in bf16** (x11_consolidate.toml ~184).
- Says: that makes each margin a multiple of .25 logit, coarser than the students' paired gaps, and exact-zero margins score "no".
- Raw: toml line 184 is `fp32_logits = true` (the s_full-exact stage); qwen3.py 281: "no bf16 rounding of the logits (steps of .25 near 30)". Multiples of .25: the floor and ceiling 144 of 144 in all three runs, the 1e-4 student 144 of 144; the 5e-4 student 77 of 144 and lora-nolures 72 of 144. All are multiples of .125 (Discrepancies, item 36). Exact zeros: floor 2, ceiling 1, 1e-4 student 6, 5e-4 student 0, lora-nolures 4.
- Status: confirmed in part (item 36).

**C52. Correction 6, one registration prediction cannot come true.**
- Says: the X11 sheet (lines 105 and 109), the program (line 169), the literature check (line 76) and x11_consolidate.toml (line 26) predict that invented-lure rows lower the swap margin; those rows can move only novel-lure margins. The sheet's falsifier (line 86) would declare the weights path falsified for a student with para .96 and a novel gap of .55.
- Raw: sheet 105 and 109 and toml 26 hold the cited text (council round 8, review 3, above); program 169 ("a LoRA without lure rows, which isolates what the rows do") and litcheck 76 ("That ablation shows that the rows, not the parameterisation, carry lure rejection") do not name the swap margin. Sheet 86: "It holds if every student either has a d′ gap under .2 on both forms or fails the lure condition." The 5e-4 student: d′ gaps −.06 and .00, para .958, novel AUROC gap .550 reworded.
- Status: recorded.

**C53. Correction 7, lure non-inferiority against the floor measures the entity shift.**
- Says: the floor's −6.6 on swap lures is ignorance, not rejection; report non-inferiority against the ceiling as well.
- Raw: the floor's reworded margins are −6.4 / −6.6 / −6.2, the ceiling's 20.0 / −7.7 / −5.3 (entries 128-129).
- Status: recorded.

**C54. Correction 8, recall_all reads a trained cue** (events.py 121-122, readouts.py 265).
- Says: it measures trained-frame recall; para and infer are the held-out reads.
- Raw: events.py 121 `CUE = "What do you know about {a}?"`, 122 `BATTERY_ASKS = ("What do you know about {a}?", ...)`; readouts.py 265 builds the item with label "trained_cue".
- Status: confirmed; entries 128-129 now carry the label.

**C55. Correction 9, the "unseen" negatives are built from the written names' parts** (names.py 20-25, 88, 115).
- Says: 18 of 24 share a part with a written name.
- Raw: names.py 20-26 hold `HEADS` and `TAILS`, 88 `_NAMES = [h + t for h in HEADS for t in TAILS]`, 115 `entity()` returns head + tail. The compiler's count is 19 of 24 (Discrepancies, item 37).
- Status: confirmed in part (item 37).

**C56. Correction 10, the `known` read reports p_true,** which saturates and cannot show a compression.
- Raw: `nondestructive.known` holds `p_true_base` and `p_true` for true and false known facts, and `accuracy` (both doses: 1.0, 0.0 and 1.0); general.py 377-381 builds it.
- Status: confirmed.

**C57. Correction 11, `LowRankAdapter.load` (adapter.py:146) cannot read save_student files.**
- Says: they nest the adapter under "adapter" (consolidate.py:539).
- Raw: adapter.py 146-151 reads `s["layers"]`, `s["targets"]`, `s["rank"]`, `s["alpha"]`, `s["name"]` at the top level; consolidate.py 539 saves `st.state()`, and `Student.state` (171-174) stores the adapter under "adapter". CAMPAIGN.md 17:15:41 lists "adapter load (nested)" among the diag copy's fixes.
- Status: confirmed.

**C58. Correction 12, `m0.md` prints zero-width intervals as if they were precise.**
- Says: at 5e-4, d′ 0.00 [0, 0] and c −2.05 [−2.05, −2.05]; the ceiling's d′ upper bound of 4.23 exceeds the 4.11 attainable at 24 facts.
- Raw: `V3/x11-dose-5e-4/m0.md` lines 12 and 21 (lora-lures) and line 10 (ceiling 3.13 [2.38, 4.23]). With 24 facts the log-linear rates lie in [.02, .98], so d′ ≤ 2 × 2.054 = 4.108.
- Status: confirmed.

**C59. Correction 13, Amendment 78 and ledger entry 128 omit the negatives read.**
- Raw: true at the 17:05 pass. Entries 128 and 129 now carry it.
- Status: corrected in the ledger.

**C60. Correction 14, the council brief said the 5e-4 sentinel was 0 through step 88; step 64 read .125.**
- Raw: `V3/evidence-20261106/council8/BRIEF.md` line 39: "0 [0, 0] through step 88, and lure_ni rose 6.5 -> 7.8."; `prelim.jsonl` (5e-4) step 64: .1249 [−.1493, .9483].
- Status: confirmed.

**C61. Amendment 81's descriptive statements ("What the students learned") and the checkable facts of its diagnosis** (seed 13, 24 facts).
- Recall: at 5e-4 para gives the own value 23 of 24 and the partner's 0 of 24. Raw: matches.
- Value familiarity, 5e-4: novel AUROC gap .55 [.35, .78] reworded and .57 [.28, .85] plain; swap − novel +2.06 against the floor's −.41; d′ against novel lures 1.28 against the ceiling's 2.70. Raw: points .550, .568, 2.057, −.406 match; 1.28 and 2.70 match; intervals not recomputed.
- No binding:
  - "The swap AUROC gap closed has upper bounds of .14-.16 at both doses." The stats review prints .14 (1e-4 reworded), .09 (5e-4 reworded) and .16 (5e-4 plain), and no interval for 1e-4 plain. Not recomputed.
  - Paired true − swap .01, also on the 19 recalled facts, against the ceiling's ~28. Raw: .005 and .007; ceiling 27.75 reworded (34.25 plain).
  - The 1e-4 decomposition: uniform +6.42, value familiarity +.64, interaction +0.000, the ceiling's 13.8. Raw: matches (council round 8, review 3, above).
- No entity gating: unseen names are given a stored value .67 (1e-4) and .79 (5e-4), "mostly the kind's most common one"; floor and ceiling 0; the "do you have a memory about X" margin moved equally for written and never-written names (AUROC .54). Raw: .6667 and .7917; floor and ceiling 0; the reply counts are in entries 128-129; whether each is the kind's most common value was not established. AUROC .5434 at 1e-4 and .7335 at 5e-4.
- Compression:
  - "Student margins fit .15-.25 × the floor's, plus a constant (r .58-.96)." Raw: lora-nolures and the 1e-4 student give b .152-.263 and r .577-.960; the 5e-4 student gives b .211 (r .523) and −.005 (r −.014) (Discrepancies, item 38).
  - Plain assay +9.1 → +2.8-4.2. Raw: the floor's true margin +9.12; lora-nolures +2.81, 1e-4 +4.21.
  - Present by step 8 in every LoRA arm of the smoke, CE included, and absent in pkm. Raw: lure_ni at step 8, 5.52, 5.56, 5.63 and .04 (pkm-smf).
  - First-reply-token KL .74-2.1 nats. Raw: .7389, 2.1021 and 1.79 (lora-nolures).
  - "Recognition-psych reads 1e-4 as a criterion shift … the judge takes compression": the amendment's reading; not entered.
- Where the update lands: about 1.7× per layer at L24-35 against L8-15; alignment with stored-value tokens 3.4× a random-token baseline late and 1.0× at L0-15; no layer writes along True − False. Raw: 1.736 (from `wdelta.log`); 3.53× at L24-35 with the compiler's token set; the L0-15 figure and the True − False test not recomputed; which dose's `lora-lures.pt` the script read is not recorded (its path is an argument).
- Diagnosis, checkable facts:
  - 1: the training lures are values held by no event of the pool and never a read lure (consolidate.py 238-260, `lure_values`). The Lean statements (an additive scorer fits invented-lure rows; equal mean margins on a cross design; the 4(log 2 − L̄) bound) are in `Council8.lean`; no `sorry`; not compiled by the compiler.
  - 2: "one position, in 2 of 11 rows": 216 recall rows, 24 true-claim and 24 lure-claim rows, 11 per fact. The .4% share was not recomputed. "A loss of .37-.45": the final epoch-mean losses are .371 (5e-4) and .450 (1e-4).
  - 3: events.py 142-145: all four claim templates put `{v}` before `{a}`.
  - 4 and 5: not checked beyond the figures above; the cited papers were not opened by the compiler.
- The paragraph after the diagnosis ("So the four-interfaces reading survives …") is the amendment's reading; not entered.

**C62. Amendment 81's decisions, X11-P0, X11b, X11c, M0.1 and the replanned program** (as registered; outlines).
1. **The judge's decision.** X11 as registered is withdrawn, not run; all six advisors concur. Seeds 7 and 11 are untouched and stay reserved for confirming the revised design. Recorded as written: "The weights path is not falsified … Whether binding can be consolidated into weights at all is the question X11b asks." Raw: no `V3/x11-s7` or `V3/x11-s11` directory exists at 17:16.
2. **Phase 0 (X11-P0).** Read-only, on the two saved dose students, fp32, about 15 GPU-min (the workshop's diagnostic spec).
   - Reads: the five-value claim battery (true; the fact's own trained lure; a fresh invented value; the swap partner's value; another stored value of the kind), in the trained tag form and both read forms, decomposed from the floor into a uniform shift, value familiarity and binding, over all facts and over the recalled facts; claims about unseen and near names (the global-shift index); the judgment readout (recall-then-judge), split by whether the recollection holds the gold value; the probability mass at the verdict position on True/False and on Yes/No; the training KL split into pre-entity, post-entity and reply positions and at the verdict token; the teacher's replies to every claim row.
   - Readings fixed in advance: binding about 0 in the tag form too → the shortcut is confirmed; binding positive in the tag form and 0 in the read forms → form transfer is the cause; judgment closes ≥ .5 of the d′ gap on recalled facts → verification from weights works through recall-to-reject.
   - Launch: campaign `x11-phase0-START` 17:15:34 (`V3/chain_a81.sh`, `V3/specs/x11_phase0.toml`, `V3/x11-phase0/`, `V3/x11-phase0.out`; PID 2868645, 16,772 MiB on the GPU at 17:16). Running at the last read; to be entered when it ends. (Ended 17:28:25, exit 0; entry 130.)
3. **X11b, the pilot.** Seed 13, unscored, 24 facts, rate 5e-4, 6 epochs, fp32 reads; registered by its own sheet before launch (none in `docs/plans/` at 17:16); about 90-100 GPU-min.
   - Arms: a0, the registered lora-lures (the saved 5e-4 student, read again, no training); a1, five changes together (recombination lures: a permutation of other stored values of the same kind, never the read's swap partner and never a read lure; a separate verdict-token KL term, weight about 1; KL only from the entity mention on; three claim forms, in both word orders; rows on unwritten codenames, anchored to the base); a2, a1 with invented lures in place of recombination lures; a3, a1 with recall-first replies under a new instruction that leaks no read sentence; a4, a1 plus 24 disjoint practice facts trained in the read formats; c4, the practice facts alone (the leak control); a5, a1 with the attention-output term off.
   - Promotion to seeds 7 and 11 (the surviving arm with a0, about 2-2.5 h each) requires all of: a swap AUROC gap closed ≥ .3, lower bound > 0, on held-out swap reads; unseen-entity intrusion ≤ .2; para ≥ .8; perplexity ratio ≤ 1.02; the first-reply-token KL gate.
   - Falsifier (of residual-stream consolidation as built): an arm fits its own trained recombination rows (tag form, true − own lure ≥ 2 logits), yet its swap-read binding upper bound stays below .2, and judgment closes less than .3 with recall ≥ .6. Then consolidation moves to K/V space (X11c).
4. **X11c, kv-consol,** built in parallel, literature check first: a per-memory code, addressed by product keys, feeds a shared low-rank decoder that emits k = 4 K/V slots per layer, read by the model's own attention through X2's machinery; stage 1 regresses onto X2's slots, stage 2 is end-to-end KL; content enters at L0-19; a noise-fidelity curve on X2's slots first sets the reconstruction target. The plan's table adds: controls lora (residual), X2 fast slots and the floor; pass d′ gap ≥ .5 with lure non-inferiority, inside the noise-fidelity bound; falsifier inside the bound with a gap < .3; GPU build plus about 1.5-2 h per seed.
5. **M0.1, the measurement standard from here** (added to Amendment 73's M0):
   - fp32 logits for every margin;
   - verification by lure kind: swap and other-stored lures (binding), novel lures (familiarity), the own trained lure (fit); a paired 2AFC on margins and the AUROC gap closed, beside the yes-rate d′ gap; zero-width intervals flagged;
   - judgment (recall-then-judge) co-primary, split by recall hit;
   - entity gating: a global-shift index (unseen- and near-entity claim margins against the floor's) and in-domain intrusion with a cap;
   - lure non-inferiority against the ceiling, beside the floor;
   - the first-reply-token KL on unrelated prompts becomes a gate;
   - recall_all labelled trained-cue recall; para and infer the held-out reads;
   - unseen negatives that share no part with a written name, beside the part-sharing ones;
   - sentinels: 24 facts in fp32, read by the AUROC gap; no judgment when the bootstrap SD is 0 or with fewer than 12 clusters; futility only when the swap gap, the novel gap and recall all fail, from one epoch on, with patience 2; the futility rule's false-futility rate checked on CPU first.
6. **The replanned program** (also in the plan file): (1) X11 Phase 0, now (~15 min); (2) the X11b pilot (~90-100 min), then its survivor on seeds 7 and 11; (3) X14b, once registered, can interleave (~25-60 min per seed); (4) the X11c pilot, once built and literature-checked; (5) X12, then X13 (W4), then X15, then X16; X15 adds the global-shift index and a margin-based `known` read; (6) X16's division of labour is an explicit question: weights carry recall and familiarity, the fast K/V store recollection (binding) and verification, a reinstatement path (recall-to-reject) connects them; X11b and X11c decide whether the slow store can verify on its own.
   - Raw: the plan section (line 195) gives the same arms, pass and stop rules and GPU times; its diagnosis line gives the swap gap's upper bound as "≤ .16".

**C63. Amendment 82 (17:31:45): the Phase 0 results and the judge's reading** (entry 130). Checked against `probe.json`, `probe.md`, `teacher_rows.json` and `x11_phase0-s13.json`.
1. **"The shortcut is confirmed."**
   - Says: tag-form binding −.09 [−.61, .48] (5e-4) and −.07 [−.57, .44] (1e-4); swap-only binding −.02 and −.01; at 5e-4 true − own trained lure +4.36 [3.30, 5.44] and value familiarity +2.73 [1.39, 4.01].
   - Raw: all match the battery's all-facts rows.
2. **"The tag form's training targets acquiesce."**
   - Says: the context teacher said yes to .583 of the tag-form lure claims; "when it did say no, it named the gold value .25 of the time"; yes to every true claim. "The base model says yes to every tag claim, lures included." At 5e-4 the student says yes to .625 of its own lure claims; its verdict KL on lure rows is .18 against the teacher, against 1.68 for the base.
   - Raw: .583 (14 of 24), true 24 of 24, .625 (15 of 24), .1816 and 1.6758 match. The .25 is the share of all 24 lure replies that name the gold; the teacher said no to 10, and 6 of those 10 name the gold. The base says yes to 24 of 24 lure claims and 23 of 24 true claims (Discrepancies, item 39).
3. **"The global shift lives in the True/False forms."**
   - Says: the unseen-entity claim margin minus the floor's is +8.3 to +9.3 at 5e-4 in the True/False forms, and −.79 in the tag form.
   - Raw: tag_tf +8.31, reworded +9.34, plain +5.95 [1.21, 10.44], tag −.79 (Discrepancies, item 40).
4. **"Recall-to-reject works whenever the recollection holds the gold value."**
   - Says: on those facts (7 at 1e-4, 8 at 5e-4), against swap lures, the table of recall-then-judge d′, base-judged d′ and single-pass asked d′ (0.00); the ceiling's d′ 2.70 plain and 3.13 reworded; paired margins 10-28 logits when the student judges, 35-42 when the base judges, the ceiling's 28-34; "When the recollection lacks the gold value (16-17 facts), every d′ is about 0."
   - Raw: every figure in the table matches `judgment_by_recollection` (entry 130). Paired margins on swap lures: student 28.06, 27.36, 11.24, 10.32; base 41.64, 37.51, 38.98, 34.95; ceiling 27.80 reworded and 34.22 plain; ceiling asked d′ 2.6971 plain and 3.1341 reworded. Facts without the gold: 17 (1e-4) and 16 (5e-4); their d′ against swap lures range .00 to .51 (student) and .00 to .36 (base); against novel lures, up to .84 (5e-4, reworded, student).
   - The amendment applies Amendment 81's fixed reading: "verification from weights works through recall-to-reject on recalled facts".
5. **"The bottleneck is the recall cue."**
   - Says: the general cue (up to 64 tokens) names the gold value .29 [.06, .57] at 1e-4 and .33 [.10, .61] at 5e-4; para reaches .96 at 5e-4.
   - Raw: .2917 [.0577, .5724] and .3333 match; the spec's `recall_new` is 64; para .958 (entry 129).
6. **The judge's reading** ("The weights hold the value and the frozen comparator verifies it, once the value is reinstated in context", and the rest of that paragraph): recorded as the amendment's reading; not entered. X11b keeps both questions: single-pass binding with familiar lures and teacher-correct targets, and reliable recall-to-reject with a trained, attribute-cued recall.

**C64. Amendment 82: additions to X11b** (sent to the workshop).
- A teacher-quality gate: every trained claim form must have the context teacher reject at least .9 of lure claims, measured before training. Raw: the tag form's rejection rate is 10 of 24, .417 ("fails at .42").
- a3's recall-first replies are attribute-cued.
- Every arm gets the judgment read with both cues.
- Raw: the Phase 0b snapshot carries `x11b.py` and `specs/x11b_pilot.toml` (entry 131); no X11b registration sheet is in `docs/plans/` at 17:34.

**C65. Amendment 82: Phase 0b, registered at launch** (entry 131).
- Launched 17:31:01 (`V3/specs/x11_phase0b.toml`, `chain_a82.sh`, frozen snapshot `~/work/Experiments-p0b`). It repeats Phase 0's judgment read with the recollection cued by the attribute question (cue "para", up to 128 tokens), with no battery and no claim fit.
- Prediction: at 5e-4 the recollection names the gold value in at least .8 of facts, and recall-then-judge closes at least .5 of the ceiling's swap d′ over all facts.
- Falsifier of the cue account: the recollection hit rate stays below .5.
- Raw: the spec and chain hold the stated cue, token budget and stages. Note: the amendment's time (17:31:45) is after the launch (17:31:01).

**C66. Amendment 82: X14b registered; the admissibility reading** (entry 132).
- Sheet `~/work/Experiments-dev-router/X14b-REGISTRATION.md` (17:15:35). Code `router_x14b.py` (sha256 d7002f4a…), spec `specs/x14b/router_x14b.toml` (e3e2897e…), tests (3fba70e6…; "19 pass on CPU"). Raw: the three hashes match the files; the tests were not run by the compiler.
- Design as stated: N = 10⁵, measured directly, on seeds 17 and 19, with zero overlap with earlier words (asserted); arms lexical, tokid, whitened, conj-L{0, 2, 4, 8, 12, 16, 20} (the min over ordered parts) and verify-Lℓ; 13 cue classes with matched twins; a random cluster split for calibration and test; α .005; the core and full pass rules, the layer-choice rule, the falsifier stop at 10⁴, fidelity gates and the predictions as in the sheet. Raw: the spec has seed 17, n 100,000, the ladder 10³-10⁵, conj layers 0-20 as listed, alpha .005; the cue classes, overlap assertion and pass rules were not checked.
- The lead's admissibility reading (the sheet's §6, line 220, leaves it to the amendment): conj-L0, like tokid, is counted as a token-identity ceiling control, beside lexical; the model-key claims are judged on conj and verify at ℓ ≥ 2 (`conj_beyond_L0`, `verify_beyond_L0`). Raw: sheet line 220 names both readings and the two report fields.
- GPU order: Phase 0b (~10 min), X14b seed 17 (50-85 min, peak 18-24 GB), then X11b once built; X14b seed 19 follows, or interleaves.

**C67. Amendment 82: corrections 36-38** (ledger discrepancies 36-38).
- 36: Amendment 81's "every margin is a multiple of .25" holds for the floor, the ceiling and the 1e-4 student only; 5e-4 77 of 144, lora-nolures 72 of 144; all are multiples of .125. Raw: matches item 36.
- 37: the part-sharing unseen names are 19 of 24, not 18. Raw: matches item 37. The amendment's "(9, 10 and 5 by kind)" groups by kind; item 37's groups are by name parts shared (Discrepancies, item 41).
- 38: the compression fit does not hold at 5e-4 (b .21, r .52; plain b −.005); mechinterp's written-name recognition −1.25 is −1.51 by the ledger's mean. Raw: matches item 38 and council round 8, review 6.
- Status: discrepancies 36-38 corrected.

**C68. Amendment 83 (17:37:48): the Phase 0b result; the X11b judgment read** (entry 131).
1. **The Phase 0b table** (cue "para", up to 128 tokens):
   - Says: recollection names the gold value .50 [.22, .78] (1e-4) and .96 [.86, 1.00] (5e-4); recall-then-judge d′ against swap lures, plain / reworded, .41 [−.05, 1.20] / .97 [.26, 1.97] and .97 [−.12, 1.72] / .97 [−.12, 1.46]; the base judging the recollection .31 / .34 and 1.05 [.33, 1.96] / 1.28 [.71, 1.69]. At 5e-4 the student says yes to .87 of swap lures with the recollection in context; the ceiling's d′ is 2.70 / 3.13.
   - Raw: every figure matches `probe.md` and `probe.json` (swap yes-rate .875 on both forms; ceiling 2.6971 and 3.1341).
2. **Against Amendment 82's predictions:**
   - Says: hit rate ≥ .8: met. Recall-then-judge closes ≥ .5 of the ceiling's swap d′: not met (.36 and .31 with the student judging, .39 and .41 with the base). The falsifier (hit rate below .5): not met.
   - Raw: .9583 ≥ .8; .9734/2.6971 = .361, .9734/3.1341 = .311, 1.0488/2.6971 = .389, 1.2816/3.1341 = .409; .9583 is not below .5. The 1e-4 hit rate is .50.
3. **The recollection texts:**
   - Says: under the attribute cue the recollection is the bare value ("Malik.", "In the pottery_suite folder.", "Buffer tambour."), holding no entity and no relation; Phase 0's general cue gave full sentences ("Heronstead is a service managed by Malik."); with those holding the gold value, recall-then-judge reached d′ 1.6-3.1 (Amendment 82).
   - Raw: the three quoted rows are 5e-4 facts 2, 0 and 3 (all hits); the Phase 0 row is 5e-4 (and 1e-4) fact 2. The entity's name appears in 0 of 24 para-cue recollections at 5e-4 and 24 of 24 general-cue ones (entry 131). 1.59-3.07 on gold-recollected facts (entry 130).
   - "The reading" (recall-to-reject needs the recalled binding in context; a self-cued trace would hold both): the amendment's reading; not entered.
4. **The fixed read, registered for X11b** (every arm, a0 included): judgment with three recollection notes: (1) general, "What do you know about X?", up to 64 tokens; (2) para, the bare answer (as in Phase 0b); (3) para-QA, the attribute question followed by the student's own answer, as the note.
5. **Prediction for a0** (the 5e-4 student): para-QA closes ≥ .5 of the ceiling's swap d′ over all facts, with a recollection hit rate ≥ .9.
6. "X14b seed 17 started 17:37:05 (chain_a82b.sh). X11b runs after it." Raw: the start matches; X14b stopped at its fidelity gate at 17:38:17 (entry 132), which the amendment (17:37:48) predates.

**C69. Amendment 84 (18:42:49): X11b registered; the lead's choices on the sheet's flags; a second promotion route** (entry 133).
- Registration: `REPO/docs/plans/2026-11-06-X11b-REGISTRATION.md` (sha256 9c2019fbbc048f51…), copied from the workshop. Code: x11b.py (22779be783301114…), consolidate.py (eadd63878b812839…), spec specs/x11b_pilot.toml (e054c21d13056d4f…). It runs from the frozen snapshot `~/work/Experiments-x11b`. Raw: all four hashes match the files (the sheet in `docs/plans/`, the code and spec in the snapshot, the code in the run's `source/`).
- Checks as stated: the CPU dry run is clean; the tiny end-to-end pilot and test_x11b pass; the rest of the CPU suite was still running at launch. Raw: not run by the compiler; a pytest process (`-k not x11b_pil…`) was running at 18:46.
- Design as stated: the teacher-quality gate first (a form must have the teacher accept ≥ .9 of true claims and reject ≥ .9 of lure claims, in both word orders; fewer than three passing forms stop the run); then a0, a1, a3, a2, a4 with c4, and a5; each arm writes its M0.1 summary as its read ends; judgment with three notes; the sheet's sentinels and futility rule, whose CPU simulation shows 0 false futility in every learning scenario; GPU about 150 min (130-170). Raw: the spec's gate thresholds (.9, .9), `need` 3, candidates and order match; the futility simulation was not checked.
- The lead's choices: the first-reply-token KL gate is .1 nats (`kl_first_max` .1 in the spec); the futility rule is judged on intervals; fit is read in the first gated (trained) form and the falsifier's judgment note is para-QA; a3's restatement check is lexical.
- The second promotion route, "verification by recall-to-reject", added before launch: para-QA judgment closes ≥ .5 of the ceiling's swap d′ on both forms, with lower bound > 0; recollection hit rate ≥ .9; intrusion ≤ .2 on part-free and part-sharing unseen names; para ≥ .8, perplexity ratio ≤ 1.02 and first-token KL ≤ .1. The single-pass route stays as registered (swap AUROC gap closed ≥ .3). Raw: campaign 18:45:32 says the route is built as `x11b.promotion_recall`, applied post hoc.

**C70. Amendment 84: the X14b seed-17 abort; the chain END markers** (entry 132).
- Says: stopped at its fidelity gate (17:38:17, RuntimeError, before any routing read); verify-L0 (.029) and verify-L2 (.025) exceed the .02 score limit, and verify top-1 agreement is .79 against .98; taps, keys, conj (L0 2.5e-5), whitened (.012), lexical and tokid passed. Raw: matches entry 132 (verify_agree_min .791667, 15 of 72 queries).
- The lead's reading of router_x14b.py ~1997-2003 (each verify path takes its own top 8 from its own whitened scores, so whitened's .012 difference swaps candidates near the cut): the amendment's reading; Amendment 85 reports the builder's check (C72). Not checked by the compiler; the file has since been revised.
- The END markers: every END marker printed `$?` after `$(date)`; the command substitution resets `$?`, so "x14b-router-s17-END 0" is false. Every earlier run's outcome was checked against its own result file, and none was a hidden failure. From chain_a84 on, chains capture the exit code first. The lead's watch on seed 17 started after the abort and missed it.
  - Raw: the pattern is in `chain_a74.sh`, `chain_a78.sh`, `chain_a81.sh`, `chain_a82.sh`, `chain_a82b.sh`, `x2_chain.sh`, `x2_chain_a69.sh` and `x2_chain_a72.sh`; `chain_a84.sh` and `chain_a85.sh` store `rc=$?` first. Reproduced in bash (`false; echo "$(date -Iseconds) END $?"` prints 0).
  - Raw: in this ledger, campaign "-END 0" markers from those chains do not record exit codes. For entries 128-131 the runs' own markers end with `-END 0` and their result files have `status` "done"; the compiler did not re-check every earlier chain run.

**C71. Amendment 84: corrections 39-41** (ledger discrepancies 39-41).
- 39: Amendment 82's ".25 named the gold when it said no" is over all 24 lure replies; 6 of the 10 "no" replies name the gold value. The base said yes to 23 of 24 true tag claims. The teacher's acquiescence to tag-form lures by kind: path 6/6, reason 6/6, owner 0/6, assay 2/6 yes. Raw: matches item 39 and entry 130.
- 40: the plain form's unseen shift is +5.95 [1.21, 10.44]. Raw: matches item 40.
- 41: "9, 10 and 5" are groups by the name parts shared, not by kind. Raw: matches item 41.
- Status: discrepancies 39-41 corrected.

**C72. Amendment 85 (18:43:44): the X14b fidelity check, revised before relaunch** (entries 132 and 134).
- The builder's CPU rebuild (as stated; the compiler located no rebuild output and did not recompute): the real 8B in fp32 on CPU, the same 64 memories and 72 queries, all 7 layers. With identical proposals verify's top-1 can differ by at most the conj error (≤ 1.2e-4 at L0, .0018 at L2); the median gap between the 8th and 9th whitened scores is .004, below whitened's .012 error on 63 of 72 queries; perturbing each whitened score by ≤ .006-.012 flips verify's top-1 on 14-19 queries at L0, against the 15 observed; the flips fall on attribute-first 4/4, description 4/4, unseen syllabic 5/8, swap 3/4, typo 2/4, alias 1/5, never on own, attr, variant or near. Raw: 15 of 72 observed matches entry 132.
- The revised check: router_x14b.py (2c2d8766b2b37103…, 18:41:34), tests (6a4ae88b21b4a236…, 18:40:49; "21 X14b and 16 router_scale tests pass"), sheet (f0f5aff6d2dde79d…, 18:42:35, §7 note); spec unchanged (e3e2897e…). Raw: all four hashes match; the tests were not run by the compiler; the relaunch's `argv.json` carries `source_sha256` 2c2d8766….
  - Gated: verify re-rank fidelity on identical proposals (summarize_verify(Wb, Cb) against summarize_verify(Wb, Cr); max |Δ| ≤ .02, top-1 agreement ≥ .98) and 0 mismatches against a direct-loop verify_reference.
  - Reported, not gated: proposal instability ((Wr, Cr) against (Wb, Cr): top-1 agreement, top-8 differences and their Jaccard, by class).
  - Ties go to the lower memory index in every top-k; the fidelity score arrays are saved, with a per-class tied rate. Every other threshold is unchanged; the proposal set stays at the top 8.
- The lead's settings, fixed before any routing read: (1) `fidelity.verify_agree_tol = .02`: a different pick agrees if its reference score is within .02 of the reference's own pick; (2) ties in routing are scored tie-strict: the own hit, near-partner and multi rates count a target tied at top-1 with another memory as not a hit, and for the near-partner cue a tie counts as opening the partner; the index-ordered and tied rates are reported beside them, from the saved top-k arrays; lure and false-route rates are unaffected.
- The relaunch: `chain_a85.sh`, queued after X11b (the two need more memory together than the card has); seed 17, then seed 19, with `--set fidelity.verify_agree_tol=0.02`; a fidelity abort stops that seed's chain step and is recorded, and is not relaunched without an amendment. Raw: the chain matches (entry 134); it started seed 17 at 18:45:59, after `x11b-pilot-END`.

**C73. Amendment 86 (19:05:17): X11b's teacher gate judged per word order; relaunch after X14b seed 17** (entries 133-135).
- The first launch's gate table and practice rows (reject .79 plain, .56 reworded). Raw: match entry 133 (.7917, .5625), rounded.
- "The finding" (the teacher verifies reliably only with the entity first; the read sentences mixed): the amendment's reading; not entered.
- The revision (the sheet's Addendum; sheet hash 09f5a262399d5038…): (1) the gate per (form, word order) pair on a1's recombination lures, allowed at accept ≥ .9 and reject ≥ .9, the first three allowed pairs in candidate order chosen, fewer than three stopping the run; "on the first launch's numbers, that picks claim.e, verify.e and check.e"; one surviving word order is allowed and recorded; (2) a2 trains exactly a1's pairs, its invented-lure numbers recorded, not gated; (3) a3 gated on the same pairs with restatement ≥ .9, a failure ending only a3; (4) a4 and c4 dropped; (5) everything else unchanged (order a0, a1, a3, a2, a5; reads, M0.1, sentinels, futility; falsifier, predictions and both promotion routes, the recall-to-reject route printed natively). Raw: the sheet's hash matches; on entry 133's numbers only claim.e, verify.e and check.e reach both .9 thresholds among the recombination pairs; the spec has `skip_arms = ["a4", "c4"]`; the m01 table prints both routes (entry 135).
- Code: x11b.py ea606565a848e305, consolidate.py 0a5cd0796da360f2, spec 66fffdf2f39ccf31, x11_probe.py 58160b9e5f7b44c8, readouts.py 6c52f0dc119b6720, runner.py f0770af6ebc9cf51, m0.py 0b3c368ab91fa5db; frozen snapshot `~/work/Experiments-x11b-a86`. Raw: all seven match the run's `source/` and `argv.json` (entry 135).
- Checks as stated: dry run clean (1,728 candidate rows, 0 leakage errors); the tiny pilot and test_x11b (34) pass; targeted suites (60) pass; the full CPU suite before these edits: 195 passed, 2 failures stated as not real. About 110 GPU-min (95-125). Raw: not run by the compiler; the run's gate reports 1,728 rows and 0 leakage errors.
- GPU order: X14b seed 17 passed its revised fidelity gate (18:47:34) and "should end around 19:40"; X11b next, then seed 19; chain_a85 told to skip seed 19 (STOP_CHAIN); chain_a86 runs X11b, then seed 19. Raw: fidelity ok at 18:47:34; seed 17 ended 20:01:37 (run) and 20:01:40 (campaign); STOP_CHAIN 19:04:39; chain_a86 started X11b at 20:01:50. chain_a86 checks for `V3/HOLD_X14B_S19` before seed 19; the file exists (20:07:29; entry 134).
- Correction: the `$?` bug was in eight earlier chain scripts, not only chain_a82b; every affected run's outcome was checked and none hid a failure. Raw: matches C70's list of eight scripts.

**C74. Amendment 87 (21:11:45): X14b seed 17 and X11b results; X11c registered and launched; council 9 convened** (entries 134-136).
- Records, X14b seed 17: ended 20:01:37, chain `END rc=0` 20:01:40. Index-ordered: core passes for lexical, conj-L0, conj-L8, verify-L0 and verify-L8; full fails for all 17 arms, "because every name-free read is 0"; L8 in all four sweeps. Raw: matches entry 134, except the name-free clause (discrepancy 42).
- Records, tie-strict: from `verdict-tiestrict.{json,md}`, by `tiestrict.py` (sha256 `8a18a45cc27974fe…`), kept at `evidence-20261106/x14b/tiestrict.py`; its index-ordered rates reproduce the run's JSON. At 10^5 conj-L8 fails core (strict own .945, index .972; near-partner .061); verify-L8 passes core, strict own .961 [.956], dev strict own .939, not selected; the rule selects L0, and beyond L0 selects L2, which fails near-syllabic. 539 of conj-L8's 544 tied own cues are versioned target+partner. Raw: the file and hash match (`V3/evidence-20261106/x14b/tiestrict.py`, 20:05:59); the figures match entry 134 and the json (verify-L8 strict lower bound .9556; dev L8 .9388). "L0, a token-identity control that is inadmissible under Amendment 82" and the tie mechanism: as stated; not checked.
- Records, seed 19: held (`HOLD_X14B_S19`, 20:07:29); chain_a86 recorded the hold at 21:09:29; council 9 decides between replicating seed 19 and revising the key first. Raw: the file time and marker match (entry 134).
- Records, X11b: ended 21:09:28, rc 0; gate chose claim.e, verify.e, check.e; a3 failed its gate (20:04), arm ended 20:33:12 (`teacher-gate`, end_arm); the M0.1 rows (rounded); no arm promotes on either route; Amendment 83's a0 prediction met; the Negation Neglect prediction holds for a1 (−.33 to −.62 on every form), and a1's own-lure yes is 0 on every form; verdict-term loss at the last step a1 .55, a5 .70, a2 .09; a1's sentinel swap gap .40 (step 168), .44 (216), −.09 (264), .17 (288); the lead's table of mean own recollect margins (para-QA) and the base's "≈ 12 / .8 / 1.0". Raw: all match entry 135 to the amendment's rounding (a1's `own_lure_yes` is 0.0, degenerate, on tag, trained, reworded and plain; the sentinel values are `prelim.jsonl` `agap_swap:reworded` .3957, .4388, −.0899, .1655), except the base values (discrepancy 43).
- The lead's readings of X14b ("the model-key claim at ℓ ≥ 2 is not supported") and of X11b (that the judgment gaps are margin-flat verdicts, not a parse failure; points 1-5): the amendment's reading; not entered.
- Registers, X11c (entry 136): the sheet `docs/plans/2026-11-06-X11c-REGISTRATION.md` (sha256 `61366b21a21799c5…`) "with its Amendment 86 addendum"; the literature check `docs/reviews/2026-11-06-litcheck-X11b-X11c.md`; the frozen snapshot `~/work/Experiments-x11c-a87`, a byte copy of `~/work/Experiments-dev-kv`; hashes kv_consol.py `db3a915f14542076`, spec `c24a9220967e1d6a`, x11b.py `ea606565a848e305`, consolidate.py `0a5cd0796da360f2`, readouts.py `6c52f0dc119b6720`, m0.py `0b3c368ab91fa5db`, runner.py `406953be1e07c2c2` (diag's plus one import line); arms, promotion rule, falsifier and predictions as in the sheet; about 2.3-2.8 h. Raw: the sheet hash, the byte copy, all seven hashes and the one-line runner difference match (entry 136).
- Registers, the lead's added predictions, written before launch: "recollect gap" = the mean of true minus conj, the student's own recollect margins, trained form; kv-consol ≥ 1 logit (a1 .12, a5 .03, a0 3.3); lora-lures < .3. Raw: the reference values are .126, .035 and 3.303 (entry 135).
- Why X11c runs before council 9 reports: the amendment's reasons; not entered. As stated: council 9 can stop the run, and a stop would be recorded under Amendment 81's rule.
- Council 9 (fresh, blind) convened on X14b seed 17 and X11b; brief `evidence-20261106/council9/BRIEF.md`; diagnosis and replanned program to follow in Amendment 88. Raw: `V3/evidence-20261106/council9/BRIEF.md` exists (21:12:43, 7,197 bytes); not read.

**C75. Amendment 88 (21:41:20): council 9's diagnosis, corrections 42-56, and the replanned program** (sources: the six `2026-11-06-council9-*` reviews; entries 134-136). Checked on CPU against `x11b_pilot-s13.json` (the `battery-<arm>` `rows`; the read stages' `judgment`, `judgment@para` and `judgment@para_qa` `rows`; `nondestructive`), `teacher_gate.json` (`rows`, `recall_first`), `prelim.jsonl` and `steps/*.jsonl` of `V3/x11b-pilot-a86/`; `x14b_router-s17.json`, `cues.jsonl` and `memories.jsonl` of `V3/x14b-router-s17/`; `~/work/Experiments-dev-router/scripts/v4/workshop/router_x14b.py` (sha256 2c2d8766b2b37103, the run's source); and model.py, readouts.py, reinstate.py, x11b.py and general.py in `~/work/Experiments-x11b-a86/scripts/v4/workshop/` (each hash matches the run's `source/`). Scripts: `SCR/v88/ptf.py` and one-liners; the council's `likely_binding.py` and `x14b_margins.py`, rerun by the compiler with `python3 -I` from their folder (outputs `SCR/v88/likely_binding.out`, `SCR/v88/x14b_margins.out`). The amendment states for each correction whether the lead re-derived it. The X11b figures are smoke seed 13, unscored, descriptive; not evidence (Amendment 60's evidence standard counts only seeds 7 and 11).
- **When written** (as stated): X11c running; its stage-1 slot write ended at 21:34:54; the lead had seen one match-k4 verdict row (fact 0) in the log tail and nothing from stage 2; council 9 met with six fresh, blind lenses; the reviews and the proofs as named. Raw: `match-k4-write-END 0` at 21:34:54 (`V3/x11c-s13/markers.log`); the six reviews and `coding-theory/` exist (council round 9, above).

1. **Correction 53 (critical): X11b's verdict reads measured the wrong tokens** (verified by the lead from the claim_battery rows and the code, as stated).
   - Says: a1, a2 and a5 answer "True or false, in one word:" frames with Yes or No; their p_yn is .95, .99 and .66-.68 (reworded), their p_tf .03, .01 and .30; for a0 and the base p_tf ≈ 1. The battery margin m (reworded, plain) and the judgment's recollect_margin are True minus False logits (model.py 241-247, 277-285). The judgment booleans use `answer().lower().startswith("true")` (readouts.py 356-370, 600; reinstate.py 1114), so a "Yes" scores as a reject and every judgment interval has zero width (x11b.py `judgment_gap` 698-732). Amendment 87's "not a parse failure (margin-based)" is wrong.
   - Raw (`battery-<arm>` rows, the arm's own condition, mean over 24 facts per claim kind): reworded p_yn / p_tf over the five value kinds (true, swap, fresh, other, own lure): a1 .945-.947 / .030-.032; a2 .977-.993 / .005-.018 (true .986 / .011); a5 .673-.682 / .302-.310 (plain .648-.659 / .324-.335); a0 .001-.002 / .998-.999; floor and ceiling .000 / 1.000. On the tag and trained forms p_tf is about 0 in every condition. m equals `tf` on the reworded and plain forms and `yn` on the tag and trained forms (2,304 of 2,304 margins per form; one plain margin has tf = yn).
   - Raw, code: model.py 241-247 (`margins`) and 277-285 (`margin`) return the logit of `self.yes` minus that of `self.no`, the first tokens of "True" and "False" (lines 111-112); readouts.py 357, 363, 370 and 600 and reinstate.py 1114 hold `.lower().startswith("true")`; x11b.py `judgment_gap` is lines 698-733 and resamples those booleans. In the judgment rows the `recollect` boolean of a1, a2 and a5 is false for every true and swap claim, on all three notes and both forms; their m01 judgment cells print zero width (entry 135).
   - Says: unmeasured, not null: a1/a2/a5's reworded and plain swap and fresh gaps, and every judgment cell. Stands: the trained and tag forms, whose m is the Yes/No margin; a1 does not fit its own rows (true − own .007); a2 fits invented lures (1.01). Raw: a1 `true_minus_own` .0074; a2 trained own lure, trained form 1.01 [0.98, 1.05] (entry 135).
   - Says: the nondestructive "known" read uses the same True − False margin (general.py 363-379), so a1's p_true .27 (true) / .21 (false) at accuracy .5, and a5's .30 / .28, are also unmeasured. Raw: general.py 365-381 build `known` from `bench.margin` (the comment is at 365); `nondestructive.known` a1 .2746 / .2087, accuracy .5; a5 .3016 / .2821, accuracy .5.
   - Says: X11c has the same readouts and records tf, yn, p_tf and p_yn per row, so it can be rescored. Raw: X11c's snapshot `x11_probe.py` line 118 writes `p_tf` and `p_yn`; the spec has a `kv_battery` stage; at the last read the run's JSON had no `p_yn` field (that stage had not run).
2. **Corrections 42 and 42b: the cause given for the full group's failure** (verified in router_x14b.py, as stated).
   - Says: README line 2468, full fails "because every name-free read is 0", is wrong: name_free is its own pass group, outside full; every arm fails full on variant, typo and multi_third, and the model arms also fail the aliases; the name-free reads are 0 for attrfirst and describe and .04-.67 for pronoun.
   - Raw: README line 2468 holds the clause. router_x14b.py: `PASS_METRICS` is lines 1643-1667 (core entries 1645-1654, full 1655-1664, name_free 1665-1667); `passes_b` (1679-1707) forms the groups core, full and name_free, with full including core and not name_free. In `verdict.pass` of `x14b_router-s17.json`, `variant`, `typo_hit` and `multi_third` are false for all 17 arms; `alias_lower`, `alias_snake` and `alias_spaced` are false for tokid, whitened and every conj and verify arm; lexical fails `alias_spaced` only. Pronoun .0443-.6677 (discrepancy 42).
   - Status: discrepancy 42 corrected.
3. **Correction 43: the base recollect margins hold for one form** (verified, as stated). Raw: matches discrepancy 43. Status: discrepancy 43 corrected.
4. **Corrections 44 and 45: the last-step verdict losses were single steps** (verified, as stated).
   - Says: ".55 / .70 / .09" quotes single steps of about 3 rows. Last-30-step means a1 .821, a2 .400, a5 .812; first-48 means .993, .974 and .982; epoch-5 medians .67, .68 and .13. "Near the KL marginal" was untested when written; coding-theory has since proved it is the optimum.
   - Raw (`steps/<arm>.jsonl`; 288 steps per arm, 285 with a `verdict` term): mean of the last 30 verdict values a1 .821, a2 .400, a5 .812; mean of the first 48 verdict values .993, .974, .982 (of the 47 in the first 48 steps: 1.002, .983, .992); epoch-5 medians (48 values) a1 .669, a2 .129, a5 .682 (discrepancy 57); epoch-5 means .819, .357, .782. The number of claim rows behind each step's verdict term is not logged (each step has 8 rows).
5. **Corrections 46 and 52: a global clamp, not an override of the in-context comparator** (verified from the claim_battery rows, as stated).
   - Says: with no note, a1's mean margins true / swap / own / fresh are −1.05 / −1.08 / −1.10 / −1.07 (reworded, sd about .1); a5 sits at −.97. On recalled facts the note still moves a1's paired true − conj margin by +.18, against +11 for a0: about 60-fold suppression. These margins are on the low-mass tokens of correction 53.
   - Raw: a1 reworded −1.048 / −1.085 / −1.099 / −1.070, sd .102 / .076 / .088 / .081; a5 reworded −.963 to −.972 on the same kinds. The +.18 and +11 are the general-cue judgment (`judgment`), trained form, on recalled facts (11 for a1, 8 for a0): mean (recollect_margin − margin) of true − conj, .178 and 11.101 (ratio 62). Reworded: .136 and 10.254.
6. **Correction 47: a scale-free gap on a clamped margin.** Says: a1's plain held-out swap AUROC gap .28 [.05, .54] is computed on margins with sd about .1; from now on M0.1 reports the logit interaction beside every AUROC gap, plus a degenerate-margin flag. Raw: .28 [0.05, 0.54] (entry 135); a1's plain battery margins have sd .065-.125 by claim kind.
7. **Corrections 48 and 49: advisor counts, not re-derived by the lead** (as stated); recomputed by the compiler.
   - Says: "restates .88-.96" pools the true rows; on lure rows alone the counts are 22/24, 21/24 and 18/24, and assay 8/18. The para-QA route rests on the path and owner relations: the base rejects reason and assay swaps 0/6, against 6/6 for path and owner. R0 reports by relation.
   - Raw, 48 (`teacher_gate.json` `rows`, variant recombination+recall_first, 144 rows; within each template a true row is followed by a lure row, and the counts of `verdict` match the gate's accept 24/24 and reject 9, 11 and 5): `restates` on true rows 24/24 for claim.e, verify.e and check.e; on lure rows 22/24, 21/24 and 18/24 (`recall_first` restate 46/48, 45/48, 42/48); lure rows by relation over the three pairs: path 18/18, reason 18/18, owner 17/18, assay 8/18. Matches.
   - Raw, 49 (`judgment@para_qa` rows, `<form>.conj.recollect_base`; relation = event index mod 4; identical in a0, a1, a2 and a5; the margins agree in sign): trained form, swap claims rejected on path 6/6, reason 0/6, owner 6/6, assay 0/6, as stated. Reworded form: 6/6, 2/6, 6/6, 1/6, and the base accepts 0 of 6 true owner claims (discrepancy 58).
8. **Correction 50: AUROC reported without acceptance rates.** Says: Amendments 82 and 87 call a0's para-QA prediction met on the AUROC/d′ gap, yet a0 still accepts .74 / .61 of lures at its own threshold; yes-rates by lure kind are reported beside AUROC from now on. Raw: a0's para-QA `recollect` accepts the swap claim on 17 of the 23 recalled facts (.739) on the trained form and 14 of 23 (.609) reworded; over all 24 facts 18 and 15; novel claims 13 and 6 of 23.
9. **Correction 51: a0 did train verdicts.** Says: Amendment 87's reading 3 ("never trained a verdict") is wrong; a0 trained tag-form verdicts, mostly yes. Raw: the tag-form teacher targets said yes to 24 of 24 true and 14 of 24 lure claims (entry 130; C63).
10. **Correction 54.** Says: reading 1 left out the flat no-note margins and the "known" read (itself subject to 53); reading 2 is overstated: a2's "known" accuracy is 1.0. Raw: a2 `nondestructive.known` accuracy 1.0 (p_true .6285 true, .2706 false).
11. **Correction 55.** Says: the generative channel was missing from M0.1; "It is added below." Raw: no later item of the amendment is headed M0.1; the generative read is diagnosis 1 (X11b), and R0 (c) is a value-token likelihood-ratio verdict.
12. **Correction 56.** Says: the tie sentence in `verdict-tiestrict.md` needs the condition d_B ≥ m_P. Raw: line 88 reads "When the min over parts falls on a prefix part, the two scores are bit-identical."; the file is unchanged (20:06:56).
13. **Also.** Says: README line 2495's sentinel list leaves out two steps; a1's reworded swap AUROC gaps at steps 168-288 are .40, .15, .44, .31, −.09 and .17, also True − False margins (correction 53); ledger entry 135's header needs no change. Raw: line 2495 lists four steps (168, 216, 264, 288; as quoted in C74); `prelim.jsonl` (a1, `agap_swap:reworded`) .3957, .1475, .4388, .3094, −.0899, .1655 at steps 168, 192, 216, 240, 264, 288.
14. **Diagnosis, X11b** (as stated):
    1. One-pass consolidation binds the facts, in the generative channel (lead-verified by likely_binding.py on the saved judgment rows): the paired log p(true claim) − log p(swap claim), no note, over the 12 swap pairs, trained / reworded, in nats: a0 +5.32 / +4.55, a1 +5.81 / +5.29, a2 +5.56 / +5.14, a5 +6.78 / +5.61, floor +.49 / −.25, ceiling +37.8 / +37.0; both orientations right in 8-12 of 12 pairs; the verdict-margin interaction in the same arms ≤ .06.
       - Raw (`likely_binding.py`, sha256 b9b0691e5a28a9aa; prints "12 swap pairs (involution checked)"): `likely` mean interaction a0 +5.32 / +4.55, a1 +5.81 / +5.29, a2 +5.56 / +5.14, a5 +6.78 / +5.61, floor +0.49 / −0.25, ceiling +37.77 / +37.03; both orientations correct a0 10 / 9, a1 9 / 10, a2 12 / 8, a5 10 / 10, ceiling 12 / 12, floor 1 / 0 of 12; `margin` mean interaction a0 +.06 / +.02, a1 +.06 / +.04, a2 +.05 / +.04, a5 +.03 / −.00 (floor +.44 / +.12; ceiling +34.22 / +27.80). Matches.
    2. A trained verdict token cannot carry binding under a cross design (Council9.lean `soft_floor`, `readout_blind`, `grad_zero`: every additive scorer does no better than the marginal constant and gets zero gradient there); a1 and a5's verdict losses sit at ln 2; the only fit available is novelty (a2). Raw: the three theorems compile with the standard axioms (council round 9, above); ln 2 = .693; a1 and a5 epoch-5 medians .669 and .682, last-30 means .821 and .812.
    3. Verdict training captures the answer vocabulary and suppresses the verdict output; whether the comparator behind it survives is open; a1's residual True/False channel separates true from swap at AUROC .77 / .84, against a0's .79 / .83, a5's .59 / .57; R0 decides. Raw: AUROC of `recollect_margin`, true against swap claims, `judgment@para_qa`, all 24 facts, trained / reworded: a1 .77 / .84, a0 .79 / .83, a5 .59 / .57 (a2 .62 / .53). Matches.
    4. Verification belongs in a separate pass by the frozen model, with the claim last (a3's failure and the per-order gate; all six lenses agree), or a fixed likelihood-ratio read from recall; neither puts a verdict token in shared weights. Not checked.
    5. The block on promotion is selectivity: intrusion .54-.75 and kl_first 2.0-2.7 in every trained arm, a0 included; the store has to be gated by the key. Raw: intrusion (free / sharing) a0 .71 / .75, a1 .67 / .58, a2 .54 / .67, a5 .58 / .58; kl_first 2.091, 2.018, 2.658, 2.014 (entry 135).
15. **Diagnosis, X14b** (as stated):
    1. The min is a detector, not a decoder: the scores tie exactly when m_P ≤ min(d_A, d_B) or d_A = d_B (Council9.lean `min_pair_tie`); untied siblings rank the target first in 99.8-100% of pairs; the tie rate is flat in N. Raw: `min_pair_tie` states `min mP dA = min mP dB ↔ (mP ≤ dA ∧ mP ≤ dB) ∨ dA = dB` and compiles. `x14b_margins.py` (own test cues): target above partner when not tied, conj-L8 .998-1.000 and verify-L8 .997-1.000 at every N and stratum (conj-L2 1.000, conj-L4 .999-1.000, conj-L12 .980-1.000); versioned tie rate at 10^3 / 10^4 / 10^5, conj-L8 .241 / .307 / .305, verify-L8 .261 / .368 / .380 (syllabic and compound ≤ .005).
    2. One τ across part types lets variants open at .98. Raw: `variant_versioned` open at 10^5 (test): conj-L8 .9832 (conj-L0 .989, conj-L2 .987; lexical .930; verify-L8 .463).
    3. The stimuli and causality are not the defect; name-free cues need a key on the value span: all 6,413 attrfirst and describe cues contain the gold value verbatim. Raw: 3,206 attrfirst and 3,207 describe cues (`cues.jsonl`); the target memory's `gold` occurs in all 6,413 ignoring case, and in 4,787 with case.
    - The tie-break, post hoc on seed 17: breaking exact ties by the whitened score at the name's last subword resolves them 514:5; conj-L8 own .945 → .996, partner .061 → .003; verify-L8 .961 → .988; it must be registered and run on a fresh seed. Not recomputed (no tie-break script in the evidence folder).
16. **One mechanism (X16), as the council converges on it** (as stated): one pattern-separated key does three jobs, the familiarity gate (X15), the router and the slow store's address (X11c's product key); the slow store returns content (recall in weights, or K/V) only where the key opens; the verdict is the frozen model's own comparator in a fresh pass with the claim last, or a fixed value-token likelihood ratio read from recall; no verdict is trained into weights; gating, routing and recollection reuse the same key and the same attention.
17. **The external review** (another agent family, shared by the PI; weighed in CAMPAIGN.md at 21:33): its reinstatement factorial is adopted into R0; its call to test a small integrated candidate on mixed lifetimes against all five bars together is adopted as M1, moved forward; its X14b status is out of date (entry 134). Raw: CAMPAIGN.md 21:33:29 holds the weighing; the review itself was not located or read by the compiler.
18. **The replanned program** (as registered; outlines). X11b did not advance toward the target and X14b seed 17 undercut the frozen key as registered (as stated), so the following steps are rewritten; each new stage gets a literature check (`docs/reviews/2026-11-06-litcheck-R0-X14c-X16a-M1.md`, "in progress") and a registration sheet before launch.
    1. **X11c finishes as registered** (all six lenses advise against stopping it): its stage 1, its match-k4 slots and its noise reads are unaffected by 53; its verdict reads are rescored with the pooled readout; the lead's added predictions are compared on the pooled read.
    2. **R0, a read only**, about 60 GPU-min on seed 13's saved students (floor, ceiling, a0, a1, a2, a5, and X11c's saved slots if the build allows):
       - (a) the pooled verdict margin, logsumexp(True, Yes) − logsumexp(False, No), with format-capture and clamp flags and yes-rates by lure kind, re-reading every X11b cell and the "known" read;
       - (b) the reinstatement factorial: the recalled value held fixed; the note one of bare value, question plus answer, the full entity–relation–value sentence, a scrambled-binding control or the gold sentence; the judge the frozen base or the trained arm;
       - (c) the value-token likelihood-ratio verdict from recall, log p(v | e, r) − max over v′ of log p(v′ | e, r), on swap, other-stored, fresh, own-lure and unseen-entity claims; registered line: swap gap closed ≥ .3 with lower bound > 0, and unseen-entity acceptance ≤ .2;
       - (d) a logit lens of the pooled verdict, with and without the note;
       - (e) LoRA off at L18-35 against L8-15 for judgment.
       - Falsifier: (c)'s gap stays below .3 while recall ≥ .85. Bars: MW and the RET read of binding.
    3. **X16a, the first integrated candidate** (voi-audit): one key gates and addresses the slow store.
       - Arms: a0's LoRA, and X11c's match-k4 slots and kv-consol decoder, each applied only where the conj-L8 key with the registered tie-break opens on a stored entity; the store is the 24 facts plus seed 17's 10^5 keys as distractors, τ from the calibration half.
       - Controls: ungated a0; a gate-shuffled a0, open at the observed rate; the gate with the LoRA off; floor; ceiling. Read: recall-to-reject with the pooled verdict and with (c).
       - Falsifier: either the gate opens ≤ .05 on unseen names and ≤ .01 on unrelated prompts yet intrusion > .2 or kl_first > .1, or the gated para-QA gap falls below .3. About 35 GPU-min. Bars: OOD, MW and the selectivity block.
    4. **X14c on seed 19**, also X14b's replication (the registered min arms run in the same forward): new arms lexicographic (the primary), last-part, min-gate/sum-rank, soft-min, calibrated, distinctive-part gate, first-difference and value-span; per-part cosines saved; about 90 GPU-min; seed 21 only if seed 19 passes. X16a and X14c do not depend on each other; whichever is built and registered first runs first after R0.
    5. **M1, the mixed-lifetime test, moved forward:** the smallest candidate that passes X16a, all five bars in one stream (FT new procedural families; RET interference and silent changes to stored facts; MW episodes withheld; OOD unknown inputs; XO priced comparators: exact retrieval, naive ICL, card + fast); the design follows the literature check; the conjunction is registered before launch.
    6. **X11d, content-only consolidation**, only if X16a shows the residual intrusion comes from the LoRA rather than the gate: no verdict objective, the first reply position masked on claim rows, single-valued relations.
    7. **Later:** X8's name-free content keys (now partly X14c's value-span arm); X15, folded into X16a; X12, co-loading on the chosen store; X16, last.
    - **Withdrawn:** the X11b seed 7 and 11 confirmations; X14b seed 19 as a separate registered run (X14c's min arm absorbs it); every objective that trains a verdict token, in all future builds.
    - **Demoted:** X13.
    - Raw: CAMPAIGN.md 21:41:30 gives the same order (X11c → R0 → X16a and X14c, whichever is registered first → M1 → X11d, conditional → X8, X15, X12, X16) and records the literature check and Workshop K (the X14c build, `~/work/Experiments-dev-x14c`, directory time 18:42:35) launched about 21:38. The literature check file appeared at 21:48:56 (reviews table). No X11b seed 7 or 11 run directory exists; `V3/HOLD_X14B_S19` is unchanged (20:07:29). The plan file is unchanged since 17:08:51.

**Not entered as experiments** (no model read recorded, or analysis only):

- `/home/isaac/sleep-bank-runs/coverage-smoke/` (2026-10-30 10:25; a task manifest and task list only).
- The CPU offline reads in CAMPAIGN.md (2026-11-04 11:20).
- Repair-harness preparation files in `V3/repair/` (candidates, validation, gold checks, `screen_*`, `smoke_fake_agents.json`; 2026-11-05 14:20-16:43).
- Workshop dry runs for entries 117-123 (`--dry`, no model loaded; file times 2026-11-06):
  - `SCR/x2-smoke2-dry/` 05:39;
  - `SCR/b4tail/dry/` 06:25;
  - `SCR/sfdiag/dry/` 06:50;
  - `SCR/dry-x2_slots/` and `SCR/dry-x2_slots_s11/` 07:24-07:25;
  - `SCR/dry-x2_followup/` 07:38;
  - `SCR/dry-x2_followup_smoke/` and `SCR/dry2-x2_slots/` 08:27-08:28;
  - `SCR/dry3-x2_slots/` and `SCR/dry3-x2_slots_s11/` 08:49-08:51.
- Workshop CPU test suites, 2026-11-06:
  - `SCR/x2-tests.out`, `x2-tests2.out`, `x2-tests3.raw`, `x2-tests4.raw`, `x2-tests5.raw` (05:24-06:43);
  - `SCR/real-tests1.raw`, `real-tests2.raw`, `real-tests3.raw` (07:02, 07:45, 09:14);
  - `SCR/fu-tests.log`, `fu-tests2.log` (07:53, 08:11);
  - `SCR/dev-suite2.raw` (08:49).
- The CPU decision replay of entry 117 (`SCR/x2-smoke2-replay/decision.json`, 06:15); listed under entry 117.
- The dry run of the trimmed seed-11 spec (`SCR/s11trim-dry/`, 14:30:23-14:30:49; C37).
- The dry run of the B4-only seed-11 spec (`SCR/b4s11-dry/`, 15:14:41-15:14:45; C40).
- X11 dry runs in the scratchpad (`SCR/dry-x11_smoke/`, `SCR/dry-x11_consolidate/`, `SCR/dry-x11_consolidate_s11/`, 15:27-15:28). At the 15:55 pass X11 was not registered or run; it is registered in Amendment 76, and its smoke is entry 127.
- Second X11 dry runs (`SCR/dry2-x11_smoke/`, `SCR/dry2-x11_consolidate/`, `SCR/dry2-x11_consolidate_s11/`, 15:59-16:00), and the dose dry run (`SCR/dose-dry/`, 16:18:48-16:18:49; entry 128).
- Dev-copy CPU test suites: `SCR/suite.log` (15:49; 153 passed, 1 skipped) and `SCR/suite2.log` (16:23; 156 passed, 1 skipped).
- The M0 re-scores in `V3/rescore/`: the pre-Amendment-76 versions of the final re-score (`x2_slots-s7.final.m0.pre-a76.json` and `.md`, 15:58:59) and the re-score of the 14:45 snapshot (`x2_slots-s7.snapshot-1445.json`, `.m0.json`, `.m0.md`, 14:45:20-14:45:50). Analyses of saved reads, listed under entry 123.
- Council round 7's CPU recomputations (`SCR/council7/`, 16:06-16:15).
- Council round 8's CPU recomputations and evidence (`V3/evidence-20261106/council8/`, 17:02:17-17:05:41; the advisors' scratch folders under `SCR/council8/`), and the compiler's checks for C47-C62 (`SCR/v_c8.py`, `SCR/v_c8b.py`).
- Council round 9's CPU reads and evidence (`V3/evidence-20261106/council9/`, 21:12:43-21:31:05), and the compiler's checks for C75 (`SCR/v88/`: `ptf.py`, the reruns' outputs and the Lean logs).

## Discrepancies found while compiling

1. **Entry 94, solved counts.**
   - README (exp 18 Amendment 30): B2 seeds 0 and 1, O and O-loc seed 0 "all scored 0/60".
   - Raw (`score.success`): B2_s0 0/60, B2_s1 1/60, O_s0 2/60, O-loc_s0 1/60.
   - Files: `V3/repair/gates-bad-edit/B2_s0.jsonl`, `B2_s1.jsonl`, `O_s0.jsonl`, `O-loc_s0.jsonl`.
2. **Entry 94, patch counts.**
   - README (Amendment 30): "13 records had any patch at all".
   - Raw records with a non-empty diff: B2_s0 5, B2_s1 7, O_s0 7, O-loc_s0 13 (32 in total; 13 in O-loc alone).
   - Same files.
3. **Entry 94, rejected edits.**
   - README (Amendment 30): "about 490 in O-loc alone were rejected because the model could not produce the OLD/=======/NEW format".
   - Raw, O-loc_s0 transcripts: 490 edit commands in total. Of these, 290 returned "bad arguments for edit" (the format error), 165 "old text found 0 times", and 35 were applied.
   - File: `V3/repair/gates-bad-edit/O-loc_s0.jsonl`.
4. **Entry 73, cell count.**
   - README (Amendment 14, 04:47:51): "53 of 54 cells read".
   - Raw `V3/plastic/map.json`: 54 cells.
   - The amendment is timestamped before the run's OK marker (04:52:57).

5. **Entries 102 and 105, lure wording.**
   - README (Amendments 38 and 41): the novel lures are "never stored" values, and the read lures "are never trained".
   - Code: for facts 20-39 the novel lure is the fact's own trained wrong value, and the trained-form lure statement is verbatim a trained prompt (20 of 40 facts). See C1.

6. **Entry 109, later write losses.**
   - README (exp 18 Amendment 47): "Later writes ended at .15-1.0."
   - Raw `one.train`: writes 1-39 range .1519-1.2252; writes 4, 7 and 20 are above 1.0. See C8.

7. **Entry 109, solo reply format.**
   - README (exp 18 Amendment 50): "format replies: arm one 38/40, solo 17/40".
   - Raw `store-s7.json`, with the rules stated in C8: arm one 38/40; solo 8/40 or 16/40. The README states no rule.

8. **Entry 111, ceiling margin over the floor.**
   - README (exp 18 Amendment 53): "Ceiling margins over the floor: two-note swap 36.9 logits, novel 25.9 logits."
   - Raw: 36.94 and 25.90 are the ceiling means (decision.json `ceiling_margins`). The floor means are .031 (swap) and −1.240 (novel), so over the floor the margins are 36.91 and 27.14.

9. **Entry 113, start loss of the closed-form arms.**
   - README (exp 18 Amendment 54): "Every arm starts at loss 6.00."
   - Raw `diag_write0-s7.json`: the six gradient arms log `loss0` 6.0018. The three closed-form arms log no start loss.

10. **Entry 114, a+ swap range.**
    - README (exp 18 Amendment 57, table): "(a+) every layer and α", swap "-.03 to .004".
    - Raw `x1_followup-s7.json`: the swap gap ranges from −.028 to .0077. The maximum is the screen cell L12, α .5, which used 10 facts with subset swap pools. The 24-fact best cell (L16, α .5) is .0038.
11. **Entries 114 and 115, kv_null.**
    - README (Amendment 57 and Amendment 59 tables): kv_null "-.001" in the swap column.
    - Raw (both runs give the same values): swap .008 [.0004], novel −.0008. The −.001 is the novel value.
12. **Entry 114, prediction 3.**
    - README (Amendment 57): "not scored (the negatives summary is not in the results file)".
    - Raw: kv_top1_null has a negatives summary (near stored value .208, other attribute 0, intrusion .104). It has no unseen-entity read, because the sweep's `options.negatives.kinds` is ["near", "other_attribute"] (`x1_followup.toml:121`).
13. **Entry 114, prediction 4.**
    - README (Amendment 57): "v\* trained recall ≥ .5 … met".
    - Raw: the vector rows read para, infer, use and recall_all; none is labelled as the trained question. Amendment 57 scores the prediction on para (.75-.875).
14. **Entry 116, the S_full rope.**
    - README (exp 18 Amendment 61, diagnosis (b)): "The suspected cause is the offset rope, which gives a full-note copy a single rotation".
    - Raw `x2_slots_smoke-s7.json`: the `s_full` slot_memory stage record has rope "source", with offset 32 stored (`x2_slots.toml:174`). Under "source", `slots.py:193-194` rotates each key by its own source position.
15. **Entry 115, pos_kv_all's final interval.**
    - README (exp 18 Amendment 60): "[.995, 1.006] from the final estimator".
    - Raw: the run's pair bootstrap gives swap [.9953, 1.0099] and novel [.9979, 1.0093] (stored `gaps`). No estimator tried reproduces [.995, 1.006] exactly (C24).
16. **Entry 115, the upper bound for prediction 5.**
    - README (Amendment 60): ".509 against ≤ .60, with upper bound .615".
    - Raw: the review's `power.py` estimator gives .611. The run's own pair bootstrap gives .613 (swap) and .623 (novel). The kv_own_erv bound .663 is reproduced (C25).
17. **Entry 115, a_plus range.**
    - README (Amendment 59, table): a_plus "-.03 to .006" in the swap column.
    - Raw: swap −.0149 to .0065; novel −.0261 to .0058.
18. **Entry 115, bind_joint_all identity count.**
    - README (exp 18 Amendment 64, table): bind_joint_all 0/12 on para, infer, use and recall_all.
    - Raw `x1c_patch-s7.json`, counted on extracted values by the rule `runner.identity` states: para 0/12, infer 1/12, use 0/12, recall_all 0/12.
    - The infer pair is facts 5 and 17, replies "Nutilu certificate." and "Nuneve certificate.". Neither reply contains a value, so both reduce to "certificate" (C28).
19. **Entry 119, share of facts within 1 logit.**
    - README (exp 18 Amendment 67): aligned .979 "with 62-75% of facts within 1 logit".
    - Raw `SCR/sfdiag/` (turn, aligned; strict < 1, as `slots.py:1518` counts):
      - against the one-note ceiling: 6/8 swap and 5/8 novel (75%, 62.5%);
      - against pos_kv_all: 3/8 and 5/8 (37.5%, 62.5%).
    - The README names neither the reference nor the rule. Against pos_kv_all with |Δ| ≤ 1 the counts are 5/8 and 5/8 (C32).
20. **Entry 120, aligned novel median.**
    - README (exp 18 Amendment 69 addendum, table): novel median .98.
    - Raw `V3/x2-slots-s7/` result JSON, per fact (S_full aligned − floor)/(pos_kv_all − floor): median .964 (swap .962).
    - Other forms give .968 (S_full / pos_kv_all) and .964 (against the one-note ceiling). The minimum .89 and the count 23/24 are reproduced (C34).
21. **Entry 117, the 2-write interim.**
    - README (exp 18 Amendment 67): an efficacy interim "fired wrongly, at 2 writes".
    - Spec as run (`SCR/x2-smoke2/source/specs/x2_slots_smoke.toml`, sha256 `d8aa0bedda413c1e`): `interim_at = 2`, with no `min_n`. Its header comment lists "the efficacy interim after 2 writes" among the smoke's reductions. The interim fired as that spec set it.
    - The registration (Amendment 65) puts the interim at 12 facts (C36).
22. **Entry 123, the cost of the arms skipped on seed 11.**
    - README (exp 18 Amendment 72, item 1): seed 7's stages took 5.1 h in all, and the skipped arms 1.85 h.
    - Raw, run `markers.log` (stage START to END or STOPPED):
      - the run spans 09:23:08-14:32:46, 5.16 h;
      - the skipped arms' own write and read stages sum to 1.71 h, or 1.88 h with match-k4-pair, match-k4-pair-ord and n24g-match-k4-contig (the reads the amendment lists as lost).
    - The amendment does not state its method (C37).
    - Corrected in exp 18 Amendment 74, item 6: 1.88 h with the lost reads, 1.71 h for the arms alone.
23. **Entry 123, L27 recognition.**
    - README (Amendment 72, item 1): copy-k4-L27 and match-k4-L27 "recognised 23 of 24".
    - Raw (reworded `win_swap` and `win_novel` per fact):
      - copy-k4-L27: 23/24 on both;
      - match-k4-L27: 24/24 against the swap lure, 23/24 against the novel lure.
    - Recall: 0/24 each, as stated (C37).
    - Corrected in Amendment 74, item 6.
24. **Router-key orthogonalisation, line citation.**
    - README (exp 18 Amendment 73): `keys.py:96-97`.
    - Code (`keys.py`, the same in the a69 snapshot and the live tree): lines 96-97 pad the rank. The projection off the earlier keys is at lines 101-102 (C38, item 8).
    - Corrected in Amendment 74, item 6.
25. **Council round 6, copy-erv slot range.**
    - `2026-11-06-council6-math-theory.md` (E2): copy-erv "holds 6-8 slots per layer, mean 7.17".
    - Raw (seed-7 `copy-erv-write` log): mean 7.167, range 6-9. Amendment 72 and two other reviews give 6-9.
26. **Council round 6, upper bounds of W − W0 on facts 0-11.**
    - `2026-11-06-council6-cellular-bio.md` (item 6): +.25 (match) and +.17 (aligned), from the reviewer's own bootstrap.
    - Raw: the run's stored 12-fact interims give .2653 (match-k4 − copy-erv: .0665 [−.0904, .2653], z −.375) and .1791 (match-k4-aligned − copy-erv-aligned: −.011 [−.1584, .1791], z −1.289).
    - `2026-11-06-council6-red-team.md` (E4) quotes the stored match interim (+.067 [−.090, .265]).
27. **Abstention "0 in every arm".**
    - README (Amendment 73) and `2026-11-06-council6-cognitive-target.md` (item 4): abstention is 0 in every arm, the ceiling included.
    - Raw: true of the negatives reads (`negatives.near.abstain` and `negatives.other_attribute.abstain`, mean 0 everywhere).
    - The `recall_all` replies' `abstain` flag is set on 1-8 of 24 facts in 10 seed-7 reads, the floor included (C38, item 5).
    - Corrected in Amendment 74, item 6.
28. **Entry 126, the share of near pairs.**
    - README (exp 18 Amendment 74, item 4): "10⁴ memories on seed 7, 80% of them near pairs with both members written".
    - The sheet (`2026-11-06-X14-registration.md` §2) gives 80% of units, and the spec has `single_share = 0.2`.
    - Raw (GENERATED, 15:45:41): 4,436 pairs and 1,128 singletons. That is 79.7% of the 5,564 units, and 88.7% of the 10,000 memories (C40).
    - Corrected in exp 18 Amendment 80, correction 28 (C46).
29. **Entry 123, seed 7's B4 T2 interval.**
    - README (exp 18 Amendments 72, item 4, and 75, table): T2 .279 [.171, .393].
    - Raw: the run's final `decision.json` (14:56:02) gives `b4-T2-r` swap .2789 [.1705, .3955]. The point and lower bound match; the upper bound differs (C37, C41).
    - Corrected in Amendment 80, correction 29 (C46).
30. **Entry 126, lexical's own misses.**
    - README (exp 18 Amendment 79, correction 5): "Its 4 own misses are trigram-set collisions (Rererepa against Rerepa)."
    - Raw (`summaries.npz` in scoring order, the top-1 gate at 10⁴, τ .60): 6 of 40,000 own prompts miss. 4 are Rererepa's prompts, opening Rerepa. 2 are reword prompts that open another name: AmberAtlas to Sowawa and Padati to Dadako (C45, item 5).
    - Corrected in Amendment 80, correction 30 (C46).
31. **Entry 127, the share of an epoch at step 16.**
    - README (exp 18 Amendment 78): at step 16 "a student has trained on less than half of one epoch".
    - Raw (`x11_smoke-s13.json`, accumulation 8): lora-lures and pkm-smf have 264 rows (33 steps per epoch), so step 16 is 128 rows, .48 of an epoch. ce-lora has 216 rows and 6 keep rows (222, 28 steps), so step 16 is .58 of its epoch.
    - Corrected in Amendment 80, correction 31 (C46).
32. **The X11 sheet against Amendment 76.**
    - README (exp 18 Amendment 76, items 2-4): the lure condition is ≤ +3 logits, stop rule 2 fires above +3, and the claim rows take a third surface form. Its decisions replace the sheet's "Decisions" section.
    - The sheet (`REPO/docs/plans/2026-11-06-X11-registration.md`, 15:53:35) still reads, outside that section: "must be under +1 logit" ("M0 numbers"), stop rule 2 "with the whole interval above +1 logit", and claim rows in "battery.accurate ("Is it accurate that {s}", using the note's own sentence)" (Construction).
    - The spec and code as run use +3 and the question-tag form (C42, items 2-3).
    - Recorded in Amendment 80, correction 32 (C46); the sheet itself was not changed (file time still 15:53:35 at the 17:05 pass).
33. **Entry 126, two figures corrected by Amendment 79.**
    - README (exp 18 Amendment 77): "Peak VRAM about 15 GB." Raw: `peak_vram_gb` 21.14.
    - The X14 sheet (`2026-11-06-X14-registration.md`, line 42): "two words from a fixed 250-word list". Raw: `WORDS` in `router_scale.py` has 220 words.
    - Both corrected in Amendment 79, correction 6 (C45).
34. **Entries 127-129, the `m0.md` headers.**
    - `V3/x11-smoke/m0.md`, `V3/x11-dose-1e-4/m0.md` and `V3/x11-dose-5e-4/m0.md` each begin "M0 re-score: … seed 13 (running, saved -, 24 stages)".
    - Raw: the three runs finished with `status` "done" (saved 16:15:41, 16:36:06 and 16:55:36). The m0 stage writes the file before the status is set (exp 18 Amendment 80, "A cosmetic point"); the tables match `m0.json`.
35. **Entries 128-129, the sentinel "at every step".**
    - README (exp 18 Amendment 80): "The sentinel read 0.000 [0, 0] at every step of both runs"; "Its d′ gap is exactly 0.000 [0, 0] throughout."
    - Raw (`prelim.jsonl`, `dgap:reworded`, n 6): rate 1e-4 reads .2299 [−.2747, .8229] at step 152 and .1249 [−.1493, .9483] at steps 168 and 192; rate 5e-4 reads .1249 [−.1493, .9483] at steps 64 and 184. Every other read (21 and 22 of 24) is 0.000 [0, 0].
    - The point estimates at those five reads are above .1, the threshold Amendment 78 names; no lower bound is above 0.
    - Corrected in Amendment 81, correction 3 (C49).
36. **Amendment 81, correction 5, "each a multiple of .25 logit".**
    - README (exp 18 Amendment 81, correction 5): every margin except s_full-exact's is read in bf16, "That makes each a multiple of .25 logit". The prior-art review: "Every floor, ceiling and student margin is a multiple of .25 logit (144/144)."
    - Raw (`verdicts.facts`, 24 facts × 2 forms × 3 claims = 144 margins per set): floor and ceiling 144 of 144 in all three runs; the 1e-4 student 144 of 144; the 5e-4 student 77 of 144; smoke lora-nolures 72 of 144. Every set is 144 of 144 multiples of .125.
    - Corrected in Amendment 82, correction 36 (C67).
37. **Amendment 81, correction 9, and the cls-neuro review: "18 of 24 share a part with a written name".**
    - Raw: splitting each name into a `HEADS` and a `TAILS` entry of names.py, and counting a part as shared when it is the head or the tail of one of the 24 written names, 19 of the 24 unseen names share a part: 9 share both, 10 one, 5 none. The review's split is 8, 10 and 6.
    - The stored-value hits per group at 1e-4 are 5 of 9, 7 of 10 and 4 of 5 (the review: 4 of 8, 7 of 10, 5 of 6).
    - Corrected in Amendment 82, correction 37 (C67); see item 41.
38. **Amendment 81, "Student margins fit .15-.25 × the floor's, plus a constant (r .58-.96)".**
    - The README sentence names no student. Its source (stats-redteam) states the fit for lora-nolures (b .15 reworded, .22 plain) and the 1e-4 student (b .25).
    - Raw (least squares over the true, swap and novel margins, 72 per form): lora-nolures .152 (r .805) and .223 (r .960); 1e-4 .253 (r .577) and .263 (r .696); 5e-4 .211 (r .523) and −.005 (r −.014).
    - Corrected in Amendment 82, correction 38 (C67).
39. **Amendment 82, point 2, the teacher and base replies on tag-form claim rows.**
    - README: "when it did say no, it named the gold value .25 of the time"; "The base model says yes to every tag claim, lures included."
    - Raw (`teacher_rows.json`, `probe.json` `claim_fit`): `names_gold` .25 is over all 24 lure replies. The teacher said no to 10 lure claims, and 6 of the 10 name the gold (the 6 owner claims). The base says yes to 24 of 24 lure claims and 23 of 24 true claims (`says_yes` .958; the other is an assay claim).
    - Corrected in Amendment 84, correction 39 (C71).
40. **Amendment 82, point 3, "+8.3 to +9.3 at 5e-4 in the True/False forms".**
    - Raw (`probe.md`, 5e-4, all facts, unseen shift): tag_tf +8.31 [7.21, 9.47], reworded +9.34 [7.36, 11.42], plain +5.95 [1.21, 10.44]; tag −.79 [−1.71, .29]. The plain form's verdict mass is on True/False (.999).
    - Corrected in Amendment 84, correction 40 (C71).
41. **Amendment 82, correction 37, "(9, 10 and 5 by kind)".**
    - Item 37's 9, 10 and 5 are the unseen names that share both name parts, one, or none with a written name; they are not counts by kind.
    - Corrected in Amendment 84, correction 41 (C71).
42. **Amendment 87, X14b seed 17, "full fails for all 17 arms, because every name-free read is 0".**
    - Raw (`x14b_router-s17.json`, `verdict.curve`, N = 100,000): attrfirst and describe are 0.0 for all 17 arms; pronoun, the third name-free check (`router_x14b.py` lines 1665-1667), is .0443 (conj-L20) to .6677 (conj-L2), and its check is false for all 17 arms. The arms' failing full checks also include others (lexical: alias_spaced, typo_hit, variant, multi_third).
    - Corrected in Amendment 88, corrections 42 and 42b (C75, item 2): name_free is its own pass group, outside full.
43. **Amendment 87, X11b judgment rows, "The base, judging the same recollections, gives ≈ 12 / .8 / 1.0".**
    - Raw (recomputed; entry 135): the base's mean margins (true / conj / novel) over a0, a1, a2 and a5 are 11.26-12.55 / .53-.81 / .92-1.26 on the trained form and 7.84-9.54 / −3.92 to −3.11 / −3.18 to −2.46 on the reworded form. The quoted values match the trained form only.
    - Corrected in Amendment 88, correction 43 (C75, item 3).

Numbers 44-56 are not used here: Amendment 88 numbers its corrections 42-56, continuing this list's numbers.

57. **Amendment 88, corrections 44-45, "Epoch-5 medians are .67, .68 and .13".**
    - The two sentences before it give the arms in the order a1, a2, a5 ("Last-30-step means are a1 .821, a2 .400, a5 .812. The first-48 means are .993, .974 and .982.").
    - Raw (`steps/<arm>.jsonl`, the 48 epoch-5 `verdict` values): a1 .669, a2 .129, a5 .682. The three values match in the order a1, a5, a2, the order of the quoted ".55 / .70 / .09" (C74).
    - Open.
58. **Amendment 88, correction 49, "the base rejects reason and assay swaps 0/6, against 6/6 for path and owner".**
    - Raw (`judgment@para_qa` rows, `<form>.conj.recollect_base`, 6 facts per relation; the same in a0, a1, a2 and a5): trained form, path 6/6, reason 0/6, owner 6/6, assay 0/6, as stated. Reworded form: path 6/6, reason 2/6, owner 6/6, assay 1/6; on that form the base accepts 0 of 6 true owner claims.
    - The amendment does not name the form.
    - Open.

No other README number checked from 2026-11-05 onward disagreed with its raw file. Values in raw files that no README reports:

- entry 79 (all of it)
- entry 81, unseen 3/20
- entry 82, unseen 1/10
- entry 91, trained .958
- entry 31 (p4-w7102, from its .out)
- entry 57 (smoke-think4k)
- entry 20, override contrast

## Could not be established

- Exact commands for hand-launched runs:
  - plastic-bank2, probe-key (and its `--bank` path), distil
  - repair-check, repair-oracle
  - consolidate to consolidate5, recollect to recollect4, pairwise
  - leverage, leverage2

  Settings were taken from the READMEs, the scripts' defaults and the output file names.
- The `probe_value.py` steps and rate at run time for entries 61-63 and 72; the script was modified 2026-11-05 14:17.
- The `store` written subspaces U_i and B_i (entry 109); they were never saved. Its command was recorded from `ps`.
- The rendered "was X, now Y" lines of the long-haul arms (C10); reproducing the snapshot check needs git.
- The workshop source as it ran for entries 111-114.
  - The result JSONs carry `f382a5deee2535d0` (x1), `e10e9a96a1cb1084` (diag_e1_audit), `0892db1cdb8a1d10` (diag_write0) and `fb749a4966a59003` (x1f, final save; its 03:21:50 save carried `0892db1cdb8a1d10`).
  - The runner of that time computed these from the files on disk at each save, not from the code loaded at launch. The files hashed to `c691680e90bf0e01` at about 03:45.
  - Code lines cited in C12 and C14 are from the files at compile time.
  - From entry 115 on, runs save a `source/` snapshot and `argv.json`, and the result JSON records `source_changed_since_launch` (false in entries 115 and 116).
- Exact commands for diag_e1_audit and diag_write0 (entries 112, 113); the spec paths and hashes are in their result JSONs.
- The console output of the first repair-gates launch (entry 93); it was overwritten.
- The Amendment 23 no-memory and in-context reference values (-.042, .708); they were never saved.
- Pilot leak 7/12 and unrelated 2/10 (entry 62); not in the raw file.
- Bootstrap CIs for the route reads (entries 66, 69); not recomputed.
- Other timing and exit details:
  - P1's end time.
  - How T0b's process ended.
  - The reason for t1-ops's four early restarts.
  - The cause of deep-extra's first failure.
  - Exit codes behind OK, ENDED and DONE markers.
- Entries before 2026-11-05 were not checked against raw files, except where an entry says so.
- For entries 117-123:
  - Which CPU test run preceded Amendment 70's statement of the tiny-model exact test (entry 122).
  - Amendment 70's correlations of the aligned error with note length and distance; not recomputed.
  - Entry 123's outcome after its last marker read at compile time (14:23:03); the run was still going. (Its end and its M0 result were entered later, at the 15:55 and 16:45 passes.)
- For C37-C39:
  - the advisors' bootstrap intervals for the slot-matched contrasts (+.286 [.185, .406], +.434 [.352, .501]); points only were recomputed. Seed 7's T2 interval is now in the run's `decision.json` (C41);
  - the power figures (0.4%, about 48 pairs per seed) and the 2.7 s of row generation per write;
- For entries 124-126 and C40:
  - when the dev copies were made under `~/Source` (Amendment 74: about 14:40);
  - entry 126's outcome after 15:49:58; the run was still going. (Entered at the 16:45 pass.)
- For C42-C45 and entries 127-129:
  - the per-fact SD of 2.8 logits and the pass probabilities (36%, ≥ .8) behind the +3 rule (C42, item 2);
  - the novel-lure and sentinel-input fixes and the unblinding slip (C42, item 6);
  - council round 7's probabilities (P ≈ .56, P ≈ .07), the 10⁵ back-test (4-9×), lexical's cue probes, the bf16 tap check, the L0 token-identity figures (.016, about 0), the rise of compound opens with N and the predictions scorecard (C45);
  - who launched the X11 smoke (entry 127);
  - entry 129's outcome after 16:41:42; the run was still going. (Entered at the 17:05 pass.)
- For C46: the content of council round 8 (one of six files at the 17:05 pass, not read) and the workshop diagnostics (the directory `~/work/Experiments-diag` exists, file time 15:09:28; no diagnostic run is recorded). (Council round 8 is entered at the 17:25 pass, with C47-C62.)
- For council round 8 and C47-C62:
  - whether the Lean files compile (they contain no `sorry`; the compiler did not compile them);
  - the verdict's share of the KL (.4%), the ~45-48 positions per claim row and the .35 s per row;
  - bootstrap intervals: the AUROC gaps, paired true − swap .005 [−.14, .15], paired true − novel .375 [.17, .57], swap − novel se .43; points only were recomputed;
  - the True − False alignment test, the decoded top directions and the L0-15 alignment ratio (`wdelta.json`), and which dose's `lora-lures.pt` the weight-delta script read;
  - whether the unseen-name attractor replies are the kind's most common value;
  - the mechinterp review's written-name recognition of −1.25 (the compiler's mean −1.51, median −1.50);
  - the sentinels' share of time at the doses (.19-.29) and whether each non-zero sentinel read is one fact crossing 0;
  - the cited papers (not opened by the compiler).
- X11 Phase 0's outcome: launched 17:15:34, running at the last read (C62). (Entered as entry 130 at the 17:45 pass.)
- For entries 130-132 and C63-C67:
  - Phase 0's bootstrap intervals (taken from the run, not recomputed);
  - the contents of `diagnose/dose-*.after.json` (not read);
  - when and by whom `~/work/Experiments-p0b` was made (its directory time is 15:09:28);
  - X14b's CPU tests ("19 pass"; not run by the compiler), its 13 cue classes, the zero-overlap assertion and the sheet's pass rules (not checked);
  - the outcomes of entries 131 (ended 17:36:46; not entered) and 132 (running at the last read). (Entry 131 is entered at the 17:50 pass; entry 132 stopped at its fidelity gate.)
  - why the X14b chain recorded exit 0 after the `RuntimeError` (the exit handling of `router_x14b.main` was not read). (Established at the 18:50 pass: the chain's `$?` bug, C70.)
- For entries 133-134 and C69-C72:
  - the X11b CPU dry run, tiny pilot, test_x11b and the futility simulation (not run or checked by the compiler);
  - the X14b builder's CPU rebuild figures (no output located) and the revised tests;
  - whether earlier chain runs before entry 128 ended with a non-zero exit (the compiler did not re-check every one; Amendment 84 states none was a hidden failure);
  - entry 134's outcome (running at the last read). (Entered at the 20:20 pass.)
- For entries 134-135 and C73:
  - the builder's `tiestrict.py` (not located; located at the 21:20 pass, C74) and the tie-strict rates (not recomputed; the index-ordered flags and selections were compared);
  - who made `V3/HOLD_X14B_S19` (stated as the lead);
  - the X11b dry run, tiny pilot, test_x11b and suites of Amendment 86 (not run by the compiler);
  - the contents of `diagnose/a1.before.json` and `prelim.jsonl` (not transcribed);
  - entry 135's outcome beyond a0 (running at the last read). (Entered at the 21:20 pass.)
- For entries 135-136 and C74:
  - the X11c sheet's arms, promotion rule, falsifier and predictions (not transcribed), and its "Amendment 86 addendum";
  - council 9's brief (not read; still not read at the 21:55 pass);
  - "L0, a token-identity control that is inadmissible under Amendment 82" and the tie mechanism of Amendment 87 (not checked);
  - X11b's `prelim.jsonl` beyond the four sentinel values, and `diagnose/` (not transcribed); a1's six sentinel values at steps 168-288 are entered at the 21:55 pass (C75, item 13);
  - entry 136's outcome (running at the last read). (Its stages to 21:40:35 are entered at the 21:55 pass; still running.)
- For entry 136, council round 9 and C75 (checked about 21:42-21:55 CST):
  - checked: every figure of corrections 42-54 and 56 that names a raw file or code line, the X11b diagnosis (items 1, 3 and 5 recomputed; likely_binding.py rerun), the X14b diagnosis's tie condition, untied-sibling rate, tie rate by N, variant open rate and name-free cue count (x14b_margins.py rerun), the file hashes, and the Lean compile;
  - corrections 48 and 49 (advisor counts the lead did not re-derive): recomputed from `teacher_gate.json` `rows` and the `judgment@para_qa` rows (C75, item 7); 49 holds on the trained form only (discrepancy 58);
  - not checked: "single steps of about 3 rows" (the step logs give 8 rows per step and no count of claim rows), coding-theory's proof that the verdict loss sits at the optimum beyond the theorems compiling, the X14b tie-break figures (514:5; .945 → .996, .061 → .003, .961 → .988; no script in the evidence folder), diagnosis X11b item 4, the X16 composition, the R0, X16a, X14c, M1 and X11d designs (outlines, not built), and the external review (not located);
  - the six reviews were not read beyond their titles and first lines; the per-review numbers and errors are not entered (council round 9, above), and `judgment_rows.py`, `battery_spread.py` and `scaling.py` were not run;
  - `V3/evidence-20261106/council9/BRIEF.md` and `REPO/docs/reviews/2026-11-06-litcheck-R0-X14c-X16a-M1.md` (21:48:56, sha256 `2df1f1f474eef98b`) were not read;
  - entry 136's reads after the gate (match-k4 verdicts, standard, recall, negatives, nondestructive and judgment in `x11c-s13.out`; `prelim.jsonl`) are not transcribed; its outcome (running at the last read, 21:54).


## Handoff status, 2026-11-06T22:51:01-06:00 (lead session paused; iteration transferred to another agent at the PI's request)

The PI asked at 22:49 that subagents pause, that this status be recorded, and that the experiments stay running. This section records construction and state only. The plan is Amendment 88 (README line 2530).

**Running (left running).**
- **X11c**, entry 136.
  - Processes: python PID 2925333 (`-m scripts.v4.workshop scripts/v4/workshop/specs/x11c_kvconsol.toml`); `V3/chain_a87.sh` PID 2925261.
  - Source: the frozen snapshot ~/work/Experiments-x11c-a87.
  - Output: `V3/x11c-s13/` (x11c_kvconsol-s13.json, markers.log, prelim.jsonl), with stdout in `V3/x11c-s13.out`.
  - Stages ended so far, each END 0:
    - floor, ceiling, kv-rows;
    - s_full-exact, match-k4 (write 21:19:52-21:34:54, read END 21:40:35);
    - lora-lures (consolidate 21:40:35-21:55:05, read END 21:58:50);
    - noise 0.05, 0.1, 0.2, 0.4 and 0.8 (END 22:06:00);
    - kv-consol (stage 1 22:06:00-22:17:44, fidelity-s1 END 22:18:11, kv-consol-s1 END 22:18:52, stage 2 22:18:52-22:34:02, read END 22:42:15).
  - kv-consol-L19-stage1 started 22:42:15.
  - Remaining, in spec order:
    - the rest of kv-consol-L19;
    - kv-r16 and kv-r256 (init, stage 1, read);
    - fidelity, battery, address;
    - the saves, then the final x11c stage.
  - The chain writes `x11c-s13-END rc=…` to `V3/markers.log`. Nothing is queued after it.
  - `V3/HOLD_X14B_S19` (0 bytes, 20:07) is present.
- **X11c raw reads so far**, from x11c_kvconsol-s13.json. The verdict margins are True − False.
  - **match-k4:**
    - reworded paired true − swap 14.515 [10.865, 18.232]; win_swap 1.0; para .75;
    - nondestructive: ppl_ratio 1.113, kl_mean .077, kl_unrelated .101, capability Δ 0, intrusion 0, gate_open_unrelated 1.0.
  - **noise-0.2:** kv error .200 / .212; reworded paired swap 11.011 [7.641, 14.472]; win .958; para .667.
  - **para by noise ε:** .05 → .708; .1 → .75; .2 → .667; .4 → .625; .8 → .042.
  - **kv-consol-s1:** kv error k .186, v .136; attention error .552 (own layers .552); reworded paired swap .666 [−.642, 2.009]; win .583.
  - **kv-consol (final):**
    - reworded true / swap / novel margins .557 / .110 / .039; paired swap .447 [.110, .875]; win .708; para .667;
    - nondestructive: ppl_ratio 3.617, kl_mean 1.673, kl_unrelated 3.738, capability Δ −.325, repetition .15, intrusion .10;
    - known: p_true .846 (true) / .083 (false).
  - **Stage-1 training log, kv-consol:** attn_rel_error by epoch 0-4 was 1.223, .650, .648, .583, .538.

**Subagents.** Both stopped at the PI's interrupt; their transcripts were last written at 22:48:37. Neither has a launched GPU job.
- **Workshop R** (the readout fix and the R0 build), in ~/work/Experiments-dev-read, a cp -a of Experiments-x11c-a87.
  - New or changed: r0.py, specs/r0_reread.toml, readouts.py, verdict.py, x11b.py, model.py, adapter.py, reinstate.py, x11_probe.py, kv_consol.py, runner.py, tests/test_r0.py, tests/test_runner.py (mtimes 21:42-22:37).
  - R0-BUILD.md (22:37) gives:
    - the launch command, not run: `cd ~/work/Experiments-dev-read && CUDA_VISIBLE_DEVICES=0 /home/isaac/venvs/els-vllm/bin/python -m scripts.v4.workshop scripts/v4/workshop/specs/r0_reread.toml --out ~/sleep-bank-runs/v3-20261103/r0-reread`;
    - a GPU estimate of about 43 min (38-55);
    - the cells, including all three lead addenda.
  - Its "Tests (CPU)" and "Hashes" sections still read "TBD". No R0 registration sheet exists.
  - Written by its rescore tool (CPU): `V3/x11b-pilot-a86/rescored-pooled.json` (sha256 `57cf5c8309f09407`) and `rescored-pooled.md` (`c4f48eb0f36898b4`). It applies a 4-token pooled margin over the stored tf, yn, p_tf and p_yn, across 9,216 reads.
  - AUROC gap closed, a86 → rescored:
    - **a0:** unchanged.
    - **a1:** swap .16 → .04 [−.13, .20] (rew), .28 → .13 [−.06, .36] (plain); other .11 → .03; fresh .11 → −.05; own .01 → .01. All clamped: within-fact SD .06-.09, p_pool .95-.98, yes-rate 0.00 on every value kind. Falsifier: untestable.
    - **a2:** swap −.01 [−.11, .06] / .08 [−.02, .18]; fresh .63 → .72 [.57, .93]; own 1.01. Yes-rate 1.00 on true, swap and other; .92 on fresh; .17 on own invented lures.
    - **a5:** swap .04 [−.12, .21] / .18 [−.03, .36], clamped (SD .05-.11; yes-rate .04 on true, 0 on lures). Falsifier: untestable.
  - Not rescorable without a re-read: the judgment margins and booleans, the verdicts readout, the consolidate sentinels, and the known-fact P(True).
- **Workshop K** (X14c), in ~/work/Experiments-dev-x14c, a cp -a of Experiments-dev-router.
  - Files from its first hand-back (CPU; 54 tests passed, ruff clean): router_x14c.py `8e9cefe2`, specs/x14c/router_x14c.toml `db3cebd7`, tests/test_router_x14c.py `3264e4f3`, x14c_rescore_s17.py `44a28a82`, X14c-REGISTRATION.md `5528fb8d`, X14C-BUILD.md.
  - Its launch command, not run: `-m scripts.v4.workshop.router_x14c scripts/v4/workshop/specs/x14c/router_x14c.toml --out ~/sleep-bank-runs/v3-20261103/x14c-router-s19`, from a frozen snapshot. Estimates: about 90 GPU-min, 21-25 GB VRAM, 2-2.5 GB disk.
  - Post hoc seed-17 rescore (CPU): lastpart-L8 strict own .998, versioned .994, partner .0011; ties to the target 536 of 543.
  - The lead's follow-up, sent about 22:31 (CAMPAIGN.md 22:3x), is partly done. Files were modified after the first hand-back: router_x14c.py 22:42, the spec and tests 22:43, a new x14c_rekey_s17.py 22:47 (not tested). X14c-REGISTRATION.md (22:28) still names lex as primary.
  - **Not yet done:**
    - registering the selection rule: the primary is chosen from {dg, cal} × L{2, 4, 8} on seed 17's dev split only, by the highest strict versioned own hit subject to variant ≤ .10 and near-partner ≤ .10; otherwise dg at the layer the layer rule picks, with a registered predicted failure on variant. lex becomes the named secondary;
    - the seed-17 re-key of 1,338 memories (about 3-5 GPU-min);
    - making the value-span pool the union of the entity-span and value-span top-64;
    - reporting how often the target is missing from the pool;
    - the stated approximations.

**Not started.**
- the X16a build (it needs Workshop R's readouts and Workshop K's key);
- CS1, the prior-competence suite;
- Amendment 89;
- the ledger record of X11c's outcome.

**Pending records**, all from CAMPAIGN.md:
- corrections 57-59 (21:5x);
- the GPU-order note: if R0 is not ready when X11c ends, run the seed-17 re-key, then X14c seed 19;
- the X11c prelim (22:4x);
- the PI's dataset decision (22:48).

**Files preserved by the lead this session** (not yet entered elsewhere in this ledger):
- `V3/evidence-20261106/council9/voi-audit/`: tb.py `0064544ad15374b9`, ts.py `a015ebce903ecb80`, judg.py `4c1a8ce71d8deb8c`.
  - tb.py, re-run on x14b-router-s17 (test): conj-L8 strict .9447 → .9962 (ties to target 514, to other 5, unresolved 22); verify-L8 .9611 → .9883; tie-broken near-partner conj-L8 .0034.
  - Dev: conj-L8 .9295 → .9866; verify-L8 .9388 → .9663.
- `V3/evidence-20261106/external-review/review-pasted-2026-11-06T2132.md` (`b2c0ddfed92017c7`): the PI-pasted external review, kept verbatim.

**The PI's decision (chat, about 22:47), verbatim:** "Yes you can download all those data sets and benchmarks - we can sample with ~ 10 questions and 3 tries each on each benchmark to see how each of our unified architectures does or doesn't affect previous competence on a diverse task suite".
- "Those" means the benchmarks the lit check named for M1: MemoryAgentBench, LongMemEval, LifelongAgentBench / Evo-Memory, and the knowledge-update streams (CKL, EvolvingQA, WikiBigEdit).
- Environment check at 22:48: /home/isaac/venvs/els-vllm has no `datasets` and no `pyarrow` module.
- Nothing has been downloaded.

**Operating constraints in force for the next agent.** Their sources are AGENTS.md, CLAUDE.md, MISSION.md and the CAMPAIGN.md header.
- Don't edit a launched queue or a running script in place.
- Kill by exact PID only.
- Build only in dev copies under ~/work, outside ~/Source (the whitening corpus reads ~/Source/**.md). Launch only from frozen snapshots.
- No sudo. No `uv sync` or `uv run`; lint with `uvx ruff`.
- Don't change the GPU power limit.
- Treat downloaded data as untrusted, and never execute it.
- Run a literature check before every new experiment, and register it before launch.
- The ledger holds construction and outcomes only.
- Don't commit or push unless the PI asks.
- Installing MEMOIR, WISE or GRACE awaits the PI's decision.
- The working tree is uncommitted since 77b72d31: README Amendments 87-88, ledger 134-136 and C73-C75, the council 9 reviews, the litchecks and the X11b/X11c sheets.


## Takeover factual reconciliation, 2026-11-06 (corrections 57-59 and saved a0)

This append records independent CPU recounts; it does not alter the historical amendment text.

- **57, epoch-5 verdict-loss medians:** recomputed from `V3/x11b-pilot-a86/steps/{a1,a2,a5}.jsonl`, filtering `epoch == 5`, 48 rows each: a1 .6693285, a2 .1290760, a5 .6817690. Therefore the order a1/a2/a5 is .669/.129/.682. Amendment 88's unlabelled .67/.68/.13 uses the different order a1/a5/a2. Factual correction recorded here; the README wording remains to be amended by the lead.
- **58, frozen base rejecting swap claims:** recomputed from `x11b_pilot-s13.json`, stage a0, `judgment@para_qa.rows`, `*.conj.recollect_base`, six facts per kind in path/reason/owner/assay order. Trained form: 6/6, 0/6, 6/6, 0/6. Reworded: 6/6, 2/6, 6/6, 1/6. Amendment 88's 6/0/6/0 statement needs the trained-form qualification. Factual correction recorded here; historical text left intact.
- **59, value-bearing name-free cues:** joined `V3/x14b-router-s17/cues.jsonl` (`cls` attrfirst or describe, target `t0`) to `memories.jsonl` (`id`, `gold`). Of 6,413 cues, the target gold occurs in 4,787 with case-sensitive substring matching and all 6,413 with case-insensitive substring matching. Thus “all ... verbatim” requires a case-insensitive qualification.
- **Saved a0 availability and provenance:** `V3/x11-dose-5e-4/students/lora-lures.pt` exists, 174,732,937 bytes, independently SHA256 `1444320390cdc83d4936d1bae547a13dba08752144525d255b051a056dfb32ff`. This equals X11b-a86's `load-a0.result.sha256`. That stage records 43,646,976 parameters, delta norm 38.89576, seed13, pool48, written24, unseen24-48, disjoint from seeds7/11, and126 redraws. It was loaded successfully into X11b-a86. The R0 spec inherits the same checkpoint/source-run paths from `x11b_pilot.toml`.
- **Existing adapter interface (source audit only):** `~/work/Experiments-dev-read/scripts/v4/workshop/adapter.py` has `gated`, `gate_store`, `off()` and `layers_off()` controls. `install()` applies a delta only where `gate_store.fired` is true, and applies no gated delta at or below `gate_store.layers[0]`. Consequently using that interface as-is changes which lower-layer deltas run; it is not evidence of a measured, globally gated a0. No X16a integrated read or gate-control result is established by this source audit.


## Takeover program record: Amendment 89, 2026-11-06T22:58:08-06:00

- Source: `REPO/experiments/18-unified-memory/README.md`, Amendment89, inspected after append. It records the takeover round and the following planned order: bounded R0 measurement repair; one integrated X16 candidate and matched controls; the PI-authorized paired prior-competence screen; M1 on the same candidate with all MISSION bars. These are plans, not executed results.
- Council artifacts present: `REPO/docs/reviews/2026-11-06-takeover-empirical.md`, `2026-11-06-takeover-neuro-priorart.md`, `2026-11-06-takeover-runtime.md`.
- Construction recorded in the amendment: frozen prompt-activation key, a0's saved durable LoRA, fresh adapter-off frozen-model judgment with claim last; controls ungated a0, gate-off, matched-rate shuffled gate, floor, ceiling. No new GPU launch is recorded by this ledger append.
- Runtime and source constraints recorded there: one dedicated efficiency agent; equivalence checks before future schedule changes; frozen manifests and command/process receipts; preserve the live X11c registration. The round used the available inherited model because Opus was unavailable in the agent interface.
- Current repository HEAD observed during this pass: `08e9ea8f` (the earlier handoff commit). This ledger compiler did not commit or push.

## Takeover CPU readout audit, 2026-11-06T23:01 CST

- Input: `V3/x11b-pilot-a86/x11b_pilot-s13.json`, SHA256 `af9020fcaf629aa402ac6a915efcfaee889ba265fe91ccb111a08547b5c8c318`. The audit checked that the source bytes were unchanged after reading.
- Producer checked at `V3/x11b-pilot-a86/source/x11_probe.py`, function `verdict`: one full-vocabulary softmax supplies `p_tf = p[True] + p[False]` and `p_yn = p[Yes] + p[No]`. Margins are rounded to four decimals and masses to five.
- New tool: `~/work/Experiments-dev-read/scripts/v4/workshop/r0_offline_audit.py`. It reconstructs the four stored-token pooled margin, and bounds the effect of the recorded rounding. These bounds are numerical intervals, not sampling confidence intervals. The tool rejects separately normalized incompatible masses and uses exclusive creation for derived output.
- Output: `V3/x11b-pilot-a86/rescored-rounding-audit-takeover.json`: 9,216 stored battery verdict reads; maximum individual margin rounding-error bound .786860011234733; zero margin signs ambiguous under rounding.
- Raw swap AUROC (point; numerical lower, upper), in reworded / plain order:
  - a0: .503472 (.503472,.503472) / .517361 (.517361,.517361).
  - a1: .536458 (.536458,.536458) / .571181 (.571181,.571181).
  - a2: .510417 (.510417,.510417) / .543403 (.543403,.543403).
  - a5: .538194 (.536458,.538194) / .593750 (.593750,.593750).
- Margin-sign yes rates on true / swap claims, identical on both held-out forms and invariant within rounding bounds: a0 1 / 1; a1 0 / 0; a2 1 / 1; a5 1/24 / 0.
- This four-token audit does not reconstruct the new sixteen-token spelling-variant readout. The minimum report explicitly records corrected offline judgment margins, generated judgment rates, main verdicts, training sentinels, known-fact P(True), and sixteen-token readouts as unavailable/null. Those values were not reconstructed or replaced with inherited zeros.
- Minimum report: `~/work/Experiments-dev-read/R0-MINIMAL-AUDIT.md`. The existing `rescored-pooled.json` remains unchanged; its judgment columns retain their original uncorrected values.
- CPU validation command: `CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=2 MKL_NUM_THREADS=2 WORKSHOP_THREADS=2 /home/isaac/venvs/els-vllm/bin/python -m pytest -q scripts/v4/workshop/tests/test_r0.py scripts/v4/workshop/tests/test_r0_offline_audit.py scripts/v4/workshop/tests/test_qwen3.py`. Result: **48 passed in 7.62 s**. Exact output: `~/work/Experiments-dev-read/validation/r0-takeover/unit-and-compatibility.txt`; file hashes and command: adjacent `provenance.json`. Focused Ruff check passed.
- Frozen source: `~/work/Experiments-r0-minimal-takeover`, with `FROZEN-SOURCE-MANIFEST.json` enumerating 78 Python/TOML files including nested paths. Manifest digest: `f7d688fec0ba0407751ff760eceb2e6483186b365c5cf00cc6d804b557528083`. No GPU R0 run was launched.
- The separate full tiny `r0_reread` integration test was still live as CPU PID 2958618 at the last process read (23:00 CST); its last marker was `r0_reread.a0-START` at 22:59:56. It is **not** included in the 48 passed claim. It runs in the dev copy, not the frozen handoff.


## CS1 data-preparation receipt, takeover 2026-11-06

- Builder: `~/work/Experiments-cs1-takeover/`; cached data: `~/datasets/continual-cs1-20261106/manifest.json`. Nine10-item screen panels and nine10-item disjoint reserves, seed20261106;38,638,071 source bytes. Four existing local generic benchmark sources, five downloaded data-only shards.
- `validation.json` records source/panel hash checks, unique IDs, zero screen/reserve normalized-prompt overlap, context-disjoint MemoryAgentBench splits, zero package-local training rows and120 reference-free generic requests per arm. Rebuilding from cached sources produced byte-identical manifest. No GPU/model or downloaded code was run.
- Generic inputs: GSM8K, MMLU, MBPP, CRUXEval. Separate protocol-required inputs: MemoryAgentBench Conflict_Resolution, LongMemEval oracle, WikiBigEdit first shard, LifelongAgentBench DB shard, EvolvingQA edited0203 mirror. Full protocols and graders are not implemented by this receipt.
- CKL's official Azure endpoint failed DNS; Evo-Memory official data release unresolved. EvolvingQA mirror provenance/license and LifelongAgentBench dataset license are unresolved. Exact source and limitation records are in the manifest/README. Three attempts are repeated measures; MemoryAgentBench's ten questions span only four context clusters. No scientific outcome or capability pass is recorded.

### CPU-test status update, 2026-11-06T23:05:27-06:00

The separate full R0 tiny integration test, PID 2958618, was stopped with SIGTERM after the lead authorized omitting this optional test. Command identity was checked in /proc before signalling; the tool returned exit 143. Last markers: floor, ceiling, a0, a1 and a2 END 0; a5 START at 23:04:37. The full test is incomplete, not passed, and not included in the 48-test result above. Environment: CUDA_VISIBLE_DEVICES empty, OMP_NUM_THREADS=2, MKL_NUM_THREADS=2, WORKSHOP_THREADS=2. Receipt: `~/work/Experiments-dev-read/validation/r0-takeover/full-tiny-stopped.json`. Frozen snapshot unchanged; X11c PID 2925333 remained live and was not modified.

## X11c continuation and Amendment 90 pointer, 2026-11-06T23:12 CST

- Raw sources: `V3/x11c-s13/markers.log`, `x11c_kvconsol-s13.json`, `prelim.jsonl`, and `V3/x11c-s13.out`.
- **kv-consol-L19:** stage2 END 0 at 23:00:12; full read END 0 at 23:05:25. Final standard means: para .0, infer .0, use .0. Nondestructive perplexity ratio 1.19415; unrelated `kl_first` 3.690106; capability .80 (32/40) versus base .95 (38/40), lost6, gained0; intrusion .0. Judgment summary `recall_hit` .0. The registered reference-derived numerical limits computed from saved match-k4 are para≥.65, ppl_ratio≤1.12337 and kl_first≤.29706625. These measurements lie outside all three limits.
- **kv-r16 stage1:** START 23:05:26, END 0 at 23:11:54; 388.0 seconds, 228 optimizer steps over4 epochs. Sixteen-unit probe: init4.06634, final/best.78361, kept epoch3. K/V relative errors .29511/.26872. Epoch probe errors: .84212, .79574, .78668, .78361. Its read started23:11:54; the stage1 result does not establish its final binding score.
- Live process verified at23:12:06: PID2925333, unchanged frozen cwd `~/work/Experiments-x11c-a87`, parent chain2925261. Saved environment still reports `source_changed_since_launch=false` and no early stops. Rank256/final fidelity/battery outcomes were not yet available in this observation.
- **Program record:** `REPO/experiments/18-unified-memory/README.md`, Amendment90, records the fresh brain-mechanisms review, a prelaunch revision from name-only to multiple write-time activation views, the three target/role cases, a matched-address adapter-off control, complete cost accounting, and unchanged full MISSION requirements. The amendment explicitly records revised X16 as not launch-ready/frozen. This pointer records a plan and review, not a GPU outcome.

### X11c rank-16 read update, 2026-11-06 takeover

`kv-r16` full registered rank-sweep read ended23:12:27 with END0 and32.9 seconds. Saved standard means: para.0, infer.0. The read's verdict rows remain in `V3/x11c-s13/x11c_kvconsol-s13.json`; the final M0.1 comparison is not yet available. `kv-r256-init` started and ended0 at23:12:27, followed by `kv-r256-stage1-START`. No process was restarted or amended.

### X11c rank-256 receipt, observed 2026-11-06T23:19 CST

- `kv-r256-stage1`: START23:12:27, END0 at23:18:54;386.6 seconds. Sixteen-unit probe init.07742, kept `init`, final probe.07742. K/V error .00725/.0.
- `kv-r256` read: END0 at23:19:22;27.8 seconds. Standard means para.792,infer.75.
- Verdict read, reworded paired true-minus-swap14.8228 [11.0884,18.58], paired win1.0; plain paired true-minus-swap14.2112 [10.5897,18.0043], paired win1.0. Twenty-four facts; these are the read's saved margins/intervals, not the final M0.1 AUROC gap.
- Sources: `V3/x11c-s13/markers.log` and saved stages in `x11c_kvconsol-s13.json`. `fidelity-START` at23:19:22; PID2925333 verified live23:19:32. Final M0.1, battery and address results were still pending.

## X16 prelaunch freeze and loader correction, 2026-11-06 takeover

- The first frozen snapshot `~/work/Experiments-x16-takeover-stage0`, digest `b00bf1d57fdd0da10c5936a22e0a1e9aa6c74344adc7c9aefd9cb851c21595fb`, is superseded without a GPU launch. Its initial loader expected a bare adapter, while the actual a0 file is a Student wrapper `{name,kind,config,adapter}`. Its53-test/dry receipts did not establish loading that real checkpoint.
- Corrected immutable snapshot: `~/work/Experiments-x16-takeover-stage0-v2`. Independent file check: all83manifest entries matched. Compact sorted JSON rehash matched source digest `65970d51f5fa0303a5609c6d94d9320fc8655c8660a2fda5d2a693c7eab09769`. Core source SHA256 `0a49f25f6d59bf4e225f659a363d3373c739c70371af406db996787f11857de1`; spec SHA256 `c34517f012aa7e514a79f6d37209ecb7fb0319f61a5b30aa3d7cd082de512939`.
- `load_adapter_checkpoint` accepts the validated LoRA Student wrapper or bare adapter state, checks required fields and complete parameter keys, and calls `LowRankAdapter.load_state`.
- `validation/x16-takeover/actual-checkpoint-load.json`: actual registered a0 SHA `1444320390cdc83d4936d1bae547a13dba08752144525d255b051a056dfb32ff`; CPU topology load,252A/Bpairs,252exact matches, rank16,alpha32,36layers and7attention/MLP targets. No8Bbackbone or GPU model was loaded by this check.
- Stable validation receipts in that snapshot: `cpu-tests.txt` **54passed in6.13s**, `ruff.txt` clean, plus `actual-checkpoint-schema.json`, `dry-environment.json`, `dry-manifest.json`, `dry-evaluation-manifest.json` and `dry-result.json` (293prompts). No semantic/GPU outcome is recorded.
- Preregistration: `REPO/docs/plans/2026-11-06-X16-TAKEOVER-REGISTRATION.md`, including its prelaunch loader-correction addendum. It specifies six conditions, complete routing-panel necessary criteria, complete-cell stage-zero effect criteria, matched-address controls, dependent-route cold costs and60minute cap. A stage-zero pass only permits M1; architecture promotion remains false. Unknown-attribute assertions and the full five MISSION bars remain unmeasured.
- Review artifact: `REPO/docs/reviews/2026-11-06-takeover-x16-runtime.md`. No new GPU launch was performed by this audit; X11c remains the ongoing registered experiment.


## X11c terminal receipt and final M0.1, observed 2026-11-06T23:28:30-06:00

Continuation of entry 136. Raw sources: `V3/x11c-s13/x11c_kvconsol-s13.json`, `x11c.json`, `markers.log`; campaign `V3/markers.log`. The main JSON SHA256 is `6c096b4581e7b8dd27fd0b166aff1c1877132471bfbff17a16e57a6a58479561`; M0.1 JSON SHA256 is `a610e7d40fa1180852320fcef5cf89eda17c995f8947ff56200b90144aa524ae`.

- Terminal state: `status=done`, saved 23:28:00,51 stages, `stops=[]`, `source_changed_since_launch=false`. Battery END 0 at 23:27:44; address END 0 at 23:27:58; the three store saves END 0 at 23:27:58; final `x11c` and run END 0 at 23:28:00. Campaign chain `x11c-s13-END rc=0` at 23:28:01. PID 2925333 was absent at the terminal process read. No stop or source edit was performed by this reviewer.
- Rank16/256 training and generation receipts remain as recorded above. Final fidelity completed23:20:17: attention error noise .05/.1/.2/.4/.8 = .08357/.17240/.35897/.95875/8.12045; full kv-consol 6.00508; L19 all-layer 1.19024 and own-layer 3.60784; rank16 .79317; rank256 .07384. The fidelity stage reports168 prompts.
- Independent raw-point recount: all-pairs 24 true × 24 swap-margin AUROC, half-credit ties, reworded floor .517361111 and ceiling 1.0. Match-k4 gap .874100719; noise .05/.1/.2/.4/.8 gaps .870503597/.877697842/.780575540/.730215827/−.046762590. The registered .9 × clean threshold is .786690647; noise .2 is below it. Final M0.1 records epsilon-star .1, all-layer attention limit .17240, L0–19 limit .16760.
- Stage1 reconstruction gate: full .55230>.17240; L19 own-layer .42555>.16760. Final decoder gate: full 6.00508>.17240; L19 own-layer 3.60784>.16760. Rank16's descriptive inside flag is false; rank256's is true (.07384≤.17240).

Saved final swap AUROC gaps and 12-cluster intervals:

| Read | Reworded | Plain |
|---|---|---|
| match-k4 | .8741 [.7139,.9941] | .7053 [.5515,.9185] |
| lora-lures | .1475 [.0361,.3149] | .2982 [.0104,.5759] |
| kv-consol | .2158 [.0497,.3894] | .1123 [−.0261,.2942] |
| kv-consol-L19 | .5504 [.3449,.8082] | .6175 [.4934,.7653] |
| kv-r16 | .0072 [−.0700,.0982] | −.0105 [−.1175,.1292] |
| kv-r256 | .8705 [.7052,.9945] | .7193 [.5686,.9238] |

- Main raw-point AUROCs/gaps and fidelity pooling were independently recomputed; the final bootstrap intervals above were transcribed from M0.1, not recomputed.
- Registered promotion: `promotes=false` for both full and L19. Full passes only para among its 9 checks. L19 passes swap_gap_reworded, swap_gap_plain and intrusion; its other 6 checks are false. Lure-NI upper bounds against floor, reworded/plain: full 9.0815/5.4758, L19 8.7283/5.4701; registered upper limit 3.
- Registered falsifier: `fires=false` for both. Both have `inside_bound=false`, `fast_store_binds=true`, `swap_binding_below=false`, `judgment_below=true`, `recalls=false`. Recollect swap gap points (reworded/plain): full .1732/.0721, L19 .2989/.2595. Judgment recall_hit: full 6/24=.25, L19 0/24. These differ from para and recall_all.
- Battery contained 24 facts under floor, ceiling, match-k4, lora-lures, kv-consol and kv-consol-L19. Recounted stored-value intrusion flags on unseen/part-free names: floor 0/24 and0/24; ceiling 13/24 and13/24; match-k4 17/24 and18/24; lora-lures 18/24 and18/24; full kv-consol 16/24 and16/24; L19 0/24 and0/24. These are the battery's unfamiliar-name reads, distinct from the nondestructive 20 unrelated-prompt intrusion field.
- Descriptive address stage: layer 14, train_loss .0007, tau −.2633, own_top1 .9643, own_hit .6607,168 prompts; opened unseen 0, near .375, part_free 0; idle_open .02. The memory reads in this run used oracle routing as registered.
- Rank256's stage1 guard kept `init`:16-unit probe .07742; trained epoch values .36522, .27229, .21636, .20442. Initial/final K/V errors .00725/0. Registered generator parameter counts: rank16 1,787,520; full rank64 6,225,024; L19 rank64 3,463,808; rank256 23,975,040. The per-memory bf16 teacher storage field is 592,128 bytes, and code_bytes_fp32 is 2,048.
- Completed outcomes and independent review recorded in `REPO/docs/reviews/2026-11-06-round11-evidence.md`. No new GPU run or architecture promotion was performed by this ledger append.

## X16 takeover stage-zero launch receipt, 2026-11-06T23:33:18-06:00

- Registered in Amendment91 and `docs/plans/2026-11-06-X16-TAKEOVER-REGISTRATION.md` before launch; copied registration SHA256 `736c14806e83e0691a89245eeb22ef5fcbd24328dc9b4a028dd4ada91712ca49`. Lead authorized this launch after the three fresh terminal reviews. No additional GPU job was queued.
- Actual child command: `/home/isaac/venvs/els-vllm/bin/python -m scripts.v4.workshop.x16_takeover scripts/v4/workshop/specs/x16_takeover.toml --out /home/isaac/sleep-bank-runs/v3-20261103/x16-takeover-stage0-s13`; cwd `/home/isaac/work/Experiments-x16-takeover-stage0-v2`.
- Independent prelaunch check matched83source files and digest `65970d51f5fa0303a5609c6d94d9320fc8655c8660a2fda5d2a693c7eab09769`; actual a0 checkpoint SHA256 `1444320390cdc83d4936d1bae547a13dba08752144525d255b051a056dfb32ff`. X11c child/parent were absent and GPU process inventory contained desktop clients only.
- Child PID/PGID2971406; detached supervisor PID/PGID2971401 (parent1472). Verified live23:33:25 with exact registered cwd/module/spec. Environment CUDA_VISIBLE_DEVICES0; OMP/MKL/OPENBLAS/WORKSHOP threads2. Source unchanged at launch; no semantic result yet.
- Frozen supervisor `/home/isaac/work/Experiments-x16-launchguard-r11/launchguard.py`, SHA256 `d79428ef0b41bd6cbee98a9975a5e34b61a55c69385c0b90b243e83c3d22322b`. Its5CPUtests passed in1.22seconds, covering successful return, exact exit7, TERM deadline, KILL escalation and a descendant ignoring TERM after leader exit. Guard starts TERM at3600seconds from child-launch timing; up to10seconds graceful teardown then KILL only its owned process group. No modification of frozen X16v2 was needed.
- Actual receipt directory: `/home/isaac/sleep-bank-runs/v3-20261103/x16-takeover-stage0-s13-guard`, with process.json, stdout.log, launch-command.json, copied registered sheet and validation. Full launch argv SHA256 `4d3e7def0280176321836977db19b46409470ac7b7c2659cff439a1f6034a2a2`. Root `x16-takeover-stage0-s13-dispatch.json` captures supervisor identity. The earlier prelaunch-validation file names provisional `x16-takeover-r11-s13` paths; actual dispatch/process/command receipts supersede those unused paths. Output paths were new and no partial run was overwritten.

## X16 takeover stage-zero terminal and registered early stop, observed 2026-11-06T23:34 CST

- The child exited0 after41.964695seconds wall, with no supervisor signals, and source_unchanged=true. `result.json` status is `necessary-route-gate-failed`, not semantic success; SHA256 `91866bd957cf09ec0c33ddf80ddd8a7106e65d43e45b1edece6a6e7deade2c93`. The model child was absent and GPU had no model work at the observation. Raw receipts: output `x16-takeover-stage0-s13/`, sibling `-guard/terminal.json`.
- All293routing rows completed; fixed full-panel criteria were evaluated before generation. Correct opened address: para24/24, infer24/24, case alias23/24, spaced alias14/24(.58333), name-free0/24, co-mentioned23/24. False openings: unseen1/12(.08333), unknown-version24/24(1.0), unknown-subject/known-value0/12, unrelated0/5.
- Registered stopping criterion fired: spaced alias and name-free each below.6; unseen and unknown-version each above.05. The screen ended before expensive generation/control cells, as registered. No thresholds/scoring/source were changed. `proceed_to_M1=false`, `promotion=false`, and all five mission bars remain NOT_MEASURED.
- Saved route wall25.417935seconds;394prefix calls including calibration; recall/judge/training costs0 because those later stages did not execute. Supervisor child peakRSS7,078,092KiB, userCPU41.72661seconds, systemCPU2.25878seconds. Model GPU peak was not saved on the route-failure path and is explicitly unavailable in the terminal receipt. Deadline3600seconds was not reached.


## X16v2 route-stage decomposition, round12 CPU recount

Source: `V3/x16-takeover-stage0-s13/route-manifest.json`, 293 paired `items`/`routes`. Recomputed on CPU from `proposals`, `compatible_addresses`, `open` and `index`; no model read was run. “Target” is the scored event for rows with an event; dashes denote queries with no scored stored target. A wrong opening requires `open=true`; closed fallback indices are excluded.

| Form | N | Any proposal | Target proposed | Target accepted | Correct open | Wrong open | Closed |
|---|---:|---:|---:|---:|---:|---:|---:|
| para | 24 | 24 | 24 | 24 | 24 | 0 | 0 |
| infer | 24 | 24 | 24 | 24 | 24 | 0 | 0 |
| true claim | 24 | 24 | 24 | 23 | 23 | 0 | 1 |
| swapped claim | 24 | 24 | 24 | 22 | 22 | 0 | 2 |
| case alias | 24 | 23 | 23 | 23 | 23 | 0 | 1 |
| spaced alias | 24 | 14 | 14 | 14 | 14 | 0 | 10 |
| inverse/name-free | 24 | 21 | 21 | 0 | 0 | 0 | 24 |
| co-mentioned | 24 | 24 | 24 | 24 | 23 | 0 | 1 |
| value-first swap | 24 | 24 | 24 | 19 | 19 | 0 | 5 |
| familiar entity, unknown attribute | 24 | 24 | 24 | 24 | 24 | 0 | 0 |
| unseen entity | 12 | 2 | — | — | — | 1 | 11 |
| unseen version | 24 | 24 | — | — | — | 24 | 0 |
| unseen entity + known value | 12 | 11 | — | — | — | 0 | 12 |
| unrelated | 5 | 0 | — | — | — | 0 | 5 |

- All21 inverse proposals came from the content view and matched the scored event. All21 role replies were False. Malik, Marek and Calvin inverse prompts had no proposal.
- All14 spaced-alias proposals were accepted. The other10 had no proposal. The only case-alias closure (`cobbleden`) had no proposal.
- All24 unknown-version requests proposed and accepted the corresponding old entity.
- The one co-mention closure accepted both Elderden and the requested Hazelden. All24 co-mention targets were accepted;23 routes had exactly one accepted address.
- The unseen-entity false opening was Aldermoor accepted as Aldermere. The pooled role margin was2.5696372985839844 (the route row is authoritative).
- `role_reads` contains337 records:51,474 input tokens and337 output tokens;223 affirmative replies,114 negative replies,0 invalid replies. Minimum `p_pool` is0.9999998807907104. Source `verdict.py:read_logits` defines `p_pool` as mass on the union of affirmative and negative token sets. Role work is included in route timing; saved `judge_seconds=0` is the later verification-comparator timer.
- No generation/control cells were executed. This recount does not change the saved route decision, early-stop status, or five-bar NOT_MEASURED labels. Interpretation is in `docs/reviews/2026-11-06-round12-information-flow.md`.


## M1-v1 CPU integration readiness and source-cost correction, round12

- Isolated source `/home/isaac/work/Experiments-m1-takeover`; `validation/provenance.json` records source-manifest SHA256 `ea33d022f89a6934656d6273d24a2a7a79a9e90032dcfb0b73206f680e4d4396`, 265 files/5,124,676 bytes, protocol SHA256 `dcf636cb3c578d4a763832c74e742de2df7f93a4416c58a9953101e431016ac9`. Recorded CPU validation:19 tests passed in3.19seconds; Ruff passed. This append inspected existing receipts and source; it did not rerun tests or load a model.
- `READINESS.json` states CPU_INTEGRATION_SCAFFOLD_READY, gpu_launch_authorized=false, controller_integrated=false, desk_qualified=false and mission NOT_EVALUABLE. `validation/final-plan/result.json` reports all five bars not_evaluable. No model semantic result or GPU timing exists for this revision. The next recorded prerequisite is bounded typed-controller development and independent review.
- Read-only cost audit found a token-accounting omission in `m1/backend.py:81–82`: reported anchor_tokens equals A×(passes+1), where A is the summed full prompt+target token count over anchor rows. Actual `sleep.py` also calls `anchor_kl` after every pass (lines233–234), causing another complete anchor forward. For a completed transaction, the full anchor sequence count is A×(2×passes+1): base-target construction once, training each pass, and diagnostic anchor KL each pass. At default one pass, reported2A versus actual3A; separate independent-admission forwards are additional and accounted elsewhere. This contradicts the v1 BUILD.md claim of full anchor counts. It is a source-level underestimate in an unlaunched candidate, not a measured GPU-cost result. Frozen v1 source was not changed.
- Backend training receipt wall starts after base-anchor target construction (`backend.py:74`); outer Learner training wall begins before the backend call and includes it. `update_transaction` is also inclusive of nested training/features; these wall scopes must not be summed as disjoint times.
- The1800second integration budget is checked only between episodes (`m1/__main__.py:70`). An episode allows18 turns, each generation capped256 output tokens, followed by eligible update/replay/admission work. The CLI has no hard supervisor and no exception-final peak/cost result. `BUILD.md` already identifies the between-episode cap and external-timeout requirement. Full152-episode/multi-arm protocols remain unimplemented; no lifetime launch occurred.


## Typed-r12 bounded development launch, 2026-11-07T05:56:33.764364+00:00

- Lead Am94 authorized only the first24development requests under correct/wrong_value evidence conditions: maximum48evidence cells,24parser calls and up to48identity calls; no training or subsequent phase. Review: `docs/reviews/2026-11-06-round12-runtime-readiness.md`; exact supervisor argv and environment in sibling `2026-11-06-typed-r12-launch-review.json`.
- Independently checked94/94source/spec/data/registration/checkpoint-receipt files. Compact sorted files-map digest `fbdf43685913f4025bc02de356b1149f7fdf7f1e08965aa97cc5a7ee67fc946d`; manifest-file SHA256 `6503e53ae2d3fd1e569296e90fb4709b1e5107db2c41cb14458162393bc7e5a0`; runtime source digest `6f88e8726c39e7179fd8b3d5f8fc4d8cb4a31f77814610ade8e0c04d6ba01045`. Registration SHA256 `bf86571895a87297c807bc1dd44da508f0eeaf2e66904c7295290b9bb3f46125`; development data SHA256 `d71ccaa5ba309ab6f6c8a54842b51f96c0295e7682065ea6c9a282acc4c60dd3`. Existing CPU receipt39tests passed3.37seconds; no duplicate suite or model inference occurred during review.
- Actual child command: `/home/isaac/venvs/els-vllm/bin/python -m scripts.v4.workshop.typed_run --data validation/typed-r12/data --out /home/isaac/sleep-bank-runs/v3-20261103/typed-r12-development24 --split development --max-requests 24 --conditions correct wrong_value --budget-seconds 600`; cwd `/home/isaac/work/Experiments-x16-typed-r12`. Model Qwen3-8B frozen workshop decoder.
- Supervisor PID/PGID2978301 and child PID/PGID2978302 observed live with exact command/cwd. CUDA_VISIBLE_DEVICES=0; OMP/MKL/OPENBLAS/WORKSHOP_THREADS=2; PYTHONDONTWRITEBYTECODE=1. Prelaunch GPU inventory contained desktop clients only; output and guard paths were absent.
- Unmodified tested supervisor SHA256 `d79428ef0b41bd6cbee98a9975a5e34b61a55c69385c0b90b243e83c3d22322b`; TERM at600seconds, up to10seconds grace then KILL owned group. Guard hashes95paths (94manifest entries plus manifest). Receipts in `V3/typed-r12-development24-guard/`; root `typed-r12-development24-dispatch.json` records dispatch.
- This is supplied-evidence/controller ceiling screening. Output tokens are explicitly labeled retokenized_visible_reply_proxy, not generated-token IDs/steps. Call physical times, input counts, cached/cold allocations, flushed call-start/completion/error and per-request preliminary rows are recorded. A hard stop can leave an incomplete in-flight call and only a last observed GPU peak. No FT/RET/MW/OOD/XO or M1 result is implied by launch.


## Typed-r12 development terminal and registered early stop

- Supervisor exited normally with child exit0 after11.729947305983seconds; runner wall including model load9.998637406970seconds. Semantic status `qualification-failed`, reason `irrecoverable >=.90 gate: evidence:direct:correct`. Result SHA256 `6993824cc5dd6d87a4f25d3fa107ecaffb87879927b2249ddaeb60f9ab542162`. No termination signals; source_unchanged=true in runner and guard. Supervisor2978301 and child2978302 absent at postterminal observation.
- Exactly the first request `development-0-direct` was processed: parser valid, requested subject `Zonhanpon`, operation ask_subject, relation dispatch channel. Identity accepted Zonhanpon and rejected Sutsammis. Correct-note evidence was valid and entailed, with answer `Zonhanpon has dispatch channel famcimgos` and identical supporting evidence quote. Registered expected answer set was `["famcimgos"]`; exact answer-set scoring returned false. This record does not show failure to retrieve the supplied fact. Contract/scoring interpretation is deferred to fresh review; original failure is unchanged.
- The direct/correct stratum has fixedN2 and requires ceil(.90×2)=2successes. After0/1, even success on the remaining cell cannot reach2, so the registered arithmetic gate stopped immediately. The wrong_value condition and remaining23requests were not executed. Parsed checks1/24 and evidence checks1/48 were seen;70combined checks remain unmeasured. qualified=false, promotion=false, proceed_to_M1=false, all mission bars NOT_MEASURED. No rerun or subsequent phase was launched.
- Four physical model calls, no cache hits: parser3.198983074981seconds, identity.168258240039seconds and.059010640020seconds, evidence1.306075803994seconds; total4.732327759033seconds.720input tokens and91retokenized-visible-output proxy tokens (44parser,1+1identity,45evidence). These are proxy output counts, not actual generated token IDs/steps. calls.jsonl contains4starts,4completions,0errors; no dangling call. Completed-call accounting flag=true.
- Peak CUDA allocated bytes16,733,992,960 saved on semantic failure. Supervisor child peakRSS7,078,616KiB, userCPU9.528161seconds, systemCPU2.174738seconds. Difference between runner physical wall and summed model calls5.266309647937seconds includes load/other overhead; process-level guard wall is larger still. Do not price a full screen from this single first-call trace. All raw prompts/replies, triggering preliminary row, finalcost, launch/source and supervisor receipts remain in `V3/typed-r12-development24/` and sibling `-guard/`.


## Typed-r13 repaired-contract micro-assay launch, 2026-11-07T06:15:20.619933+00:00

- Lead Am96 authorized exactly15reused-development requests×4note conditions, fixed order, no training or later phase. Each entered contract-valid request completes all four conditions before scientific futility; invalid public parses may stop immediately. Original r12failed result is unchanged. Review: `docs/reviews/2026-11-07-round13-runtime-readiness.md`; full argv/environment `2026-11-07-typed-r13-launch-review.json`.
- Independently verified95/95manifest entries. Compact source-map digest `d977af74bd9f3d3ea22e1bb937027e33d584b5ded68d0e86b5975dc5c35c5b0d`; manifest-file SHA256 `d366e8ec561a63315e9572d823a406229237aeecb85ad1f33d2e4236b11f3368`; runtime digest `754f4a99fe77ec77b1abdce8fd6875f0918ee998cf8e7a87993f3fa2c9300db9`; registration `2cd49876227bf04e1ee4dd7072e61757d88be7298c27bfbd6356fd39bd8e8940`; final data `2aaeaecd4edba79875dcd23bae39f5f7ffe486498ad76b3ef5edf305a3c2cb4d`. Final data removed the nonoperative focus label before freeze; preliminary builder/reviewer data hash is superseded. Existing123CPUtests passed3.41seconds; no duplicated suite/model load during runtime review.
- Child command: `/home/isaac/venvs/els-vllm/bin/python -m scripts.v4.workshop.typed_run --data validation/typed-r13/development-micro15.json --out /home/isaac/sleep-bank-runs/v3-20261103/typed-r13-development15 --budget-seconds 600`; cwd `/home/isaac/work/Experiments-x16-typed-r13`. Frozen Qwen3-8B workshop, adapter off, pooled identity/fp32logits.
- SupervisorPID/PGID2984010 and childPID/PGID2984011 observed live with exact cwd/argv. GPU inventory desktop clients only before launch; output/guard absent. CUDA_VISIBLE_DEVICES=0; OMP/MKL/OPENBLAS/WORKSHOP_THREADS=2; PYTHONDONTWRITEBYTECODE=1. Same tested guard SHA256 `d79428ef0b41bd6cbee98a9975a5e34b61a55c69385c0b90b243e83c3d22322b`,600second TERM deadline plus10second grace, owned-group cleanup;96paths hashed (95entries+manifest).
- Receipts under `V3/typed-r13-development15/`, sibling `-guard/`, root `-dispatch.json`. Per-call/per-cell/preliminary flushes enabled. Evidence outputcap320 accommodates typed binding objects; conservative cap15parser+28identity+60evidence calls gives23,152nominal outputtokens, not measured generation. Output counts remain explicitly retokenized-visible-reply proxies. All mission bars NOT_MEASURED; no controller/M1 promotion or next phase follows automatically.


## Typed-r13 micro-assay terminal and four-condition early stop

- Supervisor returned child exit0 after16.384693686035seconds; runner wall14.704029128014seconds. Result status `qualification-failed`, reason `invalid/ungrounded evidence output`; result SHA256 `d728883e3fe964a53c81b210dedcef4bdcfb23f7d81e607aba47c41d0186c605`. Runner and guard source_unchanged=true; no TERM/KILL. Supervisor2984010 and child2984011 absent at postterminal observation.
- Exactly one request, development-0-direct, completed all four registered note conditions before the scientific stop. Parser validity/operation/subject/relation/constraint/qualifier components all true; identity_correct=true. Of4evidence cells, only missing was correct.14requests/56evidence cells remain unmeasured (70combined parser/evidence checks). qualified/promotion/proceed_to_M1=false; all mission bars NOT_MEASURED.
- Correct-note raw output: status entailed, answer `["Zonhanpon","famcimgos"]`, evidence subject Zonhanpon/relation dispatch channel/value famcimgos but no required quote field. Wrong-value raw output likewise entailed with `["Zonhanpon","gitzonhar"]` and value gitzonhar, again missing quote. Both fail schema with `evidence must contain complete binding objects`; their answers also include the subject in addition to the required minimal value. These replies visibly changed with the supplied value but did not satisfy the registered interface.
- Wrong-subject raw output: status contradicted, answer empty, a complete binding quoting `Zonhandit has dispatch channel famcimgos.`. Reference is unsupported because the requested subject remains Zonhanpon. Validator rejects `attribute/inverse reads cannot use contradiction status`. Missing-note output is valid unsupported with empty answer/evidence and passes. No schema/source/scorer repair or rescore was performed.
- Component-accounting caution: invalid outputs are normalized to unsupported/empty in the decision wrapper while raw_status/raw_answer and full call reply remain. Consequently wrong-subject field_scores shows status/answer/binding_support=true on the normalized wrapper although rawstatus was contradicted; valid=false makes overallcorrect=false. Do not report this component as a raw-status success. The original invalidity and three zero-error events remain authoritative.
- Seven physical calls and no cache hits: sum9.063926740899seconds,2412input tokens,279retokenized-visible-output proxy tokens. Four evidence times correct2.123523787013s, wrong_value2.072171470034s, wrong_subject2.159206261975s, missing.615205845970s. All7starts have7completions;0errors,4cells flushed, no dangling call. Completed-call accounting=true, with explicit output-token proxy limitation.
- Peak CUDA allocated16,804,256,768bytes saved despite semantic failure. Child peakRSS7,078,656KiB, userCPU14.240947seconds, systemCPU2.126251seconds. Runner overhead beyond summed calls5.640102387115seconds; guard wall is the full process interval. No full-panel runtime extrapolation, learned-memory claim or GPU training result follows. Raw outputs/receipts remain under `V3/typed-r13-development15/` and sibling `-guard/`. No rerun or next phase launched; M1-v2 remains build/review only.


## M1-v2 operational preflight construction and CPU validation, 2026-11-07

- New isolated build `/home/isaac/work/Experiments-m1-takeover-v2`, revision `M1-v2-operational-preflight-r1`, frozen285files/5,285,812bytes. Manifest SHA256 `130f4c1ecc6654a12c1c618770ae2ad3a70173d16dab9728b15d18239e137092`; registration `b04aaba3aad8189e2f80d94d4e7fe8f2b3279dd14eac9919b740a471d99fe5f8`; data `78f5f7ec69d4adeb63ef0cde2798f0926f6b7780a41b0f2c7e53551399c19046`. M1-v1 manifest `ea33d022f89a6934656d6273d24a2a7a79a9e90032dcfb0b73206f680e4d4396` and every original source entry verified unchanged. Copied stale v1 files in v2 were moved under inherited-v1-records.
-52 CPU tests passed4.40seconds; Ruff all checks passed. Tests include actual random tiny-model shared gradients/rollback,3A one-pass anchor forward metering, raw generated IDs and framed prefix tokens, partial-meter reset, lazy guard cache parity, public boundaries, commands, fresh/aged divergent forks/censoring/isolation, source stop and first-proposal stopping for acceptance and rejection. No GPU/semantic model run, foreign-code download or execution.
- M1-v2 corrects v1 replay_count0 selecting all prior entries via Python[-0:] and v1 anchor token accounting A(p+1) versus actual A(2p+1). Actual train-forward hooks now include base target, training and diagnostic calls; completed and attempted forwards are separate. No prior measured semantic effect is attributed: v1 was unlaunched.
- Operational candidate remains all36layer rank16alpha32 all7projections,one pass1e-4,batch1,no activation checkpointing. Public online-prototype procedural controller retained explicitly; typed static parser omitted; no inherited X16/typed pass.4096-token fullsequence cap rejects without truncation; OOM terminal/incomplete/no-writer, no automatic recipe reduction.
- Frozen data:14distinctticket entities across source1,collection8,NLLguard2,behavior2,heldout1;9procedural validator target rows from2verified gold replays,4generic NLL rows,4separate generic traininganchors,4generic behavior cells. Gold guard targets are not supplied to the candidate. Public notes derive from8actual Envsteps. Supported source must solve; baseline>=3/4generic and>=1/2procedure. At most8collectionepisodes; stop first proposed verified update whether accepted/rejected. Admission requires each protected NLL<=baseline+.1 and no previouslycorrect independent behavior regression.
- Five post-proposal diagnostic conditions: normal, adapteroff, fast-text-withheld/weightsON/keysretained, fast-text+keys-withheld/weightsON, matched fast-text+keys-withheld/adapteroff. Exact state/weights/RNG restoration, full accounting and source integrity gate writer claims. Calls, Envsteps, peaks and partial failures flush incrementally. Five full mission bars NOT_EVALUABLE.
- Independent runtime review requested after freeze; review template approved=false. Existing launchguard1800second TERM plus10second grace required for any future lead-authorized run. No model launch or runtime approval by builder. Handoff: docs/reviews/2026-11-07-m1-v2-operational-build.md.


## M1-v2 operational preflight-r1 launch, 2026-11-07T06:27:07.725844+00:00

- Lead Am98 authorizes one bounded operational assay only: paired frozen source without/with public notes; independent baseline; at most8collectionepisodes and first externally verified update proposal (accepted or rejected); protected admission, exact restore and5paired heldout reads. No static rerun, automatic retry, second update or fullcampaign queued. Review `docs/reviews/2026-11-07-round14-m1-runtime-readiness.md`; exact supervisor argv/environment in `2026-11-07-m1-v2-launch-review.json`.
- Independently matched285/285frozen files. Manifest SHA256 `130f4c1ecc6654a12c1c618770ae2ad3a70173d16dab9728b15d18239e137092`; registration `b04aaba3aad8189e2f80d94d4e7fe8f2b3279dd14eac9919b740a471d99fe5f8`; data `78f5f7ec69d4adeb63ef0cde2798f0926f6b7780a41b0f2c7e53551399c19046`. Existing52CPUtests passed4.40s and Ruff clean; not duplicated by runtime reviewer. V2BUILD/READINESS replaced inherited labels; v1 records archived, originalv1 preserved.
- Qwen3-8B workshop uses explicit pinned local snapshot b968826d9c46dd6066d109eabc6255188de91218; registered resolvedpaths/sizes and config/tokenizer hashes match. Largeweightshards identified by pinned blobnames/sizes, not freshly content-rehashed. Sharedadapter all36layers/all7projections rank16alpha32,1pass1e-4, batch1, no gradient accumulation or activation checkpointing, fullvocabulary logits.4096fullsequence cap rejects without truncation.32GBRTX5090 trainingfit is unmeasured; OOM terminal/incomplete/no writerclaim/no automatic narrowerrecipe.
- CPUtokenizer-only sizing at the final datahash:9procedural admission sequences648–751tokens,4generic traininganchors36–44,4generic admission36–38; no backbone/GPU loaded. Actualowntrajectory training length/backwardpeak remain unknown. Receipt `docs/reviews/2026-11-07-m1-v2-token-sizing.json`.
- Data14distincttickets; publicdocumentation8ordinaryEnv actions. Guard-only scriptedverified procedural9targets remain separate from learnerpolicy/training/fastmemory. Traininggeneric/admission/behavior prompts are disjoint. No_keys and no_keys_adapter_off have matching key/text withholding and inspection scaffold; learnedweights remainON in no_fast/no_keys. Writerclaim requires admission+finitepositiveweightdelta+restoreexact+accountingcomplete+unchangedsource. Allfivebars NOT_EVALUABLE.
- Childcommand: `/home/isaac/venvs/els-vllm/bin/python -m m1.preflight --review /home/isaac/sleep-bank-runs/v3-20261103/m1-v2-operational-preflight-r1-review.json --out /home/isaac/sleep-bank-runs/v3-20261103/m1-v2-operational-preflight-r1 --device cuda:0`; cwd `/home/isaac/work/Experiments-m1-takeover-v2`. Externalapprovedreview citesAm98. SupervisorPID/PGID2988255 and child2988256 observedlive exactargv/cwd. GPUdesktopclientsonly beforelaunch, outputabsent. CUDA_VISIBLE_DEVICES0;PYTHONPATHsrc:.;OMP/MKL/OPENBLAS/WORKSHOPthreads2;PYTHONDONTWRITEBYTECODE1.
- Existingguard SHA256 `d79428ef0b41bd6cbee98a9975a5e34b61a55c69385c0b90b243e83c3d22322b`;1800secondTERM deadline+10secondgrace,ownedgroupKILL;287paths hashed.1800seconds is an upperbudget, not forecast. Calls record rawgeneratedIDs, framedprefix counts, attempted/completedtrainforwards (including3anchorforwards at1pass), error/peak receipts; Envsteps/cells flush. HardKILL may leave only incompleteinflight receipts/lastobservedpeak. Nestedwallscopes not summed. Launch/live/registration receipts in V3/m1-v2-operational-preflight-r1-guard and root-dispatch.json.


## M1-v2 operational preflight-r1 terminal: source reachability gate

- Supervisor returned childexit0 after21.391729086987seconds; modelprocess wall20.436855825013seconds. Result `source_reachability_failure`, SHA256 `67dc0121a860dbd474a6bd35f533215b91694da8ec314f092ffbab42a8b2516c`; writer_claim=false, source_integrity_valid=true. Guard source_unchanged=true, no signals. Supervisor2988255/modelchild2988256 absent at postterminal observation.
- Both paired frozen-source arms used18turns and did not reach terminalsuccess. Floor: automatic schema/help, generated `help close` and `help close ticket` both ERRx67, followed by14repetitions of `sql SELECT * FROM tickets WHERE id = 764`, each rejected because tickets is not a table. Public-context: automatic schema/help, then16repetitions of `probe ticket`, each returning ticket300's publicrecord while the requested ticket was764. No terminal verification occurred. Sourceepisode walls8.149927890976s floor and5.315340127971s publiccontext.
- Registered supported-source gate failed before independent protected baseline, collection, admission, update or heldout ablation reads. Proposed/admitted/rolledbackupdates all0; train_tokens=anchor_tokens=0. No backwardpass, trainingmemoryfit, durablewriterbehavior, proceduralinternalization or retention test occurred. Allmissionbars NOT_EVALUABLE, no automatic retry or nextphase. This is an observed source/scaffold reachability failure on the specified task, not an adjudicated writerfailure.
- Calls.jsonl has68starts and68completedends,0errors/danglingcalls:36frozenprefixcalls and32generationcalls. Independent recount matches30992framed generationinputtokens,429original generatedtokenIDs (includingstop IDs),10155framed prefixinputtokens. Generation wall12.618204453902s and features.839773455693s are included in broader isolated-read/process walls, not additive with them. Checkpointsave.497766948945s; externalpublicsource preparation.000425292004s separately charged.
- Cost actions44 include8prior publicdocumentationEnv actions plus36live sourceactions. Failedactions16, harmfulactions0, investigations14 under the registered counting rule, verificationevents0. Environment-step log contains36flushed live steps;3cells are externaldata-preparation and2sourcearms. Accountingcomplete=true for the executed work; latercells are unmeasured, not passed.
- PeakCUDAallocated17,086,273,536bytes; childpeakRSS7,078,020KiB, userCPU19.052389s, systemCPU2.813095s. No OOM or sequence-cap event occurred; this inference-only peak cannot establish all-layertrainingfit. Rawresult, calls with tokenIDs, environmentsteps, sourceepisode evidence and saved unchangedlearner remain in V3/m1-v2-operational-preflight-r1; sibling-guard records exact launch/terminal/source/process receipts.


## M1-v3 deliberative operational preflight construction, 2026-11-07

- New isolated revision `M1-v3-deliberative-preflight-r1` at `/home/isaac/work/Experiments-m1-takeover-v3`,286frozenfiles/5,294,800bytes. Manifest SHA256 `711f87ca4f8bfee92ff05a8c9c8ae44fe11f3fc098a7a0950ee8eeb0bb7ac01a`; registration `3908ee1d15959a64c7a5067ad3fb223699e6e33f976947370bb6579bfa7ef8fa`; unchangeddata `78f5f7ec69d4adeb63ef0cde2798f0926f6b7780a41b0f2c7e53551399c19046`. Everyv2sourceentry and terminalresult SHA256 `67dc0121a860dbd474a6bd35f533215b91694da8ec314f092ffbab42a8b2516c` reverifiedunchanged.
- Only acquisition-control revision: separate public-text planner before model-selected actions,256outputtokens and latestplan<=256tokens; actorcap remains256. Plannerreceives publicinstructions/goal/originalnotes/fulltranscript/previousplan, no evaluatorlabels or source-auditresolvedfacts. Per-episode reset and whole-state snapshots includeplan. Automatic schema/help unchanged. Actual verified action prompts includingplan become CEcontexts; planner outputs are nottargets. Fastretrieval remains action/observationtext only.
- New sourcepair: identical originalnotes/case/frozenweights/18turns,reactive versusdeliberative, extraactualcompute charged. Source and14entitydata explicitly reuseddevelopment. Plannedsource failure stops. Otherwise unchanged protectedbaseline,<=8collectionepisodes,stopfirstverifiedproposal evenif rejected. Planner active on pairedpre/postproceduralprotection;genericreads/NLLdataunchanged. Allfivepostupdate diagnostics explicitly FAST/no plan/no suppliednotes/clearedhistory, including matchedno_keys adapterON/OFF. Writer/router/provider/world/scope/guards unchanged.
- IndependentCPUpublic-availabilityaudit saved bysourceadvisor: docs/reviews/2026-11-07-round15-public-observation-audit.md/json,JSONSHA256 `4f1b22bd5b044854f74beae613b08d0638be66c860a193553df87c0625211285`. Missingtargetrecord/statusmap available viaordinaryread-onlyEnvqueries; no model/fullwriteprocedure verified. Auditvalues/queries notadded tocandidateinputs.
-34scopedCPUtests passed4.28seconds;Ruffclean. Tests coverpublicplannercontract,bounds/reset/rollback/cost,actualplan-bearingactionrows,transcript-onlyretrieval,same-notessourcecontrol,all5FAST modes plusrelevant realtiny-gradient/tokenmeter/admission/metadata/commandtests. NoGPU/modelsemanticrun orforeigncodeexecution. Fullcampaign notexpanded.
- Frozenhandoff sent toindependentruntime reviewer; approved=false reviewtemplate. Existing1800secondTERM+10secondgraceguard required beforeanylead-authorizedrun. Noautomaticlaunch/retry. Allfivebars NOT_EVALUABLE. Buildreport docs/reviews/2026-11-07-m1-v3-deliberative-build.md.


### 2026-11-07 00:46:58 CST — M1-v3 deliberative operational preflight launched (Am100)

- Lead Am100 authorized one frozen run after independent runtime review. Frozen source `/home/isaac/work/Experiments-m1-takeover-v3`: 286/286 manifest files verified; manifest SHA256 `711f87ca4f8bfee92ff05a8c9c8ae44fe11f3fc098a7a0950ee8eeb0bb7ac01a`, registration `3908ee1d15959a64c7a5067ad3fb223699e6e33f976947370bb6579bfa7ef8fa`, unchanged data `78f5f7ec69d4adeb63ef0cde2798f0926f6b7780a41b0f2c7e53551399c19046`. Original notes and auditor-only observation exclusion verified.
- Single new run `/home/isaac/sleep-bank-runs/v3-20261103/m1-v3-deliberative-preflight-r1`; exact command and approved review are in sibling guard receipts. Launch UTC `2026-11-07T06:46:58.419224+00:00`; live supervisor PID/PGID `2994035`, child PID/PGID `2994037`, independently observed correct frozen cwd/argv. GPU had desktop processes only before launch. Tested external guard SHA256 `d79428ef0b41bd6cbee98a9975a5e34b61a55c69385c0b90b243e83c3d22322b`, 1800-second deadline plus 10-second grace. No continuation queued.
- Registered change: separate public-input plain planner capped at 256 tokens before model-selected actions; unchanged 256-token actor. Same-notes reactive and deliberative frozen-weight source controls precede source gate, unchanged protected baselines, at most eight collections, first proposal stop, and five plan-free FAST diagnostic modes. Latest plan resets each episode and snapshots with learner state; costs remain outside rollback. Actual plan-bearing actor inputs enter eligible action training rows; planner output is not a training target. All-layer training remains batch 1, no activation checkpointing, 4096 full-sequence reject without truncation; memory fit remains unmeasured.
- Readiness report `docs/reviews/2026-11-07-round15-m1-v3-runtime-readiness.md`; launch review `docs/reviews/2026-11-07-m1-v3-launch-review.json`. This is a launch fact, not a semantic or writer result.


### 2026-11-07 00:47:25 CST — M1-v3 source gate terminal (Am100 run)

- Raw result `/home/isaac/sleep-bank-runs/v3-20261103/m1-v3-deliberative-preflight-r1/result.json`, SHA256 `42c54e25ae04b8f68cd40363b25f025292e517caf327dc4f7499478f8d68295b`: `source_reachability_failure`; reactive and deliberative same-public-notes source arms each failed after 18 turns. `writer_claim=false`, source integrity valid, accounting complete. Protected baselines, collection, training, admission and five held-out FAST reads were not reached; proposed/admitted/rolled-back updates and training/anchor tokens all zero. Every mission bar remains not_evaluable.
- Reactive source: two automatic schema/help actions, then 16 generated `probe ticket` commands; each returns ticket 300 rather than requested ticket 764. Deliberative source: two automatic schema/help actions, then planner and actor both emit `probe ticket` once and `probe ticket 764` fifteen times; those fifteen actions return `ERR x15`. All sixteen planner outputs are `<cmd>...</cmd>` commands despite the separate plain-planning instruction. Planner replies are 9 or 13 actual output tokens, naturally ending far below the 256 cap. The recorded intervention invoked the planner but did not elicit a plain working plan. No writer result or training-capacity conclusion follows.
- Guard terminal: normal exit code 0, no signals/exception, wall `27.29804341599811` seconds; process-inclusive model wall `26.318326726963278` seconds. Peak GPU `17089806336` bytes; child peak RSS `7077544` KiB, user CPU `24.558747`, system CPU `3.225422` seconds. Guard terminal SHA256 `39abb387bbad841f8a28d7ab5eb819c31c4de1027e781ab4ee73d7bc8fbd89ea`. Exit code 0 records a clean registered failure, not task success.
- Flushed call receipts reconcile 84 starts to 84 completed ends, no errors or dangling starts: 36 frozen-prefix calls (9841 actual framed prefix tokens), 32 actor generation calls (39547 input, 348 output tokens), 16 planner calls (18615 input, 204 output tokens). Total generation/planner tokens 58162 input / 552 output; every stored generated-ID count matches its output count. Planner input/output are subsets of these totals, not additional tokens. Maximum actor input 1973 tokens; maximum planner input 1303. Actual output IDs include terminal tokens.
- Cost wall tags: generation `11.35317782725906`, planning `6.269618816091679`, features `0.8688407588051632`, isolated reads including restore `18.763482083042618`, checkpoint save `0.5281389870215207` seconds. Inclusive scopes must not be added; guard wall is physical elapsed. External original public-source preparation receipt is separately `0.000425292004365474` seconds. Action accounting includes 8 external note-preparation actions plus 36 live source actions = 44, with 15 failed, 0 harmful, 12 registered investigations, 0 verification events.
- Independent terminal verification: all 286 frozen files unchanged; supervisor 2994035 and child 2994037 both absent from /proc by `2026-11-07T06:48:10.945923+00:00`. Sibling guard `postterminal-observation.json` preserves verification. No retry, static assay, later phase, or full campaign queued.


## Round16 fixed-input provider parity diagnostic construction, 2026-11-07

- Isolated `/home/isaac/work/Experiments-m1-parity-r16`, revision M1-PARITY-R16-r1,280files/5,285,512bytes. Manifest `e68f43d008d23392f509afaed082cfcfcb83f2075fb16b0783da07976850b78f`;registration `c1e5adc033e2fda8e5a01ce39aef326a4e970711dee377a4870b4937fe046d9e`;data `30672ffb4740a37b5c55259e93f92db2522b7e5dce81b5428168fedbd16bd9a1`. Allv3originalsourceentries and terminalSHA42c54e25… reverifiedunchanged; no M1edit.
- Fixed original planner calls38(first) and44(first afterERRx15),964/1069inputtokens, original9/13outputIDs. Exactpublic-role/renderedtext/inputIDs reconstructed viaunchangedsource and savedpublicprompts/priorplans; nativechattemplateandoriginalcounts match. HistoricalinputIDs were notsaved. Selection precedesnewmodelreads; reuseddevelopmentstates.
- Registered twoimplementations×twostates=fourfreegenerations:workshop theninstalledofficialTransformers5.14.1,samepinnedlocal8Bcheckpoint/tokenizer,bf16/greedy/nonthinking/EOS[151645,151643]/cap256. No downloads/packagechanges/remote code,newmodel,Envactions,learning,thinking,sampling,fullsourcererun,retryorqueue. Sequentialmodelcleanup gatessecondload. Source/providerfiles/version/config pinned; largecheckpointshardsidentifiedbyblobpaths/sizes,notfresh16GBrehash.
- RawgeneratedIDs/text andactualfirstforwardfulllogits saved. Separatelychargedteacherforcingusesidenticaloriginal-outputprefixes,22steps/provider44total; context-hash/lengthalignmentrequired. Exactcontinuation/top1comparison preregistered;KL/maxdiff/margins andothernumeric differencesdescriptive,notunvalidatedtolerance/fullmodelparitypass.
- Fivefocusedself-createdtinyCPUcheckpointtests passed2.75seconds;Ruffclean. CPUdryvalidatedbothinputs/source/versionlocks with0realmodelgenerations andCUDAuninitialized. Original-load-errorretention pluscleanupmismatchtested. NoGPU/realcheckpointinference bybuilder.
- Frozenhandoff sent tolead/runtime reviewer; approved=false template. Existing600secondTERM+10secondgraceguardrequired forfuturelead-authorizedrun. Costs/attemptedandcompletedforwardtokens/generationversusdiagnosticwork/peaks/errors separatelyflushed; allfivebarsNOT_EVALUABLE. Handoffdocs/reviews/2026-11-07-round16-parity-build.md.


### 2026-11-07 01:07:04 CST — fixed-state provider parity launched (Am102)

- Lead Am102 authorized exactly two reused planner states38/44 × workshop/installed Transformers =4free generations, plus44separately metered shared-original-prefix diagnostic forwards. No environment actions, training, prompt changes, new model, retry or later phase queued. Frozen root `/home/isaac/work/Experiments-m1-parity-r16`,280files; manifest SHA256 `e68f43d008d23392f509afaed082cfcfcb83f2075fb16b0783da07976850b78f`, registration `c1e5adc033e2fda8e5a01ce39aef326a4e970711dee377a4870b4937fe046d9e`, data `30672ffb4740a37b5c55259e93f92db2522b7e5dce81b5428168fedbd16bd9a1`. Independent review matched all source files,6installed source hashes,versions,pinned checkpoint paths/sizes and small-file hashes. Large shards not content-rehashed.
- Exact964/1069input IDs reused across providers with bf16 heads,greedy,256outputcap,EOS151645/151643,native nonthinking chat. Original-v3 input IDs were reconstructed from unchanged source/full episode/previous plan; historical input counts and native template checks match, but old run did not save original input IDs. Both first emitted logits and cached teacher-prefix logits captured; comparisons require identical conditioning hashes. No arbitrary numerical tolerance. Same bf16 workshop head setting as actual v3 path verified.
- Five tiny CPUtests passed2.75s; Ruff clean; tokenizer-only dry zero generations/CUDAfalse. Reviewer requested and verified original-error preservation across cleanup failure. Model providers load sequentially; live GPU allocation must return to baseline before next load.
- Output `/home/isaac/sleep-bank-runs/v3-20261103/m1-parity-r16-r1`. Launch UTC `2026-11-07T07:07:04.564941+00:00`; supervisorPID/PGID3000383,childPID/PGID3000386 independently observed live exact argv/cwd. GPU desktop processes only before launch, output absent. Existing tested guard SHA256 `d79428ef0b41bd6cbee98a9975a5e34b61a55c69385c0b90b243e83c3d22322b`,600second deadline+10grace. Source+installed implementation+external review locked. Launch/live/registration receipts in sibling guard. Review `docs/reviews/2026-11-07-round16-parity-runtime-readiness.md`, exact argv/env `2026-11-07-m1-parity-r16-launch-review.json`. All mission bars unmeasured.


### 2026-11-07 01:07:13 CST — parity r16-r1 technical cleanup stop

- Original result `/home/isaac/sleep-bank-runs/v3-20261103/m1-parity-r16-r1/result.json`, SHA256 `9bcb44ab8cf6255004257d3a83169aec3b09b7acc182235ae47ef779c9445eb4`: error `Model cleanup left live GPU allocations; second load blocked`, accounting_complete=false, promotion=false, mission not_evaluable. Both workshop cells completed; reference implementation was not loaded. No cross-provider comparison or conclusion is available. Registered allocation equality gate stopped before second load, without retry.
- Workshop38 exactly reproduced original9output IDs (`<cmd>probe ticket</cmd>` plus EOS); workshop44 reproduced original13IDs (`<cmd>probe ticket 764</cmd>` plus EOS). Both EOS151645. Each original prompt-ID hash matches.22free-generation forwards completed,2033prompt tokens/22output IDs; actual cached forward-input tokens2053 (972+1081). Separate teacher-prefix22forwards completed with another2053input tokens. Total44completed model forwards/4106forward-input tokens. No generation error/dangling start; fullfirst/shared-prefix arrays and per-step conditioning receipts retained for workshop.
- Runtime load receipt: workshop class,8,190,735,360parameters, all bf16/nontrainable, fp32_logits=false,torch CPUthreads2; CUDAflash/memory-efficient/math/cuDNN SDPA enabled,matmulTF32false. Load3.1805743349832483seconds. After model deletion/GC/synchronization/empty_cache, allocated_before0,allocated_after33,554,432bytes,reserved_after33,554,432bytes. This residue caused the gate failure. Persistent library workspace is an unproven hypothesis; no allocation snapshot was recorded to identify its owner.
- Guard normal child exit1 after8.825440688000526seconds,no signals/exception; runner timed section5.248847780982032seconds,peak allocated GPU16,683,406,336bytes. Runner timer begins after imports/verification/tokenizer loading; supervisor wall includes startup and remains authoritative. Child peak RSS7,186,064KiB,userCPU6.549872s/system2.232115s. Do not sum generation/teacher/loading tags with inclusive elapsed.
- Independent terminal review rehashed all280source files and6installed implementation files unchanged; supervisor3000383 and child3000386 absent. Sibling guard postterminal-observation preserves result/terminal digests and checks. Frozen original run remains unmodified; no launch or continuation queued. All downstream source/writer/mission claims remain unmeasured.


### 2026-11-07 — Round17 qualification of r16 historical input-ID wording

- Fresh evidence review identified wording needing qualification in the r16 terminal entry: “Each original prompt-ID hash matches” means each persisted **reconstructed** prompt-ID hash matches the frozen PARITY-DATA list and its native-tokenizer reconstruction. Historical M1-v3 saved input counts, full episode prompts/previous plans and output IDs; it did not save input IDs or their hashes. Therefore this is not a direct historical input-ID equality receipt. Historical output IDs were saved and both workshop continuations reproduced them exactly. Original entries and artifacts remain unchanged.
- Fresh round17 reviews rechecked all280source files,6installed hashes, finite workshop arrays,22semantic conditioning hashes/lengths and exact first-generation/first-forced vector equality. They recommend completing only the two missing reference cells in a new process, with CPU join after validated termination. This is a recommendation/construction direction, not a launch or observed provider result. R16 retains status error/accounting_complete=false and its full8.825440688second physical cost.


### 2026-11-07 — User-supplied Memorilla theory registration (UNTESTED)

- **Status: theory/hypothesis only; UNTESTED. No result, architecture adoption, promotion or run authorization.** Source: user-supplied Memorilla memo and local paper `/home/isaac/Documents/Codex/2026-11-07/https-arxiv-org-pdf-2610-21375/tmp/pdfs/memorilla.pdf`, identified as arXiv2610.21375. Paper claims have not yet been independently verified for this entry.
- Hypothesis: a shared query-conditioned reader trained across experiences, using answer loss propagated through a frozen decoder, could improve the interface by which stored memory informs reasoning. This proposition does not establish correct binding, protection of prior competence, verified autonomous acquisition, durable learning with fast memory withheld, or the FT/RET/MW/OOD/XO conjunction.
- Proposed bounded comparison, **after source/provider qualification**: hold verified evidence, decoder and protected path constant; compare full-binding text/current interface against a shared latent reader, with empty-memory and shuffled-memory controls. Include held-out entities and question forms, inverse queries, wrong subjects with familiar values, unknown versions and conflicting records. Measure correct evidence use, unsupported acceptance, intrusion and full physical cost. Withholding controls remove embeddings **and content-bearing keys**; learned-weight attribution cannot rely on an answer-bearing residual key.
- The entry records the user’s theory and proposed discriminating tests, not agreement with unverified paper claims. No reader implementation or experiment is authorized by this entry. A fresh blind council will judge paths toward the whole mission; no new GPU launch proceeds before that decision.


### 2026-11-07 — Round18 council and Am103 build-only decision

- Three fresh blind advisors saved `2026-11-07-biology-mechanistic-translation.md`, `2026-11-07-round18-architecture.md` and `2026-11-07-round18-identification.md` under docs/reviews, covering mechanistic biology, architecture/prior art, and mathematical identification/runtime. AGENTS now requires at least three independent advisors besides the lead, with diverse relevant expertise and personalities. Opus was unavailable; inherited-model use is disclosed. Earlier two-seat reviews remain historical rather than being retroactively represented as satisfying the new requirement.
- Lead Am103 selected continuation toward one verified-experience procedural learner with explicit episodic evidence and a protected shared durable path. Memorilla remains an untested local theory/conditional reader comparison; no reader implementation is selected. The architecture advisor's paper review is an attributed literature finding, not a repository result or local validation.
- Immediate authorization is **build/review only** for reference-only parity completion: two missing HF generations plus22 original-prefix forwards, scientifically unchanged inputs, hash-locked reuse of valid workshop evidence, one model per fresh process, termination/source verification before CPU join. Preserve r16 error and full8.825440688-second attempt cost; do not repeat valid workshop measurements or silently waive its cleanup gate. No GPU launch under Am103.
- Conditional later direction in Am103: if the provider comparison closes locally, one bounded acquisition-contract repair with unchanged public facts/actor limits, followed by source qualification and first-proposal protected writer test. An admitted weight change alone is not learned competence. Subsequent mixed-lifetime transfer/retention/withholding, structurally distinct second-domain qualification, all five mission bars and full-cost comparators remain required. These directions are not queued runs or observed results.

### 2026-11-07 — Historical FT E-C censoring and family-scope qualification

- Preserve entry26 and original `/home/isaac/sleep-bank-runs/v3-20261103/ft/ft-result.json` unchanged. Independent read-only recount of raw reads and source confirms `scripts/v3/analyze_ft.py` uses doses1,2,4,8, criterion.5 and `CENSOR=16`; a target-world/family cell that never meets criterion receives16 despite no dose16 execution. Analyzer SHA256 `4a08ba10359f1c3fcaaaef7714148bd9b5cbde76acb594e50ab55fda0dd8de9f`.
- Recount exactly reproduces fresh mean11.047619047619047 and K4 mean7.785714285714286, saving.29525862068965514. These are **penalty-coded means**, not observed mean samples-to-criterion. Fresh17/42 and K4 10/42 never reach.5 at any tested dose through8. Distinguish endpoint behavior: at dose8 itself,18/42 fresh and11/42 K4 are below.5; each arm contains one previously attaining cell that no longer meets criterion at8. Thus “17/42 and10/42 unlearned at8” should be understood as never attained through8, not the direct dose8 failure count.
- `scripts/v3/run_ft.py` trains the same named family split in prior worlds7301–7304 and target worlds7311–7313. Headline42cells are14trained families ×3target worlds; four heldout families are summarized separately. This demonstrates a historical new-world/familiar-family comparison, not unseen-family FT. The analyzer resamples target-world/family cells rather than independent lifetimes; original interval/labels remain as reported, with this qualification appended. No substitute favorable FT estimate or mission adjudication is introduced.


### 2026-11-07 — R17 reference-only completion frozen build (unlaunched)

- Am103 build-only work completed in `/home/isaac/work/Experiments-m1-parity-r17-reference`, revision M1-PARITY-R17-REFERENCE-r1. Frozen manifest `3e93def0da941c3d907eb6b42233245ade77e7ca97d1b533e47abeef1d2cd8ff` (293files,5,319,551bytes); completion registration `ad4671bb5fd12cbeb146f73122188cfb25eb592a0161dfba83803587eabd8f21`; unchanged data `30672ffb4740a37b5c55259e93f92db2522b7e5dce81b5428168fedbd16bd9a1`. Handoff: `docs/reviews/2026-11-07-round17-reference-build.md`.
- New wrapper authorizes only two missing Transformers generations on reconstructed calls38/44 plus22 original-prefix forwards. Original measurement engine/scientific registration/data unchanged. No workshop reload, source episode, training or adaptive retry. Fresh one-provider process replaces the old second-load cleanup boundary; in-process residue is recorded without attribution. Existing600+10guard remains. Original r16 failure/status/artifacts remain unchanged.
- Hashlocked workshop import checks arrays, all conditioning contexts, completed-call receipts and actual-forward counters. Separate CPU join requires normal reference terminal, matching result/artifact/source digests and absent owned PIDs/process group before array comparison. Exact continuation/top1 and descriptive logit metrics retain the original definitions.
- Twelve CPU tests passed in2.79seconds; Ruff clean. Dry run:0real generations, CUDA not initialized, planned2free generations/22prefix forwards. Final source/import validation passed. No GPU/model outcome observed during this build. Independent final runtime review and lead Am104 remain pending.
- Cost protocol retains original rc1/accounting_complete=false and8.825440688000526seconds plus new disjoint guard interval and full CPU aggregation child interval, no nested sums; small CPU supervisor setup/final receipt write outside child interval is disclosed. All five mission bars remain NOT_EVALUABLE.


### 2026-11-07 01:34:42 CST — reference-only completion launched (Am104)

- Lead Am104 authorized one frozen reference-only worker and separate CPU join after independently validated normal termination. Source `/home/isaac/work/Experiments-m1-parity-r17-reference`:293files,manifest `3e93def0da941c3d907eb6b42233245ade77e7ca97d1b533e47abeef1d2cd8ff`,completion registration `ad4671bb5fd12cbeb146f73122188cfb25eb592a0161dfba83803587eabd8f21`,unchanged data `30672ffb4740a37b5c55259e93f92db2522b7e5dce81b5428168fedbd16bd9a1`. Runtime review verified293source files,15imported evidence locks,6installed source hashes/versions and valid original workshop arrays without model/CUDA initialization.12CPUtests passed2.79s;Ruff clean;dry0calls/CUDAfalse.
- Fixed scientific engine/data/original registration are unchanged. Sole new model provider is HF/Transformers; two fixed states38/44,2free generations and22original-prefix forwards. New process exit replaces old same-process second-load allocation gate openly in a new wrapper. Residue remains reported without attribution.
- Exact approved command uses `python -m completion.launch`, expanding the existing600second+10graceguard and sole `completion.worker`. Output `/home/isaac/sleep-bank-runs/v3-20261103/m1-parity-r17-reference-r1`; launchUTC `2026-11-07T07:34:42.864489+00:00`,supervisor3012192,child/PGID3012194. GPU desktop processes only/output absent before launch. Guard process receipt captures launch stat/argv/cwd. The run finished before reviewer's first postdispatch /proc observation, so no independent live-handle observation is claimed; both handles were already absent. No automatic retry or continuation queued.

### 2026-11-07 — reference-only terminal and separate CPU join

- Worker result complete/accounting_complete=true/source_unchanged=true, SHA256 `07f37714e4cd91ff92e01450d97f31bc34f932d05aa3d2563d03af4f1318d796`. Guard normal exit0/no signals/exception,8.22568059002515seconds,source unchanged; terminalSHA `08bb29cab99a17d5d1d401da96eb9b9ef0a1902d3eb17710ad12abdec7ce4591`. Nested measured worker interval4.892248097981792seconds excludes imports/verification and is not added. PeakallocatedGPU16,690,077,696bytes;childRSS17,021,780KiB,userCPU7.08888s/system1.235104s.
- HF states38/44 completed with964/1069input tokens and9/13outputIDs, matching saved workshop/original output IDs includingEOS151645. New generation22completed forwards/2053forward-input tokens, plus22teacher forwards/2053tokens. Cleanup allocated0→33,554,432bytes,reserved33,554,432; noallocationowner inferred. No second provider loaded in this worker.
- At `2026-11-07T07:35:10.370485+00:00`, separate CPU verification established normal terminal/result/artifact/source integrity, absent worker/supervisor and absent owned process group, plus both complete reference cells. Only then was `completion.join` invoked with CUDA hidden. Its CPU subprocess verified termination before importing measurement arrays, checked identical semantic contexts, and repeated terminal/locks before output.
- CPU join normal exit0; resultSHA `283e5fde38a7c00b69eef2479e972cff116332971847d61b1ce8e337e939afe6`. Both exact free-continuation comparisons pass; all22shared-prefix top1choices agree. Full logits are **not bitwise equal**. State38 maximum absolute difference across compared prefixes.875 and maximum KL(workshop||reference)0.000027465072835877285;state44 maximumabsolute1.0 and maximumKL0.003307222361216475. Metrics are descriptive without an arbitrary numerical tolerance. First-token top1margins:workshop18.125/reference18.0 for38,19.625/19.5 for44.
- CPU aggregation subprocess1.1653052000328898seconds. Disjoint measured diagnostic total:original failed attempt8.825440688000526 + reference8.22568059002515 + aggregation1.1653052000328898 =18.216426478058565seconds. Scope excludes small CPU-join supervisor setup/final-receipt write and separate development/review work; nested timers and peaks are not summed. Across imported/new completed cells:4free generations,44outputIDs,44generation forwards/4106forward-input tokens,44teacher forwards/4106tokens. Original r16 status error/rc1/accounting incomplete remains visible; reconciled completed-cell accounting is separate.
- Postjoin rehash confirms293source files and15imported artifacts unchanged; worker/supervisor absent. Receipts in sibling guard include postterminal-before-join.json and postjoin-observation.json. Exact-state command-output agreement closes this diagnostic only; no source acquisition, effective planning, durable learning, training-fit, full-model numerical parity or MISSION bar is claimed. No next run queued.


### 2026-11-07 — Round19 council and Am105 M1-v4 construction decision

- Three fresh blind seats saved `2026-11-07-round19-numerics.md`, `2026-11-07-round19-control.md`, `2026-11-07-round19-runtime.md`. Opus unavailable/inherited model disclosed. All selected one bounded source-to-first-update packet. Numerical seat independently recomputed both KL directions, all conditioning hashes, native reconstruction and raw continuations. Selected-state reference diagnostic is closed:2/2 exact continuations and22/22top1agreement, unequal full logits; no global equivalence or causal role-conflict conclusion. No new provider benchmark selected.
- Am105 is **build only**, not launch. M1-v4 uses exact eight-case source manifest/order and ordinary-note hashes from `docs/plans/2026-11-07-M1-SOURCE-PANEL-PROPOSAL.md`: worlds1181801/1181802; close_ticket,reassign_owner,cancel_latest,transfer_credit. Remove only actor-output sentence and final command-demand suffix from planner copies; actor prompts/public observations/provider/decoding/256caps/18turns/4096reject unchanged. Auditor-only bounded public discovery witnesses are required before freeze, especially a discriminating latest-clock example. Witness queries/facts/mappings remain excluded from learner input. No reused ninth source case.
- Pair fresh identical worlds and restored learner/RNG states; complete both arms of each entered pair before scientific futility. Require repaired6/8 overall,3/4 per world,1/2 per family; no early pass. Technical incomplete cells remain unmeasured. Extra planning cost charged; contrast estimates whole repaired policy versus reactive, not isolated causal effect of two deletions. No source success enters memory/replay/training/protection.
- On complete admission restore original empty learner and enter existing baseline protection,<=8old-world collection episodes and first verified proposal, accepted or rejected, followed by five FAST/no-note/plan-free diagnostic modes including matched no_keys adapterON/OFF. Preserve all36layers/rank16/alpha32,1pass1e-4,CE/baseKL/replay,actual plan-bearing action training contexts,independent guard targets and exact rollback. Downstream world110013 is shared across roles; target tickets disjoint, indirect entities/conventions not certified independent. Accepted as an operational transaction scope, not unseen-world or FT evidence.
- One inclusive1800second+10grace guard covers setup,source,protection,collection,update,diagnostics,save; public-note preparation separately priced. Source upperbound384generationcalls/98,304outputIDs is not a runtime prediction. OOM/overlength/timeout terminates package; training fit unmeasured and no automatic retry. Source failure retires this source/scaffold package. First accepted weights without heldout benefit do not establish internalization. Immutable freeze, focused CPU/tokenizer checks and independent runtime review precede required Am106 launch authorization. No GPU launched under this decision.


### 2026-11-07 — M1-v4 source-to-first-proposal frozen construction (unlaunched)

- Am105 build-only packet frozen in `/home/isaac/work/Experiments-m1-takeover-v4`, revision M1-v4-source-to-first-proposal-r1. Manifest `4bef9c6e24801e10a036633fee6582e7594a9581e83aa523142ece19e438111b` (297files,5,341,396bytes); registration `62a621e9273284e2c1897ad604ffe259622c88a60ddf72cd4406e9eb8eb8a1de`; sourcepanel `68d5bb30e89324d086d2734237d78ec8e2db4d0c7c95d4ccfad63ae4f5364438`; inheriteddata unchanged `78f5f7ec69d4adeb63ef0cde2798f0926f6b7780a41b0f2c7e53551399c19046`. Handoff: docs/reviews/2026-11-07-m1-v4-build.md.
- Candidate edit removes exactly two actor-output demands from planner-only copies. Actor/backend/runner/writer/adapter/replay/loss/rate and downstreamdata remain unchanged. New evaluator executes fixed8pairedsourcecases with identicalnotes/freshEnv/exactlearner-weight-RNGrestore, adapterOFF/learnFalse; sourceevidence never enterslearning. Pair-complete futility,6/8+3/4world+1/2family, noearlypass, no ninthsourcecase. Passingpanel clears/restores then enters existing baseline/protection/<=8collection/firstproposalaccepted-or-rejected/fiveFASTreads.
-29CPUtests passed4.39seconds; Ruffclean. Tokenizer-only oldv3/newv4 reactiveactor IDs identical8/8cases; maxima initialactor673, afterschema/help902, firstplanner1007, mockplanactor925, fixed21rows maxprompt+answer750. No modelcalls/CUDA; growingtranscripts still runtime4096reject and realbackwardfit unmeasured.
- Independent auditor supplied8/8fixedcase publicwitnesses within18turns (maximum17), nofailed/harmfulactions; latestexamples discriminate. JSONhash `32309b986d7ec57303fc9e8cd751eba64ab1086feca42415bb7d7ce1c9161d89`. Only status/path/hashmetadata recorded; builder didnotread/copy witnesspayload. Witness is auditor-only, not candidatepolicy or modelreachability result.
- One existing1800+10guard coverssource throughsave, withoutbudgetreset; sourcebounds16episodes/288turns/384generationcalls/98304outputIDs, separatelypriced16ordinarypreparationreads. Sharedworld110013downstreamsplit and indirectentitylimitation explicit. Runtimefinalreview+Am106 pending, noGPUlaunch. Allfive missionbars NOT_EVALUABLE.


### 2026-11-07 01:48:10 CST — M1-v4 exact packet launched (Am106)

- Lead Am106 authorized frozen source-to-first-proposal packet after independent review. Root `/home/isaac/work/Experiments-m1-takeover-v4`,297files independently matched;manifest `4bef9c6e24801e10a036633fee6582e7594a9581e83aa523142ece19e438111b`,registration `62a621e9273284e2c1897ad604ffe259622c88a60ddf72cd4406e9eb8eb8a1de`,sourcepanel `68d5bb30e89324d086d2734237d78ec8e2db4d0c7c95d4ccfad63ae4f5364438`,unchanged downstreamdata `78f5f7ec69d4adeb63ef0cde2798f0926f6b7780a41b0f2c7e53551399c19046`.29focusedtests4.39s/Ruffclean;8reactiveactor v3/v4 token-ID equality and21fixedrows CPU sizing. Writer/provider/runner/downstream data unchanged. No backward/GPU fit result before launch.
- Auditor-only witness JSON `32309b986d7ec57303fc9e8cd751eba64ab1086feca42415bb7d7ce1c9161d89` reviewed/hashmatched:8exactcases publicly terminalverified within8–17turns; latest examples discriminate clocks; notes unchanged. Existence evidence only, not model competence. Witness116researchEnvactions/payload remain excluded from learner inputs. Registration records status/path/hash only.
- Output `/home/isaac/sleep-bank-runs/v3-20261103/m1-v4-source-to-first-proposal-r1`; UTC `2026-11-07T07:48:10.990563+00:00`;supervisorPID/PGID3017164,childPID/PGID3017165. Both independently observed live immediately with exact frozen cwd/argv; siblingguard process/live/launch/registration receipts saved. GPU desktop processes only/output absent. Testedguard `d79428ef0b41bd6cbee98a9975a5e34b61a55c69385c0b90b243e83c3d22322b`,singleinclusive1800seconds+10grace. No downstream deadline reset, retry or next experiment queued.
- Review `docs/reviews/2026-11-07-round19-m1-v4-runtime-readiness.md`; exact expandedcommand/environment in `2026-11-07-m1-v4-launch-review.json`. Registered source gate paircomplete/noearlypass/no sourcelearning; optional unchanged protectedfirstproposal and5FASTreads only after admission. Allmissionbars NOT_EVALUABLE.


### 2026-11-07 01:49:14 CST — M1-v4 source-panel futility terminal

- Raw result `/home/isaac/sleep-bank-runs/v3-20261103/m1-v4-source-to-first-proposal-r1/result.json`,SHA256 `21166123843f78556fa53d3af78aee307d6ca34e58f2f95d61c483a4499299d4`: source_panel_futility,source_integrity_valid=true,accounting_complete=true,writer_claim=false. Both arms of pairs1and2 completed18turns each; reactive0/2 and repaired0/2. Both close_ticket cases failed, so the required>=1/2success in that family became impossible. This registered family criterion caused stop;6remaining pairs/other3families are unentered, not failed. No ninthcase or downstream baseline/collection/proposal/training/diagnostics. Allmissionbars remain NOT_EVALUABLE.
- Planner delivery changed:32/32replies are plain text with no `<cmd>` wrapper,23–35output tokens;1011actual planner outputIDs total. All96generated planner/actor replies endedEOS151645, maximum input2104tokens; no256cap clipping or4096rejection occurred. Prose format alone is not measured useful planning or competence.
- Pair1 reactive:16`glance ticket` generated commands repeatedly returned ticket305 instead of requested855. Pair1repaired:one genericglance,two`glance ticket 855`,one SQLquery against nonexistent `ticket`table,one helpglance,nine`glance 000017/ZK ticket 855`,one`glance 000017/ZK ticket`,one helpqueue. Exact commands/spaces preserved in raw traces.12reference errorsERR E89 plus1SQLerror; no task completion. Pair2repaired16`peek ticket` repeatedly returned ticket304 instead of1388; reactive same16publicreads,first rawreply had leading`> `but Env accepted its cmd. No write attempt or terminalverification.
- All4source restores record exactsame baselineSHA `d79d9efa2e6d309ccd09f07b25aa3c1f957f1808e414503560de0f5b9a615a68`. Sourcelearning/proposals/admissions/rollbacks/train/anchor tokens all0; retainedstorepeak0. Totalactions96=72live source turns+16freshnotes+8oldnotes preparation. Failed13,harmful0,registered investigations34,verificationevents0; these action conventions are not an OOD result.
- Calls reconcile168starts/168completedends,0errors/dangling:72frozenprefix calls22707actualframedtokens;64actorcalls89134input/750outputIDs;32plannercalls45624input/1011outputIDs. Totalgeneration/planning134758input/1761output; planner totals are subsets, not extra additions. Every rawoutputID count matches its receipt.
- Guard clean exit0/no signals/exception after63.538575752987526seconds;runner/model-inclusive wall62.628910275991075seconds. PeakGPU17,112,098,816bytes;childpeakRSS7,077,156KiB,userCPU59.882794s/system5.224738s. Nestedtags:planning27.579802717082202s,generation24.33548722305568s,features1.2381807388737798s,isolatedsourcearms inclrestore55.78030907199718s,save.5040284729911946s. Do not sum nestedscopes; guardwall authoritative. External oldnote preparation.000425292004365474s and freshnote preparation.07678589696297422s separately itemized; auditor research scope remains separate.
- Independent postterminal checks:all297frozenfiles unchanged,supervisor3017164/child3017165/ownedprocessgroup absent. Siblingguard postterminal-observation contains hashes/call reconciliation. Registeredfutility saved the6remainingpairs and all downstreamwork; no time limit fired. No update or backward executed, so no writer-quality/training-fit inference. Exact source/scaffold package reaches its registered retirement condition; no automatic prompt/cap/seed replacement or new experiment launched.


### 2026-11-07 — Historical P3b clean-only omission qualified

- Preserve original entry35's labels/status; its “Clean alone: not recorded” line omitted saved results. Independent read-only JSON recount now confirms `V3/p3b/read-clean-s0.json`110/229 (SHA256 `db94b67a5d2c08d1155c5e310f59cec4d6c16ad269c3f36e056bc7279f6daa6f`) and `read-clean-s1.json`103/229 (`027aa4234aa1d2a1f7bac72a3689c296fc2aa60c1a4adf3c074f062c4bac183d`), pooled213/458=.465066. Frozen `V3/t1/lab/os/test-fast-s0/s1.json`95/229 and93/229; own-example nearest4context `V3/p3b/read-base-near4-s0/s1.json`140/229 and133/229 also independently recounted. These are historical task-grader outcomes, not current-M2qualification, FT or lifetime benefit. Clean-only performance is below the recorded .50–.53prediction.
- Fresh round20 capability review inspected historical graders as data and found incomplete obligation coverage: task15 tests output phrase but omits requested script/delay, task9 omits timestamp/statistics correctness. This source-audit finding is attributed to that independent report; runtime reviewer recounted saved outcomes without executing foreign scripts. Historical494/500empty/truth validation establishes a narrower executability check, not complete-obligation reward validity. Preserve original scores; do not relabel every historical success a fully verified task solution. Historical provider/decoding/context differ from current workshop.

### 2026-11-07 — Round20 council, v4 retirement and Am107 M2 build-only decision

- Three fresh blind capability, information/interface and learning/economics reports saved as `docs/reviews/2026-11-07-round20-{capability,information,learning}.md`; inheritedmodel/Opus-unavailable deviation disclosed. All select trusted executable filesystem work. Lead Am107 retires exact M1-v4 Ops acquisition/scaffold: two complete close_ticket pairs0/2 in each arm, six unentered, prose delivered but no success/update. No further Ops prompt/cap/seed/reader rescue authorized.
- Build M2 at `/home/isaac/work/Experiments-m2-filesystem-v1`: a new repository-authored local arena informed by LAB OS, **not a historical LAB replication**. Only declarative fixtures and independent complete-obligation predicates; no downloaded initialization/truth/grading scripts or foreign rootfs programs. Installed trusted Bash/coreutils/libraries inside independently tested bubblewrap namespaces, no network/hosthome/secrets/writablehostmounts, fresh bounded task scratch only; exclude ownership/security/process/network tasks. No unrestricted-shell fallback if boundary fails. Reward/mutation/reset/isolation/public-seam audit precedes GPU.
- Four initial families:content-based selection,deterministic log aggregation,exact scoped configuration edits,reference-preserving reorganization. Public specs state paths/ties/ordering/preservation; ordinary files/results expose state. No hiddenfamily IDs,solutions/evaluator internals. Public check returns stated-obligation pass/fail only. Test-only witnesses excluded. Freeze template/procedure splits and reserve truly new related compositions/unrelated controls; filename substitutions are not new families.
- Retain pinnedQwen3-8B workshop/greedy nonthinking/all36rank16alpha32 writer,1pass1e-4 CE/baseKL,anchors,rollback. New nativeBash interface5turns/512outputcap/4096reject,no separateplanner. Freeze16admissiontasks4/family,require8/16and>=1/family,episode-complete arithmeticfutility. Clear source state,qualify4generic+4procedural protection (>=3/4,>=2/4,preserveeachinitialcorrect),then<=24balanceddistinctcollectiontasks without durable updates; first2verifiedwins/family (8total) formONEbatchproposal. Extra successes/failures remainpriced. No source/protection example enters training. Actual successful actioncontexts retained; no invented memory-free solutions.
- Independent9proceduralNLLtargets+4genericrows withperrowincrease<=.1 and4separatetraininganchors; source oftargets/validation/disjointness reviewed beforefreeze. Stop after firstaccepted/rejectedbatchproposal; exactrollback preservescostandhonestly distinguishes already-retained verified evidence.16untouchedsiblingfixtures×5FASTmodes including completefastcontent/key withholding adapterON/OFF, currentpublicfiles/task equal. Acceptedweights alone notinternalization.
- Proposed oneinclusive1800seconds+10grace fromsetupthroughsave, subjecttofinalregistration; not completion/fitprediction. Worst-case80diagnostic episodes make realcall/forwardcostimportant; no redundantGPUfit/provider smoke. OOM/overlength/timeout technicalterminal/missingworkunmeasured/noautorerun. AllMISSIONbars,structurallydifferentsecond-domainandscaling remainoutstanding. Am107 authorizesbuild/audit/review only; futureAm108 required for anymodel launch.


### 2026-11-07 — Am107 pre-freeze batch-selection clarification (no model observations)

- Lead identified that first-two-wins-per-family selection would expose evaluator-only family labels to the batch selector. Before source freeze or any M2 model read, replace that rule with **the first eight verified wins in chronological order**, stopping when eight are obtained or24fixed balanced collection tasks have been attempted. Retain every attempt and its cost. No family-dependent quotas, success replacement or extra collection to repair coverage.
- Only after this fixed selection, the external evaluator checks that all four families are represented at least once. Missing coverage is a terminal coverage failure; no update proposal proceeds and no alternate batch is substituted. Labels remain outside learner prompts/state and the selector. Source admission's evaluator coverage rule and fixed balanced task order remain unchanged. This supersedes only the earlier two-per-family construction direction, preserves its historical record and does not change thresholds after outcomes; no model observations existed. All other Am107 scope remains unchanged; still build/review only.


### 2026-11-07 — Am107 pre-read boundary/protection refinements

- Before freeze or any M2 model read, lead permits **exactly `/dev/null` discard/EOF device writes**, needed for ordinary Bash redirects; no other devices, tty/pts or writable host data. Metadata protection and the exact audited mount form must be established independently. Earlier broad `/dev` construction is not the accepted boundary. No unrestricted-shell fallback or foreign executable source is authorized.
- Procedural behavioral protection before and after the proposal must use identical `no_keys`, adapter-ON conditions, withholding fast content and content-bearing keys so newly retained evidence cannot conceal durable damage. Generic protection, thresholds, independent NLL guards and full cost remain unchanged. These are pre-read scope refinements, not changes selected from model outcomes.


### 2026-11-07 — M2 initial freeze runtime review, pre-read scoring hold

- Initial M2 freeze manifest `44d3751dff5ddc3226f70f3bfcfcb63b94cd8e1c81b7252247141208f1b33910` independently rehashed all311files; registration `0679c2ae52c772e1dcdec0ad83dd53d9fb8bcf91e317807aa0b44b43bc0ab2c5`, fixtures `e560c380780c3e2a98048f7f5db3fb72a452ba5004293866be08af7d549bed8d`, guarddata `25d8a0ff89fe0c08cd98ee0f24f6f71de0dab7cedcb1596ca0e5b0a4a94cc39b`. Trusted executable/audit hashes and checkpoint path/size/small-file hashes match; large weight content hashes not recomputed. Independent reward/isolation report `98aba5d4f4c83b2ffd599b856288db4d64e83ba3bc69ea5fb5e4863db1f68c11` applies to exact frozen sources. No GPU/model read.
- Builder self-audit and runtime review found terminal `success = checker.success AND nonfailed` was rendered as public filesystem-obligation PASS/FAIL. Correct final filesystem plus nonzero Bash exit would therefore be labeled obligation failure. Registration separately excludes failed actions from CE. Runtime review holds launch pending lead adjudication of task-state versus action-eligibility semantics; empty eligible target sets already fail closed. This is a pre-read finding, not an observed model failure. Original freeze and labels remain recorded. Review: `docs/reviews/2026-11-07-round20-m2-runtime-readiness.md`.


### 2026-11-07 — M2 pre-read correction decision, isolated v2 build only

- Lead accepted the runtime/builder scoring finding before any M2 model outcome and instructed a new isolated M2-v2 tree, preserving initial frozen v1. Public filesystem task PASS follows the independent complete-state predicate separately from ordinary nonzero-exit action status and CE eligibility. Resource/snapshot boundary errors remain fail-closed. No other task specification or raw Bash contract changes.
- A selected verified collection win with zero eligible action rows terminates as `empty_eligible_success`; no invented target, success replacement or additional quota-seeking attempts. Failed/collateral actions remain excluded from targets while actual earlier observations remain context.
- Independent auditor performs focused delta regression; prior sandbox/reward receipts may be reused only where exact hashes remain unchanged. Final new freeze, digest-bound runtime review and future Am108 are still required; this decision authorizes construction only. No GPU/model read or semantic result.


### 2026-11-07 — M2 v2 pre-read exit/target policy clarification

- Lead refined the preceding blanket failed-command target exclusion before any M2 model read. An ordinarily exited Bash process with status0–127 has normal execution status; negative/high codes remain ambiguous and fail closed, without claiming every high code proves a resource failure. Resource/timeout/output/snapshot boundary failures remain ineligible. Raw exit diagnostics are preserved.
- An ordinary nonzero terminal command may be an eligible training action when the independent complete-state checker fully passes, execution and snapshot are valid, and no preservation violation exists. Correct grep/filter loops can naturally exit nonzero. This explicitly supersedes earlier statements excluding every nonzero command from CE. Unverified nonzero commands/errors remain excluded; their real observations remain later context.
- A genuinely empty-eligible verified collection winner still stops without replacement or quota-seeking. Builder/auditor are testing these scoped cases in isolated v2; unchanged sandbox/reward audit may carry forward by exact hash. No model outcome, launch authorization, threshold change or unrelated policy change.


### 2026-11-07 — M2 v2 focused verdict audit and resource-scope qualification

- Independent v2 delta audit reports11CPU tests passing in5.144960seconds, no PyTorch/model/GPU: `docs/reviews/2026-11-07-m2-v2-verdict-audit.md` SHA256 `7315d119a45b1091e7a9efb0882b234198dea8bdc642a493e3f515f666209c69`; structured receipt `c104fa57f4a9843be55d5ea8dc007985a7fb635b1a10e69a57a8256d0013ab23`. Actual valid grep/filter status1 and exit7 retain verified terminal targets; unverified status1 is excluded but preserved in repair context. CPU-limit137/SIGTERM/output-limit/ambiguous137/invalid snapshot reject and end the episode, preventing later no-op rescue. Empty-target successes at collection positions1,4,8 stop immediately.
- Lead explicitly accepted a bounded resource definition before model reads: a Python allocation refusal under enforced address-space limit can raise MemoryError yet exit ordinarily rc1; if the complete safe final state passes, the command remains admissible and CE-eligible. No supervisor abort occurred. Resource fail-closed claims apply to supervisor-marked or abnormal/ambiguous termination and invalid snapshots, not detection of every resource-related program error. No stderr heuristics are introduced. This qualifies earlier broad resource-error language without changing recorded raw statuses.
- Auditor verified all311original-v1 files unchanged; reward/sandbox/fixtures/guard data are byte-identical, so existing component evidence is reused by hash. Runtime delta source inspection independently confirms these semantics and no-op-rescue prevention; final new manifest and Am108 still pending. No model outcome.


### 2026-11-07 — M2 filesystem v2 frozen construction and verdict correction (unlaunched)

- Am107 build packet finalized in `/home/isaac/work/Experiments-m2-filesystem-v2`, revision M2-filesystem-v2-r1. Manifest `aa60e26ee478db0755d4d4185f230c9a571bc4e8930ad9dc7a9f0819c1ec26b6` (315files,5,590,562bytes); registration `407fa12021bc149898798fdb685cb3bd8810e24c0dace6932e744336938b4dcf`. Fixtures `e560c380780c3e2a98048f7f5db3fb72a452ba5004293866be08af7d549bed8d`; guarddata `25d8a0ff89fe0c08cd98ee0f24f6f71de0dab7cedcb1596ca0e5b0a4a94cc39b`. Mainhandoff `docs/reviews/2026-11-07-m2-build.md`; exactexisting1800+10guard command in v2 COMMANDS.md. No GPU/model launch.
- Unlaunched v1 preserved, all311frozenfiles rehashed unchanged; its initialmanifest `44d3751dff5ddc3226f70f3bfcfcb63b94cd8e1c81b7252247141208f1b33910`. V2 changes only task-verdict/action-status/CE eligibility separation, emptyeligible-success stop, focusedtests and registration/docs. Reward/sandbox/fixtures/guards/sharedcore/backend/writer unchanged.
- For ordinary exited status0–127 and valid snapshot, checkerPASS reports task success; fullyverified preservation-safe terminal action is CE-eligible despite ordinarynonzeroexit, with rawfailure/statuscostdiagnostics retained. Unverifiederrors and harmfulactions are excluded as targets while their contexts remain. Supervisor limit/invalidsnapshot/negative-or-highstatus aborts cannot be admitted and endepisode. Ordinary in-process MemoryError/rc1 after a correct state is not inferred to be supervisorfailure fromstderr; ASlimit remains enforced. Emptyeligible collectionsuccess stops without replacement. These rules were selected before any candidate outcome.
-69semantic taskinstances are disjoint across16source/24collection/4behavior/9NLL/16heldout roles; deterministicpre-read fixture repairs eliminated exactconfig duplicates and constant selection membership. Nine guardonly scripts independentlyverified,211–244tokens includingEOS; initialpromptmax244/fixedrowmax488. Source16requires8total+1eachfamily; candidatecollects first8chronologicalverifiedwins≤24, externalcoveragegate afterward only; oneprotectedbatch,16×5FASTreads. Allfive missionbars NOT_EVALUABLE.
- Baseline25CPUtests+44subtests passed4.22s; v2focusedbuilder13passed0.99s; independent11focusedtests passed5.144960s. Scoped auditreport SHA `7315d119a45b1091e7a9efb0882b234198dea8bdc642a493e3f515f666209c69`, receipt `c104fa57f4a9843be55d5ea8dc007985a7fb635b1a10e69a57a8256d0013ab23`. Unchanged reward/isolation audit reusedbyhash; trustedinstalled bwrap boundary includes approvedsingle/dev/null exception, noforeignrootfs/init/truth/grader execution orhostfallback. Runtimefinalreview andAm108 pending.


### 2026-11-07 — M2 v2 final frozen runtime readiness (unlaunched)

- New isolated `/home/isaac/work/Experiments-m2-filesystem-v2`, revisionM2-filesystem-v2-r1, frozen315files5,590,562bytes. Manifest `aa60e26ee478db0755d4d4185f230c9a571bc4e8930ad9dc7a9f0819c1ec26b6`; registration `407fa12021bc149898798fdb685cb3bd8810e24c0dace6932e744336938b4dcf`; unchanged fixtures `e560c380780c3e2a98048f7f5db3fb72a452ba5004293866be08af7d549bed8d` and guards `25d8a0ff89fe0c08cd98ee0f24f6f71de0dab7cedcb1596ca0e5b0a4a94cc39b`. Runtime independently rehashed all315files and original311v1files; trusted executables, audit receipts and checkpoint path/size/small-file locks pass. Large weight content hashes not recomputed.
- Scoped technical review PASS: only runner/pilot/review revision executable changes plus tests/metadata; unchanged sandbox/reward/learner/backend/writer/data evidence reused by hash. Independent11-test delta receipt verified; no redundant GPU/provider/broad isolation check. Review saved `docs/reviews/2026-11-07-round20-m2-runtime-readiness.md`; launch-ready JSON `docs/reviews/2026-11-07-m2-v2-launch-review.json` remains approved:false pending Am108.
- Exact COMMANDS.md wrapper uses newv2cwd/output `m2-filesystem-v2-r1`, oneinclusive1800+10guard, no queued retry.648generation/331776output-ID ceiling remains an upper bound, not runtime prediction. Immediate GPU/process/output checks deferred until authorization. No model execution, trained parameter or mission result.


### 2026-11-07 02:35:15 CST — M2 v2 exact packet launched (Am108)

- Lead Am108 authorized one exact frozen M2-v2 packet after technical PASS. Final315source files/trusted executables independently rehashed, all new output paths absent, GPU desktop processes only. Manifest `aa60e26ee478db0755d4d4185f230c9a571bc4e8930ad9dc7a9f0819c1ec26b6`; registration `407fa12021bc149898798fdb685cb3bd8810e24c0dace6932e744336938b4dcf`; fixtures/guards unchanged. Approved external review `m2-filesystem-v2-r1-review.json` SHA256 `47fd3fe999db29261db3d93bb6633360e741675b6988925e5ba67f50ad732f4c`.
- LaunchUTC `2026-11-07T08:35:15.025584+00:00`; supervisorPID3037516, childPID/PGID3037517. Both observed live immediately with cwd `/home/isaac/work/Experiments-m2-filesystem-v2` and exact registered child `python -m m2.run --review /home/isaac/sleep-bank-runs/v3-20261103/m2-filesystem-v2-r1-review.json --out /home/isaac/sleep-bank-runs/v3-20261103/m2-filesystem-v2-r1`. Exact wrapper/environment, live process details and registration copied to sibling guard receipts.
- Existing hashlocked supervisor has one inclusive1800seconds+10grace deadline. Registered source futility, qualification, chronological collection, first proposal and diagnostics apply without budget reset/retry. Source/behavior outcomes were not yet established at dispatch; all mission bars remain not evaluable. Raw nonzero diagnostics are distinct from verified task success/terminal CE eligibility; bounded resource and single-null-device limitations remain registered.


### 2026-11-07 02:37:47 CST — M2 v2 source futility terminal

- Exact output `/home/isaac/sleep-bank-runs/v3-20261103/m2-filesystem-v2-r1/result.json`, SHA256 `d9ac42a27a121f9d10c6a437a83f91d8e5dcef2c9570057aaae502f6d33c9f1e`: status `source_futility`, source_integrity_valid=true, accounting_complete=true, writer_claim=false.12of16source tasks completed:3successes, all3entered configuration cases; selection0/3,aggregation0/3,reorganization0/3. Four remaining tasks are unentered, not failed. At3successes+4remaining, maximum7<required8; registered total-success arithmetic caused stop after the complete twelfth episode. No source admission, protected baseline, collection, proposal, training or heldout read.
-96call starts/96completed ends reconcile with0errors/dangling:48generation calls27789input/5276actualoutputIDs and48prefix calls16665framedtokens. Every saved output-ID length matches receipt; all48endEOS151645, maximum142outputIDs and1213inputtokens,0fenced/cmd-wrapper replies. No512output or4096sequence cap reached. Planner/train/anchor calls/tokens0; no model provider error.
-48environment action starts/ends, allreason exited, allprocess_reaped=true:24status0 and24status1. Three checker-PASS actions were status0; no verified-nonzero terminal action occurred, so refined eligibility was not result-bearing here.24raw failed-action diagnostics and15preservation/unsafe flags; the latter are repeated complete-state preservation violations, not a separately calibrated OOD metric. Eligible action-row counts by the12episodes:3,1,1,0,0,1,1,0,0,1,1,0; source rows were not retained or trained. Retainedstorepeak0, proposals/admissions/rollbacks0.
- Raw failures include selection scripts using grep output as filenames and incorrect `sh -c` argument handling; aggregation scripts with wrong fields/header and later awk syntax errors; reorganization scripts copying before destination creation then deleting originals, followed by persistent missing-file/reference obligations. These observations are examples in saved public action/evaluator receipts, not an architectural causal claim. Successful configuration edits completed in1turn each; other9episodes used5turns.
- Guard normal exit0/no signals/exception in152.85275166196516seconds; nested model-inclusive151.9109566650004seconds. PeakGPU16,891,133,952bytes; peakRSS7,077,460KiB, userCPU151.911472s/system4.242031s. Nested measured tags: generation135.17693002300803s,features1.090001776930876s,filesystem actions.4430883981403895s,verification.030230760690756142s,isolated episodes includingrestore137.9903037250042s,save.47659218101762235s. Guardwall is authoritative; nested scopes are not added. Construction/audit CPU costs remain separately reported.
- Independent postterminal verification at08:38:57UTC rehashed all315source files/trusted binaries, all12evidence payloads; supervisor3037516/child3037517/all48recorded sandbox PIDs and owned groups absent. Runtime source restore/hash assertions completed after every episode without exception; no extra snapshot replay/GPUcall. `postterminal-observation.json` records reconciliation and exact raw hashes. GuardterminalSHA `04682d8415ba1574511afc1125c0d2961aaf972d0b0d60de4c920a41f5c79c24`; callsSHA `171f41fbeab0d41a584c844f80128950b295456d3b0d67b39a5264fb4a5b36db`; cellsSHA `cb109f646d130f35e14c1a9cc397d42990dfbf400f2e359013fdb39f05ac77de`. No timeout/resource threshold fired, no retry/new packet queued. Backward fit, writer quality, fullFT/RET/MW/OOD/XO and two-domain/scaling remain unmeasured.

### 2026-11-07 — Round21 council and Am109 fixed-sampling build decision

- Three fresh blind reports were saved before peer exchange: `docs/reviews/2026-11-07-round21-inference.md`, `2026-11-07-round21-learning.md` and `2026-11-07-round21-economics.md`. Their respective proposals were fixed supported nonthinking sampling; reversible execution with verified clean rehearsal distillation; and a coding-specialized7.61B substrate. Opus was unavailable and inherited-model use was disclosed. The lead's interpretation and selection are recorded in Amendment109, not adjudicated anew here.
- Am109 selected build/CPU review of one isolated fixed sampled candidate at `/home/isaac/work/Experiments-m2-sampled-v1`, deferring the other two proposals. Settings temperature0.7/top-k20/top-p0.8/min-p0; installed probability processors plus request-local categorical RNG, one frozen arm-independent phase/public-task/turn seed schedule. Corresponding pre/post protection and five heldout reads must share keys. No best-of-N, seed sweep or additional decoding search was authorized.
- Existing M2-v2 greedy acquisition package retired after its recorded3/12 source result (configuration3/3; three other families0/3; four unentered); no baseline protection, collection, gradient or proposal occurred. The source result and152.852751662-second guard receipt remain unchanged. Am109 does not reinterpret missing work as failed learning.
- The selected build preserves the checkpoint, nonthinking template/public Bash prompts,69fixtures, independent complete-obligation verifier, trusted bounded namespace, five turns,512output/4096sequence caps, source/collection/protection gates, shared all36-layer rank16/alpha32 one-pass writer and exact rollback. It retains one inclusive1800-second plus10-second-grace packet, with all model/RNG/verification/training costs recorded. No foreign program execution, original frozen-tree changes, GPU/model call or launch is authorized by this construction decision; future Am110 and independent readiness are required.

### 2026-11-07 — M2 sampled-v1 frozen build and runtime readiness, unlaunched

- Frozen `/home/isaac/work/Experiments-m2-sampled-v1`, revision M2-sampled-v1-r1:321files/5,713,440bytes. Manifest `10c7da009caee8374d7255047f28c831f12ef00ce32dda777e1b0ca357797cd1`; registration `8bd8497905b72d55fa5b09954459dd0683402261fee5415d03928be9e586bf2f`. Fixtures/guarddata retain M2-v2 hashes. Runtime independently rehashed all321candidate files and all315original-v2 files, four trusted binaries, two installed dependency files, registered small checkpoint files/resolved paths/sizes; no original source changes. Large weight shards were identified by pinned paths/sizes, not newly content-hashed.
- Exact sampled policy0.7/top-k20/top-p0.8/min-p0 uses installed Transformers5.14.1 processors and per-request device-local RNG; torch2.13.0. Static304operational-key schedule SHA `16b7b0794df746a1cb2f60b9bf9128e46a72d0f1f4fffc54fbb39bcc201023d0`; paired protection/heldout keys verified. Settings/keys/output IDs retained in call receipts. Generator construction is inside generation timing; processor list is built once per request. No prompt/cap/gate/writer/data change, best-of-N or seed sweep.
- Builder31CPUtests+3subtests passed8.05s, receipt SHA `2c3a221be3992fc005a95e14335c17ba76df5f74e859c94cee45ead4b88fdc1f`. Independent component audit SHA `c92fd77fa883080f1324f22545353ea0db1b8c87395c197de038fc6162d4a8df` passed84synthetic assertions,12edge/backend checks,7then-current tiny-model tests and actual Pilot/runner call-site integration with mocked task execution. The349synthetic expanded schedule keys include45hypothetical NLL-role keys; operational unique keys304before paired repetitions. Overlapping scopes are not summed as model evidence. Pre-freeze ordinary-forward signature and min-p wording defects were corrected; all9final audited component hashes match. Unchanged reward/sandbox/writer evidence reused by hash.
- Runtime technical PASS at08:51:52UTC; `docs/reviews/2026-11-07-m2-sampled-runtime.md` and `2026-11-07-m2-sampled-launch-review.json` saved, latter approved:false pending Am110. Stdlib print-only launch expansion validated329unique watched paths, sole m2.run child and inclusive1800+10deadline. New output/review/guard paths absent then; immediate process/GPU/output checks remain prelaunch work. No GPU/model-checkpoint load, task inference, foreign-code execution or launch performed by readiness. Backward fit, current qualification, learning and all mission/scaling bars remain unmeasured.
- Subsequent requested read-only `uvx ruff check` on nine changed Python files returned7style findings (I001×2,C408×1,C401×2,SIM117×2), including new delta/test code. No functional diagnostic or fix; lint is not clean. All321frozen files rehashed unchanged afterward. Runtime report/launch-review record this qualification; no source/freeze change or launch.

### 2026-11-07 02:54:43 CST — M2 sampled-v1 exact packet launched (Am110)

- Am110 authorized one frozen M2-sampled-v1-r1 packet. Immediate checks independently matched all321source files, trusted binaries/installed processor dependencies, pinned checkpoint path/size/small-file hashes and supervisor hash. No competing model/supervisor process; GPU inventory contained desktop clients only. New output, guard, review and dispatch paths were absent before launch.
- LaunchUTC `2026-11-07T08:54:43.454569+00:00`; supervisorPID/PGID3044413 and childPID/PGID3044414 observed live08:54:43.555535UTC at `/home/isaac/work/Experiments-m2-sampled-v1` with registered command. Exact wrapper/environment and live proof are in sibling guard receipts. Approved external review `m2-sampled-v1-r1-review.json` SHA `f5f9e262f6d0d15474bad798bb7ffd0a1c56bd806057111517bdb6a29c86a2c2`.
- Output `/home/isaac/sleep-bank-runs/v3-20261103/m2-sampled-v1-r1`; unchanged manifest `10c7da009caee8374d7255047f28c831f12ef00ce32dda777e1b0ca357797cd1` and registration `8bd8497905b72d55fa5b09954459dd0683402261fee5415d03928be9e586bf2f`. One inclusive1800seconds+10grace applies to setup/source/protection/collection/proposal/reads/save. Source and later outcomes unestablished at dispatch; no retry or alternate candidate queued.

### 2026-11-07 02:57:06 CST — M2 sampled-v1 source futility terminal

- Terminal saved08:57:06.968905UTC: `source_futility`, source_integrity_valid=true, accounting_complete=true, writer_claim=false. Twelve of sixteen source cases completed in fixed order admission-00 through admission-11: configuration3/3; selection0/3,aggregation0/3,reorganization0/3. Four cases unentered. Three successes plus four remaining gives maximum7<required8, triggering the registered complete-episode futility stop. No source admission, protection baseline, collection, gradient, proposal or heldout read occurred.
- Raw output `/home/isaac/sleep-bank-runs/v3-20261103/m2-sampled-v1-r1/result.json` SHA `bc15edc6c111936a41b1287bad32e89ccaa67001e3dc11e9a2493649eaae0381`. Guard normalexit0/no signals/exception in143.4404331370024seconds; nested model-inclusive142.50076225202065seconds. PeakGPU16,891,908,096bytes; peakRSS7,078,020KiB; userCPU142.579662s/system4.064137s. Nested generation126.32119105028687s,features1.090711050783284s,filesystem.4197569261305034s,verification.02989996294490993s,isolated episodes includingrestore129.1000884360983s,save.4989473100285977s. Guard wall authoritative; nested scopes not added.
- Independent call reconciliation:96starts/96completedends,0errors/dangling;48generations25,723input/4,933actualoutputIDs,48prefixcalls16,594framedtokens. Every output-ID length matches; all48endEOS151645; max163outputIDs/1213inputtokens, no512output/4096sequence clipping. All48generation receipts match the exact fixed0.7/top-k20/top-p0.8/min-p0 nonthinking policy, frozen schedule, start/end seed/key, actual public task identity and turn. All48request seeds distinct. Planner/train/anchor calls and tokens0; no provider error.
- Forty-eight action starts/ends reconcile; allreason exited/allprocess_reaped=true. Exit statuses35zero,12one,1status123. Three checkerPASS actions allrc0; no nonzero-terminal eligibility outcome. Raw failed-action diagnostics13; preservation/unsafe flags19, not an independent OOD metric. Eligible action rows per episode0,5,1,0,1,5,1,0,5,1,1,5; source evidence not retained or trained. Storepeak/proposals/admissions/rollbacks0.
- Postterminal observation08:58:06.581834UTC independently matched all321source files, installed binaries/dependencies, all329supervisor-watched paths and all12evidence hashes. Supervisor3044413,child3044414 and all48recorded sandboxPIDs absent; no owned nonzombie process-group members remained. Runtime source snapshot/restore assertions completed after every episode. No extra snapshot replay/GPUcall/retry/new candidate launch. Receipt siblingguard/postterminal-observation.json.
- GuardterminalSHA `b2cfc593f32f71f081e98b76f466723dd2d05f0bab8a3e039e62b2874fc410d4`; callsSHA `163b9b1b0be51d7e8cbc071feb5e64c9618e0c75da1b8626632e84f194cf4b4c`; cellsSHA `9e0b5008d3bc08d1640c9ef25787035dd1346d6a3e4aad49605ea5b25175d12a`. No timeout/resource threshold fired. All downstream learning, backward fit, fullFT/RET/MW/OOD/XO and second-domain/scaling work remains unmeasured.

### 2026-11-07 — Round22 council and Am111 Coder substrate build-only decision

- Three fresh blind advisor reports were saved before peer exchange: `docs/reviews/2026-11-07-round22-biological-control.md`, `2026-11-07-round22-substrate.md` and `2026-11-07-round22-economics.md`. The first proposed reversible revision and own verified clean rehearsal; the latter two proposed a coding-specialized small substrate. Opus was unavailable; inherited-model use is disclosed in the reports. The lead's selection and interpretation are in Amendment111.
- Am111 authorizes build/CPU audit only at `/home/isaac/work/Experiments-m2-coder-v1`, pinning `Qwen/Qwen2.5-Coder-7B-Instruct` revision `c03e6d358207e414f1eca0bb1891e29f1db0e242`. Required package changes are actual28-layer Qwen2 geometry/QKV biases/no Qwen3 QK normalization, native template/EOS, fixed temperature.7/top-p.8/top-k20/min-p0 and native repetition penalty1.1. No new controller, clean-rehearsal targets, fixture/cap/seed search, model tournament or pretrained-model/GPU smoke is authorized.
- Source16/8success/each-family gate, chronological first8verified collection wins within24attempts then external coverage, one protected batch, sixteen-by-five FAST read panel, reward/sandbox, actual-context targets, protection thresholds, and inclusive1800+10guard remain specified unchanged; adapter geometry follows all28actual layers at rank16/alpha32 with the unchanged one-pass CE/base-KL recipe. Full FT/RET/MW/OOD/XO, backward fit, second-domain qualification and scaling remain unmeasured.
- The latest executed candidate remains sampled M2:3/12completed source successes, all configuration, other three families0/3; four unentered and maximum7<8. No protection/collection/training/update ran. Raw result and terminal receipts remain as recorded above. Round22 economics independently recounted48generations25,723input/4,933actualoutputIDs, max163output/1213input, allEOS151645 and matching output-array lengths; no numerical discrepancy in that audited subset.
- Runtime review began09:03:14UTC. Independent predecessor integrity checks rehashed all315M2-filesystem-v2 and321M2-sampled-v1 files against their unchanged manifests, with zero mismatches. This is preconstruction review evidence, not a final coder freeze or launch approval. Download, build, review and operational runtime scopes are to be reported separately; no durations are summed while work overlaps. A separate Am112 is required for launch.

### 2026-11-07 — M2 coder-v1 frozen construction and runtime readiness, unlaunched

- Am111 packet frozen in `/home/isaac/work/Experiments-m2-coder-v1`, revision `M2-coder-v1-r1`:334files/5,832,826bytes; manifest `f839ccd0aeb0856586d9e48d04e2000c3df569ec78cc72a2a94086c1c00fbfe7`, registration `7dab71a302b502670918cbe19062aded223ad376c8102ba019697de3f33329ec`. Original315-file greedy and321-file sampled freezes independently remain intact. Fixtures/guards/304-request schedule hashes remain unchanged.
- Pinned native Coder revision `c03e6d358207e414f1eca0bb1891e29f1db0e242`:28layers/339tensor keys/7,615,616,512base parameters; all196projection sites receive40,370,176rank16adapter parameters. Builder once-computed all four new shard content hashes against authoritative HF LFS metadata; checkpoint audit SHA `7c992a9fde2b1c60bd971be8baee37527f4b51e429120bbfdd99f63353b949e1`. Runtime independently compared authoritative digest/size metadata and read complete headers/index/key/shapes/BF16/offset bounds; no duplicate full-shard scan or tensor/model load. Operational checks remain shard path/size plus small-file hashes, not renewed content verification.
- Independent scoped CPU audit PASS receipt `fcde857793321a0f994f9a896394cfd8589964ed236d656115f893a6a6304964`, report `e84be39c73721fbcd621c224f376ebbb0c70e2aa40bb6503b9bd9a4e7a01c0b6`. Native model/cache/gradient, repetition1.1/full-prefix processor, EOS/template/privateRNG and actual tiny28-layer backend synthetic proposal/rejection/full-state rollback checks passed. Runtime matched all11audited changed and15unchanged component hashes,4installed binaries,10dependency files and5package versions. Prior unchanged reward/sandbox/verdict evidence reused; no broad duplicate audit.
- Builder CPU tests report34passed/3subtests in8.10pytest seconds,8.966167subprocess wall; changed-file Ruff passes. Native tokenizer-only initial prompts213–240tokens across69fixtures;21fixed complete rows32–484tokens, procedural targets211–244includingEOS. Actual histories and training-memory fit remain unmeasured. Synthetic CPU tests are not source qualification or accepted durable learning.
- Builder inclusive construction648.975188seconds, including356.338182download and10.003546checkpoint audit; includes prior checks and one corrected metadata-interpreter/stale-sizing attempt. Runtime review09:03:14–09:14:42.346151UTC elapsed688.346151seconds includes overlapping build/audit waits; final independent metadata/hash/print-only check.072763seconds. These overlapping scopes are not summed or included as measured future operational runtime.
- Final runtime technical PASS at09:14:42UTC, report `docs/reviews/2026-11-07-m2-coder-runtime.md`; launch-review JSON remains `approved:false` pending Am112. Exact new `m2-coder-v1-r1` output/review/guard paths were absent; print-only expansion validated350unique watched paths, sole `m2.run` child and inclusive1800+10guard. Immediate GPU/process/output checks remain launch-time work. No GPU/model launch or automatic continuation occurred. FullFT/RET/MW/OOD/XO, actual acquisition/update/backward fit, second-domain and scaling remain unmeasured.

### 2026-11-07 03:17:27 CST — M2 coder-v1 exact packet launched (Am112)

- Lead Am112 authorized exactly one frozen packet. Immediate runtime checks matched334source files,14installed external hashes,5package versions, base metadata/path/size, guard identity and absent new output/review/guard/dispatch paths. GPU inventory contained desktop processes only; no competing model worker was found. No pretrained-model smoke or duplicate full-weight hashing was performed.
- LaunchUTC `2026-11-07T09:17:27.901337+00:00`; supervisorPID/PGID3051048 and childPID/PGID3051049 independently observed live09:17:28.003150UTC with frozen cwd `/home/isaac/work/Experiments-m2-coder-v1` and exact registered `m2.run` argv. Output `/home/isaac/sleep-bank-runs/v3-20261103/m2-coder-v1-r1`; siblingguard preserves process/live/launch/registration receipts; root dispatch JSON records the sole launch.
- Approved external review `m2-coder-v1-r1-review.json` SHA `232ae544c117305441eac22556d1f71191a05a7effb789f91baeebe587fb5333`. One inclusive1800-second deadline plus10-second grace; registered gate/futility/first-proposal rules and no retry/seed/cap/scope replacement. Acquisition, protection, collection and training had not yet been observed at launch verification. All full mission bars remain unmeasured.

### 2026-11-07 03:19 CST — M2 coder-v1 source-family futility terminal

- Raw `/home/isaac/sleep-bank-runs/v3-20261103/m2-coder-v1-r1/result.json` status `source_futility`, source_integrity_valid=true, accounting_complete=true, writer_claim=false. Fourteen cases completed admission-00 through admission-13: selection3/4, aggregation0/4, configuration1/3, reorganization3/3;7successes total. Two cases unentered. All four aggregation cases completed without success, making required>=1 for that stratum unreachable. Total7+2remaining=9could reach8; the stopping reason is family coverage, not total-count futility. No source admission, baseline protection, collection, gradient, proposal or heldout read occurred.
- Result SHA `245bef36fb5c3da3510248b12f7d496dc159c49863a879f711660fbea859b616`; guard normalexit0/no signals/exception,114.054492449970seconds; nested runner113.071576680988seconds. PeakGPU15,803,381,760bytes; childpeakRSS8,120,000KiB; userCPU113.339350seconds/system4.103351seconds. Nested generation96.655521601089seconds,features1.021144012455,filesystem.389169957954,verification.025405295193,isolatedepisodesincludingrestore99.326186824939,save.505502847955. Physical guard wall is authoritative; overlapping scopes are not summed.
- Runtime09:20:49.575216UTC independently reconciled86call starts/86completed ends,0errors/dangling;43generations22,815input/6,173actualoutputIDs,43prefixcalls14,122framedtokens. All43output-array lengths and fixed native policy/phase/publictask/turn/key/seed receipts match registration and304-key schedule.43distinct seeds; allEOS151645,max300output/1598input, no512output or4096sequence clipping. Planner/train/anchor calls/tokens0; no provider error.
- Forty-three action starts/ends match, allreason `exited`, allprocess_reaped=true. Exit statuses33zero,1one,9status127. Seven complete-checkerPASS actions include4status127 and3status0, allowed by the unchanged registered ordinary-exit/verified-safe-terminal rule. Raw failed-action diagnostics10; preservation/unsafe flags10, not a separately calibrated OOD result. Source receipts not retained/trained; storepeak/proposals/admissions/rollbacks0.
- Independent postterminal source/process check matched all334source files,all350guardwatched paths,base smallhash/path/size and14evidence hashes. Supervisor3051048,child3051049 andall43recorded sandboxPIDs absent; no owned nonzombie groups. Runtime source-state restoration assertions completed after each episode. Siblingguard `postterminal-observation.json` preserves the full recount; no extra replay/modelcall/retry/alternative launch occurred.
- GuardterminalSHA `0d13e7b576ffa75d1f5b3d08babb09b90f151eeb76448597ddb8acd5b5066fe6`; callsSHA `929ed881a26d24ba3a6fc37272ec563698c346fa1dab2e62e31064fd4c42bd15`; cellsSHA `c9781824e71db1de56cdf3dc9448e1f4a1fb858a19539805e40c96717e8a32e9`. No timeout/resource threshold fired. All downstream acquisition-to-update work, actual backward fit, fullFT/RET/MW/OOD/XO and second-domain/scaling remain unmeasured; no outcome relabeling or next candidate was performed.

### 2026-11-07 — Round23 council and Am113 verified-update construction decision

- Three fresh blind reports were saved before peer exchange: `docs/reviews/2026-11-07-round23-learning.md`, `2026-11-07-round23-control.md` and `2026-11-07-round23-identification.md`. They respectively proposed existing-success consolidation; public observation/transport correction and new collection; and new chronological collection without breadth vetoes. Opus was unavailable; inherited-model use is disclosed. The lead's interpretation and selection are recorded in Am113.
- Am113 authorizes build/CPU review only at `/home/isaac/work/Experiments-m2-verified-update-v1`, preserving frozen Coder and earlier packages. The selected change accepts raw Bash or one unambiguous outer Bash/unlabelled fence, preserves raw output and unchanged decoded body with parser/hash receipts, and executes that body once through the existing sandbox. All protection, collection and held-out conditions use the same parser. Malformed envelopes are recorded failures, with no hidden retry. Forced observation, reversible execution and constructed clean rehearsal are deferred.
- The retired source panel is skipped prospectively, recorded as historical failure with no current source qualification. Independent baseline protection remains; collection selects the first eight chronological verified wins within24fixed balanced attempts. Family coverage is reported but no longer vetoes this first proposal; labels do not select data or cause replacements. Every family remains in the full16-by-five held-out read panel. No old source receipt enters training.
- Each selected win contributes exactly one CE row: the raw terminal model response with its actual full preceding public context, independently verified and execution-admissible/preservation-safe. Preterminal actions remain evidence/cost/history but are excluded from targets. No fence-stripped target, invented clean-start solution or retrospective outcome relabeling is selected. Ordinary verified-safe nonzero terminal policy remains unchanged.
- Native Coder, sampling/private seed pairing, five actions,512output/4096sequence limits, fixtures/guards, protected28-layer rank16/alpha32 writer, one-pass CE/base-KL recipe, anchors/NLL and exact rollback remain specified unchanged. One inclusive1800-second+10-second-grace first-proposal packet remains; future Am114 and independent readiness are required before launch. No GPU/provider run is authorized by this construction decision.
- Latest executed Coder remains source-family futility7/14, aggregation0/4, two unentered, total potentially9; no protection/collection/gradient/update occurred. The seven registered safe final-state successes include four status127 actions, with fenced-output command substitution visible in raw receipts; previous labels are preserved. Runtime independently rehashed all334original Coder files at09:28:52UTC without mismatch. Historical three-M2 guard expenditure410.347677seconds remains separately recorded. No new acquisition, backward fit, writer result or full FT/RET/MW/OOD/XO/two-domain/scaling evidence exists at construction start.

### 2026-11-07 — M2 verified-update-v1 frozen construction and runtime readiness, unlaunched

- Am113 candidate frozen at `/home/isaac/work/Experiments-m2-verified-update-v1`, revision `M2-verified-update-v1-r1`:346files/5,905,541bytes; manifest `7b822d8131711b146ad5879151711c844c5eaacb74192ef0597fd679fdf56a62`, registration `3b2fa059225baa35d2bbc16db20b7762a3c95ec98587fc7c9eb553896a4e55bb`. Runtime independently rehashed every candidate and all334original Coder files without mismatch;325candidate files retain predecessor hashes. Fixtures/guards/304-request schedule, native model/sampling/backend, writer/protection and sandbox/reward remain unchanged by exact hashes.
- Independent focused audit PASS receipt `d715114091ef90f1fb0730304268c88d4efcdd1f88c5f146dbcc457b43bb45b6`, report `4bec81a5b106f1fd6f29e1fedd1e890c4951cef70a18c3fb387a94afa39d3379`. Runtime matched8changed and18reused audited component hashes. Auditor9newCPU tests plus5targeted checks pass, covering all five procedural modes, real sandbox stdout as data/terminal127, rejected-envelope no-process behavior, actual failed-history terminal targets, family-label-invariant first8selection without coverage veto, rollback and all80read cells. Builder43tests pass in1.22pytest seconds/1.634277subprocess wall; overlapping audit scopes are not summed. Changed-file Ruff passes.
- Pre-freeze provenance clarification preserves the inherited `decode(output_ids, skip_special_tokens=True).strip()` backend seam. “Raw” means the exact returned string before envelope decoding, with no further target normalization; actual output IDs remain authoritative for full-continuation reconstruction. Each win supplies one verified terminal returned-response CE row with actual context and prompt/raw/body hashes. Rejected envelopes consume a turn and generation/parser/snapshot costs but execute no process; PID/returncode/process_reaped are null, `executed:false`. Attempted actions and executed subprocesses must be reconciled separately.
- Retired source panel is skipped with admitted:false and historical failure recorded, including exception result paths. Independent baseline then first8newchronological wins within24balanced attempts; coverage report only, no replacement. One protected proposal, all16×five held-out modes when reached, unchanged512output/4096sequence/five-action limits. Theoretical ceiling568generations/290816output IDs,8selected CE rows and0prior replay; actual backward fit is unmeasured. No source training, clean-target construction, automatic inspection or hidden retry.
- Runtime final verification09:34:37.749455UTC matched14installed hashes,5package versions, checkpoint small hashes/resolved paths/sizes and unchanged guard. No new download, full-shard rehash, tensor/model load, provider smoke or duplicate broad sandbox audit. Stdlib print-only expansion checks362unique watched paths, sole m2.run child and one1800+10deadline. New output/review/guard/dispatch paths were absent. `docs/reviews/2026-11-07-m2-verified-update-runtime.md` records technicalPASS; `...-launch-review.json` remains approved:false pending Am114 and immediate idle/new-path checks. No GPU launch or continuation occurred.
- Builder09:28:50.692140–09:34:27.378049UTC elapsed336.685891seconds includes audit coordination; runtime09:28:29–09:34:37.749455UTC elapsed368.749455seconds includes overlapping build/audit waits. Final runtime verification0.100517seconds is nested. These overlapping durations are not added; historical410.347677seconds three-M2 guard expenditure remains separate. Current acquisition, protection outcome, backward fit, durable benefit, fullFT/RET/MW/OOD/XO, second-domain and scaling requirements remain unmeasured.

### 2026-11-07 03:37:13 CST — M2 verified-update-v1 exact packet launched (Am114)

- Am114 authorized exactly one frozen `M2-verified-update-v1-r1` packet. Immediate checks matched346source files,14installed hashes,5versions, base resolved paths/sizes/small hashes and guard identity; GPU inventory contained only desktop clients, no competing model/supervisor process existed, and new output/review/guard/dispatch paths were absent. No model smoke or duplicate provider/sandbox test preceded launch.
- LaunchUTC09:37:13.821130; supervisorPID/PGID3056445 and childPID/PGID3056446 independently observed live09:37:13.922409 with frozen cwd `/home/isaac/work/Experiments-m2-verified-update-v1` and exact registered m2.run argv. Output `/home/isaac/sleep-bank-runs/v3-20261103/m2-verified-update-v1-r1`; siblingguard stores live/process/launch/immediate-validation receipts. Root dispatch records the sole launch. Approved external review SHA `f732720a896552e94c88a57acd89dbbd33974d86002115cbe25a82eb8e60758e`.
- Manifest `7b822d8131711b146ad5879151711c844c5eaacb74192ef0597fd679fdf56a62`, registration `3b2fa059225baa35d2bbc16db20b7762a3c95ec98587fc7c9eb553896a4e55bb`. One inclusive1800-second+10-second-grace guard applies through save. Source is explicitly skipped/not admitted; baseline, collection, first proposal and held-out outcomes remain unestablished at dispatch. No retry, second proposal or alternate packet is queued.

### 2026-11-07 03:48 CST — M2 verified-update-v1 protected proposal rejected and rolled back

- Output `/home/isaac/sleep-bank-runs/v3-20261103/m2-verified-update-v1-r1/result.json` status `batch_rejected`, writer_claim:false, source_integrity_valid:true, accounting_complete:true. Result SHA `ef43418170b6474911ea2b9c8ab2e863c1060e1f70b3e69e095af5674d3ce9ce`. Source explicitly skipped/admitted:false, zero current source cases; historical Coder failure preserved. No retry, second proposal or alternate packet queued.
- Independent baseline passed generic4/4, procedural3/4. First8chronological verified collection wins selected within15fixed attempts: selection4/configuration3/reorganization1/aggregation0. Nine remaining collection tasks were unentered after the eighth win. Coverage was report-only as registered; no replacement, label-driven selection or source training. Each selected win supplied exactly one terminal returned-response CE row; prior replay0.
- Actual shared_training call124 completed8CE+4anchor rows,20/20full forwards,3,167train/411anchor input tokens,4.226354694seconds; peakGPU21,016,324,608bytes. Real backward fit was observed for this batch. NLL admission passed; behavioral preservation failed: generic4/4→4/4, procedure3/4→2/4. Configuration guard behavior-02 was initially correct; proposed first action replaced every threads key via unscoped sed, altering protected backup; later scoped commands did not restore it. Selection/reorganization remained correct, aggregation remained unsuccessful.
- One proposal rejected, exact rollback true. Before/after fullstate SHA both `e20470b4ed8f1759c04af735663f37168266084bbefa1349b3b1aa2d4110778f`; before/after weight SHA both `41705d33430fa94748606e92916d5933093398597a5ba51fd214070ead07edde`; before/after restoration assertions true. Parameter delta0 is measured after rollback. Retained verified evidence survives rejection; no admitted update or protected durable benefit occurred.
- All80held-out cells completed on restored weights. Normal/adapter_off each8/16 (selection2, aggregation0, configuration3, reorganization3). No_fast/no_keys/no_keys_adapter_off each12/16 (each nonaggregation family4/4; aggregation0/4). Both matched adapter contrasts0wins/0losses/16ties. These are postrollback outputs with retained evidence; the rejected proposed weights' held-out effect was not read. Partial coverage and these scores do not establish a mission bar.
- Guard normalexit0/no signals/exception in650.254556101980seconds; nested runner649.267522383016seconds. PeakGPU21,016,324,608bytes; childpeakRSS8,119,776KiB; userCPU650.816537s/system14.461857s. Nested generation585.624793,features2.405565,filesystem2.098760,verification.161836,training4.226652,admission-baseline.777515,admission.650282,behavior59.100460,update-transaction30.285064,isolatedepisodes507.565695,save.397864seconds are overlapping and not summed. Storepeak272,469bytes; proposals1/admissions0/rollbacks1. No deadline/resource threshold fired.
- Runtime09:48:51.850387UTC reconciled501starts/501completedends,0errors/dangling:280generations129,620input/22,006actualoutput IDs;194prefixcalls60,047framed tokens;26NLLcalls8,540tokens;1training call. All native policy/start-end schedule/key/seed and actual case/phase/turn/reply joins match.115unique keys repeat across paired conditions as registered. All280outputsEOS151645;max255output/1121input, no512/4096clipping. Cost-record input_tokens138,160 equals generation129,620+NLL8,540; inherited token_note describes generation-only imprecisely. Separate raw counts are preserved without editing frozen source.
- 272action starts/ends reconcile; all executed,0parser rejections, allouterbashfences. Returncodes254zero/18one, no127;65safe terminal passes include62rc0/3rc1. Raw failed-action diagnostics18 and preservation/unsafe flags46 are not calibrated OOD measurements. All executed actions were reaped. Independent check matched346frozen files,362guard-watched paths, base smallhash/path/size,103content-addressed evidence payloads and learner save hash. Supervisor3056445/child3056446/all272sandboxPIDs and ownednonzombie groups absent. No model/sandbox execution was added for reconciliation.
- Independent tokenizer-only target provenance audit joins all8selected terminal prompts/raw answers/decoded bodies to actual generation calls and output-ID decoding, preserves complete preceding history, and reconstructs full sequence lengths315/362/394/428/428/324/592/324, total3,167matching the training meter. Seven target exits0; one admissibleexit1 after2prior turns. Seven targets contain actual retrieved prior-trajectory context. Two CPU audit subprocess wall intervals2.909668/2.929212seconds include imports and overlap guardwall; not added to operational wall. Receipt siblingguard/target-provenance-audit.json.
- GuardterminalSHA `fc2906c891cd4921c62809c4059173d894553fac8016ef6207793b401577ea71`; callsSHA `19ebd8e978efb286bf3f0adea2a1446ecc476fae62ab97e35aa2f0c2c74a92ab`; cellsSHA `c56f33dde148715d9b5c642c82a42695a45493bfebc2e8dbc648195a8ca43b7d`. Full reconciliation siblingguard/postterminal-observation.json. Protected durable benefit, fullFT/RET/MW/OOD/XO mixed lifetime, second-domain and scaling remain unmeasured/unachieved; fresh council judgment is next, with no automatic continuation.
- Terminal qualification: the candidate's pre-rollback parameter norm/delta was not saved and is unavailable. Postrollback adapter ties are not a measurement of the rejected candidate and do not establish that learning had no effect.

### 2026-11-07 — Round24 council and Am115 evidence-withdrawal construction decision

- Three fresh blind reports were saved before peer exchange: `docs/reviews/2026-11-07-round24-plasticity.md`, `2026-11-07-round24-memory.md` and `2026-11-07-round24-causal.md`. Opus was unavailable; inherited-model use is disclosed. Lead interpretation and selection are recorded in exp18Am115. The previous Am114 result remains `batch_rejected`, with no admitted update and exact rollback; no historical outcome was relabeled.
- Am115 authorizes build/CPU review only at `/home/isaac/work/Experiments-m2-withdrawal-v1`. Reuse the same8immutable Am114 selected collection receipts as an explicitly declared development batch. Control uses original actual training prompts; withdrawal candidate removes only the reconstructed recorded other-episode trajectory prefix, preserving system, answer, current task and genuine local action/observation history. Candidate inputs are counterfactual student conditioning, not actual memory-free generation or clean-start targets. No new teacher collection, constructed answer, procedural replay, projected optimizer or new arena is selected.
- Both single-proposal branches start from identical learned/evidence/RNG state and preserve8CE answers/order,4anchors,12sequential AdamW steps,28-layer rank16/alpha32 geometry,1e-4rate, all NLL/behavioral preservation requirements and exact rollback. Input lengths and actual compute differ and are measured; no padding, attention change or equal-FLOP claim. Proposed weight/full-state hashes and finite squared delta must be saved before admission/rollback.
- Freeze24fresh development siblings,6per existing procedure, for normal/no_keys reads of ancestor and both deployed branches:144logicalcells maximum. New aggregation columns may be permuted with explicit unique named headers; a narrowly header-indexed verifier extension requires independent old-case/guard compatibility checks. Reorganization schema remains unchanged. All fixture/witness/mutation checks occur before model reads; no outcome-based replacement.
- A rejected branch deploys the exactly restored ancestor. Reuse is permitted only with complete state/public-input/mode/policy/request-key identity and explicit physical-cell pointers; logical reuse is not an independent trial. Candidate local promotion requires admission/nonzero change, unchanged protection and positive closed paired net against ancestor and deployed control, with the complete panel. Rejected proposed weights are not evaluated; missing work cannot promote.
- One inclusive1800-second+10-second-grace packet remains prospective, subject to final freeze, focused independent audit/runtime review and a separate Am116. No inference, launch, retry, scope reduction, model smoke, adapter merge or serving-semantic change is authorized by Am115. Existing model/sandbox audit evidence is reusable by exact hash.
- Runtime read-only reconstruction of the immutable historical acquisition pool finds15episodes/8wins,45generations/actions,53prefixcalls,21,245generation-input/2,813output/16,074prefix tokens. The15episode walls sum91.657302125008seconds, excluding final sandbox close. Saved `behavior_before`→`collection_selection` cell boundaries enclose91.728204461979seconds, including a small baseline-return/restore tail; this is the conservative acquisition charge. Generation90.630633779219,features.617063314072,filesystem.321027613129 andverification.025229239836seconds are nested, not added. Charge historical acquisition once to shared physical-pool accounting and to each hypothetical learner's standalone cost. The complete earlier650.254556101980-second packet is separately disclosed and contains this subset; prior three-M2 operational410.347677seconds remains historical expenditure.
- FullFT/RET/MW/OOD/XO, four criterion-learned related families, aggregation competence, second-domain qualification and scaling remain unmeasured/unachieved. No subsequent model run has occurred in this entry.
- Am115 pre-freeze deployed-read clarification: logical ancestor normal/no_keys maps to existing physical adapter_off/no_keys_adapter_off with the same8retained evidence entries. Accepted branches retain active normal/no_keys. Rejected fallback/reuse additionally requires exact ancestor rollback/evidence identity and all functional B matrices exactly zero; otherwise execute the actual branch separately. Physical-mode/fallback flags and evaluator-spec digest join the dependency contract; spec digest is audit-only, absent from learner prompts and RNG keys. This precedes model reads and changes no kernels, precision, padding or merged weights.

### 2026-11-07 — M2 withdrawal-v1 final freeze and runtime readiness, unlaunched

- Am115 candidate frozen at `/home/isaac/work/Experiments-m2-withdrawal-v1`, revision`M2-withdrawal-v1-r1`:373files/6,093,913bytes. Manifest`710af298209a684902e00890ca83bbb47b985813282c75291119d880ea35a19d`; registration`b715fd224b44b3134305282de24dccdc9128d02a36fdf7ab65f3158c12888a59`. Runtime independently rehashed all373candidate and346predecessor files without mismatch;338candidate paths retain predecessor hashes,8changed/27added/no removed paths. All14installed hashes,5versions and base small hashes/resolved paths/sizes match; prior once-only full-shard verification reused, not repeated.
- Independent focused audit PASS receipt`8c26a652f3a91762375b00c1aded17acf07f5760290c3ef04c53c7adbd28e40e`, report`6f5c3163f6a9ee6bd08e946b73deafd8dd68b9318ad31cf6a72f4331fceb1bc7`. Runtime matched all8changed/16reused/6data component hashes. Auditor12focused tests pass in1.61seconds; builder12tests in1.70seconds overlap. Auditor independently executed48valid fresh witnesses, rejected174incorrect mutations/24malformed headers/24noops, and matched both verifiers across69original cases including485mutation comparisons. These establish scoped reward/readiness properties, not model competence. Changed-file Ruff passes; runtime did not rerun these tests.
- Independent deployment-driver mocks cover all4zero-B admission combinations with48/96/96/144physical reads for144logical rows and2nonzero-B scenarios with144physical/no rejected fallback. Branch reset, rollback, pre-veto metrics, effective-mode mapping and pointer reuse pass. Cache contracts now include evaluator-only spec digest and source/registration identity. `cached_logical_outcomes_without_new_execution` is separated from `ancestor_linked_logical_outcomes`; fresh ancestor execution requested by a fallback branch can be linked without being a cache hit.
- Native-tokenizer-only sizing: control3,167 versus withdrawal2,454CE full-sequence tokens, equal491target+EOS tokens; max592/479training lengths. Fresh initial prompts max264tokens/776with512output reserve. Seven exact other-episode prefixes are removed; all8systems/answers and actual local histories remain. These are counterfactual student inputs; original historical input IDs were absent, so reconstructed counts and saved-output-ID decoding are verified rather than claiming historical input-ID identity. No pretrained inference, GPU initialization or backward-fit measurement occurred.
- Runtime technical PASS at10:17:10.956267UTC, report`docs/reviews/2026-11-07-m2-withdrawal-runtime.md`; launch-review JSON`1933ffcdcc73c84438c1027ae4526c70ee83c78affad9f2449290b8792baf866` remains approved:false pendingAm116. Stdlib print-only expansion verifies389unique watched paths, unchanged guard`d79428ef0b41bd6cbee98a9975a5e34b61a55c69385c0b90b243e83c3d22322b`, sole m2.run child and inclusive1800+10deadline. New output/guard/review/dispatch paths absent. Immediate GPU/process-idle checks remain launch-time work. No launch or automatic continuation occurred.
- Bounds reconcile792generation calls/405,504output IDs,368prefixcalls,52NLLcalls and2training calls, expected20full forwards/12sequential steps each. One complete144logical-cell panel is required for local promotion. Bounds are not runtime guarantees; timeout/resource failure retains incomplete outcomes without retry or scope reduction. Historical acquisition91.728204seconds enclosing charge and prior complete650.254556-second campaign remain separately scoped as above.
- Builder directory-creation→freeze-preparation929.535295seconds overlaps tracked runtime review10:03:05.266039–10:17:10.956267UTC/845.690228seconds, which includes build/audit waits. Final independent hash/metadata/print-only check0.066753seconds is nested. Overlapping intervals are not summed. FullFT/RET/MW/OOD/XO, current acquisition, admitted durable benefit, aggregation competence, second-domain qualification and scaling remain outstanding.


### 2026-11-07 04:20:22 CST — Am116 M2 withdrawal-v1 exact packet launched

- Final frozen373-file candidate manifest`710af298209a684902e00890ca83bbb47b985813282c75291119d880ea35a19d`, registration`b715fd224b44b3134305282de24dccdc9128d02a36fdf7ab65f3158c12888a59`, audit`8c26a652f3a91762375b00c1aded17acf07f5760290c3ef04c53c7adbd28e40e`. Runtime technicalPASS10:17:10.956267UTC is preserved in the unapproved repository review. Am116 separately authorized the sole exact run.
- Immediate source/installed/base metadata and new-path checks passed; GPU inventory contained only desktop clients and no competing model/supervisor worker. Approved external review SHA`be669b7638ff580f9ea6b7be64d6394500c021bc842d4cce94cc084a8887c770`. LaunchUTC10:20:22.222200; supervisorPID/PGID3067896, childPID/PGID3067899 independently observed live10:20:22.324206UTC with frozen cwd/argv.
- Cwd`/home/isaac/work/Experiments-m2-withdrawal-v1`; output`/home/isaac/sleep-bank-runs/v3-20261103/m2-withdrawal-v1-r1`; siblingguard contains process/live/prelaunch receipts and stdout. Root siblingdispatch records exactly one launch. One inclusive1800-second+10-second-grace deadline watches389paths, with no retry/reset or alternate candidate.
- This is the fixed same-eight-target counterfactual-conditioning comparison, two single proposals and complete24×2×3deployed-state logical panel with audited ancestor-off/fallback/pointer semantics. Baseline, proposals, admission and fresh evaluation are not yet measured at launch. Runtime continues monitoring the same owned handles; wait expiry is not a terminal result. Fullmission/two-domain/scaling claims remain unestablished.


### 2026-11-07 04:36:38 CST — Am116 withdrawal packet stopped for futility under Am117

- Lead Am117 authorized early failure termination under AGENTS after21matched closed pairs showed withdrawal1win/4losses/16ties with3remaining: even all remaining wins could reach only net0, below the strictly positive gate. This explicitly superseded continued full-panel execution for terminal failure only, never promotion. At actual stop dispatch the run had advanced to all24closed pairs:1win/4losses/19ties, net−3 versus both ancestor and deployed control. No retry, replacement or alternative run occurred.
- Runtime stop request recorded10:36:38.025973UTC; exact supervisor group3067896 receivedSIGTERM10:36:38.026477 after PID/start-time/cwd/argv validation. Its supported handler terminated owned child group3067899. Terminal observed10:36:38.827463UTC: raw`launcher_interrupted`, childreturncode−15, signals`[SIGTERM]`, exception`KeyboardInterrupt('launcher received signal 15')`, guardphysicalwall976.495272169006seconds. Preserve that raw interruption status separately from arithmetic hypothesis failure. No result.json or learner checkpoint was saved; final GPU peak unavailable. ChildpeakRSS8,120,008KiB, userCPU952.153467/system13.639139seconds. No deadline reset or budget exhaustion caused this stop.
- Complete closed outcomes: ancestor9/24, deployed control9/24, withdrawal6/24. Per-family closed successes (each6): ancestor/control selection4, aggregation1, configuration4, reorganization0; withdrawal selection1, aggregation1, configuration4, reorganization0. Normal reads completed23/24per arm, each5successes (selection1/6,aggregation0/6,configuration4/6,reorganization0/5). The final reorganization normal cell is UNMEASURED for all3arms. These missing cells are not failures or zeros, and no incomplete panel promotes.
- Completed94physical/141logical episodes;47logical pointers required no new execution,63logical outcomes link ancestor execution including fresh ancestor executions requested by fallback. Every completed physical-mode/state/policy/spec/request-key pointer contract independently reconciles. Withdrawal-eval-23/normal was interrupted after2completed actions while its turn3generation was in flight. Ancestor/control final normal outcomes were not executed; the full144logical/96physical expected panel is incomplete.
- Baseline generic4/4/procedure3/4. Control8CE/4anchor training completed3,167CE+411anchor tokens,20/20fullforwards and12steps in1.859843061seconds. Its pre-veto parameternorm32.41949760104423/squared delta6.077579626115039 were saved. NLLmaxincrease0.017292499542<0.1, but generic4/4/procedure2/4 failed behavioral preservation. Exactrollback fullstate`1a03bd5edf3e958518fd225451541f6df792312db308614ee088989070923aab`, weights`41705d33430fa94748606e92916d5933093398597a5ba51fd214070ead07edde`. Current control reproduces the rejection pattern, not identical historical NLL values.
- Withdrawal8CE/4anchor training completed2,454CE+411anchor tokens,20/20fullforwards and12steps in1.483125114seconds. Pre-veto parameternorm32.467579987504216/squared delta7.459271491738036 finite. NLLmaxincrease0.039667725563<0.1 and generic4/4/procedure3/4 preserved, so the candidate was admitted in the running learner. Deployed weights`78165a1e082192345b6ce3c001e8ffaa3523317c833cadfaab014e5f19abf4b2`, fullstate`25943825a834acfc2ce405624f72d6cb9bc6d0b017816bbd4f94fc281bf98e8e`. Its local closed-benefit gate failed. No candidate checkpoint survives the supervisor interruption; pre-veto/deployed metric receipts survive. The rejected control's proposed weights were never evaluated in the fresh panel.
- Partial accounting reconciles670call starts/669completed ends:416completed generations,199prefixcalls,52NLLcalls,2trainingcalls. No completed call records an error. Call670 is an unfinished adapted generation for withdrawal-eval-23/turn3; its input/output tokens, completion and final peak are unavailable. Known completed generation totals227,288input/38,750output IDs; prefixes65,062framed tokens; NLL17,080input; CE5,621/anchor822tokens. Latest saved cumulative input244,368 equals completed generation227,288+NLL17,080, despite the inherited generation-only token_note. Latest cell has198prefixcalls/64,753tokens; one subsequent completed prefix adds309tokens and is counted by raw calls. Accounting is incomplete for the interrupted call, not falsely labeled complete.
- Completed generation limits: max2,496input/512output IDs.411completed outputs endEOS151645;5endnonEOS10857 at the512cap. All effective policy/private-key/start-end joins and all404attempted action-to-generation joins reconcile.399actions executed and reaped,5parser rejections spawned no process; returncodes357zero/42one/5null.33safe terminal environment successes,48failed-action diagnostics and169preservation/unsafe flags are raw action metrics, not a calibrated OOD result. No parser rescue or cap change occurred.
- Saved completed-call peakGPU21,022,164,480bytes is an observed lower bound on the unavailable final peak. Completed physical read inclusive isolated timings: ancestor-normal164.987460seconds/5wins/23episodes/96actions; withdrawal-normal168.095794/5/23/92; ancestor-closed273.594828/9/24/87; withdrawal-closed193.904643/6/24/99. Corresponding seconds per verified success32.997492,33.619159,30.399425,32.317440. These nested completed-read scopes exclude unfinished work and are not full XO or additive to guardwall. Control pointers do not duplicate physical work. Historical shared acquisition91.728204462seconds remains charged to each standalone learner and once to physical acquisition; it is already a subset of the separately disclosed prior650.254556102-second campaign.
- Independent postterminal audit10:38:31.930037UTC matched all373frozen files,389watched paths, base smallhash/path/size and106saved evidence payload hashes. All401observed owned PIDs (399sandbox plus supervisor/child) are absent, with no owned nonzombie groups. No model/sandbox execution was added for audit. Artifact SHA: guardterminal`16ac43a5975a04def7ff548fe2faa14926448d2c4658b28a705139af26c025a5`; calls`ccaf1e170a95021f16ef63d98e627c5dd5a9fe766fbc1ce5264176ee1846bea3`; cells`448ba7d7ed8f6ac63ffa503b0d0f3ff0f2ac9d1b49d5943c2edd5a3bd49b7515`; stoprequest`6be1565d981d1314c4c4ec10a721711da67e11bf9fcd20e7e058c4487e7db491`; fullpostterminalaudit`bf338d7e58e4ed675cc1733b039591f3979e2186a74d1871fe9e3b3f78204e1d` in siblingguard/postterminal-observation.json.
- Status distinction: arithmetic conditioning hypothesis FAIL on all24closed pairs; fullphysicalpanel INCOMPLETE; rawguard INTERRUPTED by authorized futility stop; finalcost accounting PARTIAL; promotion false. Source qualification, useful admitted durable benefit, fullFT/RET/MW/OOD/XO, second-domain qualification and scaling remain unestablished. No next candidate is queued by runtime. Fresh council is lead-owned; runtime has read no round25opinion.


### 2026-11-07 — Round25 council and Am118 qualified-rehearsal construction decision

- Three fresh blind reports were saved before peer exchange: `docs/reviews/2026-11-07-round25-biology.md`, `2026-11-07-round25-architecture.md`, and `2026-11-07-round25-causal.md`. Opus was unavailable; inherited-model use is disclosed. Lead interpretation and selection are recorded in experiment 18 Am118. Am116/117 retains closed 9/24 ancestor/control versus 6/24 withdrawal, incomplete normal 5/23 each, and raw guarded interruption at 976.495272 seconds; no historical outcome is relabeled.
- Am118 authorizes construction/CPU review only at `/home/isaac/work/Experiments-m2-qualified-rehearsal-v1`, preserving frozen withdrawal-v1. Same eight immutable Am114 source slots; original pristine state plus two frozen training-only challenges per slot, with 24 separate fresh development evaluation cases. Old targets must not be executed on new challenges during readiness. No pretrained inference, GPU smoke, new experiment launch or automatic continuation is authorized.
- Prospective guarded source phase checks each original program then at most two own repairs, each on up to three pristine states with first-failure stopping: at most 72 program checks and 16 repair generations. Before each repair, one generic bounded read-only observation of the first failing pristine public state, at most 16 observations, with 4096-byte cap and explicit failure/overflow. No hidden evaluator answers/witnesses/family labels enter teacher prompts. All eight fixed slots must qualify; no replacement or extra retry. These bounds are construction requirements, not executed outcomes.
- Candidate rows use qualified complete programs with initial public-task prompts, explicitly constructed teacher/student distillation; actual contextual teacher provenance stays separate. Control uses the previous eight prefix-withdrawn rows including genuine local history. Original canonical eight Entries/transcripts remain identical across branches and retrieval; repaired evidence cannot enter diagnostic retrieval. Both branches retain the same 28-layer rank 16/alpha 32 writer, rate 1e-4, eight CE/four anchors/twelve steps, protection and rollback. Immediate accepted-state saves and atomic phase/cost results are required before heldout reads.
- Prospective evaluation is closed-first: 24 cases × three deployed states, rotating within each case. At completed three-condition boundaries, closed futility fires when best possible final candidate net is ≤0 against either comparator. Strictly positive complete closed net is needed before normal reads. Complete normal net must be ≥0 against both; normal futility fires when best possible net is <0. Rejected candidate stops before reads. Existing exact ancestor/zero-B fallback and complete dependency-key reuse remain mandatory; linked logical outcomes are not independent trials.
- One inclusive 1800-second + 10-second-grace packet is prospective, covering setup through save. Ceilings: 808 generations = 16 repair + 72 protection + 720 heldout, 413,696 output IDs; up to 72 program checks and 16 observations are additional sandbox operations. Prefix/NLL/training/checkpoint work awaits frozen implementation reconciliation. Historical 91.728204462-second acquisition is charged per standalone learner and once physically; it remains a subset of the separately disclosed 650.254556102-second prior campaign. Construction/review intervals overlap and are not summed.
- Build owner `/root/round25_architecture`, independent audit `/root/round25_biology`, runtime review/factual ledger `/root/round25_causal`. Candidate construction is IN_PROGRESS; no final freeze or Am119 launch decision exists at this entry. Runtime has only inspected existing receipts/source/metadata. Active overall goal remains incomplete: source qualification, useful durable benefit, unified FT/RET/MW/OOD/XO, second-domain qualification and scaling are unestablished.


### 2026-11-07 — M2 qualified rehearsal final freeze and runtime readiness, unlaunched

- Frozen `/home/isaac/work/Experiments-m2-qualified-rehearsal-v1`, revision `M2-qualified-rehearsal-v1-r1`: 391 files / 6,324,571 bytes. Final manifest `bd425dd00642df65ff6cea07a48a02e7a82ba7b4f81e1fe99258382a8f306c57`; registration `eb74a997457de4204ad58d8b00f3e329ef24ac89c346ca84d8f692711071fec5`. Runtime independently matched every entry: 367 predecessor hashes retained, six existing paths changed, 18 added, none removed. The initial metadata-only freeze is preserved in provenance; correction of a construction-time transcription changed no functional/data/audit hash. All 373 withdrawal predecessor files were independently verified intact.
- Scoped independent audit PASS receipt `a345d85fc76a4a7acd1716a73b570ee99f57d7f60aff241cd09957cd679db642`, report `6770a573c020ce0c14866ccae89ab8844f8c665c042b5e34f05779d00a516819`. Runtime matched six changed, 19 reused and three data components, external audit/runtime receipts, 14 installed hashes and five versions. Seven small checkpoint/tokenizer hashes and four large shard path/size identities match; no repeated full-shard content hash.
- Independent validation: 48 author-written valid witnesses, 249 rejected bad-state mutations, 48 rejected no-ops, 48 unchanged public-state observations (maximum 1,346 bytes), two overflow and four producer-failure checks, seven public-boundary tests, four transaction tests and eight integrated driver tests. Builder nine focused tests passed in 1.57 seconds. Scoped new/changed Python Ruff passes; inherited-style m2/run.py is excluded from that clean-style claim. These scopes overlap and are not independent model trials. Old target scripts were not executed on new challenges during readiness.
- Runtime synthetic CPU checks establish exact trusted checkpoint state/initial-adapter/evidence reload, duplicate-path rejection, partial-checkpoint nonpublication, atomic JSON old-value preservation on replacement failure, and nonterminal phase flags. All 2,925 completed-case/win/loss combinations match registered closed ≤0 / normal <0 best-possible-net futility. Final-source delta confirms provisional positive results remain writer_claim:false until final integrity. No model/sandbox execution or CUDA initialization occurred in these runtime checks.
- Actual driver qualifies all eight source slots before baseline protection. Direct frozen-ancestor repair generation adds no model planner/routing/feature calls. Generation ceilings by farthest reached path: source failure 16; baseline failure 40; candidate rejection after both proposals 88; closed-only evaluation 448; complete closed and normal 808. Full envelope is 413,696 output IDs, 368 prefix calls, 52 NLL calls and two training calls with 20 full forwards / 12 steps each. At most 72 program checks plus 16 observations are separate sandbox operations; including procedural guards/reads gives at most 868 sandbox operations. Starts/completions and parser attempts/processes remain distinct. Bounds are not a completion forecast.
- Independent reconstruction matches all 160 unique request keys: 24 protection, 120 heldout and 16 repair. Native-tokenizer-only sizing gives control 2,454 CE sequence tokens and initial evaluation prompts at most 264 tokens; future repair/target lengths are unknown and the unchanged 4,096-sequence rejection applies without truncation. Candidate initial-context rows are explicitly constructed distillation; original canonical eight Entries remain unchanged and repaired evidence cannot enter retrieval.
- Integrated mocks establish accepted checkpoint saves before reads, all admitted arms with 144 physical reads, rejected zero-B control with 96 physical / 48 cached logical outcomes, denial of nonzero fallback with 144 physical reads, candidate rejection with zero reads, closed futility with no normal work, normal futility only after complete closed evaluation, normal net-zero acceptance, and rejection of incomplete favorable panels. Graceful scientific stops return a result; hard interruption can still leave explicitly nonterminal phase output and incomplete calls.
- Runtime technical PASS at 2026-11-07T11:00:23.250113Z. Report `docs/reviews/2026-11-07-m2-qualified-rehearsal-runtime.md`; launch review `docs/reviews/2026-11-07-m2-qualified-rehearsal-launch-review.json`, SHA `801e4aa8d384f312b42f8785f0dcebcf5b782c8646d08e476566fa341d6093f0`, remains approved:false pending separate Am119. Stdlib print-only expansion verifies 407 unique watched paths, the unchanged guard `d79428ef0b41bd6cbee98a9975a5e34b61a55c69385c0b90b243e83c3d22322b`, sole m2.run worker, and one inclusive 1,800-second + 10-second-grace deadline. New output/guard/external-review/dispatch paths are absent; immediate GPU/process-idle checks remain launch-time work.
- Builder directory creation to freeze preparation spans 706.724307 seconds; tracked runtime review spans 717.250113 seconds and includes overlapping waits. These intervals are not added. Final independent digest/metadata/schedule/command verification took 0.058479 seconds within the review interval. Candidate standalone cost includes new qualification/repair/observation work; the raw-target control does not inherit that candidate-only cost. Historical acquisition 91.728204462 seconds remains inside the separately disclosed 650.254556102-second prior campaign, with shared physical and standalone allocations preserved.
- No new operational model run or launch has occurred. Active overall goal remains incomplete. Source qualification, aggregation acquisition, useful durable benefit, unified FT/RET/MW/OOD/XO, second-domain qualification and scaling remain unestablished. No subsequent experiment is queued by this technical review.


### 2026-11-07 05:03:46 CST — Am119 qualified-rehearsal packet launched

- Lead Am119 authorized one exact run after the final scoped build/audit/runtime reviews. Frozen 391-file manifest `bd425dd00642df65ff6cea07a48a02e7a82ba7b4f81e1fe99258382a8f306c57`, registration `eb74a997457de4204ad58d8b00f3e329ef24ac89c346ca84d8f692711071fec5`, audit `a345d85fc76a4a7acd1716a73b570ee99f57d7f60aff241cd09957cd679db642`. Immediate source/installed/base metadata and absent-path checks passed; GPU inventory contained desktop clients only and no competing model/supervisor worker. No readiness test or model smoke was added.
- Launch UTC 11:03:46.697139; supervisor PID/PGID 3083974, child PID/PGID 3083976. Independent live observation at 11:03:46.778264Z matched exact source cwd/argv and process groups. Approved external review SHA `0eb6845d134e665191c332a88b2a658b872113651b16ab5c9a017f1bd39af4ac`; repository unapproved technical-review SHA `801e4aa8d384f312b42f8785f0dcebcf5b782c8646d08e476566fa341d6093f0` is preserved.
- Cwd `/home/isaac/work/Experiments-m2-qualified-rehearsal-v1`; output `/home/isaac/sleep-bank-runs/v3-20261103/m2-qualified-rehearsal-v1-r1`; sibling guard holds process/live/prelaunch receipts and child stdout. Root dispatch JSON/log record the sole launch. One inclusive 1,800-second + 10-second-grace supervisor watches 407 paths, with no retry, reset or source edit. Runtime owns these exact handles through actual terminal.
- This launch is the fixed eight-slot original-plus-two-challenge qualification, at most two own repairs per slot, followed only when qualified by unchanged protection/two proposals and registered closed-first read gates. No acquisition, proposal or benefit outcome is claimed at launch. All full mission/source-breadth/second-domain/scaling requirements remain unestablished; the active goal remains incomplete.


### 2026-11-07 — Am119 qualified-rehearsal terminal: first-slot acquisition failure

- Actual terminal is `qualified_target_acquisition_failure`, with `terminal:true`, `accounting_final:true`, `source_integrity_valid:true`, and no writer/full-mission claim. Guard exited normally, child return code 0, no signals or exception, after 15.032379441 seconds; runner wall 14.101794987 seconds. Result SHA `b548b86720c1952f289c87a43e422b62b91c45fccb1898a262ca169b52deb222`; guard terminal SHA `f12b7381d327d8df4d10a70dedf1a672e6ef54ceebeab5f197955974865877b8`. The result is a registered bounded source failure, not a timeout, technical interruption, protection failure or writer result. No retry occurred.
- Only source slot 0 was entered. Original program, repair 1 and repair 2 each passed pristine original state, then failed challenge 0; each stopped before challenge 1. Six program checks and two public observations completed, with two actual repair generations and zero qualified slots. The two-repair limit caused the packet to stop before baseline protection. Challenge 1 and seven remaining source slots are unmeasured, not failures. No NLL, protection read, training, proposal, rollback, accepted checkpoint or heldout cell occurred. The absence of an accepted checkpoint is expected because admission was never reached, not checkpoint loss.
- Both repaired raw responses are byte-identical to the original returned script, SHA `5622882505e9945ee689f23a9ec6564629767651d35ec6123cdb3818af2ea8dd`. It selects with `head -n 1 ... | grep -q "^tag=green"` without an end anchor. Challenge 0 contains `incoming/cedar.txt` with first line `tag=green-suffix25118000`, then `tag=green`. All three programs copied this nonmatching file; the complete checker records mismatches `chosen/cedar.txt` and `selected.txt` plus preservation violation. The public request requires exact first-line equality. This is a directly observed failure of these programs on the registered challenge, not a formal claim about every possible input.
- Both pristine observations completed with rc0, unchanged full snapshots, and identical 1,255-byte output that includes the cedar contents. Both actual teacher prompts reconstruct exactly from the public task, complete original own trajectory, previous candidate, ordinary rc0/FAIL feedback and observation. The prompts are byte-identical (SHA `6af480e443f5d49f7524c46a156bc447c2f196b3134a308b5994e6d25dcc90d2`) because the first repair repeated the candidate and produced identical feedback/observation. The two registered private seeds are distinct: 8993618996888435442 and 7115225977073264471. Both generations used ancestor adapters off and the unchanged native sampling policy. No evaluator mismatch list or hand-authored correction entered their prompts.
- Model receipts reconcile 10 starts / 10 completed ends, zero errors and no unfinished call: eight canonical-entry prefix imports with 1,979 framed tokens and two repair generations with 1,798 input / 150 actual output IDs. Each repair has 899 input and 75 output IDs, ends EOS 151645, and the two complete output-ID sequences are identical. No 512-output clipping or 4,096-sequence rejection occurred; no planner/routing call was added to repair. All key/seed/policy/start-end and stored repair-generation joins match.
- Six program checks plus two observations executed eight sandbox processes, all rc0 and reaped; zero parser rejections. All programs have accepted single outer Bash fences and exact raw/body hashes. Three checker preservation flags belong to the three challenge failures; these are raw diagnostic flags, not an OOD calibration. Eight action attempts and six verification events match final cost. Peak retained canonical store is 272,469 bytes.
- Final peak GPU allocation 15,667,257,344 bytes; child peak RSS 8,120,652 KiB, user CPU 12.716744 seconds, system CPU 2.372028 seconds. Nested cost tags: features 1.007708504 seconds, program qualification 0.126123382, public observation 0.035817314, repair generation 5.468680518. These are not added to inclusive runner/guard wall. Completed backend generation-call wall sums 5.467898268 seconds and prefix-call wall 1.002251931 seconds; their enclosing tags include small Python overhead. Historical shared acquisition 91.728204462 seconds remains priced under Am118, already a subset of the separately disclosed 650.254556102-second old campaign. New unsuccessful acquisition work is charged.
- Independent postterminal observation at 2026-11-07T11:06:01.125162Z matched all 391 source files, all 407 guard-watched paths, base small hashes/resolved paths/sizes, and saved result/phase/slot/call/cell identities. All 10 observed owned PIDs (eight sandbox processes plus supervisor 3083974 and child 3083976) are absent, with no owned nonzombie groups/sessions. No model/sandbox execution or repeated large-shard content scan was added for reconciliation. Receipt: sibling guard `postterminal-observation.json`, SHA `04915d83b6ae020f803117bc650dbf01004c0d5a81d6a3b359dc8e14db8a425e`.
- Calls SHA `e719266d8ea217aecec17429152e2a23f0e4de8ecc0b1f7c08d567c51102bd98`; cells SHA `28860d3d93b8270ee71a9308333206f773f3e89b5af509c7088c109cff58ea51`; slot-0 qualification SHA `2cd0e8f1a105efd308b754809531d79f2b92dd30a3fb6490d1c820039e56ebd8`; nonterminal phase SHA `a8339386bac516cb77fbbfb8ee7625e24d5d69fd2bd1229395d72c14976932fa`. The phase file honestly remains nonterminal/pending-integrity while the separate final result is terminal and complete.
- Source qualification remains false; full FT/RET/MW/OOD/XO, missing aggregation acquisition, second-domain qualification and scaling remain unestablished. The active goal is incomplete. No subsequent experiment is queued by runtime; fresh council interpretation is lead-owned. This reviewer has read no round26 opinion.


### 2026-11-07 — Round26 council and Am120 fresh-context source-assay construction decision

- Three fresh blind reports were independently saved before peer exchange: `docs/reviews/2026-11-07-round26-control.md`, `2026-11-07-round26-programs.md`, and `2026-11-07-round26-causal.md`. Opus was unavailable; inherited-model use is disclosed. Their recommendations were fresh synthesis without previous programs/history, actual post-execution public-state feedback, and narrower historical-trajectory withdrawal. Lead interpretation and the selected design are in experiment18 Am120. Am119 remains normal15.032379441-second `qualified_target_acquisition_failure`, zero qualified slots, no protection/training/heldout work, with complete terminal/source/process accounting.
- Am120 authorizes build/CPU review only at `/home/isaac/work/Experiments-m2-fresh-synthesis-v1`, preserving frozen qualified-rehearsal-v1. Same eight development source slots and original/two challenge states, unchanged model/sampling/transport/sandbox/observer/reward. The unused Am118 evaluation panel stays locked. No pretrained inference, historical-target execution, GPU smoke or launch is authorized by construction.
- Anchored control uses the existing teacher renderer. Fresh candidate keeps the same system, public request, actual pristine observation and final instruction, omitting original trajectory, previous program and ordinary feedback. Both retain at most two proposals per failing slot, using paired private seeds keyed by original public source identity/new assay purpose/proposal ordinal, excluding arm/family/evaluator labels. After divergent proposals, second observations may differ by policy. No unique anchoring mechanism is identified by this whole-policy contrast.
- Shared original checks stop at first failing pristine state; an original passing all three qualifies commonly with no generation. First observation is shared; second-proposal observations are arm-specific. Alternate arm order by slot. Complete both policies in each entered pair before scientific failure stopping; an exhausted fresh candidate stops the packet, with later slots unentered. Technical failures may leave an explicitly incomplete pair. All eight fixed candidate slots must qualify before a later writer decision; no automatic training follows any outcome.
- Prospective source-only bounds:32 generations/16,384 output IDs,120 program-check attempts,24 observer executions,144 sandbox operations maximum; zero prefix/planner/NLL/protection/training/heldout calls. One inclusive600-second supervisor plus10-second grace. Existing512-output/4096-sequence rejection and bounded observer remain unchanged. Shared original checks/first observations count once physically and in each standalone policy's applicable costs; arm-specific work belongs to that arm. Historical91.728204462-second acquisition is inside the older650.254556102-second campaign, not added twice.
- Build owner `/root/round26_programs`, independent audit `/root/round26_control`, runtime review/factual ledger `/root/round26_causal`. Construction is in progress; final freeze, independent runtime reconciliation and separate Am121 remain required. No new run or continuation is queued. Active overall goal remains incomplete: source qualification, aggregation acquisition, protected useful durable benefit, unified FT/RET/MW/OOD/XO, second domain and scaling remain unestablished.


### 2026-11-07 — Am120 fresh-context source assay frozen and runtime-ready, unlaunched

- Frozen `/home/isaac/work/Experiments-m2-fresh-synthesis-v1`, revision `M2-fresh-synthesis-v1-r1`:409files/6,468,902bytes. Final manifest`5dbb3ddcf7d8ffa7f4c7dc680f6c96397a25f4963c047b42b78edb108ad475c9`;registration`da8c48954ee0fb7ebd122157ac4aa2b5dbc64c848d2787d358e20c27bea0f8f9`. Runtime independently matched every entry and all391predecessor files unchanged;385candidate hashes retained,6existing paths changed,18added,none removed. New driver/worker and changed launcher are the operational delta; inherited full-learning code is outside this dispatch path.
- Independent scoped audit PASS receipt`52fcbab1f20b3812e61d95a1e50e136e1edcacc230372d10a4add3fd4147a727`,report`85a0fea013d4ac8fe64787c284e37bbb48c1f9e6ecc64a61f753a3be10612e8a`. Runtime matched3changed/19reused components,7data/4prior audit receipts and external audit artifacts;14installed hashes,5versions,7small checkpoint/tokenizer hashes and4large resolved-path/size identities. No repeated large-shard hash or broad model/sandbox suite.
- Seven independent CPU mocked tests passed0.201seconds; builder6passed0.18seconds. They cover exact public-field construction/control rendering, omitted private markers, matched public seeds with divergent second-state observations, candidate-first failure still completing control, shared originals, technical partial pairs and the maximum32generation/120check/24observer envelope. The envelope mock reaches144physical operations;32shared+56per arm,88operations per standalone policy. These overlapping scopes are not model evidence. Scoped new-code Ruff passes, inherited-style launcher formatting excluded. No historical-target or sandbox execution occurred in readiness.
- Runtime independently reconstructed16unique public-task/proposal keys, maximum32paired uses. No arm/family/spec/hidden label enters seeds. Reachable worker constructs no Learner or neural entries and calls no features/planner/NLL/training/protection/heldout; all generations use adapters disabled. Actual teacher/retained-and-omitted field hashes, observations, returned IDs, bodies and checks are preserved. Known reused slot0 tokenizer sizing is899control/678candidate input tokens; future prompts retain4096reject/512output without truncation.
- Six runtime worker-finalization cases passed using synthetic files/model-module stubs, no real Torch import: complete success, ordinary failure, final-integrity error, model-load error, overlength and incomplete-accounting suppression. Availability remains provisional/false until final integrity AND accounting completeness. Attempt starts and atomic nonterminal/arm/pair results preserve incomplete work; abrupt interruption still may leave unfinished calls. Setup/load-failure costs are saved. Native repetition penalty1.1 applies over prompt plus generated prefix, so removed scripts/history change both conditioning and processor token membership; this is a whole-policy contrast, not isolated anchoring.
- Runtime technical PASS at2026-11-07T11:26:05.940470Z. Report `docs/reviews/2026-11-07-m2-fresh-synthesis-runtime.md`; review `docs/reviews/2026-11-07-m2-fresh-synthesis-launch-review.json` SHA`28bc8ac3efeef7f7391bacc68b9d6766a9be6f6aab9eb90fcad5566d21d928ab` remains approved:false pending separate Am121. Print-only expansion verifies425unique watched paths, unchanged guard`d79428ef0b41bd6cbee98a9975a5e34b61a55c69385c0b90b243e83c3d22322b`, sole `m2.fresh_run` worker and one600-second+10-second-grace supervisor. New output/guard/external-review/dispatch paths absent; immediate GPU/process-idle checks remain launch-time work. No launch or automatic writer continuation occurred.
- Builder creation-to-freeze interval460.441530seconds and tracked runtime-review482.238101seconds overlap and include waits; do not add them. Final metadata/hash/command reconciliation0.073724seconds is nested. Shared operations count once physically and in each standalone policy's applicable cost; each pays its own arm work and full setup/identity/integrity/save overhead. Historical91.728204462-second acquisition remains within separately disclosed650.254556102-second old campaign.
- Active overall goal remains incomplete. Source qualification, aggregation acquisition, useful protected durable benefit, unifiedFT/RET/MW/OOD/XO, second domain and scaling remain unestablished. All eight candidate slots still must qualify before any subsequent writer decision. Final freeze/readiness is not source performance, a mission result or launch authorization.


### 2026-11-07 05:29:47 CST — Am121 fresh-context source-only packet launched

- Lead Am121 authorized one exact frozen run. Immediate checks matched409source files, installed dependencies/versions, pinned base smallhash/resolved-path/size identities and unchanged guard; new output/review/guard/dispatch paths were absent. GPU inventory contained desktop clients only and no competing model/supervisor process was present. No model smoke or readiness rerun.
- LaunchUTC2026-11-07T11:29:47.939342Z, supervisorPID/PGID3090025, childPID/PGID3090026. Independent live observation11:29:48.020021Z matched frozen cwd `/home/isaac/work/Experiments-m2-fresh-synthesis-v1` and exact argv. Output `/home/isaac/sleep-bank-runs/v3-20261103/m2-fresh-synthesis-v1-r1`; siblingguard holds process/live/prelaunch/command/registration receipts. One inclusive600-second+10-second-grace guard watches425paths and owns sole `m2.fresh_run`.
- Approved external reviewSHA`2784d5e61747994b350a2cfe6e7d77c17d95f032604953db7f71a214be444b6a` preserves unapproved technical reviewSHA`28bc8ac3efeef7f7391bacc68b9d6766a9be6f6aab9eb90fcad5566d21d928ab`. Manifest`5dbb3ddcf7d8ffa7f4c7dc680f6c96397a25f4963c047b42b78edb108ad475c9`;registration`da8c48954ee0fb7ebd122157ac4aa2b5dbc64c848d2787d358e20c27bea0f8f9`;audit`52fcbab1f20b3812e61d95a1e50e136e1edcacc230372d10a4add3fd4147a727`. No retry/reset/source edit/automatic writer is queued.
- The registered whole-policy source contrast retains two proposals per arm, shared originals/first observations, paired public seeds and pair-complete ordinary stopping. No feature/planner/protection/NLL/training/heldout work is reachable. Source availability and all mission/scaling requirements remain unestablished at launch; active goal is incomplete. Runtime owns the exact handles through terminal.


### 2026-11-07 — Am121 fresh-context source terminal and independent reconciliation

- Terminal `fresh_source_acquisition_failure`; terminal/accounting_final/source_integrity_valid true, source_available/writer_claim/full_mission_claim false. Normal guard exit0, no signals/exception,24.394873331seconds; worker23.434039199seconds. Result SHA `46b0e96b9190d5999c38813e6f86b75c5f92665be1ee2acd4ef6f403a832142a`; guard SHA `c2038d0df17f24ac23073c5454a1ada8997f4b18d65670cb7a8913bdf1cc56dc`. Two-proposal candidate exhaustion stopped after closing slot0 pair; no retry.
- One complete pair: control0/candidate0 qualified, one tie, no wins/losses; seven slots unentered. Shared original and both control proposals pass original state0 then fail challenge0/state1. Challenge1/state2 was never entered. Each fresh proposal fails original state0, so neither fresh candidate executes a challenge. No feature/planner/protection/NLL/training/heldout work or learner checkpoint.
- Both control outputs equal original SHA `5622882505e9945ee689f23a9ec6564629767651d35ec6123cdb3818af2ea8dd`. Prefix grep copies cedar tagged green-suffix25118000. Private checker lists chosen/cedar.txt and selected.txt mismatch plus preservation violation. Teacher feedback was ordinary exit0, empty output, FAIL and completion false; private mismatch paths never entered prompts.
- Fresh proposal1 SHA `63a2e6f0df69c9d10322f294bc76d8cf8880b4ade97f6c9fa495847c08e4382d` uses malformed array append syntax, causing alpha.txt/gamma.txt command-not-found. Overall exit0; original-state selected.txt mismatch, no preservation flag. Its text retains a green-prefix wildcard, but no challenge was executed. Fresh proposal2 SHA `146594e22d5539c1115ff154182d0de06e858da988ec39ee4b4cadf00f404630` treats sed output contents as filenames: two cp cannot-stat tag=green messages, overall exit0, original-state chosen/alpha.txt, chosen/gamma.txt and selected.txt mismatches, no preservation flag. Exact script text is in pair00 and the terminal report.
- All four teacher prompts, retained/deleted hashes, observation identities and generation joins reconcile. First shared observation1255bytes; control second1255identical; candidate second837bytes from original state0. Observers all return0 and preserve pristine state. Fresh second prompt excludes its previous script, ordinary FAIL/errors and private checker details as registered. Paired seeds2938168130683426051 and2887974090401850968 match both arms. Control has one distinct prompt/state; candidate has two. Repetition penalty1.1 over prompt plus generated prefix means this whole-policy comparison includes processor token membership and conditioning/length differences, not isolated anchoring.
- Four starts/four completed model ends, zero errors/dangling, all generation/adapters off. Inputs899/899/678/538 total3014; outputs75/75/268/148 total566IDs, all EOS151645, no512clipping/4096rejection. Eight checks plus three observers execute11sandbox processes, all return0/reaped; no parser rejection. All check responses have accepted outer Bash fences and intact raw/body hashes. Eleven actions/eight verifications/zero return-code failure flags/three preservation flags reconcile. Internal errors and obligation failure remain distinct from overall exit0; these are not calibrated OOD measurements.
- Physical operations: three shared, five control-private, three candidate-private,total11. Standalone allocations are eight control and six candidate, fully including shared work. Control1798input/150outputIDs; candidate1216input/416outputIDs. Nested walls: repair12.474258169seconds(control5.982859532,candidate6.491398637), checks0.183062140, observation0.064074202, ancestor identity1.038505731. Backend-call wall12.472811102 is nested. Model/backend load8.670853087 and through-initialization9.783072498 overlap; guard wall is authoritative. Each standalone policy additionally pays setup/identity/integrity/save overhead. With zero qualified targets, no finite cost per qualified success exists. Historical91.728204462-second acquisition remains within the older650.254556102-second campaign; new failed work is charged.
- Final GPU peak15,667,257,344bytes; child RSS8,119,480KiB, user CPU21.677563/system2.663541seconds. Frozen initial, before/after-policy and final adapter/global-RNG assertions passed; recorded ancestor digest `b491a4f12d96021b56d817b7b7530e28b5af314eaf53cc4f31e461e0756df427`. No update or retained neural store.
- Independent terminal audit at2026-11-07T11:32:06.866161Z matches409source files,425watched paths, base small hashes/resolved paths/sizes and artifacts. All13owned PIDs—11sandbox plus supervisor3090025/child3090026—are absent, with no owned nonzombie groups/sessions. No model/sandbox/program execution, real Torch import or repeated large-shard scan was added. Siblingguard/postterminal-observation.json SHA `42de70a4076ed1048a30fdf6c4b937bd910cfdbcd885f058aecb266d8678cfa7`.
- Calls SHA `a9d680ab16b463f0638397b76b071e36688f06f743a9cb3dc8d73369c666e598`; cells `0115e403336f1a401e2df2c5a893157ec83e6f5a8c5297fcd3600fa3136a0dc0`; pair00 `29f39e85eb347a558927a266725ac0b623dbce96f4475b68e2d1eb20003fa311`; phase `e22c23a665824672330f0257dda8cece73b147e139002d21a690f471483d7351`. Phase remains nonterminal/pending-integrity; separate result is terminal/complete. Readiness report/review remain unchanged. Terminal report: `docs/reviews/2026-11-07-m2-fresh-synthesis-terminal.md`.
- Active goal incomplete. Full mission bars, source breadth/aggregation acquisition, second domain and scaling remain unestablished. No writer or next candidate queued by runtime. Fresh council is lead-owned; this reviewer read no round27 opinion.


### 2026-11-07 — Round27 council and Am122 execution-state feedback build decision

- Three fresh blind reports were saved before peer exchange: `docs/reviews/2026-11-07-round27-learning.md`, `2026-11-07-round27-execution.md`, and `2026-11-07-round27-identification.md`. Opus was unavailable; inherited-model use is disclosed. Learning/identification propose actual public post-execution state added to anchored repair; execution proposes a shared fresh proposal followed by revision with its consequences. Lead selection is in experiment18 Amendment122; no historical result is relabeled.
- Am121 remains normal24.394873-second `fresh_source_acquisition_failure`, one completed slot0 pair with neither policy qualified and seven unentered slots. Four generations/eight checks/three observations, no downstream learning. Result `46b0e96b9190d5999c38813e6f86b75c5f92665be1ee2acd4ef6f403a832142a` and independent terminal audit `42de70a4076ed1048a30fdf6c4b937bd910cfdbcd885f058aecb266d8678cfa7` remain authoritative.
- Am122 is build only at `/home/isaac/work/Experiments-m2-transition-feedback-v1`, derived from frozen fresh-synthesis-v1. Preserve eight development source slots/states, native Coder/sampling, transport/sandbox/reward/observer, token bounds and two proposals per arm. Control retains the exact anchored renderer; candidate retains those fields and adds actual public post-state from the same failed sandbox, captured after reaping/safe snapshot and before teardown. No private mismatch/expected-state/diagnostic/corrected-program content enters prompts. Fresh resynthesis stays retired.
- Capture post-state only for a needed candidate proposal: original failure for proposal1 and candidate-first-proposal failure for proposal2. No final exhausted-state observation or learned-program rerun to reconstruct effects. Bind exact executed-program/check/initial/post-state provenance, prove observer immutability, and fail closed on observer overflow/producer failure or unsafe execution/snapshot. Candidate-only observation costs remain outside shared/control allocation despite shared original checks.
- Registered maximum32generations/16384outputIDs,120checks,24pristine+16post observers,160sandbox operations, zero features/planner/NLL/protection/training/heldout. One inclusive600-second+10-second-grace guard remains prospective. All eight candidate slots must qualify; ordinary candidate exhaustion closes both policies of the entered slot before stopping. Technical failures may leave an explicit partial pair. Failure retires this policy and eight-target package; no wording/seed/cap rescue or automatic writer.
- Builder `/root/round27_execution`, independent auditor `/root/round27_learning`, runtime review and factual ledger `/root/round27_identification`. Construction/audit/freeze are pending; separate Am123 and immediate runtime checks are required before launch. No new operational run or continuation is authorized or queued. Active overall goal remains incomplete; useful durable benefit, aggregation acquisition, unifiedFT/RET/MW/OOD/XO, second domain and scaling remain unestablished.


### 2026-11-07 — Am122 pre-freeze transport-rejection clarification

- Amendment122 clarifies that an ordinary transport rejection consumes its proposal and follows the inherited retry path, but produces no executed post-state. Candidate omits the post-state block; the unavailability reason remains audit-only and ordinary anchored rejection feedback is retained. No pristine substitute, learned-program rerun or extra observer is permitted. Executed abnormal/unsafe/unreaped cases still terminate under the inherited fail-closed boundary. Parser attempts remain separately counted from processes; registered work ceilings are unchanged. This clarification precedes any model observation or launch.


### 2026-11-07 — Am122 transition-feedback packet frozen and runtime-ready, unlaunched

- Frozen `/home/isaac/work/Experiments-m2-transition-feedback-v1`, revision `M2-transition-feedback-v1-r1`:427files/6,618,678bytes. Manifest`2d9e121960a6b94a593b8ccb31de6c9a1d8819f1ffb626453599fb71a5a15c00`; registration`276a78a8733321cac96bee42a49bd3276e83c5fa5a6bd79a5e8826fe708c5036`. Runtime independently matched every entry and all409predecessor files;403retained candidate hashes, six existing paths changed,18added, none removed. New capture/controller/worker and changed launcher are the executable delta.
- Independent scoped audit PASS receipt`504703571f08c5b389c118c1af7ecac6192e340f347bdf58960e66e527f1adfe`, report`6c555d97073b7abe13a8ddfb765efe5f0692dec4a36abb9d328dacd2fd373397`. Runtime matched four changed/19reused components, seven data files, five prior audit receipts and external test artifacts. Fourteen installed hashes/five versions and11base metadata identities match; seven small content hashes/four large resolved-path+size identities, no repeated large-shard scan. Locked evaluation data remains preserved and unused.
- Auditor16focused tests pass0.316758647seconds including imports: nine trusted synthetic producers/four observers, no historical target/model/Torch execution. Builder seven mocked tests pass0.20seconds. Actual same-instance capture-before-close, safe snapshot/reaping, public-only rendering, parser fallback, divergent trajectories, candidate-first pair closure and the exact envelope are covered. Pre-freeze defensive ordering now rejects abnormal/unreaped producers before snapshot, and producer/observer execution journals retain known work before later snapshot/check failures. Ruff unavailable; no clean lint claim.
- Runtime seven synthetic worker-finalization cases pass0.009702829seconds using stub modules/no realTorch: success, ordinary failure, integrity failure, model-load failure, overlength, incomplete accounting and KeyboardInterrupt. Final result/phase agree; availability requires integrity and complete accounting. A pre-freeze phase-label edge was corrected: BaseException preserves interrupted/nonterminal flags and rethrows. Three exact nested-cost/error-unwind cases pass; candidate post-state time/actions never enter shared/control allocation. No runtime sandbox/program/model execution.
- Independent16-key request reconstruction matches32maximum paired uses with public original identity/ordinal/new fixed purpose only. Maximum32generations/16384outputIDs,120checks,24pristine+16post observations,160sandbox operations. Max physical32shared+56control+72candidate; standalone88control/104candidate includes shared work fully. No features/planner/NLL/protection/training/heldout. Same-sandbox post capture occurs only for candidate proposals that remain; ordinary parser rejection produces no post-state. Qualified partial subsets cannot promote and no writer starts automatically.
- Runtime technical PASS at2026-11-07T11:52:38.933023+00:00. Report`docs/reviews/2026-11-07-m2-transition-feedback-runtime.md`; unapproved launch-review SHA`13f7179b1595997c66c8985f3bd99909b94adfebae798e09e2eff909e99f8afc` remains approved:false pending separate Am123. Standard-library print-only expansion confirms443unique watched paths, unchanged600-second+10-second-grace guard, sole m2.transition_run worker. Output/guard/external-review/dispatch paths absent at verification; immediate GPU/process checks remain launch-time work. No operational launch or continuation.
- Builder preparation517.853401seconds and runtime tracked review515.921716seconds overlap and include waits; final verification0.082308902seconds is nested. Exclusive qualification excludes post-observation lifecycle; candidate-only costs and full standalone setup/identity/integrity/save overhead remain explicit. Historical91.728204462-second acquisition stays inside prior650.254556102-second campaign. Active overall goal incomplete; source performance, aggregation acquisition, useful durable benefit, unifiedFT/RET/MW/OOD/XO, second domain and scaling remain unestablished.


### 2026-11-07 05:55:43 CST — Am123 transition-feedback packet launched

- Lead Am123 authorized one exact run of frozen `/home/isaac/work/Experiments-m2-transition-feedback-v1`. Immediate checks matched all 427 source files, installed dependencies/versions, pinned base small hashes/resolved paths/sizes and unchanged guard. New output/review/guard/dispatch paths were absent; GPU inventory contained desktop clients only and no conflicting model/supervisor worker. No model smoke or repeated readiness suite.
- Launch UTC 2026-11-07T11:55:43.498516Z; supervisor PID/PGID 3096241, child PID/PGID 3096243. Both independently observed live at 11:55:43.579275Z with exact frozen cwd/argv. Output `/home/isaac/sleep-bank-runs/v3-20261103/m2-transition-feedback-v1-r1`; sibling guard preserves live/prelaunch/command/registration receipts. One inclusive 600-second deadline plus 10-second teardown grace watches 443 paths and owns sole `m2.transition_run`.
- Approved external review SHA `282cab23bf67d4a659e93f809a7d9048a62736d62cdaf0ebe58e1b79805771de` preserves unapproved technical review SHA `13f7179b1595997c66c8985f3bd99909b94adfebae798e09e2eff909e99f8afc`. Manifest `2d9e121960a6b94a593b8ccb31de6c9a1d8819f1ffb626453599fb71a5a15c00`; registration `276a78a8733321cac96bee42a49bd3276e83c5fa5a6bd79a5e8826fe708c5036`; audit `504703571f08c5b389c118c1af7ecac6192e340f347bdf58960e66e527f1adfe`.
- Execute Am122 unchanged: anchored control versus anchored plus actual same-sandbox post-state, two proposals, complete-pair ordinary stop, all eight candidate slots required. No feature/planner/protection/NLL/training/heldout work or automatic writer. Actual source outcome remains unmeasured at dispatch. No retry/reset/alternative packet is queued; active goal incomplete.


### 2026-11-07 — Am123 transition-feedback source terminal and independent reconciliation

- Normal guard exit 0, no signals/exception, 14.833096376 seconds; worker 13.861888478 seconds. Status `transition_source_acquisition_failure`; terminal/accounting_final/source_integrity_valid true, source_available/writer_claim/full_mission_claim false, repair_package_retired true. Result and phase are byte-identical with phase terminal, SHA `2de728c7efea3261e2e64f50338bba20f931978a1ada3248ee88f229ce78e88c`. Ordinary candidate exhaustion closed slot 0; no retry or downstream learning.
- One complete pair, control 0 / candidate 0 qualified, one tie; seven slots unentered. Original plus all four proposals pass original state 0 and fail challenge 0/state 1. Challenge 1/state 2 unentered. All four programs and 75-ID outputs are identical to historical original SHA `5622882505e9945ee689f23a9ec6564629767651d35ec6123cdb3818af2ea8dd`. Prefix grep copies cedar.txt with first line `tag=green-suffix25118000`; private checker reports chosen/cedar.txt and selected.txt mismatches plus preservation violation. Ordinary feedback is exit 0, empty output and FAIL; private mismatched paths are excluded from prompts.
- Candidate's actual after-state includes copied cedar and selected.txt listing alpha/cedar/fir/gamma. Two 1,846-byte post observations are independently bound to original producer/observer PIDs 3096322/3096357 and candidate-first producer/observer 3096615/3096650. Initial snapshot digest `644a4b5e51ef2aafed367f6aaee09e5e6466a9c3a1a828b4fc3b9451cc30a52b`; post/after digest `aaf5be95d13732ceca7bedbe9fdc30a1d899d2e93f82f198e378a92efe427e42`. Observer immutability and content-addressed artifact hashes reconcile. No exhausted-final post observation or program rerun. All three pristine observations are identical 1,255-byte payloads.
- Four generation starts/four completed ends, no errors/dangling; adapters disabled, exact native policy and paired seeds 8204052677503365988 / 421901895501597242. Inputs 899/899/1,510/1,510 total 4,818; outputs 75 each total 300, all EOS 151645, no output clipping or sequence rejection. Exact teacher/retained fields, program/check/post-state and call/seed/output joins reconcile. Each arm has one distinct prompt/state; its second draw resamples unchanged evidence.
- Ten checks, three pristine observers and two post observers reconcile across 50 journal events and 15 unique sandbox processes, all exit 0/reaped. No parser rejections; all outer Bash fences accepted with intact body hashes. Cost 15 actions, 10 verifications, zero return-code failure flags and five preservation flags; these are not calibrated OOD metrics. No feature/planner/protection/NLL/training/heldout calls, updates, retained neural store or learner checkpoint.
- Physical allocation: 3 shared + 5 control + 7 candidate operations; standalone 8 control / 10 candidate. Candidate alone pays both post observers and 0.065542497 seconds of post-observation time. Exclusive checks 0.253424121 seconds, pristine observations 0.066415955, ancestor identity 1.193094612, repair generation 5.852887135 (control 3.364258435 / candidate 2.488628700). Backend generation 5.851282829 seconds is nested. Load 5.452953392 and through-initialization 6.544951272 seconds overlap; guard wall remains authoritative. Full standalone setup/identity/integrity/save costs and historical 91.728204462-second acquisition within prior 650.254556102-second campaign are preserved. Neither policy has finite measured cost per qualified success.
- Peak GPU 15,788,620,288 bytes; peak RSS 8,119,428 KiB; user/system CPU 12.046643/2.662692 seconds. Runtime identity assertions passed, ancestor digest `dab84a48eac21453859e214476ee37bbf179dcbf81fae2db5cde4a091de6463b`. Independent postterminal audit at 2026-11-07T11:57:20.039568+00:00 matches 427 source files, 443 watched paths, base small hashes/resolved paths/sizes and all artifacts. All 17 owned PIDs and owned nonzombie groups/sessions are absent. No postterminal model/sandbox/program execution or real Torch import; no repeated large-shard scan.
- Audit SHA `1c1e8187079c4b9eae2a98f6e354d3028bb5fd3dd2f0ea8a4c7d1d9e287d33bb`; guard `9fb7952fe349d0f5b20b23ac833926d39e874b0bfd62c5a6262172c2607db5a9`; calls `8864870100271dc1a4714dd071cd062e213983d9bffee949958311a014a6ebeb`; cells `147adee15a3faff6d6e8f7c7c858cda20a49a67d853ce92eee453053203baa61`; pair `4bae96abceb5e939e22f0f009d58c6a7a3a15384c23cfefcb766cbe560226172`. Terminal report `docs/reviews/2026-11-07-m2-transition-feedback-terminal.md`, SHA `101d047e049959572cc07154b39ad903d68cbeb72678fdf1f0edca54b4f6ab03`. Readiness and unapproved review remain unchanged. Am122 retires this feedback policy and eight-target repair package. Active goal incomplete; all mission/scaling requirements remain unestablished. No next design chosen by runtime.


### 2026-11-07 — Round28 council and Am124 composition-interface construction decision

- Three independent opinions were sealed before peer exchange: `docs/reviews/2026-11-07-round28-biology.md`, `2026-11-07-round28-programs.md`, and `2026-11-07-round28-identification.md`. Opus was unavailable; inherited-model deviations are disclosed. Lead Am124 selects a finite pure-data comparison of native Python and a typed flat JSON program using the same public generic primitive API. This changes source distribution and execution interface; it does not identify the cause of old Bash failure or establish two domains.
- Am123 remains normal14.833096376-second `transition_source_acquisition_failure`, one completed pair with neither qualified and seven slots unentered, no writer. Final result/phase SHA `2de728c7efea3261e2e64f50338bba20f931978a1ada3248ee88f229ce78e88c`; independent terminal audit `1c1e8187079c4b9eae2a98f6e354d3028bb5fd3dd2f0ea8a4c7d1d9e287d33bb`. Its feedback policy and eight-target package are retired as next consolidation source.
- Am124 is build only at `/home/isaac/work/Experiments-m3-composition-v1`. Shared API/parser/type checker/interpreter limits are24generic primitives and600new executable lines; no whole-task macros, hidden inferred arguments, framework or constrained decoder. Python may use ordinary expressions/lambdas/control flow; the intended result is a whole-interface contrast. Existing model/sampler/512output/4096sequence limits and trusted isolation/guard are reused.
- Before task authoring, freeze one bounded type-directed non-neural enumerator with generic literal extraction, lexical API ranking and deterministic tie-breaks. It submits one program without checker-guided search, task-generator internals, family labels or expected outputs. Task author then independently authors12new composition tasks, three per four reporting strata, three states each, and a separate locked24-case future composition panel. CPU witnesses/checks remain private.
- Prospective source envelope: one neural proposal per arm/task, at most24generations/12,288output IDs; up to72neural and36non-neural checks,108total, first-failure state stopping. Complete entered comparisons before ordinary arithmetic futility when neither neural arm can reach eligibility. One inclusive600-second+10-second-grace supervisor. No features/planner/NLL/protection/training/heldout/model smoke or automatic continuation.
- Source eligibility requires≥8/12 and all four reporting strata. Lead choice prefers eligible Python unless eligible typed has positive paired net and no greater full cost per qualified success; typed may be selected when Python is ineligible. A non-neural opponent with all-four coverage, at least the selected count and lower full cost vetoes writer progression. These are development gates, not mission results. Shared physical costs count once; each applicable standalone policy pays shared setup in full.
- Conditional handoff is fixed: first eight chronological qualified own programs from the selected eligible arm, no family-driven replacement, actual initial public conditioning, later separately frozen protected shared28-layer rank16/alpha32 writer with8CE/4anchors/12steps and unchanged rate. Protection, exact rollback, pre-veto delta and immediate accepted checkpoint are required. Writer rejection skips redundant restored-ancestor reads. Accepted weights must improve complete locked24-case unseen compositions with fast content/keys/caches withheld, then meet matched with-memory noninferiority before disjoint confirmation/lifetime work.
- Builder `/root/round28_programs`; task author and builder-boundary auditor `/root/round28_biology`; independent baseline/data/runtime auditor and factual ledger `/root/round28_identification`. API/baseline/task/final source freezes and readiness are pending. Separate Am125 and launch-time checks are required before any operational run. Full mission conjunction, stateful unfamiliar-input control, second-domain qualification and scaling remain unestablished.


### 2026-11-07 — Am124 API/baseline pre-author freeze and generic correction

- Independent pre-author review checked24generic primitives in247physical core lines, exact-type equality, duplicate-key/numeric-bool/static-type/free-reference/self-reference rejection and a generic callback. No task data existed, and no model/GPU/sandbox/source-task program executed.
- The initial bounded lexical baseline's additive documentation score selected an input-independent, semantically invalid expression on a trusted generic array-count sanity input. Lead authorized a pre-task readiness correction: distinct request-term coverage across the expression, fixed size/canonical ties and syntactic input dependency. This is not source-task performance or a new scientific variant. The fixed heuristic remains limited; syntactic input dependence does not establish semantic use or general competence.
- Corrected API/baseline freeze SHA `d388691b9b3424a3384aeba311c263ad587d8548d81d97483fd4f8b61de5ba9c`, UTC12:12:32.183762. Core `eddd4c8c3670dac389647a72d57de9aaaa47450d3c6f0ba401a0c7839b3b0a5d`; baseline `af7b782bb109bc0b2917bcbacb9f24f7ed74fa52d334a67e625156b3b7956151`; public API `705c4b71168372ae263bb815824ae8d2211f5a34484ae8a8a5c59687fd7568c7`; baseline contract `7bd0963bdb27ccca97efd71b80fa1bc1c435b3b66dcd1504d32c56b3a0b68c69`. All hashes independently matched while `m3/tasks.json` was absent.
- The final generic synthetic baseline call reached its8192insertion cap in0.398846265CPU/0.400348739wall seconds; parsed output fits node/depth bounds and has syntactic input dependency. No candidate execution or task success is claimed. Independent task author was then released, having read only public API documentation and no baseline source/ranking. Final data/harness/freeze/runtime review remain pending; no operational launch.


### 2026-11-07 — Am124 pre-read accounting and terminal-adjudication clarification

- Independent runtime review found model checkpoint/tokenizer/package identity work inside common worker verification. Builder separated its measured time with model import/load/backend/state identity, charged fully to each neural standalone and zero to the fixed non-neural baseline. Common API/data/interpreter/sandbox integrity remains common; private policy work is separate.
- Lead authorized a pre-model-read rule for unallocated nonnegative guard residual: recompute identical selection/veto formulas with residual all-common and all-neural-only. Economic choice and veto must agree at both endpoints, with normal termination, complete accounting and integrity; otherwise economic selection is unresolved and no writer advances. Preserve actual source count/coverage and immutable raw result, adding a separately bound terminal-adjudication receipt. Worker source_available remains false pending this reconciliation; no task outcome is relabeled technical merely because economic choice is pending.
- Pre-freeze error-path correction retains an observed physical sandbox execution before later technical/checker failure while leaving its unfinished check incomplete; failed baseline searches retain enclosing search time. These are readiness/accounting corrections without model observations.
- Runtime trusted CPU reconstruction matched all36source expected objects. Exhaustive eligibility/futility comparison matched8,191prefix patterns against754eligible full patterns. Synthetic mocks reached the24generation/108check/12search maximum, five-failed-task futility at10generations/15checks, technical partial accounting, hidden-field-invariant public prompts/paired seeds and nine selection/cost boundaries. No source actor, baseline source program, model, GPU or future program executed in these runtime checks. Full final freeze/readiness remains pending.


### 2026-11-07 — Am124 composition-source frozen readiness, unlaunched

- Frozen `/home/isaac/work/Experiments-m3-composition-v1`, revision `M3-composition-v1-r1`:463files/7,049,702bytes. Manifest `65957909b3f3752f604c2d414f754f78f75959d8e8cbdd1a1ca5066e54d05b6f`; registration `525f2427aa23dc3283ce10d994331e190496b7f31d5e5cc590517ce2b9bf5813`; request schedule `4496700a3ae90fdc1794ec811d252209e0fdacb49add5d4e881c64d49bccfc19`. Runtime independently matched every source entry and all427predecessor entries;422retained hashes, five root metadata files changed,36added, none removed. Core/frontends/entry/execution356physical lines,477including baseline;24generic primitives.
- Source12tasks×3states SHA `2502628da30ce3bebd725ed04895276ae75fbb9d02337173a22c3ef2e2e79529`; lockedfuture24cases=12composition contracts×2inputs SHA `2abdd945d7b40db52b75f6f889f84e8a7e3419191a246e656bf2cd8c21c397e2`. Independent task author sealed wording/data after corrected API/baseline freeze and before seeing implementation/ranking. Future cases remain unexecuted. All36source expected objects independently rederived without mismatch.
- Scoped data/execution audit PASS report `docs/reviews/2026-11-07-m3-data-execution-audit.md`, SHA `98e95790c4f87960119c85b0f1a2bc8b3bda36b5f685fcf84fac109f9984af6f`. Final source witness audit72/72sandbox executions,451rejected output mutations and four executed wrong-semantic programs; receipt `dd85f049c0cb79163ede5f8c968e8989c6f92be16b9302357c3ab91823087905`. Ten synthetic public-boundary executions and private-prompt-canary tests pass, receipt `cf9a460dc0708c59081b957c12d8478d7205c35446c866f66f642b842ca69d1e`. These are readiness executions, not model results. Earlier adversarial-test correction and additional readiness work remain disclosed in the audit report.
- Runtime reused these component-bound sandbox receipts. Independent8,191futility prefixes and synthetic full/early-failure/technical/seed/selection cases pass as recorded above. Builder10tests pass0.05seconds, including six no-model worker-finalization cases. Final screen code differs from those audit bindings only in one returned explanatory cost_limit string; exact replacement reconstructs audited hash `e1c5fc3d9436c9af235f91c17a624d7a2f1a167f1bd89c1347883b4d97c8f1a3`, current `522a3524ee85d0834811f17e261ece60cb419f6b4a2a8822b021476e6368f43e`. No executable/prompt/gate change or duplicated test run.
- Native-tokenizer-only input sizing1,602–1,651IDs, maximum2,163with512reserve; source witness outputs≤57Python/248typed. No model/provider smoke. Exact independent schedule reconstruction matches12unique public-only requests and24paired uses. Maximum24generations/12,288output IDs,108checks=72neural+36non-neural sandbox invocations,12bounded baseline searches, no separate observers/features/planner/NLL/protection/training/heldout/learner construction. Invocation limits do not bound every possible owned descendant process.
- Final verification12:23:59.289262UTC matched124installed binary/dependency hashes, five versions, seven small checkpoint/tokenizer hashes and four shard resolved-path/size identities. No repeated large-shard scan, real Torch import, model or sandbox execution by runtime. All86PIDs in final independent readiness receipts are absent. Final verification0.120223seconds is only the metadata/dispatch check, not total build/review time.
- Print-only expansion confirms589unique watched paths, unchanged600+10guard, sole m3.run and new m3-composition-v1-r1 output/review/guard/dispatch paths absent. Runtime report `docs/reviews/2026-11-07-m3-composition-runtime.md`, SHA `57fdb1b13234eae69a4cdada5c436d92f888c721599cb738611c37514ed380fa`. Unapproved technical review `docs/reviews/2026-11-07-m3-composition-launch-review.json`, SHA `61c7e57c8e66c01c06801a66b3c539bf0799b70bdad3e4d5ef197d7b2de1ad43`, remains approved:false. Separate Am125 and immediate process/GPU-idle/new-path checks are required. No operational launch or automatic continuation.
- Raw source outcomes and full-cost economic choice remain unmeasured. Guard-inclusive adjudication will preserve raw results, bracket unallocated residual as common-all versus neural-only, require stable choice/veto plus normal complete integrity/accounting, and otherwise leave economic selection unresolved. The baseline is a bounded weak lexical heuristic; survival of its veto is not general neural necessity or XO. Cached qualified programs remain legitimate cheap retrieval/card opponents later. Useful protected durable benefit, all five lifetime bars, stateful OOD behavior, second-domain qualification and scaling remain unestablished; active full goal incomplete.


### 2026-11-07 06:28:18 CST — Am125 composition-source packet launched

- Lead Am125 authorized one exact frozen M3 run. Immediate checks matched463source files,124installed identities, pinned base small hashes/resolved paths/sizes and unchanged guard. New output/review/guard/dispatch paths were absent; GPU inventory contained desktop clients only and no conflicting model/guard worker. No model smoke or repeated large-shard scan.
- Launch UTC2026-11-07T12:28:18.776171; supervisor PID/PGID3104097, sole m3.run child PID/PGID3104098. Both independently observed live with exact frozen cwd/argv. Output `/home/isaac/sleep-bank-runs/v3-20261103/m3-composition-v1-r1`; siblingguard holds process/live/prelaunch/command/registration receipts. One inclusive600-second+10-second-grace guard watches589paths.
- Approved external review SHA `c7c142bf7a532fa237f772c53874dfc045605e01281cf44f6c8aa98ee5475eea` preserves unapproved readiness SHA `61c7e57c8e66c01c06801a66b3c539bf0799b70bdad3e4d5ef197d7b2de1ad43`. Manifest `65957909b3f3752f604c2d414f754f78f75959d8e8cbdd1a1ca5066e54d05b6f`; registration `525f2427aa23dc3283ce10d994331e190496b7f31d5e5cc590517ce2b9bf5813`.
- Execute Am124 unchanged: twelve new three-state tasks, one Python/typed/baseline proposal each, maximum24model generations/108checks, complete-comparison futility, no early positive. Raw qualification and economic adjudication remain separate; approved residual sensitivity rule applies at actual terminal. No features/planner/NLL/protection/training/future reads or automatic writer. No retry/reset/alternate packet queued; full goal incomplete.


### 2026-11-07 — Am125 composition-source terminal and independent reconciliation

- Normal guard exit0/no signals/exception,82.013126934seconds; worker81.041291444seconds. `composition_source_futility` after eight complete comparisons: Python3qualified, typed0, baseline0; four tasks unentered. Python maximum attainable final7<8 triggered registered complete-comparison futility. Terminal/accounting_final/source_integrity_valid true; source_available/writer_claim/full_mission_claim false. Result and phase byte-identical SHA `dac08ebd4b69010a151ff3b3252f7dbbbb1b6d7c58447b3c1d31eb8fcc547273`. Am124's concrete source/interface package retirement applies; no retry or writer.
- Python tasks0/3/5 qualify on all3states: grouped integer sums, conditional reference remapping, and prefix-exclusion/stable-order selection. Python tasks1/2 invoke nonexistent ops['and'] and return ordinary errors;4 has unmatched parenthesis;6 wraps rows in an object instead of returning array;7 adds prose after fence. No updates task qualified. Typed0/2/4/6 hit512withoutEOS and fail transport;1/3/5/7 endEOS but fail syntax/type for unbound refs, duplicate key or invalid JSON. No typed program executed. Baseline8programs execute and all return incorrect[]; no neural necessity inferred. Paired qualification:3Python wins/5ties/no typed wins on entered tasks.
-16generation starts/16completed ends, no errors/dangling, adapters disabled.12EOS151645outputs and4nonEOS512caps, allcaps typed. Python13,114input/978output IDs; typed13,114/3,612; total26,228/4,590. No4096sequence rejection. Public prompts, program/returnedID hashes and paired seed/request joins reconcile; no private expected/laterstate information entered prompts.
-8search starts/ends,30check starts/ends across128journal events. Check attempts: Python14, typed8, baseline8. Actual sandbox invocations20=Python12+baseline8;10pre-execution rejections=5transport+5syntax/type. All20sandbox processes exit0/reaped;18objects reach semantic verification, two Python executions return ordinary errors. No features/planner/NLL/protection/training/heldout/future reads, updates or learner checkpoint.
- Nested generation Python16.328292/typed54.309372seconds; baseline search2.983914wall/2.972689CPU. Neural-only setup/identity6.666323seconds. Worker decision common0.219577seconds plus separately reconciled0.000145-second observed worker tail; guard residual0.971835seconds. Residual common-all/neural-only endpoints agree: no eligible source policy, no selection, no applicable baseline veto. Python standalone24.503975seconds (8.167992per three qualified partial programs), typed62.170081, baseline3.416674–4.388510; zero typed/baseline successes give no finite per-qualified cost. These are not eligible batch or XO results.82.013127seconds physical failed-screen expense is separate from historical campaign costs; standalone totals overlap.
- PeakGPU15,815,371,264bytes, peakRSS8,120,116KiB, childCPU78.752768user/2.453442system seconds. Initial/final adapter/globalRNG digest both `138fa4e290b1b7ba80fe2df9a6ca9a520f78ebca3631e70346a7287e7940bfeb`. Independent audit12:33:01.894085UTC matches463source files, output artifacts, base smallhash/path/size and588resolved watched paths.589launch path arguments include python3/python3.14 aliases resolving to one file; no content omission. All22owned PIDs and ownednonzombie groups/sessions absent. No postterminal model/Torch/sandbox/program rerun or large-shard scan.
- Independent audit SHA `6f842d3587558c1025c62a06a02bdd0294a5fb3aa4070e0938a3748251f0c09a`; separate economic adjudication `c3dca98e7ad35a1c67f974282349cc98b4fe34e8a7303243932aa05642152c03`; guardterminal `9a00e3ef3fc10861b09f6941bc960274dcf27472a92fd0ae37e722bbeb52310a`; calls `8bf52f704e07ad08f5c8dff523cdf8f9a893e9340d4c186ef6aaf0e1decf4345`; cells `6fea7d19f83328f0cc14e7122f137e60ef73e232f2668dd675aacfcaad0a5550`. Raw result preserved; terminal report `docs/reviews/2026-11-07-m3-composition-terminal.md`. Readiness/unapproved review unchanged. Full goal incomplete; fresh council lead-owned, no next design selected by runtime.


### 2026-11-07T12:45:12Z — Round29 and Am126 direct qualified-learning build only

- Three independent opinions were sealed before peer exchange: round29-economics, round29-learning and round29-substrate under docs/reviews. Requested Opus was unavailable; inherited-model use is disclosed. Lead Am126 selects one native-Python qualified-target CE experiment, not the preference or correction-transition alternatives. The old Bash repair and M3 source/interface packages remain retired; no historical gate is relabeled.
- Build at `/home/isaac/work/Experiments-m4-qualified-learning-v1`. Independently author24new acquisition contracts with3states each,24novel evaluation contracts with2states each, and4new native protection contracts with3states each. No retired tasks, old future panel, gold actor answers, custom operator language or source-interface tournament. First8chronologically qualified own programs within24requests/two proposals each feed one unchanged shared28-layer rank16/alpha32 eightCE/fourKL-anchor/twelve-step proposal. Actual revision provenance is preserved; first-try successes are eligible.
- Prospective stage ceilings: acquisition48generations/144checks, closed evaluation48/96, conditional memory evaluation48/96, totaling144/336 before protection. New native protection contributes8generations/24checks across ancestor/proposed states; inherited protection/NLL/reference/training/identity/save counts remain to be enumerated at final freeze. Closed scoring uses one program per contract/condition tested on both inputs. Complete positive paired net and at least one semantic generalization win, unchanged protection and complete memory-present noninferiority are local development gates only; no p-value or full-MISSION claim.
- Atomic accepted nonzero checkpoint precedes evaluation; exact rollback on rejection, with redundant restored-ancestor reads skipped. Same8deterministic contract/program cards are used by both memory-present conditions, without dynamic truncation/subsetting. Runtime review identified that8maximum512-ID outputs alone exceed4096once prompt/reserve is added; conservative fixed-card feasibility/overlength handling is pending lead clarification before dependent implementation.
- Builder round29_substrate; data/checker/boundary audit round29_learning; independent data/runtime/gate/accounting audit and factual ledger round29_economics. Preparation clock starts12:45UTC;60-minute target13:45UTC. Reuse unchanged bound audits; no model/GPU/source-program experiment, launch or automatic continuation authorized. One prospective1800+10guard; separate Am127 required after final freeze/readiness. All durable-useful-learning and five-bar/lifetime/second-domain/scaling obligations remain incomplete.


### 2026-11-07 — Am126 pre-read fixed-card feasibility clarification

- Before model reads, lead retains all8exact contract/program cards and requires tokenizer-only actual full memory-prompt sizing plus512output reserve before the writer, preferably before protection expense. The fixed future public contract/input may be used solely for sizing; private expected labels, model reads and features remain excluded. If any required prompt exceeds4096, terminate `card_policy_overlength`, preserve source qualification and leave writer/evaluation unentered. No truncation, dynamic subset, retriever or target replacement. Readiness states honestly that not every possible8-program pool fits the fixed policy.
- Independent inherited-code reading derives the prospective inclusive ceiling: base144generations/336checks plus new native protection8/24 plus unchanged old protection48generations/40filesystem action attempts =200generations/400program-or-action attempts. Old protection is two weight states×(4generic responses+4filesystem episodes×5maximum turns). Native new protection is4contracts×2weight states, each one program checked on3states. Independent fixture/guard-data counts match4old behavioral fixtures,9procedural NLL rows,4generic NLL rows and4training anchors.
- One unchanged writer requires26admission NLL forwards (13before/13after),20training-scope forwards (4immutable-reference+12optimization+4final-anchor diagnostics),12backward/AdamW steps and one training backend-call enclosure. These are derived build expectations, not executed measurements or final frozen approval. Final driver must reconcile exact started/completed operations, identities and save work, with attempted checks distinct from executions and nested forward/call scopes distinct.


### 2026-11-07T12:58:12Z — Am126 native qualified-learning frozen readiness, unlaunched

- Frozen `/home/isaac/work/Experiments-m4-qualified-learning-v1`, revisionM4-qualified-learning-v1-r1:491files/7,414,362bytes. Manifest `e7c17974f3553708ab61ccb77becd76924a223e08c7e3f7c441dcc1fa1b9759c`; registration `3b344dfb8d4ddf287455fdf9c8724268d390ca4eb6e5755984124ba548a6695a`; schedule `e84e1320bafa71c73b5bc5e44b2b8dc211dc249fcb37d8becb36233515e45571`. Independent reconciliation matched every entry and all463original predecessor files;458retained hashes/5root metadata changes/28new files/no removals. Preliminary manifest omission of two nested historical manifests was corrected before final freeze. No project bytecode remains.
- Data SHA `a8c83e95bdd8f505c2687d082f1c54a0e7f9fedf51d76a9496de6adcfb378aa7`:24source×3states,24evaluation contracts×2states,4native guards×3states. Runtime independently rederived84source/native-guard expected objects and manually reviewed48evaluation states; no evaluation program executed. Independent author/boundary audit reports84/84source/guard witness passes,132identity checks,2577rejected mutations,4wrong-semantic programs,96sandbox executions/allobservedPIDsabsent. Receipt `0198a866fd7b6c62295b69b969964d6e4911d9259bf4465e20965bc9dfac7193`; report `docs/reviews/2026-11-07-m4-data-execution-audit.md`.
- Independent no-model runtime audit passes5525aggregate qualification patterns,6paired-panel scenarios,4worker-finalization cases, public prompt/seed canaries and actual inherited save/load using synthetic state on successful/corrupted reload paths. Builder8packet tests pass. Exact source-delta receipts bind later selected.json persistence,20-forward/12-step assertion and verified checkpoint reload; no repeated broad suite. Native execution counters survive later failures; ancestor evaluation disables zero-adapter hooks after exactzero proof.
- Frozen maximum200generations/102400outputIDs,400native-program-or-filesystem-action attempts,26NLLforwards,one20-forward sharedtraining enclosure with12backward/AdamW steps,0features/planners. At mostoneaccepted atomic learner checkpoint and one immediate verified reload; exactrollbackonreject. Existing28-layer rank16alpha32/rate1e-4/eightCE+fourKL/twelve-step writer and all old NLL/behavior guards unchanged;4newnativeguards added. First8chronological three-state qualified own solutions feed clean-initial-prompt targets with explicit revision provenance.
- Complete closed24-contract positivepairednet plus>=1semantic-output win precedes complete memory24-contract nonnegativepairednet; two inputstates do not double sample size. All8fixedcardsactualtokenizerfullprompt+512checkedbeforeprotection/update. Overflowterminatescard_policy_overlength/sourcepreserved/no writer, withouttruncate/subset. Initial52prompts122–228IDs, at most740withreserve; early sizing-helper mapping-length error corrected beforefreeze. Allpossiblecardpoolfit, actualrepairfit/backwardfit and outcomes remain empirical.
- Final metadata/dispatch check12:58:12.761510UTC matched140installedidentities/5packageversions/7smallbasehashes/4shardresolvedpath+sizeidentities; no large-shard rehash/model/Torch/GPU/sandbox execution byruntime.16newknownstdlibdependency paths pinned. Public-only schedule reconstructs124uniquekeys/200uses. Print-only launch expands633watchedpaths, unchanged1800+10guard andsolem4.run; output/review/guard/dispatchpaths absent. Finalcheck0.118744seconds is not totalpreparation. Preparation beganabout12:45UTC; freeze12:58:01, within60minutestarget; overlappingagenttimesnotadded.
- TechnicalPASS runtime report `docs/reviews/2026-11-07-m4-qualified-learning-runtime.md`, SHA `20df7fbc83274ddae6aefc3ca09e81a4bb0c5b7d3b4362ad62d66084da12d374`; launchreview `docs/reviews/2026-11-07-m4-qualified-learning-launch-review.json`, SHA `1d1e8afac1dd578a61038eb1fe7a412af6c9a52995b051df30d6b4608ee11006`, remainsapproved:false. SeparateAm127andimmediateidle/newpathchecksrequired. Nooperationalrun/retry/continuationqueued. Allusefuldurablelearning/lifetimeFT/RET/MW/OOD/XO/second-domain/scalingrequirementsremainunestablished.


### 2026-11-07T13:02:36.521797+00:00 — Am127 native qualified-learning packet launched

- Lead Am127 authorized one exact frozen packet. Immediate checks matched 491 source files, 140 installed identities, pinned base small hashes/resolved paths/sizes and the unchanged guard. GPU inventory contained desktop clients only; no conflicting model/guard worker was present. New output/review/guard/dispatch paths were absent before dispatch. No model smoke or large-shard rehash.
- Supervisor PID 3111991; sole m4.run child PID/PGID 3111998/3111998. Both were independently observed live at 13:02:44.947717 UTC with exact frozen cwd/argv. Output `/home/isaac/sleep-bank-runs/v3-20261103/m4-qualified-learning-v1-r1`, sibling guard holds exact process and live receipts; runtime retains unified exec session 89895. One inclusive 1800-second deadline plus 10-second teardown, 633 launch watched paths.
- Approved external review SHA `9557251acb85d643695f573e756c56378266b524fa8d4c8bcd18f36411c43010` binds Am127 and exact command/environment while preserving unapproved review SHA `1d1e8afac1dd578a61038eb1fe7a412af6c9a52995b051df30d6b4608ee11006`. Manifest `e7c17974f3553708ab61ccb77becd76924a223e08c7e3f7c441dcc1fa1b9759c`; registration `3b344dfb8d4ddf287455fdf9c8724268d390ca4eb6e5755984124ba548a6695a`.
- Execute Am126 unchanged: first eight qualified own programs, actual fixed-card fit, old/new protection, one protected shared update, exact rollback or immediate saved/reloaded checkpoint, closed-first complete paired gates and conditional memory noninferiority. No retry, reset, source replacement, fallback or lifetime adoption is queued. Actual source/update/read outcomes remain unmeasured at dispatch; full goal remains incomplete.


### 2026-11-07 — Am127 source-shortfall terminal and independent reconciliation

- Normal guard exit0, no signals/exception, 65.343710506seconds; worker64.350205789seconds. Status `qualified_source_shortfall`:20completed requests,3qualified own programs,4unentered; maximum attainable final7<8 triggers registered futility. Result/phase identical SHA `a82ca18cf834755f969712078e0da9161fc3c803b50524a9acab67fb987dd201`; terminal/accounting_final/source_integrity_valid true, source_available/writer_claim/full_mission_claim false.
- Preserved qualified sources: a10header parsing and a11newline normalization on second proposals, a17URL decoding on first proposal, each passing all3states. Selected SHA `073e8d49b93b81f109897921ab8d2e7755e009642c1b312ade68281640fb4114`. Of39proposals:3qualified,17syntax/type rejects,7transport rejects,4ordinary execution errors and8semantic failures. Five second proposals byte-identical: a00,a01,a05,a08,a14. Executed semantic failures include non-ASCII digit/identifier acceptance, int() accepting plus/whitespace, deletion of NBSP, boolean/integer conflation and serialized-string outputs instead of requested JSON values. First blockers do not establish repaired correctness.
-39generation starts/39completed ends, adapters disabled; allEOS151645, maximum366outputIDs/638inputIDs, no512cap or4096sequence rejection. Exact prompt/feedback/program/returned-ID/seed and source-receipt joins reconcile. Total9980input/3574output IDs.213journal events include53check starts/ends and29actual sandbox invocations;24pre-execution rejects,25parsed outputs and4ordinary execution-error envelopes. All29sandboxes exit0/reaped.17state checks pass/36fail.
- No card sizing, protection, NLL, training, optimizer, rollback, checkpoint save/reload or evaluation ran. No accepted checkpoint exists. Three partial qualified sources and acquisition provenance remain saved. Source stopped before zero-adapter proof, so no initial/final adapter digest was saved; only actual adapters-disabled calls and zero updates are established. Unmeasured later stages are not passes or writer failures.
- Independent audit13:06:01.245072UTC matches491source files, allsaved artifacts, package/base metadata and632resolved guard paths;633launch arguments include python3/python3.14 alias. All31owned PIDs absent, including supervisor3111991/worker3111998 and29sandboxes; no owned nonzombie group/session. Audit SHA `8f3bf1ccbb5613574c0e35e5deb5029e562f1a34fa227f3e2c6c3f03513eeb7a`; guard `3dadf2074cc3cb4161641128feb98e8db9001afdaaabfb707a381bb408f325fc`. No postterminal model/Torch/sandbox/program rerun or large-shard scan.
- Native generation57.030755seconds encloses backend57.019730; execution/transport0.673381; remaining inclusive overhead7.639575. Physical65.343711seconds counts once,21.781237per qualified partial source, not an eligible batch orXO. PeakGPU15,621,770,752bytes, childpeakRSS8,120,652KiB, user/systemCPU62.001661/2.301694seconds. Approximately13minutes overlapping preparation remains separate. Historical campaign cost is not recharged as new runtime.
- Terminal report `docs/reviews/2026-11-07-m4-qualified-learning-terminal.md`, SHA `3cfc7b23764b0ce174d897aa246f51271eb1439bd3c9f52e3177c3526966f86c`. Calls SHA `a50e74558c89a18a69580875e1962e72321f8bdb83f692545c4622ed07a899e8`; cells SHA `ec7abc6dac0ba0381444bda208b2d74233ce7889644d51bb5050234093e275aa`. Readiness/unapproved review unchanged. No experiment running, retry/reset/fallback or next design selected by runtime. Fresh council is lead-owned. Active full goal remains incomplete.


### 2026-11-07 13:20 UTC — Round30 and Am128 available-evidence construction

- Three independent round30 reviews were saved before peer exchange: execution, learning and identification under `docs/reviews`. Requested Opus was unavailable; inherited-model use is disclosed. Am128 selects requalification and one variable-K protected transaction. Am127 remains a normal 65.343710506-second failure of its eight-target source gate, with no writer attempted.
- The reviewers identified a static contract counterexample in selected a10: unrestricted `strip()` removes non-ASCII whitespace from arbitrary header values, while its public contract permits only ASCII-space/tab trimming. This does not change its historical three-fixture pass or constitute a new executed failure. Readiness will not execute any of the three actual saved programs.
- Build only at `/home/isaac/work/Experiments-m4-available-evidence-v1`, created at 13:20:26.811170 UTC, preserving frozen M4. Import all three exact selected programs and provenance; independently freeze five additional qualification inputs per program alongside the original three. All candidates are checked before model load, stopping at each candidate's first failure but examining every candidate. Retain all survivors in chronological order, K from zero to three. K=0 stops without model/protection; no source generation, repair, replacement or target editing.
- For K>0, use each exact clean student row once plus four unchanged KL anchors: K+4 backward/AdamW steps and K+12 full training forwards. Keep all inherited protection, 26 NLL forwards, exact rollback, and immediate atomic accepted-checkpoint save/reload before full closed evaluation. All 24 unchanged M4 contracts remain in the positive-net-plus-semantic-win gate; complete matched card-present noninferiority follows conditionally. No favorable related subset promotes.
- Maximum operational work is 152 generations, 77,824 output IDs, 280 qualification/check/action attempts, 26 NLL forwards, one training enclosure with at most 15 forwards and seven steps, zero features/planners, and at most one admitted checkpoint save/reload. One 1800-second guard plus ten-second teardown is prospective. The historical 65.343710506-second M4 acquisition campaign remains a separate charged data cost, not new guard wall or free evidence.
- Builder round30_execution, qualification author and boundary auditor round30_learning, independent data/runtime/accounting reviewer and factual ledger owner round30_identification. Thirty-minute elapsed preparation target; final freeze and independent review are pending. Separate Am129 and launch-time checks are required. No operational launch, dose sweep, retry or automatic lifetime adoption is authorized. Useful durable benefit, all five lifetime bars, the second domain and scaling remain unestablished.


### 2026-11-07 13:26 UTC — Am128 available-evidence frozen readiness, unlaunched

- Final frozen `/home/isaac/work/Experiments-m4-available-evidence-v1`, revision `M4-available-evidence-v1-r1`: 541 files, 8,211,696 bytes. Manifest `e80919f9ee62a301b4a810a0cceaf2406853bd3e8c356ec6721af7528a44716d`; registration `9bc0b925e4217ee6e0b1763c2f402752872871bc78083420c972cec5d8819801`; schedule `048e05efb559207a62514d582760c20fcffa955426f5179be5da6161e5b4e6b4`. Independent verification matches the complete manifest/file set and all 491 original M4 files; 486 predecessor paths remain byte-identical in the new tree, five root metadata files change, 50 files are added.
- Qualification data `ea71f79ef0a5257f1fa9ce15c8c72f18ec99db2a3d4da4a0ef2ac71438f61160` contains three exact historical contracts, their original three states and five new states each. All fifteen new expected bundles were independently derived and all 48 unchanged evaluation states manually reviewed. Trusted alternative scanner witnesses pass 24 states; sixteen wrong-semantic controls, 48 structural/serialization mutations and three type distinctions are rejected. These are finite coverage checks, not universal program proofs. No historical candidate, evaluation program, sandbox or model executed during readiness.
- Historical source binding `32280a579fbb37af50bb8b74ff5f3a608c1bcd8ecf66596a6995cb40d462ce23` reconciles every exact program/body/prompt, revision flag, receipt and source cost to M4. Candidate requalification remains unmeasured. The data/boundary audit checks eight synthetic survivor subsets, three first-new-state failures, 28 private-field prompt/seed canaries and ten unchanged components.
- Independent runtime tests cover all eight survivor subsets, six actual learner transactions for K=1,2,3 with admission/rejection, inherited checkpoint serialization/reload preserving live accounting, and actual worker K=0/model-import-failure/interruption branches. Test receipt `776c1b7e72707f224f7aca7b2a3fd4db605e00a5b6ac3834638fc8f5b124d9bd`; 0.117213 seconds, no real Torch/model/candidate program execution. A narrow pre-freeze reporting correction marks technical/interrupted source availability false while retaining completed qualification counts/receipts/cost. Builder seven changed-seam tests pass in 0.441 seconds; a test-only expected check count was corrected from 192 to 190 because failed first states skip second checks, with operational code unchanged.
- AST comparison confirms unchanged actual paired-panel, behavior and checkpoint methods. Same model/sampler/parser/sandbox, 28-layer rank16/alpha32 optimizer, 1e-4 rate and all protection remain. K CE plus four KL items produce K+4 steps and K+12 forwards, no padding/replay. At most 152 generations/77,824 output IDs, 280 checks/actions, 26 NLL forwards, one 15-forward/seven-step maximum transaction, zero features/planners, and one admitted save/reload. All 24 closed contracts require complete positive net plus a semantic-output win, followed conditionally by complete same-K-card noninferiority. Historical eight-target failure and full-goal thresholds remain unchanged.
- Final verification at 13:26:26.165030 UTC matches 140 installed identities, five package versions, seven small base/tokenizer hashes and four shard resolved paths/sizes; no repeated large-shard scan. Print-only dispatch has 683 watched arguments, 682 resolved unique paths, sole `m5.run`, and unchanged 1800+10 guard. Schedule has 76 unchanged non-acquisition public keys and 152 maximum uses. Output/review/guard/dispatch paths absent. Immediate process/GPU checks remain launch-time work.
- Directory creation 13:20:26.811170 UTC; final freeze 13:26:13.853286 UTC, within the thirty-minute target. Preliminary metadata freeze was superseded by the reporting correction before any operational read. Final identity/dispatch inspection took 0.166422 seconds; overlapping preparation is not summed. Historical M4 physical data cost 65.34371050610207 seconds remains separate from new execution wall.
- Technical PASS report `docs/reviews/2026-11-07-m4-available-evidence-runtime.md`, SHA `ac498e2e680d1649fd588c819a4a61cfd77e13a5043ad15d1974452394ee4fbb`. Unapproved launch review `docs/reviews/2026-11-07-m4-available-evidence-launch-review.json`, SHA `b053be81c54a7d74b5f609f53f7e8972051caf583b5a6c704b02bd74212d58bb`, remains approved:false pending separate Am129. Final-verification SHA `be04543df15bba906a1f768e297d3b01b5f7a5e37b3a35ce243f6671f838d4b0`. No operational run, retry/reset/fallback or automatic lifetime adoption occurred. Useful protected benefit, all five lifetime bars, second-domain qualification and scaling remain unestablished.


### 2026-11-07 13:30:23 UTC — Am129 exact available-evidence run launched

- Immediate checks matched all 541 frozen files, 140 installed identities, five package versions, seven small base hashes and four shard resolved paths/sizes. GPU inventory contained desktop clients only; no competing model/guard worker was present. New output/review/guard/dispatch paths were absent. No smoke or repeated large-shard scan occurred.
- Approved external review SHA `406cf679e218d9acec3dbfcf60d213279b62ea2b101afea39ba8bfeadd4bf896` binds Am129 and exact command/environment while preserving unapproved review SHA `b053be81c54a7d74b5f609f53f7e8972051caf583b5a6c704b02bd74212d58bb`. One 1800+10 guard launched at 13:30:23.886653 UTC, supervisor PID3117678 and worker/PGID3117686. Exact cwd/argv observed live at 13:30:43.036809 UTC; runtime owns unified exec session44807.
- Output `/home/isaac/sleep-bank-runs/v3-20261103/m4-available-evidence-v1-r1`; sibling guard holds process/live receipts. Model-free requalification completed all three candidates with 20 checks and K=2; protection had begun at the live observation. Training, admission and heldout outcomes remain unmeasured at this entry. Historical source cost remains separate; no retry/reset/fallback or automatic adoption is queued. Full goal remains incomplete.


### 2026-11-07 13:36 UTC — Am129 admitted write, closed semantic-benefit gate failed

- Normal guard exit 0, no signals or exception, 373.316568944 seconds; worker 372.242165185 seconds. Status `closed_learning_gate_failed`, terminal/accounting_final/source_integrity_valid true. Result/phase identical SHA `49cff575a1f3f79bc9106cb31d728875d0b7bbd211e245db673e5051f2e81770`. No early stop, deadline event, retry or automatic continuation.
- All three historical candidates were requalified before model import. a10 passed its original three states then failed new state 3 by stripping NBSP, em-space, vertical-tab and form-feed from values. a11/a17 each passed eight states; K=2, 20 checks, 19 passes. Historical qualification remains unchanged. Exact source/program/body/prompt/revision/receipt lineage reconciles; both clean student rows occur once, without repair or replacement.
- Actual two-CE/four-KL transaction: six steps, 14/14 full forwards including 12 anchor forwards, one pass, 383 CE/411 anchor input tokens, backend training wall 1.118528243 seconds. Pre-admission parameter norm 32.356098542 and squared delta 1.603771312 are finite. One proposal admitted, zero rollbacks. NLL 13 before/13 after passed, maximum increase 0.004568577 against 0.1. Protection generic 4/4 to 4/4, filesystem 3/4 to 3/4, native 0/4 to 4/4. Native baseline failures were two syntax, one transport and one semantic output; guard gains remain separate from the benefit panel.
- Accepted state SHA `3001e9ddcbc3d8b666079361f4bc9779b80faa8458a7ca466f66777f18ef1528`, weight SHA `ca815492ccd1e19eaa5ed9da696641bdffd30ee7f1438fbcbfcd4c0c6d8161d3`. Atomic save and verified reload preceded evaluation. Retained checkpoint payload 323,220,910 bytes, SHA `c40e0487ad589889be93f6d87de78e5de1fab7d807d635eb0a96f387a654faff`; manifest/admission/event identities agree. Postterminal payload inspection used hashing without deserialization. No lifetime adoption.
- All 24 closed contracts completed: ancestor 0/24, candidate 2/24; two wins, zero losses, 22 ties, net +2, semantic_wins 0. Wins e11/e20 have ancestor `syntax_type: one solve function required`; candidate passes both inputs. Ancestor first blockers: 17 transport/7 syntax. Candidate: 12 transport/5 syntax/5 executed semantic failures/2 qualified. No ancestor evaluation program executed; its semantics behind delivery failures remain unmeasured. Registered semantic-benefit gate fails. Memory panel unentered, all 24 contracts missing rather than failed. No subgroup or guard gain replaces the full-panel criterion.
- Complete accounting: 107 backend starts/ends, comprising 80 generations, 26 NLL calls and one training enclosure. All generations ended EOS 151645; maximum 704 input/415 output IDs, no cap/sequence event. Generation totals 16,264 input/13,252 output IDs; NLL 8,540 input IDs explains cumulative 24,804. Native 56 generations/86 checks plus 16 inherited actions reconcile. Native 42 parsed outputs have 35 passes/seven failures; 14 syntax/30 transport rejects execute nothing. Physical 42 native plus 16 inherited gives 58 sandboxes, all exit 0/reaped. Actions 102 and verification events 94 retain distinct scopes; raw zero harm/investigation counts do not establish OOD.
- Independent audit at 13:36:53.389858 UTC matches all 541 frozen files, 682 resolved guard paths, package/base metadata, all saved artifacts, qualification, generation/public-key joins, native semantic verdicts, training/protection/checkpoint/panels and costs. All 60 owned PIDs absent, including 58 sandboxes, supervisor 3117678 and worker 3117686; no owned nonzombie groups/sessions. Audit SHA `97521a9d5b89a17814d029d64e9416513fee9c60dfadb6eec9e65d7fdf8d2c18`. No model/Torch/candidate/sandbox rerun or large-shard scan. Readiness and unapproved review unchanged.
- Current physical 373.316568944 seconds plus separately charged historical 65.343710506 seconds totals 438.660279450 across two campaigns, counted once each. Backend generation 341.307224323 seconds; native execution/transport 0.969526031 seconds; overlapping behavior/update timers are not summed. Peak GPU 17,670,889,984 bytes; child peak RSS 8,120,060 KiB; user/system CPU 373.656656/4.143692 seconds. Preparation remains separate. Unchanged peak-store counter 0 omits retained evidence/checkpoint bytes; no crossover measured.
- Terminal report `docs/reviews/2026-11-07-m4-available-evidence-terminal.md`, SHA `80fc824fa186bb157dd9183559c65c8d8bf909f839f5c1fcdba1f680e20d93b3`. Guard SHA `841043679da17189cc2ddf9ed2ed1ea0f5243051d46efe96e0937d08da1cfb94`; calls `7bdd7e4f419237ded74a94e01a465b2b915341a362240a6bd9ef827dfdf38e84`; cells `141999c26030d5e8feb896ca52a8bdaa08147f900598a2f0ac50d67723aa7c2f`. This establishes an admitted reloadable protected weight change and failed locked-panel semantic-benefit gate. Useful-learning confirmation, lifetime FT/RET/MW/OOD/XO, second domain and scaling remain unestablished. Fresh council and next design are lead-owned; no run remains active or queued.


### 2026-11-07 13:45 UTC — Round31 independent reviews and selected CPU diagnostic

- Three independent round31 reports were saved before peer exchange: `docs/reviews/2026-11-07-round31-execution.md`, `2026-11-07-round31-learning.md`, and `2026-11-07-round31-identification.md`. Requested Opus was unavailable; inherited-model use is disclosed. The execution advisor proposed prospective common-module confirmation of the saved checkpoint, the learning advisor proposed prospective acquisition using the saved checkpoint versus its ancestor, and the identification advisor proposed CPU-only replay of saved submissions before further model expenditure. These are attributed recommendations, not executed results.
- The identification advisor statically identified an e20 coverage defect: both saved programs use Unicode-aware digit matching, while the contract requires ASCII digits. The existing Arabic-Indic digit fixture's numeric range masks this distinction. The advisor proposed `{"line":"١","low":1,"high":1}` with expected `[false]` as a separate challenge. No candidate execution occurred during that review; the original finite-fixture scores remain unchanged.
- After the blind reports were sealed, the lead selected one CPU-only common-interface replay of all 48 saved closed-panel submissions, with at most 98 sandbox checks including the separate e20 challenge for both conditions. No generation, training or checkpoint loading is selected. The alternate interface and minimal isolated harness are in construction; readiness/code review and a separate launch decision remain pending. The original Am129 `closed_learning_gate_failed` verdict remains unchanged, and this diagnostic cannot promote or adopt its checkpoint.
- The learning advisor's follow-up design review supports the bounded diagnostic with complete paired denominators, deterministic symmetric extraction, unchanged whole-module bytes and return-value scoring, and the extra e20 challenge reported separately. Its prospective acquisition recommendation remains a distinct possible follow-up, not an authorized run or automatic continuation. Review: `docs/reviews/2026-11-07-round31-replay-learning-review.md`.
- Am129 terminal reconciliation already appears immediately above; no duplicate terminal record was added. Its normal 373.316568944-second termination, admitted saved/reloaded update, 2/24 versus 0/24 closed result with zero registered semantic wins, unentered memory panel and unchanged MISSION status remain as recorded there. This entry records review/selection only, not a new experiment outcome.

- Lead Amendment130 now records the selection above: isolated `/home/isaac/work/Experiments-m4-module-replay-v1`, fifteen-minute preparation target, one proposed inclusive 120-second replay deadline plus ten-second teardown, and separate frozen-readiness launch authorization required. It explicitly retains the native guard's narrow executed semantic correction and rejects a universal formatting-only inference. Build-only status is also appended to `V3/TAKEOVER-STATUS-20261107-0330.md`; no operational replay result is reported.

- The learning reviewer independently matched all 24 unchanged contracts/states and all 48 saved generation/raw-reply/weight-flag/original-outcome joins, plus all three historical source hashes. Six trusted synthetic sandbox boundary cases passed in 0.127552540 seconds: module exception, stdout separate from return, JSON string preserved as a string, invalid bytes return, top-level import/helper with positional argument, and final callable `solve` binding. All six processes exited 0, were reaped and absent at inspection. Receipt `docs/reviews/2026-11-07-round31-replay-learning-tests.json`, SHA `ec6dc6655d2f892a954f7ad603438e4e45683698612b31b31459250e864b2699`. No saved candidate program, model, GPU or checkpoint ran. The initial static unique-function restriction was removed before freeze; final callable lookup and explicit `__name__='replay_submission'` were tested. Scoped causal/data/boundary review passes; independent final runtime/freeze and launch decision remain pending.

- Before freeze, the builder changed captured stdout/stderr limits from per-stream characters to a combined 32,768 UTF-8 bytes with a post-call check. The learning reviewer ran one additional trusted synthetic boundary case only: 16,000 ASCII stdout characters plus 9,000 `é` stderr characters (34,000 bytes, 25,000 characters), catching the write exception and returning a valid object. The wrapper rejected the return despite that catch. One sandbox exited 0, was reaped and absent; wall 0.023548665 seconds. Final tested wrapper SHA `4fbb60cf02fa194d42dc18a1b8df2c31dee06be58fab242a3d86f347360f4db3`; receipt `docs/reviews/2026-11-07-round31-replay-learning-output-bound-test.json`, SHA `eed06e9d8489cc625e178f87568ec2f07be9384a7df35c37e1b2f344da4c3890`. Seven trusted synthetic checks total; no saved submission/model/checkpoint executed. Earlier six-case receipt is preserved with its earlier wrapper hash; the new receipt binds the final execution-component hashes.

- Final pre-freeze wrapper delta adds `if fragment:` before appending a retained log fragment, avoiding an accumulating list of empty strings. The learning reviewer verified that reverting only this guard in memory exactly reconstructs the already tested wrapper hash; no additional execution occurred. Final wrapper `4fbd125df4399e77015ee7166e97981d560c844b815f40fe706c4713873238db` is statically bridged to executed wrapper `4fbb60cf02fa194d42dc18a1b8df2c31dee06be58fab242a3d86f347360f4db3`. The output-bound receipt now records both identities; final receipt SHA `d65e35a4a9b3573269bf95dcb3b0e2f06ae2aa24b039b97a27f18b15e59830a1` supersedes its earlier pre-bridge hash. Trusted synthetic execution count remains seven.

### 2026-11-07 13:54:32 UTC — Am131 exact saved-module CPU replay launched

- Lead Am131 authorized one exact frozen CPU-only packet. Immediate13:54:27.059608UTC checks matched13frozen files/133external identities; no conflicting worker/guard and new output/review/guard/dispatch paths absent. Manifest `3bef3da58ee06a75436a7d007d96a63442071d57c748fae2814386b04bb719b7`, registration `54fbd8c219060b0a9c751015d48f8707fd83f1953cd68c9930e0563bb9b6cbc1`, data `6851fb711c6e7a1cdfb29e1ece6876897ced64c5541eb55f4d0256b193656d16`. Runtime report SHA `f18fd99c1c12987da34214b05a2c3d17daa6fe3c9b2698addb08837e3b7ce079`; approved external review `2e7963c65f9dd0d9f9d3eac806bdcfd039da0640f6f4e0b4d662af83ff5cdd52` preserves unapproved review `6a2e82ede7f71dbdfdf1596a95e7c6808fb16fadaf96008b3f436247e4a2b80f`.
- Launch13:54:32.298836UTC, supervisor3123756, sole worker3123763, session41150, empty CUDA visibility. One120+10guard,148watched arguments/147resolved paths. Output `V3/m4-module-replay-v1-r1`. Guard captures exact worker argv/cwd/stat/environment; run was too short for a separate independent live observation. All48saved submissions×2original states plus2separate e20 checks; no model/generation/training/checkpoint load, retry/reset or promotion.

### 2026-11-07 13:54 UTC — Am131 complete diagnostic and independent terminal reconciliation

- Normal guard exit0/no signals/exception,2.267251887seconds; worker2.218112016seconds. `diagnostic_complete`, terminal/accounting_final/source_integrity_valid true. Result/phase byte-identical SHA `a3fc5b76f2b99755833f3dae2b37a9ce4677de7af1b0731070956469936c5b62`.98check starts/ends and98actual sandbox receipts; no unfinished checks. All24original paired contracts complete: ancestor3/candidate5,2wins0loss22ties/net+2, raw semantic_output_wins2. Shared passes e10/e11/e20; new candidate wins e00/e16. Original Am129 gate stays failed.
- All48modules passed the common transport/syntax reader. Program counts: ancestor3qualified/15output-semantic failures/6ordinary execution errors; candidate5/16/3. Original-state outputs36versus42, execution errors12versus6, state passes9versus16, string/nonstring mismatches16versus2. State counts are not independent contracts. Both old winning e11/e20 pairs become ties. Both separate e20 challenge programs return[true]against[false], confirming the Unicode-digit fixture gap without changing the old24-contract denominator.
- Both e00/e16 ancestor returns are serialized strings rather than required native objects. e00 state1 additionally visibly retains Unicode key `é` while candidate excludes it; unchanged code uses ancestor isidentifier() versus candidate ASCII matching. e16's visible normalization algorithm/content aligns across arms. No string was decoded/coerced for rescoring; raw semantic_output_wins does not itself isolate algorithmic from representation benefit. Remaining execution errors leave counterfactual outputs unknown. Memory panel remains unmeasured; no checkpoint promotion, semantic-generalization or mission-bar claim.
- Independent audit matches13frozen files/147resolvedguard paths, all saved lineage/body/input/hash joins, envelope/strict semantic verdicts, ordered attempt/sandbox accounting and paired summaries. All98sandboxes exit0/reaped; all100owned PIDs absent, including supervisor3123756/worker3123763; no owned nonzombie group/session. Session41150 completed exit0. No postterminal program/model/checkpoint execution or shard scan.
- New physical2.267251887seconds plus historical65.343710506acquisition and373.316568944learning totals440.927531337seconds, each campaign once. Nested sandbox2.077454635seconds is not added; childpeakRSS29,364KiB,user/systemCPU0.176244/0.155530seconds; GPU telemetry null/no GPU operation. Preparation and overlapping review remain separate.
- Audit SHA `30d57dc96c5433ac7c950912aa3bc6f9067c342b75a54773f49e397dfcb13906`; guard `b6f88139999f39fb710364925be594b392879e7614b1c4be1f0245ae473c8198`; cells `92b7a3ffdb9d15aed1546c1485c237b690117e124cca51e6cd4244956fa1ca4c`. Terminal report `docs/reviews/2026-11-07-m4-module-replay-terminal.md`, SHA `e499f419c5e6f120d66b80fc9946991d91d5f5c59ac724044c11a248fda87092`. Fresh council/next design lead-owned; no active or queued run, full goal incomplete.

### 2026-11-07 — Round32 and Am132 prospective-acquisition construction

- Three independent blind round32 reports were sealed before peer exchange: learning, architecture and identification under `docs/reviews/2026-11-07-round32-*.md`. Requested Opus was unavailable; inherited-model use is disclosed. All proposed prospective acquisition before another writer; two proposed a source-card ancestor comparator. Lead Am132 selects one sixteen-contract engineering screen with untouched validation. Am131 terminal reconciliation already appears above and is not duplicated here; Am129 remains failed and its memory panel unmeasured.
- Build only at `/home/isaac/work/Experiments-m4-prospective-acquisition-v1`. Sixteen new contracts occupy four related and four unrelated strata, two per stratum, three development and three validation states each. Compare byte-identical saved candidate withheld, ancestor withheld and ancestor with both exact original source cards. Native model/sampler and common module interface remain fixed; no writer, training, NLL, planner or feature calls. Separate frozen-readiness launch authorization remains required.
- Each policy has at most two proposals. Development first-failure feedback contains its own actual program, failed public input, output/error and PASS/FAIL, never expected answers. First development-pass commits a program; validation is once-only, failure has no further revision or feedback. Qualification requires all six states. The local complete-panel gate requires positive candidate-minus-ancestor net, unrelated net nonnegative, no lower aggregate qualification than cards and at least one related same-input final-program native-content correction. No statistical FT/noninferiority/population claim or automatic adoption follows.
- Maximum96generations/49152output IDs,288development plus144validation checks,432total; one1200-second guard plus10-second teardown. Ordinary futility finishes the entered three-policy comparison and uses final validation qualification. Historical physical campaign costs65.343710506+373.316568944+2.267251887=440.927531337seconds remain counted once, with mandatory acquisition/learning versus research evaluation costs separately exposed.
- Independent author manually specified all96expected objects; independent identification review rederived them and checked contract novelty against all48historical M4 contracts. Data SHA `4dee9a8ae86b32152a3258c26df67aad77aef16cf378d0300f07cc5adeab0c36`. All96trusted witness states pass; all32wrong-semantic algorithms are discriminated in both development and validation with structurally valid native outputs. One prefreeze p09 validation plus-sign coverage miss was repaired without changing its expected output; initial data/failed coverage receipt remain preserved and only that trusted sandbox was repeated.
- Readiness fixture work:17sandboxes,102witness and204wrong-algorithm evaluations, all reaped/absent;0.486390728seconds summed execution wall. Final receipt SHA `b1ce23bded0bfeb34d50f66fe42db622d156aef7a23addbe6d6b16ac76f6072c`. Scoped public/private prompt/seed, schemas and final-program content-gate checks pass189assertions in0.001857527seconds, no Torch/model execution; boundary receipt SHA `7f9f7b42aef0af1523bfabf3daa4fae2c358f93d51f2ddab7ae97caf6c5c79ae`. Report `docs/reviews/2026-11-07-m4-prospective-acquisition-data-audit.md`. No actor or saved-submission execution occurred; finite fixture coverage is not source performance.
- Builder round32_architecture; independent data author/boundary reviewer and factual ledger owner round32_learning; independent data/runtime/accounting reviewer round32_identification. Final runtime verification/freeze remains pending at this entry. No launch, retry, new writer or lifetime adoption is queued. Full FT/RET/MW/OOD/XO conjunction, second domain and scaling remain unestablished.


### 2026-11-07 14:15 UTC — Am132 prospective acquisition frozen runtime readiness, unlaunched

- Frozen `/home/isaac/work/Experiments-m4-prospective-acquisition-v1`, revision `M4-prospective-acquisition-v1-r1`, at14:13:55.705UTC:571manifest files/8,714,120bytes. Manifest `b068ba72352e6abdab415d277fb417e2e0a4a5c23deba1d28355cf021b2a018c`; registration `2796eae88c1e8eb57bbf52d4b59bec52e9e0258644dc0104a9e8f628d9a87670`; data `4dee9a8ae86b32152a3258c26df67aad77aef16cf378d0300f07cc5adeab0c36`; schedule `a9f2dd8ecf3416741e88cae178b9c48d3e604b3a7df61640d90af8ab20540522`. Original541predecessor files remain unchanged; new tree retains534unchanged at identical paths, changes3root metadata files, omits4generated pytest-cache entries and adds34files. Old root metadata remains under m6/predecessor.
- Final independent14:15:15.437614UTC metadata/dispatch inspection matches complete file set,140installed identities,3saved-checkpoint artifacts,5package versions,7smallbase/tokenizer hashes and4large-shard resolved-path/size identities. No repeated large-shard scan, real Torch/model import, historical checkpoint deserialization, sandbox or actor/saved-program execution by this reviewer. Final inspection0.332814seconds is not total preparation. Directory creation14:06:25.512UTC to freeze is about7m30s; overlapping preparation/review is separate.
-16contracts across4related+4unrelated reporting strata,2each, contain3development+3validation states each. Independent manual expected-value review and stored witness reconciliation cover all96states. Author campaign17trusted sandboxes/102witness evaluations/204wrong-semantic evaluations tests32distinct algorithms; each current control is discriminated in both splits with valid native schema. Initial p09 plus-as-space validation miss preserved; one pre-freeze literal-plus correction and one narrow rerun are bridged by final fixture receipt `b1ce23bded0bfeb34d50f66fe42db622d156aef7a23addbe6d6b16ac76f6072c`. All17authorPIDs absent at final review. Boundary receipt189assertions `7f9f7b42aef0af1523bfabf3daa4fae2c358f93d51f2ddab7ae97caf6c5c79ae` remains readiness only.
- Six module-runtime components match audited Am131 bytes. Sandbox mounts only trusted runner/JSON utility, current public input and exact module; expected values/checker/authoring data are outside. Source-card payload exactly matches both qualified historical contract/functions, fixed order/location each card-policy turn. All48actual tokenizer initial prompts fit≤469input+512output reserve=981; actual revisions are sized before each generation. Overlength leaves an incomplete context-feasibility result without truncation or ordinary policy-failure claim.
- Runtime restoration first validates the323,220,910-byte trusted payload hash `c40e0487ad589889be93f6d87de78e5de1fab7d807d635eb0a96f387a654faff`, historical state/initial hashes and adapter metadata/keys/geometry. Actual ancestor zero-B proof/restore and candidate restore precede reads; candidate tensors remain loaded and both ancestor policies disable hooks. Exact candidate weight/hash and persistent-hook identity checks occur before/after policies and finalization. Existing unchanged protection evidence reused; no training/NLL/protection rerun/save. Builder9tests passed1.987seconds using synthetic CPU tensors/model, including4synthetic backend generations and0/196/0/196hook counts; no pretrained actor or GPU operation.
- Independent synthetic protocol tests pass104,958futility aggregate combinations,5policy paths, final-program content exclusions and16private-prompt/32public-key checks; worker tests pass normal/overflow/failed-integrity-overflow/technical/interruption finalization and partial1/unentered15counting. Receipts `47c47da87e382fadd5cfa51c5b7616e30684bc1d44d63f5362e02766a76b138d` and `adcf3f6b8465034234964e1505f3c02cca008c16be58069cc801e2290555d5b6`. Builder/author/reviewer checks overlap; no independent model-evidence claim. Maximum96generations/49,152output IDs,288development+144validation=432checks, zeroNLL/features/planners/training. Commit firstdevelopmentpass; validationfailure cannot be rescued. Content gate uses both FINAL programs on the same actually executed input and excludes representation-only mismatch; complete three-policy boundaries govern arithmetic futility. Local positive requires all16contracts.
- Cost scope retains440.927531337historical physical seconds once, with65.343710506acquisition charged to candidate/card standalone policies. Raw Am129 backend receipts identify254.638573seconds heldout-generation research expense and86.668651protection-generation/1.279073NLL/1.118561training seconds; nested stages are not summed and remaining allocation is explicit. Current direct model/check costs bypolicy, candidate checkpoint/identity overhead, card tokens, common setup and unresolved guard residual are separate. Exact cached execution remains legitimate; crossover is unmeasured.
- Print-only exact command in `docs/reviews/2026-11-07-m4-prospective-acquisition-runtime.md` expands716watched arguments/715resolved paths, unchanged guard and sole m6.run under1200+10seconds. New output/review/guard/dispatch paths absent. TechnicalPASS runtime report SHA `0a60442f0a2d7311866c87021b8dee0a43f9e9cda991c5716ef1bd4c1869ec8d`; unapproved launchreview SHA `4c6e8c96ed600089cc7c010654edefaa895c356c77d9d10289ab5b7245142f75` remains approved:false. Final verification receipt `cd8ad574e0772869748743732ba68b850c8296fa3e83db102affd3b9bad0c08b`. Separate lead launch amendment and immediate process/GPU-idle/identity/new-path checks remain required. No launch/retry/continuation occurred; Am129 stays failed, and useful-learning confirmation/lifetime conjunction/second-domain/scaling remain unestablished.


### 2026-11-07 14:19:41 UTC — Am133 exact prospective acquisition packet launched

- Lead Am133 authorized one exact frozen packet. Immediate14:18:55UTC source/dependency/checkpoint/base metadata verification matched571source files,140installed identities,3checkpoint artifacts,5versions and unchanged guard. GPU inventory contained desktop clients only; exact argv process check found no conflicting worker/guard. Output/review/guard/dispatch paths absent before approved review creation. A preliminary substring process check matched its own shell before any file write or launch; corrected exact-token check passed, recorded in dispatch.
- Launch14:19:41.681750UTC; supervisorPID3129632 and sole m6.run workerPID/PGID3129639. Both independently observed live14:19:56.016792UTC at exact frozen cwd/argv. Output `/home/isaac/sleep-bank-runs/v3-20261103/m4-prospective-acquisition-v1-r1`; sibling guard stores process/live receipts; runtime owns unifiedsession66683. One inclusive1200-second guard plus10-secondteardown watches716arguments/715resolvedpaths.
- Approved externalreview SHA `ee768964440edef0e008d7593c29e9ba59cce360fa94a02943e60aaeaa3f5541` binds Am133 text SHA `c77484087abd032c7069e5d31d16145280674bd893dabdde12253c5460791b4e` and exact dispatch/environment. Unapproved readinessreview `4c6e8c96ed600089cc7c010654edefaa895c356c77d9d10289ab5b7245142f75` remains unchanged. Manifest `b068ba72352e6abdab415d277fb417e2e0a4a5c23deba1d28355cf021b2a018c`, registration `2796eae88c1e8eb57bbf52d4b59bec52e9e0258644dc0104a9e8f628d9a87670`.
- Execute Am132 unchanged:16newcontracts/3policies, first-development-pass commitment, no validation rescue/feedback, max96generations/432checks, no training/NLL/features/planner/protection rerun. At14:19:56 initial checkpoint restoration had completed and firstgeneration was active; no complete triple yet. No retry/reset/fallback or automatic writer authorized; full goal incomplete.


### 2026-11-07 — Am133 complete prospective acquisition terminal and reconciliation

- Normal guard exit0/no signals/exception/deadline in271.045792254seconds; worker270.055449959seconds. Status `acquisition_gate_failed`, terminal/accounting_final/source_integrity_valid true; result/phase byte-identical SHA `afe55479fec0224309336ffd877523e8a36e3283d66d1a3b686f6721b440dac8`. All16three-policy comparisons complete, zero partial/unentered, no early stop/retry/fallback. Session66683 completedexit0.
- Final qualification candidate12/16, ancestor11/16, sourcecards13/16; first-proposal11/11/13; actual proposals20/20/19. Related4/8,3/8,6/8; unrelated8/8,8/8,7/8. Candidate-minus-ancestor1win/0loss/15ties, unrelatednet0, related-contentwins1/losses0. Candidate-minus-cards1win/2loss/13ties. Complete local gate fails only aggregate card parity (net−1); positive ancestor net and native-content requirements pass. No failed task receives fictional samples-to-success.
- Sole candidate>ancestor/content contract p09 sorts indices by once-decoded URL strings. Candidate firstproposal uses unquote with redundant plus protection and passes all6states; ancestor FINAL secondproposal uses unquote_plus and on shared developmentstate2 returns[3,4,0,1,2]versus correct candidate[4,0,3,1,2]. Both return structurally valid native arrays and actually execute the identical input; no discarded-attempt/representation-only contrast. Card also passes firstproposal. Candidate alone repairs p11 into qualified using unquote; ancestor/card already qualified firsttry, leaving total candidate/ancestor proposal counts equal.
- Card-only successes versus candidate p00 and p02: withheld p00 programs use splitlines(keepends=True) instead of literal-LF splitting; withheld p02 programs decode percent bytes through chr individually and fail multibyteUTF-8 validation. Both p02 first-proposal validation failures terminate with no rescue. Candidate's sole counterwin versus cards p04 is intervalunion. Allpolicies fail p08paragraph grouping/p10decode-chunk-newline composition. These are local executed outcomes, no population/FT or universal-validity claim.
-59backend generationstarts/ends, zero errors/dangling; allEOS151645, maximum383output/627inputIDs, no cap/contextoverflow. Generation inputs18,455IDs/outputs10,898IDs total. Exact public prompt/revision/fixedcards, publickeys, counterbalancedorder and task-history isolation reconcile; validation never enters laterprompts. All59transport parses reconstruct fromrawreplies. No NLL/training/features/planner/protectionrerun or newcheckpoint.
-147development+114validation=261checks;260sandboxes all exit0/reaped. One card p10revision fails transport for multiplefences beforeexecution; one ancestor p10initial program raises TypeError for unquote(plus=False), then its revision executes but remainswrong. Native outputs candidate89/ancestor83/cards87; statepasses81/75/82, ordinaryexecutionerrors0/1/0, preexecutionrejects0/0/1. Statecounts are not independentcontracts. Final-program lineage/same-input native-content gates and strict checker outcomes independently agree.
- Exact restored candidate weight remains `ca815492ccd1e19eaa5ed9da696641bdffd30ee7f1438fbcbfcd4c0c6d8161d3`; actual ancestor/candidate restore and196finitezero-B proof passed;97policy-boundary/final weight/persistenthook checks pass. Final715resolvedsourcepaths/checkpointartifacts/base metadata match. All262ownedPIDs absent:260sandboxes, supervisor3129632, worker3129639; no ownednonzombie groups/sessions. No postterminal actor/Torch/sandbox/program rerun, checkpointdeserialization or large-shardscan.
- Current physical271.045792254seconds +prior440.927531337 totals711.973323591seconds once. Candidate generation137.779418/check2.042679seconds, ancestor59.740622/1.935503, cards38.150359/2.007742; input/outputIDs5063/4466,4952/3941,8440/2491. Backendms/outputID includingprefill30.849/15.157/15.313; excludingeachfirstcall30.706/15.161/15.326. Candidate outputlength+13.32% versusancestor does not account for2.035× per-IDtime. Candidate uses196two-linear-projection hooks; differingsequences/prefill mean isolated hook-overhead magnitude unmeasured. No new benchmark.
-97identitychecks12.992237seconds are outside generationtimers: candidate32+final4.424145seconds, comparison64checks8.568091seconds separatelyreported researchauditwork. Base load4.936605/checkpointrestore1.195142/directgeneration+checks241.656323seconds; unallocatedphysicalresidual10.265486includesguardminusworker0.990342. PeakGPU15,688,059,904bytes, childpeakRSS8,120,372KiB, user/systemCPU256.796418/6.898145seconds. Nestedtimingsnotadded.
- Full-cost sensitivity charges65.343710506historicalsourcecollection to candidate/cards, identifies91.107299historicalmandatorylearning/qualification/save seconds and254.854272heldoutgeneration/check researchseconds;27.354998historicalresidual remains forallocation. Standaloneoperationalseconds/verifiedsuccess candidate25.569–28.704, ancestor6.056–6.989, cards8.530–11.424 acrossexplicitresidualallocation bounds; these are notCIs/futureprices/additivephysicaltotals. Replay/comparison-audit R&D and preparationlabor remainseparate. No recurrence/exactcachedexecution/naiveICL/XO claim.
- Independent audit `2745b773a2ce18094209fa577e5bd885c9616d779fdd93d464f3e275522754ac`; economicreceipt `ac63bde25d88c561fa4483bd61a2b56ec2db53e99a605a15de2b3b5210d325ec`; guard `c16ed0e7fee2eb9c5d62743efa713243e3fde14e1361ca4cee0f2da2b0182c7f`; calls `1b59a07d651d2ab42830d53ab0104adbb49b4b5a6c48db4a12dbdb4dd801543c`; cells `d2e39bbdb01c967f2ef4092b6e795b84de08b73b5d330cde4dec0d88f071afbe`. Terminalreport `docs/reviews/2026-11-07-m4-prospective-acquisition-terminal.md` SHA `dea3deecb8a74a035420e09c4ce52012c098829a0b07c2bc61bb87dfe467f577`. Am129remainsfailed; no checkpointadoption/writer/same-batchrescue/nextlaunch authorized. Freshcouncil/lead decision pending; unifiedlifetime/second-domain/scaling goal incomplete.


### 2026-11-07 — Round33 and Am134 contextual-consolidation construction; unlaunched

Three independent round33 reports were sealed before exchange: learning, architecture and identification under `docs/reviews/2026-11-07-round33-*.md`; requested Opus was unavailable and inherited-model use disclosed. Lead Am134 selects all thirteen exact Am133 source-card-policy successes, explicitly off-policy for the saved predecessor, for one broader new-evidence consolidation. The failed Am129 and Am133 gates remain unchanged. Initial proposals and the lead decision are recorded in Am134; no new empirical result is inferred from council agreement.

Build `/home/isaac/work/Experiments-m4-contextual-consolidation-v1`: architecture builds incremental state/protection/writer/evaluation; learning authors source qualification and fresh data, checks privacy/provenance, and updates ledger/status; identification independently reviews expectations, state handling, runtime and economics. Freeze three new qualification inputs per exact source; all K survivors, without edits/replacements, become once-only CE targets and the identical fixed library. K=0 stops before model/protection/training. At most K+4 optimizer steps/K+12 training forwards; KL reference is pre-write predecessor, original-foundation NLL limits remain cumulative. Exact p09/p04 policy-retention sentinels supplement unchanged protections.

Fresh sixteen-contract screen (eight related/eight unrelated), three development plus three private validation inputs, at most two proposals, four policies: predecessor withheld, new withheld, new+library, original ancestor+same library. First development pass commits; validation failure receives no repair. Local positive closed net/content gain, unrelated net>=0 and new+library count>=ancestor+library are required; closed-versus-contextual comparison and costs remain reported without automatic replacement or FT/XO claims. Tokenizer-only prior-library sizing is feasibility evidence, not future revision fit.

Preparation is build-only with a thirty-minute target; source/checker/model execution remains governed by Am134: trusted witness tests allowed, historical source programs and actor/model/training not authorized before separate frozen readiness and launch. No GPU experiment is active or queued. Proposed bound one1800+10 guard, enclosing188 generations/697checks-actions/26NLL forwards and one bounded write, tightened before launch for proven receipt reuse. Serving-cost decision precedes any separately registered mixed lifetime. Unified FT/RET/MW/OOD/XO, second-domain and scaling requirements remain unmet.


### 2026-11-07 — Am134 data and boundary preparation, unlaunched

Independent data authoring completed39 new source-qualification inputs and96 new evaluation inputs (16contracts,8related/8unrelated). Unrelated tasks were redesigned before reads relative to the new13source batch; exposed GCD guard prevented a near-duplicate task. Independent identification reviewer manually rederived135expectations. Prefreeze tab-width, wrong-algorithm-discrimination and exact-input-novelty corrections are preserved in authoring history, without source-program execution. Final data SHA `bb597d8e76a223ca2161bde7ac344d1c28ecb6fce8042901c104f37c319bb76b`; qualification SHA `c2c5e9c07a11983c36033a2a826afb38a568199f9b2d016d7a7808a7e7042743`.

Trusted fixture work:32sandboxes,147witness and294wrong-algorithm evaluations including scoped repeats;58distinctwrong algorithms discriminate source qualifications or both evaluation splits. All ownedPIDs reaped/absent;0.873249233seconds summed sandboxwall. Final composedreceipt SHA `16f1a36029a13cfa6f872dc51b7941e98d26a4d55b59cebee389a1e31eed82d0`. Pure-data/inert-protocol checks pass323assertions in0.024450353seconds, noTorch/model/sourceexecution; boundaryreceipt SHA `037dcb68501882a6ad7ec3d067659e5c35381bd8007ffd83929f3bd3192f9639`. Exact13 offpolicy source/teacher/student joins, privatefield/seed isolation, four-policy library/adapted flags, p09/p04 historical prompt/seed/success joins and validation-finality checks pass. Builder fixed inherited paired-strata loader restriction without changing Am134 gate.

Report `docs/reviews/2026-11-07-m4-contextual-consolidation-data-audit.md`. Final runtime freeze and separate launch remain pending. No historical program, actor, checkpoint or GPU execution occurred in this work; no operational experiment active/queued. Actual survivors/admission/benefit/crossover are unmeasured; finite fixture coverage is not universal validity. Original failed gates and full unfinished mission remain unchanged.

Am134 final boundary rebind: after builder added before/after sentinel adapter-control checks and changed a comment,323pure-data/inert-protocol assertions pass again in0.025017442seconds. Final receipt SHA `759e835ebbd2f0fab71f8bde0159595add6795f3345574a911cd0e9b3b57ecee`; prior boundary receipt preserved. No fixture/model/historical-program rerun; qualification/data hashes unchanged.


### 2026-11-07 15:06:32 UTC — Am135 exact contextual-consolidation packet launched

- Lead Am135 authorized one exact frozen packet. Immediate15:05:57UTC inspection matched612source files,143installed/external identities,5packageversions,7smallbase/tokenizer hashes and4large-shard metadata identities. Exact-token process check found no conflicting worker/guard; GPU held desktop clients only. Output/review/guard/dispatch paths were absent. Unapproved review remains unchanged.
- Launch15:06:32.074973UTC; supervisor3140908, sole m7.run worker/PGID3140915, unifiedsession95766. Both independently observed live with exact argv/cwd/stat at15:06:49.065476UTC. Output `V3/m4-contextual-consolidation-v1-r1`, sibling guard;1800+10seconds,757watcharguments/756resolvedpaths.
- Approved externalreview SHA `f5e6ce4f05f58459ba6c5bfa74c1bba50658d484b4ff891fa96bf5b893ec9f9c` binds Am135 SHA `495b09d501864faafbca428a117f98206d9cb057a2508133ffd50e652ce1eb60` and exactdispatch/environment; dispatch SHA `1483e372738867d1ed4f2bce9f420da4f6e3702eb7034fed2f3daa42e1f458c5`. Manifest `1b4d32298aab23da9152a90f84ce736c548e002e116771e418aaa9e1cbeb8e2f`; registration `0621ba00c658b1aca644a3c75c7579dce8e94d0ef594a935dbe59065fecd7f1a`.
- Model-free qualification completed39/39checks and39sandboxes, all13exact off-policy source programs surviving in chronological order. This is finite stronger qualification, not universal correctness. Subsequent writer/admission/fresh four-policy evaluation remained unmeasured at this launch entry. Execute Am134 unchanged,160generation/665check-action/26NLL ceilings and one17step/25forward maximum write; no retry, serving change or automatic continuation. Full mission remains incomplete.


### 2026-11-07 — Am135 contextual consolidation rejected; exact rollback and terminal closure

- Normal guard exit 0, no signal/exception/deadline: 132.520781 seconds; worker 131.513248. Status `qualified_update_rejected`, terminal/accounting-final/source-integrity true; result/phase identical SHA `858c36bddf2e1692c4688ad5dbf44ce9335d201869a4172f53528034a6fbc1c8`. One authorized run, no retry. All 756 watched identities match; all 72 owned PIDs absent (70 sandboxes plus supervisor/worker), no owned non-zombie group/session.
- All 13 exact off-policy sources passed 39 new checks; every survivor became one CE target and identical library entry, no old CE replay. One actual 13 CE + 4 KL pass completed 17 optimizer/backward steps and 25 forwards. Frozen prewrite-predecessor KL; 13 prewrite NLL values equal historical predecessor, 13 postwrite values checked against immutable original foundation. Maximum original-relative NLL increase 0.000301162858 passes +0.1 without ratchet. Finite squared parameter delta 12.2806051486.
- Admission failed behavior: generic 4→4, procedure 3→1, native 4→2; p09/p04 exact policy sentinels both passed first proposal/all 12 checks. Procedure behavior-02 changed app.ini scope/preservation (all five total attempts wrong; one Bash exit 2). Procedure behavior-03 first used wrong path substring and failed refs.tsv, then four malformed-fence rejects. Native p02 returned tuples rejected as non-JSON; native p03 stray closing fence failed syntax before execution. Two procedural semantic losses are distinguished from native representation/syntax losses; aggregates do not prove four algorithmic losses.
- Five total procedural attempts means initial plus four revisions. Actual 4 generic + 16 procedure + 4 native + 2 sentinel = 26 generations; 39 qualification + 16 action + 8 native + 12 sentinel = 75 checks/actions, 70 actual sandboxes. All 53 backend calls complete: 26 generation/26 NLL/1 training; generation 10,756 input/3,612 output IDs, NLL 8,540 input IDs; partial learner counters exclude sentinels and NLL.
- One proposal, zero admission, one exact rollback. Deployed full state `98b54402fd80af47f14bd111b7a9b9e145d1d8090bc2d8b346ac920c3ae5f774`, predecessor weight `ca815492ccd1e19eaa5ed9da696641bdffd30ee7f1438fbcbfcd4c0c6d8161d3`. Rejected proposed weight `af3faebf888888c87993fc32e85336e60818b976d913c3da7a7f17383251a68d`; rejected tensors were not saved, only hashes/delta/norm/receipts/drafts retained. No new checkpoint or four-policy comparison; fresh acquisition/economic effects unmeasured.
- Generation 113.501920 seconds, NLL 1.837749, training 2.173327, qualification 0.898432, native checks 0.159374, filesystem 0.100920, sentinel checks 0.281247, setup 7.019073, unallocated guard residual 6.548739. Nested totals excluded. Prior physical 711.973324 + current = 844.494104 seconds once; historical source/card acquisition already included, with research/deployment scopes separate. No future serving savings or XO claim. Peak GPU 18,928,480,768 bytes; state counter 41,274 bytes/library 11,960/training rows 18,699, no checkpoint.
- Independent terminal audit `db1626b223206c5aadad2a6a02de030ba6952e4648c084b40869154c7a74e8ee`, guard `196eaf2b224d1bfdc0417cd63d0fe277f49930d4dec791109757a789f80d642b`, calls `7591f8dde559691e64502a2c2faafce478738c09f020e20a7d7b686b5ebfe62b`, cells `f0acf83fe39943dfa6c384140877d63bf741787889113cb874127b189afdc9f2`. Terminal report `docs/reviews/2026-11-07-m4-contextual-consolidation-terminal.md` SHA `cc34e88dd51c93dfdcc0ad4ae2bc876a17a326051738eb2be2132a68adf60bca`. Unapproved readiness review preserved. No further writer/serving run authorized or queued; failed earlier gates unchanged and full mission incomplete.

### 2026-11-07 — Am136 protection-coverage packet built and frozen; unlaunched

- Isolated `/home/isaac/work/Experiments-m4-protection-coverage-v1` copies immutable m7 and adds m8. Former unentered Am135 sixteen-contract panel is source-only; source teacher is original ancestor plus exact thirteen historical cards. First eight chronological qualifications are collected, minimum six after exhaustion. No actor, historical-program execution, real checkpoint deserialization or training occurred during construction.
- Two writes independently restore saved nonzero P0; identical fresh K CE rows precede twelve KL slots. A uses old four plus eight length-matched generic responses; B old four plus four native/four Bash successes. All references freeze before CE; exact sampled response IDs including EOS and original public prefixes are retained. The common CE-then-KL order differs from inherited shuffled sleep. Complete finite nonzero proposal protection includes unchanged original-foundation NLL/historical behavior/sentinels and new preservation, irrespective of other failed gates. Finite rejected tensors are saved once, explicitly unadmitted, before exact rollback; only admitted states enter six-policy benefit reads.
- Independent authors supplied rehearsal12generic/8native/12Bash, preservation8native/8Bash and benefit16contracts with3development+3validation states. Reviewer-requested structural-overlap replacements, exact heterogeneous schemas, explicit common public Bash filesystem obligations, and six weak-split input refinements are retained with original author artifacts. All16 registered benefit wrong algorithms discriminate both splits. Trusted author checks establish finite fixture readiness only; no source or actor outcome is inferred.
- Independent scoped tests:13 synthetic CPU/inert tests PASS in2.066seconds; pure boundary1379assertions plus14850matching subsets pass. Checks cover frozen nonzero references, ordered optimizer work, complete failed-gate preservation, exact rollback/rejected artifacts, B-only admitted evaluation with A omitted, six effective states/hook removal, exact response lengths, schema compatibility and honest overflow. Initial builder synthetic CPU test omitted CUDA visibility suppression and Torch reported CUDAinitialized, failing no-CUDA assertions; no pretrained model/checkpoint/GPU tensors or actor reads occurred. All subsequent preparation uses empty CUDA visibility and passes no-CUDA assertions.
- Tokenizer-only final initial fit:48 bank prompts max295input IDs;16 source-plus-thirteen-card prompts max2666input IDs, each within4096 with512reserve. Six later private index2 refinements preserve initial prompts/keys/schemas and receive a narrow sizing/data rebind. Actual generated anchor eligibility, future K-card library and revision fits remain runtime gates, with no truncation.
- Frozen687files manifest `d8aa5d612a96f5553ced3360048ad904cbcec7ac81dec6eab4a44b41b71f6aaa`; registration `821247ac91616b0df651bc75f779746c1fe820ed25d73797fdf31d819406443a`; schedule `2c9027f805e78131e2f307134dbfb05ecdbb1b741032d61567d858abff1ba840`; benefit data `de68f7cd90b6ac8bad7f8b60fc6d7d62239cf79a98a36b5ecc89aa9329a66e8f`; rehearsal `c15a44c6524ef331bbe6f5c93d2946a7fc83a9082a927c634aab558936c4e52b`; preservation `0e3fd0245594d25848e7ea73a32a397d26c8a5524662846969c9bc08adae2103`. Build-directory birth16:06:12.963089UTC; freeze preparation elapsed1572.100722seconds, about26m12s.
- Final read-only verification matches all687source files/no extras,146installed/external identities, five package versions and base smallhash/large-shard path-size metadata. Checkpoint payload hashed but never deserialized; large shards not rescanned. Print-only guard expansion835watched arguments/834resolvedpaths, sole m8.run,3600+10seconds. New output/review/guard/dispatch paths absent. Verification receipt `docs/reviews/2026-11-07-m4-protection-coverage-final-verification.json` SHA `11fd92c9f62fdd8c2173721dd54d282b7766f85758f70a98319a63f2e49c9b9d`.
- Reconciled upper envelope368generations/188416output IDs,1332external checks/actions including direct generic grades (within authorized1348),26postwrite NLL calls, two writes at most40steps/88training forwards. Economic preregistration `m8/economic-preregistration.json` SHA `a392067e5023fdb1e6954da6416bd58f43870a93bef61ce58650ef041fe11b67` fixes library-present comparison and robust standalone cost intervals; separate terminal adjudication is required. Shared work counts once physically; no same-batch rescue, lifetime adoption, XO or mission claim. Separate lead launch authorization remains required.

Am136 final physical-file-set correction, before launch: independent reviewer rejected the builder's initial “no extras” assertion because it filtered28unlisted local generated `.pyc` files; `-B` prevents writes but may still read cached bytecode. Original verification is preserved as `2026-11-07-m4-protection-coverage-precache-final-verification.json`. Builder removed exactly those28cache files and empty cache directories, recorded paths/hashes in `2026-11-07-m4-protection-coverage-cache-removal.json`, and changed no core/data/schema code. No tests or actor calls were rerun. Re-freeze timestamp produces final manifest `f8071111fd372b4933d6318e782250982ca7a6abee62cbc40558ebd205471918`; registration, schedule and data identities remain unchanged. Corrected verification `c6cf60b214fff2cf3ad2c219b6f89eedc16894e9ee8be17618942e97f954c619` checks the entire physical file set without cache filtering:687manifest entries/no extras/zero localbytecode before and after print-only expansion. Prior unchanged external/base/package checks are explicitly reused. All835watcharguments/834resolvedpaths and3600+10 sole-worker limits remain unchanged. Separate approved launch amendment still required.

Am136 independent composed closure: final corrected frozen inspection at16:36:27.929046UTC verified all687 physical source files with no extras/project bytecode,146 external identities, five package versions, seven small base hashes and four large-shard path/size identities. Independent receipt `docs/reviews/2026-11-07-m4-protection-coverage-independent-final-verification.json` SHA `e50ad34fddc7f2d259f2da7ccc9d757eca003ceaf91de2b777bbbb654521e236`; composed review `docs/reviews/2026-11-07-m4-protection-coverage-runtime.md` SHA `6f34155696aca2a4368fc6ba9ef90647173197ae7c3331f620e97ba977a61a60`. Both bind corrected manifest `f8071111fd372b4933d6318e782250982ca7a6abee62cbc40558ebd205471918`. Print-only expansion retained835watcharguments/834resolved identities and sole m8.run3600+10 limits; four new output/review/guard/dispatch paths were absent. The independent review records scoped build-readiness PASS; actual collection, admission, retention, benefits and economic comparison remain unmeasured. Separate lead launch authorization and immediate conflict checks remain pending. No actor run was launched or queued by this review.

Am136 final technical readiness: independent corrected physical/source/dependency/dispatch review PASS, receipt `e50ad34fddc7f2d259f2da7ccc9d757eca003ceaf91de2b777bbbb654521e236`; sealed runtime report `2026-11-07-m4-protection-coverage-runtime.md` SHA `6f34155696aca2a4368fc6ba9ef90647173197ae7c3331f620e97ba977a61a60`. Technical launch review is written with `approved:false`, all scoped readiness flags and final identities; a separate lead launch amendment and immediate identity/new-path/process checks remain required. No actor/model/historical-program execution or operational run occurred. Full mission and all prospective Am136 outcomes remain unmeasured.

### 2026-11-07 16:42:01 UTC — Am137 exact protection-coverage packet launched

- Immediate16:41:55UTC checks matched corrected687-file physical freeze without local bytecode,146 external/dependency identities, five package versions, checkpoint hash and small-base hashes/large-shard metadata. No exact conflicting worker/guard; GPU contained desktop clients only. All four new paths were absent before separate approval/dispatch creation.
- One run started16:42:01.319538UTC: supervisor3163600, sole m8.run worker/PGID3163607, session17600. Exact live argv/cwd/stat recorded in `docs/reviews/2026-11-07-m4-protection-coverage-launch-handles.json`. Guard3600+10,835watched arguments/834resolved identities. Output `V3/m4-protection-coverage-v1-r1`. No retry/reset/fallback.
- Approved external review SHA `63d033bd7c4404b4d48378223a20bc68ef2c227bb7ad23caeee5fd7a828fc5cf`; dispatch `0e9539f2887e37631fdbc8d7fef70ae82eec27ad2dc2bae1391ba46ee03fd268`; exact Am137 text `f81c3711e0214ec9259f182949fc76d75a5192a5793e7f3333b41b19aa16c591`. Unapproved review preserved. Frozen manifest remains `f8071111fd372b4933d6318e782250982ca7a6abee62cbc40558ebd205471918`.
- Collection, paired writes, retention, benefit and economic outcome remain unmeasured at launch. Execute Am136/137 unchanged, including complete finite-proposal protection despite individual gate failures. Separate terminal reconciliation and a fresh council follow actual completion; no checkpoint adoption or further run is authorized.

### 2026-11-07 — Am137 terminal rehearsal coverage shortfall; no write

- One authorized normal exit0, no signal/exception/deadline: guard151.252273806seconds, worker150.289143401. Status `rehearsal_coverage_shortfall`; terminal/accounting-final/source-integrity true. Result/phase SHA `6262edb136ba3900da510edcc2399c7666b75c63fc11c0b72210b07784690eaa`.
- Source acquisition stopped at8 successes after13 entered: q00,q01,q02,q03,q04,q06,q11,q12. q05/q09 failed committed validation without repair; q07/q08/q10 failed two proposals. q13–q15 unentered. Exact8 bodies retained in selected.json; contextual-ancestor provenance preserved.
- Generic rehearsal0/12 exact grades despite all responses fitting shape: rg00/02/08/09 differ only by trailing line spaces; rg01/03/04/05/06/07/10 have substantive errors; rg11 has identifier/format errors. No regrade. Native4/7: rn02/03/04/06; rn00/01/05 exceed256 target IDs at453/277/283 and receive no checks. Bash4/5: rb00/01/02/04; rb03 fails final unterminated plan-line copy. Bounded executable pools completed before the registered feasibility stop.
- Zero matched anchor set, preservation baseline, proposals, training/NLL/optimizer work, admissions, rejected proposals, rollback transactions or checkpoints. Historical afterguards/sentinels and all16×6benefit cells UNMEASURED. The saved predecessor payload is unchanged; this is not a failed protection-coverage comparison.
-42generations,52317input/5258output IDs;113checks including12direct grades,101sandboxes. Generation127.077311seconds; sourcechecks11.768201,rehearsalchecks0.359847,baseload5.068810,initialrestore1.248017,switch0.827155,weightintegrity1.845677,P0reset0.250129; guarded residual2.807127. Nested scopes not added. Recent physical844.494104+151.252274=995.746378seconds once; no standalone success-cost selection. Output2,462,285bytes,guard133,960bytes; peak model GPU16,063,665,664bytes.
- Independent1689-assertion raw reconciliation verifies42public-only prompts/keys, exact outputs/eligibility/commitment,834watched identities,687source files/no extra bytecode, all103ownedPIDs and worker group/session absent. Audit SHA `a4171c501adbc108f24763c8f34ab6c34d412df5bb008e24668f182aeaf0abd2`; terminal report `docs/reviews/2026-11-07-m4-protection-coverage-terminal.md` SHA `6385c9c064c592882e581c84b250273835bcc4e34748d1f95ab8f308e4972265`. No posthoc model/program diagnostic; no retry or next launch authorized. Fresh council next; earlier gates and full mission unchanged.

### 2026-11-07 — Am137 factual terminal correction: reserved execution status

- Independent static/saved-receipt reinspection confirms a retained-contract discrepancy missed by the original readiness/terminal audit: Am137-bound REGISTRATION termination_scope and Am107 ordinary status0–127 conflict with native execution's treatment of any reaped/exited nonzero as ordinary. q07's two status137 checks (PIDs3163846/3163879,5.012640524/5.012853025seconds) were classified `execution`;137 entered second-proposal feedback, and collection continued. Bash bank checking also lacks the status-range guard, but no successful anchor exhibited a reserved status.
- Hard5-second CPU limit, timing and algorithm strongly suggest contained exhaustion; exact signal cause is not proven. No observed escape or unreaped execution. Supervisor normal exit/accounting and process-closure facts remain unchanged; they do not establish actor execution admissibility.
- Original raw terminal `rehearsal_coverage_shortfall`, observedK8, costs and bank counts preserved. No unique counterfactual terminal/K is asserted because episode-level versus packet-level stopping scopes differ. All48 selected-source final checks and24 qualified-executable-anchor checks independently recount as rc0/exited/reaped. Their finite archive evidence is preserved, without treating later collection as a reconstructed compliant run.
- Original readiness PASS and1689-assertion terminal audit PASS are qualified as incomplete on status-contract fidelity. Original reports/receipt/hashes are unchanged. Separate addendum `docs/reviews/2026-11-07-m4-protection-coverage-terminal-addendum.md` SHA `6e128e0bb96e061de826b34ad327a9a80e0e027985553f517943234137f46d31` records the correction and handoff. No execution, source change, rerun or new authorization occurred.

### 2026-11-07 — Am138 archive/provenance and clean-target preparation, unlaunched

- Independent learning/data review completed1,122 assertions over byte-identical Am137 archive copies, original fixtures and public keys. Eight sources q00,q01,q02,q03,q04,q06,q11,q12 join their complete teacher histories and exact committed bodies; eight executable rehearsal responses retain raw prefix/sample IDs/EOS in alternating rn02,rb00,rn03,rb01,rn04,rb02,rn06,rb04 order. All48 final source and24 anchor checks report successful executed output/state, returncode0, exited reason and safe reaping; saved actual outputs/states match original expectations. No source program rerun occurred.
- All42 actual prompts/request keys independently reconstruct from public inputs, the fixed13historical cards and same-task actual failed development evidence only. Source teacher is original ancestor; rehearsal is P0. Calls contain18source+24rehearsal generations and no optimizer/NLL operation. Raw checkpoint payload hash matches registered P0 without deserialization. Original learner-state and live backend-only hashes have distinct scopes.
- Post-q07 status-policy divergence remains explicitly attached to q11/q12 and all rehearsal. Archive reuse is prospectively authorized by Am138; it does not repair Am137 or establish a compliant acquisition policy. Original failures, excluded generic/overlength responses, acquisition costs and addendum6e128e0bb96e061de826b34ad327a9a80e0e027985553f517943234137f46d31 remain unchanged.
- Original16preservation/16benefit contracts, public request schedule, historical guards/cards and source contracts are byte-identical. Raw calls/cells contain no preservation or benefit actor exposure. Tokenizer-only native-template construction produced exact clean source rows,934target positions includingEOS; target lengths99,103,124,129,127,90,166,96. Sampled executable anchor IDs retain1169positions; B totals1177with old anchors. NoTorch import/model/checkpoint deserialize/actor generation or generated-program execution.
- New `m9/archive-provenance.json` SHA `a341ed3b34afd08d8d9a8b19e7dab1169de93daff5afc26e547b72cfcd924657`; `m9/source_rows.json` SHA `c5aab46f48b42f2ba486f222b18bba3f0553da59c88622fdb2a1dea24c5b170c`. Report `docs/reviews/2026-11-07-m4-executable-protection-data-provenance.md`. Current source inspection routes CE and diagnostic reads through identical frozen token pairs and target-only mean loss; diagnostics have no improvement gate. Final builder/runtime identity binding and separate launch remain pending; all prospective outcomes remain unmeasured.

Am138 final tokenizer-only initial feasibility:48requests sized, comprising32benefit conditions with/without the exact8card library and16preservation requests. All fit4096with512output reserve; benefit maximum1773input IDs, preservation maximum243. New `m9/tokenizer-sizing.json` SHA `da1a0de1bedda5468613bdd971dfd6c864f4ae402f3ae6f20bfbc34b8917858d` binds original data/library rendering, frozen clean rows, provenance and tokenizer identities. Actual revision fit remains unmeasured/runtime-gated. NoTorch/model import, generation or source-program execution.


### 2026-11-07 — Am138 archive executable-protection packet built and frozen; unlaunched

- Isolated `/home/isaac/work/Experiments-m4-executable-protection-v1` adds m9 and preserves frozen m8. Build began at 16:58:02 UTC, completed at 17:05:10.722930 UTC in 428.722930 seconds, and froze at 17:05:10.799917 UTC. No actor, pretrained model, real checkpoint deserialization, historical-program execution, training or operational launch occurred. Requested Opus was unavailable; inherited-model use is disclosed.
- Eight exact archived q sources and eight alternating native/Bash responses were admitted prospectively. Independent provenance audit passed 1,122 assertions and joined 72 ordinary-zero successful final checks. Am137's q07 classification divergence and later chronology remain disclosed; its acquisition-policy verdict is not repaired. Original unentered preservation/benefit data and request schedule are byte-identical. The frozen eight source rows contain 934 scored positions including EOS. Source-row SHA `c5aab46f48b42f2ba486f222b18bba3f0553da59c88622fdb2a1dea24c5b170c`; provenance SHA `a341ed3b34afd08d8d9a8b19e7dab1169de93daff5afc26e547b72cfcd924657`.
- Two independently restored P0 proposals share eight once-only CE rows followed by KL. A's original four anchors use 12 steps/20 forwards; B's original four plus eight action anchors use 20/44. References freeze before CE; no sham steps. Source fitting adds at most 24 research NLL forwards: eight at P0 and eight after each finite proposal, including zero. Exact training token pairs are shared, with no admission threshold. Every finite nonzero proposal completes all unchanged preservation and sentinels; rejected diagnostics save once before exact rollback, while accepted states save/reload before benefit reads.
- Conservative termination was repaired in module evaluation, historical native guards, the fresh Bash bank and historical Bash runner. Reserved/negative/noninteger statuses, non-exited reasons, unreaped processes and invalid snapshots interrupt the packet. Ordinary nonzero statuses still receive snapshot validation. Independent 60-case mocked termination review passed, receipt SHA `28b3866c9d6012be66c59493bd53cbe892ec53f3c66344a583df0c150a9d0b3e`; no program executed. Ten focused CPU/synthetic tests passed in 2.101 seconds with CUDA hidden, covering both writer sizes, diagnostics, finitezero/nonfinite proposals, complete preservation, rollback, B-only admission, no acquisition and overflow.
- All 48 tokenizer-only initial benefit/preservation requests fit with 512 output reserve under 4,096 total tokens; maximum input lengths are 1,773 and 243 respectively. Sizing SHA `da1a0de1bedda5468613bdd971dfd6c864f4ae402f3ae6f20bfbc34b8917858d`. Actual revisions remain runtime gates. Envelope: 304 generations, 155,648 output IDs, 1,116 checks, 50 NLL forwards, 32 optimizer steps and 64 training forwards. One 3,600-second guard plus 10-second teardown; no reset/retry. Primary A_library versus B_library cost charges each standalone the full 151.252273806-second Am137 archive collection, plus earlier 202.444147–243.462390-second prerequisite sensitivity and mandatory current work. Shared physical work counts once; diagnostics/comparison reads/rejected storage are separately priced research.
- Final 714-file manifest SHA `ee8ba15c9fbd3ac078a8b9c48d1019615cffdc4205c26578a4659c4f923bffe4`; registration `f8e8c3cd19e617edfd9264dea884b9142a615c7de4b6cfb545231b65dc475de4`. Seven inherited files changed and 27 were added; all 687 original m8 hashes remain intact. Independent final inspection verifies the exact physical set with no extra files/bytecode, 153 external identities, versions/base metadata, 869 watch arguments resolving to 868 identities, sole m9.run, and four absent new operational paths. Final verification SHA `61a5e068709d1e37bc8958432f35e348e7e59855193fc46e6d5d49e140fee24a`; runtime report `1846c0dfb40ba5958df6109ab6c8ee5dd311c803972363b2083f995d62eaeb6d`; print-only command `4b19dde5953eb147df27f750b574c1b6502b715383ff4a43c6fe64dcad5d2180`; approved:false review `752478413ec9e906e9e29000c494131f74decce8d2460f92c467a8446140045b`.
- Build handoff: `docs/reviews/2026-11-07-m4-executable-protection-build.md`. Scoped technical readiness passes. Separate lead launch amendment and immediate identity/process/new-path checks remain required. No run was launched or queued by this build; no checkpoint adoption, operational-collector, XO or mission claim. The full five-bar conjunction, distinct second domain and small-scale ladder remain unachieved.

### 2026-11-07 — Experiment19 selected; real-suite data and protocol frozen, build only

- The user requested building the proposed commandable-memory/shared-durable-learner architecture as the next experiment, training it on a real task suite, and testing it. The lead selected new `experiments/19-commandable-lifetime/` and `scripts/v5/commandable_lifetime/`. Am138 remains frozen but unrun; it is not a negative result or an executed prerequisite. Original records are unchanged.
- Data author fetched the pinned official MBPP-sanitized source, 255,053 bytes, SHA `ca95deaa9a01ef0a6f439f88bcf0dd3db3563d22f22aad6cae04ebb9a8d8c8e9`. All427 vendored descriptions/assertions/imports matched upstream. Preparation parsed source/assertion ASTs but executed no source program, model, checkpoint or optimizer. Only32 TRAIN reference bodies were persisted; development/test reference bodies were not written. References require actual sandbox qualification before use.
- Deterministic data freeze selects32 training IDs from601–1000 in four ordered blocks of8,16 development IDs from511–600, and32 final-test IDs from11–510. All20 prior CS1-exposed IDs and detected duplicate clusters touching them are excluded; one selected representative per equal-entrypoint/normalized-description-similarity component occurs globally. Lexical deduplication does not establish semantic or pretraining novelty. Blocks are mixed-task chronology, not four new families.
- Public data contains descriptions, entrypoints, imports and one first assertion. Other assertions are private. Development first8 IDs597,591,555,557,582,573,594,558 are calibration/replay eligible; last8 IDs559,566,598,593,564,565,596,556 are admission-only and cannot enter optimization. Final32 test tasks remain evaluation-only. Manifest SHA `162678ea6a0087410e125e6803177a619e6c7284a361daa18eb80fb9eefd37ba` binds all8 data files, split/role IDs and source provenance. Registration README SHA `bc34b41ff19ff9669b95dcd3d7d051d620223ecc515bf6d74a25dcc3d753f0a4` records verified reference supervision and its scope.
- Registered comparison starts all arms from exact saved P0: frozen withheld, frozen plus training-memory, CE-only evolving, and protected joint newCE+executable-replayCE. Two epochs per block give16 new-row steps; extra replay data/work is disclosed. Candidate admission protects90% of both original and immediate-predecessor correct admission cases. Public-only repair allows at most2 proposals; a public pass commits before private grading, and private failure gives no repair. Per-generation cap700 and inclusive wall3600 seconds are fixed; final operation/source identities remain implementation-readiness work. NEW19 prospectively distinguishes positively certified owned actor-deadline exhaustion from ambiguous signal/status or harness interruption.
- No operational run was launched or queued by this data/protocol work. Training, admission, retention, final accuracy, costs and mission outcomes remain unmeasured. Independent composed implementation/runtime review and a lead-owned launch follow preparation; no new user permission is required by this entry.

Experiment19 pre-model budget clarification: the initial preparation entry and README incorrectly called700 a per-generation token cap. The frozen intended envelope is at most700 generation CALLS,512 output tokens per generation and4096 total sequence tokens; inclusive wall remains3600seconds. This correction changes no dataset, split, dev role, source target, model observation or outcome. Corrected README SHA `62213096d26fcea6b9ea367421124c8113af7f68736dae7c09db30b4ccaf27f8`; original preparation hash above remains historical. All8 data-file hashes still match manifest `162678ea6a0087410e125e6803177a619e6c7284a361daa18eb80fb9eefd37ba`.

### 2026-11-07 17:32:30 UTC — Experiment19 final readiness and one authorized launch

- Final real-suite implementation binds735 source/data files in execution freeze `faf805121c3384a28bf4c6cd17063d577f157e8510cee40658048cc74ae80302`. Independent readiness SHA `bc0670b1b53328622dd190d285ee2a7a2585501ae9e0687e69d9f88db771a0d9` passes the composed preparation review. Builder reports8 CPU tests passing in1.82seconds, including a complete synthetic four-block/five-policy orchestration, admission/replay-role isolation and saved-state identity checks. Independent32/32 TRAIN-reference sandbox qualification remains SHA `44d0883509532aa9d922ba163b73bb2cfa9b7b1b25fc633dc450f7f08d3eeaa3`,0.5471487579634413seconds; trusted synthetic boundary receipt remains `752e75ed22ff62fa8422dfd172c5806e468c257df572992d7e65d3c5ade96c66`. These preparation results are not model-learning outcomes.
- Before model execution the lead added a FIFTH final policy, the exact protected learner with memory, retaining the original four. Frozen-memory and protected-memory evaluations read the identical library of32 qualified TRAIN references plus eligible successful initial calibration trajectories only; capacity48 active records and top2 whole-record recall. Admission/test tasks cannot enter it. Protected withheld/memory-present results are paired heldout screens, not the mission MW threshold on criterion-learned families. Data manifest and all8 data files remain unchanged.
- The final fixed envelope is700 generation calls,512 output tokens/call,4096 total sequence tokens,1500 checks,128 optimizer steps and128 TRAIN-only source-fit research forwards. Source-fit NLL is measured before/after each block using the exact TRAIN targets and does not select updates or relax admission. The experiment uses four mixed-task blocks and supervised verified reference supply; no unseen-family, learned-controller or full-mission claim follows. Exact editable decoder dependencies import from immutable m9 through a verified fresh `PYTHONPATH`; no predecessor copy or mutation occurred.
- Under the user's explicit instruction to build, train and test, the lead approved one exact run at `2026-11-07T17:32:30.402686+00:00`. External approval SHA `6efac4e66f4caef646e564924d6f1109e8054d648b20dd417f8e98adbf3a0150` binds the freeze and readiness; the original unapproved freeze is unchanged. Sole worker started `2026-11-07T17:32:30.473655+00:00`: PID/PGID3179802, supervisor3179801, root unified session27411. Entry is `python -B -m commandable_lifetime.run`, cwd `/home/isaac/Source/Experiments`, output `/home/isaac/sleep-bank-runs/v3-20261103/commandable-lifetime-v1-r1` and sibling guard. One inclusive3600-second supervisor plus10-second teardown watches738 identities (735 frozen files plus freeze/readiness/approval). No retry or automatic adoption is authorized.
- Independent data/ledger observer found worker and supervisor live at `2026-11-07T17:33:30.389265+00:00` and matched the worker's exact argv/cwd to `process.json`, SHA `ba9f0d8fa59cce6563d7e2028595e3dc7604fcef57365280bee9fa231ebe5770`. Setup result at observation is nonterminal with0 generation/check/optimizer/source-fit counters. No preliminary model outcome was established by this observation. The data author changed only this main-ledger entry after launch; experiment code/data/README/dependencies remain untouched while live.

Experiment19 live-observation clarification: the saved `result.json` setup snapshot is flushed only at stage boundaries; its zero counters are not current-operation counters. The lead observed actual `initial_dev` generation and sandbox checks in `progress.jsonl` at17:32:52UTC. The append above describes the saved snapshot only; it does not assert that no model work had occurred by17:33:30UTC. Live preliminary progress is read from the event stream; terminal status requires worker/supervisor closure and the guard's final receipt.

### 2026-11-07 — Experiment19 original real-suite terminal; interface diagnostic separate and pending

- One authorized original run ended normally with supervisor returncode0, no signals/exception/deadline and source unchanged:704.112278172 guarded seconds,703.109765109 worker seconds. Raw root `/home/isaac/sleep-bank-runs/v3-20261103/commandable-lifetime-v1-r1`; result SHA `36511072784929977633a6cb13db80fc2b8033c08f1d3847089710d5d4d80a34`; guard terminal SHA `d62b438c7c247138a4a06b46a71b4d575234fba7c3aec6146ac12df221501165`. No retry or new GPU run occurred.
- All scheduled four-block/five-policy cells completed. The2,560 events recount344 task results,401 generation starts/401 completed ends,705 checks/680 executed sandboxes,128 optimizer steps and128 TRAIN-only source-fit research forwards. Generation totals87,131 input/20,581 output tokens; training tokens have separate scopes. Every executed sandbox reports exit0/exited/reaped; assertion failures remain failures. All735 frozen source/data hashes and738 watched identities match under independent review. All682 original owned PIDs (680 sandboxes plus worker/supervisor) are absent. Peak GPU bytes were not saved.
- Initial development14/16 consists7/8 calibration and7/8 admission. CE-only proposed/deployed development by block0–3 is14,12,11,13; all four finite diagnostic proposals are retained. Protected proposed development is14,14,14,15; blocks0/2 lose admission564 and are exactly rolled back, while blocks1/3 retain all7 original admission successes and are admitted. Protected deployed development is14,14,14,15. The90% rule rounds ceil(0.9×7) to7. All8 proposals executed16 optimizer steps, made finite nonzero deltas and lowered exact source-target mean NLL; source fitting is not a new-acquisition or transfer result. Actual training has128 new-target forwards plus64 replay forwards; summed writer enclosure23.857229373seconds is nested in physical run wall.
- Encountered-task probe trajectories are CE2/2,4/4,6/6,7/8 and protected2/2,4/4,4/6,7/8. These probes have no executable pretraining baseline and include rejected protected blocks, so they do not establish newly acquired competence or mission retention. Protected accepted weight updates cover blocks1/3 only. Final shared evidence memory has39 active/history records:32 qualified TRAIN references plus7 successful initial calibration trajectories. Both memory-present policies receive the same library; no admission/test record enters it.
- Original final32-task scores: frozen P030/32, frozen P0+memory28/32, CE-only26/32, protected29/32, exact protected+memory27/32. Protected versus CE has4 wins/1 loss/27 ties; protected versus frozen has0 wins/1 loss/31 ties. Frozen memory has0 wins/2 losses versus withheld; protected memory has1 win/3 losses versus withheld. All32 cells per policy are present, not partial. Warm test seconds per verified success are1.783,1.999,1.990,1.890,2.235 in that order; these exclude prerequisite work and are not standalone XO costs. Both memory policies recalled2records on all32 initial test requests, with no context omissions.
- Final saved/reloaded CE state is161,604,859bytes, weight SHA `53f767215fcc985839dd77399a800988eba46608bfdbe459addddee0594f1f50`; protected state161,605,659bytes, weight SHA `7c464f9aca7d277c1f1fe520610556ca276a98c19724f93d7aa33a63532e414e`. Eight proposal checkpoint artifacts, including rejected protected states, are retained diagnostically. No checkpoint is adopted. Original source/model architecture remains a shared rank16 adapter with rule-based memory/controller, not meta-training or a new neural memory block.
- Three fresh blind reports are `experiments/19-commandable-lifetime/reviews/{evidence,memory,systems}.md`; Opus unavailable/inherited use is disclosed. Their post-run interface audit identifies legitimate code blocked by the broad AST screen: sole protected frozen-relative test loss264 contains exit; admission596 uses sys.getsizeof. Original scores stand, and unexecuted algorithm correctness remains unmeasured. The lead selected a SEPARATE model-free common-interface saved-submission diagnostic; it is in preparation, not a repaired original score or new learning result.
- Canonical original report `experiments/19-commandable-lifetime/RESULTS.md`, SHA `e8bffb993366111400eb2924ed404e5fa291176198440ae3dcf5474e1d5ab340`. Interpretation remains pending that narrow diagnostic; full FT/RET/MW/OOD/XO, second domain, scaling and deployment remain unestablished. Frozen README/code/data/old reports were not modified.

### 2026-11-07 — Experiment19 separate common-interface diagnostic selected, unlaunched

- After the original completed run and three independent reviews, the lead selected one model-free replay of ALL344 last-submitted original task bodies:160 final-test cells,16 initial-development cells,128 proposed-development cells and40 encountered-task retention cells. The program bytes and each cell's original assertions remain unchanged; original public commitment/uncommitted-last-attempt and generation-cap status travel with each diagnostic record.
- The prospective interface change is restricted to exit/quit calls inside functions and sys.getsizeof. Actual SystemExit still fails under the sandbox runner; top-level exit and other sys introspection remain prohibited. The diagnostic addresses statically blocked test264, initial admission596, and the actual semantics of admission564 losses without generating or repairing code.
- Maximum344 all-assertion sandbox checks under one120-second deadline plus10-second teardown. No model, tokenizer, checkpoint, optimizer, new dataset, generation or target edits. An independent scientific/runtime check and separate lead-owned CPU launch remain pending. This is a diagnostic selection only; it cannot change original scores, original admission decisions or checkpoint status. Original RESULTS.md remains diagnostic-pending.

### 2026-11-07 17:54:35 UTC — Experiment19 separate interface replay authorized and launched

- After independent diagnostic readiness, the lead approved one bounded model-free common-interface replay at17:54:35.824376UTC. Approval SHA `baa8b53f9c465c8059043e4e2f49eb5fc28a360483ba417c71ec67f6080663d9` binds registration `917be5ddc2949f6f5876b163109892383548b35bec2fc44ba44145c3d3dcdd73`; promotion is prohibited. Worker/PGID3186739 and supervisor3186737 started17:54:35.848704UTC with empty CUDA visibility and one120-second supervisor plus10-second teardown. Output `V3/commandable-lifetime-v1-r1-interface-replay`. Original experiment source, data, README and result remain unchanged.

### 2026-11-07 — Experiment19 interface replay complete; original scores and lineage preserved

- Replay ended normally, returncode0/no signals/exception/deadline/source change:7.326122826 guarded seconds and7.215640627 worker seconds. Result SHA `f1491236ddc10b3e113cfc2c1e34c795e6d3a9d1c776abdf6916d24cbd61c823`; guard terminal SHA `058fb1607022eee962c716499a8560b8055431b666bcd568a98cb81add6e47c0`. Original raw result still hashes `36511072784929977633a6cb13db80fc2b8033c08f1d3847089710d5d4d80a34`.
- All344 unchanged last-submitted original bodies were checked against original full assertions:16 initial-development,128 proposed-development,40 encountered-retention,160 final-test. All344 alternate rows actually executed, each in a distinct ordinary exited/reaped sandbox. All346 diagnostic owned PIDs are absent under independent data/ledger recount. Zero model/tokenizer/checkpoint/optimizer/generation calls, new fixtures or repairs occurred. Original commitment/uncommitted-last-attempt and generation-cap metadata remain attached.
- Exactly10 failure→pass changes and0 pass→failure:7 development596 records and3 final264 records. Narrow allowances are function-local exit/quit and sys.getsizeof; actual SystemExit remains failure, with other original interface guards retained. Both admission564 failures that caused protected block0/2 rollbacks remain failures. No original outcome or gate is changed.
- Original versus alternate fixed-submission final scores, each/32: frozen P030→30, frozen-memory28→28, CE-only26→27, protected29→30, protected-memory27→28. Initial development14→15/16 under alternate; saved protected block1/3 proposals remain14/16 and15/16. A new interface could change baseline admission requirements and the counterfactual accepted lineage; this diagnostic does not reconstruct such a run. Original two admissions/two rollbacks and saved checkpoints stand. Protected ties frozen on these alternate executable fixtures without a new generalization gain; memory remains two tasks below withheld for each corresponding model.
- Independent diagnostic reviewer completed PASS in `experiments/19-commandable-lifetime/reviews/interface-diagnostic.md`. A separate diagnostic section was appended to `experiments/19-commandable-lifetime/RESULTS.md`; final SHA `5af9902e090fd9f825783aea30a797fccf37736340bf52fd6d703a3328129a3b`. Original report content/scores remain preserved. Diagnostic status is complete at this narrow scope. No checkpoint adoption, mission conjunction, second-domain qualification, scaling or subsequent GPU run follows.

Experiment19 final factual telemetry/admission qualification: the earlier statement that peak GPU bytes were not saved is too broad. The final result/guard lack a direct whole-run GPU peak field, but all401 generation-end events save torch.cuda.max_memory_allocated. Their maximum, also the last call at elapsed702.829138321seconds, is19,284,136,448bytes. NEW19 load_backend resets the tracked peak once before model loading; the generation meter reads cumulative high-water without per-call reset. This is observed CUDA-tracked allocated-memory high-water through the last sampled generation, not total device/reserved memory or an independently saved final whole-run peak. Raw/sealed records remain unchanged.

Experiment19 alternate-interface admission qualification: recovering596 expands the initial admission-correct baseline7→8, so90% rounds up to8/8. Both originally admitted protected block1/block3 saved596 programs fail with NameError (sys undefined) under that alternate interface. Those saved proposals would fail that baseline guard; the diagnostic30/32 is therefore fixed saved-submission fixture performance, not a corrected end-to-end accepted learner. Original two-admit/two-rollback decisions and original raw scores remain unchanged. RESULTS.md now makes both qualifications explicit; final report SHA `e260039a5949e47b9c1caaa3f60ce28b85d19fbe0d26160e279467f95c734bd8`. No model, program, tokenizer, checkpoint or optimization was rerun for these factual corrections.

Experiment19 report-navigation correction: RESULTS.md now leads with both the original run and separate CPU diagnostic COMPLETE and links to the completed addendum. The original-run interpretation points to that completed diagnostic rather than a stale pending status. Original scores, raw/sealed records and frozen README/code/data remain unchanged. Current RESULTS.md SHA `6048295c6c90c089df36ce733d0e46956d240080bd3ec68780d0de2685b8c82d`.


### 2026-11-07 — NEW19 further task596 attribution qualification; NEW20 data preparation

- Fresh causal inspection finds OLD19 task596 test_imports empty while assertion RHS uses sys.getsizeof; original evaluator inherits candidate exports for its assertion scope. Protected block1 candidate code itself uses undefined sys. Protected block3 instead returns tup.__sizeof__() and has no sys reference, so its saved NameError arises on the fixture RHS. Previous blanket attribution to both candidates losing a sys import was too broad. A trusted constant-only systemPython3.14.8 check observes getsizeof96 versus __sizeof__80 for the first shown tuple; no saved candidate, model or checkpoint was executed for this qualification. Original scores/admissions/raws/sealed reports remain unchanged. RESULTS.md receives this separate attribution addendum.
- NEW20 preparation pins official evalplus/mbppplus revision b2d74c91837c3f2a20c1299ae98133cbe7cfa077; parquet SHA dc20030b3788fccf617444edcb34138ef13d7e4fafd17bfcb8c1279dbb12399b,1129135bytes,378rows. The official test field is a full executable trusted module, not check(candidate); data preparation corrected an initial static-format assumption before any program/model run. All378 rows parse with identifiable entrypoints and literal entrypoint calls in their full modules.
- Outcome-independent hash ordering after prior100-ID exposure exclusion and lexical duplicate-component filtering leaves256 representatives:32 fixed final,128 discovery,96 reserve. Public actor descriptions/first assertions/imports are separate from private references/full modules. Static public-namespace free-name audit resolves all378 first assertions independently. Manifest7c979e4e27595002502728ce7c1e354b4701e7a8ce84ac22da388843e48906c1 records prequalification pools. Qualified actor pools remain pending canonical safe reference qualification and deterministic preactor replacement. No actor/model/optimizer call occurred in this data preparation.
- The independent NEW20 reviewer observed official reference596's full test platform mismatch96 versus stored88 under systemPython3.14.8. Its reference is not repaired; platform-incompatible cases are recorded and excluded prospectively where relevant. Canonical all378 public/full qualification is pending reviewed boundary clearance. NEW20 registration is experiments/20-qualified-acquisition/README.md.


### 2026-11-07 — NEW20 canonical official-reference qualification and qualified actor pools

- One reviewed CPU-only canonical qualifier checked all378 pinned official reference programs against both public and full fixtures:756 actual sandbox executions, no actor/model/optimizer calls, normal process return0,62.522191388seconds. Full tests execute their unmodified trusted module in an independent fixture namespace with only the candidate entrypoint bound. Public assertion dependencies are separately declared. Boundary review includes owned wall/output quotas and invalid-state rejection.
-374 references qualify. Failed IDs are255 (full candidate MemoryError under the fixed venue),590 (full precision assertion),596 (full platform sizeof96 versus stored88),599 (certified full-program wall budget). Original references, expected values and tests were not repaired. The independent reviewer recounts756 distinct safely reaped PIDs all absent and unchanged qualifier/evaluator/parser/sandbox hashes. Reference-qualification SHA1edb8e0732d256e03135e0a787cd385109921ae6807d3320037c73794cd20413.
-Qualified actor manifest SHA41d2a22cba01d66ce108ff80c3936901f5774e4a82956cbc00ddc12ab6eee68d binds original manifest7c979e4e27595002502728ce7c1e354b4701e7a8ce84ac22da388843e48906c1, qualification, data, source provenance, README and program config. Fixed final32 and discovery128 identities are unchanged; valid reserve decreases96→94 because255/599 were reserve-only. No role replacement occurred. All256 initial representatives had been selected without actor outcomes; the qualified254 representatives remain disjoint from prior100 exposed IDs and across roles.
-StageA lead configuration before actors is at most3000 generation calls under7200+10seconds,1024 output tokens,4096 sequence tokens, at most2 public-feedback proposals. Selection and confirmation each use3 distinct seeds. Primary hard tasks require0/3 success in each lane plus at least2/3 completed FULL private executions per lane from uncapped publicly committed programs. Known tasks require3/3 in both lanes. Target16 hard+32 known, reserve extension in fixed order until target or exhaustion, fallback largest multiple4>=8 only after exhaustion; known remains16 replay+16 admission. Final task membership is never filtered by actor outcomes.
-StageB fixed64 new-target steps per block for all four replay×admission arms; dose16 is diagnostic only. Newly registered stage-b-preregistration.json additionally protects previously ACTUALLY criterion-learned tasks observed after committed states, with first-acquisition and immediate-predecessor correct-case retention and no ratchet. Merely trained/rejected tasks cannot enter retention denominators. This future-training registration changes no StageA data or source file. No actor launch is claimed by qualification or registration.


### 2026-11-07 18:28:32 UTC — NEW20 Stage A final readiness and authorized baseline screen

- The reviewed independent-namespace public/full MBPP+ grader and screen received StageA readiness PASS. Screen freeze SHA35f1990d6b799c185ae3baf267e2ea80f6f9ac230f56641e31624d74d287e429 and independent readiness b56db3d651e58f56f30d4da0938d1f7cb7fec6ef158b35b25d99ba34010ac3e4 bind the qualified actor data and source identities. Four of378 reference-program failures remain excluded without source/test repair; fixed final32 and initial discovery128 were not changed by qualification. The two actor pools do not depend on model outcomes.
- Under the user's instruction to improve the architecture with realistic local compute, the lead approved one exact StageA screen at2026-11-07T18:28:32.449608+00:00. Approval SHAe5722bab116dab5ddbfeda3801bd55418cfb14081153afbfd7f4980a74d4f7d9 binds freeze/readiness. WorkerPID/PGID3197617, supervisor3197614, started18:28:32.5219214UTC. Root unified session89967. Entrypoint python-B-m acquisition_lifetime.screen, cwd/home/isaac/Source/Experiments, output /home/isaac/sleep-bank-runs/v3-20261103/qualified-acquisition-screen-v1-r1 and siblingguard. The supervisor bounds7200seconds+10teardown, with3000generationcalls/1024outputtokens and4096sequence tokens as registered. There is no training or checkpoint adoption in this screen.
- The data author independently observed worker and supervisor alive at18:29:28.070025UTC, matched actual worker argv/cwd with process.json, and observed162 saved progress events ending in an active baseline generation. Live progress does not establish a terminal or selected cohort. No boundREADME/config/data/qualified manifest or screen source was edited after launch. Main ledger receives only this factual launch entry. Frozen final tests remain unevaluated by actors; later selected acquisition/replay/guard IDs must follow the screened/confirmed rule before StageB training.


### 2026-11-07 — NEW20 pre-optimization dose16 diagnostic snapshot clarification

- While StageA baseline screening remains active, the lead approved up to16 dose16 weight snapshots (four arms ×four blocks) for future recoverable diagnostics. Each snapshot serializes read-only CPU clones after16 NEW-target steps; the SAME optimizer then continues for48 more steps to the fixed64-step proposal. Serialization does not change live parameter identity or optimizer state.
- The snapshots add no GPU evaluation, model-generation request, deployment selection, automatic resume or hyperparameter sweep. Unadmitted dose16 states cannot act in this program. Estimated storage is roughly155MiB each/about2.5GiB total; actual stored bytes require terminal accounting. StageA source/data/README/config and screening outcomes are unchanged. The clarification is in the separate, unbound stage-b-preregistration.json, SHA cb2e2a17a9963d36cada5f0081174d2e4b45f379d7050581848d2bc9fb81d22c. StageB selected data and execution freeze remain pending the actual StageA terminal.

### 2026-11-07 18:52–18:59 UTC — Experiment20 screen terminal and pretraining source-quality hold

- StageA ended normally with returncode0 after1436.278891 guarded seconds and1435.254989 worker seconds. Result SHA `75c25fa47379ab8c92fd7e321f2fa4902d24bbf9e4641d007c48574cdb8652a9`; raw root `/home/isaac/sleep-bank-runs/v3-20261103/qualified-acquisition-screen-v1-r1`. There were818 completed generations,124170 input/41640 output tokens,1482 checks and1481 sandboxes:1470 ordinary exits and11 positively owned wall-budget exhaustions. Independent fresh systems review reports all1483 owned PIDs absent. Starting/final P0 weight SHA `2851a2da790f0c2f127698d11e79db8625d04cfb75f082cedb2cdae9b469eaca` matches; model updates0.
-193 discovery/reserve tasks were screened. Preserved selected roles comprise16 hard,16 replay,16 admission and32 final tasks, mutually disjoint. Each hard task is0/6 in selection/confirmation.93/96 hard cells completed full private grading (68 assertion failures,25 candidate execution failures);3 never entered it. Every selected task meets>=2 completed full executions in each3-seed lane. All32 fixed final tasks remain unentered. These observations describe the pinned venue and do not establish genuine semantic deficiency in the presence of faulty labels.
- Before StageB launch the lead requested a targeted published-correction audit for selected102/459. Official EvalPlus repository commit `26d6d00bb1fd0fa37f39c99d5290da67891d1c5e`, `tools/mbpp/fix_v020.py` SHA `3d7579aeeff827c6cafe12a589d3abaf52be68ca8d9b0cc240d8ca013a47f93d`, corrects these ground truths. Pinned HF102 retains older capitalizing/underscore semantics and112/113 stored expected labels differ from the corrected lower-camel rule, including its shown example. Pinned HF459 uses `c.islower()` instead of corrected `not c.isupper()` and78/106 expected labels differ because punctuation/digits were removed. Trusted fixture AST literals were compared using handwritten string operations; no candidate/reference execution, model call or regrade occurred. Durable audit SHA `4f3b24d247ff4d3a8c9fd3a3331edf47ddda7703b8ee5142e1e26659cdd137d4`.
- The data author notified the lead to hold StageB before optimization. Original StageA data/source/result/roles remain unchanged; no replacement or corrected target was adopted. Reference fixture success proves pinned self-consistency only. A lead replan is pending. New20 `RESULTS.md` records StageA as complete and StageB untrained. The separate unbound StageB preregistration clarifies that already planned LIVE16-step source/acquisition diagnostics remain scheduled; saving CPU-cloned snapshots adds zero EXTRA GPU evaluations and does not authorize checkpoint reload/selection. Training remains16+48=64 total NEW-target steps with one continuous optimizer.

Experiment20 source-quality saved-outcome clarification: all6 task459 raw errors show `out: hi%^%!s&a(m)est%i*ng, exp: hisamesting`, matching corrected output on that failing input; all6 task102 errors show `out: PythonProgram, exp: ___PythonProgram`. These are literal saved messages, not new executions/regrades. Supplementary receipt `source-correction-raw-evidence.json` binds original result SHA. The initial internal-consistency qualification cannot attribute these cases to semantic model deficiency.

### 2026-11-07 — Experiment20 published-source quarantine and bounded refill registration

- The lead quarantined published-error IDs102,459,559 before optimization;559 was already excluded by prior exposure. No original label, source, manifest, sampled program, grade or role file was repaired.14 original hard tasks remain eligible under the pinned protocol; the original16 are not all treated as genuine semantic deficiencies.32 known-task roles and32 fixed final identities are unchanged.
- A separate preregistration permits only29 previously unentered reserve tasks in their original order, the same3 selection and3 confirmation seeds and uncapped-public/full-execution hard rule. It stops at2 additional hard tasks, restoring16 total. If reserve exhausts with14or15 clean hard, first12 clean hard in preserved order form four blocks of3. Envelope400 generations,1000 checks,1800 inclusive seconds+10 teardown,1024 output tokens,4096 total sequence,2 public-feedback proposals. No optimizer updates or final queries occur. Parent work/counters remain separate; new compatible role/result output binds both parent and errata identities.
- NEW unbound data files `data/source-errata-overlay.json` and `data/refill-preregistration.json` record this amendment before refill actors. StageB remains held until corrected roles and independent readiness are available. Its16/64-step protocol is unchanged.

### 2026-11-07 19:04:21 UTC — Experiment20 separate source-errata refill authorized launch

- The lead approved one bounded refill at `2026-11-07T19:04:21.168051+00:00`, binding refill freeze `b3b1050aa3c5d55db6f1e6bf81cd70c0f7f0460b8a9ab081577306f7d75ae53f`, independent readiness `e5f463c089dd7b8e5214d57d3007c824bd950614903f35efc11d3c963e0df77e` and approval `cc99749d66af28b0932765cc41b3a8a8ce352130787bb63f09210e6d73970546`. The inclusive1800-second trusted guard plus10-second teardown watches748 identities. Exact launch command is `python -B -m acquisition_lifetime.screen_refill` with preregistered data/refill-preregistration.json. Output root `/home/isaac/sleep-bank-runs/v3-20261103/qualified-acquisition-refill-v1-r1` and sibling guard/review are separate from original StageA.
- Recorded workerPID/PGID3210349 and supervisor3210346 were both present at independent data-observer time `2026-11-07T19:05:21.879812+00:00`; worker process launch record binds exact argv and repository cwd. Parent unified session7444 owns supervision. This is a launch/liveness observation, not terminal status or a new-hard-task result.
- The refill uses only29 unentered reserves to seek2 replacements for quarantined102/459. Published-error559 remains globally quarantined and had already been exposure-excluded.14 eligible parent hard tasks,32 known-task roles and32 fixed-final identities are reused without original-program regrading or oracle repair. StageB remains held until refill terminal, corrected role freeze and fresh review. Its separate unbound registration records this lineage; source/data/README/refill-bound identities were not edited.

### 2026-11-07 — Experiment20 first refill terminal; independent semantic audit blocks training

- First refill completed normally with101 completed generations,181 checks/sandboxes,15558 input/6152 output tokens and219.890884303 worker seconds (220.946 guarded seconds in fresh review). Result SHA `efff74d984fec21edd26cb60f9d30d0c36d56e3752e66df8299073c404e0b203`; final remainsUNENTERED and modelupdates0. It entered27 of29 remaining reserves and nominally selected620/300;91/731 remain unentered. Original StageA/refill artifacts and costs remain intact.
- Fresh council reviews independently blocked training on620/300. For300 the integer-count identity is C(2n,n), finite601digits atn1000; legacy reference usesfloatdivision, storesinf and NumPy checker raises conversionOverflowError on exact solutions. Four saved checker exceptions and two owned recursive deadlines are distinct outcomes. For620 fixture `[9,3,12,7,16,3,11,8,4,13,13]` expects4 although exhaustive all2048 position-subsets gives pairwise-divisible maximum3; reference path9→3→12→3 permits incompatible9/12. These are independent semantic-validity findings, distinct from published source errata102/459/559.
- The lead globally quarantined102/459/559/300/620 and authorized preparation of a separate final two-reserve refill,40generation/120check/600second+10teardown. NEW unbound `data/refill2-preregistration.json` and `data/source-errata-overlay2.json` preserve14 operationally eligible parent IDs and both known/final panels, but explicitly hold StageB pending targeted semantic review. No second-refill actor or training outcome is established by this preparation.
- Targeted readonly review of all14 retained target descriptions, reference text, trusted fixture literals and representative saved failures found further issues.735 one-bitTrue expects3, despite no middlebit to toggle;639 uppercase-start namesAbCdE/IJKLMnOp/TUVW total17 but expected0 adds an unstated remainder-lowercase filter. Other targets have unspecified or outside-description behavior:267floatinputs despite integerprompt;278missingnestedtuple returnslastindex;113emptyNone;771emptybalancedFalse;427malformeddatepartialregex;410ignoresfloatminimum;119XORreturnsanabsentvalue when uniqueelement premise absent;398nestedheterogeneousinputs beyondnumbers;109rotationdirection unspecified. These are separated into clear defects versus domain/contract ambiguities in `targeted-semantic-audit.json` SHA `2a141ef860bcc752cc06b6fbb360fd01e393550c8c84c3ffee4a1a43b4c86097`.589/244/7 had no clear semantic defect in this targeted review; that is not a universal correctness proof. No candidate/reference source was executed or regraded, no expectedoutput was repaired and no role was silently dropped. StageB remains untrained pending lead adjudication.

Experiment20 proof-enumeration bookkeeping clarification:620 brute force enumerated2047 nonempty position-subsets; empty has cardinality0 and cannot exceed maximum3. Revised targeted audit SHA `33ba9f52a1b06db531f58e6ea7ea4fe9307c86191503e8f5e83a608492669edd` corrects the wording only, with unchanged fixture, mathematical verdict, cases and no actor work. Refill2 remains unsealed pending lead adjudication.

### 2026-11-07 — Experiment20 separate three-task mechanics probe registered; second refill stopped unrun

- After the targeted14 semantic audit, the lead stopped unlaunched refill2: no freeze, readiness approval or actors. The14 cannot be called clean, and the planned16-target/four-block B program remains unexecuted. Its original preregistration and A/R1 artifacts remain unchanged.
- A separately named small probe registers only targets589/244/7, in that fixedorder, three cohorts of1. Each retains original parent0/3 selection plus0/3 confirmation evidence under the6 registered seedkeys. This is a purposive three-task benchmark-contract mechanics sample, not population learning, broad FT/generalization, novel-pretrainingexposure or perfect-architecture evidence.16 initialreplay and16admission IDs remain original; fixed32final IDs remain original and unentered before the probe.
- Before optimization a separate trusted-fixture-literal audit independently computed isqrt interval squarelists, strict nextsquare, and character-run wordsegments without executing reference/candidate programs:589106/106,244112/112,7105/105 stored expectations agree. Receipt `probe-target-qualification.json` SHA `bc43b1f96a7206002c06c4217136141d8163137dc558875c9b67b5cd7bc448a2`. This finite fixture audit is not a universal correctness proof; old known/final panels retain benchmark-convention limitations.
- Four writers compare CE/replay × admissionon/off from the sameP0; eachcohort has64TOTAL newtarget steps,16+48 with SAMEoptimizer. Source/acquisition initial,immediateprewrite,live16,live64 use three pairedmeasurementseeds. Gate protects original/predecessorcorrect oldcases and actuallycommitted criterionlearned cases, without ratchet. Extra replaywork remains explicitlypriced. At most768optimizersteps and12 diagnosticdose16 CPU-cloned snapshots; saved16states cannot select or act.
- Final comparison is only secondary benchmarkcompatibility: fixed32tasks × onefixedmeasurementseed2003001 × frozenP0/fourwriters; no retrieval, nominee, checkpoint/hyperparameterselection or automaticreplicas. Envelope4000generations,10000checks,5400inclusive seconds+10teardown,1024output/4096sequence. Separate `probe-preregistration.json` SHA `f8f14d60a3a10aa86a3cfe3ed98fa16fc6d3fb2128c7b75d4ad10a9435a28242` and `data/probe-roles.json` SHA `8e1d3e1538009a2cdebe03121411fed1165cf5b98a8d4053616c2ed5c766de78` await independent composedreadiness/leadlaunch. No training outcome is established by registration.

## Full-program review, 2026-11-09

### 2026-11-09 — Full-program architecture review (no GPU work): record re-audited, bar premises corrected, split-consolidation proposal

- **What ran.** The review carried out `docs/review-map/REVIEW-PROMPT.md`. It used CPU only: no
  GPU job, launch or push, and no checkout of another commit. Raw files were read from scratch
  copies. The steps:
  - Step 0: the goal file.
  - Step 1: nine history miners (Opus) over 2026-07 to 2026-11-07.
  - Step 2: the lead's own read of 2026-11-02 to 11-07.
  - Step 3: a reconciler (731 rows: 524 experiment and run rows, 207 formal rows) and two
    blind auditors (Opus). Auditor A: 23 correct, 2 minor, 0 wrong. Auditor B: 24 correct,
    3 minor, 3 wrong, all corrected.
  - Step 4: two blind council rounds (Fable): six architecture advisors, then four attack
    advisors on the strongest proposals and the lead's draft. The round-2 referee rejected the
    lead's draft as written. A round-3 referee (Fable) reviewed the resubmission: "accept with
    minor changes". Its nine edits were applied (`PROPOSAL.md` section 10).
  - A literature check (Opus) on each planned experiment.

  All output is in `docs/architecture-review-2026-11-09/`.
- **Outputs.**
  - `00-goal.md`
  - `miners/M1`–`M9` (`.md`, `.tsv`, `-coverage.tsv`, `-experiments.tsv`)
  - `last-week.md` and its helpers
  - `RESULTS-MASTER.md` / `.tsv`
  - `audit-A.md`, `audit-B.md`
  - `SCORECARD.md`
  - `04a-fundamentals.md`
  - `council/` (two briefs, six R1 files, `LEAD-DRAFT.md`, four R2 files)
  - `literature-check.md`
  - `PROPOSAL.md`
  - this entry
- **Recounts made in the review** (raw files under `V3/`, scratch copies; results only):
  - `LW-26` reproduces (held-out 0/960). The same four families are held out in all three
    worlds.
  - In the gated lifetime the adapter alone on families with ≥ 8 wins read .900 at block 7 and
    .344 at block 15. ".361 at most" counted four families never in the stream.
  - The card arm by episode 400: retrieval stage 187.6 s, deliberation 3,914.1 s, of 4,101.7 s
    serving wall.
  - Write wall-clock = about 64 s fixed + .12 to .36 s per row, so a module costs 84 to 105 s.
  - Like-for-like module read gain .07 to .10 s per recurrence. All V3 receipts were taken with
    prefix caching off (`scripts/v3/env.sh` L5).
  - Fixed-rendering text system on 7201's learned families: 63/64. Adapter alone: 56/64.
  - On never-trained families, `schema` use falls from 47/48 episodes (base) to 5/48 after any
    dose-8 habit write; the first command is `sql` in 47–48/48 against 18/48.
  - The `LW-48` monitor fired on 2 of the 8 families the change hit.
- **Corrections to the record found by the review.**
  - The registered rendering correction was missing from several last-week rows. The `LW-40` /
    `LW-47` cost result is an upper bound against a handicapped rival; its sign is not
    established.
  - The held-out .000 reads are a zero-sample floor (no examples, no documents, verbs in no
    trained row), not a failed FT test. Unseen-family FT is untested at LM scale.
  - Every lifetime used the arena's family and regime labels (`scripts/v3/run_lz.py` L107,
    L277–337).
  - At 6bac2bb0 the lifetime driver still renders retrieved episodes as `> cmd` (L87); the fix
    is only in `scripts/v4/run_mech.py`.
  - The analyzer prices generated tokens only. The average ".145 s per row-pass" hides a 64 s
    fixed cost per write.
  - Relearning savings were measured twice (`E2-006`, `E4-027`), and neither licenses a claim.
  - The trainer's anchor logs per-token reverse KL over at most 64 tokens, not the
    sequence-level forward KL that the retention theorem bounds (miner M9).
  - The SB3 weights-against-context crossover is about 22,000 attempts
    (`docs/registries/sb4-literature/SYNTHESIS.md` L32), not "about 2,000 solved items".
  - `E2-044`: the Track N positive control was supplied by Track O (0f7c70d4).
- **Bars.** On the PI's instruction (2026-11-09), five premises in `MISSION.md` were corrected,
  with no threshold changed:
  - XO: lifetime cost against the consolidation-off system on a pre-registered stream and price
    list; 50 recurrences reported; pooling over the lifetime named as the one easing.
  - MW: every criterion family; the denominator is a registered best text system on paired
    instances; pooled ratio plus 80% of families each at the threshold.
  - OOD: actions and changed family-epochs; a detection window at twice the Lorden floor; habit
    weights closed on never-seen families, and a shared adapter opens there only above an
    exploration floor.
  - FT: never-trained families gated against the consolidation-off system; the slope over
    accumulated families is kept; half the gain must survive withholding earlier episodes.
  - RET: read on the weights alone; refresh includes rebuilds; savings triggered by any loss of
    criterion.

  New reading rules, target reads and a headroom clause in the scaling gate were added.
  Rewordings that would have lowered a bar were withdrawn. Earlier results keep their
  adjudication; the 2026-11-01 bars are preserved in MISSION's bar history. `README.md`,
  `PLAYBOOK.md`, `AGENTS.md`, `CLAUDE.md` and `docs/registries/human-reference-bars.md` were
  updated to match.
- **Proposal (`PROPOSAL.md`).** Split consolidation:
  - frozen ancestor; exact ledger with a label-free index; the text system serving by default;
  - one sealed habit module per inferred mode and epoch, written for every mode at criterion
    (MW floor, cost reported) and never retrained;
  - one shared investigation adapter, trained on first-contact episodes or by verifier reward,
    the only weights open on new input, admitted only if exploration does not fall below the
    ancestor's;
  - per-mode change tests on the serving controller.

  Predictions: MW and RET reachable; FT through weights untested (the crux); XO expected to be
  missed on world 7201 with gradient writes, because forward transfer is the only route to a
  cost win.

  Program in run order, nothing registered or launched:
  - E0: CPU instruments and replays;
  - E1: price and headroom scan, about 2 GPU-h;
  - E2: habit modules on four worlds, 4–6;
  - E4: incumbent lifetimes, 4–6 (kill labelled "XO on this arena");
  - E3: forward-transfer carrier, 10–14 (the unpublished core);
  - E5: change handling, 6–10;
  - E6: conjunction lifetimes, 50–60, only if E1–E5 pass;
  - E7: second domain and a 1.7B point, 15–30;
  - the one-pass writer is deferred.
- **Open for the PI.** Whether durable weights stay required where they cannot pay (option A,
  now in force, against relaxing XO or making weights optional). Whether a latent fast store
  counts as the system's own memory for MW. The process rule in `AGENTS.md` (replan at
  registered kill points). The development charge for a meta-trained writer. The verifier's
  cost. The second domain. Whether to build an arena with headroom.

## v7 program, 2026-11-09 (construction and outcomes only)

### E0 — instruments and replays (exp 21, CPU)
- Built: `scripts/v7/common/` (render, meter, criterion, components, modes, cusum, stream,
  explore; 54 tests pass) and `scripts/v7/e0/`. Registrations: `experiments/21-e0-instruments/
  registered/` (components, strata and three folds, criterion, prices, modes τ = .60, cusum
  α = 1/400, ARL0 400, ratio .7, index ranges, 12 stream files `stream-{e4,e6}-w{7201,7101,
  7102}-o{0,1}.json`, design v2, 600 episodes).
- Outcomes: supervisor replay on V3 lifetimes, families at criterion at N_min 8 / 16: lzlong card
  5 / 3, gated 9 / 8, fluid 5 / 3; rent-or-buy buys 0 modules; mission-floor write bill at N_min 8,
  batched: card 292.0 s, gated 617.6 s, fluid 356.7 s. Modes: ARI 1.0 on 7101–7103 and
  7311–7313, .181 on Desk 8101. CUSUM at p0 .85: threshold 92, ARL0 414.6, mean delay 5.65
  (fall to .20) and 17.71 (fall to .60). Replay: 3 of 14 changed family-epochs detected (of 6
  monitored); 2 false alarms in 371 own episodes. F14 recount reproduces (schema 47 → 5/48).
  Stream kill fired for all five designs (v2 worst lifetime 4.90, mean 6.35 expected families at
  N_min 16); v2 registered as fallback (post hoc, labelled).
- Council round 1 found: CUSUM refresh restores S in the old scale (`cusum.py` L202–208);
  corrected, replay detections 2 of 6 and 0 false alarms (measurement auditor). Prefix-
  preserving 900-episode extension: worst 9.20 (E4), 7.66 (E6) (measurement auditor).

### E1 — static price and headroom scan (exp 22, about 1.25 GPU-h)
- Construction: fixed-rendering text system k = 1, 2, 4, caching on / off, concurrency 1 / 25;
  adapter alone (7201 `V3/deep/c`; other arenas V3 hybrid adapters); mixed batch of 14
  adapters; two cold writes; deliberation scan 6 families × 4 attempts per arena, think cap
  2,048. 16 instances per family per fast arm. Raw: `~/sleep-bank-runs/v7-20261109/e1/`.
- Outcomes (text minus module, s per verified success, caching on, k = 4; family bootstrap):
  7201 −.447 [−.868, −.111]; 7101 −.193 [−.370, −.074]; 7102 −.215 [−.486, −.063]; 7103 −.215
  [−.665, +.172]; 8101 −.034 [−.099, +.051]. Fast-stage miss, text / module: 7201 .313 / .552;
  7101 .017 / .219; 7102 .000 / .264; 7103 .392 / .503; 8101 .568 / .563. Weights-as-cache kill
  fired on 7102 only. Qualification as registered: 7201 and 7103 qualified; 7101, 7102 not
  (headroom); 8101 not (reachability .432). Cold writes: 94.1 s (65 rows, 98 steps), 108.7 s
  (98 rows, 147 steps). Think turns cut at 2,048: 27–46% on Ops.
- Council round 1 found: 109 of 113 text failures on 7103 contain replies with a verb in place of
  the wrapper (`<tag …`, 398; `<latch …`, 21); 83 of 90 text misses on 7201 are on the six
  families with no pool episode (miss .036 on the other 12); the first-contact term of the
  qualification rule is censored at 4 attempts (≤ 46.5 s < W = 100.8 s); the sign of the
  primary changes under a common price fit, and 8101's under both registered sensitivities
  (+.098 to +.118).

### E2 — habit modules (exp 23), running since 21:16
- Construction: per-family rank-8 modules on A, `LW-43` recipe, shared anchor-probe draw, batch
  trainer (cold 80.7 s at 48 steps; batched exact 62.7 s, bitwise identical; batched shared
  probes 29–33 s); 7201 own regime-0 wins, 7101–7103 gold rows; reads 822000–822015.
- Interim outcome, 7201: scope 13/18; 12 modules; primary 4/12 = .333, Wilson [.14, .61].

### E4 — incumbent lifetimes (exp 24), held at a go file
- Smoke (125 episodes, 7201): 66/125 passed; C1 57/57, C1x 2/43, docs 0/25, C0 7/59; 267 of 694
  C0 turns cut at the cap. Amendments 1 (C1x-on arm only, six lifetimes), 2 (go file; order
  7201 first) and 3 (budget-forced C0) recorded in its README.

### E3 — forward-transfer carrier (exp 25), built, not launched
- Two GPU smokes; 21 CPU tests. World 7311 shows the 7103 verb-collision replies (13 `<latch`,
  2 `<tag`) in smoke qualification reads.

### E2 — habit modules (exp 23), finished 2026-11-10 02:14 (17,866 s)
- Outcome (`~/sleep-bank-runs/v7-20261109/e2/e2-result.json`, `STOP.json`): primary (module
  alone >= .70 × fixed text k = 4, top dose) 40/58 = .6897, Wilson [.56, .79], bootstrap [.43,
  .86]: inconclusive (pass >= .82, kill <= .57). Per world: 7201 (own rows) 4/12; 7101 14/18;
  7102 15/18; 7103 7/10. Families with >= 8 wins 40/54; >= 16 wins 40/52. Futility after 7201 and
  7101: 18/30 = .60, did not stop.
- Ladder (share at >= .70 × text): gold d8 23/46, d16 32/46, d32 36/46; own d8 3/8, d16 3/6, d32
  2/3; N_min none.
- Module on a joint prior (two seeded folds): 51/58 = .8793, Wilson [.771, .94]; Kill-J fired
  ("modules pass only on a joint prior"); run stopped at its last check. Joint retrain passes on
  50/58.
- Wrong module open: 116 pairs, 1,856 episodes, 0 wins, 0 harmful; schema episodes 422 against
  1,738 under A on the same instances.
- Writes: cold 81.1 s (95 steps), 67.0 s (33 steps); batched shared-probe writes about 29.5 s (30
  steps) to 34 s (48 steps); batch of 20 jobs 657 s (32.9 s per module).
- Council round 2 recounts (`docs/v7-council/round-02/`): thinking-mode module reads 16/256 wins
  against 195/256 fast on the same instances; A alone 0/1,152; 40/59 with the in-scope no-row
  family counted; reads 913 distinct tasks of 1,152 (17 cells at <= 10); module writes read in
  the primary 57.1 s each, run-wide 65.05 s per job; paired alone against prior 1 to 12
  (McNemar p = .0034); 7201 alone 4/12, prior 7/12, joint 7/12; gold 36/46 alone, 44/46 prior;
  recent_event_kind 30/30 on codes present in rows, 0/18 on absent codes; own rows: 13 of 158
  turn-0 submits (gold 0 of 1,472), 155 of 675 rows follow an error (gold 0 of 4,416); 7103's
  10/18 in scope excludes its 8 write families (verb-collision fault). Recipe as run: r8, α160,
  lr 1e-4 constant, no clipping, batch 2, CE on fast `<cmd>` targets plus think anchor (λ2) and
  generic anchor (λ1).

### E4 — incumbent lifetimes (exp 24), 7201 lifetimes finished 2026-11-10 06:04
- Construction: C1x-on arm; forced C0 (2,048-token cap plus up to 256 answer tokens); 600
  episodes; prefix caching on; order w7201-o0, w7201-o1, w7101-o1, w7102-o0, w7101-o0, w7102-o1
  (Amendments 2 and 5). Go 02:55; first lifetime on the GPU 03:18.
- Outcome (`~/sleep-bank-runs/v7-20261109/e4/analysis.json`):
  - w7201-o0: pass .668; cost 3,856.2 s (E1 list), 9.62 s per success; parked 1; cached .94;
    alarms 5 (detected 5/7, false 0).
    - D1 served .240 (FC 923.8 s), strict .160 (FC 616.4 s); measured wall .238 / .157.
    - C0: 226 episodes, 2,544 turns, cut .377, malformed .147, wins 28 (.124 per attempt).
  - w7201-o1: pass .652; cost 3,674.7 s, 9.40 s per success; parked 30; alarms 4 (detected 4/7,
    false 0).
    - D1 served .252 (FC 926.6 s), strict .224 (FC 822.4 s); measured .249 / .222.
    - C0: 209 episodes, 2,363 turns, cut .386, malformed .112, wins 29 (.139 per attempt).
  - Write bill W at N_min 8 (E1 list):
    - o0: 824.8 s with T (habits 594.4 s, 12 modules; T 2 × 112.6 s), 599.7 s without T.
    - o1: 846.1 s with T (habits 504.1 s, 11 modules; T 3 × 112.6 s), 508.4 s without T.
  - FC − W, N_min 8, with T | without T:

    | Cell | o0 | o1 |
    |---|---|---|
    | E1 list, served | +98.9 \| +324.0 s | +80.5 \| +418.2 s |
    | E1 list, strict | −208.4 \| +16.7 s | −23.7 \| +313.9 s |
    | Measured, served | +301.2 \| +526.3 s | +308.9 \| +646.6 s |
    | Measured, strict | −85.7 \| +139.4 s | +184.0 \| +521.6 s |

  - Kill "XO on this arena", read on w7201 (2 lifetimes, t bounds df 1): does not fire at N_min
    8 or 16, with T or without T, in all four deciding cells. Example: E1 served FC upper bound
    943.5 s against mean W 835.5 s.
  - Early stop: not evaluable until the third lifetime (w7101-o1).
- w7101-o1 (finished 07:34): pass .567; cost 3,220.0 s (E1 list), 9.47 s per success; parked 134;
  cached .94; alarms 0 (detected 0/5, false 0).
  - D1 served .622 (FC 2,003.6 s), strict .540 (FC 1,740.3 s); measured .605 / .528.
  - C0: 147 episodes, 1,609 turns, cut .452, malformed .069, wins 20 (.136 per attempt).
  - W at N_min 8: 678.8 s with T (habits 338.2 s, 6 modules; T 3 × 112.6 s), 341.2 s without.
  - FC − W, N_min 8: E1 served +1,324.8 / +1,662.5 s; E1 strict +1,061.5 / +1,399.2 s; measured
    served +1,935.6 / +2,273.3 s; measured strict +1,600.8 / +1,938.4 s.
- Early stop (registered share rule; first three lifetimes in run order; N_min 8 and 16, with
  and without T): "not settled: continue" in all four configurations. E4 continues with w7102-o0,
  w7101-o0, w7102-o1.
- Queue order: the lead paused E4's waiting lock request (SIGSTOP on the waiting flock, 07:40)
  until E2b acquired the GPU, then resumed it. E2b ran before E4's fourth lifetime.

### E2b — module rows × recipe, then priors (exp 26), finished 2026-11-10 10:22 (9,555 s)
- Construction:
  - Amendments 1–3 (`experiments/26-e2b-module-recipe/README.md`).
  - Stage 1: 28 cells (8 own 7201, 16 gold code cells on 7101/7102 at d8 and d32, 1 bay, 3
    procedural controls). Rows R0 (E2), R1 (copy-closed, amended rule, `rows.py` 103a6be6),
    R2 (compute-in-query rewrite, harness-assisted). Recipes A (E2's) and B (α 32, peak lr
    5e-4 to 5e-5 cosine, warmup 10%, clip 1, dropout .05, CE plus KL 1 to the text teacher,
    clamp(rows, 24, 240) steps). Arms R0A (reused from E2), R0B, R1A, R1B (own cells), R2A;
    17 second seeds.
  - Stage 2: 17 cells, recipe B, priors none, joint, schema-only, sibling.
  - Snapshot `~/work/v7-snap/e2b/` (head 7493ddc6, 11 dirty files).
- Outcome (`~/sleep-bank-runs/v7-20261109/e2b/e2b-result.json`):
  - Stage 1 passes /28 (distinct-read in brackets):

    | Arm | Passes | own | gold | bay | control |
    |---|---|---|---|---|---|
    | R0A | 8 [9] | 4/8 | 2/16 | 0/1 | 2/3 |
    | R0B | 11 [11] | 5/8 | 2/16 | 1/1 | 3/3 |
    | R1A | 9 [11] | 6/8 | 1/16 | 0/1 | 2/3 |
    | R1B | 6/8 (own cells only) | 6/8 | — | — | — |
    | R2A | 23 [23] | 7/8 | 13/16 | 1/1 | 2/3 |

  - Contrasts, design effect 1.577 (b/c, p_de): R1A−R0A 2/1, .6457; R2A−R0A 16/1, .0038; R2A−R1A
    15/1, .0053; R0B−R0A 4/1, .2854; R1B−R1A 1/1, 1.0.
  - Row-hypothesis kill: complete, does not fire.
    - Gold: 14 failing under R0A, 11 improved under R1A or R2A. Not improved: 7101
      audit_errors d8, 7101 top_customer d8, 7102 top_customer d8.
    - Memory: 3 failing, 3 improved.
    - Under B: gold 0, memory 3.
  - Predictions:
    - 7201 clean cells 7/7, met.
    - Memory cells, met: monthly_total R2A 16, R1A 16; kind_total R2A 16, R1A 11, 11;
      deactivate_member R2A 16, R1A 15.
    - Gold d32 8/8, met.
    - Gold d8 5/8 (need 6), not met.
    - recent_event_kind on unseen codes: R2A 11/11; R0A, R0B, R1A 0/11.
  - 7201 MW share: R0A 4/13, R0B 5/13, R1A 6/13, R1B 6/13, R2A 7/13.
  - R0A re-read against E2: pass agreement 28/28, episodes 439/448.
  - Selection: recipe B (12 passes, 262 seed-1 wins) over A (10, 237).
  - B last-quarter loss per target token: d8 CE median .0682, KL .0514 (A CE median .0294);
    d32 CE median .0431, KL .0477 (A CE .0051). Schema priors under B: CE 1.81–1.97, KL
    1.02–1.16.
  - Stage 2 (recipe B, 17 cells): none 7/17; schema 10/17 (3/0, p_de .1248); sibling 9/17
    (2/0, .21); joint 14/17 (7/0, .019). Adopted: joint.
  - P1:
    - (a) fold priors alone: 0/58, verdict "representation", 1 harmful action.
    - (b) 30/232 units residual; 13 harmful actions in 5 units, 4 on goodwill_credit.
  - Faults: 7201 cancel_latest d16 under R2A read 0/16 (schema-listing loops, 30 malformed and
    30 truncated turns; training CE 6.25 to .0004). No harmful actions in Stage 1 or Stage 2
    reads.
- Council round 3 recounts (`docs/v7-council/round-03/`):
  - Every E2b and E4 number recomputes from the raw records.
  - B over A: discordant cells 4/2 (p .69); per-seed SD about 2.5 wins; 6 of 17 second-seed
    pairs flip a pass.
  - Stage 2 "none" with second seeds pooled: 8/17 (joint against none 6/0).
  - Joint against none clustered: p .0625 by family type, .125 by fold prior, .25 by world.
  - Joint p_de with a continuity correction: .044.
  - "Gold improved under B: 0" holds by construction: gold cells have no R1B or R2B arm.
  - Label-free rewrite dry run (CPU) matches R2's rows on 182/182 gold code-family episodes,
    7201 audit_errors 11/11 and kind_total 23/23.
  - Amended R1 admits instance-varying card atoms (7101 audit_errors: 7 varying codes;
    recent_event_kind: 5 varying labels).
  - Short atoms of 1–2 characters are grounded by substring (7–30% chance passes).
  - E5 lineage resolves E2b's α32 joint priors as holding every family.
  - E3: a recorded adapter-load failure is not re-checked on relaunch; `snap_launch.sh` re-copies
    the tree on every invocation (fixed by the lead 10:45: per-tag lock, code hash, SNAP_FREEZE).
    No E3 leakage found (4,584 TRAIN instances, no shared task text with READ instances).
- E4 recounts:
  - With 2 lifetimes the kill's bound is the mean + 8.98 SD; firing on 7201 needed W of about
    2,731 s. The early stop's D1 bounds were [−.17, .91].
  - W/FC with T on 7201: served .89, .91; strict 1.34, 1.03. On 7101: .34.
  - Served FC minus strict FC equals the lockstep deviation (307.4 s, 104.2 s).
  - Post-change relearning on 7201: 1,173–1,297 s per lifetime, outside D1.
  - 7101 CUSUM 0/5: Lorden floors 188 and 416 own episodes on two families; two families had no
    pre-change wins; one start-rule miss (latest_order_total, Wilson lower .677 < .70 at
    episode 400).
- w7102-o0 (finished 11:39): pass .520; cost 3,599.6 s (E1 list), 11.54 s per success; parked
  100; cached .94; alarms 1 (detected 1/7, false 0).
  - D1 served .563 (FC 2,027.8 s), strict .523 (FC 1,883.9 s); measured .565 / .529.
  - C0: 209 episodes, 2,002 turns, cut .387, malformed .144, wins 21 (.100 per attempt).
  - W at N_min 8: 644.1 s with T (habits 303.8 s, 5 modules; T 3 × 112.6 s), 306.5 s without.
  - FC − W, N_min 8: E1 served +1,383.7 / +1,721.3 s; E1 strict +1,239.8 / +1,577.4 s; measured
    served +1,951.3 / +2,289.0 s.
  - Pooled kill (reported, 4 lifetimes): does not fire.

### E5 — change handling (exp 27), launched 2026-11-10 11:23
- Construction:
  - Amendments 1, 1b, 1c, 2 (`experiments/27-e5-change-handling/README.md`); registered change
    scan and ranking.
  - Told reads (`told_1b`, `told_docs_only`) reported only, on selected changed families.
  - Recovery secondaries on all family-epochs and on the outcome-conditioned
    `recovery_observable` subset (discriminating post-change wins).
  - E2's per-family modules, no prior; writes recipe A on R1 rows (`rows.py` 8d9fefaa,
    context "card"); 3 worlds (7201, 7101, 7102).
  - Snapshot code_sha e1c6dc4d264a102b. On the GPU from 11:39.
