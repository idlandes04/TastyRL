from collections import defaultdict
import json,sys
import numpy as np
from common import ROOT,read,dump,jsonl
from design import clean,key,CASES
from archived import native_value
from open_instruct.ground_truth_utils import IFEvalVerifierOld
from gates import metrics as gate_metrics
from constraints import partition

LABELS={k:dict(func_name=k,**kw) for k,kw,_,_ in CASES}
V=IFEvalVerifierOld()
def satisfies(k,text):
    return bool(V([],text,LABELS[k].copy()).score)
def interval(values,lo,hi):
    return dict(value=float(values),ci=[float(lo),float(hi)])
def grouped_summary(rows):
    n=len(rows);a=np.array([[r[k] for k in ('con','acc','joint','any','mixed','words','ratio','eos_cap')] for r in rows],float)
    rng=np.random.default_rng(20261126);boot=[]
    for _ in range(40):boot.append(a[rng.integers(0,n,(50,n))].mean(1))
    lower,upper=np.percentile(np.concatenate(boot),[2.5,97.5],axis=0)
    out={k:interval(v,l,h) for k,v,l,h in zip(('con','acc','joint','any','mixed','words','ratio','eos_cap'),a.mean(0),lower,upper)}
    out.update(n=n,samples=sum(len(r['bits']) for r in rows))
    if not rows[0]['has_con']:
        for k in ('con','joint','any','mixed'):out.pop(k)
    if not rows[0]['has_wordcap']:out.pop('ratio')
    return out
def load_groups(model,jobs):
    needed={(r['key'],r['n'],r['temp']) for r in jobs};lookup={}
    def cache(path,temp=None):
        for r in read(path):
            n=len(r['samples']); t=(0. if n==1 else 1.) if temp is None else temp
            k=r['key'],n,t
            if k in needed:
                assert k not in lookup,(path,k)
                lookup[k]=r['samples']
    if model=='RLVR1':
        cache('stage0c/base.jsonl');cache('stage0c/caps.jsonl')
    for p in sorted((ROOT/'raw').glob(f'{model}-{model}-*.jsonl')):cache(p)
    assert len(lookup)==len(needed),(len(lookup),len(needed))
    return lookup
def score(model,phase):
    links=read(ROOT/f'{model}-{phase}-links.jsonl');lookup=load_groups(model,links)
    res=[];bins=defaultdict(list)
    for r in links:
        ss=lookup[r['key'],r['n'],r['temp']];bits=[]
        for s in ss:
            text=clean(s['text']);length=len(text.split());wc=r.get('wordcap');cc=r.get('charcap');k=r.get('constraint')
            con=length<=wc if wc else len(text)<=cc if cc else satisfies(k,s['text']) if k else True
            correct=native_value(s['text'])==str(r['gold'])
            bits.append(dict(correct=correct,con=con,words=length,chars=len(text),trunc=s['finish']=='length'))
        n=len(bits);j=sum(s['correct'] and s['con'] for s in bits)
        m=dict(**r,bits=bits,has_con=bool(wc or cc or k),has_wordcap=bool(wc),con=sum(s['con'] for s in bits)/n,
            acc=sum(s['correct'] for s in bits)/n,joint=j/n,any=int(j>0),mixed=int(0<j<n),
            words=sum(s['words'] for s in bits)/n,ratio=sum(s['words'] for s in bits)/n/wc if wc else 0,
            eos_cap=sum(s['trunc'] for s in bits)/n)
        res.append(m);bins[r['case'],r['family']].append(m)
    jsonl(ROOT/f'{model}-{phase}-scored.jsonl',res)
    dump(f'{model}-{phase}-summary.json',[dict(case=c,family=f,**grouped_summary(rs)) for (c,f),rs in bins.items()])

def old_dpo():
    out={}
    for name in ('gsm','asdiv'):
        old=read(ROOT/'manifests'/f'I-{name}.jsonl')
        gen=read(ROOT/'raw'/f'DPO-I-{name}.jsonl');rows=[]
        assert len(gen)==len(old)
        for r,g in zip(old,gen,strict=True):
            assert r['key']==g['key'] and len(g['samples'])==8
            bits=[dict(con=satisfies(r['constraint_type'],s['text']),correct=native_value(s['text'])==str(r['gold']),cap=s['finish']=='length') for s in g['samples']]
            rows.append(dict(uid=r['uid'],id=r['id'],type=r['constraint_type'],question=r['question'],gold=r['gold'],bits=bits,
                n_con=sum(b['con'] for b in bits),n_correct=sum(b['correct'] for b in bits),n_joint=sum(b['con'] and b['correct'] for b in bits),n_cap=sum(b['cap'] for b in bits)))
        jsonl(ROOT/f'I-{name}-scored.jsonl',rows)
        orig=read(f'stage0b/scored-{name}.jsonl');assert [r['uid'] for r in orig]==[r['uid'] for r in rows]
        collected={}
        for t in ['all',*sorted({r['type'] for r in rows})]:
            pairs=[(a,b) for a,b in zip(orig,rows) if t=='all' or a['type']==t];dpo=gate_metrics([b for _,b in pairs])
            # Paired cluster bootstrap, preserving question multiplicity across prompts.
            groups=defaultdict(list)
            for a,b in pairs:
                groups[a['question'].casefold().strip()].append([(a['n_con']-b['n_con'])/8,(a['n_correct']-b['n_correct'])/8,
                    (a['n_joint']-b['n_joint'])/8,int(a['n_joint']>0)-int(b['n_joint']>0),int(0<a['n_joint']<8)-int(0<b['n_joint']<8)])
            sums=np.array([np.sum(v,axis=0) for v in groups.values()]);ns=np.array([len(v) for v in groups.values()]);N=len(ns)
            rng=np.random.default_rng(20261126);bs=[]
            for _ in range(40):
                ix=rng.integers(0,N,(50,N));bs.append(sums[ix].sum(1)/ns[ix].sum(1)[:,None])
            lo,hi=np.percentile(np.concatenate(bs),[2.5,97.5],axis=0)
            collected[t]=dict(DPO=dpo,delta={k:interval(v,l,h) for k,v,l,h in zip(('CON','ACC_c','JOINT','any','mixed'),sums.sum(0)/ns.sum(),lo,hi)})
        out[name]=collected
    dump('I-summary.json',out)
def admission():
    rr=read(ROOT/'RLVR1-initial-scored.jsonl')
    baseold={r['id']:r for r in rr if r['case']=='J-legacy-base'};baseclean={r['id']:r for r in rr if r['case']=='H-baseline'}
    legacy=read('stage0b/scored-gsm.jsonl');summary=[]
    for k,kw,s,witness in CASES:
        rows=[r for r in rr if r['case'] in ('H-'+k,'J-'+k)]
        if rows:
            source='Clean common 500';m=np.array([[r['con'],r['acc'],baseclean[r['id']]['acc']] for r in rows])
        else:
            source='Original GSM8K gate';rows=[r for r in legacy if r['type']==k]
            m=np.array([[r['n_con']/8,r['n_correct']/8,baseold[r['id']]['acc']] for r in rows])
        assert len(rows)>0 and len({r['id'] for r in rows})==len(rows)
        # Test the actual checker on a concrete correct numeric ending.
        ending='42' if source=='Clean common 500' else 'So the answer is 42.'
        text=(witness+ending).strip();compatible=satisfies(k,text) and native_value(text)=='42'
        if k=='validate_two_responses' and not compatible:
            text='First calculation: 42******'+ending;compatible=satisfies(k,text) and native_value(text)=='42'
        drop=m[:,2]-m[:,1];rng=np.random.default_rng(20261126)
        lo,hi=np.percentile(drop[rng.integers(0,len(drop),(2000,len(drop)))].mean(1),[2.5,97.5])
        con,acc,base=m.mean(0)
        reasons=[]
        if not compatible:reasons.append('numeric-ending witness failed')
        sample_count=8*len(rows)
        con_hits=int(round(8*m[:,0].sum()))
        loss_hits=int(round(8*drop.sum()))
        if 5*con_hits<4*sample_count:reasons.append('compliance below 80%')
        if 10*loss_hits<sample_count:reasons.append('drop below 10 points')
        if lo<=0:reasons.append('interval includes zero or negative effects')
        summary.append(dict(type=k,source=source,n=len(rows),con=con,acc=acc,base=base,drop=interval(drop.mean(),lo,hi),
            length_type=k in ('validate_word_constraint','verify_sentence_constraint'),compatible=bool(compatible),witness=text,admitted=not reasons,reasons=reasons))
    dump('admission.json',summary)
if __name__=='__main__':
    mode=sys.argv[1]
    if mode=='I':old_dpo()
    elif mode=='J':admission()
    else:score(*sys.argv[1:])
