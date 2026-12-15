# Hospital Data Engineering Project

## 1. Project Overview

This project implements an end-to-end Hospital Data Engineering Pipeline to extract, audit, transform, store, and analyze hospital operational data.

The pipeline processes eight CSV datasets, loads raw records into MySQL staging tables, performs data cleaning and validation using Python, and creates SQL reporting views for hospital analysis.

A Python automation script generates daily CSV reports, while Windows Task Scheduler executes the reporting script automatically every day.

## 2. Project Objectives

- Build an end-to-end ETL pipeline.
- Extract and process multiple hospital datasets.
- Perform data quality checks and transformations.
- Store structured data in MySQL.
- Create SQL reports for hospital operations.
- Automate report generation using Python.
- Maintain execution logs for monitoring.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python | ETL and automation |
| Pandas | Data cleaning and processing |
| MySQL | Data warehouse |
| SQLAlchemy | Python–MySQL connectivity |
| PyMySQL | MySQL database driver |
| SQL | Data validation and reporting |
| Windows Task Scheduler | Daily automation |
| Visual Studio Code | Development environment |
| Git / GitHub | Version control and project hosting |

## 4. Dataset Information

The project uses eight hospital CSV datasets.

| Dataset | Records |
|---|---:|
| Appointments | 12,000 |
| Billing | 5,000 |
| Branches | 100 |
| Doctors | 200 |
| Lab Reports | 7,500 |
| Patients | 2,300 |
| Prescriptions | 9,000 |
| Surgeries | 1,500 |
| **Total** | **37,600** |

## 5. Project Architecture

```text
Hospital CSV Datasets
        |
        v
   Data Extraction
        |
        v
   Raw Data Storage
        |
        v
    Data Auditing
        |
        v
   MySQL Staging Tables
        |
        v
 Python Data Transformation
        |
        v
  Clean MySQL Tables
        |
        v
   SQL Reporting Views
        |
        v
 Python Report Generation
        |
        v
     CSV Reports
        |
        v
 Windows Task Scheduler
```

## 6. ETL Pipeline

### Extraction
- Read eight CSV datasets using Pandas.
- Preserve original source values during initial loading.
- Load raw data into MySQL staging tables.

### Transformation
- Remove unwanted whitespace.
- Standardize column names.
- Convert date columns into date formats.
- Convert numeric columns into appropriate numeric types.
- Validate billing calculations.
- Generate transformation quality reports.

### Loading
- Store raw datasets in MySQL staging tables.
- Load transformed datasets into clean MySQL tables.
- Preserve source records and identifiers.

## 7. Data Quality and Validation

The following checks were performed:

- Missing-value checks.
- Duplicate-record checks.
- Candidate key uniqueness checks.
- Relationship validation