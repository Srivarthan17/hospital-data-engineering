
-- =====================================================
-- HOSPITAL DATA ENGINEERING PROJECT
-- FILE 01: DATABASE AND STAGING TABLE CREATION
-- =====================================================

CREATE DATABASE IF NOT EXISTS hospital_data_warehouse;

USE hospital_data_warehouse;

SELECT DATABASE();

-- 1. APPOINTMENTS
CREATE TABLE IF NOT EXISTS stg_appointments (
    `Serial No` VARCHAR(255),
    `Case ID` VARCHAR(255),
    `Patient ID` VARCHAR(255),
    `Branch ID` VARCHAR(255),
    `Date of Consultation` VARCHAR(255),
    `Requested Doctor ID` VARCHAR(255),
    `Consulted Doctor ID` VARCHAR(255),
    `Reason for Visit` VARCHAR(255),
    `Diagnosis` VARCHAR(255),
    `Prescribed Medication` VARCHAR(255),
    `Followup Required` VARCHAR(255),
    `Nutritionist Recommended` VARCHAR(255)
);

-- 2. BILLING
CREATE TABLE IF NOT EXISTS stg_billing (
    `Serial No` VARCHAR(255),
    `Claim ID` VARCHAR(255),
    `Patient ID` VARCHAR(255),
    `Case ID` VARCHAR(255),
    `Branch ID` VARCHAR(255),
    `Total Bill` VARCHAR(255),
    `Insurance Provider` VARCHAR(255),
    `Amount Covered` VARCHAR(255),
    `Out-of-Pocket Expenses` VARCHAR(255),
    `Claim Status` VARCHAR(255)
);

-- 3. BRANCHES
CREATE TABLE IF NOT EXISTS stg_branches (
    `Sl. No` VARCHAR(255),
    `Branch ID` VARCHAR(255),
    `Location` VARCHAR(255),
    `OT_Available` VARCHAR(255),
    `Inhouse Anesthetician` VARCHAR(255),
    `No. of OTs` VARCHAR(255),
    `Inhouse Pharmacy` VARCHAR(255),
    `Inhouse Nutritionist` VARCHAR(255),
    `Inpatient Rooms` VARCHAR(255),
    `Luxury Suite Rooms` VARCHAR(255),
    `Prayer Room` VARCHAR(255),
    `Kids Play Area` VARCHAR(255)
);

-- 4. DOCTORS
CREATE TABLE IF NOT EXISTS stg_doctors (
    `Sl. No` VARCHAR(255),
    `Doctor Name` VARCHAR(255),
    `Doctor ID` VARCHAR(255),
    `Specialization` VARCHAR(255),
    `Qualification` VARCHAR(255),
    `Surgery Experience` VARCHAR(255),
    `Practicing Branch` VARCHAR(255),
    `Other Branches Visited` VARCHAR(500)
);

-- 5. LAB REPORTS
CREATE TABLE IF NOT EXISTS stg_lab_reports (
    `Serial No` VARCHAR(255),
    `Report ID` VARCHAR(255),
    `Case ID` VARCHAR(255),
    `Patient ID` VARCHAR(255),
    `Branch ID` VARCHAR(255),
    `Test Name` VARCHAR(255),
    `Test Date` VARCHAR(255),
    `Result` VARCHAR(255)
);

-- 6. PATIENTS
CREATE TABLE IF NOT EXISTS stg_patients (
    `Sl. No` VARCHAR(255),
    `Patient ID` VARCHAR(255),
    `Date of Registration` VARCHAR(255),
    `Date of First Consultation` VARCHAR(255),
    `Date of Latest Consultation` VARCHAR(255),
    `Overall Satisfaction Rating` VARCHAR(255),
    `Admission` VARCHAR(255),
    `Surgery Underwent` VARCHAR(255),
    `Total Number of Visits` VARCHAR(255)
);

-- 7. PRESCRIPTIONS
CREATE TABLE IF NOT EXISTS stg_prescriptions (
    `Serial No` VARCHAR(255),
    `Bill ID` VARCHAR(255),
    `Patient ID` VARCHAR(255),
    `Doctor ID` VARCHAR(255),
    `Medication Name` VARCHAR(255),
    `Dosage` VARCHAR(255),
    `Quantity` VARCHAR(255),
    `Pharmacy Availability` VARCHAR(255),
    `Issued Date` VARCHAR(255)
);

-- 8. SURGERIES
CREATE TABLE IF NOT EXISTS stg_surgeries (
    `Serial No` VARCHAR(255),
    `Case ID` VARCHAR(255),
    `Patient ID` VARCHAR(255),
    `Doctor ID` VARCHAR(255),
    `Branch ID` VARCHAR(255),
    `Surgery Type` VARCHAR(255),
    `Surgery Date` VARCHAR(255),
    `Anesthesia Type` VARCHAR(255),
    `Surgery Outcome` VARCHAR(255),
    `Surgery Duration (hours)` VARCHAR(255),
    `Recovery Period (days)` VARCHAR(255)
);

-- VERIFY STAGING TABLES
SHOW TABLES;

-- VERIFY STAGING RECORD COUNTS
SELECT 'appointments' AS dataset, COUNT(*) AS total_records FROM stg_appointments
UNION ALL
SELECT 'billing', COUNT(*) FROM stg_billing
UNION ALL
SELECT 'branches', COUNT(*) FROM stg_branches
UNION ALL
SELECT 'doctors', COUNT(*) FROM stg_doctors
UNION ALL
SELECT 'lab_reports', COUNT(*) FROM stg_lab_reports
UNION ALL
SELECT 'patients', COUNT(*) FROM stg_patients
UNION ALL
SELECT 'prescriptions', COUNT(*) FROM stg_prescriptions
UNION ALL
SELECT 'surgeries', COUNT(*) FROM stg_surgeries;
