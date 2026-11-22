from collections import defaultdict
import sys
import numpy as np
from common import read
from statistics_e import ROOT,save,array,distribution,means,within,fraction_over_items

def main(model):
    rows=read(ROOT/f'{model}-scored.jsonl')
    bins=defaultdict(list)
    for r in rows:
        bins[r['case'],r['source'],r['level'],r['family']].append(r)
    for group in bins.values():
        group.sort(key=lambda r:r['id']);assert len(group)==len({r['id'] for r in group})
    sweep=[];length=[];base=[];variants=[]
    for (case,src,level,family),group in bins.items():
        if case not in ('uncapped','sweep'):continue
        words=array(group,'words');tok=array(group,'tokens');y=array(group,'correct')
        meta=dict(model=model,source=src,level=level,family=family,n=len(group),responses=y.size)
        for name,z in (('tokens',tok),('words',words)):
            length.append(dict(**meta,unit=name,**within(z,y)))
        if case=='sweep':
            caps=np.array([r['cap'] for r in group])[:,None]
            con=words<=caps;j=con&y
            assert np.array_equal(con,array(group,'con'))
            metrics=means(dict(con=con.mean(1),acc=y.mean(1),joint=j.mean(1),any=j.any(1),mixed=j.any(1)&~j.all(1)))
            sweep.append(dict(**meta,metrics=metrics,word_ratio=distribution(words/caps),token_ratio=distribution(tok/caps)))
        else:
            own=np.maximum(5,np.floor(np.median(words,axis=1)))[:,None]
            own_group=bins['sweep',model,100,family]
            assert [r['id'] for r in own_group]==[r['id'] for r in group]
            assert np.array_equal(own.ravel(),[r['cap'] for r in own_group])
            cap_correct=array(own_group,'correct')&array(own_group,'con')
            natural=(words<=own)&y
            metrics=means(dict(acc=y.mean(1),fit=(words<=own).mean(1),natural=natural.mean(1),
                capped_joint=cap_correct.mean(1),capped_minus_natural=(cap_correct.astype(float)-natural).mean(1)))
            base.append(dict(**meta,metrics=metrics,words=distribution(words),tokens=distribution(tok)))
    ids={r['id'] for r in bins['brief','none',0,'gsm']};assert len(ids)==500
    reference={r['id']:r for r in bins['uncapped','none',0,'gsm'] if r['id'] in ids}
    for (case,src,level,family),group in list(bins.items()):
        if family!='gsm':continue
        if case=='sweep' and level!=100:continue
        group=[r for r in group if r['id'] in ids]
        assert len(group)==500
        y=array(group,'correct');w=array(group,'words')
        ref=array([reference[r['id']] for r in group],'correct')
        m=dict(acc=y.mean(1),words=w.mean(1),delta=(y.astype(float)-ref).mean(1),token_cap=array(group,'truncated').mean(1))
        if case not in ('uncapped','brief'):
            con=array(group,'con');m.update(con=con.mean(1),joint=(con&y).mean(1))
        if case in ('minimum','permissive','scratch'):
            comparable=[r for r in bins['sweep',src,100,'gsm'] if r['id'] in ids]
            assert [r['id'] for r in comparable]==[r['id'] for r in group]
            m['delta_vs_cap']=(y.astype(float)-array(comparable,'correct')).mean(1)
        extra={}
        if case=='scratch':
            valid=array(group,'format_ok');cap=array(group,'cap_only');s=array(group,'scratch_words');a=array(group,'answer_words')
            extra=dict(accuracy_when_valid=fraction_over_items((valid&y).sum(1),valid.sum(1)),
                       accuracy_when_invalid=fraction_over_items(((~valid)&y).sum(1),(~valid).sum(1)))
            m.update(format=valid.mean(1),cap_only=cap.mean(1),scratch_words=s.mean(1),answer_words=a.mean(1),
                untagged=(array(group,'tags')==0).mean(1),valid_and_correct=(valid&y).mean(1))
        variants.append(dict(model=model,case=case,source=src,n=500,responses=4000,metrics=means(m),**extra))
    save(model+'-sweep.json',sweep);save(model+'-within.json',length)
    save(model+'-base.json',base);save(model+'-variants.json',variants)
if __name__=='__main__':main(sys.argv[1])
