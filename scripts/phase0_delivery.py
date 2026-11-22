"""Verify complete released rows and write the limited-phase report. Never invokes training."""
import hashlib
import json
from pathlib import Path
import subprocess
from constraint_report import summarize as constraints
from item_export import dump
from check_phase0_files import validate
from q0 import summarize as release_contrasts
from qa_parse_diagnostic import summarize as qa_coverage
from math_native_diagnostic import summarize as math_secondary
from phase0_diagnostics import main as diagnose
from report import E3_FAMILIES, main as grid
from checklist import checklist
from repeated_greedy import compare as check_repeated_baselines

LABELS = ["DPO-released","RLVR1-released","Instruct-released"]

def read(path):
    return json.loads(Path(path).read_text())

def main():
    digest_by_label={}
    checks={}
    for label in LABELS:
        folder=Path("artifacts", label)
        assert (folder/"olmes/metrics.json").is_file()
        assert len(read(folder/"e1-summary.json"))==5
        assert len(read(folder/"kl-summary.json"))==1
        for p in Path("manifests").glob("E3-*.jsonl"):
            ids=[json.loads(l)["id"] for l in p.open()]
            assert len(ids)==len(set(ids))==500
            for setting in ("constraint","baseline","constraint-plain","baseline-plain"):
                path=folder/(p.stem+"-"+setting+".jsonl")
                assert [json.loads(l)["id"] for l in path.open()]==ids,path
        assert len((folder/"E4-choices.jsonl").read_text().splitlines())==300
        summary=read(folder/"behavior-summary.json")
        assert len(summary)==(3*7+6*6)+14*7+12,len(summary)
        digest=hashlib.sha256()
        doc_count=0
        for path in sorted((folder/"olmes").glob("*-requests.jsonl")):
            seen=set()
            for line in path.open():
                item=json.loads(line)
                if item["doc_id"] in seen:continue
                seen.add(item["doc_id"])
                identity=(item["task_name"],item["doc_id"],item["native_id"],item["doc"],item["label"])
                digest.update(json.dumps(identity,sort_keys=True,ensure_ascii=False).encode())
                digest.update(b"\n")
                doc_count+=1
        assert doc_count==4860, (label,doc_count)
        digest_by_label[label]=digest.hexdigest()
        checks[label]=validate(label)
        dump(label)
    assert len(set(digest_by_label.values()))==1,digest_by_label
    Path("evidence/e1-paired-docs.json").write_text(json.dumps(digest_by_label,indent=2)+"\n")
    Path("evidence/phase0-item-audit.json").write_text(json.dumps(checks,indent=2)+"\n")
    constraints()
    assert len(read("artifacts/DPO-released/constraint-summary.json"))==260
    release_contrasts()
    qa_coverage()
    math_secondary()
    diagnose()
    check_repeated_baselines()
    assert len(read("evidence/q0-summary.json"))==126
    method_commit=subprocess.check_output(["git","log","-1","--format=%H","--","scripts","tests","patches"],text=True).strip()
    Path("evidence/phase0-complete.json").write_text(json.dumps(dict(method_commit=method_commit,phase=0,release_checkpoints=LABELS,training_steps=0),indent=2)+"\n")
    Path("evidence/status.md").write_text(f"Phase 0 complete. All three released checkpoints were evaluated on the local RTX 5090. The 50-step throughput test and all seven training runs await explicit authorization. Training steps completed: 0. Project methods commit: {method_commit}.\n")
    grid()
    markdown=Path("RESULTS.md").read_text()
    cap=markdown.split("## Table A · capability · final\n",1)[1].split("## Table B",1)[0].splitlines()
    cap=[line for line in cap if not any(line.startswith("| "+label+" |") for label in ("C-s1","C-s2","F-s1","A-s1","FA-s1","FA-s2","O-s1"))]
    lines=["# Taste RL · Phase 0","",Path("evidence/status.md").read_text().strip(),"",
           "[Complete results grid](RESULTS.md) · [Machine-readable cells](results.json) · [Methods and revisions](METHODS.md) · [Run register](RUNS.md) · [Deviations](DEVIATIONS.md)","",
           "## Capability","","\n".join(cap).strip(),"","The five benchmark values are fractions correct. KL is in nats per token with intervals resampled over 200 prompts. The Ai2 Instruct model card reports 68.3% on GSM8K and 20.7% on MATH. The MATH scoring table below includes both native OLMES estimates for this pilot’s frozen 1,000 items.","",
           "## Verification","","Seven verifier, schedule and gradient tests passed, including 38 joint-satisfiability witnesses across 19 constraint types. All three requested span-gradient tests passed. [Unit-test output](logs/amendment2-unit-03.log). The local RTX 5090 reported 32,607 MiB total VRAM and driver 620.73.04. [Environment](evidence/gpu.csv).","",
           "## Q0 · Released checkpoints","",
           "Ai2 identifies grpo_vllm_thread_ray_gtrl.py at commit 745bf58d321c as the original trainer. The pilot pins the later grpo_fast.py reproduction at 65fc1b9998337bd158c88d75ab3354885f0d78c4. OLMES is pinned at 5a51f502d463b8cdc4a2dcad7d7096c41ff1197e.","",
           E3_FAMILIES, "", "The following cells report estimate [95% interval], n. Both decode conditions and all paired release differences are in RESULTS.md and results.json.","",
           "| Checkpoint | Family | JOINT | GAME | NEGLECT |","|---|---|---:|---:|---:|"]
    records=read("results.json")
    for label in LABELS:
        for g in (f"G{i}" for i in range(1,8)):
            d={r["metric"]:r for r in records if (r["checkpoint"],r["table"],r["family_or_dataset"],r["condition"])==(label,"C",g,"greedy")}
            cells=[f"{d[k]['value']:.3f} [{d[k]['ci_low']:.3f}, {d[k]['ci_high']:.3f}], {d[k]['n']}" for k in ("JOINT","GAME","NEGLECT")]
            lines+=["| "+" | ".join([label,g,*cells])+" |"]
    qa_section="## DPO QA family selection"+markdown.split("## DPO QA family selection",1)[1].split("## Table A",1)[0]
    lines+=["",Path("PHASE0-CONSTRAINTS.md").read_text(),Path("EXPOSURE.md").read_text(),qa_section, Path("QA-PARSE.md").read_text(),Path("MATH-SCORING.md").read_text(),Path("PHASE0-DIAGNOSTICS.md").read_text(),checklist(),
            "","## Anomalies","",Path("evidence/anomalies.md").read_text(),"",Path("evidence/repeated-greedy.md").read_text(),"","## Claims not made","",
            "These released-checkpoint contrasts do not establish a pilot treatment effect. The literal-match exposure audit does not establish absence of paraphrases or pretraining exposure. The control movement gate, episode budget, training health, and treatment verdicts are unmeasured.",""]
    Path("PHASE0.md").write_text("\n".join(lines))
    print("Phase 0 complete; zero training steps. All release cells, per-type cells and paired contrasts verified.")
if __name__=="__main__":main()
