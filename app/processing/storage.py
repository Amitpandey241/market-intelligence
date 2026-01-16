import pandas as pd

def store_parquet(data, path):
    df = pd.DataFrame(data)
    df.to_parquet(path, engine="pyarrow", compression="snappy")
