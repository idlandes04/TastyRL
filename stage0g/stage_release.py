"""Stage an immutable official weight set in anonymous RAM, with project-local filenames."""
import concurrent.futures
import contextlib
import hashlib
import json
import os
from pathlib import Path
import time
from urllib.request import Request,urlopen

ROOT=Path('stage0g')
ARCH={'13B':'OLMo-2-1124-13B','32B':'OLMo-2-0325-32B'}
SUFFIX={'RLVR1':'Instruct-RLVR1','RLVR2':'Instruct-RLVR2','Instruct':'Instruct','DPO':'DPO'}
SUPPORT={'tokenizer.json','tokenizer_config.json','special_tokens_map.json','merges.txt','vocab.json','config.json','generation_config.json','model.safetensors.index.json','added_tokens.json','chat_template.jinja'}

def fetch(url,headers=None):
    for retry in range(6):
        try:
            with urlopen(Request(url,headers=headers or {}),timeout=120) as conn:
                return conn.read(),conn.headers.get('Content-Range')
        except OSError:
            if retry==5:raise
            time.sleep(2**retry)

@contextlib.contextmanager
def staged(label, meta=None):
    if meta is None:
        arch,stage=label.split('-');model=ARCH[arch]+'-'+SUFFIX[stage]
        meta=json.loads(Path('stage0f/sources',model+'-meta.json').read_text())
    base=f"https://huggingface.co/{meta['id']}/resolve/{meta['sha']}/"
    folder=Path('models')/('0g-'+label);folder.mkdir(exist_ok=True)
    weights=[r for r in meta['siblings'] if r['rfilename'].endswith('.safetensors') and '/' not in r['rfilename']]
    if not weights:weights=[r for r in meta['siblings'] if r['rfilename'].startswith('pytorch_model') and r['rfilename'].endswith('.bin')]
    assert weights
    support=SUPPORT|({'pytorch_model.bin.index.json'} if weights[0]['rfilename'].endswith('.bin') else set())
    for r in meta['siblings']:
        name=r['rfilename']
        if name not in support:continue
        path=folder/name;raw=path.read_bytes() if path.exists() else fetch(base+name)[0]
        assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==r['blobId']
        if not path.exists():path.write_bytes(raw)
    opened=[]
    try:
        for r in weights:
            name=r['rfilename'];p=folder/name
            fd=os.memfd_create(name,flags=os.MFD_CLOEXEC);opened.append((p,fd))
            if p.is_symlink() and not p.exists():p.unlink()
            p.symlink_to(f'/proc/{os.getpid()}/fd/{fd}')
            size=r['size'];os.ftruncate(fd,size);chunk=32*1024**2
            def transfer(start):
                end=min(start+chunk,size)-1
                data,cr=fetch(base+name+f'?download=true&range_start={start}',{'Range':f'bytes={start}-{end}'})
                assert cr==f'bytes {start}-{end}/{size}' and len(data)==end+1-start,(name,cr)
                assert os.pwrite(fd,data,start)==len(data)
            with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
                list(pool.map(transfer,range(0,size,chunk)))
            with p.open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==r['lfs']['sha256']
            print('Verified',label,name,size,flush=True)
        yield folder
    finally:
        for p,fd in opened:
            if p.is_symlink() and os.readlink(p)==f'/proc/{os.getpid()}/fd/{fd}':p.unlink()
            os.close(fd)
