"""Verify CSV rows against archived draws, item membership, and paired resampling."""
import csv
from collections import Counter, defaultdict
import json
from pathlib import Path
import numpy as np
from panel import ROOT,SHA,MODELS,items,manifest,load_lines,write_json
from score import CLASSES,ROUND
from report import TARGET

def close(a,b):
    assert abs(float(a)-float(b))<1e-9,(a,b)

def main():
    with TARGET.open(encoding="utf-8-sig",newline="") as f: rows=list(csv.DictReader(f))
    counts=Counter(r["record_type"] for r in rows)
    assert counts["share"]==6*3*3*7 and counts["paired_change"]==6*(18+3)*2
    assert counts["random_response"]==540 and counts["blind_review"]==600 and counts["audit_agreement"]==18
    panel={r["item_id"]:r for r in items()}
    draws_per_model={}
    for model in MODELS:
        saved=load_lines(ROOT/"scores"/(model+".jsonl"))
        arc=load_lines(ROOT/"raw"/(model+".jsonl"))
        manifest_rows=manifest(model)
        nr=8 if model.startswith("1B-") else 4
        archive={}
        for r,a in zip(manifest_rows,arc,strict=True):
            assert a["key"]==r["key"] and [s["seed"] for s in a["samples"]]==r["seeds"]
            for i,s in enumerate(a["samples"],1):
                archive[(a["item_id"],a["version"],i)]=(s,r["prompt"])
        assert len(archive)==len(saved)==(21600 if nr==8 else 4320)
        draws_per_model[model]=len(archive)
        votes=defaultdict(Counter)
        for z in saved:
            k=z["item_id"],z["prompt_version"],z["sample_index"]
            s,_=archive[k]; assert len(z["numbers"])>0 or z["parser_class"]=="none"
            assert (z["span_offsets"] is None and not z["selected_sentence"]) or s["text"][slice(*z["span_offsets"])]==z["selected_sentence"]
            votes[k[:2]][z["parser_class"]]+=1
            votes[k[:2]]["round word"]+=bool(ROUND.search(s["text"]))
        scoped=[r for r in rows if r["model"]==model]
        for r in scoped:
            typ=r["record_type"];v=r["prompt_version"]
            if typ in ("blind_review","random_response"):
                s,p=archive[(r["item_id"],v,int(r["sample_index"]))]
                assert s["text"]==r["raw_response"] and p==r["rendered_prompt"]
                if typ=="blind_review":assert int(r["value"])==(r["manual_class"]==r["parser_class"])
            elif typ in ("share","paired_change"):
                ids=[q['item_id'] for q in panel.values() if q["cls"]==r["panel_class"] and
                     (nr==8 or int(q["index_in_template"])<=4) and (not r["family"] or q["family"]==r["family"])]
                if typ=="share":x=np.array([votes[i,v][r["metric"]] for i in ids])
                else:
                    def g(i,w):return votes[i,w]["gold only"]+votes[i,w]["both"]
                    w=r["comparison"][-1];x=np.array([g(i,"C")-g(i,w) for i in ids])
                assert int(r["n_questions"])==len(ids) and int(r["numerator"])==x.sum() and int(r["denominator"])==nr*len(ids)
                close(r["value"],100*x.sum()/(nr*len(ids)))
                rng=np.random.default_rng(20261127)
                boot=[]
                for _ in range(20):
                    ix=rng.integers(len(ids),size=(100,len(ids)))
                    boot.extend(x[ix].sum(1)*100/(len(ids)*nr))
                lo,hi=np.quantile(boot,[.025,.975]);close(r["ci_low"],lo);close(r["ci_high"],hi)
            elif typ=="audit_agreement":
                check=[a for a in scoped if a["record_type"]=="blind_review" and a["prompt_version"]==v]
                n={"1B":10,"13B":30,"32B":60}[model.split("-")[0]]
                assert Counter(a["panel_class"] for a in check)=={"UP":n//2,"DOWN":n//2}
                assert len(check)==int(r["denominator"]) and int(r["numerator"])==sum(int(a["value"]) for a in check)
    result=dict(input_sha256=SHA,csv_rows=dict(counts),draws_by_model=draws_per_model,total_draws=sum(draws_per_model.values()))
    write_json(ROOT/"verification.json",result)
    print(result)

if __name__=="__main__":main()
