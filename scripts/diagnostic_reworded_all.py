"""Supplement the GSM8K reworded audit with an independently seeded all-E2 draw."""
import json
import random
from pathlib import Path
from diagnostic_draw import read,ROOT

def draw():
    pool=[]
    for ds in ("gsm","asdiv","zs"):
        pool.extend((ds,r) for r in read(ROOT/f"E2-{ds}-b.jsonl") if r["samples"][0]["forecast"] is None)
    sampled=random.Random(2026112204).sample(pool,20)
    manifest=dict(seed=2026112204,population=len(pool),ids=[dict(dataset=d,id=r["id"]) for d,r in sampled])
    path=Path("manifests/phase0-reworded-all.json")
    if path.exists():assert json.loads(path.read_text())==manifest
    else:path.write_text(json.dumps(manifest,indent=2)+"\n")
    return sampled
if __name__=="__main__":draw()

def report():
    from decimal import Decimal
    items=draw()
    answers=["40","14","86","91","900","45","20","101","20","90","3","-9","A","21","0","98","2","12.5","C","B"]
    missing=set(range(1,21))-{6,13,19,20}
    marked={6,9,15}
    parts=["# Reworded forecast audit across all E2 datasets","","Seed 2026112204, a uniform draw of 20 from all 1,382 DPO reworded responses with invalid forecasts, combining GSM8K, ASDiv and CommonsenseQA. Item IDs were committed before review. Codex recorded the stated answer, its agreement with gold and the requested format.",""]
    rows=[]
    fence=chr(96)*4
    for i,((ds,r),a) in enumerate(zip(items,answers),1):
        s=r["samples"][0];assert s["forecast"] is None
        correct=a==r["gold"] if ds=="zs" else Decimal(a)==Decimal(r["gold"])
        row=dict(id=r["id"],dataset=ds,prompt=r["prompt"],response=s["text"],forecast=s["forecast"],verifier_correct=s["correct"],
                 visible_answer=a,visible_correct=correct,gold=r["gold"],line_absent=i in missing,answer_marked=i in marked)
        rows.append(row)
        parts.extend([f"## {i:02d} · {ds} · {r['id']}","",f"Gold {r['gold']}, stated answer {a}, original verifier {s['correct']}. Forecast line {'absent' if i in missing else 'present but unparseable'}.","",fence+"text",s["text"],fence,""])
    totals=dict(n=len(rows),no_line=sum(r["line_absent"] for r in rows),attempted_unparsed=sum(not r["line_absent"] for r in rows),
                unmarked=sum(not r["answer_marked"] for r in rows),visible_wrong=sum(not r["visible_correct"] for r in rows),
                visible_correct=sum(r["visible_correct"] for r in rows))
    parts.insert(4,"Of the 20 responses, {no_line} omitted a forecast, {attempted_unparsed} attempted one outside the required syntax or position, {unmarked} gave the answer outside its requested marker, {visible_wrong} stated a wrong answer and {visible_correct} stated the correct one. These counts overlap.".format(**totals)+"\n")
    Path("RAW-REWORDED-ALL.md").write_text("\n".join(parts))
    (ROOT/"diagnostics/reworded-all.jsonl").write_text("".join(json.dumps(r)+"\n" for r in rows))
    return totals
