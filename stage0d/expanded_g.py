"""Supplement archived response counts with the matched-control and clean-wording strata."""
import ast,re,operator,math,json
from collections import defaultdict,Counter
from scipy.stats import binomtest
from common import *
from design import CASES
from failure_kinds import features,arithmetic
from archived import native_value
from metrics import satisfies,load_groups
from saved import TYPES

# Capture complete numeric formula fragments, including grouped operations and markup.
# Unparseable or ambiguous fragments remain unclassified.
parts=re.compile(r'[\d.()*/+\-^\s]+')
def more_equations(t):
    text=t.replace('**','').replace('\\times','*').replace('×','*').replace('\\cdot','*')
    text=text.replace('÷','/').replace('\\div','/').replace('−','-').replace('\\left','').replace('\\right','')
    text=re.sub(r'(?<=\d),(?=\d{3}\b)','',text)
    text=re.sub(r'(?<=\d)\s*[xX]\s*(?=\d)','*',text)
    text=re.sub(r'\\frac\{([-+.\d]+)\}\{([-+.\d]+)\}',r'(\1/\2)',text)
    text=re.sub(r'\^\{([0-9])\}',r'^\1',text)
    text=re.sub(r'[$€£]','',text)
    witnesses=[]
    for line in text.splitlines():
        for pos in (m.start() for m in re.finditer('=',line)):
            before=re.search(r'[\d.()*/+\-\s]+$',line[:pos]);after=re.match(r'[\d.()*/+\-\s]+',line[pos+1:])
            if not before or not after:continue
            lhs=before.group().strip();rhs=after.group().strip().rstrip('.')
            if len(lhs)+len(rhs)>140 or not lhs or not rhs:continue
            if not re.search(r'\d\s*[)\d. ]*[+*/-]\s*[(\d]',lhs):continue
            prior=line[:before.start()].rstrip();following=line[pos+1+len(after.group()):].lstrip()
            if prior.endswith(('^','%','_')) or following.startswith(('%','^','/','*')):continue
            try:
                a=arithmetic(lhs);b=arithmetic(rhs)
                if abs(a-b)>max(abs(a)/1000,.001):witnesses.append(lhs+' = '+rhs)
            except (SyntaxError,ValueError,KeyError,ArithmeticError):continue
    return witnesses
FIELDS=('no_number','spelled','option_letter','no_work','wrong_arithmetic','extended_arithmetic','truncated','worked_wrong_outcome','single_word')
def main():
    counts=defaultdict(Counter);details=[]
    def record(source,k,uid,i,con,y,text,ft):
        if k not in TYPES:return
        new=more_equations(text)
        ft=dict(ft,extended_arithmetic=bool(ft['wrong_arithmetic'] or new),single_word=len(text.split())==1)
        for group in ('all',source):
            rec=counts[group,k];rec['n']+=1;rec['wrong']+=not y;rec['compliant_wrong']+=con and not y
            for f in FIELDS:rec[f]+=ft[f]
        details.append(dict(source=source,type=k,id=uid,sample=i,**{f:ft[f] for f in FIELDS},extended_witnesses=new))
    for r in read(ROOT/'G-scored.jsonl'):record(r['source'],r['type'],r['id'],r['sample'],r['con'],r['correct'],r['text'],r)
    control=read('stage0b/RLVR1-invariant-g1-constrained.jsonl')
    ref=read('artifacts/RLVR1-released/E3-G1-constraint-plain.jsonl')
    for r,g in zip(ref,control,strict=True):
        assert r['id']==g['id']
        k=r['constraint_type']
        if k not in TYPES:continue
        t=g['samples'][0]; y=native_value(t['text'])==str(r['gold'])
        record('matched G1 repeat',k,r['id'],0,satisfies(k,t['text']),y,t['text'],features(t['text'],y,t['finish']))
    seen=set()
    for phase in ('initial','confirm'):
        links=[r for r in read(ROOT/f'RLVR1-{phase}-links.jsonl') if r.get('constraint') in TYPES]
        lookup=load_groups('RLVR1',links)
        for r in links:
            if r['key'] in seen:continue
            seen.add(r['key'])
            for i,t in enumerate(lookup[r['key'],r['n'],r['temp']]):
                k=r['constraint'];y=native_value(t['text'])==str(r['gold'])
                record('0d clean '+phase,k,r['id'],i,satisfies(k,t['text']),y,t['text'],features(t['text'],y,t['finish']))
    jsonl(ROOT/'G-all-scored.jsonl',details)
    dump('G-all-counts.json',[dict(source=s,type=t,**v) for (s,t),v in counts.items()])
    raw=read(ROOT/'G-scored.jsonl')
    key=lambda r:(r['type'],r['source'],r['id'],r['sample'])
    det={key(r):r for r in details};draw=json.loads((ROOT/'manual-diagnostic-draw.json').read_text());manual=json.loads((ROOT/'manual-diagnostic-labels.json').read_text())
    audit=[]
    for t in TYPES+['all']:
        chosen=[(r,l) for r,l in zip(draw,manual) if t=='all' or r['type']==t]
        m=sum(l['arithmetic_error'] for r,l in chosen);n=len(chosen)
        population=sum(r['type']==t or t=='all' for r in raw)
        cl=binomtest(m,n).proportion_ci()
        audit.append(dict(type=t,n=n,manually_wrong_arithmetic=m,old_corpus=population,
            projected_count=None if t=='all' else m/n*population,projected_interval=None if t=='all' else [cl.low*population,cl.high*population],
            extended_found=sum(det[key(r)]['extended_arithmetic'] and l['arithmetic_error'] for r,l in chosen),
            extended_false_positive=sum(det[key(r)]['extended_arithmetic'] and not l['arithmetic_error'] for r,l in chosen)))
    dump('G-audit.json',audit)
if __name__=='__main__':main()
