import pandas as pd

async def parse_dataset(file):
    df = pd.read_csv(file.file)

    if "text" in df.columns:
        return df["text"].astype(str).tolist()

    return df.iloc[:, 0].astype(str).tolist()
