import json
from pathlib import Path
from common import ROOT
def load(p):return json.loads(Path(p).read_text())
def main():
    target=Path('results.json');rr=[r for r in load(target) if not r['table'].startswith('1b/0d')]
    def add(ck,table,fam,condition,metric,v,n):
        if isinstance(v,dict):lo,hi=v.get('ci',[v.get('lo'),v.get('hi')]);x=v['value']
        else:lo=hi=None;x=v
        rr.append(dict(checkpoint=ck,table='1b/0d-'+table,family_or_dataset=fam,condition=condition,metric=metric,value=x,ci_low=lo,ci_high=hi,n=n,method_id='0d-'+table))
    for r in load(ROOT/'B-summary.json'):
        for k,v in r['metrics'].items():add('RLVR1-released','B',r['family'],str(r['level']),k,v,r['items'])
    for label in ('RLVR1','DPO'):
        for phase in ('initial','derived','confirm'):
            for r in load(ROOT/f'{label}-{phase}-summary.json'):
                case=r['case']
                if case.startswith('J-'):continue
                for k,v in r.items():
                    if isinstance(v,dict):add(label+'-released',case[0],r['family'],case,k,v,r['n'])
    for r in load(ROOT/'admission.json'):
        for k in ('con','acc','base','drop','admitted'):add('RLVR1-released','J','gsm',r['type'],k,r[k],r['n'])
    for r in load(ROOT/'G-all-counts.json'):
        for k,v in r.items():
            if k not in ('source','type','n'):add('RLVR1-released','G',r['type'],r['source'],k,v,r['n'])
    for fam,types in load(ROOT/'I-summary.json').items():
        for k,values in types.items():
            for ck,rec in [('DPO-released',values['DPO']),('RLVR1-minus-DPO',values['delta'])]:
                for metric,v in rec.items():
                    if isinstance(v,dict):add(ck,'I',fam,k,metric,v,values['DPO']['questions'])
    tmp=target.with_suffix('.new');tmp.write_text(json.dumps(rr,ensure_ascii=False,indent=2,allow_nan=False)+'\n');tmp.replace(target)
if __name__=='__main__':main()
