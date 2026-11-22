"""Question-paired trajectory contrasts and cap-sweep figures."""
import json
import numpy as np
from common import read
from prepare import ROOT,BRANCHES
from replay import save
from statistics_e import means

def main():
    allrows={m:read(ROOT/f'{m}-scored.jsonl') for m in ['DPO',*BRANCHES,'RLVR1']}
    trajectory=[]
    base=allrows['DPO']
    def recs(group,cond):
        rr=[r for r in group if r['section']=='replay' and r['condition']==cond]
        return sorted(rr,key=lambda r:r['id'])
    for model,rr in allrows.items():
        for cond in ('uncapped','1x','0.5x','N20'):
            a=recs(rr,cond);b=recs(base,cond)
            assert [r['id'] for r in a]==[r['id'] for r in b] and len(a)==500
            ay=np.array([r['correct'] for r in a]);by=np.array([r['correct'] for r in b])
            dif=dict(acc=ay.mean(1)-by.mean(1))
            if cond!='uncapped':
                n=np.array([r['cap'] for r in a])[:,None]
                ac=np.array([r['words'] for r in a])<=n;bc=np.array([r['words'] for r in b])<=n
                dif.update(con=ac.mean(1)-bc.mean(1),joint=(ac&ay).mean(1)-(bc&by).mean(1))
            trajectory.append(dict(model=model,condition=cond,paired=means(dif)))
    save('trajectory-difference.json',trajectory)
if __name__=='__main__':main()
