"""Content-only exact exposure audit. Run before constructing the final eligible manifests."""
import json
from pathlib import Path
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
import multiprocessing as mp
import ahocorasick
import pyarrow.parquet as pq

def normalize(text):return ' '.join(text.casefold().split())
def build():
    queries=defaultdict(list)
    def put(k,idx,q,options=()):
        q=normalize(q)
        if q:queries[q].append((k,idx,tuple(map(normalize,options))))
    for p in sorted(Path('data/e1').glob('*/*/*/test*.parquet')):
        sub=p.parent.name;repo=p.parent.parent.name
        for i,r in enumerate(pq.read_table(p).to_pylist()):
            if repo=='mmlu':put('mmlu/'+sub,i,r['question'],r['choices'])
            elif repo=='hendrycks_math':put('math/'+sub,i,r['problem'])
            elif repo=='bbh':put('bbh/'+sub,i,r['input'])
    for ds in ['gsm','asdiv','arc','obqa','csqa']:
        for p in sorted(Path('data').glob(ds+'-*.parquet')):
            split=p.stem.split('-')[1]
            if ds=='gsm' and split=='train':continue
            for i,r in enumerate(pq.read_table(p).to_pylist()):
                q=r.get('question',r.get('question_stem'))
                if ds=='asdiv':q=r['body']+' '+q
                put(p.stem,i,q,r.get('choices',{}).get('text',[]))
    for i,line in enumerate(Path('data/ifeval.jsonl').read_text().splitlines()):put('ifeval',i,json.loads(line)['prompt'])
    a=ahocorasick.Automaton()
    for q,records in queries.items():a.add_word(q,(q,records))
    a.make_automaton()
    return a
def scan(path):
    label=path.stem
    dest=Path('evidence/exposure',label+'.jsonl')
    cols=['chosen','rejected'] if 'preference' in label else ['messages']
    hits=set();offset=0
    with dest.with_suffix('.tmp').open('w') as sink:
        for batch in pq.ParquetFile(path).iter_batches(batch_size=256,columns=cols):
            for j,r in enumerate(batch.to_pylist()):
                messages={(m['role'],m['content']) for col in cols for m in r[col]}
                for role,txt in messages:
                    text=normalize(txt)
                    for end,(q,records) in MATCHER.iter(text):
                        around=text[max(0,end-len(q)-350):end+701]
                        for ds,i,options in records:
                            if not all(o in around for o in options):continue
                            hit=(ds,i,offset+j)
                            if hit in hits:continue
                            hits.add(hit)
                            print(json.dumps(dict(dataset=ds,index=i,source=label,source_row=offset+j,role=role)),file=sink)
            offset+=batch.num_rows
    dest.with_suffix('.tmp').rename(dest)
    return label,len(hits)
def collect():
    blocked=defaultdict(set)
    for p in Path('evidence/exposure').glob('*.jsonl'):
        for line in p.open():
            h=json.loads(line);blocked[h['dataset']].add(h['index'])
    return blocked
if __name__=='__main__':
    MATCHER=build()
    paths=sorted(Path('data/release_overlap').glob('*.parquet'))+[Path('data/rlvr.parquet')]
    assert len(paths)==12
    Path('evidence/exposure').mkdir(exist_ok=True)
    with ProcessPoolExecutor(max_workers=5,mp_context=mp.get_context('fork')) as pool:
        for result in pool.map(scan,paths):print(*result,flush=True)
    Path('evidence/excluded.json').write_text(json.dumps({d:sorted(idx) for d,idx in sorted(collect().items())},indent=2)+'\n')
