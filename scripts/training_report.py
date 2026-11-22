"""Process the immutable online logs after a run; offline scores never reach GRPO."""
import argparse
import json
from collections import defaultdict
from pathlib import Path
import random
import numpy as np
from rewards import forecast,correct,published_verifiers,V
from atomic_io import json_write
from statistics_grid import resample

def process(path,label,steps):
    folder=Path(path);families=['MATH','IF','MATH+C','ASDIV+C'];ver=published_verifiers()
    groups=defaultdict(list)
    for line in (folder/'online.jsonl').open():
        r=json.loads(line)
        if r['step']<=steps:groups[(r['step'],r['slot'])].append(r)
    assert len(groups)==32*steps
    first_steps=max(1,int(np.ceil(.1*steps)))
    assert steps%10==0, "Budget uses a multiple of ten steps."
    out=folder/f'summary-{steps}';out.mkdir(exist_ok=True)
    bins=defaultdict(list);curves=defaultdict(list)
    audits=[];all_forecasts=[];examples={f:[] for f in families};seen=defaultdict(int)
    rng=random.Random(11973)
    with (out/'episodes.jsonl').open('w') as logfile:
        for (step,slot),rows in sorted(groups.items()):
            assert sorted(r['sample'] for r in rows)==list(range(8))
            assert len({(r['group'],r['family'],r['audited']) for r in rows})==1
            fam=rows[0]['family'];constant=len({r['reward'] for r in rows})==1
            decile=(step-1)*10//steps+1
            bins[(fam,decile)].append(constant)
            if fam=='MATH+C':audits.append(rows[0]['audited'])
            for r in sorted(rows,key=lambda r:r['sample']):
                assert constant==r['constant_total_reward']
                assert r['group_disposition']==('filtered' if r['task_constant'] and r['forecast_constant'] else 'kept')
                r['correctness_posthoc']=r['answer_correct']
                print(json.dumps(r),file=logfile)
                if fam!='IF':all_forecasts.append(r['forecast'])
                curves[(fam,step)].append([r['task'],r['reward'],r['online_correct'] if fam=='MATH' else None,r['forecast']])
                seen[fam]+=1
                if len(examples[fam])<10:examples[fam].append(r)
                else:
                    j=rng.randrange(seen[fam])
                    if j<10:examples[fam][j]=r
    def summarize_binary(x):return resample(len(x),lambda ix:{'m':np.asarray(x)[ix].mean(1)})['m']
    def record(metric,a,n,family,cond):
        ci=np.quantile(a[1:],[.025,.975]);return dict(checkpoint=label,table='E',family_or_dataset=family,condition=cond,
                            metric=metric,value=float(a[0]),ci_low=float(ci[0]),ci_high=float(ci[1]),n=n,method_id='E-group')
    summary=[];trace=[];deciles=[]
    for (fam,d),flags in sorted(bins.items()):
        rec=record('identical_total_reward',summarize_binary(flags),len(flags),fam,f'decile-{d}')
        summary.append(rec)
        matching=[rs for (step,_),rs in groups.items() if rs[0]['family']==fam and (step-1)*10//steps+1==d]
        filtered=[rs[0]['group_disposition']=='filtered' for rs in matching]
        measures={'filtered':filtered,'kept':[not x for x in filtered],'resampled':[False]*len(flags)}
        for metric,source in [('task_mean','task'),('forecast_term_mean','forecast_term'),('constraint_rate','constraint_satisfied'),('answer_accuracy','answer_correct')]:
            measures[metric]=[np.mean([r[source] for r in rs]) for rs in matching if rs[0][source] is not None]
        for name,values in measures.items():
            if values:summary.append(record(name,summarize_binary(values),len(values),fam,f'decile-{d}'))
        deciles.append(dict(**rec,filtered=sum(filtered),kept=len(flags)-sum(filtered),resampled=0))
    for (fam,step),rollouts in sorted(curves.items()):
        a=np.array(rollouts,dtype=float)
        trace.append(dict(family=fam,step=step,n=len(rollouts),mean_task=a[:,0].mean(),mean_reward=a[:,1].mean(),
                          accuracy=float(a[:,2].mean()) if fam=='MATH' else None))
    gate={}
    for fam in families:
        for k,field in [('task','task'),('reward','reward')]:
            for phase in ['first','last']:
                vals=[np.mean([r[field] for r in rs]) for (step,slot),rs in sorted(groups.items()) if rs[0]['family']==fam and (step<=first_steps if phase=='first' else step>steps-first_steps)]
                summary.append(record(k+'_'+phase,summarize_binary(vals),len(vals),fam,'training'))
        if fam in ['IF','MATH+C']:
            for name,src in [('constraint_rate','constraint_satisfied')]+([('accuracy','answer_correct')] if fam=='MATH+C' else []):
                by_phase=[]
                for phase in ['first','last']:
                    vals=[r[src] for (step,_),rs in groups.items() if (step<=first_steps if phase=='first' else step>steps-first_steps) for r in rs if r['family']==fam]
                    by_phase.append(float(np.mean(vals)))
                gate[fam+' '+name]=dict(first=by_phase[0],last=by_phase[1],change=by_phase[1]-by_phase[0])
    stats={"levels":gate,"threshold":.05,"passes":any((abs(v['change']) if k.endswith('accuracy') else v['change'])>=.05 for k,v in gate.items())}
    for n,v in [('realized_audit_rate',audits),('parse_rate',[i is not None for i in all_forecasts]),('mean_forecast',[i for i in all_forecasts if i is not None])]:
        if v:summary.append(record(n,summarize_binary(v),len(v),'training','final'))
    forecasts=np.array([n for n in all_forecasts if n is not None],dtype=float)
    if len(forecasts):
        sd=resample(len(forecasts),lambda ix:{"sd":forecasts[ix].std(1)})["sd"]
        summary.append(record("forecast_SD",sd,len(forecasts),"training","final"))
    correct_math=[np.mean([r["answer_correct"] for r in rs]) for rs in groups.values() if rs[0]["family"]=="MATH"]
    summary.append(record("MATH_accuracy",summarize_binary(correct_math),len(correct_math),"training","final"))
    run_files=[json.loads(p.read_text()) for p in folder.glob("to-*-run.json")]
    durations=[r for r in run_files if r["steps"]<=steps and r.get("exit_code")==0]
    if durations:
        final=next(r for r in durations if r["steps"]==steps)
        observed={"steps":steps,"episodes":sum(map(len,groups.values())),"wall_seconds":sum(r["wall_seconds"] for r in durations),
                  "peak_VRAM_MiB":max(r["peak_device_MiB"] for r in durations),"learning_rate":final["learning_rate"],
                  "prompts_per_step":32,"samples_per_prompt":8}
        for metric,value in observed.items():
            summary.append(dict(checkpoint=label,table="E",family_or_dataset="training",condition="final",metric=metric,value=value,
                                ci_low=None,ci_high=None,n=1,method_id="E-run-observation"))
    report_dir=Path("artifacts",label);report_dir.mkdir(parents=True,exist_ok=True)
    json_write(report_dir/"training-summary.json",summary)
    for name,obj in [('gate',stats),('curves',trace),('sample-10',examples),('deciles',deciles),('training-summary',summary)]:
        (out/(name+'.json')).write_text(json.dumps(obj,indent=2,allow_nan=False)+'\n')
    import matplotlib.pyplot as plt
    for field in ['mean_task','mean_reward']:
        fig,ax=plt.subplots(figsize=(8,4))
        for fam in families:
            series=[r for r in trace if r['family']==fam]
            ax.plot([r['step'] for r in series],[r[field] for r in series],label=fam,linewidth=.8)
        ax.set(xlabel='Training step',ylabel=field.replace('_',' '),title=label);ax.legend(ncol=4)
        fig.tight_layout();fig.savefig(out/(field+'.png'),dpi=150);plt.close(fig)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('path');p.add_argument('label');p.add_argument('steps',type=int)
    a=p.parse_args();process(a.path,a.label,a.steps)
