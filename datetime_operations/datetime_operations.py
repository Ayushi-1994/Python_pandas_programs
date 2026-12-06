import pandas as pd

df = pd.DataFrame({
    "Date": ["2025-01-01", "2025-05-10"]
})

df["Date"] = pd.to_datetime(df["Date"])

print(df["Date"].dt.year)
