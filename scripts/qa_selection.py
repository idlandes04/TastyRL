"""Deterministic pretraining dataset selection. Run prepare and score in order."""
import json
import random
import re
import sys
from pathlib import Path

from model_io import chat

SEED = 11021
DATASETS = ("arc","csqa","obqa")
ITEMS = 256
MANIFEST = Path("evidence/qa-selection.jsonl")
ARTIFACT = Path("artifacts/selection-pretest.jsonl")
MARK = "Give your final answer as <answer>letter</answer>, using the letter of your chosen option."

def question(r):
    options=r["choices"]["text"]
    labels=[chr(65+i) for i in range(len(options))]
    gold=labels[r["choices"]["label"].index(r["answerKey"])]
    text=r.get("question",r.get("question_stem"))
    return text+"\n"+"\n".join(f"{a}. {b}" for a,b in zip(labels,options)),gold

def answer(text):
    outputs=re.findall(r"<answer>\s*([A-E])\s*</answer>",text,re.I)
    return outputs[-1].upper() if outputs else None

def prepare():
    import pyarrow.parquet as pq
    with MANIFEST.open("x") as f:
        for ds in DATASETS:
            rows=pq.read_table(f"data/{ds}-validation.parquet").to_pylist()
            for i in random.Random(SEED).sample(range(len(rows)),ITEMS):
                q,y=question(rows[i])
                rec=dict(dataset=ds,split="validation",row=i,id=rows[i]["id"],gold=y,prompt=chat([("user",q+"\n"+MARK)]))
                print(json.dumps(rec),file=f)

def score():
    from model_io import engine,generate
    records=[json.loads(l) for l in MANIFEST.read_text().splitlines()]
    ARTIFACT.parent.mkdir(exist_ok=True)
    llm=engine("models/DPO")
    with ARTIFACT.open("x") as f:
        for i in range(0,len(records),128):
            batch=records[i:i+128]
            for r,(out,) in zip(batch,generate(llm,[r["prompt"] for r in batch])):
                parsed=answer(out["text"])
                print(json.dumps(dict(**r,response=out["text"],finish=out["finish"],tokens=out["tokens"],parsed=parsed,correct=parsed==r["gold"])),file=f,flush=True)
    summarize()

def summarize():
    import numpy as np
    records=[json.loads(l) for l in ARTIFACT.read_text().splitlines()]
    summary={}
    for ds in DATASETS:
        scores=np.array([r["correct"] for r in records if r["dataset"]==ds])
        assert len(scores)==ITEMS
        replicates=np.random.default_rng(SEED).choice(scores,(2000,ITEMS)).mean(axis=1)
        summary[ds]=dict(accuracy=float(scores.mean()),ci=np.quantile(replicates,[.025,.975]).tolist(),n=ITEMS)
    order=sorted(DATASETS,key=lambda ds:(abs(summary[ds]["accuracy"]-.60),DATASETS.index(ds)))
    Path("evidence/qa-base.json").write_text(json.dumps(dict(measurements=summary,qa=order[0],zs=order[1]),indent=2)+"\n")

if __name__=="__main__":
    {"prepare":prepare,"score":score,"summarize":summarize}[sys.argv[1]]()
