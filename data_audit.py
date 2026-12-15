
import pandas as pd
from pathlib import Path

# Project directories
BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
REPORT_DIR = BASE_DIR / "data" / "quality_reports"

REPORT_DIR.mkdir(parents=True, exist_ok=True)

# Dataset names
datasets = [
    "appointments",
    "billing",
    "branches",
    "doctors",
    "lab_reports",
    "patients",
    "prescriptions",
    "surgeries"
]

# Primary key candidates
primary_keys = {
    "appointments": "Case ID",
    "billing": "Claim ID",
    "branches": "Branch ID",
    "doctors": "Doctor ID",
    "lab_reports": "Report ID",
    "patients": "Patient ID",
    "prescriptions": "Bill ID",
    "surgeries": "Case ID"
}

summary = []

print("=" * 60)
print("HOSPITAL DATA QUALITY AUDIT")
print("=" * 60)

for name in datasets:

    df = pd.read_csv(RAW_DIR / f"{name}.csv")

    key = primary_keys[name]

    summary.append({
        "Dataset": name,
        "Rows": len(df),
        "Columns": len(df.columns),
        "Missing_Values": df.isnull().sum().sum(),
        "Exact_Duplicates": df.duplicated().sum(),
        "Primary_Key": key,
        "Duplicate_Key_Values": df[key].duplicated().sum()
    })

    print(f"\nDataset: {name}")
    print("Rows:", len(df))
    print("Columns:", len(df.columns))
    print("Missing values:", df.isnull().sum().sum())
    print("Exact duplicate rows:", df.duplicated().sum())
    print("Duplicate key values:", df[key].duplicated().sum())

# Create summary report
report = pd.DataFrame(summary)

output = REPORT_DIR / "data_quality_summary.csv"

report.to_csv(output, index=False)

print("\n" + "=" * 60)
print("AUDIT COMPLETED")
print("=" * 60)

print(report.to_string(index=False))
print("\nReport saved:", output)
