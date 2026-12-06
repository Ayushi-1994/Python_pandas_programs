import pandas as pd

df = pd.DataFrame({
    "Name": ["John", "Alice", "Bob"],
    "Age": [25, 30, 22]
})

print(df[df["Age"] > 24], "\n")

print(df[df["Age"].between(23, 30)])
