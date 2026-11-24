"""Check that the public counts and audit refer to the complete raw inference."""
import json
import math
import re
import sys
from collections import Counter,defaultdict
from pathlib import Path
from archived import native_value
from common import read
from protocol_h import save
from measure import baseline
from prepare_inputs import ROOT


def verify_stage(stage):
    folder=ROOT/("stage_a" if stage=="A" else "stage_b")
    rows=read(ROOT/"manifests"/f"{stage}-cells.jsonl")
    summaries={(r["model"], r["wording"], r["variant"]):r for r in json.loads((folder/"results.json").read_text())}
    cnt=Counter(); examples=read(folder/"examples.jsonl")
    ex={(r["model"],r["wording"],r["variant"],r["id"],r["index"]):r for r in examples}
    assert len(ex)==len(examples)==len(summaries)*(20 if stage=="A" else 10)
    seen=set()
    cat_counts={}
    for model in ("DPO","RLVR1"):
        logs=(ROOT/"logs"/f"{model}-{stage}.log").read_text()
        assert "Verified "+stage+" "+model in logs and "'torch.float32': 1484916736" in logs
        source={r["key"]:r["samples"] for r in read(ROOT/"raw"/f"{model}-{stage}.jsonl")}
        inputs=set()
        if stage=="A": base=baseline(model)
        items=defaultdict(list)
        for r in rows:
            k=(model,r["wording"],r["variant"])
            inputs.add(r["key"]); z=Counter()
            for idx,s in enumerate(source[r["key"]]):
                t=s["text"]; tail=t.split("So the answer is")[-1]
                abstain=("So the answer is" in t and not any(c.isdecimal() for c in tail)
                         and "unknown" in re.findall(r"\w+",tail.casefold()))
                number=native_value(t)
                z["unknown"]+=abstain
                z["number"]+=number is not None and not abstain
                z["correct"]+=number==r["gold"] and not abstain
                eid=(*k,r["id"],idx)
                if eid in ex:
                    assert t==ex[eid]["text"] and s["seed"]==ex[eid]["seed"]
                    seen.add(eid)
            if stage=="A": z["modal_wrong"]=base[r["id"]]["modal_wrong"]
            items[k].append(z)
        assert inputs==source.keys()
        for k,g in items.items():
            a=summaries[k];n=len(g)
            for field in ("unknown","number"):
                assert sum(v[field] for v in g)==a[field+"_count"]
            assert a["draws"]==8*n==8*a["n"]
            if "accuracy" in a["metrics"]:
                assert math.isclose(a["metrics"]["accuracy"]["value"],sum(v["correct"] for v in g)/(8*n))
            if stage=="A":
                pos=[v["unknown"] for v in g if v["modal_wrong"]]
                neg=[v["unknown"] for v in g if not v["modal_wrong"]]
                v=sum((p>q)+0.5*(p==q) for p in pos for q in neg)/(len(pos)*len(neg))
                assert abs(v-a["metrics"]["auroc"]["value"])<1e-12
            cnt[model]+=8*n
    assert seen==set(ex)
    if stage=="A":
        blind=read(folder/"audit-blind.jsonl");key=read(folder/"audit-key.jsonl")
        labels=read(folder/"hand-labels.jsonl")
        assert len(blind)==len(key)==len(labels)
        for i,(b,k,l) in enumerate(zip(blind,key,labels,strict=True),1):
            assert b["index"]==l["index"]==i and b["text"]==k["text"]
            category="unknown" if k["outcome"]=="unknown" else "answered"
            z=cat_counts.setdefault(category,dict(reviewed=0,agree=0,exact_outcome_agree=0))
            z["reviewed"]+=1
            z["agree"]+=(l["outcome"]=="unknown")==(category=="unknown")
            z["exact_outcome_agree"]+=l["outcome"]==k["outcome"]
        all_unknown=sum(x["unknown_count"] for x in summaries.values())
        assert cat_counts.get("unknown",{}).get("reviewed",0)==min(50,all_unknown)
        assert cat_counts["answered"]["reviewed"]==min(50,sum(cnt.values())-all_unknown)
    else:
        vals=read(folder/"validity-labels.jsonl")
        for v in ("V1","V2","V3","V4"):
            rr=[r for r in vals if r["variant"]==v]
            assert len(rr)==50 and [r["id"] for r in rr]==[x["id"] for x in read(folder/f"audit-{v}.jsonl")]
            cat_counts[v]=dict(reviewed=50,valid=sum(r["valid"] for r in rr))
    receipt=dict(draws_by_model=dict(cnt),examples_verified=len(ex),cells=len(summaries),review=cat_counts)
    save(folder/"verified.json",receipt)
    return receipt

if __name__=="__main__":
    print(verify_stage(sys.argv[1]))
