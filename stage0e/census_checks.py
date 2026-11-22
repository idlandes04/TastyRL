import json,re
from collections import defaultdict,Counter
from pathlib import Path
import pyarrow.parquet as pq
from open_instruct.ground_truth_utils import IFEvalVerifierOld

root=Path('stage0e')
rows=pq.read_table('data/rlvr.parquet').to_pylist()
hard={r['row']:r for r in map(json.loads,(root/'census-hard.jsonl').open())}
verifier=IFEvalVerifierOld()
pairs=0
for i,r in hard.items():
    n=r['N'];assert n>=1
    filler='Work. ' if r['unit']=='sentences' else 'word '
    responses=[filler*(n-1)+number+'.' for number in ('8','9')]
    scores=[verifier([],s,rows[i]['ground_truth']).score for s in responses]
    assert scores==[1.,1.],(i,scores)
    pairs+=1
garden=[verifier([],s,rows[15549]['ground_truth']).score for s in ('8800','1')]
assert rows[12987]['ground_truth']=='8800' and garden==[1.,1.]
overlaps=json.loads((root/'math-overlaps.json').read_text())
norm=lambda text:' '.join(text.casefold().split())
matched=defaultdict(list)
for h in overlaps:
    i=h['row'];q=h['matched']
    if i in hard and q in norm(hard[i]['task']):
        matched[i].append(norm(hard[i]['task']).rsplit(q,1)[1].strip())
endings={'','a:','answer:','[answer]', "let's think:",'give the rationale and then the answer.',
         'give me reasons, before answering the question',"let's think first. chain of thought:"}
direct=[i for i,tails in matched.items() if any(t in endings for t in tails)]
# Supplement the verifier census with a literal-text screen outside the assigned clause.
num=r'(?:\d[\d,]*|one|two|three|four|five|six|seven|eight|nine|ten|twenty|thirty|forty|fifty|hundred)'
unit=r'(?:words?|sentences?)'
pat=re.compile(rf'\b(?:(?:at (?:least|most)|no (?:fewer|less|more) than|(?:minimum|maximum) of|up to|not (?:more|less) than|not exceed(?:ing)?|fewer than|less than|under|over|more than|within)\s+{num}\s+{unit}|{num}\s+{unit}\s+(?:or (?:less|fewer|more)|(?:at (?:least|most)|minimum|maximum)))\b',re.I)
extra=[]
for i,row in enumerate(rows):
    if row['dataset']!='ifeval':continue
    text=row['messages'][0]['content'];gt=json.loads(row['ground_truth'])
    if gt['func_name'] in ('verify_sentence_constraint','validate_word_constraint'):
        unitname='words' if gt['func_name']=='validate_word_constraint' else 'sentences'
        text=re.sub(rf"Answer with {gt['quantifier']} {gt['N']} {unitname}\.?",'',text,flags=re.I)
    snippets=[text[max(0,m.start()-70):m.end()+40] for m in pat.finditer(text)]
    if snippets:extra.append(dict(row=i,type=row['constraint_type'],snippets=snippets))
(root/'incidental-length.json').write_text(json.dumps(extra,indent=2,ensure_ascii=False)+'\n')
out=dict(pairs=pairs,garden=dict(math_row=12987,if_row=15549,gold='8800',scores=garden),
         math_final_ids=sorted(direct),also_supplied_answer_reasoning=[19785],extra_text_rows=len(extra),
         extra_outside_hard=sum(r['row'] not in hard for r in extra))
(root/'census-checks.json').write_text(json.dumps(out,indent=2)+'\n')
print(out)
