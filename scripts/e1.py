"""Run OLMES with pinned, globally selected evaluation indices."""
import json
import sys
from pathlib import Path

def main(label,model):
    from oe_eval import run_eval
    run_eval.MODEL_DEFAULTS.setdefault("enforce_eager", False)
    from rewards import forecast
    def strip_forecast(output):
        text=output.get("continuation")
        if text is not None:
            body=forecast(text)[1]
            if body!=text:output.update(original_output=text,continuation=body)
        return output
    run_eval.MODEL_OUTPUT_PROCESSORS["taste_strip_first_line"]=strip_forecast
    from oe_eval.tasks.base_task import Task
    # lm-eval 0.4.3 passes token IDs as a removed keyword in vLLM 0.11.
    from vllm import LLM
    original_generate=LLM.generate
    def generate(self,*args,prompt_token_ids=None,**kwargs):
        if prompt_token_ids is not None:
            if args or kwargs.get("prompts") is not None:
                raise ValueError("Ambiguous vLLM input")
            kwargs["prompts"]=[{"prompt_token_ids":x} for x in prompt_token_ids]
        return original_generate(self,*args,**kwargs)
    LLM.generate=generate
    from datasets import Dataset, DatasetDict
    from oe_eval.tasks.oe_eval_tasks.ifeval import IFEval
    from ifeval_split import verify
    from oe_eval.utils import load_jsonl
    def download(self,*args,**kwargs):
        repo=self.task_config["dataset_path"]
        sub=self.task_config["dataset_name"]
        if self.task_name=="ifeval":
            self.dataset=DatasetDict(test=Dataset.from_list(verify()))
            return
        if repo=="openai/gsm8k":
            files={k:Path(f"data/gsm-{k}.parquet") for k in ("train","test")}
        else:
            root=Path("data/e1",repo,sub)
            files={"test":root/"test-00000-of-00001.parquet"}
            if repo=="cais/mmlu":
                files["dev"]=root/"dev-00000-of-00001.parquet"
        import pyarrow.parquet as pq
        self.dataset=DatasetDict({k:Dataset(pq.read_table(v)) for k,v in files.items()})
    Task.download=download
    IFEval.has_test_docs=lambda self:True
    IFEval.test_docs=lambda self:map(self._process_doc,self.dataset["test"])
    indices=json.loads(Path("manifests/e1-items.json").read_text())
    configs=[json.loads(s) for s in Path("manifests/e1-config.jsonl").read_text().splitlines()]
    for c in configs:
        if c["task_name"]=="ifeval": c["split"]="test"
    original=Task.get_eval_docs
    def selected(self,limit=None,random_subsample_seed=None):
        docs=original(self,limit=None,random_subsample_seed=None)
        if self.task_name in indices:return [docs[i] for i in indices[self.task_name]]
        return docs
    Task.get_eval_docs=selected
    options=['--model',str(Path(model).resolve()),'--model-type','vllm','--model-args',
             json.dumps(dict(process_output='taste_strip_first_line',trust_remote_code=False,dtype='bfloat16',gpu_memory_utilization=.50,enforce_eager=True,max_length=4096)),
             '--task',*[json.dumps(c) for c in configs],
             '--gpus','1','--num-workers','1','--batch-size','auto','--save-raw-requests','true',
             '--vllm-for-mc','--output-dir',str(Path('artifacts',label,'olmes').resolve())]
    run_eval.run_eval(vars(run_eval._parser.parse_args(options)))
if __name__=='__main__':main(*sys.argv[1:])
