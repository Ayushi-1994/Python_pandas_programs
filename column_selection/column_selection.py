import pandas as pd

df = pd.DataFrame({
    "Name": ["John", "Alice", "Bob"],
    "Age": [25, 30, 22],
    "Salary": [50000, 60000, 45000]
})

print(df["Name"],"\n")

print(df[["Name", "Salary"]],"\n")

print(df.loc[0],"\n")

print(df.iloc[1],"\n")
