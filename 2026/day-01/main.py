import pandas as pd

# source .venv/bin/activate
# python3 2026/day-01/main.py

# -----------------------------------------
# -------------- PART ONE -----------------
# -----------------------------------------
# Identify the three most common IDs in the list.

df = pd.read_csv('2026/day-01/data.csv', header=None, names=['id'])
# Inspect top 5 ID counts
print(df['id'].value_counts().head(5))
# 1. Get the top 3 IDs from the index
top_3_ids = df['id'].value_counts().head(3).index
print(top_3_ids)
# 2. Multiply them together
result = top_3_ids.to_numpy().prod()
print(result)

# -----------------------------------------
# -------------- PART TWO -----------------
# -----------------------------------------
# Identify the three least common IDs in the list.

# Inspect bottom 5 ID counts
print(df['id'].value_counts().tail(5))
# 1. Get the bottom 3 IDs from the index
bottom_3_ids = df['id'].value_counts().tail(3).index
print(bottom_3_ids)
# 2. Multiply them together
result = bottom_3_ids.to_numpy().prod()
print(result)
