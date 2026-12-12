from pathlib import Path
import tempfile
import requests
import pandas as pd

BASE = "https://data.dft.gov.uk/road-accidents-safety-data/"
def main():
    out = Path(__file__).resolve().parent / "raw" / "collisions.csv"
    out.parent.mkdir(parents=True, exist_ok=True)
    frames = []
    with tempfile.TemporaryDirectory() as tmp:
        for year in (2024, 2025):
            url = BASE + f"dft-road-casualty-statistics-collision-{year}.csv"
            path = Path(tmp) / f"{year}.csv"
            with requests.get(url, stream=True, timeout=120) as r:
                r.raise_for_status()
                with path.open("wb") as f:
                    for chunk in r.iter_content(1024*1024):
                        f.write(chunk)
            df = pd.read_csv(path, low_memory=False)
            if "collision_index" not in df.columns:
                raise ValueError(f"Unexpected schema for {year}")
            frames.append(df)
    pd.concat(frames, ignore_index=True).to_csv(out, index=False)
    print(out)
if __name__ == "__main__":
    main()
