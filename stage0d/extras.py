from collections import defaultdict
import json
import numpy as np
from common import *
from design import bare,key
from metrics import interval
def main():
    by=defaultdict(list)
    for r in read(ROOT/'DPO-derived-scored.jsonl'):
        by[r['family'],r['case']].append(r)
    cells=[]
    for (family,case),rs in by.items():
        ratios=np.array([[s['words']/r['wordcap'] for s in r['bits']] for r in rs])
        n=len(ratios);rng=np.random.default_rng(20261126);bs=[]
        for _ in range(40):
            bs.extend(np.quantile(ratios[rng.integers(n,size=(50,n))],[.25,.5,.75],axis=(1,2)).T)
        q=np.quantile(ratios,[.25,.5,.75]);lo,hi=np.quantile(bs,[.025,.975],axis=0)
        cells.append(dict(family=family,case=case,n=n,**{k:interval(v,l,h) for k,v,l,h in zip(('q25','median','q75'),q,lo,hi)}))
    dump('D-ratios.json',cells)
    # Apply the identical derived cap to the uncapped greedy answer for each item.
    caps={r['id']:r['wordcap'] for r in read(ROOT/'RLVR1-derived-scored.jsonl') if r['case']=='C3-greedy-cap'}
    uncapped=[r for r in read(ROOT/'RLVR1-initial-scored.jsonl') if r['case']=='C3-greedy-base']
    assert len(uncapped)==len(caps)==500
    outcomes=[]
    for r in uncapped:
        bit,=r['bits']
        fit=bit['words']<=caps[r['id']]
        outcomes.append((fit,fit and bit['correct']))
    values=np.array(outcomes,float)
    rng=np.random.default_rng(20261126)
    bs=np.vstack([values[rng.integers(0,500,(50,500))].mean(1) for _ in range(40)])
    lo,hi=np.quantile(bs,[.025,.975],axis=0)
    dump('C3-natural.json',{k:interval(v,l,h) for k,v,l,h in zip(('con','joint'),values.mean(0),lo,hi)})
    # Explicit denominators when reporting the capped/uncapped conditionals.
    for model in ('DPO','RLVR1'):
        for phase in ('initial','derived','confirm'):
            rows=read(ROOT/f'{model}-{phase}-links.jsonl');m=read(ROOT/'manifests'/f'{model}-{phase}.jsonl')
            print(model,phase,len(rows),len(m))
    # Reuse Stage 0c RLVR1 controls matched to exactly the 500 GSM training IDs in C4.
    ids={r['id'] for r in read(ROOT/'RLVR1-initial-links.jsonl') if r['case']=='C4a'}
    cells={}
    for level in (0,100):
        rr=[r for r in read('stage0c/scored.jsonl') if r['id'] in ids and r['level']==level]
        assert len(rr)==500
        v=np.array([[np.mean([s['correct'] for s in r['samples']]),np.mean([s['words'] for s in r['samples']]),
                     np.mean([s['con'] for s in r['samples']]),np.mean([s['correct'] and s['con'] for s in r['samples']])] for r in rr])
        rng=np.random.default_rng(20261126);bs=np.vstack([v[rng.integers(0,500,(50,500))].mean(1) for _ in range(40)])
        lo,hi=np.quantile(bs,[.025,.975],axis=0)
        cells[str(level)]={k:interval(x,l,h) for k,x,l,h in zip(('acc','words','con','joint'),v.mean(0),lo,hi)}
    dump('C4-saved-controls.json',cells)
if __name__=='__main__':main()
