import pandas as pd

data = {
    "Name": ["John", "Alice", "Bob", "Ayushi", "Piyush", "Dhriti"],
    "Age": [25, 30, 22, 32, 35, 3]
}

df = pd.DataFrame(data)

print(df.head(),"\n")
print(df.tail(),"\n")
print(df.shape,"\n")
print(df.columns,"\n")
print(df.dtypes,"\n")
print(df.describe(),"\n")
