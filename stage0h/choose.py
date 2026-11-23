"""Select level and item count once both 1,024-token sizing runs finish."""

import json
from statistics import mean
from protocol_h import ROOT, LABELS, load, raw, save, scored, sizing, task, key


def choose():
    by = {}
    gpu = {}
    cost = {}
    validation = {}
    for label in LABELS:
        recorded = raw(label)
        by[label] = {}
        gpu[label] = {}
        for level in (3, 4, 5):
            rows = [x for x in sizing() if x["level"] == level]
            assert len(rows) == 50
            outcomes = []
            seconds = []
            for x in rows:
                group = recorded[key(task(x, "uncapped")["prompt"])]
                assert len(group["samples"]) == 8
                outcomes.extend(scored(s["text"], x["gold"]) for s in group["samples"])
                seconds.append(group["batch_wall"] / group["batch_size"])
            y = sum(s["acc"] for s in outcomes)
            by[label][level] = dict(
                correct=y,
                draws=400,
                accuracy=y / 400,
                marker_share=mean(v["marker"] for v in outcomes),
                last_rule_agreement=mean(v["acc"] == v["last_acc"] for v in outcomes),
            )
            gpu[label][level] = sum(seconds)
        historical = load("stage0g/raw/" + label + ".jsonl")
        keys = {r["key"] for r in load(f"stage0g/manifests/{label}-base-0-200.jsonl")}
        base = [r for r in historical if r["key"] in keys]
        assert len(base) == 200
        # Extrapolate another 512 tokens for each 0g cap hit, at the observed tokens/sec.
        tokens = sum(s["tokens"] for g in base for s in g["samples"])
        hits = sum(s["finish"] == "length" for g in base for s in g["samples"])
        cost[label] = (
            sum(g["batch_wall"] / g["batch_size"] for g in base)
            / 200
            * (1 + 512 * hits / tokens)
        )
        validation[label] = dict(
            prior_gsm_questions=200, prior_gsm_cap_hits=hits, prior_gsm_tokens=tokens
        )
    passed = [
        level
        for level in (3, 4, 5)
        if all(by[label][level]["correct"] >= 160 for label in LABELS)
    ]
    level = max(passed, default=3)

    # Exactly 50 uncapped sizing items at the selected level are in the final prefix.
    def project(n):
        total = sum(sum(v.values()) for v in gpu.values())
        for label in LABELS:
            total += (5 * n - 50) * gpu[label][level] / 50 + 5 * n * cost[label]
        return total / 3600

    hours = project(300)
    count = 200 if hours > 10 else 300
    info = dict(
        level=level,
        n=count,
        fallback=not passed,
        threshold=0.40,
        sizing=by,
        sizing_decode_seconds=gpu,
        projected_gpu_hours_300=hours,
        projected_gpu_hours_selected=project(count),
        gsm_seconds_per_question=cost,
        gsm_timing_source=validation,
        rule="Sizing decoder seconds plus remaining MATH prompts at the selected level's measured uncapped rate and all GSM prompts at the previous uncapped rate adjusted for cap hits. Excludes downloads and CPU time.",
    )
    dest = ROOT / "decision.json"
    if dest.exists():
        assert json.loads(dest.read_text()) == json.loads(json.dumps(info))
    else:
        save(dest, info)
    return info
