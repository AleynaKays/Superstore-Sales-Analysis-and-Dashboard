import pandas as pd

DATA_PATH = "data/Sample - Superstore.csv"

def load_data(path: str = DATA_PATH) -> pd.DataFrame:
    df = pd.read_csv(path, encoding="latin1")

    # kolon temizliği
    df.columns = (
        df.columns.astype(str)
        .str.replace("\xa0", " ", regex=False)
        .str.strip()
    )

    # tarih dönüşümü
    df["Order Date"] = pd.to_datetime(df["Order Date"], errors="coerce")
    df["Ship Date"] = pd.to_datetime(df["Ship Date"], errors="coerce")

    # sayısal dönüşüm
    for c in ["Sales", "Profit", "Discount", "Quantity", "Postal Code", "Row ID"]:
        df[c] = pd.to_numeric(df[c], errors="coerce")

    df = df.dropna(subset=["Order Date", "Sales"])
    return df

