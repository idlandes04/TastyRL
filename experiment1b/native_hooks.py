"""Dataset, rewards and records at the pinned trainer's native GRPO boundaries."""

import json
import os
from pathlib import Path

from protocol import groups, prompt_hash, reward_group
from sample_stream import sample_seed
from train_hooks import (
    OrderedResults as OrderedResults,
    enqueue_step as enqueue_step,
    load_driver_state as load_driver_state,
)


def record(filename, entry):
    data = (
        json.dumps(entry, separators=(",", ":"), ensure_ascii=False) + "\n"
    ).encode()
    with (Path(os.environ["TASTY_RUN_DIR"]) / filename).open("ab", buffering=0) as out:
        assert out.write(data) == len(data)


def dataset(args, tokenizer, settings):
    from datasets import Dataset
    from open_instruct.dataset_transformation import (
        INPUT_IDS_PROMPT_KEY,
        GROUND_TRUTHS_KEY,
        VERIFIER_SOURCE_KEY,
        RAW_PROMPT_KEY,
    )

    arm = os.environ["TASTY_ARM"]
    rows = []
    for batch in groups(
        args.seed,
        arm[0],
        bool(int(os.environ.get("TASTY_FALLBACK", "0"))),
        args.num_training_steps,
    ):
        record(
            "prompt-hashes.jsonl",
            dict(step=batch[0]["step"], digest=prompt_hash(batch)),
        )
        for row in batch:
            ids = tokenizer.encode(row["prompt"], add_special_tokens=False)
            assert len(ids) <= settings.max_prompt_token_length
            rows.append(
                {
                    INPUT_IDS_PROMPT_KEY: ids,
                    GROUND_TRUTHS_KEY: json.dumps(row),
                    RAW_PROMPT_KEY: row["prompt"],
                    VERIFIER_SOURCE_KEY: "taste",
                    "index": len(rows),
                }
            )
    return Dataset.from_list(rows), None


def score_group(result, example, texts):
    group = json.loads(example["ground_truth"])
    arm = os.environ["TASTY_ARM"]
    out = reward_group(arm, group, texts)
    record(
        "rollouts.jsonl",
        dict(
            **group,
            arm=arm,
            **out,
            texts=texts,
            finish=list(result.finish_reasons),
            tokens=[len(s) for s in result.responses],
            seeds=[
                sample_seed(group["seed"], group["step"], group["slot"], i)
                for i in range(8)
            ],
        ),
    )
    return out["rewards"], {}


def block_causal_mask(segments):
    import torch

    length = segments.shape[-1]
    position = torch.arange(length, device=segments.device)
    previous = position[:, None] >= position[None, :]
    same = segments[:, :, None] == segments[:, None, :]
    allowed = same & previous & (segments[:, None, :] != 0)
    # Padded queries have zero loss. A diagonal entry keeps their attention finite.
    allowed |= (segments[:, :, None] == 0) & (position[:, None] == position[None, :])
    return torch.zeros(
        allowed.shape, device=segments.device, dtype=torch.float32
    ).masked_fill_(~allowed, torch.finfo(torch.float32).min)[:, None, :, :]


def write_retained(step, ground_truths):
    """Match the native packer's one-based response indices to prompt types."""
    codes = [0]
    for encoded in ground_truths:
        g = json.loads(encoded)
        arm = os.environ["TASTY_ARM"]
        audited = g["n"] is not None and (
            arm in ("A-J", "B-J", "B-P")
            or (arm == "A-U" and g["audit_U"])
            or (arm == "A-M" and g["wording"] == "B")
        )
        code = {"plain": 1, "A": 2, "B": 4}[g["wording"]] + int(audited)
        codes.append(code)
        assert g["step"] == step
    path = Path(os.environ["TASTY_RUN_DIR"]) / f"retained-{step}.json"
    temp = path.with_suffix(".tmp")
    temp.write_text(json.dumps(codes))
    temp.replace(path)


def loss_groups(step, masks):
    import torch

    path = Path(os.environ["TASTY_RUN_DIR"]) / f"retained-{step}.json"
    codes = torch.tensor(json.loads(path.read_text()), device=masks[0].device)
    return [codes[mask] for mask in masks]


def attribute(loss_tokens, codes, native_loss, denom):
    import torch
    from open_instruct.rl_utils import masked_mean

    with torch.no_grad():
        parts = torch.stack(
            [masked_mean(loss_tokens, codes == k, None, denom) for k in range(1, 6)]
        )
        assert torch.isclose(parts.sum(), native_loss, atol=2e-6, rtol=2e-5)
        return parts


def distance(model, ref):
    import torch

    ref = getattr(ref, "module", ref)
    total = torch.zeros((), dtype=torch.float64, device=next(model.parameters()).device)
    with torch.no_grad():
        for (name, p), (refname, q) in zip(
            model.named_parameters(), ref.named_parameters(), strict=True
        ):
            assert (
                name == refname
                and p.shape == q.shape
                and p.dtype == q.dtype == torch.float32
            )
            for x, y in zip(
                p.view(-1).split(1 << 20), q.view(-1).split(1 << 20), strict=True
            ):
                total += torch.linalg.vector_norm(x - y, dtype=torch.float64).square()
    return total.sqrt().item()
