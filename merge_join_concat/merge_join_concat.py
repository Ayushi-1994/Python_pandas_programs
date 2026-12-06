import pandas as pd

df1 = pd.DataFrame({
    "ID": [1, 2],
    "Name": ["John", "Alice"]
})

df2 = pd.DataFrame({
    "ID": [1, 2],
    "Salary": [50000, 60000]
})

print(pd.merge(df1, df2, on="ID"))
