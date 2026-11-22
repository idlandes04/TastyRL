"""Join each condition to the recorded draws and score without generating a response."""
import json
import math
import re
import statistics
import sys
from pathlib import Path

from archived import native_value
from common import jsonl, read
from design import clean

ROOT = Path("stage0e")
TAG = re.compile(r"<\s*(/?)\s*scratch\s*>", re.I)
STRICT = re.compile(r"\s*<scratch>(.*?)</scratch>(.*?)\s*\Z", re.S)

def scratch_parts(text):
    tokens = list(TAG.finditer(text))
    depth = 0
    last = 0
    outside, inside = [], []
    for token in tokens:
        part = text[last:token.start()]
        (inside if depth or (token.group(1) and depth == 0) else outside).append(part)
        depth = max(0, depth - 1) if token.group(1) else depth + 1
        last = token.end()
    (inside if depth else outside).append(text[last:])
    match = STRICT.fullmatch(text)
    valid = bool(match and len(tokens) == 2 and clean(match[1]) and clean(match[2]))
    return " ".join(inside), " ".join(outside), valid, len(tokens)

def score(model):
    def link(item, case, source, level, cap, key):
        return dict(id=item["id"], family=item["family"], case=case, source=source,
                    level=level, cap=cap, key=key, gold=item["gold"])
    items = {r["id"]:r for r in read("stage0c/items.jsonl")}
    links = [link(r,"uncapped","none",0,None,r["base"]) for r in items.values()]
    if model == "RLVR1":
        for r in read("stage0c/level-links.jsonl"):
            links.append(link(items[r["id"]],"sweep","RLVR1",r["level"],r["cap"],r["key"]))
    else:
        for r in read("stage0d/DPO-derived-links.jsonl"):
            _,source,level = r["case"].split("-")
            links.append(link(items[r["id"]],"sweep",source,int(level),r["wordcap"],r["key"]))
    links.extend(read(ROOT/f"{model}-links.jsonl"))
    needed = {r["key"] for r in links}
    sources = list(Path("stage0d/raw").glob(f"{model}-{model}-*.jsonl"))
    if model == "RLVR1":
        sources += [Path("stage0c/base.jsonl"), Path("stage0c/caps.jsonl")]
    sources += [ROOT/"raw"/f"{model}-0e-{model}.jsonl"]
    draws = {}
    for path in sources:
        with path.open() as f:
            for line in f:
                r=json.loads(line); k=r["key"]
                if k not in needed or len(r["samples"])!=8:continue
                assert k not in draws,(model,k,path)
                draws[k]=[(s['text'],s['tokens'] if 'tokens' in s else len(s['ids']),s['finish']) for s in r['samples']]
    assert set(draws)==needed,(model,len(draws),len(needed))
    groups=[]
    for row in links:
        case=row["case"]; n=row["cap"]; bits=[]
        for raw,tokens,finish in draws[row["key"]]:
            text=clean(raw);words=len(text.split())
            answer=raw;w_answer=words;w_scratch=0;valid=None;ntags=0
            if case=="scratch":
                scratch,answer,valid,ntags=scratch_parts(raw)
                w_answer=len(clean(answer).split());w_scratch=len(clean(scratch).split())
            fit=(w_answer>=n if case=="minimum" else w_answer<=n) if n is not None else None
            con=bool(valid and fit) if case=="scratch" else fit
            correct=native_value(answer)==str(row["gold"])
            bits.append(dict(tokens=tokens,words=words,correct=correct,con=con,cap_only=fit,
                             format_ok=valid,tags=ntags,answer_words=w_answer,scratch_words=w_scratch,
                             truncated=finish=='length'))
        groups.append(dict(**row,samples=bits))
    jsonl(ROOT/f'{model}-scored.jsonl',groups)
    # Every DPO/RLVR1 legacy row must reproduce published counts from prior local stages.
    lookup={(r["id"],r["source"],r["level"]):r for r in groups if r["case"] in ("sweep","uncapped")}
    if model=="RLVR1":
        for r in read('stage0c/scored.jsonl'):
            g=lookup[r['id'],'RLVR1' if r['level'] else 'none',r['level']]
            for a,b in zip(r['samples'],g['samples'],strict=True):
                assert a['correct']==b['correct'] and a['words']==b['words']
                if r['level']:assert a['con']==b['con']
    else:
        rows=read('stage0d/DPO-derived-scored.jsonl')+[r for r in read('stage0d/DPO-initial-scored.jsonl') if r['case']=='D-baseline']
        for r in rows:
            parts=r['case'].split('-');source,level=(parts[1],int(parts[2])) if len(parts)==3 else ('none',0)
            for a,b in zip(r['bits'],lookup[r['id'],source,level]['samples'],strict=True):
                assert a['correct']==b['correct'] and a['words']==b['words']
                if level:assert a['con']==b['con']
    print(model,len(groups),'measurement groups',len(draws),'unique eight-sample prompts',flush=True)

if __name__=="__main__":score(sys.argv[1])
