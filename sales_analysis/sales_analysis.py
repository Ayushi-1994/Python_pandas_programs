import pandas as pd

df = pd.read_csv("sales.csv")

sales_summary = (
    df.groupby("Product")["Sales"]
      .sum()
      .sort_values(ascending=False)
)

print(sales_summary)
