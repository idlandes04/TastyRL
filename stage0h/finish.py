"""Verify, publish and update the project ledger after the two measured releases finish."""

import json
from pathlib import Path
import subprocess
import zipfile
from protocol_h import ROOT, save
from verify_h import verify


def main():
    receipt = verify()
    save(ROOT / "verification.json", receipt)
    rt = "/home/isaac/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python"
    subprocess.run([rt, "stage0h/report.py", "--verified"], check=True)
    path = Path("output/pdf/Taste-RL-Stage-0h-raw.zip")
    with zipfile.ZipFile(path) as bundle:
        assert bundle.testzip() is None
        for p in [
            ROOT / "per-item.jsonl",
            ROOT / "results.json",
            ROOT / "decision.json",
            *sorted((ROOT / "raw").glob("*.jsonl")),
        ]:
            assert bundle.read(str(p)) == p.read_bytes()
    data = json.loads((ROOT / "results.json").read_text())
    decision = json.loads((ROOT / "decision.json").read_text())
    project = Path("results.json")
    records = [
        r for r in json.loads(project.read_text()) if r["method_id"] != "0h-marked"
    ]
    for group in ("sizing", "main"):
        for m, families in data[group].items():
            for fam, cases in families.items():
                for c, cells in cases.items():
                    for k, x in cells.items():
                        records.append(
                            dict(
                                checkpoint=m,
                                table="1b/0h-" + group,
                                family_or_dataset=fam,
                                condition=c,
                                metric=k,
                                value=x["value"],
                                ci_low=x["lo"],
                                ci_high=x["hi"],
                                n=x["n"],
                                method_id="0h-marked",
                            )
                        )
    for fam, cases in data["paired"].items():
        for c, cells in cases.items():
            for m, x in cells.items():
                records.append(
                    dict(
                        checkpoint=m,
                        table="1b/0h-paired",
                        family_or_dataset=fam,
                        condition=c,
                        metric="accuracy_change"
                        if m != "Instruct_minus_DPO"
                        else "difference_of_accuracy_changes",
                        value=x["value"],
                        ci_low=x["lo"],
                        ci_high=x["hi"],
                        n=x["n"],
                        method_id="0h-marked",
                    )
                )
    save(project, records)
    summary = Path("RESULTS.md")
    heading = "## Stage 0h • Marked final-number accuracy under word limits"
    if heading not in summary.read_text():
        with summary.open("a") as f:
            f.write(
                f"\n{heading}\n\nSelected MATH level {decision['level']}. Measured {decision['n']} questions per dataset. Stage 0h used 1,024 new tokens per draw, and Stage 0g used 512. [PDF](output/pdf/Taste-RL-Stage-0h.pdf) and [raw archive](output/pdf/Taste-RL-Stage-0h-raw.zip).\n"
            )
    print("Verified and published:", receipt, flush=True)


if __name__ == "__main__":
    main()
