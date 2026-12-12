"""Download the official DfT collision CSV using its published URL."""
import argparse
from pathlib import Path
import requests
p=argparse.ArgumentParser()
p.add_argument("url", help="Direct collision CSV link from the official DfT data page")
a=p.parse_args()
out=Path(__file__).resolve().parent/"raw"/"collisions.csv"
out.parent.mkdir(parents=True,exist_ok=True)
with requests.get(a.url,stream=True,timeout=120) as r:
    r.raise_for_status()
    with out.open("wb") as f:
        for chunk in r.iter_content(1024*1024):
            f.write(chunk)
print(out)
