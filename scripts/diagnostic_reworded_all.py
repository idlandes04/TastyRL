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
