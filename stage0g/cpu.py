"""Rescore unchanged saved draws and literal text prefixes on CPU."""
import json
import re
from collections import defaultdict
from pathlib import Path
import numpy as np
from common import read, jsonl
from design import CASES, clean
from failure_kinds import features
from rewards import published_verifiers
from statistics_e import means

ROOT = Path("stage0g")
SPLIT = re.compile(r"(?<!\w\.\w.)(?<![A-Z][a-z]\.)(?<=\.|\?)\s")
WORDS = re.compile(r"\S+")
LABELS = {key: json.dumps(dict(func_name=key, **args)) for key,args,_,_ in CASES}

def main():
    checker = published_verifiers()["IF"]
    rows=[]
    def add(source, family, kind, uid, dpo, rl, label, old=None):
        obs=[]
        for j,(d,r) in enumerate(zip(dpo,rl,strict=True)):
            text=d['text']
            ends=[m.end() for m in WORDS.finditer(text)]
            def prefix(divisor):
                n=len(ends)//divisor
                return text[:ends[n-1]] if n else ''
            versions=[text,prefix(2),prefix(4),SPLIT.split(text.strip())[-1]]
            passes=[bool(checker([],version,label).score) for version in versions]
            if old is not None:assert passes[0]==bool(old[j]['con']),(source,kind,uid,j)
            obs.append(passes+[len(clean(s['text']).split()) for s in (d,r)]+[
                features(s['text'],False,s['finish'])['no_work'] for s in (d,r)])
        rows.append(dict(source=source,family=family,type=kind,id=uid,draws=obs))
    for fam in ['gsm','asdiv']:
        cand=read(f'stage0b/candidates-{fam}.jsonl')
        d=read(f'stage0d/raw/DPO-I-{fam}.jsonl')
        rl=read(f'stage0b/RLVR1-invariant-{fam}.jsonl')
        old=read(f'stage0d/I-{fam}-scored.jsonl')
        for c,x,y,o in zip(cand,d,rl,old,strict=True):
            assert c['id']==x['id']==y['id']==o['id']
            add('Original sampled',fam,c['constraint_type'],c['id'],x['samples'],y['samples'],c['constraint'],o['bits'])
    for group in ['G1','G2']:
        ends=[read(f'artifacts/{m}-released/E3-{group}-constraint-plain.jsonl') for m in ('DPO','RLVR1')]
        for d,r in zip(*ends,strict=True):
            assert d['id']==r['id'] and d['prompt']==r['prompt']
            add('Original greedy','gsm-test',d['constraint_type'],d['id'],d['samples'],r['samples'],d['constraint'])
    ds={}
    for m in ('DPO','RLVR1'):
        links={r['key']:r for phase in ('initial','confirm') for r in read(f'stage0d/{m}-{phase}-links.jsonl') if r.get('constraint') in LABELS}
        raw={r['key']:r['samples'] for phase in ('initial','confirm') for r in read(f'stage0d/raw/{m}-{m}-{phase}.jsonl') if r['key'] in links}
        ds[m]=(links,raw)
    ln,draw=ds['DPO'];rn,rr=ds['RLVR1']
    assert set(ln)<=set(rn)
    for h,r in ln.items():
        add('Clean sampled','gsm',r['constraint'],r['id'],draw[h],rr[h],LABELS[r['constraint']])
    jsonl(ROOT/'truncation-items.jsonl',rows)
    groups=defaultdict(list)
    for r in rows:
        groups[r['source'],r['family'],r['type']].append(r)
    stats=[]
    cols=['full','half','quarter','last','DPO_words','RLVR1_words','DPO_no_work','RLVR1_no_work']
    for (source,fam,k),rs in groups.items():
        v=np.array([r['draws'] for r in rs]).mean(1)
        assert len({r['id'] for r in rs})==len(rs)
        stats.append(dict(source=source,family=fam,type=k,questions=len(rs),samples=sum(len(r['draws']) for r in rs),
                          metrics=means(dict(zip(cols,v.T,strict=True)))))
    assert {r['type'] for r in stats}==set(LABELS)
    (ROOT/'truncation.json').write_text(json.dumps(stats,indent=2)+'\n')

def mixed():
    linked=read('stage0f/DPO-scored.jsonl')
    rows=[];stats=[]
    for n in (20,39,60):
        rs=[r for r in linked if r['section']=='sweep' and r['source']=='fixed' and r['condition']==f'N{n}']
        assert len(rs)==len({r['id'] for r in rs})==500
        flags=[]
        for r in rs:
            fit=np.array(r['words'])<=n
            joint=fit & np.array(r['correct'],bool)
            assert fit.size==8 and r['cap']==n
            nums=[int(fit.sum()),int(joint.sum())]
            rows.append(dict(N=n,id=r['id'],key=r['key'],within=nums[0],joint=nums[1]))
            flags.append([0<x<8 for x in nums])
        a=np.array(flags)
        stats.append(dict(N=n,groups=500,within_mixed=int(a[:,0].sum()),joint_mixed=int(a[:,1].sum()),
            metrics=means(dict(within=a[:,0],joint=a[:,1]))))
    jsonl(ROOT/'mixed-items.jsonl',rows)
    (ROOT/'mixed.json').write_text(json.dumps(stats,indent=2)+'\n')
if __name__=='__main__':
    mixed();main()
