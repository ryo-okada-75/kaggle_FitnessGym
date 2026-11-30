import pandas as pd

# データの読み込み
df = pd.read_csv("data/gym_churn_us.csv")

print("=== 1. データサイズ (行数, 列数) ===")
print(df.shape)

print("\n=== 2. 先頭5行の確認 ===")
print(df.head())

print("\n=== 3. データ型と欠損値の確認 ===")
print(df.info())

print("\n=== 4. 基本統計量 ===")
print(df.describe())

print("\n=== 5. 離脱率（0: 継続, 1: 離脱） ===")
print(df["Churn"].value_counts(normalize=True))