"""Write lossless numeric grids and audit the origin of every new draw."""
import csv,gzip,hashlib,json
from pathlib import Path
from common import read
from prepare import ROOT,BRANCHES
from replay import save
def get(file):return json.loads((ROOT/file).read_text())
def main():
    records=[];receipts=[];seeds=set();count=0
    def visit(model,tab,fam,c,path,node):
        if not isinstance(node,dict):return
        if all(k in node for k in ('value','lo','hi','n')):
            records.append(dict(checkpoint=model,table='1b/0f-'+tab,family_or_dataset=fam,condition=c,metric=path,
                value=node['value'],ci_low=node['lo'],ci_high=node['hi'],n=node['n'],method_id='0f-'+tab))
        else:
            for k,v in node.items():visit(model,tab,fam,c,(path+'/'+k).strip('/'),v)
    for m in ['DPO',*BRANCHES,'RLVR1']:
        receipt=get(m+'-receipt.json');receipts.append(receipt);count+=receipt['new_groups']*8
        alias=m if m in ('DPO','RLVR1') else '0f-'+m
        if receipt['new_groups']:
            p=ROOT/'raw'/f'{alias}-0f-{m}.jsonl'
            assert receipt['raw_sha256']==hashlib.sha256(p.read_bytes()).hexdigest()
            with p.open() as f:
                for line in f:
                    for s in json.loads(line)['samples']:
                        assert s['seed'] not in seeds;seeds.add(s['seed'])
        summ=get(m+'-summary.json')
        assert len([v for v in summ if v['section']=='replay'])==4
        for r in summ:visit(m,r['section'],'gsm500','/'.join([r['source'],r['condition']]),'',r)
        if m in ('RLVR1','DPO'):
            for tab in ('saved-work','saved-bins','saved-natural','fixed-natural'):
                for r in get(f'{m}-{tab}.json'):
                    c='/'.join(str(r[k]) for k in ('kind','source','condition','setting','side') if k in r)
                    if 'bins' in r:
                        for b in r['bins']:visit(m,tab,r['family'],c+'/bin'+str(b['bin']),'acc',b['acc'])
                    else:visit(m,tab,r.get('family','gsm500'),c,'',r)
    assert count==len(seeds)
    if (ROOT/'resume.json').exists():
        restart=get('resume.json')
        with (ROOT/'raw/0f-step_2000-0f-step_2000.jsonl').open('rb') as stream:
            original=stream.read(restart['prefix_bytes'])
        assert original.count(b'\n')==restart['verified_prefix']
        assert hashlib.sha256(original).hexdigest()==restart['prefix_sha256']
    for r in get('trajectory-difference.json'):visit(r['model'],'paired-DPO','gsm500',r['condition'],'',r['paired'])
    with gzip.open(ROOT/'numeric-grid.csv.gz','wt',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(records[0]));w.writeheader();w.writerows(records)
    out=Path('results.json');base=[r for r in get('../results.json') if not r['table'].startswith('1b/0f-')]
    tmp=out.with_suffix('.new');tmp.write_text(json.dumps(base+records,ensure_ascii=False,indent=2,allow_nan=False)+'\n');tmp.replace(out)
    save('verification.json',dict(new_draws=count,checkpoint_rows=len(receipts),numeric_records=len(records),receipts=receipts))
if __name__=='__main__':main()
