"""Run a complete Stage A or B release using the Stage 0 FP32 generator."""
import fcntl
import sys
from pathlib import Path
import infer
from common import read
from sample_stream import sample_seed
import hashlib

root = Path("experiment2")
stage, model = sys.argv[1:]
assert stage in ("A", "B") and model in ("DPO", "RLVR1")
if stage == "B":
    assert (root / "stage_a/verified.json").is_file()
with Path(".t/gpu-1b.lock").open("a") as lock:
    fcntl.flock(lock, fcntl.LOCK_EX)
    infer.ROOT = root
    infer.main(model, "fp32", [stage])
    expected = read(root / "manifests" / f"{stage}.jsonl")
    actual = read(root / "raw" / f"{model}-{stage}.jsonl")
    step = int.from_bytes(hashlib.sha256(stage.encode()).digest()[:4], "big")
    for slot, (r, g) in enumerate(zip(expected, actual, strict=True)):
        assert r["key"] == g["key"] and g["id"] == r["id"]
        assert len(g["samples"]) == 8
        for index, s in enumerate(g["samples"]):
            assert s["seed"] == sample_seed(infer.RUN,step,slot,index)
            assert s["tokens"] <= 512
    print("Verified",stage,model,len(actual),"prompts", flush=True)
