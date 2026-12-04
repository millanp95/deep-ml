import pandas as pd


def top_products_per_store(df, n):
    """Return each store's n best-selling products, sorted as described."""
    return df.sort_values(["store","units","product"],ascending=[True, False, True]).groupby("store").head(n)
