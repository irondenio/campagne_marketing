import pandas as pd

def compute_kpis(df):
    df["taux_conversion"] = df["conversions"] / df["sessions"]
    df["cpa"] = df["cout"] / df["conversions"].replace(0, 1)
    df["roi"] = (df["revenus"] - df["cout"]) / df["cout"]
    return df
