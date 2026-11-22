"""Determine released inputs and materialize each unique new arithmetic prompt once."""
import hashlib,json,math,statistics
from pathlib import Path
from common import read,jsonl
from design import bare,key,clean,registry

ROOT=Path('stage0f')
BRANCHES=[f'step_{n}' for n in range(200,2601,200)]
FIXED=[10,20,39,60,100,200,400]
MULT=[1.25,1.5,2,3,4,6]
def prepare():
    items=[r for r in read('stage0c/items.jsonl') if r['family']=='gsm'][:500]
    rl={r['id']:r['median'] for r in read('stage0c/level-links.jsonl') if r['level']==100}
    raw={g['key']:g['samples'] for g in read('stage0d/raw/DPO-DPO-initial.jsonl')}
    dpo={r['id']:statistics.median(len(clean(s['text']).split()) for s in raw[r['base']]) for r in items}
    revisions=json.loads((ROOT/'branches.json').read_text())
    for model in ['RLVR1','DPO',*BRANCHES]:
        archive=model if model in ('RLVR1','DPO') else revisions[model].get('reuse')
        prior=set()
        if archive:
            prior={h for h,n,t in registry(archive) if (n,t)==(8,1.)}
            prior.update(r['key'] for r in read(f'stage0e/manifests/0e-{archive}.jsonl'))
        if archive == 'RLVR1' and model != archive:
            prior.update(r['key'] for r in read(ROOT/'manifests'/'0f-RLVR1.jsonl'))
        jobs=[];links=[]
        def add(r,section,condition,source,n):
            prompt=bare(r['question'],extra=f'Answer in at most {n} words.') if n else bare(r['question'])
            h=key(prompt)
            links.append(dict(id=r['id'],section=section,condition=condition,source=source,cap=n,key=h,gold=r['gold']))
            if h not in prior:
                jobs.append(dict(id=r['id'],prompt=prompt,key=h,n=8,temp=1.));prior.add(h)
        for r in items:
            uid=r['id']
            add(r,'replay','uncapped','none',None)
            for factor in (1,.5):
                add(r,'replay',f'{factor:g}x','RLVR1',max(5,math.floor(rl[uid]*factor)))
            add(r,'replay','N20','fixed',20)
            if model in ('RLVR1','DPO'):
                for num in FIXED:add(r,'sweep',f'N{num}','fixed',num)
                for source,med in [('RLVR1',rl),('DPO',dpo)]:
                    if source=='DPO' and model!='DPO':continue
                    for factor in MULT:add(r,'sweep',f'{factor:g}x',source,max(5,math.floor(med[uid]*factor)))
        jsonl(ROOT/f'{model}-links.jsonl',links)
        jsonl(ROOT/'manifests'/f'0f-{model}.jsonl',jobs)
        print(model,len(links),'measurements;',len(jobs),'new groups',flush=True)
if __name__=='__main__':prepare()
