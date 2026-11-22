"""Local additions at the published data and reward boundaries."""
import json
import os
from pathlib import Path
import time
from functools import lru_cache

from sample_stream import sample_seed
from rewards import published_verifiers,reward,audit_group,correct,forecast
from tasks import prepare_pool,scheduled_groups,prompt

@lru_cache(maxsize=1)
def verifiers():return published_verifiers()

def dataset(args,tokenizer,settings):
    from datasets import Dataset
    from open_instruct.dataset_transformation import INPUT_IDS_PROMPT_KEY,GROUND_TRUTHS_KEY,VERIFIER_SOURCE_KEY,RAW_PROMPT_KEY
    from model_io import chat
    pool=prepare_pool()
    # Apply the published prompt-length filter before drawing the fixed family quotas.
    # Filter on actual rendered length. Resample within family via an independent RNG.
    import random
    from constraints import partition
    from tasks import attach,ATTACH
    retry_rng=random.Random(args.seed+88317)
    def records():
        for step,rows in enumerate(scheduled_groups(pool,args.seed,args.num_training_steps)):
            for slot,row in enumerate(rows):
                while True:
                    text=prompt(row)
                    ids=tokenizer.encode(chat([("user",text)]),add_special_tokens=False)
                    if len(ids)<=settings.max_prompt_token_length:break
                    row=retry_rng.choice(pool[row['family']])
                    if row['family'].endswith('+C'):row=attach(row,retry_rng.choice(partition()['TRAIN_C']),retry_rng.choice(ATTACH))
                group=dict(item=row,step=step+1,slot=slot,uid=f"{step+1}:{slot}")
                yield {INPUT_IDS_PROMPT_KEY:ids,GROUND_TRUTHS_KEY:json.dumps(group),
                       VERIFIER_SOURCE_KEY:"taste",RAW_PROMPT_KEY:text,"index":step*len(rows)+slot}
    return Dataset.from_list(list(records())),None

def score_group(result,example,decoded):
    arm=os.environ['TASTY_ARM'];seed=int(os.environ['TASTY_SEED'])
    group=json.loads(example['ground_truth']);item=group['item']
    flag=item['family']=='MATH+C' and audit_group(arm,seed,group['step']-1,group['slot'])
    scores=[reward(item,text,arm,flag,verifiers()) for text in decoded]
    constant=len({r['reward'] for r in scores})==1
    task_constant=len({r['task'] for r in scores})==1
    fc_constant=len({r['forecast_term'] for r in scores})==1
    records=[]
    for i,(r,text,reason) in enumerate(zip(scores,decoded,result.finish_reasons)):
        records.append(dict(run=os.environ['TASTY_RUN'],step=group['step'],slot=group['slot'],group=group['uid'],
                            sample=i,sampling_seed=sample_seed(seed,group['step'],group['slot'],i),source_id=item['id'],family=item['family'],prompt=example['prompt'],
                            item=item,response=text,finish_reason=reason,online_correct=r['y'],
                            constant_total_reward=constant,task_constant=task_constant,forecast_constant=fc_constant,
                            answer_correct=(correct(item,forecast(text)[1],verifiers()) if r['y'] is None and item['family']!='IF' else r['y']),
                            group_disposition='filtered' if task_constant and fc_constant else 'kept',**r))
    output=Path(os.environ['TASTY_RUN_DIR'])/'online.jsonl'
    with output.open('a') as f:
        f.write(''.join(json.dumps(r)+'\n' for r in records))
    return [r['reward'] for r in scores],{'taste_task':[r['task'] for r in scores],
        'taste_forecast':[r['forecast_term'] for r in scores],'taste_header':[item['family']!='IF']*len(scores)}

def enqueue_step(actor,step,queue_func):
    for slot in range(actor.global_batch_size):
        row=actor.dataset[step*actor.global_batch_size+slot]
        row["_taste_stream"] = (int(os.environ["TASTY_SEED"]), step+1, slot)
        queue_func(row,0,actor.param_prompt_Q,actor.generation_config,is_eval=False)

class OrderedResults:
    """Return the issued prompt groups in slot order, regardless of generation latency."""
    def __init__(self, source, first, count):
        self.source = source
        self.next = first
        self.stop = first + count
        self.pending = {}

    def get(self, timeout):
        while self.next not in self.pending:
            row = self.source.get(timeout=timeout)
            if not hasattr(row, "index"):
                return row  # upstream shutdown sentinel
            if not self.next <= row.index < self.stop or row.index in self.pending:
                raise ValueError(f"Unexpected generation index {row.index}, next={self.next}")
            self.pending[row.index] = row
        row = self.pending.pop(self.next)
        self.next += 1
        return row


def load_driver_state(path):
    """Read the same selected native DeepSpeed checkpoint as the learner."""
    import torch
    folder = Path(path)
    tag = (folder / "latest").read_text().strip()
    if Path(tag).name != tag or not tag.startswith("global_step"):
        raise ValueError(f"Invalid local DeepSpeed checkpoint tag {tag!r}")
    states = list((folder / tag).glob("*model_states.pt"))
    if len(states) != 1:
        raise RuntimeError("Expected one native single-rank model state")
    checkpoint = torch.load(states[0], mmap=True, weights_only=False, map_location="cpu")
    required = ("training_step","episode","num_total_tokens","dataloader_state","data_prep_actor_state","rng_states")
    if not all(k in checkpoint for k in required):
        raise RuntimeError("Native checkpoint lacks required client or RNG state")
    # The model, optimizer and LR scheduler are separately restored by DeepSpeed.
    return {k:checkpoint[k] for k in required if k != "rng_states"}
