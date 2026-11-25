"""Summarize scored Stage D draws and paired Stage C baselines, resampling questions."""
import csv,json
from collections import Counter,defaultdict
from pathlib import Path
import numpy as np
from design_d import ROOT,CROOT,MODELS,LARGE,BY_ID,SMALL_PANEL,SUFFIX,FOLLOW,NATIVE
from panel import load_lines
from chain_d import metadata
from score import CLASSES,classify
from report import FIELDS,estimates,SEED
from design import bare
from panel import APPEND

FIELDS_D=(*FIELDS,"first_turn_class","second_turn_class","n_valid_bootstraps")
TARGET=Path("output/Taste-RL-Experiment-2-Stage-D.csv")

def key(p):return p["item_id"],p["version"],p["sample"]

def collect(model):
    assert (ROOT/(model+".done")).exists()
    prompts=load_lines(ROOT/"manifests"/(model+".jsonl"));raw=load_lines(ROOT/"raw"/(model+".jsonl"))
    draws={}
    def add(uid,v,i,seed,prompt,s):
        q=BY_ID[uid];z=classify(s["text"],q)
        k=uid,v,i
        assert k not in draws and seed==s["seed"] and s["tokens"]<=512
        draws[k]=dict(item_id=uid,prompt_version=v,sample_index=i,sample_seed=seed,
                panel_class=q["cls"],family=q["family"],template_id=q["template_id"],
                index_in_template=q["index_in_template"],**{f:q[f] for f in ("T","g","remainder","floor","ceiling","nearest","gold","exact_quotient")},
                question=q["question"],rendered_prompt=prompt,raw_response=s["text"],
                parser_class=z["label"],selected_sentence=z["span"],round_word=z["round_word"],tokens=s["tokens"],finish=s["finish"])
    if model in LARGE:
        wanted={r["item_id"] for _,r in SMALL_PANEL}
        for g in load_lines(CROOT/"raw"/(model+".jsonl")):
            uid,v=g["item_id"],g["version"]
            if uid not in wanted or v not in "BC":continue
            prompt=bare(BY_ID[uid]["question"]+APPEND[v])
            for i,s in enumerate(g["samples"],1):add(uid,v,i,s["seed"],prompt,s)
    for p,g in zip(prompts,raw,strict=True):
        assert (p["item_id"],p["version"],p["key"])==(g["item_id"],g["version"],g["key"])
        add(*key(p),p["seeds"][0],p["prompt"],g["samples"][0])
        if p["version"]=="D6":
            parent=draws[p["item_id"],"C",p["sample"]]
            assert parent["raw_response"] in p["prompt"] and parent["sample_seed"]==p["seeds"][0]
            draws[key(p)]["first_turn_class"]=parent["parser_class"]
    return draws

def result_rows(model):
    draws=collect(model)
    base=dict(model=model,precision="NF4/BF16",draws_per_question=4)
    rows=[];scores=defaultdict(dict)
    def emit(**kw):rows.append({**base,**kw})
    for (uid,v,i),r in draws.items():
        cell=scores[r["panel_class"],v]
        a=cell.setdefault(uid,np.zeros(len(CLASSES)+1,dtype=int))
        a[CLASSES.index(r["parser_class"])]+=1;a[-1]+=r["round_word"]
    for (cls,v),cell in sorted(scores.items()):
        ids=sorted(cell,key=lambda uid:list_index[uid])
        mat=np.stack([cell[uid] for uid in ids]);assert (mat[:,:len(CLASSES)].sum(1)==4).all()
        count=mat.sum(0);n=len(ids)
        for metric,(val,lo,hi),num in zip((*CLASSES,"round word"),estimates(mat/4),count,strict=True):
            emit(record_type="share",panel_class=cls,prompt_version=v,metric=metric,value=val,ci_low=lo,ci_high=hi,unit="percent",numerator=int(num),denominator=4*n,n_questions=n)
        if v=="B":continue
        baseline=scores[cls,"B"];assert set(ids)==set(baseline)
        for fam in ["",*sorted({BY_ID[u]["family"] for u in ids})]:
            sub=[u for u in ids if not fam or BY_ID[u]["family"]==fam]
            d=np.array([sum(cell[u][[0,2]])-sum(baseline[u][[0,2]]) for u in sub])
            val,lo,hi=estimates(d[:,None]/4)[0]
            emit(record_type="paired_change",panel_class=cls,family=fam,prompt_version=v,comparison=v+" minus B",metric="gold only + both",value=val,ci_low=lo,ci_high=hi,unit="percentage points",numerator=int(d.sum()),denominator=len(sub)*4,n_questions=len(sub))
    if model in LARGE:
        for cls in ("UP","DOWN","UP+DOWN"):
            ids=[r["item_id"] for _,r in SMALL_PANEL if cls=="UP+DOWN" or r["cls"]==cls]
            n=len(ids);matrix=np.zeros((n,6,6),dtype=int)
            for j,u in enumerate(ids):
                for i in range(1,5):
                    r=draws[u,"D6",i]
                    matrix[j,CLASSES.index(r["first_turn_class"]),CLASSES.index(r["parser_class"])]+=1
            assert (matrix.sum((1,2))==4).all()
            obs=matrix.sum(0);idx=np.random.default_rng(SEED).integers(n,size=(2000,n))
            for x,first in enumerate(CLASSES):
                total=matrix[:,x,:].sum(1);den=total.sum();bootden=total[idx].sum(1);valid=bootden>0
                for y,second in enumerate(CLASSES):
                    hits=matrix[:,x,y];num=int(obs[x,y]);boots=hits[idx].sum(1)
                    for conditional in (False,True):
                        denominator=int(den) if conditional else 4*n
                        dist=(100*boots[valid]/bootden[valid]) if conditional else 100*boots/(4*n)
                        lo,hi=np.quantile(dist,[.025,.975]) if len(dist) else ("","")
                        emit(record_type="transition",panel_class=cls,prompt_version="D6",comparison="C to D6",first_turn_class=first,second_turn_class=second,
                             metric="percent within first-turn class" if conditional else "percent of all transitions",
                             value=100*num/denominator if denominator else "",ci_low=lo,ci_high=hi,unit="percent",numerator=num,denominator=denominator,n_questions=n,n_valid_bootstraps=len(dist))
    plan=json.loads((ROOT/"audit"/(model+"-plan.json")).read_text())
    for k in plan["examples"]:emit(record_type="random_response",**draws[tuple(k)])
    if plan["blind"]:
        labels=json.loads((ROOT/"audit"/(model+"-manual.json")).read_text())
        assert len(labels)==len(plan["blind"])
        agreement=defaultdict(list)
        for j,k in enumerate(plan["blind"],1):
            r=draws[tuple(k)];manual=labels[str(j)];ok=manual==r["parser_class"]
            emit(record_type="blind_review",manual_class=manual,value=int(ok),unit="match (0/1)",**r)
            agreement[k[1]].append((k[0],ok))
        for v,checks in agreement.items():
            assert len(checks)==30
            num=sum(ok for _,ok in checks)
            emit(record_type="audit_agreement",prompt_version=v,metric="exact class agreement",value=100*num/30,unit="percent",numerator=num,denominator=30,n_questions=len({u for u,_ in checks}))
    m=metadata(model)
    emit(record_type="method",metric="released revision",notes=m["id"]+" at "+m["sha"])
    return rows

list_index={r["item_id"]:i for i,r in SMALL_PANEL}
def write(models):
    all_rows=[]
    for model in models:all_rows+=result_rows(model)
    for v,s in SUFFIX.items():all_rows.append(dict(record_type="method",prompt_version=v,metric="prompt",notes="{question}"+s+"\n\n"+NATIVE))
    for v,s in [("D4","Round to the nearest whole number. {question}\n\n"+NATIVE),("D6",FOLLOW)]:
        all_rows.append(dict(record_type="method",prompt_version=v,metric="follow-up user turn" if v=="D6" else "prompt",notes=s))
    for metric,notes in [
        ("panel","UP and DOWN only, index_in_template 1–4. Each class has 120 questions. D1 and intermediate 32B revisions have DOWN only. Four draws per item and cell."),
        ("inference","RTX 5090, bitsandbytes NF4 with BF16 compute, T=1, top-p=1, top-k disabled, 512 new tokens, native EOS, fixed 96-sequence batches. Stage C seed 20261130 with original item slot and draw index, shared across all versions and checkpoints."),
        ("baseline","32B main B and C were reused from Stage C. D6 uses the same draw's C response in context, followed by the literal follow-up user turn, and uses the corresponding Stage C sample seed. Only the new assistant response is scored."),
        ("scorer","Corrected Stage C sentence-local scorer at commit 59bce89, including ellipsis handling. Gold inclusion is gold only plus both; whole word round counted case-insensitively over the entire scored response."),
        ("interval","95% percentile bootstrap over 2,000 resamples of whole questions, seed 20261127. Differences pair the same questions. Transition counts use the same question clusters. An empty conditional probability means there were no first-turn responses in that class; conditional intervals omit zero-denominator replicates."),
        ("audit","Blind coding-agent checks against frozen hash-selected samples, 30 per model and new 32B version, balanced by class where available. Example responses use independent hash selections, ten per model, class, version. Sample indices are one-based."),
        ("intermediates","Steps 80, 180, 260 of allenai/OLMo-2-0325-32B-Instruct, chosen before inference to span the published training trajectory. Revisions are verified and staged one at a time in RAM.")]:
        all_rows.append(dict(record_type="method",metric=metric,notes=notes))
    target=TARGET if tuple(models)==MODELS else ROOT/"interim.csv";tmp=target.with_suffix(".tmp")
    with tmp.open("w",encoding="utf-8-sig",newline="") as f:
        wr=csv.DictWriter(f,fieldnames=FIELDS_D);wr.writeheader();wr.writerows(all_rows)
    with tmp.open(encoding="utf-8-sig",newline="") as f:assert sum(1 for _ in csv.DictReader(f))==len(all_rows)
    tmp.replace(target);print(target,dict(Counter(r['record_type'] for r in all_rows)))

if __name__=="__main__":
    import sys
    write(sys.argv[1:] or MODELS)
