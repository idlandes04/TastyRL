"""Complete a partially downloaded immutable blob in ranges; verify the LFS SHA-256."""
import concurrent.futures
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import urllib.request

def main(name,file):
    info=json.loads(Path('evidence',name+'-info.json').read_text())
    base=f"https://huggingface.co/{info['id']}/resolve/{info['sha']}/{file}"
    head=subprocess.check_output(['curl','-fsSI',base],text=True)
    headers={k.lower():v.strip() for l in head.splitlines() if ': ' in l for k,v in [l.split(': ',1)]}
    size=int(headers['x-linked-size']);sha=headers['x-linked-etag'].strip('"')
    out=Path('models',name,file)
    if out.exists():return
    original=Path(str(out)+'.part')
    tmp=Path('.local/tmp',name+'-ranges');tmp.mkdir(exist_ok=True)
    step=32*1024*1024
    start=original.stat().st_size//step*step
    def get(a):
        b=min(a+step,size)-1
        p=tmp/str(a)
        if not p.exists() or p.stat().st_size!=b-a+1:
            subprocess.run(['curl','-fsSL','--retry','2','--range',f'{a}-{b}',base+f'?chunk={a}','-o',str(p)],check=True)
        assert p.stat().st_size==b-a+1,(a,p.stat().st_size)
        return p
    with concurrent.futures.ThreadPoolExecutor(8) as pool:
        chunks=list(pool.map(get,range(start,size,step)))
    if out.exists():return
    p=tmp/'merged'
    sha256=hashlib.sha256()
    with original.open('rb') as src,p.open('wb') as sink:
        for _ in range(start//step):
            chunk=src.read(step);sink.write(chunk);sha256.update(chunk)
        for cub in chunks:
            chunk=cub.read_bytes();sink.write(chunk);sha256.update(chunk)
    assert p.stat().st_size==size and sha256.hexdigest()==sha
    os.replace(p,out)
    print(name,size,sha,flush=True)
    for cub in chunks:cub.unlink()
if __name__=='__main__':main(*sys.argv[1:])
