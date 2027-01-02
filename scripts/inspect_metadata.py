import pandas as pd

metadata = pd.read_csv("data/raw/SCLC_cell_metadata.csv")

print(metadata.head())
print(metadata.shape)
print(metadata.columns)

print("Number of unique patients:")
print(metadata["patient"].nunique())

print("Cells per patient:")
print(metadata["patient"].value_counts())

print("NT classification:")
print(metadata["NT"].value_counts())

print("Tissue categories:")
print(metadata["tissue"].value_counts())

print("Cell types:")
print(metadata["cell_type"].value_counts())

print("Cell types by tissue:")
print(pd.crosstab(metadata["tissue"], metadata["cell_type"]))

normal_tumor_cells = metadata[
    (metadata["tissue"] == "N") &
    (metadata["cell_type"] == "tumor")
]

print(normal_tumor_cells["patient"].value_counts())
normal_tissue = metadata[metadata["tissue"] == "N"]

print(pd.crosstab(
    normal_tissue["patient"],
    normal_tissue["cell_type"],
    normalize="index"
) * 100)