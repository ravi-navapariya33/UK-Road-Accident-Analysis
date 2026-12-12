from pathlib import Path
import sqlite3
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from data_cleaning import clean
ROOT=Path(__file__).resolve().parents[1]
def main():
    df=clean()
    out=ROOT/"outputs"
    summary=df.groupby("severity").agg(collisions=("collision_index","size"),casualties=("number_of_casualties","sum"))
    summary.to_csv(out/"severity_summary.csv")
    monthly=df[df["date"].notna()].groupby("month").size()
    monthly.rename("collisions").to_csv(out/"monthly_trends.csv")
    for name,series in [("severity",summary["collisions"]),("monthly",monthly)]:
        ax=series.plot(kind="bar" if name=="severity" else "line",title=name.title()+" collision counts")
        ax.set_ylabel("Reported collisions")
        plt.tight_layout()
        plt.savefig(out/f"{name}.png",dpi=150)
        plt.close()
    with sqlite3.connect(out/"road_safety.sqlite") as con:
        df.to_sql("collisions",con,if_exists="replace",index=False)
    print(summary)
if __name__=="__main__": main()
