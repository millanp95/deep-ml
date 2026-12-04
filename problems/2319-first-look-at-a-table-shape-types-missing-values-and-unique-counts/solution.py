import pandas as pd


def first_look(df):
    """Return (shape, summary) where summary has one row per column of df."""
    shape = df.shape
    summary = {"column":[],
                "dtype":[],
                "missing":[],
                "unique":[]}
    for column in df:
        summary["column"].append(column) 
        summary["dtype"].append(str(df[column].dtype))
        summary["missing"].append(sum(df[column].isna()))
        summary["unique"].append(df[column].nunique())

    return shape, pd.DataFrame(summary)