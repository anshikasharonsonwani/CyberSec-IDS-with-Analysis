
from pathlib import Path
import pandas as pd

# Dataset locations
ROOT = Path(__file__).resolve().parents[1]

ml_path = ROOT / "data/raw/MachineLearningCSV"
flow_path = ROOT / "data/raw/GeneratedLabelledFlows"

# Find CSV files, including nested folders
ml_files = sorted(ml_path.rglob("*.csv"))
flow_files = sorted(flow_path.rglob("*.csv"))

print("=" * 60)
print("CIC-IDS2017 DATASET EXPLORATION")
print("=" * 60)

print("\nMachine Learning CSV files:", len(ml_files))
print("Generated Labelled Flow files:", len(flow_files))

# Inspect both datasets
for name, files in [
    ("Machine Learning Dataset", ml_files),
    ("Generated Labelled Flows", flow_files)
]:
    print("\n" + "=" * 60)
    print(name)
    print("=" * 60)

    for file in files:
        size = file.stat().st_size / (1024 ** 2)

        print(f"{file.name} | {size:.2f} MB")

    if not files:
        continue

    # Load a small sample
    df = pd.read_csv(
        files[0],
        nrows=1000,
        encoding="latin1"
    )

    df.columns = df.columns.str.strip()

    print("\nSample file:", files[0].name)

    print("\nSample shape:", df.shape)

    print("\nColumn names:")
    for i, column in enumerate(df.columns, 1):
        print(f"{i}. {column}")

    print("\nFirst 5 records:")
    print(df.head())

    print("\nData types:")
    print(df.dtypes)

    print("\nMissing values in sample:")
    print(df.isnull().sum().sum())

    if "Label" in df.columns:
        print("\nTraffic labels in sample:")
        print(df["Label"].value_counts())
