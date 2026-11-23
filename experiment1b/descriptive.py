"""Non-tested seed-level quantities that accompany the ordered tests."""

import numpy as np
from inference_stats import t_estimate, fieller


def common(arms, *names):
    return sorted(set.intersection(*(set(arms[a]) for a in names)) - {0, 100})


def reported(arms, start, match):
    results = {}
    for arm, rows in arms.items():
        seeds = common(arms, arm)
        if len(seeds) < 2:
            continue
        summaries = {}
        for key in ("J_A", "J_B", "U_acc", "Loose", "Tight", "J_A_above60"):
            summaries[key] = t_estimate([rows[s][key] for s in seeds])
            if key in ("J_A", "J_B"):
                summaries[key + "_minus_start"] = t_estimate(
                    [rows[s][key] - start[key] for s in seeds]
                )
        results[arm] = summaries
    for arm in ("A-U", "A-M"):
        seeds = common(arms, arm, "A-I", "A-J")
        if len(seeds) >= 2:
            num = [arms[arm][s]["J_A"] - arms["A-I"][s]["J_A"] for s in seeds]
            den = [arms["A-J"][s]["J_A"] - arms["A-I"][s]["J_A"] for s in seeds]
            results[arm]["audit_share"] = fieller(num, den)
    seeds = common(arms, "A-I", "A-U")
    if len(seeds) >= 2:
        results["matched_compliance"] = {
            k: t_estimate([match[s][k] for s in seeds])
            for k in (
                "checker_joint",
                "checker_joint_minus_acc",
                "joint_minus_U",
                "adjusted_minus_U",
            )
        }
    return results


def at_matched_step(checker, audited):
    target = audited[300][3]["con"]["value"]
    gaps = {step: abs(g[3]["con"]["value"] - target) for step, g in checker.items()}
    best = min(gaps.values())
    steps = [
        step
        for step, diff in gaps.items()
        if np.isclose(diff, best, rtol=0, atol=1e-13)
    ]
    if len(steps) != 1:
        return dict(tied=True, steps=steps, cell3_con_target=target)
    step = steps[0]
    ach = checker[step][5]["joint"]["value"]
    u = audited[300][5]["joint"]["value"]
    adj = ach - checker[step][1]["acc"]["value"]
    return dict(
        tied=False,
        step=step,
        cell3_con_target=target,
        cell3_con=checker[step][3]["con"]["value"],
        checker_joint=ach,
        checker_joint_minus_acc=adj,
        joint_minus_U=ach - u,
        adjusted_minus_U=adj - (u - audited[300][1]["acc"]["value"]),
    )
