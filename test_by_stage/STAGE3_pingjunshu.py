import pandas as pd

# 读 CSV
df = pd.read_csv("scores.csv")
print(df)

# score 列的平均值
avg = df["score"].mean()
print("平均分：", avg)

# score 列的最大值
max_score = df["score"].max()
print("最高分：", max_score)

# 找最高分
best = df[df["score"] == max_score]
print("最高分学生：")
print(best)