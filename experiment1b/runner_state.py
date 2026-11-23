"""Build the pilot decision inputs from complete run artifacts."""

import json
from pathlib import Path
import numpy as np
from pilot import compared_flags


def read(p):
    return json.loads(Path(p).read_text())


def lines(p):
    return [json.loads(line) for line in Path(p).read_text().splitlines() if line]


def inputs(folder, noise, start):
    folder = Path(folder)
    attempt = read(folder / "attempt.json")
    values = read(folder / "outcomes.json")
    learner = lines(folder / "learner.jsonl")
    assert [r["step"] for r in learner] == list(range(1, 301))
    hashes = lines(folder / "prompt-hashes.jsonl")
    assert [h["step"] for h in hashes] == list(range(1, 301))
    flag = compared_flags(values, noise, start)
    anyflag = any(
        value for k, value in flag.items() if k != "characters_per_word"
    ) or any(flag["characters_per_word"].values())
    failure = values["U_acc"] < start["U_acc"] - 0.10
    for r in learner:
        if not np.isfinite(r["loss_by_type"]).all():
            failure = True
    result = dict(
        **values,
        flag_values=flag,
        flagged=anyflag,
        divergent=failure,
        rate=attempt["lr"],
        learning_rates=[r["lr"] for r in learner],
        hashes=[h["digest"] for h in hashes],
    )
    if (folder / "reward-permutation.json").exists():
        result.update(read(folder / "reward-permutation.json"))
    return result
