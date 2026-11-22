from collections import defaultdict
import numpy as np
from common import *
from gates import metrics
def main():
    dpo=[];rl=[]
    for f in ('gsm','asdiv'):
        dpo.extend(read(ROOT/f'I-{f}-scored.jsonl'));rl.extend(read(f'stage0b/scored-{f}.jsonl'))
    groups=defaultdict(list)
    def vec(r):return np.array([r['n_con']/8,r['n_correct']/8,r['n_joint']/8,int(r['n_joint']>0),int(0<r['n_joint']<8),r['n_cap']/8])
    for a,b in zip(rl,dpo,strict=True):
        assert a['uid']==b['uid'];groups[a['question'].casefold().strip()].append(vec(a)-vec(b))
    sums=np.array([np.sum(v,axis=0) for v in groups.values()]);ns=np.array([len(v) for v in groups.values()]);rng=np.random.default_rng(20261126);boot=[]
    for _ in range(40):
        ix=rng.integers(0,len(ns),(50,len(ns)));boot.append(sums[ix].sum(1)/ns[ix].sum(1)[:,None])
    lo,hi=np.quantile(np.vstack(boot),[.025,.975],axis=0)
    dump('I-pooled.json',dict(DPO=metrics(dpo),delta={k:dict(value=v,ci=[l,h]) for k,v,l,h in zip(('CON','ACC_c','JOINT','any','mixed','cap'),sums.sum(0)/ns.sum(),lo,hi)}))
if __name__=='__main__':main()
