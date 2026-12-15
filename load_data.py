
import pandas as pd
from pathlib import Path
from sqlalchemy import text
from db_config import engine

# --------------------------------
# 1. PROJECT PATHS
# --------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"

# --------------------------------
# 2. DATASET TO TABLE MAPPING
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

# --------------------------------
# 3. LOAD DATA
# --------------------------------

try:

    with engine.connect() as connection:

        print("Connected to hospital database!")

        # Prevent accidental duplicate loading
        for table in datasets.values():
            count = connection.execute(
                text(f"SELECT COUNT(*) FROM `{table}`")
            ).scalar()

            if count > 0:
                raise Exception(
                    f"{table} already contains {count} records. "
                    "Stopping to prevent duplicate loading."
                )

    for file_name, table_name in datasets.items():

        file_path = RAW_DIR / f"{file_name}.csv"

        print(f"\nLoading: {file_name}.csv")

        # Extract CSV data
        df = pd.read_csv(
            file_path,
            dtype=str,
            keep_default_na=False
        )

        # Load into MySQL staging table
        with engine.begin() as connection:

            df.to_sql(
                name=table_name,
                con=connection,
                if_exists="append",
                index=False,
                chunksize=500
            )

        print("Records loaded:", len(df))
        print("Destination:", table_name)

    print("\nALL DATASETS LOADED SUCCESSFULLY!")

except Exception as e:

    print("\nETL LOADING FAILED!")
    print("Error:", e)

finally:
    engine.dispose()
