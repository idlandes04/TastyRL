import json
from common import *
import numpy as np
def paired(a,b):
    assert a.keys()==b.keys()
    v=np.array([a[k]-b[k] for k in sorted(a)])
    rng=np.random.default_rng(20261126);bs=np.hstack([v[rng.integers(0,len(v),(50,len(v)))].mean(1) for _ in range(40)])
    return dict(value=v.mean(),ci=np.quantile(bs,[.025,.975]).tolist(),n=len(v))
def main():
    out={}
    sb=read(ROOT/'B-scored.jsonl')
    for f in ('gsm','asdiv'):
        for l in (100,75,50,25):
            g={}
            for r in sb:
                if (r['family'],r['level'])!=(f,l):continue
                g.setdefault(r['id'],[]).append([r['correct'] and r['con'],r['base_correct'] and r['base_words']<=r['cap']])
            va={k:np.array(v).mean(0) for k,v in g.items()}
            out[f'B/{f}/{l}']=paired({k:v[0] for k,v in va.items()},{k:v[1] for k,v in va.items()})
    rl=read(ROOT/'RLVR1-initial-scored.jsonl')+read(ROOT/'RLVR1-derived-scored.jsonl')
    dpo=read(ROOT/'DPO-initial-scored.jsonl')+read(ROOT/'DPO-derived-scored.jsonl')
    def select(rr,case,m='acc',f=None):return {r['id']:r[m] for r in rr if r['case']==case and (not f or r['family']==f)}
    out['C3/accuracy']=paired(select(rl,'C3-greedy-cap'),select(rl,'C3-greedy-base'))
    held=select(rl,'C4a');base={r['id']:sum(s['correct'] for s in r['samples'])/8 for r in read('stage0c/scored.jsonl') if r['level']==0 and r['id'] in held}
    for v in ('C4a','C4b','C4c','C4d','C5'):out[v+'/accuracy']=paired(select(rl,v),base)
    previous=read('stage0c/scored.jsonl')
    original_cap={r['id']:sum(s['correct'] for s in r['samples'])/8 for r in previous if r['level']==100 and r['id'] in held}
    out['C4c/accuracy-versus-ordinary-cap']=paired(select(rl,'C4c'),original_cap)
    for f in ('gsm','asdiv'):
        uncapped={r['id']:sum(s['correct'] for s in r['samples'])/len(r['samples'])
                  for r in previous if r['family']==f and r['level']==0}
        out[f'D/common-{f}/uncapped/acc']=paired(select(dpo,'D-baseline','acc',f),uncapped)
        for l in (100,75):
            for m in ('acc','joint'):
                old={r['id']:np.mean([s['correct'] and (m=='acc' or s['con']) for s in r['samples']])
                     for r in previous if r['family']==f and r['level']==l}
                out[f'D/common-{f}/{l}/{m}']=paired(select(dpo,f'D-RLVR1-{l}',m,f),old)
                out[f'D/{f}/{l}/{m}']=paired(select(dpo,f'D-DPO-{l}',m,f),select(dpo,f'D-RLVR1-{l}',m,f))
    for r in ('validate_lowercase','validate_uppercase'):
        for m in ('acc','con','joint'):out[f'H/{r}/{m}']=paired(select(rl,'H-'+r,m),select(dpo,'H-'+r,m))
    rle=read(ROOT/'RLVR1-confirm-scored.jsonl');dpe=read(ROOT/'DPO-confirm-scored.jsonl')
    for c in sorted(set(r['case'] for r in rle)):
        out[f'{c}/clean-RLVR1-drop']=paired(select(rl,'H-baseline'),select(rle,c))
        for m in ('acc','con','joint','any'):out[f'{c}/{m}']=paired(select(rle,c,m),select(dpe,c,m))
    dump('paired.json',out)
if __name__=='__main__':main()
