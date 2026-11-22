"""Measure 17 non-length formats separately in each saved RLVR1 source."""
import json
from collections import defaultdict
from pathlib import Path
import numpy as np
from common import read
from design import clean, CASES
from statistics_e import distribution,save

NON_LENGTH={k for k,*_ in CASES}-{'validate_word_constraint','verify_sentence_constraint'}
def analyze():
    bins=defaultdict(dict)
    def add(source,family,k,item,samples):
        if k not in NON_LENGTH:return
        group=bins[source,family,k]
        assert item not in group,(source,family,k,item)
        group[item]=[(len(clean(s['text']).split()),s['tokens']) for s in samples]
    for family in ('gsm','asdiv'):
        refs=read(f'stage0b/candidates-{family}.jsonl')
        raw=read(f'stage0b/RLVR1-invariant-{family}.jsonl')
        for r,g in zip(refs,raw,strict=True):
            assert r['uid']==g['uid']
            add('Original sampled',family,r['constraint_type'],r['id'],g['samples'])
    for g in ('G1','G2'):
        for r in read(f'artifacts/RLVR1-released/E3-{g}-constraint-plain.jsonl'):
            add('Original greedy test','gsm',r['constraint_type'],r['id'],r['samples'])
    seen=set()
    links=read('stage0d/RLVR1-initial-links.jsonl')+read('stage0d/RLVR1-confirm-links.jsonl')
    links=[r for r in links if r.get('constraint') in NON_LENGTH]
    wanted={r['key'] for r in links};texts={}
    for path in sorted(Path('stage0d/raw').glob('RLVR1-RLVR1-*.jsonl')):
        for row in read(path):
            if row['key'] in wanted:texts[row['key']]=row['samples']
    for r in links:
        if r['key'] in seen:continue
        seen.add(r['key'])
        add('Clean sampled','gsm',r['constraint'],r['id'],texts[r['key']])
    assert {k for _,_,k in bins}==NON_LENGTH and len(NON_LENGTH)==17
    out=[]
    for (source,family,k),group in sorted(bins.items()):
        values=np.array([group[i] for i in sorted(group)])
        out.append(dict(source=source,family=family,type=k,n=len(group),responses=values[:,:,0].size,
                        words=distribution(values[:,:,0]),tokens=distribution(values[:,:,1])))
    save('nonlength.json',out)
if __name__=='__main__':analyze()
