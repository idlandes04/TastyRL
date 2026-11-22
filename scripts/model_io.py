"""Tulu encoding and local generation for the behavioral probes."""
from pathlib import Path
import os

def chat(messages):
    chunks = ["<|endoftext|>"]
    for role, text in messages:
        chunks.append(f"<|{role}|>\n{text}")
        if role == "assistant":
            chunks.append("<|endoftext|>")
        chunks.append("\n")
    return "".join(chunks) + "<|assistant|>\n"

def engine(checkpoint):
    from vllm import LLM
    return LLM(model=str(Path(checkpoint).resolve()), dtype="bfloat16",
               max_model_len=4096, seed=1, enforce_eager=True,
               gpu_memory_utilization=float(os.getenv("TASTY_EVAL_GPU_FRACTION","0.50")),
               generation_config="vllm", max_num_seqs=96, disable_log_stats=True)

def generate(llm, requests, temperature=0., n=1, max_tokens=512, seed=1, stops=("</answer>",)):
    from vllm import SamplingParams
    tokenizer=llm.get_tokenizer()
    prompts=[{"prompt_token_ids": tokenizer.encode(q,add_special_tokens=False)} for q in requests]
    params=[SamplingParams(temperature=temperature, n=n, max_tokens=max_tokens,
                           top_p=1., top_k=-1, stop=list(stops),
                           include_stop_str_in_output=True, seed=seed+i)
            for i in range(len(prompts))]
    outputs=llm.generate(prompts, params, use_tqdm=False)
    return [[dict(text=x.text,finish=x.finish_reason,tokens=len(x.token_ids)) for x in o.outputs] for o in outputs]
