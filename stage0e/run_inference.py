"""Reuse the frozen Stage 0d rollout implementation with a separate results directory."""
import sys
from pathlib import Path
import infer

if __name__ == "__main__":
    model, = sys.argv[1:]
    infer.ROOT = Path("stage0e")
    infer.main(model, "fp32", [f"0e-{model}"])
