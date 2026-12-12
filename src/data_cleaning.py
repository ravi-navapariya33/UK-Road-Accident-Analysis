from pathlib import Path
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
def clean():
    df=pd.read_csv(ROOT/"data/raw/collisions.csv",low_memory=False)
    df.columns=df.columns.str.strip().str.lower()
    df=df.rename(columns={"accident_index":"collision_index","accident_severity":"collision_severity","accident_year":"collision_year"})
    required=["collision_index","date","collision_severity","number_of_casualties"]
    missing=set(required)-set(df.columns)
    if missing: raise ValueError(f"Missing columns: {missing}")
    df=df.dropna(subset=["collision_index"]).drop_duplicates("collision_index").copy()
    df["date"]=pd.to_datetime(df["date"],dayfirst=True,errors="coerce")
    df["year"]=df["date"].dt.year
    df["month"]=df["date"].dt.to_period("M").astype(str)
    df["severity"]=pd.to_numeric(df["collision_severity"],errors="coerce").map({1:"Fatal",2:"Serious",3:"Slight"}).fillna("Unknown")
    df["number_of_casualties"]=pd.to_numeric(df["number_of_casualties"],errors="coerce")
    out=ROOT/"outputs"
    out.mkdir(exist_ok=True)
    df.to_csv(out/"collisions_clean.csv",index=False)
    return df
if __name__=="__main__": clean()
