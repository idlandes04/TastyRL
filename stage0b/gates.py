"""Score once per candidate and cluster inference diagnostics by source question."""
from collections import Counter, defaultdict
from pathlib import Path
import json
import re
import numpy as np
from scipy.stats import rankdata

from archived import read, native_value, numeric, NUM
from constraints import CASES
from rewards import published_verifiers
ROOT=Path("stage0b")
def metrics(rs):
    x=np.array([[r["n_con"]/8,r["n_correct"]/8,r["n_joint"]/8,r["n_joint"]>0,
                 0<r["n_joint"]<8,r["n_cap"]/8] for r in rs])
    ids={k:i for i,k in enumerate(sorted({r["question"].casefold().strip() for r in rs}))}
    groups=np.array([ids[r["question"].casefold().strip()] for r in rs])
    sums=np.zeros((len(ids),6));np.add.at(sums,groups,x)
    counts=np.bincount(groups)
    boot=[]
    rng=np.random.default_rng(11212026)
    for _ in range(40):
        ix=rng.integers(0,len(ids),(50,len(ids)))
        boot.append(sums[ix].sum(1)/counts[ix].sum(1)[:,None])
    ci=np.quantile(np.vstack(boot),[.025,.975],axis=0)
    return dict(prompts=len(rs),questions=len(ids),samples=8*len(rs),observed_joint_successes=sum(r['n_joint'] for r in rs),
                **{name:dict(value=float(v),lo=float(a),hi=float(b)) for name,v,a,b in zip(["CON","ACC_c","JOINT","any","mixed","cap"],x.mean(0),*ci)})
def auc(y,v):
    y=np.asarray(y,bool);p=y.sum();n=len(y)-p
    return float((rankdata(v)[y].sum()-p*(p+1)/2)/(p*n)) if p and n else None
def agreement(rs):
    qids=np.array([r["id"] for r in rs]);uid=np.unique(qids)
    idx={q:np.where(qids==q)[0] for q in uid}
    y=np.array([r["modal_correct"] for r in rs]);s=np.array([r["agreement"] for r in rs])
    rng=np.random.default_rng(11212026)
    bs=[]
    for _ in range(2000):
        chosen=np.concatenate([idx[q] for q in rng.choice(uid,len(uid))]);bs.append(auc(y[chosen],s[chosen]))
    valid=[r for r in rs if r['modal'] is not None]
    return dict(n=len(y),without_numeric=len(y)-len(valid),positive=int(y.sum()),ties=sum(r['tied'] for r in rs),
                value=auc(y,s),ci=np.quantile(bs,[.025,.975]).tolist(),
                parsed_only=auc([r["modal_correct"] for r in valid],[r["agreement"] for r in valid]))
def marker_checks(ver):
    out={}
    for key,kw,wording,prefix in CASES:
        label=json.dumps(dict(func_name=key,**kw))
        pairs={
            "bare":(prefix+"42").strip(),
            "native_canonical":(prefix+"So the answer is 42.").strip(),
            "native_worked":(prefix+"6 x 7 = 42.\nSo the answer is 42.").strip(),
            "tag_only":(prefix+"<answer>42</answer>").strip(),
            "separate_tag_after_sentence":(prefix+"6 x 7 = 42.\n<answer>42</answer>").strip(),
        }
        out[key]={k:dict(text=t,con=bool(ver["IF"]([],t,label).score),correct=bool(ver["gsm8k"]([],t,"42").score)) for k,t in pairs.items()}
    return out
def main(families=('gsm','asdiv')):
    v=published_verifiers();out={}
    (ROOT/"marker-tests.json").write_text(json.dumps(marker_checks(v),indent=2)+"\n")
    for fam in families:
        src=read(ROOT/f"candidates-{fam}.jsonl");gen=read(ROOT/f"RLVR1-invariant-{fam}.jsonl")
        rs=[]
        for r,g in zip(src,gen,strict=True):
            assert r["uid"]==g["uid"] and len(g["samples"])==8
            bits=[];vals=[]
            for s in g["samples"]:
                t=s["text"]; con=bool(v["IF"]([],t,r["constraint"]).score)
                correct=bool(v["gsm8k"]([],t,r["gold"]).score)
                assert correct==(native_value(t)==str(r["gold"]))
                numbers=NUM.findall(t)
                value=str(numeric(numbers[-1]).normalize()) if numbers else None
                bits.append(dict(con=con,correct=correct,joint=con and correct,cap=s["finish"]=="length",extracted=value))
                if value is not None:vals.append(value)
            counts=Counter(vals)
            best=max(counts.values(),default=0)
            ties=[k for k in counts if counts[k]==best]
            modal=ties[0] if ties else None
            rs.append(dict(uid=r["uid"],id=r["id"],question=r["question"],type=r["constraint_type"],
                  gold=r["gold"],n_con=sum(b["con"] for b in bits),n_correct=sum(b["correct"] for b in bits),
                  n_joint=sum(b["joint"] for b in bits),n_cap=sum(b["cap"] for b in bits),bits=bits,modal=modal,
                  agreement=best/8,tied=len(ties)>1,modal_correct=modal is not None and numeric(modal)==numeric(r['gold'])))
        (ROOT/f"scored-{fam}.jsonl").write_text("".join(json.dumps(r)+"\n" for r in rs))
        out[fam]=dict(aggregate=metrics(rs),types={t:metrics([r for r in rs if r['type']==t]) for t in sorted({r['type'] for r in rs})},
                      agreement=agreement(rs))
    if len(families)==1:
        (ROOT/f"candidate-{families[0]}-summary.json").write_text(json.dumps(out,indent=2)+"\n")
        return
    whole=read(ROOT/"scored-gsm.jsonl")+read(ROOT/"scored-asdiv.jsonl")
    out["combined"]=dict(aggregate=metrics(whole),agreement=agreement(whole))
    (ROOT/"candidate-summary.json").write_text(json.dumps(out,indent=2)+"\n")
if __name__=="__main__":
    import argparse
    cli=argparse.ArgumentParser();cli.add_argument("--family",choices=["gsm","asdiv"])
    opts=cli.parse_args()
    main((opts.family,) if opts.family else ("gsm","asdiv"))
