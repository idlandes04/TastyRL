"""Enumerate and size each public larger-model RL snapshot by metadata alone."""
import concurrent.futures
import csv
import json
import re
from pathlib import Path
from catalog import download

root=Path('stage0f')
models=json.loads((root/'larger-checkpoints.json').read_text())
notes=json.loads((root/'larger-sources.json').read_text())
def measure(entry):
    m,ref=entry
    repo=m['repo'];sha=ref['targetCommit'];branch=ref['name']
    path=root/'sources'/(repo.rsplit('/',1)[-1]+'-'+branch+'-tree.json')
    download(f'https://huggingface.co/api/models/{repo}/tree/{sha}?recursive=true',path)
    tree=json.loads(path.read_text())
    files={f['path']:f['size'] for f in tree if f['type']=='file'}
    weights={k:v for k,v in files.items() if re.fullmatch(r'model(?:-\d+-of-\d+)?\.safetensors',k)}
    if not weights:weights={k:v for k,v in files.items() if re.fullmatch(r'pytorch_model(?:-\d+-of-\d+)?\.bin',k)}
    assert weights,(repo,branch,files.keys())
    support={'config.json','generation_config.json','model.safetensors.index.json','pytorch_model.bin.index.json','tokenizer.json','tokenizer_config.json','vocab.json','merges.txt','special_tokens_map.json','added_tokens.json','chat_template.jinja'}
    total=sum(weights.values())+sum(v for k,v in files.items() if k in support)
    return dict(repo=repo,branch=branch,revision=sha,weight_bytes=sum(weights.values()),download_bytes=total,
                dataset=notes[repo]['dataset'],BF16_GiB=m['memory']['BF16']['estimated_GiB'],
                int8_GiB=m['memory']['8-bit']['estimated_GiB'],int4_GiB=m['memory']['4-bit']['estimated_GiB'])
jobs=[]
for m in models:
    if 'Instruct' not in m['repo']:continue
    f=root/'sources'/(m['repo'].split('/')[-1]+'-refs.json')
    for ref in json.loads(f.read_text())['branches']:
        if re.fullmatch(r'step_\d+',ref['name']):jobs.append((m,ref))
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool:rows=list(pool.map(measure,jobs))
rows.sort(key=lambda r:(r['repo'],int(r['branch'].split('_')[1])))
with (root/'larger-rl-snapshots.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
print(len(rows),'released RL snapshot metadata records')
