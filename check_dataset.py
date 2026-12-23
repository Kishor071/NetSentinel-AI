
import pandas as pd
from pathlib import Path

# Dataset folder
dataset_path = Path("dataset/raw")

# Find all CSV files
files = sorted(dataset_path.glob("*.csv"))

print("NetSentinel AI - Dataset Inspection")
print("=" * 50)

print("Total CSV files:", len(files))

if not files:
    raise FileNotFoundError("No CSV files found in dataset/raw")

# Read each dataset
for file in files:

    print("\nFile:", file.name)

    df = pd.read_csv(file, nrows=5)

    # Remove extra spaces from column names
    df.columns = df.columns.str.strip()

    print("Number of columns:", len(df.columns))

    print("Label column available:", "Label" in df.columns)

    print("-" * 50)

# Inspect the first dataset
df = pd.read_csv(files[0], nrows=5)
df.columns = df.columns.str.strip()

print("\nFirst 5 Records:")
print(df.head())

print("\nColumn Names:")

for i, column in enumerate(df.columns, start=1):
    print(i, column)

print("\nDataset inspection completed!")
