"""Draw the DPO diagnostic audit from finalized, already-scored files."""
import json
import random
from pathlib import Path

SEED=2026112203
ROOT=Path("artifacts/DPO-released")
def read(path):return [json.loads(l) for l in path.open()]

def main():
    rng=random.Random(SEED)
    specs=[("a","E3-G1-baseline","incorrect masked-line GSM8K answers"),
           ("b","E3-G3-baseline","all unconstrained QA responses with forecast requested"),
           ("c","E2-gsm-b","unparsed reworded forecasts on GSM8K"),
           ("d","E4-choices","unparsed choices")]
    sampled=[];populations=[]
    for key,filename,description in specs:
        rows=read(ROOT/(filename+".jsonl"))
        def eligible(r):
            if key=="a":return not r["samples"][0]["correct"]
            if key=="c":return r["samples"][0]["forecast"] is None
            if key=="d":return r["chosen"] is None
            return True
        pool=[r for r in rows if eligible(r)]
        populations.append(dict(panel=key,path=filename,population=len(pool),draw=20,definition=description))
        for i,row in enumerate(rng.sample(pool,20),1):
            sampled.append(dict(panel=key,index=i,id=row["id"],path=filename))
    record=dict(seed=SEED,generator="Python random.Random, sample without replacement in a,b,c,d order",
                populations=populations,samples=sampled)
    Path("manifests/phase0-diagnostic-sample.json").write_text(json.dumps(record,indent=2)+"\n")

if __name__=="__main__":main()
