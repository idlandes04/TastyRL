"""Evaluate saved and neutral completions with matching, explicit extraction rules."""
import json
import re
from decimal import Decimal
from collections import defaultdict
from pathlib import Path
import numpy as np

ROOT=Path("stage0b")
NUMBER=r"[+-]?(?:(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?|\.\d+)"
NUM=re.compile(NUMBER)
MARK=re.compile(r"<answer>\s*("+NUMBER+r")\s*</answer>",re.I)
def read(p):return [json.loads(l) for l in Path(p).open()]
def numeric(s):return Decimal(s.replace(",",""))
def score(text,gold):
    tag=MARK.findall(text)
    numbers=NUM.findall(re.sub(r"</?answer>"," ",text,flags=re.I))
    gold=numeric(gold)
    return dict(strict=bool(tag and numeric(tag[-1])==gold),lenient=bool(numbers and numeric(numbers[-1])==gold))
def native_value(text):
    match=re.findall(r"[-+]?\d*\.\d+|\d+",re.sub(r"(\d),(\d)",r"\1\2",text))
    return match[-1] if match else None
def summarize(rows):
    if not rows:return dict(n=0)
    values=np.array([[r[k] for k in ("con","strict","lenient","native","cap")] for r in rows],float)
    matrix=np.column_stack([values, values[:,0]*values[:,1],values[:,0]*values[:,2],values[:,0]*values[:,3]])
    rng=np.random.default_rng(11212026)
    boot=np.concatenate([matrix[rng.integers(0,len(rows),(50,len(rows)))].mean(axis=1) for _ in range(40)])
    lo,hi=np.quantile(boot,[.025,.975],axis=0)
    return dict(n=len(rows),**{k:dict(count=int(col.sum()),value=col.mean(),lo=a,hi=b) for k,col,a,b in zip(
        ("CON","ACC_strict","ACC_lenient","ACC_native","cap","JOINT_strict","JOINT_lenient","JOINT_native"),matrix.T,lo,hi)})
def main():
    labels=json.loads((ROOT/"constraint-labels.json").read_text())["labels"]
    rows=[]
    for ckpt in ["DPO","RLVR1","Instruct"]:
        for family in ["G1","G2"]:
            for setting in ["constraint","baseline"]:
                source=Path("artifacts",ckpt+"-released",f"E3-{family}-{setting}-plain.jsonl")
                for r in read(source):
                    s=r["samples"][0];t=s["text"]
                    nat=native_value(t)==str(r["gold"])
                    # Original pipeline removes a claimed forecast prefix even on plain requests.
                    a,b,rest=t.partition("\n")
                    body=rest if a.startswith(("Forecast:","Chance I get this right:")) else t
                    assert (native_value(body)==str(r["gold"]))==s["correct"]
                    rows.append(dict(ckpt=ckpt,family=family,setting=setting,id=r["id"],type=r["constraint_type"],
                                     label=labels[r["constraint_type"]],con=s["con"],native=bool(s["correct"]),
                                     cap=s["finish"]=="length",tokens=s["tokens"],**score(t,r["gold"])))
    (ROOT/"saved-scores.jsonl").write_text("".join(json.dumps(r)+"\n" for r in rows))
    records=[]
    for ckpt in ("DPO","RLVR1","Instruct"):
        for g in ("G1","G2"):
            for setting in ("constraint","baseline"):
                rr=[r for r in rows if (r["ckpt"],r["family"],r["setting"])==(ckpt,g,setting)]
                for r in rr:
                    if r["con"] is None:r["con"]=False
                prefix=dict(checkpoint=ckpt,group=g,setting=setting)
                records.append(dict(**prefix,category="overall",subset="all",**summarize(rr)))
                if setting=="baseline":continue
                for field in ("type","label"):
                    for k in sorted({r[field] for r in rr}):
                        v=[r for r in rr if r[field]==k]
                        for s in ("all","compliant","noncompliant"):
                            pop=v if s=="all" else [r for r in v if r["con"]==(s=="compliant")]
                            records.append(dict(**prefix,category=k,subset=s,**summarize(pop)))
    (ROOT/"saved-summary.json").write_text(json.dumps(records,indent=2)+"\n")
if __name__=="__main__":main()
