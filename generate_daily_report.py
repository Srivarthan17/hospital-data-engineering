
import pandas as pd
import logging
from sqlalchemy import text
from pathlib import Path
from datetime import datetime
from db_config import engine

# --------------------------------
# 1. PROJECT FOLDERS
# --------------------------------

project_folder = Path(__file__).resolve().parent.parent
reports_folder = project_folder / "reports"
logs_folder = project_folder / "logs"

reports_folder.mkdir(parents=True, exist_ok=True)
logs_folder.mkdir(parents=True, exist_ok=True)

# --------------------------------
# 2. LOGGING CONFIGURATION
# --------------------------------

log_file = logs_folder / "daily_report.log"

logging.basicConfig(
    filename=log_file,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    force=True
)

# --------------------------------
# 3. REPORT DATE
# --------------------------------

today = datetime.now().strftime("%Y%m%d")

# --------------------------------
# 4. SQL REPORT QUERIES
# --------------------------------

reports = {
    "daily_patient_visits": """
        SELECT *
        FROM vw_daily_patient_visits
        ORDER BY visit_date
    """,

    "revenue_by_claim_status": """
        SELECT *
        FROM vw_revenue_by_claim_status
    """,

    "common_diagnoses": """
        SELECT *
        FROM vw_common_diagnoses
        LIMIT 10
    """,

    "branch_facilities": """
        SELECT *
        FROM vw_branch_facilities
    """,

    "doctor_directory": """
        SELECT *
        FROM vw_doctor_directory
    """
}

# --------------------------------
# 5. GENERATE REPORTS
# --------------------------------

logging.info("Daily report generation started.")

try:

    with engine.connect() as connection:

        for report_name, query in reports.items():

            df = pd.read_sql_query(
                text(query),
                connection
            )

            file_name = f"{report_name}_{today}.csv"
            file_path = reports_folder / file_name

            df.to_csv(
                file_path,
                index=False
            )

            logging.info(
                "Generated %s with %d records",
                file_name,
                len(df)
            )

            print(
                f"Generated: {file_name} | Rows: {len(df)}"
            )

    logging.info("All reports generated successfully.")

    print("\nALL REPORTS GENERATED SUCCESSFULLY!")

except Exception:

    logging.exception("Daily report generation failed.")

    print(
        "Report generation failed. "
        "Check logs/daily_report.log"
    )

finally:
    engine.dispose()
