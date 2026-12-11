# Data Dictionary

## 1. Overview

This document defines the initial analytical schema for the Northstar Health Group healthcare operations transformation project.

Column names are based on the generated Synthea CSV datasets. Data types and key classifications are preliminary and subject to validation before ingestion into Snowflake.

## 2. Patients

**Source:** `patients.csv`

**Records:** 11,207

**Granularity:** One row per patient (expected).

**Business purpose:** Patient demographics, population segmentation, socioeconomic analysis, and modeled healthcare expenditure analysis.

| Column | Proposed Data Type | Description | Key |
|---|---|---|---|
| Id | VARCHAR | Unique patient identifier | PK |
| BIRTHDATE | DATE | Patient date of birth | |
| DEATHDATE | DATE | Recorded date of death, if applicable | |
| MARITAL | VARCHAR | Marital status | |
| RACE | VARCHAR | Recorded racial category | |
| ETHNICITY | VARCHAR | Recorded ethnicity | |
| GENDER | VARCHAR | Recorded gender | |
| CITY | VARCHAR | Patient city | |
| STATE | VARCHAR | Patient state | |
| COUNTY | VARCHAR | Patient county | |
| ZIP | VARCHAR | Postal code | |
| LAT | FLOAT | Latitude | |
| LON | FLOAT | Longitude | |
| HEALTHCARE_EXPENSES | DECIMAL | Cumulative modeled healthcare expenses | |
| HEALTHCARE_COVERAGE | DECIMAL | Cumulative modeled healthcare coverage | |
| INCOME | DECIMAL | Simulated annual income | |

Personal identifier fields, including names, SSNs, passport numbers, and driver's license numbers, will be excluded from analytical tables because they are unnecessary for the engagement.

## 3. Encounters

**Source:** `encounters.csv`

**Records:** 616,188

**Granularity:** One row per healthcare encounter (expected).

**Business purpose:** Healthcare utilization, encounter frequency, care transitions, repeat inpatient encounters, and modeled encounter costs.

| Column | Proposed Data Type | Description | Key |
|---|---|---|---|
| Id | VARCHAR | Unique encounter identifier | PK |
| START | TIMESTAMP_NTZ | Encounter start | |
| STOP | TIMESTAMP_NTZ | Encounter end | |
| PATIENT | VARCHAR | Associated patient identifier | FK |
| ORGANIZATION | VARCHAR | Associated organization identifier | FK |
| PROVIDER | VARCHAR | Associated provider identifier | FK |
| PAYER | VARCHAR | Associated payer identifier | FK |
| ENCOUNTERCLASS | VARCHAR | Category of healthcare encounter | |
| CODE | VARCHAR | Encounter classification code | |
| DESCRIPTION | VARCHAR | Encounter description | |
| BASE_ENCOUNTER_COST | DECIMAL | Modeled base encounter cost | |
| TOTAL_CLAIM_COST | DECIMAL | Total modeled encounter claim cost | |
| PAYER_COVERAGE | DECIMAL | Modeled payer coverage | |
| REASONCODE | VARCHAR | Recorded reason code | |
| REASONDESCRIPTION | VARCHAR | Recorded reason description | |

## 4. Conditions

**Source:** `conditions.csv`

**Records:** 385,536

**Granularity:** One row per recorded condition occurrence.

**Business purpose:** Disease burden analysis, chronic condition segmentation, and comorbidity assessment.

| Column | Proposed Data Type | Description | Key |
|---|---|---|---|
| START | DATE | Recorded condition onset | |
| STOP | DATE | Recorded condition resolution, if applicable | |
| PATIENT | VARCHAR | Associated patient identifier | FK |
| ENCOUNTER | VARCHAR | Associated encounter identifier | FK |
| SYSTEM | VARCHAR | Clinical coding system | |
| CODE | VARCHAR | Clinical condition code | |
| DESCRIPTION | VARCHAR | Condition description | |

No explicit primary key is present in the source schema. Record uniqueness and potential composite identifiers require validation.

## 5. Organizations

**Source:** `organizations.csv`

**Records:** 4,886

**Granularity:** One row per healthcare organization (expected).

**Business purpose:** Geographic distribution, organization-level utilization, and modeled financial analysis.

| Column | Proposed Data Type | Description | Key |
|---|---|---|---|
| Id | VARCHAR | Organization identifier | PK |
| NAME | VARCHAR | Organization name | |
| ADDRESS | VARCHAR | Organization address | |
| CITY | VARCHAR | Organization city | |
| STATE | VARCHAR | Organization state | |
| ZIP | VARCHAR | Postal code | |
| LAT | FLOAT | Latitude | |
| LON | FLOAT | Longitude | |
| PHONE | VARCHAR | Contact number | |
| REVENUE | DECIMAL | Modeled organization revenue | |
| UTILIZATION | INTEGER | Recorded utilization count | |
| NPI | VARCHAR | National Provider Identifier | |

## 6. Providers

**Source:** `providers.csv`

**Records:** 4,886

**Granularity:** One row per healthcare provider (expected).

**Business purpose:** Provider distribution, specialty analysis, and utilization assessment.

| Column | Proposed Data Type | Description | Key |
|---|---|---|---|
| Id | VARCHAR | Provider identifier | PK |
| ORGANIZATION | VARCHAR | Associated organization identifier | FK |
| NAME | VARCHAR | Provider name | |
| GENDER | VARCHAR | Recorded provider gender | |
| SPECIALITY | VARCHAR | Provider specialty | |
| ADDRESS | VARCHAR | Provider address | |
| CITY | VARCHAR | Provider city | |
| STATE | VARCHAR | Provider state | |
| ZIP | VARCHAR | Postal code | |
| LAT | FLOAT | Latitude | |
| LON | FLOAT | Longitude | |
| ENCOUNTERS | INTEGER | Recorded encounter count | |
| PROCEDURES | INTEGER | Recorded procedure count | |
| NPI | VARCHAR | National Provider Identifier | |

## 7. Preliminary Key Relationships

| Source Table | Foreign Key | Referenced Table | Referenced Key |
|---|---|---|---|
| encounters | PATIENT | patients | Id |
| encounters | ORGANIZATION | organizations | Id |
| encounters | PROVIDER | providers | Id |
| encounters | PAYER | payers | Id |
| conditions | PATIENT | patients | Id |
| conditions | ENCOUNTER | encounters | Id |
| providers | ORGANIZATION | organizations | Id |

## 8. Validation Requirements

- [ ] Validate primary key uniqueness
- [ ] Identify missing primary keys
- [ ] Validate foreign key relationships
- [ ] Identify orphaned records
- [ ] Validate date and timestamp formats
- [ ] Validate numerical fields
- [ ] Assess missing values
- [ ] Assess duplicate records
- [ ] Define chronic condition classification methodology
- [ ] Expand dictionary to supporting datasets

## 9. Methodological Notes

- All records are synthetic.
- Primary and foreign key classifications are preliminary.
- Recorded conditions are not automatically classified as chronic conditions.
- Modeled financial values do not represent actual healthcare expenditures or organization revenue.
- Organization and provider records do not establish actual operational capacity or clinical performance.
- The initial data dictionary prioritizes columns relevant to the consulting engagement rather than documenting every available source field.

**Status:** Initial analytical schema documented; validation pending.

