import pandas as pd

df = pd.DataFrame({
    "Department": ["IT", "IT", "HR"],
    "Salary": [50000, 60000, 40000]
})

print(
    pd.pivot_table(
        df,
        values="Salary",
        index="Department",
        aggfunc="mean"
    )
)
