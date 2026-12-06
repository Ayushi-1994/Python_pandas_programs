import pandas as pd

df = pd.DataFrame({
    "Salary": [50000, 60000, 70000]
})

df["Bonus"] = df["Salary"].apply(
    lambda x: x * 0.10
)

print(df)
