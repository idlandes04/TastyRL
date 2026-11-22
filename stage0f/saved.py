"""Work indicators, cap bins and natural success on saved pre-0f responses."""
import json,math,sys
from collections import defaultdict
from pathlib import Path
import numpy as np
from common import read,jsonl
from design import clean,CASES
from archived import native_value
from failure_kinds import features
from statistics_e import means,fraction_over_items
from prepare import ROOT,FIXED,MULT
from replay import save,RATIO_BOUNDS

nonlength={k for k,*_ in CASES}-{'verify_sentence_constraint','validate_word_constraint'}
def bits(samples,gold):
    result=[]
    for s in samples:
        y=native_value(s['text'])==str(gold)
        result.append([len(clean(s['text']).split()),int(y),int(not features(s['text'],y,s['finish'])['no_work'])])
    return result
def saved(model):
    items=read('stage0c/items.jsonl')
    subset=set([r['id'] for r in items if r['family']=='gsm'][:500])
    meta=read(f'stage0e/{model}-scored.jsonl')
    lookup_gold={r['key']:r['gold'] for r in meta if r['case'] in ('sweep','uncapped')}
    l0=read(f'stage0d/{model}-initial-links.jsonl')+read(f'stage0d/{model}-confirm-links.jsonl')
    for r in l0:
        if r.get('constraint') in nonlength or (r['case'] in ('H-baseline','J-legacy-base','C3-sampled') and r['n']==8):
            lookup_gold[r['key']]=r['gold']
    paths=list(Path('stage0d/raw').glob(f'{model}-{model}-*.jsonl'))+[Path(f'stage0e/raw/{model}-0e-{model}.jsonl')]
    if model=='RLVR1':paths+=list(map(Path,['stage0c/base.jsonl','stage0c/caps.jsonl']))
    lookup={}
    for p in paths:
        for g in iter_json(p):
            k=g['key']
            if len(g['samples'])==8 and k in lookup_gold:
                assert k not in lookup;lookup[k]=bits(g['samples'],lookup_gold[k])
    assert lookup.keys()==lookup_gold.keys()
    bmap={r['id']:lookup[r['key']] for r in meta if r['case']=='uncapped'}
    candidate_ref=dict(bmap)
    for r in l0:
        if r['case'] in ('J-legacy-base','C3-sampled'):candidate_ref[r['id']]=lookup[r['key']]
    cleanbase={r['id']:lookup[r['key']] for r in l0 if r['case']=='H-baseline'}
    # The common cap for non-length diagnostics is derived only from native uncapped RLVR1 draws.
    rl_base_links=[r for r in read('stage0d/RLVR1-initial-links.jsonl') if r['case'] in ('J-legacy-base','C3-sampled')]
    common_caps={r['id']:r['cap'] for r in read('stage0c/level-links.jsonl') if r['level']==100}
    rl_extra={r['key']:r for r in rl_base_links}
    for g in iter_json('stage0d/raw/RLVR1-RLVR1-initial.jsonl'):
        if len(g['samples'])==8 and g['key'] in rl_extra:
            n=max(5,math.floor(np.median([len(clean(s['text']).split()) for s in g['samples']])))
            common_caps.setdefault(rl_extra[g['key']]['id'],n)
    groups=defaultdict(list)
    def add(kind,family,source,condition,uid,data,reference=None,cap=None):
        groups[kind,family,source,condition].append((uid,data,reference,cap))
    for r in meta:
        if r['case'] not in ('sweep','uncapped'):continue
        vals=lookup[r['key']]
        # Validate the new work flags against the frozen length and scoring labels.
        assert all(v[:2]==[s['words'],int(s['correct'])] for v,s in zip(vals,r['samples'],strict=True))
        scopes=[r['family']]+(['gsm500'] if r['id'] in subset else [])
        for fam in scopes:
            add('cap',fam,r['source'],str(r['level']),r['id'],vals,bmap[r['id']],r['cap'])
    for fam in ('gsm','asdiv'):
        inp=read(f'stage0b/candidates-{fam}.jsonl')
        path=f'stage0b/RLVR1-invariant-{fam}.jsonl' if model=='RLVR1' else f'stage0d/raw/DPO-I-{fam}.jsonl'
        for r,g in zip(inp,iter_json(path),strict=True):
            uid=r['id'];k=r['constraint_type']
            assert g['id']==uid
            if k in nonlength:add('type',fam,'original sampled',k,uid,bits(g['samples'],r['gold']),candidate_ref.get(uid),common_caps.get(uid))
    seen=set()
    for r in l0:
        k=r.get('constraint');uid=r['id']
        if k in nonlength and r['key'] not in seen:
            seen.add(r['key'])
            add('type','gsm','clean sampled',k,uid,lookup[r['key']],cleanbase.get(uid,bmap.get(uid)),common_caps.get(uid))
    for g in ('G1','G2'):
        prefix=f'artifacts/{model}-released/E3-{g}'
        baseline={r['id']:r for r in read(prefix+'-baseline-plain.jsonl')}
        for r in read(prefix+'-constraint-plain.jsonl'):
            uid=r['id'];k=r['constraint_type']
            if k in nonlength:add('type','gsm-test','original greedy',k,uid,bits(r['samples'],r['gold']),
                                    bits(baseline[uid]['samples'],r['gold']),common_caps.get(uid))
    work=[];bands=[];natural=[]
    for (kind,fam,src,cond),rr in groups.items():
        rr.sort(key=lambda r:r[0]);assert len({r[0] for r in rr})==len(rr)
        prefix=dict(model=model,kind=kind,family=fam,source=src,condition=cond)
        v=np.asarray([r[1] for r in rr],int);y=v[:,:,1].astype(bool);w=v[:,:,2].astype(bool)
        work.append(dict(**prefix,items=len(rr),responses=y.size,no_work_n=int((~w).sum()),
            with_work_n=int(w.sum()),no_work=means({'v':(~w).mean(1)})['v'],
            accuracy_with=fraction_over_items((w&y).sum(1),w.sum(1)),
            accuracy_without=fraction_over_items(((~w)&y).sum(1),(~w).sum(1))))
        paired=[r for r in rr if r[2] is not None and r[3] is not None]
        if not paired:continue
        caps=np.array([r[3] for r in paired])[:,None]
        for label,pos in [('requested',1),('uncapped',2)]:
            group=np.array([r[pos] for r in paired],int)
            ratios=group[:,:,0]/caps;correct=group[:,:,1].astype(bool)
            codes=np.searchsorted(RATIO_BOUNDS,ratios,side='right')
            results=[]
            for i in range(len(RATIO_BOUNDS)+1):
                mask=codes==i
                results.append(dict(bin=i,draws=int(mask.sum()),items_with_bin=int(mask.any(1).sum()),
                    acc=fraction_over_items((correct&mask).sum(1),mask.sum(1))))
            assert sum(b['draws'] for b in results)==correct.size
            bands.append(dict(**prefix,side=label,all_items=len(rr),paired_items=len(paired),bins=results))
            if label=='uncapped' and kind=='cap':
                natural.append(dict(**prefix,items=len(paired),responses=correct.size,**means(dict(
                    natural=((ratios<=1)&correct).mean(1),fit=(ratios<=1).mean(1)))))
    # All absolute caps and expanded common caps applied to the exact same 500 uncapped items.
    normalized=[]
    target=sorted(subset);arr=np.array([bmap[i] for i in target])
    y=arr[:,:,1].astype(bool);lengths=arr[:,:,0]
    for s in ['fixed','RLVR1']:
        scales=FIXED if s=='fixed' else [.25,.5,.75,1.,*MULT]
        for factor in scales:
            if s=='fixed':n=np.full((len(target),1),factor)
            else:
                true_medians={r['id']:r['median'] for r in read('stage0c/level-links.jsonl') if r['level']==100}
                n=np.array([max(5,math.floor(true_medians[i]*factor)) for i in target])[:,None]
            within=lengths<=n
            normalized.append(dict(model=model,source=s,setting=factor,items=len(target),draws=y.size,
                **means(dict(acc=y.mean(1),fit=within.mean(1),natural=(within&y).mean(1)))))
    save(model+'-saved-work.json',work);save(model+'-saved-bins.json',bands)
    save(model+'-saved-natural.json',natural);save(model+'-fixed-natural.json',normalized)
    # Trace each rate to the work flag on every individual response.
    def scored_rows():
        for (kind,fam,src,c),rows in groups.items():
            if fam=='gsm500':continue
            for uid,v,ref,n in rows:yield dict(kind=kind,family=fam,source=src,condition=c,id=uid,cap=n,
                words_correct_work=v)
    jsonl(ROOT/f'{model}-work-items.jsonl',scored_rows())
def iter_json(path):
    with open(path) as f:
        for line in f:yield json.loads(line)
if __name__=='__main__':saved(sys.argv[1])
