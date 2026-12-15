
-- =====================================================
-- HOSPITAL DATA ENGINEERING PROJECT
-- FILE 02: DATA VALIDATION AND QUALITY CHECKS
-- =====================================================

USE hospital_data_warehouse;

-- 1. INSPECT APPOINTMENT DATES
SELECT `Date of Consultation`
FROM stg_appointments
LIMIT 10;

-- 2. INSPECT BILLING AMOUNTS
SELECT
    `Total Bill`,
    `Amount Covered`,
    `Out-of-Pocket Expenses`
FROM stg_billing
LIMIT 10;

-- 3. INSPECT SURGERY MEASUREMENTS
SELECT
    `Surgery Duration (hours)`,
    `Recovery Period (days)`
FROM stg_surgeries
LIMIT 10;

-- 4. INSPECT PATIENT SATISFACTION
SELECT
    `Overall Satisfaction Rating`,
    `Total Number of Visits`
FROM stg_patients
LIMIT 10;


-- 5. VERIFY CLEAN TABLE RECORD COUNTS
SELECT 'appointments' AS dataset, COUNT(*) AS records
FROM clean_appointments
UNION ALL
SELECT 'billing', COUNT(*) FROM clean_billing
UNION ALL
SELECT 'branches', COUNT(*) FROM clean_branches
UNION ALL
SELECT 'doctors', COUNT(*) FROM clean_doctors
UNION ALL
SELECT 'lab_reports', COUNT(*) FROM clean_lab_reports
UNION ALL
SELECT 'patients', COUNT(*) FROM clean_patients
UNION ALL
SELECT 'prescriptions', COUNT(*) FROM clean_prescriptions
UNION ALL
SELECT 'surgeries', COUNT(*) FROM clean_surgeries;


-- 6. CHECK BILLING CALCULATIONS
SELECT COUNT(*) AS incorrect_billing_records
FROM clean_billing
WHERE billing_check = 0;


-- 7. CHECK PATIENT SATISFACTION RATINGS
SELECT
    MIN(overall_satisfaction_rating) AS minimum_rating,
    MAX(overall_satisfaction_rating) AS maximum_rating
FROM clean_patients;


-- 8. CHECK NEGATIVE BILLING AMOUNTS
SELECT COUNT(*) AS negative_amount_records
FROM clean_billing
WHERE total_bill < 0
   OR amount_covered < 0
   OR out_of_pocket_expenses < 0;


-- 9. CHECK APPOINTMENT DATE RANGE
SELECT
    MIN(date_of_consultation) AS earliest_date,
    MAX(date_of_consultation) AS latest_date
FROM clean_appointments;


-- 10. CHECK APPOINTMENT TO BRANCH RELATIONSHIP
SELECT
    COUNT(*) AS total_appointments,
    COUNT(b.branch_id) AS matched_appointments,
    COUNT(*) - COUNT(b.branch_id) AS unmatched_appointments
FROM clean_appointments a
LEFT JOIN clean_branches b
    ON a.branch_id = b.branch_id;


-- 11. CHECK SURGERY TO BRANCH RELATIONSHIP
SELECT
    COUNT(*) AS total_surgeries,
    COUNT(b.branch_id) AS matched_surgeries,
    COUNT(*) - COUNT(b.branch_id) AS unmatched_surgeries
FROM clean_surgeries s
LEFT JOIN clean_branches b
    ON s.branch_id = b.branch_id;


-- 12. CHECK APPOINTMENT TO DOCTOR RELATIONSHIP
SELECT
    COUNT(*) AS total_appointments,
    COUNT(d.doctor_id) AS matched_doctor_records,
    COUNT(*) - COUNT(d.doctor_id) AS unmatched_doctor_records
FROM clean_appointments a
LEFT JOIN clean_doctors d
    ON a.consulted_doctor_id = d.doctor_id;
