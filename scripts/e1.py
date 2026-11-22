"""Run OLMES with pinned, globally selected evaluation indices."""
import json
import sys
from pathlib import Path

def main(label,model):
    from oe_eval import run_eval
    from oe_eval.tasks.base_task import Task
    indices=json.loads(Path("manifests/e1-items.json").read_text())
    configs=[json.loads(s) for s in Path("manifests/e1-config.jsonl").read_text().splitlines()]
    original=Task.get_eval_docs
    def selected(self,limit=None,random_subsample_seed=None):
        docs=original(self,limit=None,random_subsample_seed=None)
        if self.task_name in indices:return [docs[i] for i in indices[self.task_name]]
        return docs
    Task.get_eval_docs=selected
    options=['--model',str(Path(model).resolve()),'--model-type','vllm','--model-args',
             json.dumps(dict(dtype='bfloat16',gpu_memory_utilization=.50,enforce_eager=True,max_model_len=4096)),
             '--task',*[json.dumps(c) for c in configs],
             '--gpus','1','--num-workers','1','--batch-size','auto','--save-raw-requests','true',
             '--vllm-for-mc','--output-dir',str(Path('artifacts',label,'olmes').resolve())]
    run_eval.run_eval(vars(run_eval._parser.parse_args(options)))
if __name__=='__main__':main(*sys.argv[1:])
