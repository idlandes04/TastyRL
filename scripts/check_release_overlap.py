"""Check whether full mandatory E1 questions occur verbatim in published post-training prompts."""
from collections import Counter
import concurrent.futures
import json
from pathlib import Path
import subprocess
import ahocorasick
import pyarrow.parquet as pq

def norm(s):return ' '.join(s.casefold().split())
def run():
    conn=ahocorasick.Automaton()
    for i,r in enumerate(pq.read_table('data/gsm-test.parquet').to_pylist()):
        conn.add_word(norm(r['question']),('GSM8K',i,r['question']))
    for row in map(json.loads,Path('data/ifeval.jsonl').read_text().splitlines()):
        conn.add_word(norm(row['prompt']),('IFEval',row['key'],row['prompt']))
    conn.make_automaton()
    tasks=[]
    for name,col in [('tulu-3-sft-olmo-2-mixture-0225','messages'),('olmo-2-0425-1b-preference-mix','chosen')]:
        info=json.loads(Path('evidence',name+'.json').read_text())
        for entry in info['siblings']:
            f=entry['rfilename']
            if f.endswith('.parquet'):tasks.append((name,col,info['sha'],f))
    folder=Path('data/release_overlap');folder.mkdir(exist_ok=True)
    def scan(args):
        name,col,sha,f=args;p=folder/(name+'-'+Path(f).name)
        if not p.exists():
            tmp=p.with_suffix('.part');url=f'https://huggingface.co/datasets/allenai/{name}/resolve/{sha}/{f}'
            subprocess.run(['curl','-fsSL','--retry','3',url,'-o',str(tmp)],check=True);tmp.rename(p)
        file=pq.ParquetFile(p);hits=[];i=0
        for batch in file.iter_batches(batch_size=128,columns=['id',col]):
            for row in batch.to_pylist():
                for msg in row[col]:
                    if msg['role']!='user':continue
                    for _,(test,key,q) in conn.iter(norm(msg['content'])):
                        hits.append(dict(dataset=name,revision=sha,shard=f,row=i,id=row['id'],test=test,key=key,
                                         question=q,training_user_message=msg['content']))
                i+=1
        out=Path('evidence')/(p.stem+'-matches.json')
        out.write_text(json.dumps(hits,indent=2)+'\n')
        print(name,f,i,Counter(r['test'] for r in hits),flush=True)
    with concurrent.futures.ThreadPoolExecutor(6) as pool:list(pool.map(scan,tasks))
if __name__=='__main__':run()
