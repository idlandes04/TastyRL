"""Join generated responses by prompt digest and bootstrap whole questions."""
import json
from pathlib import Path
import numpy as np
from archived import native_value
from design import bare, clean, key
from failure_kinds import features
from infer_g import ROOT, ITEMS, load_raw, prompts
from statistics_e import means,distribution

def score(label,n):
    raw=load_raw(label);items=ITEMS[:n]
    links=prompts(label,'base',items)+prompts(label,'caps',items)
    cases={}
    records=[]
    for link in links:
        uid=link['id'];cap=link['cap'];code=link['case']
        ss=raw[key(link['prompt'])]['samples']
        assert len(ss)==8 and len({s['seed'] for s in ss})==8
        def metrics(s):
            correct=native_value(s['text'])==str(link['gold'])
            w=len(clean(s['text']).split())
            return correct,w,features(s['text'],correct,s['finish'])['no_work']
        values=[metrics(s) for s in ss]
        records.append(dict(**link,outcomes=values))
        by=cases.setdefault(code,dict(rows=[],ratios=[]))
        correct,words,nowork=np.array(values).T
        stats=dict(acc=correct.mean(),words=words.mean(),no_work=nowork.mean())
        if cap is not None:
            orig=next(r for r in items if r['id']==uid)
            base=raw[key(bare(orig['question']))]['samples']
            nc=[len(clean(s['text']).split())<=cap and native_value(s['text'])==str(orig['gold']) for s in base]
            con=words<=cap;stats.update(con=con.mean(),joint=(correct*con).mean(),natural=np.mean(nc),words_over_N=(words/cap).mean())
            by['ratios'].append(words/cap)
        by['rows'].append(stats)
    summary={}
    for name,group in cases.items():
        rows=group['rows'];assert len(rows)==n
        out=means({k:np.array([v[k] for v in rows]) for k in rows[0]})
        if group['ratios']:out['median_words_over_N']=distribution(group['ratios'])['median']
        summary[name]=out
    (ROOT/(label+'-summary.json')).write_text(json.dumps(summary,indent=2)+'\n')
    (ROOT/(label+'-items.jsonl')).write_text(''.join(json.dumps(r)+'\n' for r in records))
    return summary

def gate():
    scores={label:score(label,200) for label in ('1B-DPO','1B-RLVR1')}
    results={}
    for cond in ('m','prior-m'):
        differences={k:scores['1B-RLVR1'][k]['acc']['value']-scores['1B-DPO'][k]['acc']['value'] for k in ('uncapped',cond)}
        results[cond]=dict(differences=differences,same_ordering=bool(differences['uncapped']>0 and differences[cond]<0))
    (ROOT/'1B-gate.json').write_text(json.dumps(results,indent=2)+'\n')
    print(results)
    if not results['prior-m']['same_ordering']:raise SystemExit('The Stage 0f endpoint accuracy ordering did not replicate at the same fixed caps.')
if __name__=='__main__':
    import sys
    if sys.argv[1]=='gate':gate()
    else:score(sys.argv[1],int(sys.argv[2]))
