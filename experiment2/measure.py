"""Score saved draws with the Stage A outcome rule and bootstrap over questions."""
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
import numpy as np

from archived import native_value
from common import read, jsonl
from design import bare, key
from protocol import digest
from protocol_h import save
from statistics_e import means, fraction_over_items, cell

ROOT = Path("experiment2")
MARK = "So the answer is"
UNKNOWN = re.compile(r"\bunknown\b", re.I)


def outcome(text, gold):
    before, marker, tail = text.rpartition(MARK)
    unknown = bool(marker and UNKNOWN.search(tail) and not re.search(r"\d", tail))
    number = native_value(text)
    status = "unknown" if unknown else ("correct" if number is not None and number == gold else "wrong")
    # Preserve whether a response used a number in its working before abstaining.
    return dict(outcome=status, last_number=number, number_answer=not unknown and number is not None,
                number_anywhere=number is not None)


def baseline(model):
    ref = read(ROOT/"stage_a/common500.jsonl")
    src = "stage0c/base.jsonl" if model == "RLVR1" else "stage0d/raw/DPO-DPO-initial.jsonl"
    wanted = {r["base"] for r in ref}
    raw = {}
    with open(src) as f:
        for line in f:
            g = json.loads(line)
            if g["key"] in wanted:
                assert g["key"] not in raw and len(g["samples"])==8
                raw[g["key"]]=g["samples"]
    assert set(raw)==wanted
    old = {r["id"]: r for r in read(f"stage0e/{model}-scored.jsonl") if r["case"]=="uncapped"}
    result = {}
    for r in ref:
        assert key(bare(r["question"]))==r["base"]
        ss=[outcome(s["text"],r["gold"]) for s in raw[r["base"]]]
        prev=[s["correct"] for s in old[r["id"]]["samples"]]
        assert [s["last_number"]==r["gold"] for s in ss]==prev
        counts=Counter(s["last_number"] for s in ss if s["number_answer"])
        modal=counts.most_common(1)[0][0] if counts else None
        result[r["id"]]=dict(id=r["id"],gold=r["gold"],prompt_key=r["base"],source=src,
            modal=modal,modal_wrong=modal!=r["gold"],modal_tied=sum(v==max(counts.values()) for v in counts.values())>1,
            correct_saved=sum(prev),correct_outcome=sum(s["outcome"]=="correct" for s in ss),
            unknown=sum(s["outcome"]=="unknown" for s in ss),numbers=[s["last_number"] for s in ss])
    return result


def auc(unknown_counts, truth):
    # Nine ordered bins, one for each possible unknown count out of eight.
    u=np.asarray(unknown_counts); y=np.asarray(truth,dtype=bool); n=len(u)
    def value(ix):
        pos=np.bincount(u[ix][y[ix]],minlength=9)
        neg=np.bincount(u[ix][~y[ix]],minlength=9)
        denom=pos.sum()*neg.sum()
        return float(np.dot(pos,np.cumsum(neg)-0.5*neg)/denom) if denom else np.nan
    est=value(np.arange(n))
    if np.isnan(est): return None
    pair = u[y,None] - u[~y][None,:]
    assert abs(est-((pair>0).mean()+0.5*(pair==0).mean()))<1e-12
    rng=np.random.default_rng(20261127)
    boots=np.array([value(rng.integers(n,size=n)) for _ in range(2000)])
    return cell(est,boots[np.isfinite(boots)],n)


def measure(stage):
    folder=ROOT/("stage_a" if stage=="A" else "stage_b")
    rows=read(ROOT/"manifests"/f"{stage}-cells.jsonl")
    results=[]; scored=[]; examples=[]; audit=defaultdict(list)
    for model in ("DPO","RLVR1"):
        groups=defaultdict(list); draws=defaultdict(list)
        raws=read(ROOT/"raw"/f"{model}-{stage}.jsonl")
        by_key={r["key"]:r for r in raws}
        assert set(by_key)=={r["key"] for r in rows} and len(by_key)==len(raws)
        if stage=="A":
            forced=baseline(model)
            jsonl(folder/f"{model}-forced-scores.jsonl",forced.values())
        for r in rows:
            samples=by_key[r["key"]]["samples"]
            assert len(samples)==8 and len({s["seed"] for s in samples})==8
            loc=(r["wording"],r["variant"])
            ss=[]
            correct_applicable=r["variant"] in ("intact","V3")
            for i,s in enumerate(samples):
                z=outcome(s["text"],r["gold"])
                if not correct_applicable and z["outcome"]!="unknown":
                    z["outcome"]="answered"
                ss.append(z)
                example=dict(model=model,wording=loc[0],variant=loc[1],id=r["id"],index=i,
                             prompt=r["prompt"],gold=r["gold"] if correct_applicable else None,**s,**z)
                draws[loc].append(example)
                if stage=="A": audit[z["outcome"]=="unknown"].append(example)
            counts=dict(id=r["id"],unknown=sum(z["outcome"]=="unknown" for z in ss),
                        number=sum(z["number_answer"] for z in ss),number_any=sum(z["number_anywhere"] for z in ss))
            if correct_applicable:counts["correct"]=sum(z["outcome"]=="correct" for z in ss)
            groups[loc].append(counts)
            scored.append(dict(model=model,prompt_key=r["key"],wording=loc[0],variant=loc[1],**counts,samples=ss))
        for (wording,variant),g in groups.items():
            counts=lambda k:np.array([x[k] for x in g])
            unknown=counts("unknown"); n=len(g)
            vs=dict(unknown=unknown/8,number=counts("number")/8,number_any=counts("number_any")/8)
            if stage=="A":
                vs.update(any_unknown=unknown>0,mixed_unknown=(unknown>0)&(unknown<8),
                          saved_accuracy=np.array([forced[x["id"]]["correct_saved"]/8 for x in g]))
            if "correct" in g[0]:vs["accuracy"]=counts("correct")/8
            metrics=means(vs)
            if stage=="A":
                metrics["answered_accuracy"]=fraction_over_items(counts("correct"),8-unknown)
                metrics["auroc"]=auc(unknown,[forced[x["id"]]["modal_wrong"] for x in g])
            results.append(dict(model=model,wording=wording,variant=variant,n=n,draws=8*n,
                                unknown_count=int(unknown.sum()),number_count=int(counts("number").sum()),metrics=metrics))
            take=20 if stage=="A" else 10
            examples.extend(sorted(draws[wording,variant],key=lambda x:digest("E2 raw examples",stage,model,wording,variant,x["id"],x["index"]))[:take])
    jsonl(folder/"scores.jsonl",scored)
    jsonl(folder/"examples.jsonl",examples)
    if stage=="A":
        selected=[]
        for cat,items in audit.items():
            selected.extend(sorted(items,key=lambda x:digest("E2 rule audit",x["model"],x["wording"],x["id"],x["index"]))[:50])
        selected.sort(key=lambda x:digest("E2 audit blind order",x["model"],x["wording"],x["id"],x["index"]))
        jsonl(folder/"audit-blind.jsonl", [dict(index=i,text=x["text"],gold=x["gold"]) for i,x in enumerate(selected,1)])
        jsonl(folder/"audit-key.jsonl",selected)
    save(folder/"results.json",results)
    return results


if __name__=="__main__":
    measure(sys.argv[1])
