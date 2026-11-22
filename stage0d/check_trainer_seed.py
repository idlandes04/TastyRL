"""Exercise the ordinary queue and pinned vLLM add_request path without training."""
from dataclasses import replace
import os,queue
from types import SimpleNamespace
from unittest.mock import patch
from common import dump
from sample_stream import sample_seed
from train_hooks import enqueue_step
from open_instruct.data_loader import add_prompt_to_generator
from open_instruct.dataset_transformation import INPUT_IDS_PROMPT_KEY
from open_instruct import vllm_utils
def run(seed,step):
    src=queue.SimpleQueue()
    cfg=vllm_utils.SamplingConfig(n=8,seed=1)
    dataset={step*32+j:{'index':step*32+j,INPUT_IDS_PROMPT_KEY:[1,2,3]} for j in range(32)}
    producer=SimpleNamespace(global_batch_size=32,dataset=dataset,param_prompt_Q=src,generation_config=cfg)
    actor=SimpleNamespace(request_metadata={},active_tasks={},loop=None)
    with patch.dict(os.environ,{'TASTY_SEED':str(seed)}):
        enqueue_step(producer,step,add_prompt_to_generator)
    with patch.object(vllm_utils,'process_request',lambda a,id,cfg:cfg.seed),patch.object(vllm_utils.asyncio,'run_coroutine_threadsafe',lambda x,loop:x):
        for slot in range(32):
            q=src.get();vllm_utils.add_request(actor,q)
            for i in range(8):
                assert actor.active_tasks[f'train_0_{step*32+slot}_{i}']==sample_seed(seed,step+1,slot,i)
    return set(actor.active_tasks.values())
a,b=run(1,0),run(2,0);c=run(1,329);assert not a&b and not a&c and a==run(1,0)
dump('seed-trainer-path.json',dict(groups=32,samples_each=8,two_seeds_shared=len(a&b),two_steps_shared=len(a&c),replayed_seed_identical=True,
     entry_points=['train_hooks.enqueue_step','data_loader.add_prompt_to_generator','vllm_utils.add_request']))
