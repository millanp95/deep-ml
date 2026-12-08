import pandas as pd


def count_plans(df):
    """Return (counts per plan, share per plan, plan-by-channel count table)."""
    pass
    counts = df.groupby("plan").agg("count")
    shares = counts / sum(counts["channel"])

    cols = df["channel"].unique()

    for c in cols:
        s = []
        for p in counts.index:
            s.append(sum((df["plan"] == p) & (df["channel"]==c)))
        shares[c] = s

    table = shares[cols]
    shares = shares["channel"]
    return counts["channel"], shares, table
