"""Read the complete published mixed file in its original ordering."""
import hashlib
import json
import re
from collections import Counter
from pathlib import Path
import pyarrow.parquet as pq
from common import jsonl

ROOT=Path('stage0e')
def main():
    source=Path('data/rlvr.parquet')
    rows=pq.read_table(source).to_pylist()
    concepts={'validate_word_constraint':'words','verify_sentence_constraint':'sentences'}
    counts=Counter(); active=Counter(); length=[]; hard=[]
    domain=Counter(r['dataset'] for r in rows)
    for i,row in enumerate(rows):
        if row['dataset']!='ifeval':
            assert row['constraint_type'] is None and row['constraint'] is None
            continue
        truth=json.loads(row['ground_truth']);fn=truth['func_name'];active[fn]+=1
        if fn not in concepts:continue
        unit=concepts[fn];q=truth['quantifier'];n=truth['N']
        text=row['messages'][0]['content']
        pattern=rf'Answer with {q} {n} {unit}\.?'
        sub,k=re.subn(pattern,'',text,flags=re.I)
        counts[unit,q]+=1
        record=dict(row=i,text=text,task=sub.strip(),unit=unit,quantifier=q,N=n,matched=k)
        length.append(record)
        if q in ('at most','at least'): hard.append(record)
    jsonl(ROOT/'census-length.jsonl',length)
    jsonl(ROOT/'census-hard.jsonl',hard)
    (ROOT/'census.json').write_text(json.dumps(dict(total=len(rows),dataset=domain,functions=active,
        bounds=[dict(unit=u,quantifier=q,count=n) for (u,q),n in sorted(counts.items())],
        hard=len(hard),length=len(length),sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
        unique_hard_rendered=len(set(r['text'] for r in hard)),unique_hard_base=len(set(r['task'] for r in hard)),
        attachment_matches=Counter(r['matched'] for r in length)),indent=2)+'\n')
if __name__=='__main__':main()
