
-- =====================================================
-- HOSPITAL DATA ENGINEERING PROJECT
-- FILE 03: SQL REPORTING VIEWS
-- =====================================================

USE hospital_data_warehouse;


-- 1. DAILY PATIENT VISITS
CREATE OR REPLACE VIEW vw_daily_patient_visits AS
SELECT
    date_of_consultation AS visit_date,
    COUNT(*) AS total_visits,
    COUNT(DISTINCT patient_id) AS unique_patients
FROM clean_appointments
GROUP BY date_of_consultation;

-- TEST DAILY PATIENT VISITS
SELECT *
FROM vw_daily_patient_visits
ORDER BY visit_date
LIMIT 10;


-- 2. REVENUE BY CLAIM STATUS
CREATE OR REPLACE VIEW vw_revenue_by_claim_status AS
SELECT
    claim_status,
    COUNT(*) AS total_bills,
    ROUND(SUM(total_bill), 2) AS total_revenue,
    ROUND(SUM(amount_covered), 2) AS insurance_covered,
    ROUND(SUM(out_of_pocket_expenses), 2) AS patient_payments
FROM clean_billing
GROUP BY claim_status;

-- TEST REVENUE REPORT
SELECT *
FROM vw_revenue_by_claim_status;


-- 3. COMMON DIAGNOSES
CREATE OR REPLACE VIEW vw_common_diagnoses AS
SELECT
    diagnosis,
    COUNT(*) AS diagnosis_count
FROM clean_appointments
WHERE diagnosis IS NOT NULL
  AND TRIM(diagnosis) <> ''
GROUP BY diagnosis;

-- TEST COMMON DIAGNOSES
SELECT *
FROM vw_common_diagnoses
ORDER BY diagnosis_count DESC
LIMIT 10;


-- 4. BRANCH FACILITIES
CREATE OR REPLACE VIEW vw_branch_facilities AS
SELECT
    branch_id,
    location,
    ot_available,
    no_of_ots,
    inhouse_pharmacy,
    inhouse_nutritionist,
    inpatient_rooms,
    luxury_suite_rooms
FROM clean_branches;

-- TEST BRANCH FACILITIES
SELECT *
FROM vw_branch_facilities
LIMIT 10;


-- 5. DOCTOR DIRECTORY
CREATE OR REPLACE VIEW vw_doctor_directory AS
SELECT
    doctor_id,
    doctor_name,
    specialization,
    qualification,
    surgery_experience,
    practicing_branch,
    other_branches_visited
FROM clean_doctors;

-- TEST DOCTOR DIRECTORY
SELECT *
FROM vw_doctor_directory
LIMIT 10;


-- =====================================================
-- REPORTING LIMITATION
-- Billing data does not contain a billing date.
-- Therefore, daily revenue cannot be calculated
-- accurately from the available source dataset.
-- Revenue is reported by claim status instead.
-- =====================================================
