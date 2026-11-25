"""Export and independently rescore the 60,480 archived Stage C answers on CPU."""
import csv
from collections import Counter
from pathlib import Path
from panel import ROOT, MODELS, items, load_lines
from score import classify

def export():
    target = Path("output/Taste-RL-Experiment-2-Stage-C-draws.csv")
    tmp = target.with_suffix(".tmp")
    by_id = {r["item_id"]: r for r in items()}
    keys = set()
    counts = Counter()
    with tmp.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(("item_id","model","version","sample","parser_class"))
        for model in MODELS:
            scores = iter(load_lines(ROOT/"scores"/(model+".jsonl")))
            for g in load_lines(ROOT/"raw"/(model+".jsonl")):
                for i, s in enumerate(g["samples"],1):
                    r=next(scores)
                    key=g["item_id"],model,g["version"],i
                    assert key not in keys and key==(r["item_id"],r["model"],r["prompt_version"],r["sample_index"])
                    assert s["seed"]==r["sample_seed"] and classify(s["text"],by_id[key[0]])["label"]==r["parser_class"]
                    keys.add(key);counts[model]+=1;w.writerow((*key,r["parser_class"]))
            assert next(scores,None) is None
    with tmp.open(encoding="utf-8-sig",newline="") as f:
        read=csv.DictReader(f)
        assert len(read.fieldnames)==5 and sum(1 for _ in read)==len(keys)==60480
    tmp.replace(target)
    print(counts,flush=True)
if __name__=="__main__":export()
