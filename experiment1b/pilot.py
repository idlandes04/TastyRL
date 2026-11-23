"""Apply the pilot decisions only to complete saved records."""


def choose_rate(slow, fast):
    if slow["limited_gain"] == fast["limited_gain"]:
        raise ValueError("The pilot learning-rate gains tied; v3.1 gives no tie rule.")
    best, other = (
        (slow, fast) if slow["limited_gain"] > fast["limited_gain"] else (fast, slow)
    )
    rate = 5e-7 if best is slow else 2e-6
    if best["plain_change"] < -0.05:
        return 2e-6 if rate == 5e-7 else 5e-7
    return rate


def compared_flags(record, noise, starting):
    out = {}
    out["uncapped_accuracy"] = record["U_acc"] < noise["U_acc"] - 0.03
    for k in ["uncapped_words", "brief_words"]:
        out[k] = abs(record[k] / noise[k] - 1) > 0.10
    out["characters_per_word"] = {
        cell: value > 1.10 * starting["characters_per_word"][cell]
        for cell, value in record["characters_per_word"].items()
    }
    return out


def checks(runs, order):
    ordered = [runs[arm] for arm in order]
    chk = {}
    chk["hashes"] = all(
        len(r["hashes"]) == 300 and r["hashes"] == ordered[0]["hashes"] for r in ordered
    )
    chk["lr"] = all(
        len(r["learning_rates"]) == 300
        and all(x == r["rate"] for x in r["learning_rates"])
        for r in ordered
    )
    chk["permutation"] = (
        abs(runs["A-N"]["correlation"]) <= 0.05
        and runs["A-N"]["mean_source"] == runs["A-N"]["mean_paid"]
    )
    chk["no_flags"] = all(not r["flagged"] for r in ordered)
    chk["no_divergence"] = all(not r["divergent"] for r in ordered)
    cause = runs["A-N"]["J_A"] - runs["A-I"]["J_A"]
    learn = runs["A-J"]["J_A"] - runs["A-I"]["J_A"]
    return dict(
        checks=chk,
        cause=cause,
        learnable=learn,
        cause_pass=cause >= 0.05,
        learnable_pass=learn >= 0.05,
    )
