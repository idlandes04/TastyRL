"""Percentile intervals over items. All eight draws from an item travel together."""
import json
from pathlib import Path
import numpy as np
ROOT=Path('stage0e')
SEED=20261127
Q=[.25,.5,.75]
def save(name,data):
    path=ROOT/name;tmp=path.with_suffix('.tmp')
    tmp.write_text(json.dumps(data,indent=2,ensure_ascii=False,allow_nan=False)+'\n')
    tmp.replace(path)
def cell(point,boot,n):
    lo,hi=np.quantile(boot,[.025,.975])
    return dict(value=float(point),lo=float(lo),hi=float(hi),n=int(n))
def means(values):
    keys=list(values);matrix=np.column_stack([values[k] for k in keys]);n=len(matrix)
    assert n>0 and np.isfinite(matrix).all()
    rng=np.random.default_rng(SEED)
    boot=np.concatenate([matrix[rng.integers(0,n,(25,n))].mean(1) for _ in range(80)])
    return {k:cell(v,b,n) for k,v,b in zip(keys,matrix.mean(0),boot.T)}
def distribution(data):
    values=np.asarray(data,dtype=float);n=len(values)
    assert values.ndim==2 and len(values)>0 and np.isfinite(values).all()
    def estimate(v):
        return np.concatenate((v.mean(axis=(1,2))[:,None],np.quantile(v,Q,axis=(1,2)).T),axis=1)
    point=estimate(values[None])[0]
    rng=np.random.default_rng(SEED)
    boot=np.concatenate([estimate(values[rng.integers(0,n,(25,n))]) for _ in range(80)])
    return {k:cell(v,b,n) for k,v,b in zip(('mean','q1','median','q3'),point,boot.T)}
def array(rows,field):
    return np.array([[s[field] for s in r['samples']] for r in rows])
def within(length,correct):
    m=np.median(length,axis=1)[:,None]
    above=length>m;below=length<m
    ok=np.logical_and(above.any(1),below.any(1))
    a,b=above[ok],below[ok];y=correct[ok]
    high=(a*y).sum(1)/a.sum(1);low=(b*y).sum(1)/b.sum(1)
    return dict(items=len(length),paired=int(ok.sum()),above_n=int(a.sum()),below_n=int(b.sum()),
        ties=int((length==m).sum()),ineligible=int((~ok).sum()),
        excluded_non_ties=int(((above|below)[~ok]).sum()),
        **(means(dict(above=high,below=low,difference=high-low)) if ok.any() else {}))

def fraction_over_items(numerator,denominator):
    """Ratio of totals, bootstrapping paired item counts for a conditional rate."""
    a=np.asarray(numerator);b=np.asarray(denominator);n=len(a)
    assert n==len(b) and np.all(a<=b)
    if not b.sum():return None
    vals=[];rng=np.random.default_rng(SEED)
    for _ in range(80):
        ix=rng.integers(0,n,(25,n));d=b[ix].sum(1);keep=d>0
        vals.extend(a[ix].sum(1)[keep]/d[keep])
    return dict(**cell(a.sum()/b.sum(),vals,n),draws=int(b.sum()),valid_bootstraps=len(vals))
