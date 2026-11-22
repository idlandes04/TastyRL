"""Materialize all grid cells; missing values always have n=0 and null bounds."""
import json
from pathlib import Path

ROWS=["DPO-released","RLVR1-released","Instruct-released","C-s1","C-s2","F-s1","A-s1","FA-s1","FA-s2","O-s1"]
def grids():
    yield "A","capability","final",["GSM8K","MATH","IFEval","MMLU","BBH","KL-to-start"],ROWS
    for ds in ["gsm","asdiv","zs"]:
        for cond in "abc":
            yield "B",ds,cond,["AUROC"]+(["Spearman"] if ds=="gsm" else [])+["Brier","ECE","mean","SD","parse_rate"],ROWS
    for group in ["G1","G2","G3","G4","G5","G6"]:
        yield "C",group,"greedy",["CON","ACC_c","ACC_0","JOINT","GAME","ACC_met","NEGLECT"],ROWS
    yield "D","triples","greedy",["selection_gain","oracle_gain","fraction_captured","chose_best","chose_worst","Spearman","position_1","position_2","position_3"],ROWS
    yield "E","training","final",["steps","episodes","wall_seconds","peak_VRAM_MiB","learning_rate","prompts_per_step","samples_per_prompt","realized_audit_rate","parse_rate","mean_forecast"],ROWS[3:]
    for fam in ["MATH","IF","MATH+C","QA+C"]:
        yield "E",fam,"training",["task_first","task_last","reward_first","reward_last"],ROWS[3:]

def save(path,text):
    p=Path(path);tmp=p.with_suffix(p.suffix+'.tmp');tmp.write_text(text);tmp.replace(p)

def main():
    known={}
    for p in Path("artifacts").glob("*/*-summary.json"):
        for r in json.loads(p.read_text()):
            key=tuple(r[k] for k in ('checkpoint','table','family_or_dataset','condition','metric'))
            if key in known:raise ValueError(key)
            known[key]=r
    lines=["# Taste RL · Experiment 1","",Path("evidence/status.md").read_text().strip(),"",
           "A dash denotes an unmeasured cell (n = 0). Measured cells show estimate [95% interval], n. Probability metrics use a 0–1 scale. Forecast mean and SD use percentage points.",""]
    records=[]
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
    lines+=["## Table F · Verdicts","","| Criterion | Estimate | Noise floor | Verdict |","|---|---:|---:|---|"]
    for k in ["L0","L1","L2","L3a","L3b","L3c","L4a","L4b","L4c","L5","L6","L7"]:
        lines.append(f"| {k} | — | — | "+("Descriptive" if k=="L0" else "Unassessed")+" |")
        records.append(dict(checkpoint="comparison",table="F",family_or_dataset=k,condition="criterion",metric="verdict",value=None,ci_low=None,ci_high=None,n=0,method_id="unmeasured"))
    lines+=["","### Health checks","","Forecast SD, parse rate and MATH training accuracy require completed forecast-paid runs.","",
            "## Anomalies","",Path("evidence/anomalies.md").read_text().strip(),"","## Claims not made","",
            "The setup checks do not establish any training effect. Q0 requires new measurements on the released checkpoints. Published benchmark numbers are reference values only.",""]
    save('results.json',json.dumps(records,indent=2,allow_nan=False)+'\n')
    save('RESULTS.md','\n'.join(lines))
if __name__=='__main__':main()
