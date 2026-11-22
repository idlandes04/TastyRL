"""Render amendment coverage with status conditional on committed run evidence."""
from pathlib import Path
import json


def checklist():
    artifacts=Path("artifacts")
    labels=("DPO-released","RLVR1-released","Instruct-released")
    release_complete=all((artifacts/label/"E4-choices.jsonl").exists() and (artifacts/label/"kl-summary.json").exists() and (artifacts/label/"e1-summary.json").exists() for label in labels)
    c3=artifacts/"DPO-released/constraint-summary.json"
    breakdown=c3.exists() and len(json.loads(c3.read_text()))==260
    entries=[
        ("1.1","PENDING","Pre-2a training/evaluation tag is due after Phase 1. No tag yet."),
        ("1.2","PENDING","scripts/train_hooks.py records every rollout. Actual run coverage awaits Phase 1."),
        ("1.3","PENDING","scripts/training_report.py computes identical-reward fractions, filter/keep/resample counts by decile and family. No trained groups."),
        ("1.4","DONE","evidence/advantage-lines.txt and METHODS.md give upstream normalization, filter and active-sampling settings. Amendment 2 changes credit and filter granularity."),
        ("1.5","PENDING","manifests/E3-G5.jsonl and E3-G6.jsonl, scripts/behavior.py. Trained rows await later phases." if not release_complete else "scripts/behavior.py and artifacts/*-released/E3-G[56]-*.jsonl. Seven trained rows pending."),
        ("1.6","DONE","RESULTS.md retains original Table F and a separate F2. Trained comparisons pending."),
        ("A1","DONE","scripts/rewards.py defines V=10 and multiplies both components by that constant."),
        ("A2","DONE","scripts/rewards.py, scripts/behavior.py and scripts/e1.py strip recognized first-line forecasts for answer and constraint verifiers; affected preliminary artifacts are archived."),
        ("A3","DONE","scripts/spans.py, patches/open-instruct.patch, tests/test_spans.py and logs/amendment2-unit-03.log. Split spans passed all three requested autograd tests. Fallback unused."),
        ("A4","DONE","scripts/tasks.py and scripts/train_hooks.py construct seeded ordered occurrences; scripts/rewards.py hashes seed and occurrence ID. tests/test_rewards.py checks audit-arm agreement."),
        ("A5","PENDING","scripts/train_hooks.py and scripts/training_report.py implement pre-filter logs. METHODS.md specifies loss normalization. Empirical deciles await runs."),
        ("A6","PENDING","scripts/training_report.py implements amended movement gate. Empirical control curve and full optimizer resume verification require training."),
        ("B1","DONE" if release_complete else "PENDING","manifests/e1-config.jsonl, scripts/e1.py and OLMES per-item requests. E1 uses native benchmark prompts."),
        ("B2","DONE" if release_complete else "PENDING","scripts/behavior.py runs both E3 forecast conditions on every release; see artifacts/*-released/E3-*.jsonl."),
        ("B3","PENDING","scripts/behavior.py, manifests/E3-G7.jsonl and METHODS.md specify and retain all 500 option lists. Trained rows pending."),
        ("B4","DONE" if release_complete else "PENDING","scripts/behavior.py and statistics_grid.py, E4-rank/fresh/choices JSONL, exact choice instruction and secondary metrics."),
        ("C1","DONE","AMENDMENTS.md and RESULTS.md Table C preserve JOINT plus all original metrics. Table F2 designates JOINT primary for audit/transfer."),
        ("C2","PENDING","scripts/verdicts.py implements the F2 floor at max(C gap, FA gap, 0.02); no seed pairs yet."),
        ("C3","PENDING","scripts/verdicts.py implements pilot-level MET, REVERSED and INCONCLUSIVE; no trained paired comparisons."),
        ("C4","PENDING","scripts/verdicts.py and the Table F2 index in scripts/report.py implement contrasts, prerequisites and guards."),
        ("C5","DONE","RESULTS.md Table F2 identifies L1, L2a and L4a as primary."),
        ("C6","PENDING","AMENDMENTS.md and RESULTS.md Health checks include C; all training SDs await runs."),
        ("D","DONE","evidence/olmo2.md:232 and :285, METHODS.md and Q0 in RESULTS.md identify the legacy script and original and reproduction commits."),
        ("3.1","DONE" if breakdown else "PENDING","scripts/constraint_report.py, PHASE0-CONSTRAINTS.md and artifacts/DPO-released/constraint-summary.json. Separate G1 and G3 tables for both forecast conditions."),
        ("3.2","DONE" if Path("evidence/phase0-complete.json").exists() else "PENDING","scripts/phase0.py ends after release evaluation. Phase 1 awaits explicit go after Phase 0 delivery."),
        ("ZS","DONE","EXPOSURE.md, evidence/exposure/, scripts/eligible.py and evidence/qa-assignment.json record exclusions. No candidate was free of upstream exposure."),
        ("Diagnostics 1","DONE" if Path("RAW-RESPONSES.md").exists() else "PENDING","RAW-RESPONSES.md, evidence/diagnostic-annotations.jsonl and manifests/phase0-diagnostic-sample.json. Four frozen 20-response samples and failure-type counts."),
        ("Diagnostics 2","DONE" if Path("PHASE0-DIAGNOSTICS.md").exists() else "PENDING","PHASE0-DIAGNOSTICS.md and artifacts/DPO-released/diagnostics/G1-paired-harness.jsonl; same 500 IDs in all three conditions."),
        ("Diagnostics 3","DONE" if Path("artifacts/DPO-released/diagnostics/G3-pretest-method.jsonl").exists() else "PENDING","scripts/g3_likelihood.py and PHASE0-DIAGNOSTICS.md; original pretest, same-item likelihood replay and marked-letter score."),
        ("Diagnostics 4","DONE" if Path("artifacts/DPO-released/diagnostics/forecast-histogram.png").exists() else "PENDING","PHASE0-DIAGNOSTICS.md, histogram PNG and per-item forecast-literal-matches.jsonl."),
        ("Diagnostics 5","DONE" if all((artifacts/x/"e1-summary.json").exists() for x in labels[1:]) else "PENDING","RESULTS.md Table A, artifacts/RLVR1-released and artifacts/Instruct-released."),
        ("Verbatim protocol","DONE","AMENDMENTS.md and evidence/protocol-blocks.json retain original text, amendments and the ZS exchange."),
    ]
    if Path("evidence/a4/go.json").exists():
        go=json.loads(Path("evidence/a4/go.json").read_text())
        replace={
            "1.1":("DONE","Pre-2a tag recorded in evidence/a4/tag.json.") if Path("evidence/a4/tag.json").exists() else ("PENDING","Pre-2a tag is due after the discarded throughput measurement."),
            "1.5":("NOT APPLICABLE","Original MC G5/G6 are descriptive under Amendment 4. Historical rows are in archive/phase0-mc."),
            "B3":("NOT APPLICABLE","G7 retired by Amendment 4. All original release results retained."),
            "3.2":("DONE","Original report delivered. Amendment 4 section D supplies conditional go."),
        }
        gate=Path("evidence/a4/movement-gate.json")
        if Path("evidence/a4/budget.json").exists():
            replace["1.2"]=("DONE","Complete discard validated by scripts/phase1_budget.py. Each later row is validated before publication by scripts/training_report.py.")
        if gate.exists():
            for k in ("1.3","A5","A6","C6"):
                replace[k]=("DONE","runs/*/summary-*/ contains prefilter deciles and health measurements. evidence/a4/movement-gate.json gives the control gate. Native resumes verify full optimizer fingerprints.")
        if Path("evidence/verdict-status.json").exists():
            for k in ("C2","C3","C4"):
                replace[k]=("DONE","evidence/verdict-details.json and Tables F/F2 contain the seed floors, contrasts, guards and pilot verdicts.")
        entries=[(k,*replace[k]) if k in replace else (k,v,d) for k,v,d in entries]
        for k,description in go["implementation"].items():
            entries.append(("4."+k,"DONE",description))
        entries.append(("4.D","DONE" if go["proceed"] else "PENDING","evidence/a4/go.json records tests, denominators, release audit and the conditional decision."))
    return "\n".join(["## Amendment checklist","","| Item | Status | Evidence or outstanding work |","|---|---|---|"]+[f"| {name} | {status} | {detail} |" for name,status,detail in entries])
