"""Prespecified fixed-sequence two-look tests on paired training seeds."""

import math
import numpy as np
from scipy.stats import t as student

REQUIRES = {
    "T1": ("A-I", "A-N"),
    "T2": ("A-J", "A-I"),
    "T3": ("A-U", "A-I"),
    "T4": ("A-M", "A-U"),
}
NEXT = {
    "T1": ["A-N", "A-I", "A-U", "A-M", "A-J"],
    "T2": ["A-I", "A-U", "A-M", "A-J"],
    "T3": ["A-I", "A-U", "A-M"],
    "T4": ["A-U", "A-M"],
}


def t_estimate(x):
    x = np.asarray(x, float)
    assert len(x) > 1 and np.isfinite(x).all()
    avg = float(x.mean())
    se = float(x.std(ddof=1) / np.sqrt(len(x)))
    stat = avg / se if se else (math.copysign(math.inf, avg) if avg else 0.0)
    offset = student.ppf(0.975, len(x) - 1) * se
    return dict(
        mean=avg,
        low=float(avg - offset),
        high=float(avg + offset),
        t=stat,
        n=len(x),
        values=x.tolist(),
    )


def quantities(test, left, right):
    if test == "T4":
        return {"raw": (left["J_B"] - left["J_A"]) - (right["J_B"] - right["J_A"])}
    raw = left["J_A"] - right["J_A"]
    return dict(raw=raw, adjusted=raw - (left["U_acc"] - right["U_acc"]))


def look(outcomes, look_number, prior=None):
    prior = prior or {}
    n, critical = (4, 5.03) if look_number == 1 else (6, 2.75)
    decided = {}
    open_test = None
    for test, (left, right) in REQUIRES.items():
        if test in prior and prior[test]["decision"] == "rejected":
            decided[test] = prior[test]
            continue
        if open_test:
            decided[test] = dict(decision="chain stopped before examination")
            continue
        values = [
            quantities(test, outcomes[left][seed], outcomes[right][seed])
            for seed in sorted(outcomes[left].keys() & outcomes[right].keys())
            if seed > 0
        ]
        assert len(values) == n
        direction = -1 if test == "T1" else 1
        stats = {}
        for key in values[0]:
            estimate = t_estimate([v[key] for v in values])
            earlier = prior.get(test, {}).get("stats", {}).get(key, {})
            crossed = direction * estimate["t"] >= critical
            stats[key] = dict(
                **estimate,
                rejected=earlier.get("rejected", False) or crossed,
                first_crossing=earlier.get("first_crossing")
                or (look_number if crossed else None),
            )
        rejected = all(s["rejected"] for s in stats.values())
        decision = "rejected" if rejected else "open"
        if not rejected:
            open_test = test
            if look_number == 2:
                decision = (
                    "no effect"
                    if stats["raw"]["low"] >= -0.03 and stats["raw"]["high"] <= 0.03
                    else "unresolved"
                )
        decided[test] = dict(stats=stats, decision=decision)
    return decided, (NEXT.get(open_test, []) if look_number == 1 else [])


def fieller(numerator, denominator):
    x, y = np.array(numerator), np.array(denominator)
    assert len(x) == len(y) > 1
    n = len(x)
    mx, my = x.mean(), y.mean()
    cov = np.cov(x, y, ddof=1) / n
    q = student.ppf(0.975, n - 1) ** 2
    a = my**2 - q * cov[1, 1]
    b = -2 * (mx * my - q * cov[0, 1])
    c = mx**2 - q * cov[0, 0]
    disc = b * b - 4 * a * c
    if a == 0:
        if b == 0:
            regions = [[None, None]] if c <= 0 else []
        elif b > 0:
            regions = [[None, -c / b]]
        else:
            regions = [[-c / b, None]]
    elif disc < 0:
        regions = [[None, None]] if a < 0 else []
    else:
        left, right = sorted(
            ((-b - math.sqrt(disc)) / (2 * a), (-b + math.sqrt(disc)) / (2 * a))
        )
        regions = [[left, right]] if a > 0 else [[None, left], [right, None]]
    return dict(ratio=float(mx / my) if my else None, confidence_set=regions, n=n)
