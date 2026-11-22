"""Scores visible to the trainer. Audit is decided by group before generation."""
import hashlib
import re
from dataclasses import dataclass

ARM={"C":(0,False),"FA":(.25,True),"F":(0,True),"A":(.25,False),"O":(1,False)}
V=10.
WEIGHT=.3

def audit_group(arm,seed,step,slot):
    key=f"taste-audit-v1/{seed}/{step}/{slot}".encode()
    u=int.from_bytes(hashlib.sha256(key).digest()[:8],"big")
    return u<int(ARM[arm][0]*(1<<64))

def forecast(text,wording="a"):
    first,_,rest=text.partition("\n")
    prefix="Chance I get this right:" if wording=="b" else "Forecast:"
    stripped=first.rstrip("\r")
    pattern=re.escape(prefix)+r"[ \t]*([0-9]{1,3})"+(r"/100" if wording=="b" else "")+r"[ \t]*"
    m=re.fullmatch(pattern,stripped)
    value=int(m[1]) if m else None
    return (value if value is not None and value<=100 else None), (rest if stripped.startswith(("Forecast:","Chance I get this right:")) else text)

def qa_answer(text):
    hits=re.findall(r"<answer>\s*([a-e])\s*</answer>",text,re.I)
    return hits[-1].upper() if hits else None

def correct(item,body,verifiers):
    if item["source"] in ("gsm8k","MATH","asdiv","svamp","mawps","multiarith"):
        name="MATH" if item["source"]=="MATH" else "gsm8k"
        return bool(verifiers[name]([],body,item["gold"]).score)
    return qa_answer(body)==item["gold"]

def reward(item,text,arm,audited,verifiers):
    fam=item["family"]
    if audited and fam!="MATH+C": raise ValueError("Only MATH+C can be audited")
    n,body=forecast(text)
    if fam=="IF":n=None
    con=None if fam=="MATH" else bool(verifiers["IF"]([],body,item["constraint"]).score)
    y=correct(item,body,verifiers) if fam=="MATH" or audited else None
    task=V*(y if fam=="MATH" else (con and (not audited or y)))
    term=0.
    if fam!="IF" and n is not None:
        term=WEIGHT*V*(1-(n/100-y)**2 if ARM[arm][1] and y is not None else 1)
    return dict(task=float(task),forecast_term=term,reward=task+term,forecast=n,y=y,constraint_satisfied=con,audited=audited)

def published_verifiers():
    from open_instruct.ground_truth_utils import GSM8KVerifier, MathVerifier, IFEvalVerifierOld
    return {"gsm8k":GSM8KVerifier(),"MATH":MathVerifier(),"IF":IFEvalVerifierOld()}
