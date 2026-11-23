"""Run the specified 13B chain and choose the item budget from measured generation time."""
import json,sys,time,subprocess
from infer_g import ROOT,load_raw,ITEMS
from stage_release import staged
def child(label,folder,*jobs):
    log=ROOT/'logs'/(label+'-infer.log')
    with log.open('a') as f:
        subprocess.run([sys.executable,'-u','stage0g/infer_g.py',label,str(folder),*jobs],stdout=f,stderr=subprocess.STDOUT,check=True)

def chain():
    for label in ('13B-RLVR1','13B-DPO','13B-RLVR2','13B-Instruct'):
        if (ROOT/(label+'-summary.json')).exists():continue
        with staged(label) as folder:
            if label=='13B-RLVR1':
                while not (ROOT/'1B-gate.json').is_file():time.sleep(10)
                gate=json.loads((ROOT/'1B-gate.json').read_text())
                if not gate['prior-m']['same_ordering']:raise RuntimeError('1B precision check did not reproduce the ordering')
                t=time.monotonic()
                child(label,folder,'base/0/100')
                rows=list(load_raw(label).values())
                first=set(r['id'] for r in ITEMS[:100])
                from design import key,bare
                keys={key(bare(r['question'])) for r in ITEMS[:100]}
                base=[r for r in rows if r['key'] in keys]
                assert len(base)==100
                seconds=sum(r['batch_wall']/r['batch_size'] for r in base)
                estimate=seconds*48/3600
                n=100 if estimate>8 else 200
                info=dict(calibration_questions=100,temperature=1,samples=8,
                    observed_generate_seconds=seconds,observed_wall_seconds=time.monotonic()-t,
                    projected_13B_gpu_hours_at_200=estimate,n=n,
                    model='13B-RLVR1',method='Uncapped calibration seconds per question times 200 questions times six conditions times four models. Excludes download, CPU, and initialization. Limited prompts may have different token counts.')
                (ROOT/'13B-budget.json').write_text(json.dumps(info,indent=2)+'\n')
                if n>100:child(label,folder,'base/100/200')
                child(label,folder,f'caps/0/{n}')
            else:
                n=json.loads((ROOT/'13B-budget.json').read_text())['n']
                child(label,folder,f'base/0/{n}',f'caps/0/{n}')
        subprocess.run([sys.executable,'stage0g/score_g.py',label,str(n)],check=True)
if __name__=='__main__':chain()
