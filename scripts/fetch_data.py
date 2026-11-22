"""Resolve once, then download official split files by immutable revision."""
import concurrent.futures
import json
from pathlib import Path
import subprocess
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
SOURCES = {
    "arc": ("allenai/ai2_arc", "ARC-Easy", ["train", "validation", "test"]),
    "csqa": ("tau/commonsense_qa", "data", ["train", "validation", "test"]),
    "obqa": ("allenai/openbookqa", "main", ["train", "validation", "test"]),
    "gsm": ("openai/gsm8k", "main", ["train","test"]),
    "asdiv": ("EleutherAI/asdiv", "asdiv", ["validation"]),
}

def fetch(t):
    name, split, url = t
    target = ROOT / "data" / f"{name}-{split}.parquet"
    if not target.exists():
        tmp = target.with_suffix(".part")
        subprocess.run(["curl", "-fsSL", "--retry", "3", url, "-o", str(tmp)], check=True)
        tmp.rename(target)

if __name__ == "__main__":
    tasks = []
    for name, (repo, folder, splits) in SOURCES.items():
        info = ROOT / "evidence" / (repo.replace("/", "_") + ".json")
        if not info.exists():
            info.write_bytes(urllib.request.urlopen("https://huggingface.co/api/datasets/"+repo).read())
        meta = json.loads(info.read_text())
        for split in splits:
            file = f"{folder}/{split}-00000-of-00001.parquet"
            assert file in {x["rfilename"] for x in meta["siblings"]}, file
            tasks.append((name,split,f"https://huggingface.co/datasets/{repo}/resolve/{meta['sha']}/{file}"))
    with concurrent.futures.ThreadPoolExecutor(6) as pool:
        list(pool.map(fetch,tasks))
