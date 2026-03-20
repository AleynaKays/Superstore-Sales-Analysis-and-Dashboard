from preprocess import load_data


df = load_data()

print("OK")
print(df.head())
print("Rows:", len(df))
print("Columns:", list(df.columns))
