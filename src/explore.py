import pandas as pd

df = pd.read_csv("data/Sample - Superstore.csv", encoding="latin1")


print("COLUMNS:")
print(df.columns)

print("\nFIRST 5 ROWS:")
print(df.head())

print("\nINFO:")
print(df.info())

print("\nMISSING VALUES:")
print(df.isnull().sum().sort_values(ascending=False).head(15))
