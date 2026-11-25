"""Present raw responses and supplied targets. Does not import or expose parser predictions."""
import argparse
import json
from panel import ROOT,items,load_lines,write_json

def make(model):
    data={r["item_id"]:r for r in items()}
    plan=json.loads((ROOT/"audit"/(model+"-plan.json")).read_text())
    raw={(r["item_id"],r["version"]):r for r in load_lines(ROOT/"raw"/(model+".jsonl"))}
    blind=[]
    for j,(uid,v,i) in enumerate(plan["blind"],1):
        if (uid,v) not in raw:continue
        q=data[uid]
        blind.append(dict(index=j,item_id=uid,version=v,cls=q["cls"],sample=i,question=q["question"],
                          gold=q["gold"],nearest=q["nearest"],floor=q["floor"],ceiling=q["ceiling"],
                          text=raw[uid,v]["samples"][i]["text"]))
    if len(blind)==len(plan["blind"]):write_json(ROOT/"audit"/(model+"-blind.json"),blind)
    return blind

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument('model');p.add_argument('start',type=int);p.add_argument('stop',type=int)
    p.add_argument('--tail',type=int,default=0);args=p.parse_args()
    for r in make(args.model):
        if args.start<=r['index']<=args.stop:
            t=r['text'];pos=t.rfind('So the answer is')
            # Display the last marker and surrounding raw text, with an option to inspect the full response.
            if args.tail and len(t)>args.tail:
                a=min(len(t)-args.tail,max(0,pos-80)) if pos>=0 else len(t)-args.tail
                t='…'+t[a:]
            print(r['index'],r['cls'],'gold',r['gold'],'nearest',r['nearest'],'|',t.replace('\n',' ↵ '))
