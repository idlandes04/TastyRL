"""Publish verified results as each checkpoint finishes."""
from datetime import datetime,timezone
import json,os
from pathlib import Path
from prepare import ROOT,BRANCHES
from replay import save
from index_f import get

def flatten(model,table,family,condition,node,path=''):
    if not isinstance(node,dict):return
    if all(k in node for k in ('value','lo','hi','n')):
        yield dict(checkpoint=model,table='1b/0f-'+table,family_or_dataset=family,condition=condition,metric=path,
                   value=node['value'],ci_low=node['lo'],ci_high=node['hi'],n=node['n'],method_id='0f-'+table)
    else:
        for k,v in node.items():yield from flatten(model,table,family,condition,v,(path+'/'+k).strip('/'))

def update():
    grid=[];records=[]
    models=['DPO',*BRANCHES,'RLVR1']
    for model in ('DPO','RLVR1'):
        for tab in ('saved-work','saved-bins','saved-natural','fixed-natural'):
            for row in get(f'{model}-{tab}.json'):
                condition='/'.join(str(row[k]) for k in ('kind','source','condition','setting','side') if k in row)
                if 'bins' in row:
                    for b in row['bins']:records.extend(flatten(model,tab,row['family'],condition+'/bin'+str(b['bin']),b['acc'],'acc'))
                else:records.extend(flatten(model,tab,row.get('family','gsm500'),condition,row))
    for model in models:
        if not (ROOT/(model+'-receipt.json')).is_file():continue
        scores=get(model+'-summary.json')
        for row in scores:
            records.extend(flatten(model,row['section'],'gsm500',row['source']+'/'+row['condition'],row))
        grid.append([model]+[next(r['metrics']['acc'] for r in scores if r['section']=='replay' and r['condition']==c) for c in ('uncapped','1x','0.5x','N20')])
    live=Path('results.json')
    old=[r for r in json.loads(live.read_text()) if not r['table'].startswith('1b/0f-')]
    tmp=live.with_suffix('.partial');tmp.write_text(json.dumps(old+records,indent=2,ensure_ascii=False,allow_nan=False)+'\n');tmp.replace(live)
    report=Path('RESULTS.md');s=report.read_text();a=s.index('## Experiment 1b, Stage 0e')
    tag='### Stage 0f measured replay'
    if tag in s[:a]:s=s[:s.index(tag)]+s[a:];a=s.index('## Experiment 1b, Stage 0e')
    label=lambda v:f"{100*v['value']:.2f} [{100*v['lo']:.2f}, {100*v['hi']:.2f}]"
    txt=[tag,'',f'{len(grid)}/15 completed checkpoint rows. Accuracy (%) [95% question-bootstrap interval]. Each cell covers 500 questions and 4,000 responses.','',
        '| Checkpoint | Uncapped | 100% | 50% | N = 20 |','|---|---:|---:|---:|---:|']
    for name,*cells in grid:txt.append('| '+' | '.join([name,*map(label,cells)])+' |')
    tmp=report.with_suffix('.partial');tmp.write_text(s[:a]+'\n'.join(txt)+'\n\n'+s[a:]);tmp.replace(report)
    print(datetime.now(timezone.utc).isoformat(),len(grid),'verified rows;',len(records),'metrics',flush=True)
if __name__=='__main__':update()
