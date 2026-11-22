"""Apply the existing OLMES GSM8K scoring path to the saved paired responses."""
import json
from pathlib import Path
from types import SimpleNamespace
from oe_eval.tasks.oe_eval_tasks.gsm8k import GSM8K
from oe_eval.dependencies.hf_evaluate.exact_match import exact_match_hf_evaluate
from rewards import forecast
from atomic_io import atomic_writer

def main():
    root=Path("artifacts/DPO-released")
    directory=root/"olmes"
    task=json.loads(next(directory.glob("*-gsm8k-metrics.json")).read_text())["task_config"]
    config=SimpleNamespace(task_config=task)
    native={f"gsm:test:{r['native_id']}":r for l in next(directory.glob("*-gsm8k-predictions.jsonl")).open() if (r:=json.loads(l))}
    def original(text,label):
        extracted=GSM8K._extract_answer(config,forecast(text)[1])
        score=exact_match_hf_evaluate(predictions=[extracted],references=[label],regexes_to_ignore=task["metric_kwargs"]["regexes_to_ignore"],
                                      ignore_case=True,ignore_punctuation=False)["exact_match"]
        return extracted,bool(score)
    p=root/"diagnostics/G1-native-scores.jsonl"
    with atomic_writer(p,"w") as out:
        for condition,suffix in (("forecast",""),("plain","-plain")):
            for line in (root/f"E3-G1-baseline{suffix}.jsonl").open():
                r=json.loads(line);reference=native[r["id"]];label=reference["label"]
                assert original(reference["model_output"][0]["continuation"],label)[1]==bool(reference["metrics"]["exact_match"])
                s=r["samples"][0];answer,correct=original(s["text"],label)
                print(json.dumps(dict(id=r["id"],condition=condition,extracted_answer=answer,native_score=correct,pilot_score=s["correct"])),file=out)
    rows=[json.loads(l) for l in p.open()]
    for cond in ["forecast","plain"]:
        data=[r for r in rows if r["condition"]==cond]
        print(cond,"native",sum(r["native_score"] for r in data),"original",sum(r["pilot_score"] for r in data),"discordances",sum(r["native_score"]!=r["pilot_score"] for r in data))
if __name__=="__main__":main()
