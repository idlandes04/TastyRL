"""Check saved conditional denominators, endpoint baselines and model-card metadata."""
import csv
import json
from pathlib import Path
from prepare import ROOT
from replay import save

def check():
    types={};cases={}
    def get(name):return json.loads((ROOT/name).read_text())
    for model in ('RLVR1','DPO'):
        rows=get(model+'-saved-work.json')
        found={r['condition'] for r in rows if r['kind']=='type'}
        assert len(found)==17
        types[model]=len(found);cases[model]=len(rows)
        for r in rows:
            assert r['no_work_n']+r['with_work_n']==r['responses']
            assert r['no_work_n']==round(r['responses']*r['no_work']['value'])
            for metric,count in [('accuracy_without','no_work_n'),('accuracy_with','with_work_n')]:
                assert r[metric]['draws']==r[count] if r[count] else r[metric] is None
        for r in get(model+'-saved-bins.json'):
            assert sum(b['draws'] for b in r['bins'])==r['paired_items']*(1 if 'greedy' in r['source'] else 8)
        expected=next(r['metrics']['acc'] for r in json.loads(Path('stage0e',model+'-variants.json').read_text()) if r['case']=='uncapped')
        for r in get(model+'-fixed-natural.json'):assert abs(r['acc']['value']-expected['value'])<1e-12
    catalog=get('larger-checkpoints.json')
    assert {r['repo'] for r in catalog}==get('larger-sources.json').keys()
    for fam in ('7B','13B','32B'):
        rs=[r for r in catalog if '-'+fam in r['repo']]
        assert all(r['params']==rs[0]['params'] and r['memory']==rs[0]['memory'] for r in rs)
        assert all(r['weights_bytes']<r['download_bytes'] for r in rs)
    with (ROOT/'larger-rl-snapshots.csv').open() as f:snaps=list(csv.DictReader(f))
    assert len(snaps)==len({(r['repo'],r['branch']) for r in snaps})
    save('saved-verification.json',dict(non_length_types=types,work_cells=cases,named_policy_checkpoints=len(catalog),rl_branch_snapshots=len(snaps)))
if __name__=='__main__':check()
