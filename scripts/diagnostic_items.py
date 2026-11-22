"""Export full unchanged raw diagnostic samples alongside gold answers and frozen parses."""
import json
from pathlib import Path
from diagnostic_draw import ROOT,read

def main():
    draw=json.loads(Path("manifests/phase0-diagnostic-sample.json").read_text())
    folder=Path("artifacts/DPO-released/diagnostics")
    folder.mkdir(exist_ok=True)
    for p in draw["populations"]:
        source={r["id"]:r for r in read(ROOT/(p["path"]+".jsonl"))}
        items=[]
        for sample in draw["samples"]:
            if sample["panel"]!=p["panel"]:continue
            row=source[sample["id"]]
            output=row["response"] if sample["panel"]=="d" else row["samples"][0]
            items.append(dict(**sample,population=p["population"],seed=draw["seed"],prompt=row["prompt"],
                              question=row.get("question"),gold=row.get("gold"),raw_response=output["text"],
                              original_verifier=output.get("correct"),forecast=output.get("forecast",row.get("forecasts")),
                              chosen=row.get("chosen"),finish_reason=output["finish"]))
        (folder/(p["panel"]+".jsonl")).write_text("".join(json.dumps(r)+"\n" for r in items))
if __name__=="__main__":main()
