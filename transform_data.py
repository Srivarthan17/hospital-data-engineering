
import pandas as pd
import re
from pathlib import Path
from db_config import engine

# --------------------------------
# 1. PROJECT PATHS
# --------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent
REPORT_DIR = BASE_DIR / "data" / "quality_reports"
REPORT_DIR.mkdir(parents=True, exist_ok=True)

# --------------------------------
# 2. DATASET MAPPING
# --------------------------------

datasets = {
    "appointments": "stg_appointments",
    "billing": "stg_billing",
    "branches": "stg_branches",
    "doctors": "stg_doctors",
    "lab_reports": "stg_lab_reports",
    "patients": "stg_patients",
    "prescriptions": "stg_prescriptions",
    "surgeries": "stg_surgeries"
}

date_columns = {
    "appointments": ["Date of Consultation"],
    "patients": [
        "Date of Registration",
        "Date of First Consultation",
        "Date of Latest Consultation"
    ],
    "lab_reports": ["Test Date"],
    "prescriptions": ["Issued Date"],
    "surgeries": ["Surgery Date"]
}

numeric_columns = {
    "appointments": ["Serial No"],
    "billing": [
        "Serial No", "Total Bill",
        "Amount Covered", "Out-of-Pocket Expenses"
    ],
    "branches": [
        "Sl. No", "No. of OTs", "Inpatient Rooms"
    ],
    "doctors": ["Sl. No", "Surgery Experience"],
    "lab_reports": ["Serial No"],
    "patients": [
        "Sl. No",
        "Overall Satisfaction Rating",
        "Total Number of Visits"
    ],
    "prescriptions": ["Serial No", "Quantity"],
    "surgeries": [
        "Serial No",
        "Surgery Duration (hours)",
        "Recovery Period (days)"
    ]
}

# --------------------------------
# 3. COLUMN NAME STANDARDIZATION
# --------------------------------

def standardize_columns(df):

    df.columns = [
        re.sub(
            r"_+",
            "_",
            re.sub(
                r"[^a-zA-Z0-9]+",
                "_",
                col.strip().lower()
            )
        ).strip("_")
        for col in df.columns
    ]

    return df

# --------------------------------
# 4. TRANSFORMATION
# --------------------------------

quality_results = []

try:

    for dataset, staging_table in datasets.items():

        print(f"\nTransforming {dataset}...")

        # Read staging table
        df = pd.read_sql_table(
            staging_table,
            con=engine
        )

        original_rows = len(df)

        # Remove accidental surrounding whitespace
        for col in df.select_dtypes(
            include=["object"]
        ).columns:
            df[col] = df[col].str.strip()

        # Convert dates
        for col in date_columns.get(dataset, []):

            df[col] = pd.to_datetime(
                df[col],
                format="%m/%d/%Y",
                errors="coerce"
            )

        # Convert numeric columns
        for col in numeric_columns.get(dataset, []):

            df[col] = pd.to_numeric(
                df[col],
                errors="coerce"
            )

        # Standardize column names
        df = standardize_columns(df)

        # --------------------------------
        # BILLING VALIDATION
        # --------------------------------

        if dataset == "billing":

            df["billing_difference"] = (
                df["total_bill"]
                - df["amount_covered"]
                - df["out_of_pocket_expenses"]
            ).round(2)

            df["billing_check"] = (
                df["billing_difference"].abs() <= 0.01
            )

        # --------------------------------
        # QUALITY REPORT
        # --------------------------------

        invalid_values = int(df.isna().sum().sum())

        quality_results.append({
            "Dataset": dataset,
            "Original_Rows": original_rows,
            "Transformed_Rows": len(df),
            "Missing_Or_Invalid_Values": invalid_values,
            "Duplicate_Rows": int(df.duplicated().sum())
        })

        # --------------------------------
        # LOAD CLEAN TABLE
        # --------------------------------

        clean_table = f"clean_{dataset}"

        df.to_sql(
            name=clean_table,
            con=engine,
            if_exists="replace",
            index=False,
            chunksize=500
        )

        print("Original rows:", original_rows)
        print("Clean rows:", len(df))
        print("Created:", clean_table)

    # Save transformation report
    report = pd.DataFrame(quality_results)

    report.to_csv(
        REPORT_DIR / "transformation_quality_report.csv",
        index=False
    )

    print("\nTRANSFORMATION COMPLETED!")
    print(report.to_string(index=False))

except Exception as e:

    print("\nTRANSFORMATION FAILED!")
    print("Error:", e)

finally:
    engine.dispose()
