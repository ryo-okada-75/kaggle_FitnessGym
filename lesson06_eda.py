import pandas as pd

# データの読み込み
df = pd.read_csv("data/gym_churn_us.csv")

# 全列が省略されずに表示されるように設定
pd.set_option("display.max_columns", None)
pd.set_option("display.width", 1000)

print("=== 離脱有無（0: 継続, 1: 離脱）ごとの平均値比較 ===")
# Churnごとに各特徴量の平均値を計算し、見やすいように縦横に転置（.T）する
churn_mean = df.groupby("Churn").mean().T
churn_mean.columns = ["0_継続", "1_離脱"]

# 差が分かりやすいように比率（離脱 ÷ 継続）も追加
churn_mean["比率(離脱/継続)"] = churn_mean["1_離脱"] / churn_mean["0_継続"]
print(churn_mean.round(3))