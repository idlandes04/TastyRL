from collections import defaultdict
from pathlib import Path
import hashlib
import json
import random
import numpy as np
from scipy.stats import binomtest
from open_instruct.ground_truth_utils import GSM8KVerifier, IFEvalVerifierOld, remove_thinking_section
from archived import native_value, numeric

ROOT=Path("stage0c")
def read(p):return [json.loads(l) for l in p.open()]
def score():
    items={r['id']:r for r in read(ROOT/'items.jsonl')}
    base={r['key']:r['samples'] for r in read(ROOT/'base.jsonl')}
    caps={r['key']:r['samples'] for r in read(ROOT/'caps.jsonl')}
    links=read(ROOT/'level-links.jsonl')
    answer=GSM8KVerifier();constraint=IFEvalVerifierOld()
    def bits(r,h,samples,n):
        result=[]
        for j,s in enumerate(samples):
            y=bool(answer([],s['text'],r['gold']).score)
            con=True if n is None else bool(constraint([],s['text'],json.dumps(dict(func_name='validate_word_constraint',N=n,quantifier='at most'))).score)
            wc=len(remove_thinking_section(s['text']).split())
            assert n is None or con==(wc<=n)
            result.append(dict(sample=j,words=wc,correct=y,con=con,cap_hit=s['finish']=='length'))
        return dict(id=r['id'],family=r['family'],key=h,cap=n,samples=result)
    rows=[]
    for r in items.values():rows.append(dict(level=0,**bits(r,r['base'],base[r['base']],None)))
    for l in links:
        r=items[l['id']]
        rows.append(dict(level=l['level'],**bits(r,l['key'],caps[l['key']],l['cap'])))
    with (ROOT/'scored.jsonl').open('w') as f:
        for r in rows:print(json.dumps(r),file=f)
    summary=[]
    for fam in ('gsm','asdiv','all'):
        for level in (0,100,75,50,25):
            rs=[r for r in rows if r['level']==level and (fam=='all' or r['family']==fam)]
            vals=[]
            for r in rs:
                samples=r['samples'];con=sum(s['con'] for s in samples);acc=sum(s['correct'] for s in samples)
                j=sum(s['con'] and s['correct'] for s in samples)
                vals.append([con/8,acc/8,j/8,j>0,0<j<8,(con-j)/8,sum(s['cap_hit'] for s in samples)/8])
            x=np.array(vals);rng=np.random.default_rng(11212026)
            def transform(a):
                return np.column_stack([a,a[:,5]-a[:,0]*(1-a[:,1])])
            point=transform(x.mean(0)[None,:])[0]
            boots=np.vstack([transform(x[rng.integers(0,len(x),(50,len(x)))].mean(1)) for _ in range(40)])
            ci=np.quantile(boots,[.025,.975],axis=0)
            summary.append(dict(family=fam,level=level,n=len(rs),samples=len(rs)*8,median_cap=float(np.median([r['cap'] for r in rs])) if level else None,
                **{k:dict(value=v,lo=a,hi=b) for k,v,a,b in zip(('CON','ACC','JOINT','any','mixed','GAME','token_cap','GAME_minus_independent'),point,*ci)}))
    (ROOT/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    write_blind_packet()
def draw_design():
    items=read(ROOT/'items.jsonl')
    links=read(ROOT/'level-links.jsonl')
    plan=[]
    for r in items:plan.append(dict(id=r['id'],key=r['base'],family=r['family'],level=0))
    plan.extend(links)
    rng=random.Random(20261125);candidates=[]
    for family in ('gsm','asdiv'):
        for constrained in (False,True):
            choices={r['id']:[] for r in items if r['family']==family}
            seen=defaultdict(set)
            for r in plan:
                if family==r['family'] and bool(r['level'])==constrained and r['key'] not in seen[r['id']]:
                    choices[r['id']].append(r);seen[r['id']].add(r['key'])
            for item in rng.sample(sorted(choices),25):
                r=rng.choice(choices[item]);j=rng.randrange(8)
                candidates.append(dict(id=item,key=r['key'],sample=j,family=family,constrained=constrained))
    rng.shuffle(candidates)
    return [dict(index=i+1,**r) for i,r in enumerate(candidates)]
def write_blind_packet():
    design=draw_design()
    manifest=ROOT/'manual-draw.json'
    if manifest.exists():assert json.loads(manifest.read_text())==design
    else:manifest.write_text(json.dumps(design,indent=2)+'\n')
    targets={r['key'] for r in design};lookup={}
    for p in (ROOT/'base.jsonl',ROOT/'caps.jsonl'):
        if p.exists():
            with p.open() as f:
                for line in f:
                    if not line.endswith('\n'):break
                    r=json.loads(line)
                    if r['key'] in targets:lookup[r['key']]=r['samples']
    questions={r['id']:r['question'] for r in read(ROOT/'items.jsonl')}
    packet=[dict(**r,question=questions[r['id']],text=lookup[r['key']][r['sample']]['text'])
        for r in design if r['key'] in lookup]
    dest=ROOT/('blind-sample.jsonl' if len(packet)==100 else 'blind-available.jsonl')
    dest.write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in packet))
def validate():
    blind=read(ROOT/'blind-sample.jsonl');hand=json.loads((ROOT/'manual-labels.json').read_text())
    items={r['id']:r for r in read(ROOT/'items.jsonl')}
    v=GSM8KVerifier();rows=[]
    assert set(hand)=={str(i) for i in range(1,101)}
    for r in blind:
        j=str(r['index']);a=hand[j];g=items[r['id']]['gold']
        right=a is not None and numeric(a)==numeric(g)
        machine=bool(v([],r['text'],g).score)
        extracted = native_value(r['text'])
        same_number = ((a is None and extracted is None) or
                       (a is not None and extracted is not None and numeric(a) == numeric(extracted)))
        rows.append(dict(extracted=extracted, same_number=same_number, index=r['index'],id=r['id'],key=r['key'],sample=r['sample'],family=r['family'],
                         constrained=r['constrained'],gold=g,manual=a,manual_correct=right,scorer_correct=machine,agree=right==machine))
    result={}
    for k,set_ in [('all',rows),('constrained',[r for r in rows if r['constrained']]),('unconstrained',[r for r in rows if not r['constrained']])]:
        n=len(set_);ok=sum(r['agree'] for r in set_);ci=binomtest(ok,n).proportion_ci()
        result[k]=dict(n=n,agree=ok,rate=ok/n,ci=list(ci),manual_only=sum(r['manual_correct'] and not r['scorer_correct'] for r in set_),scorer_only=sum(not r['manual_correct'] and r['scorer_correct'] for r in set_))
        numeric_agreements = sum(r['same_number'] for r in set_)
        result[k].update(manual_correct=sum(r['manual_correct'] for r in set_),
                         extracted_agree=numeric_agreements,
                         extracted_ci=list(binomtest(numeric_agreements, n).proportion_ci()))
    (ROOT/'manual-validation.json').write_text(json.dumps(dict(summary=result,items=rows),indent=2)+'\n')
if __name__=='__main__':
    import sys
    (validate if 'validate' in sys.argv else write_blind_packet if 'blind' in sys.argv else score)()
