
from pathlib import Path
from collections import Counter
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[1]

DATA_PATH = ROOT / "data/raw/MachineLearningCSV"
OUTPUT_PATH = ROOT / "outputs"

files = sorted(DATA_PATH.rglob("*.csv"))

missing_counts = Counter()
infinite_counts = Counter()
negative_counts = Counter()

column_min = {}
column_max = {}

header_mismatches = 0
total_rows = 0

for file in files:

    print(f"Analysing: {file.name}")

    for df in pd.read_csv(
        file,
        chunksize=100000,
        encoding="latin1",
        low_memory=False
    ):

        df.columns = df.columns.str.strip()
        total_rows += len(df)

        numeric = df.select_dtypes(include=np.number)

        # Missing values per column
        missing_counts.update(
            df.isnull().sum().to_dict()
        )

        # Infinite values per column
        infinite_counts.update(
            np.isinf(numeric).sum().to_dict()
        )

        # Negative values per column
        negative_counts.update(
            (numeric < 0).sum().to_dict()
        )

        # Ignore infinity when calculating ranges
        finite = numeric.replace(
            [np.inf, -np.inf], np.nan
        )

        for col in finite.columns:

            minimum = finite[col].min()
            maximum = finite[col].max()

            if pd.notna(minimum):
                column_min[col] = min(
                    column_min.get(col, minimum),
                    minimum
                )

            if pd.notna(maximum):
                column_max[col] = max(
                    column_max.get(col, maximum),
                    maximum
                )

        # Verify potential duplicate feature
        a = df["Fwd Header Length"]
        b = df["Fwd Header Length.1"]

        equal = a.eq(b) | (a.isna() & b.isna())

        header_mismatches += (~equal).sum()

# Create quality assessment report
report = pd.DataFrame({
    "Missing Values": pd.Series(missing_counts),
    "Infinite Values": pd.Series(infinite_counts),
    "Negative Values": pd.Series(negative_counts),
    "Minimum": pd.Series(column_min),
    "Maximum": pd.Series(column_max)
})

count_cols = [
    "Missing Values",
    "Infinite Values",
    "Negative Values"
]

report[count_cols] = (
    report[count_cols].fillna(0).astype("int64")
)

# Display problematic columns
print("\nMISSING VALUES:")
print(report[report["Missing Values"] > 0]
      ["Missing Values"])

print("\nINFINITE VALUES:")
print(report[report["Infinite Values"] > 0]
      ["Infinite Values"])

print("\nNEGATIVE VALUES:")
print(report[report["Negative Values"] > 0]
      ["Negative Values"])

# Constant features
constant = report[
    report["Minimum"].notna() &
    (report["Minimum"] == report["Maximum"])
]

print("\nCONSTANT NUMERICAL FEATURES:")
print(constant.index.tolist())

# Duplicate feature verification
print("\nHEADER LENGTH COMPARISON:")
print("Total records:", total_rows)
print("Different values:", header_mismatches)

if header_mismatches == 0:
    print("Both header length columns are identical.")
else:
    print("Header length columns contain differences.")

# Save report
report.to_csv(
    OUTPUT_PATH / "data_quality_report.csv",
    index_label="Feature"
)

print("\nData quality report saved successfully.")
