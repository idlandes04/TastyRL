"""Count reviewed hard-bound tasks and check for verbatim math items in IF text."""
import json
from pathlib import Path
from collections import Counter,defaultdict
import ahocorasick
import pyarrow.parquet as pq

root=Path('stage0e')
read=lambda path:[json.loads(s) for s in path.open()]
hard=read(root/'census-hard.jsonl')
draw=json.loads((root/'coding-draw.json').read_text())
labels=json.loads((root/'coding-labels.json').read_text())
assert len(labels)==len(draw) and len({r['task'] for r in hard})==len(draw)
types={'M':'Solve or explain a math problem','P':'Programming and software','T':'Transform text, summarize, translate, or reconstruct a question','W':'Compose original text or a plan','Q':'Answer, classify, reason, retrieve, or other'}
indexed={r['task']:labels[str(r['index'])] for r in draw}
counts=defaultdict(Counter)
for r in hard:
    counts[indexed[r['task']]][r['quantifier']+' '+r['unit']]+=1
rows=pq.read_table('data/rlvr.parquet').to_pylist()
norm=lambda x:' '.join(x.casefold().split())
targets=defaultdict(list)
for i,r in enumerate(rows):
    if r['dataset']!='ifeval':
        full=r['messages'][0]['content']; q=full.rsplit('Question:',1)[-1].strip()
        if len(q)>=24:targets[norm(q)].append(i)
automaton=ahocorasick.Automaton()
for q,ids in targets.items():automaton.add_word(q,(q,ids))
automaton.make_automaton()
overlap=[]
for i,r in enumerate(rows):
    if r['dataset']!='ifeval':continue
    q=norm(r['messages'][0]['content'])
    for end,(needle,source) in automaton.iter(q):
        overlap.append(dict(row=i,math_rows=source,start=end-len(needle)+1,matched=needle))
(root/'math-overlaps.json').write_text(json.dumps(overlap,ensure_ascii=False,indent=2)+'\n')
hard_ids={r['row'] for r in hard}
surviving={v['row'] for v in overlap}
out=dict(types=types,task_counts=counts,unique_tasks=len(draw),scanned_math_targets=len(targets),
         overlap_IF_rows=len(surviving),overlap_hard_rows=len(hard_ids&surviving),
         examples=[dict(row=r['row'],task=r['task'],unit=r['unit'],quantifier=r['quantifier'],N=r['N'])
                   for r in hard if indexed[r['task']]=='M'])
(root/'task-types.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print({types[k]:sum(v.values()) for k,v in counts.items()})
print('Source math question substring matches in IF: all, hard',len(surviving),len(hard_ids&surviving))
