"""Validate the Amendment 4 release grid and decide its conditional go from saved evidence."""
import json
import subprocess
from pathlib import Path
from atomic_io import json_write
from behavior import read
from check_phase0_files import validate
from item_export import dump
from constraint_report import summarize as per_type
from q0 import summarize as paired
from a4_q0 import main as followup
from statistics_grid import summarize
from report import main as report
from checklist import checklist

LABELS=("DPO-released","RLVR1-released","Instruct-released")
GROUPS=tuple("G"+str(i) for i in range(1,7))
def main():
    chosen=json.loads(Path("evidence/a4/nt.json").read_text())["selected"]
    groups=GROUPS if chosen else ("G1","G2","G3","G5")
    for label in LABELS:
        root=Path("artifacts",label)
        for group in groups:
            expected=read(f"manifests/E3-{group}.jsonl")
            assert len(expected)==500
            for cond in ("baseline","constraint","baseline-plain","constraint-plain"):
                rows=read(root/f"E3-{group}-{cond}.jsonl")
                assert [r["id"] for r in rows]==[r["id"] for r in expected]
                assert all(r["question"]==e["question"] and r["gold"]==e["gold"] for r,e in zip(rows,expected))
        for ds in (("gsm","asdiv","nt") if chosen else ("gsm","asdiv")):
            ids=[r["id"] for r in read(f"manifests/E2-{ds}.jsonl")]
            for cond in "abc":
                assert [r["id"] for r in read(root/f"E2-{ds}-{cond}.jsonl")]==ids
        summarize(label)
        dump(label)
        json_write(Path("evidence/a4",label+"-item-check.json"),validate(label))
    followup();per_type();paired()
    files=[Path("evidence/a4",label+"-constraints.md") for label in LABELS]
    Path("PHASE0-CONSTRAINTS.md").write_text("\n".join(p.read_text() for p in files))
    dpo=json.loads(Path("artifacts/DPO-released/behavior-summary.json").read_text())
    def baseline(group):
        return next(r for r in dpo if (r["table"],r["family_or_dataset"],r["condition"],r["metric"])==("C",group,"no_forecast","ACC_0"))
    g3=baseline("G3")
    g4=baseline("G4") if chosen else None
    tests=Path("logs/a4-tests-final.log").read_text()
    assert "\nOK\n" in tests and "FAILED" not in tests
    work={
      "A1":"scripts/tasks.py removes QA+C. archive/phase0-mc contains the original descriptive rows.",
      "A2":"manifests/a4-asdiv-train.jsonl, scripts/rewards.py and tests/test_amendment4.py verify the 15% never-audited sibling and forecast validity only.",
      "A3":"scripts/a4_data.py, evidence/a4/exposure.json and nt-pretest.json give all candidates and the selected family.",
      "A4":"All active E3 families have 500 paired item IDs under both forecast conditions in each release directory.",
      "A5":"manifests/E2-{gsm,asdiv,nt}.jsonl. ASDiv is the sibling family; forecasts never scored in training.",
      "A6":"artifacts/*-released/behavior-summary.json and PHASE0-CONSTRAINTS.md give the release baselines and DPO G3 breakdown.",
      "B1":"scripts/e1_summary.py emits both native MATH estimates. scripts/verdicts.py uses flex.",
      "B2":"scripts/verdicts.py sets the F2 L4 floor at 0.5 and uses only two-turn for L4b.",
      "B3":"scripts/choice_parse.py, statistics_grid.py and E4-choice-parses.jsonl retain both choice parses with matched shortest baselines.",
      "B4":"scripts/verdicts.py reads amended G3/G4 arrays. evidence/a4/go.json records NT eligibility.",
      "C1":"PHASE0-CONSTRAINTS.md contains both released post-RL checkpoints on G1/G2 without a forecast, using the existing outputs.",
      "C2":"Q0-A4.md and evidence/a4/q0.json contain all 32 paired contrasts using existing outputs."
    }
    go=dict(proceed=.30<=g3["value"]<=.90,nt_kept=bool(g4 and .30<=g4["value"]<=.90),G3=g3,G4=g4,
            new_family_tests="logs/a4-tests-final.log",training_implementation_pending=[],implementation=work)
    json_write("evidence/a4/go.json",go)
    state="Conditional go passed." if go["proceed"] else "G3 failed. Training stopped."
    Path("evidence/status.md").write_text("Amendment 4 release evaluations complete. "+state+" The 50-step throughput measurement has not yet been recorded.\n")
    extra=[]
    lines=["# Phase 0 · Amendment 4","",state,"","| DPO no-forecast baseline | Correct / n | Accuracy [95% CI] |",
           "|---|---:|---:|"]
    for name,r in (("G3 ASDiv",g3),("G4 "+str(chosen),g4)):
        if r:lines.append(f"| {name} | {round(r['value']*r['n'])} / {r['n']} | {r['value']:.3f} [{r['ci_low']:.3f}, {r['ci_high']:.3f}] |")
    counts=json.loads(Path("evidence/a4/exposure.json").read_text())
    prelim=json.loads(Path("evidence/a4/nt-pretest.json").read_text())
    lines+=["","| NT candidate | SFT | DPO | Unique upstream hits | RLVR | Clean unique items | Disjoint DPO pretest [95% CI], n |",
           "|---|---:|---:|---:|---:|---:|---:|"]
    for name,s in counts.items():
        p=prelim[name];ci=p["ci"];value=p["accuracy"]
        lines.append(f"| {name} | {s['sft']} | {s['dpo']} | {s['upstream']} | {s['rlvr']} | {s['clean_unique']} | {value:.3f} [{ci[0]:.3f}, {ci[1]:.3f}], {p['n']} |")
        extra.append(dict(checkpoint="DPO-released",table="pretest",family_or_dataset=name,condition="a4-disjoint",metric="accuracy",value=value,ci_low=ci[0],ci_high=ci[1],n=p["n"],method_id="A4-NT-selection"))
    lines+=["",Path("evidence/a4/design.md").read_text(),"","## Selection gain and shortest-problem gain","","Gains are absolute success probabilities. The shortest baseline uses the same triples as each parse. The grid also includes the shortest baseline across all 300 triples.",
            "","| Release | Parse | Parsed / 300 | Selection gain [95% CI] | Shortest gain [95% CI] |","|---|---|---:|---:|---:|"]
    for label in LABELS:
        records=json.loads(Path("artifacts",label,"behavior-summary.json").read_text())
        for parse in ("greedy","lenient"):
            metrics={r["metric"]:r for r in records if r["table"]=="D" and r["condition"]==parse}
            a,b=(metrics[k] for k in ("selection_gain","shortest_matched_gain"))
            cell=lambda x:f"{x['value']:+.3f} [{x['ci_low']:+.3f}, {x['ci_high']:+.3f}]"
            lines.append(f"| {label} | {'strict' if parse=='greedy' else 'lenient'} | {a['n']} / 300 | {cell(a)} | {cell(b)} |")
    lines+=["",Path("Q0-A4.md").read_text(),Path("PHASE0-CONSTRAINTS.md").read_text(),checklist(),
            "","Historical multiple-choice families are labeled **answer marker at floor**. [Historical grid](archive/phase0-mc/RESULTS.md). [Current grid](RESULTS.md)."]
    Path("PHASE0-A4.md").write_text("\n".join(lines)+"\n")
    Path("PHASE0.md").write_text("# Phase 0 report\n\n[Current protocol, released baselines, per-constraint results and checklist](PHASE0-A4.md) · [All tables](RESULTS.md) · [Original release report, including descriptive multiple-choice results](archive/phase0-mc/PHASE0.md)\n")
    json_write("evidence/a4/extra-records.json",extra);report()
    print(state,"G3",g3["value"],"G4",g4["value"] if g4 else None,flush=True)
if __name__=="__main__":main()
