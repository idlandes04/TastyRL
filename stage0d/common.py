import json
from pathlib import Path
ROOT=Path('stage0d')
def read(path):
    with Path(path).open() as f:return [json.loads(s) for s in f]
def jsonl(path,rows):
    content=''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows)
    p=Path(path)
    if p.exists():assert p.read_text()==content,p
    else:p.write_text(content)
def dump(name,value):
    p=ROOT/name
    tmp=p.with_suffix('.tmp');tmp.write_text(json.dumps(value,ensure_ascii=False,indent=2,allow_nan=False)+'\n');tmp.replace(p)
