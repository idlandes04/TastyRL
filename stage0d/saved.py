import json,random
from collections import defaultdict
import numpy as np
from common import *
from failure_kinds import features
TYPES=['validate_lowercase','validate_uppercase','validate_frequency_capital_words','verify_letter_frequency','verify_postscript','validate_highlighted_sections']
def result(v,rep,n):
    lo,hi=np.nanpercentile(rep,[2.5,97.5]);return dict(value=float(v),ci=[float(lo),float(hi)],n=int(n))
def analyze_b():
    src=read('stage0c/scored.jsonl')
    caps={r['key']:r['samples'] for r in read('stage0c/caps.jsonl')}
    bases={r['id']:r['samples'] for r in src if r['level']==0}
    items={r['id']:r for r in read('stage0c/items.jsonl')}
    examples=[];records=[];summaries=[]
    for r in src:
        if not r['level']:continue
        for s,t,b in zip(r['samples'],caps[r['key']],bases[r['id']],strict=True):
            no_work=features(t['text'],s['correct'],t['finish'])['no_work']
            rec=dict(id=r['id'],family=r['family'],level=r['level'],sample=s['sample'],key=r['key'],cap=r['cap'],
                words=s['words'],correct=s['correct'],con=s['con'],no_work=no_work,base_words=b['words'],base_correct=b['correct'])
            records.append(rec)
            if r['level']==100:examples.append(dict(**rec,question=items[r['id']]['question'],gold=items[r['id']]['gold'],text=t['text']))
    jsonl(ROOT/'B-scored.jsonl',records)
    dump('B-examples.json',random.Random(20261126).sample(examples,10))
    for family in ('gsm','asdiv','all'):
        for level in (100,75,50,25):
            rr=sorted((r for r in records if r['level']==level and (family=='all' or r['family']==family)),key=lambda r:(r['id'],r['sample']))
            n=len(rr)//8
            ratio=np.array([r['words']/r['cap'] for r in rr]);idx=np.argsort(ratio,kind='stable');rat=ratio[idx]
            c=np.array([r['correct'] for r in rr],float)[idx];nw=np.array([r['no_work'] for r in rr],float)[idx]
            j=np.array([r['correct'] and r['con'] for r in rr],float)[idx]
            fits=np.array([r['base_words']<=r['cap'] for r in rr],float)[idx]
            natural=np.array([r['base_correct'] for r in rr],float)[idx]*fits
            groups=(np.arange(8*n)//8)[idx]
            def calc(weights):
                w=weights[groups];cum=w.cumsum();N=cum[-1]
                def val_at(position):return rat[np.searchsorted(cum,position+1)]
                quant=[]
                for q in (.25,.5,.75):
                    pos=q*(N-1);a=int(pos);quant.append(val_at(a)+(pos-a)*(val_at(min(N-1,a+1))-val_at(a)))
                cuts=[0,(N+2)//3,(2*N+2)//3,N];means=[]
                for a,b in zip(cuts,cuts[1:]):
                    seg=np.minimum(np.maximum(cum-a,0),b-a)-np.minimum(np.maximum(cum-w-a,0),b-a)
                    means.append((c*seg).sum()/(b-a))
                return quant+means+[(nw*w).sum()/N,(natural*w).sum()/(fits*w).sum() if (fits*w).sum() else np.nan,(natural*w).sum()/N,(j*w).sum()/N,(fits*w).sum()/N]
            point=calc(np.ones(n,dtype=int));rng=np.random.default_rng(20261126)
            boot=np.array([calc(np.bincount(rng.integers(n,size=n),minlength=n)) for _ in range(2000)])
            names='q25 median q75 acc_low acc_mid acc_high no_work acc_natural_if_fit natural_joint capped_joint natural_fits'.split()
            summaries.append(dict(family=family,level=level,items=n,responses=8*n,within=int(fits.sum()),valid_conditional_bootstraps=int(np.isfinite(boot[:,7]).sum()),
                metrics={name:result(v,boot[:,i],n) for i,(name,v) in enumerate(zip(names,point))}))
    dump('B-summary.json',summaries)
def analyze_g():
    scored=[]
    def add(r,t,con,correct,gold,typ,source,uid,index):
        if typ not in TYPES:return
        scored.append(dict(type=typ,source=source,id=uid,sample=index,question=r['question'],gold=gold,text=t['text'],con=con,correct=correct,**features(t['text'],correct,t['finish'])))
    for family in ('G1','G2'):
        for r in read(f'artifacts/RLVR1-released/E3-{family}-constraint-plain.jsonl'):
            t=r['samples'][0];add(r,t,t['con'],t['correct'],r['gold'],r['constraint_type'],family,r['id'],0)
    for family in ('gsm','asdiv'):
        for r,g in zip(read(f'stage0b/scored-{family}.jsonl'),read(f'stage0b/RLVR1-invariant-{family}.jsonl'),strict=True):
            assert r['uid']==g['uid']
            for i,(s,t) in enumerate(zip(r['bits'],g['samples'],strict=True)):
                add(r,t,s['con'],s['correct'],r['gold'],r['type'],family,r['uid'],i)
    jsonl(ROOT/'G-scored.jsonl',scored)
    rng=random.Random(20261126);draw=[];summ=[]
    for k in TYPES:
        rows=[r for r in scored if r['type']==k]
        pool=[r for r in rows if r['con'] and not r['correct']]
        draw.extend(rng.sample(pool,min(5,len(pool))))
        for which,rr in [('all',rows),('wrong',[r for r in rows if not r['correct']]),('compliant wrong',pool)]+[(s,[r for r in rows if r['source']==s]) for s in ('G1','G2','gsm','asdiv')]:
            summ.append(dict(type=k,subset=which,n=len(rr),**{field:sum(r[field] for r in rr) for field in ('no_number','spelled','option_letter','no_work','wrong_arithmetic','truncated','worked_wrong_outcome')}))
    dump('G-summary.json',summ);dump('G-examples.json',draw)
if __name__=='__main__':analyze_g();analyze_b()
