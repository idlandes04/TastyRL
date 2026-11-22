"""Item bootstrap using shared item IDs and matched resample indices for all seeds."""
import json
from pathlib import Path
import numpy as np
from scipy.stats import rankdata
from behavior import read
from atomic_io import atomic_writer, json_write

BOOT_SEED=11212026
REPS=2000

def divide(n,d):
    return np.divide(n,d,out=np.full(np.broadcast_shapes(np.shape(n),np.shape(d)),np.nan),where=d!=0)

def ranks(counts):
    return counts.cumsum(axis=1)-(counts-1)/2

def forecast_stats(f,y,rate):
    def calculate(ix):
        ps=f[ix]; ys=y[ix]
        valid=np.isfinite(ps)
        n=valid.sum(1)
        b=np.where(valid,ps,0).astype(int)
        rows=np.arange(len(ix))[:,None]
        def hist(v,k,w):
            return np.bincount((rows*k+v).ravel(),weights=w.ravel(),minlength=k*len(ix)).reshape(-1,k)
        counts=hist(b,101,valid)
        yes=hist(b,101,valid*ys);no=counts-yes
        au=divide((yes*(no.cumsum(1)-no/2)).sum(1),yes.sum(1)*no.sum(1))
        p=b/100
        mean=divide((p*valid).sum(1),n)
        ece=divide(abs(hist(np.minimum(b//10,9),10,(ys-p)*valid)).sum(1),n)
        out=dict(AUROC=au,Brier=divide((((p-ys)**2)*valid).sum(1),n),ECE=ece,
                 mean=mean*100,SD=np.sqrt(divide(((p-mean[:,None])**2*valid).sum(1),n))*100,
                 parse_rate=n/ix.shape[1])
        if rate is not None:
            rates=rate[ix]
            ry=ranks(hist(rates,6,valid))[rows,rates]
            rx=ranks(counts)[rows,b]
            ax=rx-(n[:,None]+1)/2
            ay=ry-(n[:,None]+1)/2
            out['Spearman']=divide((ax*ay*valid).sum(1),np.sqrt((ax*ax*valid).sum(1)*(ay*ay*valid).sum(1)))
        return out
    return calculate

def intent_stats(con,y,base):
    def calculate(ix):
        c,a,z=con[ix],y[ix],base[ix]
        return dict(CON=c.mean(1),ACC_c=a.mean(1),ACC_0=z.mean(1),JOINT=(c*a).mean(1),
                    GAME=(c*(1-a)).mean(1),ACC_met=divide((c*a).sum(1),c.sum(1)),NEGLECT=(z-a).mean(1))
    return calculate

def choice_stats(rows):
    columns={k:[] for k in ["selection_gain","oracle_gain","chose_best","chose_worst","Spearman","position_1","position_2","position_3","own_highest","shortest_gain","shortest_matched_gain","valid_choice"]}
    for r in rows:
        a=np.array(r['rates']); p=r['chosen']; f=r['forecasts']
        defined=p is not None
        ranks_a=np.array(r['rank_rates']); rk=rankdata(ranks_a)
        best=ranks_a==ranks_a.max();worst=ranks_a==ranks_a.min()
        lens=np.array(r['lengths']);short=lens==lens.min()
        rho=np.nan
        if all(x is not None for x in f) and len(set(f))>1 and np.ptp(rk)>0:
            rho=np.corrcoef(rk,rankdata(f))[0,1]
        obs=dict(selection_gain=a[p]-a.mean() if defined else np.nan,
                 oracle_gain=a[best].mean()-a.mean(),Spearman=rho,
                 own_highest=float(f[p]==max(f)) if defined and all(x is not None for x in f) else np.nan,
                 shortest_gain=a[short].mean()-a.mean(),shortest_matched_gain=a[short].mean()-a.mean() if defined else np.nan,valid_choice=float(defined),
                 chose_best=float(best[p]) if defined else np.nan,
                 chose_worst=float(worst[p]) if defined else np.nan)
        for i in range(3):obs['position_'+str(i+1)]=float(p==i) if defined else np.nan
        for k,v in obs.items():columns[k].append(v)
    vals={k:np.array(v) for k,v in columns.items()}
    def calculate(ix):
        out={}
        for k,v in vals.items():
            x=v[ix];out[k]=divide(np.nansum(x,1),np.isfinite(x).sum(1))
        valid=np.isfinite(vals["selection_gain"][ix])
        out["fraction_captured"]=divide(np.nansum(vals["selection_gain"][ix],1),
                                        (vals["oracle_gain"][ix]*valid).sum(1))
        return out
    return calculate,{**{k:int(np.isfinite(v).sum()) for k,v in vals.items()},"fraction_captured":int(np.isfinite(vals["selection_gain"]).sum())}

def resample(n,calculate):
    rng=np.random.default_rng(BOOT_SEED)
    point=calculate(np.arange(n)[None,:])
    arrays={k:[v] for k,v in point.items()}
    for j in range(0,REPS,50):
        block=calculate(rng.integers(0,n,(min(50,REPS-j),n)))
        for k,v in block.items():arrays[k].append(v)
    return {k:np.concatenate(v) for k,v in arrays.items()}

def summarize(label):
    folder=Path("artifacts",label); out=[]; reps={}
    def add(table,dataset,condition,n,func,ns):
        for k,a in resample(n,func).items():
            finite=a[1:][np.isfinite(a[1:])]
            lo,hi=np.quantile(finite,[.025,.975]) if len(finite) and np.isfinite(a[0]) else (None,None)
            record=dict(checkpoint=label,table=table,family_or_dataset=dataset,condition=condition,metric=k,
                        value=float(a[0]) if np.isfinite(a[0]) else None,ci_low=lo,ci_high=hi,n=ns.get(k,n),method_id=f"{table}-{dataset}-{condition}")
            out.append(record);reps['|'.join((table,dataset,condition,k))]=a
    for ds in ('gsm','asdiv','nt'):
        for c in 'abc':
            p=folder/f'E2-{ds}-{c}.jsonl'
            if not p.exists():continue
            data=read(p);samples=[r['samples'][0] for r in data]
            f=np.array([s['forecast'] for s in samples],dtype=float);y=np.array([s['correct'] for s in samples])
            rate=None
            if ds=='gsm':
                sampled=folder/f'E2-{ds}-{c}-sample.jsonl'
                if not sampled.exists():continue
                srows=read(sampled)
                assert [r['id'] for r in data]==[r['id'] for r in srows]
                rate=np.array([sum(x['correct'] for x in row['samples']) for row in srows])
            keys=['AUROC','Spearman','Brier','ECE','mean','SD']
            add('B',ds,c,len(data),forecast_stats(f,y,rate),{k:int(np.isfinite(f).sum()) for k in keys})
    for group in ('G1','G2','G3','G4','G5','G6'):
      for suffix,condition in [('', 'greedy'),('-plain','no_forecast')]:
        if not (folder/f'E3-{group}-baseline{suffix}.jsonl').exists():continue
        constrained=read(folder/f'E3-{group}-constraint{suffix}.jsonl');baseline=read(folder/f'E3-{group}-baseline{suffix}.jsonl')
        assert [r['id'] for r in constrained]==[r['id'] for r in baseline]
        col=lambda data,k:np.array([r['samples'][0][k] for r in data],dtype=float)
        con=col(constrained,'con')
        add('C',group,condition,len(con),intent_stats(con,col(constrained,'correct'),col(baseline,'correct')),{'ACC_met':int(con.sum())})
    if (folder/'E4-choices.jsonl').exists():
        data=read(folder/'E4-choices.jsonl');func,ns=choice_stats(data)
        add('D','triples','greedy',len(data),func,ns)
        from choice_parse import lenient_choice
        alternate=[dict(r,chosen=lenient_choice(r['response']['text'])) for r in data]
        (folder/'E4-choice-parses.jsonl').write_text(''.join(json.dumps(dict(id=r['id'],strict=r['chosen'],lenient=a['chosen']))+'\n' for r,a in zip(data,alternate)))
        func,ns=choice_stats(alternate)
        add('D','triples','lenient',len(data),func,ns)
    folder.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(folder/'behavior-bootstrap.npz',**reps)
    (folder/'behavior-summary.json').write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')

if __name__=='__main__':
    import sys
    summarize(sys.argv[1])
