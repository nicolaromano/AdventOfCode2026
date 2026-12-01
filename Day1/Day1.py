import pandas as pd

ids = pd.read_csv("input", header=None)
ids.columns = ['id']

# Test data, the three most common IDs are 76, 57, and 43. Multiplying these IDs together gives 186276.
# test = pd.DataFrame([57,57,55,57,76,78,57,45,43,78,43,76,43,78,57,45,57,76,43,43,76], columns=['id'])
# ids = test

# Count values, sort descending (part 1) or ascending (part 2) then multiply
top3 = ids.value_counts().sort_values(ascending=False)[0:3]
top3 = [t[0] for t in top3.index]
bottom3 = ids.value_counts().sort_values(ascending=True)[0:3]
bottom3 = [b[0] for b in bottom3.index]

print(f"Part 1 solution {top3[0]*top3[1]*top3[2]}")
print(f"Part 2 solution {bottom3[0]*bottom3[1]*bottom3[2]}")