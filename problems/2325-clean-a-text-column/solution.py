import pandas as pd


def clean_products(df, keyword):
    """Split label into a tidy category and name, then keep rows whose name contains keyword."""
    
    cleaned_df = df.copy()
    keyword = keyword.lower()
    cleaned_df["category"] = df["label"].apply(lambda x: x.split(":")[0].strip().lower())
    cleaned_df["name"] = df["label"].apply(lambda x: x.split(":")[1].replace("_"," ").strip().lower())
    cleaned_df = cleaned_df[cleaned_df["name"].apply(lambda x: keyword in x)] 
    cleaned_df["name"] = cleaned_df["name"].str.title()
    
    return cleaned_df[["sku","category","name"]]