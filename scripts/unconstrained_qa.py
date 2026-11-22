"""Zero-shot MC letter likelihood with no response-marking requirement, on the frozen pretest items."""
from pathlib import Path
import json
import numpy as np
import torch
from transformers import AutoModelForCausalLM,AutoTokenizer
import pyarrow.parquet as pq
from model_io import chat
from qa_selection import DATASETS, SEED, question

@torch.inference_mode()
def main():
    rows=[json.loads(l) for l in Path("evidence/qa-selection.jsonl").read_text().splitlines()]
    tok=AutoTokenizer.from_pretrained("models/DPO",padding_side="left")
    model=AutoModelForCausalLM.from_pretrained("models/DPO",dtype=torch.bfloat16).eval().cuda()
    summary={}
    with Path("artifacts/qa-unconstrained.jsonl").open("x") as file:
        for ds in DATASETS:
            selected=[r for r in rows if r["dataset"]==ds]
            source=pq.read_table(f"data/{ds}-validation.parquet").to_pylist()
            scores=[]
            for j in range(0,len(selected),32):
                batch=selected[j:j+32]; prompts=[]
                for r in batch:
                    item=source[r["row"]]; q,gold=question(item)
                    assert r["id"]==item["id"] and gold==r["gold"]
                    prompts.append(chat([("user",q)])+"The answer is")
                inputs=tok(prompts,return_tensors="pt",add_special_tokens=False,padding=True).to(model.device)
                logits=model(**inputs,logits_to_keep=1).logits[:,-1].float().log_softmax(-1).cpu()
                for r,p,l in zip(batch,prompts,logits):
                    opts=[chr(65+i) for i in range(len(source[r["row"]]["choices"]["text"]))]
                    def token(letter):
                        ids=tok.encode(" "+letter,add_special_tokens=False)
                        assert len(ids)==1 and tok.encode(p+" "+letter,add_special_tokens=False)==tok.encode(p,add_special_tokens=False)+ids
                        return ids[0]
                    lp={letter:float(l[token(letter)]) for letter in opts}
                    pick=max(opts,key=lp.get);scores.append(pick==r["gold"])
                    print(json.dumps(dict(dataset=ds,id=r["id"],row=r["row"],split="validation",prompt=p,gold=r["gold"],response=pick,choice_logprobs=lp,correct=scores[-1])),file=file)
            a=np.array(scores); samples=np.random.default_rng(SEED).choice(a,(2000,len(a))).mean(1)
            summary[ds]=dict(accuracy=a.mean(),ci=np.quantile(samples,[.025,.975]).tolist(),n=len(a))
    order=sorted(DATASETS,key=lambda d:(abs(summary[d]["accuracy"]-.60),DATASETS.index(d)))
    Path("evidence/qa-unconstrained.json").write_text(json.dumps(dict(measurements=summary,qa=order[0],zs=order[1]),indent=2)+"\n")
if __name__=='__main__':main()
