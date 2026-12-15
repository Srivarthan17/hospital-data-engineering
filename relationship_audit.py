
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
REPORT_DIR = BASE_DIR / "data" / "quality_reports"

# Load datasets
patients = pd.read_csv(RAW_DIR / "patients.csv", dtype=str)
appointments = pd.read_csv(RAW_DIR / "appointments.csv", dtype=str)
doctors = pd.read_csv(RAW_DIR / "doctors.csv", dtype=str)
branches = pd.read_csv(RAW_DIR / "branches.csv", dtype=str)
billing = pd.read_csv(RAW_DIR / "billing.csv", dtype=str)
lab = pd.read_csv(RAW_DIR / "lab_reports.csv", dtype=str)
prescriptions = pd.read_csv(RAW_DIR / "prescriptions.csv", dtype=str)
surgeries = pd.read_csv(RAW_DIR / "surgeries.csv", dtype=str)

# Define relationships to validate
relationships = [
    (appointments, "Patient ID", patients, "Patient ID",
     "Appointments to Patients"),

    (appointments, "Branch ID", branches, "Branch ID",
     "Appointments to Branches"),

    (appointments, "Requested Doctor ID", doctors, "Doctor ID",
     "Requested Doctors"),

    (appointments, "Consulted Doctor ID", doctors, "Doctor ID",
     "Consulted Doctors"),

    (billing, "Patient ID", patients, "Patient ID",
     "Billing to Patients"),

    (billing, "Case ID", appointments, "Case ID",
     "Billing to Appointments"),

    (lab, "Patient ID", patients, "Patient ID",
     "Lab Reports to Patients"),

    (prescriptions, "Patient ID", patients, "Patient ID",
     "Prescriptions to Patients"),

    (prescriptions, "Doctor ID", doctors, "Doctor ID",
     "Prescriptions to Doctors"),

    (surgeries, "Patient ID", patients, "Patient ID",
     "Surgeries to Patients"),

    (surgeries, "Doctor ID", doctors, "Doctor ID",
     "Surgeries to Doctors"),

    (surgeries, "Branch ID", branches, "Branch ID",
     "Surgeries to Branches")
]

results = []

for child, child_col, parent, parent_col, name in relationships:

    parent_ids = set(parent[parent_col].str.strip())

    child_ids = child[child_col].str.strip()

    matched = child_ids.isin(parent_ids).sum()

    unmatched = len(child_ids) - matched

    results.append({
        "Relationship": name,
        "Total_Records": len(child_ids),
        "Matched_Records": matched,
        "Unmatched_Records": unmatched,
        "Match_Percentage": round(
            matched / len(child_ids) * 100, 2
        )
    })

report = pd.DataFrame(results)

report.to_csv(
    REPORT_DIR / "relationship_audit.csv",
    index=False
)

print("\nRELATIONSHIP AUDIT RESULTS")
print(report.to_string(index=False))

print("\nReport saved successfully!")
