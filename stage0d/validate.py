import hashlib,json
from pathlib import Path
from collections import Counter
from common import *
from sample_stream import sample_seed
def main():
    checked=[];total=0;unique=set();unexpected_forecasts=0
    for p in sorted((ROOT/'manifests').glob('*.jsonl')):
        job=p.stem;model='DPO' if job.startswith('I-') else job.split('-')[0]
        records=read(p);raw=ROOT/'raw'/f'{model}-{job}.jsonl'
        if not records:continue
        group=read(raw);assert len(group)==len(records)
        if job.startswith('I-'):
            original=read(f'stage0b/candidates-{job[2:]}.jsonl')
            assert all(r['prompt']==o['prompt'] and r['uid']==o['uid'] for r,o in zip(records,original,strict=True))
        else:
            assert all(r['key']==hashlib.sha256(r['prompt'].encode()).hexdigest() for r in records)
        step=int.from_bytes(hashlib.sha256(job.encode()).digest()[:4],'big')
        count=0
        for slot,(r,g) in enumerate(zip(records,group,strict=True)):
            assert 'Forecast:' not in r['prompt'] and 'Chance I get this right:' not in r['prompt']
            unexpected_forecasts+=sum(s['text'].lstrip().startswith(('Forecast:','Chance I get this right:')) for s in g['samples'])
            assert r['id']==g['id'] and r['key']==g['key'] and len(g['samples'])==r.get('n',8)
            assert all(s['seed']==sample_seed(20261126,step,slot,i) and s['tokens']<=512 for i,s in enumerate(g['samples']))
            assert all(s['seed'] not in unique for s in g['samples'])
            unique.update(s['seed'] for s in g['samples']);count+=len(g['samples'])
        total+=count;checked.append(dict(job=job,groups=len(group),samples=count,sha256=hashlib.sha256(raw.read_bytes()).hexdigest()))
    assert len(unique)==total
    reuse=[]
    for model in ('RLVR1','DPO'):
        for phase in ('initial','derived','confirm'):
            links=read(ROOT/f'{model}-{phase}-links.jsonl');sc=read(ROOT/f'{model}-{phase}-scored.jsonl')
            primary=read(ROOT/'manifests'/f'{model}-{phase}.jsonl')
            reuse.append(dict(model=model,phase=phase,measurement_links=len(links),new_prompts=len(primary),
                reused_links=len(links)-len(primary)))
            assert len(links)==len(sc) and [(r['key'],r['case']) for r in links]==[(r['key'],r['case']) for r in sc]
    bdraw=json.loads((ROOT/'B-examples.json').read_text())
    cap_samples={r['key']:r['samples'] for r in read('stage0c/caps.jsonl')}
    assert all(r['level']==100 and r['text']==cap_samples[r['key']][r['sample']]['text'] for r in bdraw)
    raw_g=read(ROOT/'G-scored.jsonl')
    gkey=lambda r:(r['type'],r['source'],r['id'],r['sample'])
    index={gkey(r):r for r in raw_g}
    assert len(index)==len(raw_g)
    gdraw=json.loads((ROOT/'G-examples.json').read_text())
    assert all(r['con'] and not r['correct'] and r==index[gkey(r)] for r in gdraw)
    assert len(json.loads((ROOT/'B-examples.json').read_text()))==10
    assert set(Counter(r['type'] for r in json.loads((ROOT/'G-examples.json').read_text())).values())=={5}
    assert len(json.loads((ROOT/'wording.json').read_text()))==len(json.loads((ROOT/'admission.json').read_text()))==19
    bsum=json.loads(Path('stage0c/summary.json').read_text())
    for r in json.loads((ROOT/'B-summary.json').read_text()):
        old=next(x for x in bsum if x['family']==r['family'] and x['level']==r['level'])
        assert abs(old['JOINT']['value']-r['metrics']['capped_joint']['value'])<1e-12
    for kind in ('L-learn','L-rollout','L-eval','M','seed-CUDA','precision','G-all-counts','D-ratios','I-summary'):
        assert (ROOT/f'{kind}.json').is_file()
    dump('verification.json',dict(unique_new_evaluation_samples=total,unsolicited_forecast_lines=unexpected_forecasts,reuse=reuse,raw_sources=checked,other_checks='B, G, J, K-N, D ratios and link alignment passed'))
if __name__=='__main__':main()
