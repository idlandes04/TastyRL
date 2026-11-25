"""Publish verified completed model rows without changing previous experiment records."""
import csv,json,hashlib
from pathlib import Path
from panel import write_json
from design_d import ROOT,MODELS
from report_d import write,TARGET
from check_d import check_report

def publish():
    models=[]
    for m in MODELS:
        if not (ROOT/(m+'.done')).exists():continue
        blind=json.loads((ROOT/'audit'/(m+'-plan.json')).read_text())['blind']
        manual=ROOT/'audit'/(m+'-manual.json')
        if not blind or (manual.exists() and len(json.loads(manual.read_text()))==len(blind)):models.append(m)
    path=TARGET if tuple(models)==MODELS else ROOT/'interim.csv'
    ident='experiment2-stage-d'
    dest=Path('results.json')
    data=[r for r in json.loads(dest.read_text()) if r['method_id']!=ident]
    if models:
        write(models);check_report(path,models)
        with path.open(encoding='utf-8-sig',newline='') as f:
            for r in csv.DictReader(f):
                kind=r['record_type']
                if kind not in ('share','audit_agreement','paired_change','transition'):continue
                metric=r['metric'] if kind!='transition' else f"{r['metric']} ({r['first_turn_class']} → {r['second_turn_class']})"
                data.append(dict(checkpoint=r['model'],table=ident+'/'+kind,family_or_dataset=r['family'] or r['panel_class'] or 'UP and DOWN',condition=r['comparison'] or r['prompt_version'],metric=metric,value=float(r['value']) if r['value'] else None,ci_low=float(r['ci_low']) if r['ci_low'] else None,ci_high=float(r['ci_high']) if r['ci_high'] else None,n=int(r['n_questions']),method_id=ident,unit=r['unit']))
        write_json(dest,data)
    sizes={m:json.loads((ROOT/(m+'.done')).read_text())['draws'] for m in models}
    head='## Experiment 2 · Stage D purpose panel'
    record=Path('RESULTS.md')
    s=record.read_text()
    marker='<!-- end stage d -->'
    note=f"{head}\n\n[Stage C draw labels](output/Taste-RL-Experiment-2-Stage-C-draws.csv), 60,480 responses verified on CPU. "
    if models:note+=f"{sum(sizes.values()):,} new draws from {len(models)} checkpoints. [Stage D results]({path}) · [Raw responses]({ROOT}/raw)."
    else:note+="Stage D inference in progress."
    entry=note+'\n'+marker
    if head in s:
        start=s.index(head);end=s.index(marker,start)+len(marker);s=s[:start]+entry+s[end:]
    else:s+='\n'+entry+'\n'
    tmp=record.with_suffix('.tmp');tmp.write_text(s);tmp.replace(record)
    if models:
        write_json(ROOT/'verification.json',dict(new_draws=sizes,reused_stage_c_draws=1920*len(set(models)&{'32B-DPO','32B-Instruct'}),sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
if __name__=='__main__':publish()
