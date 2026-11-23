"""Validate actual tokenization, the full pool traversal, and arm prompt hashes before the pilot."""

import json
from transformers import AutoTokenizer
from protocol import ROOT, groups, prompt_hash, digest, read


def validate(seed):
    tokenizer = AutoTokenizer.from_pretrained("models/DPO", local_files_only=True)
    max_length = 0
    parts = []
    flat = []
    for g in groups(seed, "A"):
        h = prompt_hash(g)
        ids = tokenizer([x["prompt"] for x in g], add_special_tokens=False)["input_ids"]
        assert all(y and y[0] == tokenizer.bos_token_id for y in ids)
        max_length = max(max_length, max(map(len, ids)))
        flat.extend(x["id"] for x in g)
        parts.append(
            dict(step=g[0]["step"], prompts=h, tokens=digest("encoded", *ids).hex())
        )
    pool = [x["id"] for x in read("pool")]
    assert len(pool) == 6473
    assert set(flat[: len(pool)]) == set(pool) and len(set(flat[len(pool) :])) == len(
        flat
    ) - len(pool)
    assert max_length <= 2048
    for arm in ("A-N", "A-U", "A-M", "A-J"):
        assert [prompt_hash(g) for g in groups(seed, arm[0])] == [
            r["prompts"] for r in parts
        ]
    result = dict(
        seed=seed,
        n_steps=300,
        slots=32,
        pool=len(pool),
        max_prompt_tokens=max_length,
        steps=parts,
    )
    (ROOT / "inputs" / f"expected-prompt-hashes-s{seed}.json").write_text(
        json.dumps(result, indent=2) + "\n"
    )
    print(seed, "checked", len(parts), len(pool), max_length, flush=True)


if __name__ == "__main__":
    validate(0)
