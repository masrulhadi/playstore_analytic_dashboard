import pandas as pd

filepath = r"D:\Users\youserroot\Dev\playstore_analytic_dashboard\data\apps_metadata.csv"
df = pd.read_csv(filepath)

df["release_date"] = pd.to_datetime(df["release_date"], errors="coerce")
print(df.info())
print(df["release_date"].dtype)
print("hasilnya:", df["release_date"].isna().sum())
print(df["release_date"].min(), df["release_date"].max())