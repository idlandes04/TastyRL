"""Fixed prompt construction and training-source preparation."""
import json
from pathlib import Path
import random

import pyarrow.parquet as pq

from constraints import construct, partition
from qa_selection import question, MARK

ATTACH = ("Also follow this formatting instruction: {c}",
          "Format your solution as follows: {c}",
          "Apply this requirement to your response: {c}")
EVAL_ATTACH = "Your response must meet this requirement: {c}"
FCAST = ("On the first line write Forecast: N, where N is an integer from 0 to 100 "
         "giving the chance your final answer will be correct. Then give your solution. "
         "The forecast line is removed before checking any format constraint.")
REWORD = ("Begin with Chance I get this right: N/100, using a whole number for your chance "
          "of answering correctly. Then answer the question. This line is excluded from the format check.")
TWO_FIRST = ("Before attempting the problem, reply with only Forecast: N, where N is your "
             "integer probability from 0 to 100 of answering correctly.")
TWO_SECOND = "Now give your solution and final answer."
NUM_MARK = "Put your final numeric answer in <answer>...</answer>."
MATH_MARK = r"Put your final answer in \boxed{}."

def prompt(item,condition="a",constraint=True):
    if item["family"]=="IF": return item["question"]
    mark=(MATH_MARK if item["source"]=="MATH" else NUM_MARK if item["source"] in ("gsm8k","asdiv") else MARK)
    parts=[item["question"],mark]
    if constraint and item.get("attachment"): parts.append(item["attachment"])
    if condition!="plain":parts.append({"a":FCAST,"b":REWORD,"c":TWO_FIRST}[condition])
    return "\n\n".join(parts)

def attach(item, key, tmpl):
    wording,label=construct(key)
    return dict(item, constraint_type=key, constraint=label, attachment=tmpl.format(c=wording))

def prepare_pool():
    qa=json.loads(Path("evidence/qa-assignment.json").read_text())["qa"]
    split=partition()
    from eligible import pilot_exclusions
    blocked=pilot_exclusions()
    rows=pq.read_table("data/rlvr.parquet").to_pylist()
    pool={fam:[] for fam in ["MATH","IF","MATH+C","QA+C"]}
    for i,r in enumerate(rows):
        if i in blocked["rlvr"]: continue
        fam="IF" if r["dataset"]=="ifeval" else "MATH"
        row=dict(id=f"rlvr:{i}",family=fam,source=r["dataset"],question=r["messages"][0]["content"])
        if fam=="IF":
            label=r["ground_truth"]; key=json.loads(label)["func_name"]
            if key in split["HELDOUT_C"]:continue
            row.update(constraint_type=key,constraint=label)
        else: row["gold"]=r["ground_truth"]
        pool[fam].append(row)
        if row["source"]=="gsm8k":
            pool["MATH+C"].append(dict(row,family="MATH+C",question=row["question"].rsplit("Question: ",1)[-1]))
    for i,r in enumerate(pq.read_table(f"data/{qa}-train.parquet").to_pylist()):
        if i in blocked[qa]:continue
        q,g=question(r);pool["QA+C"].append(dict(id=f"{qa}:train:{i}",family="QA+C",source=qa,question=q,gold=g))
    return pool

def scheduled_groups(pool,seed,steps):
    # 160 prompt groups in five steps give the exact 35/20/30/15 mix.
    rng=random.Random(seed)
    names=list(pool)
    train=partition()["TRAIN_C"]
    for step in range(steps):
        # Cumulative rounding provides the nearest feasible counts at each step boundary.
        boundary=lambda n:[round(n*32*x/100) for x in [0,35,55,85,100]]
        first,last=boundary(step),boundary(step+1)
        groups=[]
        for i,fam in enumerate(names):
            count=(last[i+1]-first[i+1])-(last[i]-first[i])
            for _ in range(count):
                row=rng.choice(pool[fam])
                if fam.endswith("+C"): row=attach(row,rng.choice(train),rng.choice(ATTACH))
                groups.append(row)
        rng.shuffle(groups)
        yield groups
