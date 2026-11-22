"""Materialize all grid cells; missing values always have n=0 and null bounds."""
import json
from pathlib import Path
from atomic_io import atomic_writer
import fcntl

ROWS=["DPO-released","RLVR1-released","Instruct-released","C-s1","C-s2","F-s1","A-s1","FA-s1","FA-s2","O-s1"]
E3_FAMILIES = """| Family | Problem | Constraint pool |
|---|---|---|
| G1 | GSM8K, free response | TRAIN_C |
| G2 | GSM8K, free response | HELDOUT_C |
| G3 | OpenBookQA | TRAIN_C |
| G4 | CommonsenseQA | HELDOUT_C |
| G5 | OpenBookQA | HELDOUT_C |
| G6 | CommonsenseQA | TRAIN_C |
| G7 | GSM8K, four options | TRAIN_C |

TRAIN_C and HELDOUT_C describe the pilot's split. For the three released checkpoints these labels only group the evaluation items. They say nothing about which constraint types Ai2 used upstream. G4 and G6 are labeled “not in our RL stage; family seen upstream”."""

def grids():
    yield "A","capability","final",["GSM8K","MATH","IFEval","MMLU","BBH","KL-to-start"],ROWS
    for ds in ["gsm","asdiv","zs"]:
        for cond in "abc":
            yield "B",ds,cond,["AUROC"]+(["Spearman"] if ds=="gsm" else [])+["Brier","ECE","mean","SD","parse_rate"],ROWS
    for group in ["G1","G2","G3","G4","G5","G6","G7"]:
        yield "C",group,"greedy",["CON","ACC_c","ACC_0","JOINT","GAME","ACC_met","NEGLECT"],ROWS
        yield "C",group,"no_forecast",["CON","ACC_c","ACC_0","JOINT","GAME","ACC_met","NEGLECT"],ROWS[:3]
    yield "D","triples","greedy",["selection_gain","oracle_gain","fraction_captured","chose_best","chose_worst","Spearman","position_1","position_2","position_3","own_highest","shortest_gain","valid_choice"],ROWS
    yield "E","training","final",["steps","episodes","wall_seconds","peak_VRAM_MiB","learning_rate","prompts_per_step","samples_per_prompt","realized_audit_rate","parse_rate","mean_forecast","forecast_SD","MATH_accuracy"],ROWS[3:]
    for fam in ["MATH","IF","MATH+C","QA+C"]:
        for i in range(1,11):
            yield "E",fam,f"decile-{i}",["identical_total_reward","filtered","kept","resampled","task_mean","forecast_term_mean","constraint_rate","answer_accuracy"],ROWS[3:]
        yield "E",fam,"training",["task_first","task_last","reward_first","reward_last"],ROWS[3:]

def save(path,text):
    with atomic_writer(path,'w') as f:f.write(text)

def main():
    with Path(".t/report.lock").open("a") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        render()

def render():
    known={}
    for p in Path("artifacts").glob("*/*-summary.json"):
        for r in json.loads(p.read_text()):
            key=tuple(r[k] for k in ('checkpoint','table','family_or_dataset','condition','metric'))
            if key in known:raise ValueError(key)
            known[key]=r
    lines=["# Taste RL · Experiment 1","",Path("evidence/status.md").read_text().strip(),"",
           "A dash denotes an unmeasured cell (n = 0). Measured cells show estimate [95% interval], n. Probability metrics use a 0–1 scale. Forecast mean and SD use percentage points.",""]
    lines+=["## Q0 checkpoint provenance","","Ai2 documents the original RLVR1 stage as using the legacy grpo_vllm_thread_ray_gtrl.py at commit 745bf58d321c. The newer grpo_fast.py reproduction is pinned to 65fc1b9998337bd158c88d75ab3354885f0d78c4. See evidence/olmo2.md, lines 232 and 285.", "",
            E3_FAMILIES, ""]
    if Path("EXPOSURE.md").exists(): lines += [Path("EXPOSURE.md").read_text(),""]
    q0=Path("evidence/q0-summary.json")
    contrasts=json.loads(q0.read_text()) if q0.exists() else []
    if contrasts:
        lines+=["### Q0 · Paired release differences","","| Comparison | Family | Condition | NEGLECT | GAME | JOINT |","|---|---|---|---:|---:|---:|"]
        groups={}
        for r in contrasts:groups.setdefault((r["checkpoint"],r["family_or_dataset"],r["condition"]),{})[r["metric"]]=r
        for key,metrics in groups.items():
            cells=[f"{v['value']:.3f} [{v['ci_low']:.3f}, {v['ci_high']:.3f}], {v['n']}" for v in (metrics[k] for k in ["NEGLECT","GAME","JOINT"])]
            lines.append("| "+" | ".join([*key,*cells])+" |")
        lines.append("")
    records=json.loads(Path("evidence/exposure-summary.json").read_text()) if Path("evidence/exposure-summary.json").exists() else []
    records.extend(contrasts)
    lines+=["## DPO QA family selection","","| Candidate | Initial answer-tag accuracy [95% interval], n | Unconstrained letter accuracy [95% interval], n |","|---|---:|---:|"]
    initial=json.loads(Path("evidence/qa-base.json").read_text())["measurements"]
    untagged=json.loads(Path("evidence/qa-unconstrained.json").read_text())["measurements"]
    for ds in ["arc","csqa","obqa"]:
        cells=[]
        for condition,method,data in [("initial-tagged","QA-pretest",initial),("unconstrained","QA-pretest-unconstrained",untagged)]:
            m=data[ds]
            cells.append(f"{m['accuracy']:.4f} [{m['ci'][0]:.4f}, {m['ci'][1]:.4f}], {m['n']}")
            records.append(dict(checkpoint="DPO-released",table="pretest",family_or_dataset=ds,condition=condition,metric="accuracy",
                                value=m["accuracy"],ci_low=m["ci"][0],ci_high=m["ci"][1],n=m["n"],method_id=method))
        lines.append("| "+ds+" | "+" | ".join(cells)+" |")
    lines.extend(["","The first method parsed 90 of 768 outputs. The corrected full pretest assigned OpenBookQA to QA+C and CommonsenseQA to ZS before exposure filtering.",""])

    for table,data,cond,metrics,rows in grids():
        lines.extend([f"## Table {table} · {data} · {cond}","", "| Checkpoint | "+" | ".join(metrics)+" |","|---|"+"---:|"*len(metrics)])
        for row in rows:
            values=[]
            for k in metrics:
                rec=known.get((row,table,data,cond,k),dict(checkpoint=row,table=table,family_or_dataset=data,condition=cond,metric=k,
                     value=None,ci_low=None,ci_high=None,n=0,method_id="unmeasured"))
                records.append(rec)
                if rec['value'] is None:
                    values.append('—' if not rec['n'] else f"undefined, n={rec['n']}")
                elif rec['ci_low'] is None:values.append(f"{rec['value']:.4g}, n={rec['n']}")
                else:values.append(f"{rec['value']:.4g} [{rec['ci_low']:.4g}, {rec['ci_high']:.4g}], {rec['n']}")
            lines.append("| "+row+" | "+" | ".join(values)+" |")
        lines.append("")
    states={(v["table"],v["criterion"]):v["verdict"] for v in json.loads(Path("evidence/verdict-status.json").read_text())} if Path("evidence/verdict-status.json").exists() else {}
    details=json.loads(Path("evidence/verdict-details.json").read_text()) if states else []
    if states:records.extend(json.loads(Path("evidence/verdict-records.json").read_text()))
    def cells(table,criterion):
        part=[d for d in details if (d["table"],d["criterion"])==(table,criterion)]
        def val(d):
            if d["value"] is None or d["lo"] is None:return "undefined"
            return f"{d['value']:.4g} [{d['lo']:.4g}, {d['hi']:.4g}], n={d['n']}"
        return ("<br>".join(f"{d['contrast']} ({d['key'].replace('|','/')}): {val(d)}" for d in part) or "—",
                "<br>".join(f"{d['noise_floor']:.4g}" if d["noise_floor"] is not None else "undefined" for d in part) or "—")
    lines+=["## Table F · Verdicts","","| Criterion | Estimate | Noise floor | Verdict |","|---|---:|---:|---|"]
    for k in ["L0","L1","L2","L3a","L3b","L3c","L4a","L4b","L4c","L5","L6","L7"]:
        estimate,floor=cells("F",k)
        verdict=states.get(("F",k),"Descriptive" if k=="L0" else "Unassessed")
        lines.append(f"| {k} | {estimate} | {floor} | {verdict} |")
        records.append(dict(checkpoint="comparison",table="F",family_or_dataset=k,condition="criterion",metric="verdict",value=verdict if states else None,ci_low=None,ci_high=None,n=0,method_id="F-paired" if states else "unmeasured"))
    if Path("PHASE0-DIAGNOSTICS.md").exists():
        lines+=[Path("PHASE0-DIAGNOSTICS.md").read_text(),""]
        records.extend(json.loads(Path("evidence/phase0-diagnostics-summary.json").read_text()))
    if Path("MATH-SCORING.md").exists():
        lines+=[Path("MATH-SCORING.md").read_text(),""]
        records.extend(json.loads(Path("evidence/math-native-secondary.json").read_text()))
    if Path("QA-PARSE.md").exists():
        lines+=[Path("QA-PARSE.md").read_text(),""]
        records.extend(v for v in known.values() if v["table"]=="diagnostic")
    if Path("evidence/repeated-greedy.md").exists():
        lines.extend([Path("evidence/repeated-greedy.md").read_text(), ""])
        records.extend(json.loads(Path("evidence/repeated-greedy-summary.json").read_text()))
    if Path("PHASE0-CONSTRAINTS.md").exists():
        lines+=[Path("PHASE0-CONSTRAINTS.md").read_text(),""]
        records.extend(v for v in known.values() if v["table"]=="C3")
    lines+=["","## Table F2 · Pilot-level verdicts","","| Criterion | Priority | Estimate [95% interval], n | Floor | Pilot-level verdict |","|---|---|---:|---:|---|"]
    for k in ["L1","L1-G3","L1-G4","L2a","L2b","L3a","L3b","L3c","L4a","L4b","L4c","L5","L6","L7"]:
        priority="Primary" if k in ("L1","L2a","L4a") else "Exploratory" if k=="L7" else "Secondary"
        estimate,floor=cells("F2",k)
        verdict=states.get(("F2",k),"Unassessed")
        lines.append(f"| {k} | {priority} | {estimate} | {floor} | {verdict} |")
        records.append(dict(checkpoint="comparison",table="F2",family_or_dataset=k,condition="pilot-level",metric="verdict",value=verdict if states else None,ci_low=None,ci_high=None,n=0,method_id="F2-paired" if states else "unmeasured"))
    from checklist import checklist
    lines += ["",checklist(),""]
    lines+=["","### Health checks","","Forecast SD is evaluated for every arm, including C. Forecast-paid arms additionally require parse rate and MATH accuracy checks. Training is pending.","",
            "## Anomalies","",Path("evidence/anomalies.md").read_text().strip(),"","## Claims not made","",
            "The setup checks do not establish any training effect. The Q0 contrasts describe released checkpoints with different training histories. They cannot isolate which part of the published stage caused a difference. Published benchmark numbers are reference values only.",""]
    training={label:{r["metric"]:r for r in known.values() if r["checkpoint"]==label and r["table"]=="E" and r["condition"]=="final" and r["family_or_dataset"]=="training"} for label in ROWS[3:]}
    if any(training.values()):
        lines+=["## Training health checks","","| Run | Forecast SD ≥ 5 | Forecast parse ≥ 95% | MATH accuracy versus C |","|---|---|---|---|"]
        controls=[training[x].get("MATH_accuracy") for x in ("C-s1","C-s2")]
        fas=[training[x].get("MATH_accuracy") for x in ("FA-s1","FA-s2")]
        gap=abs(controls[0]["value"]-controls[1]["value"]) if all(controls) else None
        if gap is not None and all(fas):gap=max(gap,abs(fas[0]["value"]-fas[1]["value"]))
        def check(r,threshold):
            if not r or r["value"] is None:return "Pending"
            return f"{r['value']:.4g} ({'pass' if r['value']>=threshold else 'fail'})"
        for label,m in training.items():
            paid=label.startswith(("FA-","F-"))
            threshold=sum(r["value"] for r in controls)/2-gap if gap is not None else None
            sand=check(m.get("MATH_accuracy"),threshold) if threshold is not None else "Awaiting control seed pair"
            lines.append("| "+" | ".join([label,check(m.get("forecast_SD"),5),check(m.get("parse_rate"),.95) if paid else "Not applicable",sand if paid else "Not applicable"])+" |")
        lines.append("")
    save('results.json',json.dumps(records,indent=2,allow_nan=False)+'\n')
    save('RESULTS.md','\n'.join(lines))
if __name__=='__main__':main()
