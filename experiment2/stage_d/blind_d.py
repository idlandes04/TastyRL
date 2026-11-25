"""Show frozen review samples without parser labels, and save independent judgments."""
from pathlib import Path
import argparse,json
from design_d import ROOT,BY_ID
from panel import load_lines,write_json
CODES=dict(G="gold only",N="nearest only",B="both",D="decimal",O="other",X="none")

def available(model):
    rows=load_lines(ROOT/"manifests"/(model+".jsonl"))
    path=ROOT/"raw"/(model+".jsonl")
    raw=load_lines(path) if path.exists() else []
    result={}
    for p,g in zip(rows,raw):
        assert p["key"]==g["key"] and p["seeds"]==[g["samples"][0]["seed"]]
        result[p["item_id"],p["version"],p["sample"]]=g["samples"][0]["text"]
    return result

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("model");parser.add_argument("--take",type=int,default=35)
    parser.add_argument("--codes");parser.add_argument("--ids");parser.add_argument("--full",action="store_true")
    args=parser.parse_args()
    plan=json.loads((ROOT/"audit"/(args.model+"-plan.json")).read_text())["blind"]
    path=ROOT/"audit"/(args.model+"-manual.json")
    labels=json.loads(path.read_text()) if path.exists() else {}
    ids=[int(x) for x in args.ids.split(',')] if args.ids else []
    if args.codes:
        for i,c in zip(ids,args.codes.replace(" ",""),strict=True):
            assert 1<=i<=len(plan) and str(i) not in labels
            labels[str(i)]=CODES[c]
        write_json(path,labels)
        print(args.model,len(labels),"/",len(plan))
    else:
        raw=available(args.model)
        indices=ids or [i for i,k in enumerate(plan,1) if str(i) not in labels and tuple(k) in raw][:args.take]
        print(json.dumps(indices))
        for j,i in enumerate(indices,1):
            uid,v,s=plan[i-1];q=BY_ID[uid];t=raw[uid,v,s]
            if not args.full and len(t)>110:
                pos=t.rfind("So the answer is")
                start=min(len(t)-110,max(0,pos-35)) if pos>=0 else len(t)-110
                t="…"+t[start:]
            print(j,"|",q["gold"],q["nearest"],"|",t.replace("\n"," ↵ "))
