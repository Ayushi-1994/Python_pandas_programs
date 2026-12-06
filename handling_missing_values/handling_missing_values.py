import pandas as pd
import numpy as np

df = pd.DataFrame({
    "Age": [25, np.nan, 30, np.nan]
})

print(df,"\n")

print(df.isnull(),"\n")

print(df.fillna(0),"\n")

print(df.dropna(),"\n")

print(df)
