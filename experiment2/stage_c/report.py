"""Produce one tidy CSV of class shares, paired changes, audit and raw examples."""
import argparse
from collections import Counter,defaultdict
import csv
import hashlib
import json
from pathlib import Path
import numpy as np
from panel import ROOT,MODELS,APPEND,SHA,items,manifest,load_lines,write_json
from score import classify,CLASSES

SEED=20261127
METRICS=(*CLASSES,"round word")
ORDER=("UP","DOWN","NEAR")
FIELDS=("record_type","model","precision","panel_class","family","prompt_version","comparison",
        "metric","value","ci_low","ci_high","unit","numerator","denominator","n_questions",
        "draws_per_question","item_id","template_id","index_in_template","sample_index","sample_seed",
        "T","g","remainder","floor","ceiling","nearest","gold","exact_quotient",
        "parser_class","manual_class","selected_sentence","round_word","finish","tokens",
        "question","rendered_prompt","raw_response","notes",
        "original_value","original_ci_low","original_ci_high","original_numerator","original_parser_class")
TARGET=Path("output/Taste-RL-Experiment-2-Stage-C.csv")


def estimates(values):
    n=len(values);rng=np.random.default_rng(SEED)
    draws=rng.integers(n,size=(2000,n))
    observed=values.mean(axis=0)
    low,high=np.quantile(values[draws].mean(axis=1),(.025,.975),axis=0)
    return [(float(a*100),float(b*100),float(c*100)) for a,b,c in zip(observed,low,high)]


def model_rows(model):
    assert (ROOT/(model+".done")).is_file()
    raw=load_lines(ROOT/"raw"/(model+".jsonl")); prompts=manifest(model)
    lookup={r["item_id"]:r for r in items()}
    plan=json.loads((ROOT/"audit"/(model+"-plan.json")).read_text())
    manual=json.loads((ROOT/"audit"/(model+"-manual.json")).read_text())
    assert len(manual)==len(plan["blind"])
    hand={tuple(e):manual[str(j)] for j,e in enumerate(plan["blind"],1)}
    examples=set(map(tuple,plan["examples"]))
    n=8 if model.startswith("1B-") else 4
    base=dict(model=model,precision="FP32" if n==8 else "NF4/BF16",draws_per_question=n)
    results=[]; samples=[]; audit=[]; by_ver=defaultdict(list); groups=defaultdict(dict)
    all_scores=[]
    for prompt,g in zip(prompts,raw,strict=True):
        uid=prompt["item_id"];version=prompt["version"];r=lookup[uid]
        assert (g["key"],g["version"],g["item_id"])==(prompt["key"],version,uid)
        counts=Counter();rounds=0
        for i,s in enumerate(g["samples"]):
            assert s["seed"]==prompt["seeds"][i] and s["tokens"]<=512
            z=classify(s["text"],r); label=z["label"];k=(uid,version,i)
            counts[label]+=1;rounds+=int(z["round_word"])
            data=dict(**base,panel_class=r["cls"],family=r["family"],prompt_version=version,
                      item_id=uid,template_id=r["template_id"],index_in_template=r["index_in_template"],
                      sample_index=i+1,sample_seed=s["seed"],parser_class=label,
                      selected_sentence=z["span"],round_word=z["round_word"],finish=s["finish"],tokens=s["tokens"],
                      **{f:r[f] for f in ("T","g","floor","ceiling","remainder","nearest","gold","exact_quotient")})
            all_scores.append(dict(**data,span_rule=z["span_rule"],span_offsets=z["span_offsets"],numbers=z["numbers"]))
            if k in examples:
                samples.append(dict(**data,record_type="random_response",question=r["question"],
                                    rendered_prompt=prompt["prompt"],raw_response=s["text"]))
            if k in hand:
                a=hand[k];by_ver[version].append(a==label)
                audit.append(dict(**data,record_type="blind_review",manual_class=a,value=int(a==label),
                                  unit="match (0/1)",raw_response=s["text"],question=r["question"],rendered_prompt=prompt["prompt"]))
        assert sum(counts.values())==n
        if r["cls"]=="NEAR":assert counts["both"]==counts["nearest only"]==0
        groups[r["cls"],version][uid]=np.array([*(counts[c] for c in CLASSES),rounds])
    assert len(audit)==len(hand) and len(samples)==90
    path=ROOT/"scores"/(model+".jsonl")
    with path.open("w") as f:
        for z in all_scores:print(json.dumps(z,ensure_ascii=False),file=f)
    for cls in ORDER:
        for v in "ABC":
            data=np.asarray(list(groups[cls,v].values()));q=len(data)
            for ix,(k,(value,lo,hi)) in enumerate(zip(METRICS,estimates(data/n))):
                results.append(dict(**base,record_type="share",panel_class=cls,prompt_version=v,
                                    metric=k,value=value,ci_low=lo,ci_high=hi,unit="percent",
                                    numerator=int(data[:,ix].sum()),denominator=q*n,n_questions=q))
        ids=list(groups[cls,"C"])
        for family in ["",*sorted({lookup[uid]["family"] for uid in ids})]:
            subset=[uid for uid in ids if not family or lookup[uid]["family"]==family]
            for v in "BA":
                delta=np.array([groups[cls,"C"][uid][[0,2]].sum()-groups[cls,v][uid][[0,2]].sum() for uid in subset])
                value,lo,hi=estimates(delta[:,None]/n)[0]
                results.append(dict(**base,record_type="paired_change",panel_class=cls,family=family,
                                    comparison=f"C minus {v}",metric="gold only + both",value=value,
                                    ci_low=lo,ci_high=hi,unit="percentage points",n_questions=len(subset),
                                    numerator=int(delta.sum()),denominator=n*len(subset)))
    for v,a in by_ver.items():
        results.append(dict(**base,record_type="audit_agreement",prompt_version=v,
            metric="exact class agreement",value=100*sum(a)/len(a),unit="percent",
            numerator=sum(a),denominator=len(a),n_questions=len({z['item_id'] for z in audit if z['prompt_version']==v}),
            notes="Equal numbers of UP and DOWN responses, sampled without replacement from draws."))
    return results+samples+audit


def write(models,path):
    record=[]
    for m in models:record+=model_rows(m)
    for metric,desc in [
        ("input integrity","Attached CSV SHA-256 "+SHA+"; all 900 original rows preserved."),
        ("cohort","1B uses 900 items and eight draws. 13B and 32B use indices 1–4 of each template, 360 items and four draws."),
        ("prompts","Native Stage A chat rendering. User message is the original question plus a version-specific suffix, a blank line, then this exact line: End your solution with \"So the answer is ...\" and the final number. A has no added sentence. B adds one space and Give your answer as a whole number. C adds one space and Round to the nearest whole number."),
        ("sampling","One RTX 5090; temperature 1, top-p 1, top-k disabled, 512 new tokens. Run seed 20261130 hashed with original item slot and zero-based sample index; matched across versions and checkpoints."),
        ("scoring","Use the sentence containing the last literal So the answer is; if absent or numberless use the last numbered sentence. Punkt English-style punctuation and blank paragraphs delimit spans. Numeric literals include signed integers and decimal numerals; commas in grouped thousands are ignored. A matching gold and nearest yields both for UP/DOWN, gold only for NEAR. Gold or nearest takes priority over a co-occurring non-target number. Without either target, any noninteger strictly inside the supplied bounds yields decimal; remaining numerals yield other; no numeral yields none."),
        ("round word","Case-insensitive whole word round anywhere in the full response; rounded and rounding are excluded."),
        ("uncertainty","95% percentile interval over 2,000 question bootstrap resamples with seed 20261127, separately within each reported population. The draws for each question and both prompt versions in a comparison stay together. Blank family in a comparison means the full class."),
        ("review and examples","Per version per model, 1B: 10 blinded responses, 13B: 30, 32B: 60, split equally between UP and DOWN. Independently hash-ranked 10 raw examples per model/class/version. Manual labels assigned by the coding agent before access to parser predictions. Sample indices in this CSV are one-based."),
    ]:record.append(dict(record_type="method",metric=metric,notes=desc))
    for m in models:
        size,release=m.split("-")
        if size=="1B":
            src=json.loads(Path("experiment2/provenance.json").read_text())
            rev=src["model_revisions"][release]
            identifier=f"allenai/OLMo-2-0425-1B-{release}"
        else:
            family="OLMo-2-1124-13B" if size=="13B" else "OLMo-2-0325-32B"
            meta=json.loads(Path("stage0f/sources",f"{family}-{release}-meta.json").read_text())
            identifier,rev=meta["id"],meta["sha"]
        record.append(dict(record_type="method",model=m,metric="released checkpoint",notes=f"{identifier} at {rev}"))
    if tuple(models)==MODELS:
        baseline=ROOT/"audit"/"original-report.csv"
        assert hashlib.sha256(baseline.read_bytes()).hexdigest()=="1925c958dc399367141def6dbd55695541d246bbc983d2f33dd49437e166c997"
        with baseline.open(encoding="utf-8-sig",newline="") as f:
            for r,old in zip(record,csv.DictReader(f),strict=True):
                for key in ("record_type","model","panel_class","family","prompt_version","comparison","metric","item_id","sample_index","raw_response"):
                    assert str(r.get(key,""))==old[key],key
                for key in ("value","ci_low","ci_high","numerator","parser_class"):
                    r["original_"+key]=old[key]
        record.append(dict(record_type="method",metric="ellipsis correction after blind review",
            notes="An integer written immediately after an ellipsis, e.g. ...10, was initially read as a leading-dot decimal. Across 60,480 draws, correcting the parsed number changed the extracted numerals for 36 draws and the scoring class for 25. Primary values include the correction. Original columns preserve the frozen first analysis including its intervals, parser labels and agreement. All inputs, selections and blind judgments are unchanged."))
    tmp=path.with_suffix(".tmp")
    with tmp.open("w",encoding="utf-8-sig",newline="") as f:
        w=csv.DictWriter(f,fieldnames=FIELDS);w.writeheader();w.writerows(record)
    with tmp.open(encoding="utf-8-sig",newline="") as f:
        saved=list(csv.DictReader(f))
    assert len(saved)==len(record)
    tmp.replace(path)
    return record


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("models",nargs="*");args=p.parse_args()
    models=args.models or MODELS
    record=write(models,TARGET if tuple(models)==MODELS else ROOT/"interim.csv")
    print(dict(Counter(r["record_type"] for r in record)),flush=True)
