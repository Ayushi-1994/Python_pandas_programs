import pandas as pd

df = pd.DataFrame({
    "Name": ["john", "alice", "bob"]
})

print(df["Name"].str.upper())
