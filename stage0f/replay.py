"""Join new and archived temperature-1 draws, score, and record each item's length histograms."""
import hashlib,json,sys
from collections import defaultdict
from pathlib import Path
import numpy as np
from prepare import ROOT
from archived import native_value
from common import jsonl,read
from design import clean
from sample_stream import sample_seed
from statistics_e import means,distribution

def save(name,value):
    p=ROOT/name;tmp=p.with_suffix('.tmp')
    tmp.write_text(json.dumps(value,indent=2,ensure_ascii=False,allow_nan=False)+'\n');tmp.replace(p)
def bins(values,boundaries):
    return np.bincount(np.searchsorted(boundaries,values,side='right'),minlength=len(boundaries)+1).tolist()
RATIO_BOUNDS=[.25,.5,.75,1.,1.000000000001,1.25,1.5,2.]
WORD_BOUNDS=[10,20,40,80,160,320]
def read_sources(model):
    links=read(ROOT/f'{model}-links.jsonl');needed={r['key'] for r in links};lookup={}
    specs=json.loads((ROOT/'branches.json').read_text())
    archive=model if model in ('RLVR1','DPO') else specs[model].get('reuse')
    paths=[]
    if archive=='RLVR1':paths+=[Path('stage0c/base.jsonl'),Path('stage0c/caps.jsonl')]
    if archive:
        paths+=sorted(Path('stage0d/raw').glob(f'{archive}-{archive}-*.jsonl'))
        paths+=[Path(f'stage0e/raw/{archive}-0e-{archive}.jsonl')]
    if archive == 'RLVR1' and model != archive:
        paths.append(ROOT/'raw'/'RLVR1-0f-RLVR1.jsonl')
    alias=model if model in ('RLVR1','DPO') else '0f-'+model
    path=ROOT/'raw'/f'{alias}-0f-{model}.jsonl'
    if path.exists():paths.append(path)
    for p in paths:
        with p.open() as f:
            for line in f:
                r=json.loads(line);k=r['key']
                if k in needed and len(r['samples'])==8:
                    assert k not in lookup,(model,k,p)
                    lookup[k]=r['samples']
    assert lookup.keys()==needed,(model,len(lookup),len(needed))
    return links,lookup,path
def main(model):
    links,lookup,path=read_sources(model);manifest=read(ROOT/'manifests'/f'0f-{model}.jsonl')
    if manifest:
        output=read(path);assert len(output)==len(manifest)
        domain=int.from_bytes(hashlib.sha256(('0f-'+model).encode()).digest()[:4],'big')
        for slot,(m,r) in enumerate(zip(manifest,output,strict=True)):
            assert m['key']==r['key']==hashlib.sha256(m['prompt'].encode()).hexdigest()
            assert m['id']==r['id'] and len(r['samples'])==8
            for i,s in enumerate(r['samples']):
                assert s['seed']==sample_seed(20261126,domain,slot,i) and s['tokens']<=512
    groups=[];by=defaultdict(list)
    for r in links:
        samples=lookup[r['key']]
        w=np.array([len(clean(s['text']).split()) for s in samples])
        y=np.array([native_value(s['text'])==str(r['gold']) for s in samples])
        tok=[s['tokens'] if 'tokens' in s else len(s['ids']) for s in samples]
        n=r['cap']
        out=dict(**r,words=w.tolist(),correct=y.tolist(),tokens=tok,raw_word_bins=bins(w,WORD_BOUNDS),
                 ratio_bins=bins(w/n,RATIO_BOUNDS) if n else None)
        groups.append(out);by[r['section'],r['source'],r['condition']].append(out)
    jsonl(ROOT/f'{model}-scored.jsonl',groups)
    summary=[]
    for (section,source,c),rs in by.items():
        rs.sort(key=lambda r:r['id']);assert len(rs)==len({r['id'] for r in rs})==500
        words=np.array([r['words'] for r in rs]);y=np.array([r['correct'] for r in rs]);n=rs[0]['cap']
        data=dict(acc=y.mean(1),words=words.mean(1),
                  word_iqr=np.diff(np.quantile(words,[.25,.75],axis=1),axis=0)[0])
        if n:
            caps=np.array([r['cap'] for r in rs])[:,None];con=words<=caps
            data.update(con=con.mean(1),joint=(con&y).mean(1),ratio=(words/caps).mean(1))
        metrics=means(data)
        hist={}
        if section=='sweep':
            for key in ('raw_word_bins','ratio_bins'):
                vals=np.array([r[key] for r in rs]);assert np.all(vals.sum(1)==8)
                hist[key]=means({str(i):vals[:,i]/8 for i in range(vals.shape[1])})
        summary.append(dict(model=model,section=section,source=source,condition=c,items=500,samples=4000,metrics=metrics,hist=hist))
    save(f'{model}-summary.json',summary)
    save(f'{model}-receipt.json',dict(model=model,linked_items=len(links),new_groups=len(manifest),distinct_groups=len(lookup),
        raw_sha256=hashlib.sha256(path.read_bytes()).hexdigest() if manifest else None))
    print(model,len(links),len(manifest),'verified')
if __name__=='__main__':main(sys.argv[1])
