import pandas as pd

expression = pd.read_csv(
    "data/raw/SCLC_cell_count_matrix.csv",
    index_col=0
)

print("Matrix dimensions:")
print(expression.shape)
metadata = pd.read_csv(
    "data/raw/SCLC_cell_metadata.csv",
    index_col=0
)

print("Unique expression cell IDs:")
print(expression.columns.is_unique)

print("Unique metadata cell IDs:")
print(metadata.index.is_unique)

print("Cells missing from metadata:")
print(expression.columns.difference(metadata.index))

print("Cells missing from expression matrix:")
print(metadata.index.difference(expression.columns))

print("Cell IDs in the same order:")
print(expression.columns.equals(metadata.index))