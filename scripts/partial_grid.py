"""Publish completed evaluation blocks together after commands finish writing their JSONL."""
import sys
from pathlib import Path
from statistics_grid import summarize
from constraint_report import summarize as per_type
from qa_parse_diagnostic import summarize as qa
from q0 import summarize as comparisons
from report import main as report

if __name__=="__main__":
    for label in sys.argv[1:]:
        if not (Path("artifacts")/label).is_dir():continue
        summarize(label)
    per_type()
    qa()
    comparisons()
    report()
