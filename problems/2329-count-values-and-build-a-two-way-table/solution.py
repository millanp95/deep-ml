import pandas as pd


def count_plans(df):
    """Return (counts per plan, share per plan, plan-by-channel count table)."""
    pass
    counts = df.groupby("plan").agg("count")
    shares = counts / sum(counts["channel"])
    table = pd.crosstab(df["plan"], df["channel"])
    return counts["channel"], shares["channel"], table
