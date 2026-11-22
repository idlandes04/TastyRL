import json
import sys
from pathlib import Path
import numpy as np
from atomic_io import json_write
from statistics_grid import resample

def summarize(label):
    folder=Path("artifacts",label)
    configs=[json.loads(s) for s in Path("manifests/e1-config.jsonl").read_text().splitlines()]
    primary={r["task_name"]:r.get("primary_metric") for r in configs}
    data={};out=[];reps={}
    for p in sorted((folder/"olmes").glob("task-*-predictions.jsonl")):
        task=p.name.split('-',2)[2].removesuffix('-predictions.jsonl')
        if task=="gsm8k":bench,key="GSM8K","exact_match"
        elif task=="ifeval":bench,key="IFEval","prompt_level_loose_acc"
        elif task.startswith("minerva_math_"):bench,key="MATH","exact_match"
        elif task.startswith("mmlu_"):bench,key="MMLU","acc_raw"
        elif task.startswith("bbh_"):bench,key="BBH","exact_match"
        else:raise ValueError(task)
        key=primary.get(task) or key
        rows=[json.loads(s) for s in p.read_text().splitlines()]
        data.setdefault(bench,[]).extend((task,r["doc_id"],float(r["metrics"][key])) for r in rows)
        if bench=="MATH":
            data.setdefault("MATH_flex",[]).extend((task,r["doc_id"],float(r["metrics"]["exact_match_flex"])) for r in rows)
    for bench,n in [('GSM8K',1319),('IFEval',541),('MATH',1000),('MATH_flex',1000),('MMLU',1000),('BBH',1000)]:
        if len(data.get(bench,[]))!=n:continue
        rows=sorted(data[bench]);assert len(set((t,i) for t,i,_ in rows))==n
        y=np.array([r[2] for r in rows]);a=resample(n,lambda ix:{bench:y[ix].mean(1)})[bench]
        reps[bench]=a;lo,hi=np.quantile(a[1:],[.025,.975])
        out.append(dict(checkpoint=label,table="A",family_or_dataset="capability",condition="final",metric=bench,value=a[0],ci_low=lo,ci_high=hi,n=n,method_id="A-"+bench))
    np.savez_compressed(folder/"e1-bootstrap.npz",**reps)
    json_write(folder/"e1-summary.json",out)
if __name__=='__main__':summarize(sys.argv[1])
