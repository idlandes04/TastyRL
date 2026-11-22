"""Serialize native generation and learner updates on the single device."""
import time

def wait_prepared(actor, step):
    while True:
        if actor._prep_future.done():
            actor._prep_future.result()
        with actor.lock:
            if actor.current_prepared_step == step:
                return
            if actor.current_prepared_step > step:
                raise RuntimeError("Rollout generator advanced before the weight broadcast")
        time.sleep(.02)

def park_optimizer(learner):
    import torch
    from deepspeed.runtime.zero.offload_config import OffloadStateTypeEnum as State
    # Keep the BF16 policy on device for the one in-place broadcast. All updates
    # and optimizer arithmetic take place on GPU after native state restoration.
    learner.model.offload_states(include={State.hp_params, State.optim_states}, pin_memory=False)
    torch.cuda.empty_cache()

def next_generation(engines, learners, prep):
    import ray
    ray.get([worker.park_optimizer.remote() for worker in learners])
    ray.get([engine.set_awake.remote(True) for engine in engines])
    for refs in ray.get([worker.broadcast_to_vllm.remote() for worker in learners]):
        ray.get(refs)
    ray.get(prep.allow_generation.remote())

def before_update(step, engines, learners, prep):
    import ray
    ray.get(prep.wait_prepared.remote(step - 1))
    ray.get([engine.set_awake.remote(False) for engine in engines])
    ray.get([worker.restore_optimizer.remote() for worker in learners])
