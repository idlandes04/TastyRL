from pathlib import Path
import json
from collections import Counter
import numpy as np
from archived import read,score,native_value

ROOT=Path("stage0b")
def interval(a):
    v=np.array(a)
    rng=np.random.default_rng(11212026)
    samples=v[rng.integers(0,len(v),(2000,len(v)))].mean(1)
    return dict(n=len(v),value=float(v.mean()),count=float(v.sum()),ci=np.quantile(samples,[.025,.975]).tolist())
def repeats(label,mode,second="reverse"):
    src={r["uid"]:r for r in read(ROOT/"repeat-input.jsonl")}
    f,b=({r["uid"]:r["samples"][0] for r in read(ROOT/f"{label}-{mode}-{order}.jsonl")} for order in ("forward",second))
    assert f.keys()==b.keys() and len(f)==(1500 if mode=="invariant" else 144)
    out={}
    for group in ("G1","G3","G4"):
        ids=[k for k in f if src[k]["group"]==group]
        text=[f[k]["text"]!=b[k]["text"] for k in ids]
        correct=lambda z,k:native_value(z[k]["text"])==str(src[k]["gold"])
        differ=[correct(f,k)!=correct(b,k) for k in ids]
        out[group]=dict(text=interval(text),correctness=interval(differ))
    return out
def neutral(label):
    src=read(ROOT/"neutral-input.jsonl");out=read(ROOT/f"{label}-invariant-neutral.jsonl")
    assert len(src)==len(out)==1500
    by={}
    for r,s in zip(src,out,strict=True):
        assert r['uid']==s['uid'] and r['id']==s['id']
        by.setdefault(r['variant'],[]).append((r['id'],r['gold'],s['samples'][0]['text']))
    base=[r for r in read(ROOT/f"{label}-invariant-forward.jsonl") if r['uid'].startswith('G1/')]
    con=read(ROOT/f"{label}-invariant-g1-constrained.jsonl")
    rows=read("artifacts/DPO-released/E3-G1-baseline-plain.jsonl")
    assert len(base)==len(con)==len(rows)==500
    for name,data in [('ACC_0',base),('ACC_c',con)]:
        assert [r["id"] for r in data]==[r["id"] for r in rows]
        by[name]=[(r["id"],r["gold"],s["samples"][0]["text"]) for r,s in zip(rows,data)]
    metrics={}
    for k,rs in by.items():
        ms=[dict(**score(t,g),native=native_value(t)==str(g)) for _,g,t in rs]
        metrics[k]={m:np.array([r[m] for r in ms],float) for m in ms[0]}
    metrics['neutral_mean']={m:np.mean([metrics[k][m] for k in (1,2,3)],axis=0) for m in metrics[1]}
    ans={k:{m:interval(a) for m,a in rs.items()} for k,rs in metrics.items()}
    ans['neutral_minus_ACC0']={m:interval(a-metrics['ACC_0'][m]) for m,a in metrics['neutral_mean'].items()}
    return ans
if __name__=='__main__':
    rep={label:{mode:repeats(label,mode) for mode in (("legacy","invariant") if label=="RLVR1" else ("invariant",))} for label in ("RLVR1","DPO")}
    for mode in ("nocache","invariant-cache","invariant-small"):
        rep["RLVR1"][mode]=repeats("RLVR1",mode)
    for label in ("DPO","RLVR1"):
        rep[label]["invariant-fixed-order"]=repeats(label,"invariant","canonical-repeat")
    (ROOT/"repeatability.json").write_text(json.dumps(rep,indent=2)+"\n")
    (ROOT/"neutral-summary.json").write_text(json.dumps({l:neutral(l) for l in ("DPO","RLVR1")},indent=2)+"\n")
