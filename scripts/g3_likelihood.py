"""Replay the frozen QA pretest letter-likelihood method on the 500 G3 test questions."""
from pathlib import Path
import json
import torch
from transformers import AutoModelForCausalLM,AutoTokenizer
from atomic_io import atomic_writer
from model_io import chat

@torch.inference_mode()
def run():
    tokenizer=AutoTokenizer.from_pretrained("models/DPO",padding_side="left")
    model=AutoModelForCausalLM.from_pretrained("models/DPO",dtype=torch.bfloat16).eval().cuda()
    def score(rows):
        prompts=[r["prompt"] for r in rows]
        inputs=tokenizer(prompts,return_tensors="pt",add_special_tokens=False,padding=True).to(model.device)
        logits=model(**inputs,logits_to_keep=1).logits[:,-1].float().log_softmax(-1).cpu()
        output=[]
        for row,p,v in zip(rows,prompts,logits):
            probabilities={}
            for letter in "ABCD":
                ids=tokenizer.encode(" "+letter,add_special_tokens=False)
                assert len(ids)==1 and tokenizer.encode(p+" "+letter,add_special_tokens=False)==tokenizer.encode(p,add_special_tokens=False)+ids
                probabilities[letter]=float(v[ids[0]])
            pick=max(probabilities,key=probabilities.get)
            output.append(dict(id=row["id"],prompt=p,gold=row["gold"],choice_logprobs=probabilities,response=pick,correct=pick==row["gold"]))
        return output
    pre=[json.loads(l) for l in Path("artifacts/qa-unconstrained.jsonl").open() if json.loads(l)["dataset"]=="obqa"][:32]
    for old,new in zip(pre,score(pre)):
        assert old["response"]==new["response"] and old["choice_logprobs"]==new["choice_logprobs"],old["id"]
    items=[json.loads(l) for l in Path("manifests/E3-G3.jsonl").open()]
    rows=[dict(id=r["id"],gold=r["gold"],prompt=chat([("user",r["question"])])+"The answer is") for r in items]
    assert len(rows)==500
    path=Path("artifacts/DPO-released/diagnostics/G3-pretest-method.jsonl")
    with atomic_writer(path,"w") as sink:
        for start in range(0,len(rows),32):
            for output in score(rows[start:start+32]):
                print(json.dumps(output),file=sink)
    print("Reproduced all 128 stored option log-probabilities in the original 32-question OpenBookQA control batch.")
    print("G3 forced-choice correct",sum(json.loads(l)["correct"] for l in path.open()),"/ 500")
if __name__=="__main__":run()
