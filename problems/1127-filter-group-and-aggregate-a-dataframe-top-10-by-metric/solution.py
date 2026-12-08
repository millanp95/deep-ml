import pandas as pd

def solution(df):
    df = df[df["status"] == "completed"]
    top_regions = df.groupby("region")["amount"].agg("sum").sort_values(ascending=False).head(10)
    top_regions = top_regions.reset_index()
    return top_regions 