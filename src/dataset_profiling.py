
from pathlib import Path
from collections import Counter
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[1]

DATA_PATH = ROOT / "data/raw/MachineLearningCSV"
OUTPUT_PATH = ROOT / "outputs"

OUTPUT_PATH.mkdir(exist_ok=True)

files = sorted(DATA_PATH.rglob("*.csv"))

total_rows = 0
total_missing = 0
total_infinite = 0

attack_counts = Counter()
file_summary = []

for file in files:

    print(f"\nProcessing: {file.name}")

    rows = 0
    missing = 0
    infinite = 0
    file_labels = Counter()

    for df in pd.read_csv(
        file,
        chunksize=100000,
        encoding="latin1",
        low_memory=False
    ):

        df.columns = df.columns.str.strip()

        rows += len(df)

        missing += df.isnull().sum().sum()

        numeric = df.select_dtypes(include=np.number)
        infinite += np.isinf(numeric).sum().sum()

        labels = df["Label"].str.strip().value_counts()
        file_labels.update(labels.to_dict())

    total_rows += rows
    total_missing += missing
    total_infinite += infinite

    attack_counts.update(file_labels)

    file_summary.append({
        "File": file.name,
        "Records": rows,
        "Missing Values": missing,
        "Infinite Values": infinite,
        "Unique Labels": len(file_labels)
    })

    print("Records:", rows)
    print("Missing values:", missing)
    print("Infinite values:", infinite)

    print("\nTraffic distribution:")

    for label, count in file_labels.items():
        print(f"{label}: {count:,}")

print("\n" + "=" * 60)
print("OVERALL DATASET SUMMARY")
print("=" * 60)

print(f"Total records: {total_rows:,}")
print(f"Total missing values: {total_missing:,}")
print(f"Total infinite values: {total_infinite:,}")
print("Unique traffic labels:", len(attack_counts))

attack_df = pd.DataFrame(
    attack_counts.items(),
    columns=["Attack Type", "Count"]
)

attack_df["Percentage"] = (
    attack_df["Count"] / total_rows * 100
).round(4)

attack_df = attack_df.sort_values(
    "Count", ascending=False
)

print("\nAttack distribution:")
print(attack_df.to_string(index=False))

pd.DataFrame(file_summary).to_csv(
    OUTPUT_PATH / "dataset_summary.csv",
    index=False
)

attack_df.to_csv(
    OUTPUT_PATH / "attack_distribution.csv",
    index=False
)

print("\nProfiling results saved successfully.")
