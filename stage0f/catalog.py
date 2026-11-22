"""Read model cards, model metadata and small JSON configs only. No model is loaded."""
import hashlib,json,re,sys,urllib.parse
from pathlib import Path
from branches import fetch
from prepare import ROOT

def download(url,p):
    if not p.exists():fetch(url,p)
    return p
def meta(repo):
    slug=repo.rsplit('/',1)[-1]
    p=download(f'https://huggingface.co/api/models/{repo}?blobs=true',ROOT/'sources'/f'{slug}-meta.json')
    data=json.loads(p.read_text());sha=data['sha']
    links={}
    for name in ('README.md','config.json'):
        path=ROOT/'sources'/f'{slug}-{name}'
        url=f'https://huggingface.co/{repo}/resolve/{sha}/{name}'
        download(url,path);links[name]=str(path)
    config=json.loads(Path(links['config.json']).read_text())
    refs_path=download(f'https://huggingface.co/api/models/{repo}/refs',ROOT/'sources'/f'{slug}-refs.json')
    refs=json.loads(refs_path.read_text())
    siblings=data['siblings']
    weights=[r for r in siblings if re.fullmatch(r'model(?:-\d+-of-\d+)?\.safetensors',r['rfilename'])]
    if not weights:weights=[r for r in siblings if re.fullmatch(r'pytorch_model(?:-\d+-of-\d+)?\.bin',r['rfilename'])]
    assert weights and all(isinstance(w['size'],int) for w in weights)
    weight_bytes=sum(w['size'] for w in weights)
    supporting={'config.json','generation_config.json','model.safetensors.index.json','pytorch_model.bin.index.json','tokenizer.json','tokenizer_config.json','vocab.json','merges.txt','special_tokens_map.json','added_tokens.json','chat_template.jinja'}
    download_bytes=weight_bytes+sum(w['size'] for w in siblings if w['rfilename'] in supporting)
    st=data.get('safetensors') or {};params=st.get('total')
    param_source='Hub safetensors scalar count'
    h=config['hidden_size'];heads=config['num_attention_heads'];kv=config.get('num_key_value_heads',heads)
    hd=config.get('head_dim') or h//heads;layers=config['num_hidden_layers'];vocab=config['vocab_size']
    emb=vocab*h*(1 if config.get('tie_word_embeddings') else 2)
    # Each non-embedding/head matrix in OLMo2 is a quantizable linear layer.
    qout=heads*hd;kout=kv*hd;ff=config['intermediate_size']
    linear=layers*(h*(qout+2*kout)+qout*h+3*h*ff)
    if params is None:
        norm=layers*(qout+kout+2*h)+h
        params=emb+linear+norm
        param_source='OLMo2 architecture formula'
    assert linear<params and 0<=params-linear-emb<.01*params,(repo,params,linear,emb)
    keep=params-linear
    outputs=layers*(qout+2*kout+h+2*ff+h)
    cache=2*layers*4096*kv*hd*2
    estimates={}
    for dtype,stored in [('BF16',2*params),('8-bit',linear+2*keep+4*outputs),('4-bit',linear*.5625+2*keep)]:
        peak=stored/2**30+cache/2**30+1.5
        estimates[dtype]=dict(weights_GiB=stored/2**30,KV_GiB=cache/2**30,working_GiB=1.5,
            estimated_GiB=peak,verdict='exceeds 32 GiB' if peak>32 else 'marginal headroom' if peak>30 else 'fits estimate')
    return dict(repo=repo,revision=sha,model_id=data['id'],weights_bytes=weight_bytes,download_bytes=download_bytes,
                weight_files=len(weights),branches=[r['name'] for r in refs.get('branches',[])],tags=[r['name'] for r in refs.get('tags',[])],params=params,params_source=param_source,serialized_dtypes=st.get('parameters',{}),
                memory=estimates,card=f'https://huggingface.co/{repo}/blob/{sha}/README.md',files=links)
def discover():
    catalog=[]
    for name in ('OLMo-2-1124-7B','OLMo-2-1124-13B','OLMo-2-0325-32B'):
        url=f'https://huggingface.co/api/models?author=allenai&search={name}&limit=100'
        p=download(url,ROOT/'sources'/f'{name}-list.json')
        ids=sorted(r['id'] for r in json.loads(p.read_text()))
        print(name,ids,flush=True)
        for repo in ids:
            if re.fullmatch(r'allenai/'+name+r'(?:-(?:SFT|DPO|Instruct)(?:-(?:preview|RLVR\d+))?|-(?:RLVR\d*|Base))?',repo,re.I):
                catalog.append(meta(repo))
    (ROOT/'larger-checkpoints.json').write_text(json.dumps(catalog,indent=2)+'\n')
if __name__=='__main__':discover()
