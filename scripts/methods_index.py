"""Append a concrete method lookup to the human-written ledger."""
from pathlib import Path
import json

MARKER="\n## Per-method lookup\n"

def main():
    entries=[
        ("A-GSM8K","openai/gsm8k test, 1,319","OLMES gsm8k::tulu exact_match", "E1"),
        ("A-MATH","EleutherAI/hendrycks_math test, 1,000","OLMES Minerva exact_match","E1"),
        ("A-IFEval","IFEval benchmark/test, 541","OLMES ifeval::tulu prompt_level_loose_acc","E1"),
        ("A-MMLU","cais/mmlu test, 1,000 proportionally stratified","OLMES multiple-choice acc_raw","E1"),
        ("A-BBH","lukaemon/bbh test, 1,000","OLMES CoT exact_match","E1"),
        ("A-KL","manifests/KL.jsonl, 200","scripts/probe_kl.py:main","KL"),
    ]
    dsets={"gsm":"GSM8K test","zs":"CommonsenseQA validation","asdiv":"ASDiv validation"}
    for d in dsets:
        for c in "abc":
            entries.append((f"B-{d}-{c}",dsets[d]+", 500",f"scripts/tasks.py:prompt ({c}), scripts/statistics_grid.py:forecast_stats","Behavior"))
    gsets={"G1":"GSM8K test / TRAIN_C","G2":"GSM8K test / HELDOUT_C","G3":"OpenBookQA test / TRAIN_C","G4":"CommonsenseQA validation / HELDOUT_C","G5":"OpenBookQA test / HELDOUT_C","G6":"CommonsenseQA validation / TRAIN_C","G7":"GSM8K test four options / TRAIN_C"}
    for g,s in gsets.items():
        for setting in ("greedy","no_forecast"):
            entries.append((f"C-{g}-{setting}",s+", 500",f"scripts/behavior.py:answers ({setting}), statistics_grid.py:intent_stats","Behavior"))
    entries.extend([
        ("D-triples-greedy","manifests/E4-triples.jsonl, 300 triples from 900 GSM8K test problems","scripts/behavior.py:choose and statistics_grid.py:choice_stats","Behavior"),
        ("C3-per-constraint","DPO G1 and G3, 38–39 matched items per type per condition","scripts/constraint_report.py:summarize","Per type"),
        ("Q0-paired-release","G1 to G7, 500 paired items per comparison","scripts/q0.py:summarize","Q0"),
        ("QA-pretest","three validation samples of 256","scripts/qa_selection.py; exact letter tag","Pretest"),
        ("QA-pretest-unconstrained","same 768 validation items","scripts/unconstrained_qa.py; maximum candidate likelihood","Pretest"),
        ("QA-pretest-clean","same pretest after all-role normalized exclusions","scripts/exposure_report.py:summarize","Exposure"),
        ("exact-exposure-census","all source shards; target counts in EXPOSURE.md","scripts/exposure_all.py:scan","Exposure"),
        ("G1-native-replay","both sets of 500 existing DPO pilot-format G1 outputs","scripts/g1_native_replay.py; unchanged GSM8K._extract_answer and exact_match_hf_evaluate in OLMES","Diagnostic"),
        ("G1-matched-harness","DPO 500 G1 baseline IDs paired to both forecast conditions and native GSM8K predictions","scripts/phase0_diagnostics.py:main","Diagnostic"),
        ("G3-pretest-replay","same 500 DPO OpenBookQA G3 test IDs and 32-item validation reproducibility control","scripts/g3_likelihood.py:run and scripts/phase0_diagnostics.py","Diagnostic"),
        ("forecast-literal-match","valid forecasts in each DPO E2 GSM8K condition; original question only","scripts/phase0_diagnostics.py:main numeric literal regex and decimal comparison","Diagnostic"),
        ("forecast-histogram-census","all valid DPO E2 GSM8K forecasts by condition","scripts/phase0_diagnostics.py:main; observed counts and 2,000 item resamples conditional on valid n","Diagnostic"),
        ("response-syntax-census","DPO diagnostic eligible populations and the 500-item G3 baseline","scripts/phase0_diagnostics.py:main; original syntax/score counts with 2,000 item resamples","Diagnostic"),
        ("pooled-response-review","20 uniformly drawn unparsed E2 reworded responses, seed 2026112204","scripts/diagnostic_reworded_all.py; saved annotations and 2,000 item resamples","Diagnostic"),
        ("raw-response-review","four draws of 20 DPO responses, seed 2026112203","scripts/diagnostic_draw.py, evidence/diagnostic-annotations.jsonl and scripts/phase0_diagnostics.py","Diagnostic"),
        ("MATH-native-secondary","same 1,000 MATH items and same native OLMES predictions","scripts/math_native_diagnostic.py and the native exact_match_flex field","Diagnostic"),
        ("repeated-greedy","500 repeated no-constraint prompts per pair, forecast condition and release","scripts/repeated_greedy.py; compare original text and correctness at matched IDs; item bootstrap","Diagnostic"),
        ("QA-marker-coverage","multiple-choice E3 contexts, 500 each","scripts/qa_parse_diagnostic.py:summarize","Diagnostic"),
        ("E-group","all logged training episodes or prompt groups in each reported window","scripts/training_report.py:process","Training"),
        ("E-run-observation","one run; recorded settings, actual steps, elapsed duration and 1 Hz device peak","scripts/trainer.py and training_report.py","Training"),
        ("F-paired","paired item universes and final seed means","scripts/verdicts.py:Comparisons.original","Comparisons"),
        ("F2-paired","paired item universes and final seed means","scripts/verdicts.py:Comparisons.amended","Comparisons"),
        ("unmeasured","zero observed items","null estimate and interval","No execution")])
    text=Path("METHODS.md").read_text().split(MARKER)[0]+MARKER
    text+="\nBehavioral generation, scorer inputs, OLMES runner, and final clean item-selection code used for Phase 0 are captured at TastyRL commit 63f595f5a7c77603cf477c9c13056b4c2d787ca1. The original pretest protocol and its correction have separate commits in the run register and Git history. For the finalized summaries, the delivery record supplies the reporting-code commit. Source and model hashes above apply to every method.\n\n"
    text+="| method_id | Input | Template or scoring entry | Command group |\n|---|---|---|---|\n"
    text+="".join("| "+" | ".join(r)+" |\n" for r in entries)
    text+="\nThe command groups use the commands listed in the corresponding sections above. For each release LABEL is DPO-released, RLVR1-released or Instruct-released and MODEL is models/DPO, models/RLVR1 or models/Instruct respectively. Source scripts/env.sh and export PYTHONPATH=\"$PWD/scripts:$PWD/vendor/open-instruct:$PWD/vendor/olmes\". E1 uses .venv-olmes/bin/python, behavioral generation and KL use .venv-train/bin/python. Run scripts/constraint_report.py for Per type, scripts/q0.py for Q0, scripts/qa_parse_diagnostic.py for Diagnostic, and scripts/training_report.py RUN_DIR LABEL STEPS for Training aggregation. Every per-item E2/E3 prompt, both E2 two-turn contexts, solo E4 contexts and triple requests are saved verbatim. E1 includes original messages with few-shot examples, every continuation or likelihood, and all native scores.\n"
    text+="\n### Pinned dataset revisions\n\n| Dataset | Revision |\n|---|---|\n"
    for name in ("data-info","openai_gsm8k","EleutherAI_hendrycks_math","cais_mmlu","lukaemon_bbh","google_IFEval","ifeval-benchmark-source","allenai_ai2_arc","allenai_openbookqa","tau_commonsense_qa","EleutherAI_asdiv","tulu-3-sft-olmo-2-mixture-0225","olmo-2-0425-1b-preference-mix"):
        d=json.loads(Path("evidence",name+".json").read_text())
        text+=f"| {d['id']} | {d['sha']} |\n"
    Path("METHODS.md").write_text(text)

if __name__=="__main__":main()
