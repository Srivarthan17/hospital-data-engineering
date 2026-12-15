
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"

files = [
    "appointments.csv",
    "billing.csv",
    "branches.csv",
    "doctors.csv",
    "lab_reports.csv",
    "patients.csv",
    "prescriptions.csv",
    "surgeries.csv"
]

for file in files:

    df = pd.read_csv(RAW_DIR / file)

    serial_col = (
        "Serial No" if "Serial No" in df.columns
        else "Sl. No"
    )

    print("\nDataset:", file)
    print("Total rows:", len(df))
    print("Unique serial numbers:", df[serial_col].nunique())
    print("Duplicate serial numbers:", df[serial_col].duplicated().sum())

    if "Case ID" in df.columns:
        print("Unique Case IDs:", df["Case ID"].nunique())
        print("Duplicate Case IDs:", df["Case ID"].duplicated().sum())


# Save key validation report
from pathlib import Path

results = []

for file in files:
    df = pd.read_csv(RAW_DIR / file)

    serial_col = (
        "Serial No" if "Serial No" in df.columns
        else "Sl. No"
    )

    results.append({
        "Dataset": file,
        "Total_Rows": len(df),
        "Unique_Serials": df[serial_col].nunique(),
        "Duplicate_Serials": df[serial_col].duplicated().sum()
    })

key_report = pd.DataFrame(results)

output = BASE_DIR / "data" / "quality_reports" / "key_validation.csv"
key_report.to_csv(output, index=False)

print(key_report.to_string(index=False))
print("\nKey validation report saved:", output)
