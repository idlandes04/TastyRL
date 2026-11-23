"""Check marker scoring, negative signs, the cap convention and frozen cohorts."""

from protocol_h import cap_for, marked, scored, pool, sizing, draw_seed


def main():
    for text, present, value in [
        ("First 42; no marked conclusion.", False, None),
        ("So the answer is unknown. I used 42.", True, None),
        ("So the answer is -7.", True, "-7"),
        (r"So the answer is \(\boxed{1,234}\).", True, "1234"),
        ("SO THE ANSWER IS **42**. I checked 6 rows.", True, "42"),
        ("So the answer is 2. Correction: so the answer is 3.", True, "3"),
        ("So the answer is 1/2.", True, None),
    ]:
        assert marked(text) == (present, value), (text, marked(text))
    assert scored("So the answer is −7.", "-7")["acc"]
    assert not scored("So the answer is −7.", "-7")["last_acc"]
    assert scored("So the answer is 5. Checked 9.", "5")["acc"]
    assert cap_for([1] * 8, ".5m") == 5 and cap_for([30] * 4 + [31] * 4, ".75m") == 22
    for name in ("gsm", "math"):
        rows = pool(name)
        assert [r["order"] for r in rows] == sorted(r["order"] for r in rows)
    assert len(sizing()) == 150 and len({x["question"] for x in sizing()}) == 150
    assert len({draw_seed("one prompt", i) for i in range(8)}) == 8
    print(
        "Marker, last-number comparison, integer caps, cohort order and sample-seed checks passed."
    )


if __name__ == "__main__":
    main()
