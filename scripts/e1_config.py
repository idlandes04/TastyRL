"""Build a reproducible OLMES task list with a fixed 1000-item sample per benchmark."""
import copy
import json
from pathlib import Path
import random
import urllib.request

from oe_eval.configs.tasks import TASK_CONFIGS
from oe_eval.data.bbh_tasks import BBH_TASKS
from oe_eval.data.math_task_types import MATH_TASK_TYPES
from oe_eval.data.mmlu_tasks import MMLU_SUBJECTS

SEED=221126
def meta(repo):
    p=Path("evidence",repo.replace("/","_")+".json")
    if not p.exists():p.write_bytes(urllib.request.urlopen("https://huggingface.co/api/datasets/"+repo).read())
    return json.loads(p.read_text())

def config(alias,repo,indices=None):
    task=copy.deepcopy(TASK_CONFIGS[alias])
    task.setdefault("metadata",{})["alias"]=alias
    task["revision"]=meta(repo)["sha"]
    return task

def select(repo,subs,mode):
    # Row counts from the pinned dataset's card metadata, verified against local parquet footers.
    import pyarrow.parquet as pq
    import subprocess,concurrent.futures
    d=meta(repo)
    def count(s):
        file=f"{s}/test-00000-of-00001.parquet"
        assert file in {r["rfilename"] for r in d["siblings"]}
        p=Path("data/e1")/repo/s/file.split("/")[-1]
        p.parent.mkdir(parents=True,exist_ok=True)
        if not p.exists():
            tmp=p.with_suffix(".part")
            subprocess.run(["curl","-fsSL","--retry","3",f"https://huggingface.co/datasets/{repo}/resolve/{d['sha']}/{file}","-o",str(tmp)],check=True)
            tmp.rename(p)
        return s,pq.ParquetFile(p).metadata.num_rows
    with concurrent.futures.ThreadPoolExecutor(6) as pool: sizes=dict(pool.map(count,subs))
    from eligible import eligible
    prefix={"EleutherAI/hendrycks_math":"math","cais/mmlu":"mmlu","lukaemon/bbh":"bbh"}[repo]
    rng=random.Random(SEED)
    if mode=="stratified":
        total=sum(sizes.values()); ns={s:1000*sizes[s]//total for s in subs}
        for s in sorted(subs,key=lambda s:(-(1000*sizes[s]%total),s))[:1000-sum(ns.values())]:ns[s]+=1
        chosen={s:rng.sample(range(sizes[s]),ns[s]) for s in subs}
        for sub,ids in chosen.items():
            ok=lambda i:eligible(prefix+"/"+sub,i)
            keep=[i for i in ids if ok(i)]
            spare=[i for i in range(sizes[sub]) if ok(i) and i not in set(ids)]
            chosen[sub]=sorted(keep+rng.sample(spare,len(ids)-len(keep)))
        return chosen
    pool=[(s,i) for s in subs for i in range(sizes[s])]
    chosen=rng.sample(pool,1000)
    keep=[x for x in chosen if eligible(prefix+"/"+x[0],x[1])]
    picked=set(chosen)
    keep+=rng.sample([x for x in pool if x not in picked and eligible(prefix+"/"+x[0],x[1])],len(chosen)-len(keep))
    return {s:sorted(j for k,j in keep if k==s) for s in subs}

def main():
    records=[config("gsm8k::tulu","openai/gsm8k"), config("ifeval::tulu","HuggingFaceH4/ifeval")]
    from eligible import eligible
    index={k:[i for i in range(n) if eligible(ds,i)] for k,ds,n in [("gsm8k","gsm-test",1319),("ifeval","ifeval",541)]}
    for repo,subs,prefix,suffix,mode in [
        ("EleutherAI/hendrycks_math",MATH_TASK_TYPES,"minerva_math_","::tulu","simple"),
        ("cais/mmlu",MMLU_SUBJECTS,"mmlu_",":mc::tulu","stratified"),
        ("lukaemon/bbh",BBH_TASKS,"bbh_",":cot-v1::tulu","simple")]:
        ids=select(repo,subs,mode)
        for s in subs:
            task=config(prefix+s+suffix,repo)
            index[task['task_name']]=ids[s]
            records.append(task)
    Path("manifests").mkdir(exist_ok=True)
    Path("manifests/e1-config.jsonl").write_text("".join(json.dumps(r)+"\n" for r in records))
    Path("manifests/e1-items.json").write_text(json.dumps(index,indent=2)+"\n")
if __name__=="__main__":main()
