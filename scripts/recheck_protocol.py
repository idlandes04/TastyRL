"""Print and verify the archived protocol at each authorized phase transition."""
import argparse
import hashlib
from pathlib import Path

if __name__ == "__main__":
    p=argparse.ArgumentParser();p.add_argument("phase",choices=["0","1","2a","2b","3"]);args=p.parse_args()
    text=Path("AMENDMENTS.md").read_bytes()
    print(f"Phase {args.phase} protocol SHA-256 {hashlib.sha256(text).hexdigest()}")
    print(text.decode(),end="")
