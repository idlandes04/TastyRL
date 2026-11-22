"""Pin branch revisions and stage one verified checkpoint at a time within TastyRL."""
import hashlib,json,os,re,subprocess,sys,time
import concurrent.futures
import urllib.request
from pathlib import Path
from urllib.parse import quote
from prepare import ROOT,BRANCHES

REPO='allenai/OLMo-2-0425-1B-RLVR1'
FILES=('config.json','generation_config.json','tokenizer.json','tokenizer_config.json','special_tokens_map.json','merges.txt','vocab.json','model.safetensors')
def fetch(url,path):
    subprocess.run(['curl','--fail','--location','--retry','5','--retry-all-errors','--connect-timeout','25','--silent','--show-error',url,'-o',str(path)],check=True)
def weight(url,path,size,expected):
    """Resume verified HTTP ranges into a single model-sized file."""
    chunk=32*1024*1024
    receipt=path.with_suffix(path.suffix+'.ranges')
    if not path.exists() or path.stat().st_size!=size:
        with path.open('wb') as f:f.truncate(size)
        receipt.write_text('')
    done={int(i) for i in receipt.read_text().splitlines()} if receipt.exists() else set()
    fd=os.open(path,os.O_WRONLY)
    def transfer(start):
        end=min(size,start+chunk)-1
        req=urllib.request.Request(url+f'&range_start={start}',headers={'Range':f'bytes={start}-{end}'})
        for attempt in range(6):
            try:
                with urllib.request.urlopen(req,timeout=120) as resp:
                    if resp.status!=206 or resp.headers.get('Content-Range','').lower()!=f'bytes {start}-{end}/{size}':
                        raise OSError(f'Unexpected range response {resp.status} {resp.headers.get("Content-Range")}')
                    data=resp.read(end-start+2)
                if len(data)!=end-start+1:raise OSError('Incomplete range')
                if os.pwrite(fd,data,start)!=len(data):raise OSError('Incomplete write')
                return start
            except OSError:
                if attempt==5:raise
                time.sleep(min(2**attempt,30))
    try:
        with receipt.open('a') as log, concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
            tasks=[pool.submit(transfer,i) for i in range(0,size,chunk) if i not in done]
            for task in concurrent.futures.as_completed(tasks):
                print(task.result(),file=log,flush=True)
        os.fsync(fd)
    finally:os.close(fd)
    if digest(path)!=expected:
        receipt.write_text('')
        raise ValueError('Downloaded weights failed their published SHA-256. A retry will replace every range.')
    receipt.unlink(missing_ok=True)
def info(url,name):
    p=ROOT/'sources'/name
    if not p.exists():fetch(url,p)
    return json.loads(p.read_text())
def digest(path):
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def discover():
    root_url=f'https://huggingface.co/api/models/{REPO}'
    refs=info(root_url+'/refs','refs.json')
    named=refs.get('branches',[])+refs.get('tags',[])
    result={}
    for idx,label in enumerate(['RLVR1',*BRANCHES]):
        step=idx*200
        matches=[r for r in named if r['name']=='main'] if label=='RLVR1' else [r for r in named if re.fullmatch(r'(?:.*/)?step[-_]?0*'+str(step),r['name'],re.I)]
        if len(matches)!=1:raise ValueError((label,[r['name'] for r in named]))
        branch=matches[0];rev=branch['targetCommit']
        tree=info(root_url+'/tree/'+rev+'?recursive=true&expand=true',f'{label}-tree.json')
        fileinfo={r['path']:r for r in tree if r['type']=='file'}
        if 'model.safetensors' not in fileinfo:raise ValueError((label,sorted(fileinfo)))
        lfs=fileinfo['model.safetensors']['lfs']
        result[label]=dict(ref=branch['name'],revision=rev,weight_sha=lfs['oid'],size=lfs['size'],
                           files={k:v['oid'] for k,v in fileinfo.items() if k in FILES})
        if label!='RLVR1' and result[label]['weight_sha']==result['RLVR1']['weight_sha'] and result[label]['files']==result['RLVR1']['files']:
            result[label]['reuse']='RLVR1'
    assert digest(Path('models/RLVR1/model.safetensors'))==result['RLVR1']['weight_sha']
    (ROOT/'branches.json').write_text(json.dumps(result,indent=2)+'\n')
def stage(label):
    rec=json.loads((ROOT/'branches.json').read_text())[label]
    # This directory is transient and exclusive to the new 0f run.
    dest=Path('models')/('0f-'+label)
    dest.mkdir(exist_ok=True)
    main=json.loads((ROOT/'branches.json').read_text())['RLVR1']
    for name,blob in rec['files'].items():
        src=Path('models/RLVR1')/name
        p=dest/name
        if name=='model.safetensors' and rec['weight_sha']==main['weight_sha'] and not p.exists():
            os.link(src,p)
            continue
        if name!='model.safetensors' and src.exists():
            body=src.read_bytes()
            if hashlib.sha1(b'blob '+str(len(body)).encode()+b'\0'+body).hexdigest()==blob:
                if not p.exists():os.link(src,p)
                continue
        if p.exists():
            if name=='model.safetensors' and digest(p)==rec['weight_sha']:continue
            if name!='model.safetensors':
                body=p.read_bytes()
                if hashlib.sha1(b'blob '+str(len(body)).encode()+b'\0'+body).hexdigest()==blob:continue
        temp=p.with_suffix(p.suffix+'.partial')
        url=f"https://huggingface.co/{REPO}/resolve/{rec['revision']}/{name}?download=true"
        if name=='model.safetensors':
            weight(url,temp,rec['size'],rec['weight_sha'])
        else:
            fetch(url,temp)
            body=temp.read_bytes()
            assert hashlib.sha1(b'blob '+str(len(body)).encode()+b'\0'+body).hexdigest()==blob
        temp.replace(p)
    print(label,rec['revision'],rec['weight_sha'],flush=True)
if __name__=='__main__':
    if len(sys.argv)==1:discover()
    else:stage(sys.argv[1])
