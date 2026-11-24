"""Record input hashes, revisions and local inference dependencies."""
import hashlib
import importlib.metadata
import json
from pathlib import Path
from protocol_h import save
root=Path('experiment2')
files=[Path(p) for p in ['data/gsm-test.parquet','stage0c/items.jsonl',
       'experiment1b/inputs/gsm.jsonl','stage0c/base.jsonl','stage0d/raw/DPO-DPO-initial.jsonl',
       'scripts/sample_stream.py','stage0b/archived.py','stage0d/infer.py',
       'stage0d/design.py','experiment1b/protocol.py']]
files.extend(sorted((root/'manifests').glob('*.jsonl')))
files.extend(sorted((root/'stage_b').glob('audit-*.jsonl')))
files.extend([root/'stage_b/E1.jsonl',root/'stage_b/variants.jsonl',root/'stage_b/validity-labels.jsonl'])
sha={}
for p in files:
    with p.open('rb') as f: sha[str(p)]=hashlib.file_digest(f,'sha256').hexdigest()
save(root/'provenance.json',dict(inputs_sha256=sha,versions={
    name:importlib.metadata.version(name) for name in ('torch','vllm','numpy','nltk','transformers','pyarrow')},
    decoding=dict(temperature=1,draws=8,max_new_tokens=512,dtype='float32',tf32=False),
    model_revisions={'DPO':'c4b0485961ab24c2433b090f3b922f0913a9290f','RLVR1':'12cb33498d26b411c38ac3ca9df27180a1d291b8'}))
