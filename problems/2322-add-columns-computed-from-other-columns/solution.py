import pandas as pd
import numpy as np


def add_order_columns(df, country_names):
    """Return a copy of df with the columns total, size and country added."""
    new_df = df.copy()
    new_df["total"] = df["quantity"] * df["unit_price"] 
    new_df["size"] = ["large" if v >= 100 else "small" for v in new_df["total"]]
    new_df["country"] = list(map(lambda x: country_names.get(x, "Other"), df["country_code"]))
    return new_df