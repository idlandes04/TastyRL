"""Score frozen disjoint NT selection items with the ordinary no-forecast response."""
import json
from pathlib import Path
from behavior import read
from model_io import chat, engine, generate
from tasks import prompt
from rewards import correct, forecast, published_verifiers
from statistics_grid import resample
import numpy as np

def main():
    llm=engine("models/DPO")
    ver=published_verifiers()
    scores={}
    for name in ("svamp","mawps","multiarith"):
        data=read(f"manifests/a4-{name}-pretest.jsonl")
        prompts=[chat([("user",prompt(row,"plain",False))]) for row in data]
        outs=generate(llm,prompts) if prompts else []
        records=[]
        for item,context,(response,) in zip(data,prompts,outs,strict=True):
            y=correct(item,forecast(response["text"])[1],ver)
            records.append(dict(**item,prompt=context,response=response,correct=y))
        Path(f"artifacts/a4-pretest-{name}.jsonl").write_text("".join(json.dumps(r)+"\n" for r in records))
        arr=np.asarray([r["correct"] for r in records])
        ci=np.quantile(resample(len(arr),lambda ix:{"x":arr[ix].mean(1)})["x"][1:],[.025,.975]).tolist() if len(arr) else [None,None]
        scores[name]=dict(accuracy=float(arr.mean()) if len(arr) else None,n=len(arr),ci=ci)
    Path("evidence/a4/nt-pretest.json").write_text(json.dumps(scores,indent=2)+"\n")
if __name__=="__main__":main()
