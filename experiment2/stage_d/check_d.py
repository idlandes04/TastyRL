"""Independent manifest and report checks against Stage C and raw output."""
import csv,json
from collections import Counter,defaultdict
from pathlib import Path
import numpy as np
from design_d import ROOT,CROOT,MODELS,LARGE,SMALL_PANEL,BY_ID,SUFFIX,FOLLOW,NATIVE
from panel import load_lines
from model_io import chat
from design import key as hash_prompt
from score import CLASSES,classify
from report_d import TARGET

def check_inputs():
    c={(x["item_id"],x["version"]):x for x in load_lines(CROOT/"manifests/subset.jsonl")}
    wanted={r['item_id'] for _,r in SMALL_PANEL}
    for m in MODELS:
        rows=load_lines(ROOT/'manifests'/(m+'.jsonl'))
        assert set(r['item_id'] for r in rows)=={u for u in wanted if "step_" not in m or BY_ID[u]['cls']=="DOWN"}
        plan=json.loads((ROOT/'audit'/(m+'-plan.json')).read_text())
        counts=Counter((v,BY_ID[u]['cls']) for u,v,i in plan['blind'])
        assert all(n==(30 if v=='D1' or 'step_' in m else 15) for (v,k),n in counts.items())
        assert len(set(map(tuple,plan["blind"])))==len(plan["blind"]) and set(Counter((v,BY_ID[u]['cls']) for u,v,i in plan['examples']).values())=={10}
        parents={g['item_id']:g for g in load_lines(CROOT/'raw'/(m+'.jsonl')) if g['version']=='C'} if m in LARGE else {}
        for r in rows:
            u,v,i=r['item_id'],r['version'],r['sample'];q=BY_ID[u]['question'];expected=c[u,'C']['seeds'][i-1]
            assert r['seeds']==[expected] and hash_prompt(r['prompt'])==r['key']
            if v in ('B','C'):assert r['prompt']==c[u,v]['prompt']
            elif v=='D6':
                text=parents[u]['samples'][i-1]['text']
                assert c[u,'C']['prompt']+text+'<|endoftext|>\n<|user|>\n'+FOLLOW+'\n<|assistant|>\n'==r['prompt']
                assert r['first_turn_text_sha256']==hash_prompt(text)
            else:
                user=('Round to the nearest whole number. '+q if v=='D4' else q+SUFFIX[v])+'\n\n'+NATIVE
                assert chat([('user',user)])==r['prompt']
        print(m,len(rows),'manifest draws verified',flush=True)

def check_report(path,models):
    with path.open(encoding="utf-8-sig",newline="") as f:rows=list(csv.DictReader(f))
    for m in models:
        tab=[r for r in rows if r['model']==m]
        groups=defaultdict(dict);cache={}
        def add(u,v,i,s):
            z=classify(s['text'],BY_ID[u]);k=u,v,i
            assert k not in cache; cache[k]=(s,z)
            groups[BY_ID[u]['cls'],v].setdefault(u,[]).append((z['label'],z['round_word']))
        if m in LARGE:
            for g in load_lines(CROOT/'raw'/(m+'.jsonl')):
                if g['version'] in ('B','C') and BY_ID[g['item_id']]['cls'] in ('UP','DOWN'):
                    for i,s in enumerate(g['samples'],1):add(g['item_id'],g['version'],i,s)
        new=load_lines(ROOT/'raw'/(m+'.jsonl'));manifest=load_lines(ROOT/'manifests'/(m+'.jsonl'))
        for g,p in zip(new,manifest,strict=True):
            assert g['key']==p['key'] and g['samples'][0]['seed']==p['seeds'][0]
            add(p['item_id'],p['version'],p['sample'],g['samples'][0])
        assert len(cache)==(7200 if m in LARGE else 960 if 'step_' in m else 1920)
        for (c,v),data in groups.items():
            assert len(data)==120 and all(len(ss)==4 for ss in data.values())
            shares=[r for r in tab if r['record_type']=='share' and r['prompt_version']==v and r['panel_class']==c]
            assert len(shares)==7
            for r in shares:
                metric=r['metric']
                per=[sum(t[1] if metric=='round word' else t[0]==metric for t in ss) for ss in data.values()]
                assert int(r['numerator'])==sum(per) and int(r['denominator'])==480
                assert abs(float(r['value'])-100*sum(per)/480)<1e-9
            if v=='B':continue
            changes=[r for r in tab if r['record_type']=='paired_change' and r['prompt_version']==v and r['panel_class']==c]
            assert len(changes)==7
            for r in changes:
                ids=[u for u in data if not r['family'] or BY_ID[u]['family']==r['family']]
                def gold(u,w):return sum(x[0] in ('gold only','both') for x in groups[c,w][u])
                d=np.array([gold(u,v)-gold(u,'B') for u in ids])
                assert int(r['numerator'])==d.sum() and int(r['denominator'])==4*len(ids)
                rng=np.random.default_rng(20261127)
                bs=np.concatenate([d[rng.integers(len(ids),size=(100,len(ids)))].mean(1)*25 for _ in range(20)])
                assert np.allclose([float(r[k]) for k in ('value','ci_low','ci_high')],[25*d.mean(),*np.quantile(bs,[.025,.975])],rtol=0,atol=1e-9)
        for r in tab:
            if r['record_type'] in ('blind_review','random_response'):
                s,z=cache[r['item_id'],r['prompt_version'],int(r['sample_index'])]
                assert s['text']==r['raw_response'] and z['label']==r['parser_class']
        if m in LARGE:
            for c in ('UP','DOWN','UP+DOWN'):
                counter=Counter((z['label'],cache[u,'D6',i][1]['label']) for (u,v,i),(s,z) in cache.items() if v=='C' and (c=='UP+DOWN' or BY_ID[u]['cls']==c))
                ts=[r for r in tab if r['record_type']=='transition' and r['panel_class']==c];assert len(ts)==72
                for r in ts:
                    a,b=r['first_turn_class'],r['second_turn_class']
                    den=sum(counter.values()) if r['metric']=='percent of all transitions' else sum(counter[a,x] for x in CLASSES)
                    assert int(r['numerator'])==counter[a,b] and int(r['denominator'])==den
        print(m,len(cache),'reported draws reconciled',flush=True)

if __name__=='__main__':
    import sys
    if len(sys.argv)==1:check_inputs()
    else:
        mods=sys.argv[1:];check_report(TARGET if tuple(mods)==MODELS else ROOT/'interim.csv',mods)
