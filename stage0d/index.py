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
    for k,v in load(ROOT/'C3-natural.json').items():
        add('RLVR1-released','C','gsm','C3-greedy-base-natural',k,v,500)
    for r in load(ROOT/'greedy-census.json'):
        for k,v in r.items():
            if k not in ('type','n'):add('RLVR1-released','G',r['type'],'original greedy manual census',k,v,r['n'])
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
    for r in load(ROOT/'D-ratios.json'):
        for k in ('q25','median','q75'):add('DPO-released','D',r['family'],r['case'],'cap_use_'+k,r[k],r['n'])
    for key,v in load(ROOT/'paired.json').items():
        case=key.split('/')[0];tab=case[0]
        add('paired-contrast',tab,case,key,'paired_difference',v,v['n'])
    precision=load(ROOT/'precision.json')
    add('RLVR1-released','K','all weights','on-disk','not_BF16_representable',precision['non_bf16_representable'],precision['elements'])
    for k in ('rollout','learn','eval'):
        data=load(ROOT/f'L-{k}.json')
        for field in ('seconds','reference_seconds','update_seconds','peak_allocated','peak_reserved'):
            if field in data:add('discarded-FP32-trial','L','arithmetic',k,field,data[field],1)
    for key,r in load(ROOT/'M.json')['rows'].items():
        for opt in ('eight_bit','bf16_moments'):
            if opt in r:
                for k,v in r[opt].items():add('discarded-gradient-replay','M',key,opt,k,v,r['elements'])
    source=load(ROOT/'seed-check.json')
    for k in ('cross_collisions','within_collisions'):add('sampling-seeds','N','generation','seeds-1-and-2',k,source[k],source['per_run']*2)
    tmp=target.with_suffix('.new');tmp.write_text(json.dumps(rr,ensure_ascii=False,indent=2,allow_nan=False)+'\n');tmp.replace(target)
if __name__=='__main__':main()
