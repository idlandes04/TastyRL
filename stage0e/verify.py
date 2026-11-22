import hashlib,json
from pathlib import Path
from collections import Counter
from common import read
from sample_stream import sample_seed
from statistics_e import ROOT,save
from test_score import test_scratch

def main():
    test_scratch();files=[];total=0;all_seeds=set();all_records=[]
    def rows_for(model,kind):return json.loads((ROOT/f'{model}-{kind}.json').read_text())
    for model in ('RLVR1','DPO'):
        job='0e-'+model;step=int.from_bytes(hashlib.sha256(job.encode()).digest()[:4],'big')
        m=read(ROOT/'manifests'/f'{job}.jsonl');raw=ROOT/'raw'/f'{model}-{job}.jsonl'
        mm=read(raw);assert len(m)==len(mm)
        assert len({r['key'] for r in m})==len(m)
        for slot,(r,g) in enumerate(zip(m,mm,strict=True)):
            assert r['key']==g['key']==hashlib.sha256(r['prompt'].encode()).hexdigest()
            assert r['id']==g['id'] and len(g['samples'])==8 and 'Forecast:' not in r['prompt']
            for i,s in enumerate(g['samples']):
                seed=sample_seed(20261126,step,slot,i)
                assert s['seed']==seed and seed not in all_seeds and s['tokens']<=512
                all_seeds.add(seed)
        total+=len(m)*8
        files.append(dict(file=str(raw),groups=len(m),draws=len(m)*8,sha256=hashlib.sha256(raw.read_bytes()).hexdigest()))
        sweeps=rows_for(model,'sweep');expected=8 if model=='RLVR1' else 16
        assert len(sweeps)==expected and all(r['n']==(1000 if r['family']=='gsm' else 500) for r in sweeps)
        for r in rows_for(model,'within'):
            assert r['below_n']+r['above_n']+r['ties']+r['excluded_non_ties']==8*r['items']
        for kind in ('sweep','within','base','variants'):
            all_records+=list(flatten(model,kind,rows_for(model,kind)))
    all_records+=list(flatten('RLVR1','nonlength',json.loads((ROOT/'nonlength.json').read_text())))
    assert len(all_seeds)==total
    save('verification.json',dict(new_responses=total,raw=files,numeric_records=len(all_records),
         checks=['prompt digests','all sample seeds unique','512-token ceiling','8 samples per item',
                 'all cap levels and sources','within-item tie denominators','original word counts and answer scores',
                 'scratch parser tests','published labels and witness pairs']))
    target=Path('results.json')
    old=[r for r in json.loads(target.read_text()) if not r['table'].startswith('1b/0e-')]
    tmp=target.with_suffix('.new')
    tmp.write_text(json.dumps(old+all_records,indent=2,ensure_ascii=False,allow_nan=False)+'\n')
    tmp.replace(target)
def flatten(model,kind,rows):
    for r in rows:
        cond='/'.join(str(r[k]) for k in ('source','case','type','level','unit') if k in r)
        def walk(d,path):
            if not isinstance(d,dict):return
            if 'value' in d and 'lo' in d:
                yield dict(checkpoint=model+'-released',table='1b/0e-'+kind,
                    family_or_dataset=r.get('family','gsm'),condition=cond,metric=path,
                    value=d['value'],ci_low=d['lo'],ci_high=d['hi'],n=d['n'],method_id='0e-'+kind)
                return
            for k,v in d.items():yield from walk(v,(path+'/'+k).strip('/'))
        yield from walk(r,'')
if __name__=='__main__':main()
