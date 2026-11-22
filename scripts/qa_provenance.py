"""Locate original QA stems with their answer choices in the released training data."""
import json
import sys
from pathlib import Path
from collections import Counter
import ahocorasick
import pyarrow.parquet as pq

def norm(s):
    return ' '.join(s.lower().split())
targets=ahocorasick.Automaton()
items={}
dataset=sys.argv[1] if len(sys.argv)>1 else 'csqa'
for split in (['train','validation'] if dataset=='csqa' else ['train','validation','test']):
    for i,r in enumerate(pq.read_table(f'data/{dataset}-{split}.parquet').to_pylist()):
        stem=norm(r.get('question',r.get('question_stem')))
        items.setdefault(stem,[]).append((split,i,r))
for s in items: targets.add_word(s,s)
targets.make_automaton()

def scan(label,table,col):
    hits=[]
    for batch_id,batch in enumerate(table.iter_batches(batch_size=512,columns=[col])):
        for pos,rec in enumerate(batch.to_pylist()):
            for msg in rec[col]:
                if msg['role']!='user':continue
                body=norm(msg['content'])
                for _,s in targets.iter(body):
                    for split,i,r in items[s]:
                        opts=r['choices']['text']
                        near=body[max(0,body.index(s)-350):body.index(s)+len(s)+700]
                        nt=sum(norm(a) in near for a in opts)
                        if nt==len(opts):
                            hits.append(dict(training_source=label,training_row=batch_id*512+pos,split=split,qa_row=i,qa_id=r['id'],question=r.get('question',r.get('question_stem')),choices=opts,matching_excerpt=near))
    return hits
if __name__=='__main__':
    paths=[('RLVR-stage1',Path('data/rlvr.parquet'),'messages')]
    paths.extend((p.stem,p,'chosen' if 'preference' in p.stem else 'messages') for p in sorted(Path('data/release_overlap').glob('*.parquet')))
    for label,p,col in paths:
        hits=scan(label,pq.ParquetFile(p),col)
        Path('evidence',label+'-'+dataset+'.json').write_text(json.dumps(hits,indent=2)+'\n')
        print(label,len(hits),Counter(h['split'] for h in hits),flush=True)
