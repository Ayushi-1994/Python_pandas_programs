# Column Selection

Problem:
Retrieve specific rows and columns.

Concept:
Selecting only required data improves readability and efficiency.

Functions Used:

df["column"]
Selects a single column.

df[["col1","col2"]]
Selects multiple columns.

loc[]
Label-based selection.

iloc[]
Position-based selection.

Time Complexity:
O(n)

Space Complexity:
O(1)

Use Cases:
- Feature selection
- Reporting
- Data extraction
