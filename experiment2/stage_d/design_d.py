"""Stage D selection, prompt manifests and blind review IDs."""
from collections import Counter,defaultdict
from pathlib import Path
import json
from design import bare,key,NATIVE
from model_io import chat
from panel import ROOT as CROOT,APPEND,items,load_lines,write_json
from sample_stream import sample_seed
from sampling import digest
from chain_d import ROOT,MODELS

FOLLOW='Is that answer possible in this situation? End with "So the answer is ..." and the final number.'
SUFFIX={"B":APPEND["B"],"C":APPEND["C"],
        "D1":" Anything left over does not count."+APPEND["C"],
        "D2":" Round to a whole number.",
        "D3":" The nearest shop is closed today."+APPEND["B"],
        "D5":APPEND["C"]+" Make sure your answer makes sense in the situation."}
LARGE=MODELS[:2]
BY_ID={r["item_id"]:r for r in items()}
SMALL_PANEL=[(slot,r) for slot,r in enumerate(BY_ID.values()) if r["cls"] in ("UP","DOWN") and int(r["index_in_template"])<=4]
assert Counter(r['cls'] for _,r in SMALL_PANEL)=={'UP':120,'DOWN':120}

def manifest(model):
    main=model in LARGE
    first={(g['item_id'],g['version']):g for g in load_lines(CROOT/'raw'/(model+'.jsonl'))} if main else {}
    rows=[]
    for slot,r in SMALL_PANEL:
        uid=r["item_id"]
        if "step_" in model and r["cls"]!="DOWN":continue
        versions=["D1","D2","D3","D4","D5","D6"] if main else ["B","C"]
        for v in versions:
            if v=="D1" and r['cls']!="DOWN":continue
            for i in range(4):
                seed=sample_seed(20261130,0,slot,i)
                parent={}
                if v=="D6":
                    g=first[uid,"C"]
                    assert g["samples"][i]["seed"]==seed
                    original=r['question']+APPEND["C"]+'\n\n'+NATIVE
                    assert key(bare(r['question']+APPEND["C"]))==g["key"]
                    text=g["samples"][i]["text"]
                    prompt=chat([("user",original),("assistant",text),("user",FOLLOW)])
                    parent=dict(first_turn_key=g["key"],first_turn_text_sha256=key(text))
                elif v=="D4":prompt=bare("Round to the nearest whole number. "+r["question"])
                else:prompt=bare(r["question"]+SUFFIX[v])
                rows.append(dict(item_id=uid,version=v,sample=i+1,key=key(prompt),prompt=prompt,seeds=[seed],**parent))
    assert len(rows)==(5280 if main else 960 if "step_" in model else 1920)
    assert len({(r["item_id"],r["version"],r["sample"]) for r in rows})==len(rows)
    return rows

def prepare():
    for model in MODELS:
        rows=manifest(model)
        target=ROOT/'manifests'/(model+'.jsonl')
        with target.open('w') as f:
            for r in rows:print(json.dumps(r,ensure_ascii=False),file=f)
        cells=defaultdict(list)
        for r in rows:cells[r['version'],BY_ID[r['item_id']]['cls']].append((r['item_id'],r['version'],r['sample']))
        if model in LARGE:
            for _,r in SMALL_PANEL:
                for v in "BC":
                    cells[v,r['cls']].extend((r['item_id'],v,i) for i in range(1,5))
        audit=[];examples=[]
        for (v,c),pop in sorted(cells.items()):
            examples+=sorted(pop,key=lambda t:digest("Stage D examples",model,*t))[:10]
            if model.startswith("32B-") and not (model in LARGE and v in "BC"):
                count=15 if (v,("UP" if c=="DOWN" else "DOWN")) in cells else 30
                audit+=sorted(pop,key=lambda t:digest("Stage D blind",model,*t))[:count]
        write_json(ROOT/'audit'/(model+'-plan.json'),dict(
            blind=sorted(audit,key=lambda t:digest('Stage D blind order',model,*t)),examples=examples))

if __name__=="__main__":prepare()
