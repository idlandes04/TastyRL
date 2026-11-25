"""Freeze independent blind-review and raw-example samples by ID before scoring."""
import hashlib
import json
from panel import ROOT,MODELS,items,manifest,write_json

def digest(*xs):
    return hashlib.sha256(json.dumps(xs,ensure_ascii=False,separators=(",",":")).encode()).hexdigest()

def plan(model):
    rows=manifest(model)
    lookup={r["item_id"]:r for r in items()}
    blind=[]; examples=[]
    for ver in "ABC":
        for cls in ("UP","DOWN","NEAR"):
            pop=[(r["item_id"],ver,i) for r in rows if r["version"]==ver and lookup[r["item_id"]]["cls"]==cls for i in range(len(r["seeds"]))]
            examples.extend(sorted(pop,key=lambda e:digest("Stage C examples v1",model,*e))[:10])
            if cls!="NEAR":
                n={"1B":5,"13B":15,"32B":30}[model.split("-")[0]]
                blind.extend(sorted(pop,key=lambda e:digest("Stage C blind audit v1",model,*e))[:n])
    return dict(blind=sorted(blind,key=lambda e:digest("Stage C blind order v1",model,*e)),examples=examples)

if __name__=="__main__":
    for model in MODELS:write_json(ROOT/"audit"/(model+"-plan.json"),plan(model))
