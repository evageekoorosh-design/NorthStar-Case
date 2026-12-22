# Data Quality Assessment

## 1. Objective

Validate the structural integrity, completeness, and consistency of the synthetic healthcare datasets before ingestion into Snowflake and subsequent business analysis.

## 2. Primary Key Validation

**Date:** December 11, 2026

**Method:** Python-based CSV validation

**Script:** [01_key_validation.py](../python/01_key_validation.py)

| Table | Total Records | Unique Keys | Missing Keys | Duplicate Keys | Status |
|---|---:|---:|---:|---:|---|
| patients | 11,207 | 11,207 | 0 | 0 | PASS |
| encounters | 616,188 | 616,188 | 0 | 0 | PASS |
| organizations | 4,886 | 4,886 | 0 | 0 | PASS |
| providers | 4,886 | 4,886 | 0 | 0 | PASS |
| payers | 10 | 10 | 0 | 0 | PASS |
| careplans | 35,884 | 35,884 | 0 | 0 | PASS |
| claims | 1,113,827 | 1,113,827 | 0 | 0 | PASS |

### Findings

All seven tested datasets passed primary key validation, with no missing or duplicate identifiers detected.

These results establish identifier uniqueness and completeness within the tested tables.

### Business Implications

Validated primary keys provide a reliable foundation for relational joins, patient-level aggregation, utilization analysis, and analytical data modeling.

### Limitations

Primary key validation does not establish foreign key integrity, clinical accuracy, or overall data completeness. Tables without explicit primary keys require separate validation methods.

## 3. Foreign Key Validation

**Date:** December 13, 2026

**Method:** Python-based referential integrity validation

**Script:** [02_foreign_key_validation.py](../python/02_foreign_key_validation.py)

| Relationship | Records Tested | Match Rate | Missing Keys | Orphaned Records | Status |
|---|---:|---:|---:|---:|---|
| encounters.PATIENT → patients.Id | 616,188 | 100% | 0 | 0 | PASS |
| encounters.ORGANIZATION → organizations.Id | 616,188 | 100% | 0 | 0 | PASS |
| encounters.PROVIDER → providers.Id | 616,188 | 100% | 0 | 0 | PASS |
| encounters.PAYER → payers.Id | 616,188 | 100% | 0 | 0 | PASS |
| conditions.PATIENT → patients.Id | 385,536 | 100% | 0 | 0 | PASS |
| conditions.ENCOUNTER → encounters.Id | 385,536 | 100% | 0 | 0 | PASS |
| providers.ORGANIZATION → organizations.Id | 4,886 | 100% | 0 | 0 | PASS |
| careplans.PATIENT → patients.Id | 35,884 | 100% | 0 | 0 | PASS |
| careplans.ENCOUNTER → encounters.Id | 35,884 | 100% | 0 | 0 | PASS |
| medications.PATIENT → patients.Id | 497,639 | 100% | 0 | 0 | PASS |
| medications.ENCOUNTER → encounters.Id | 497,639 | 100% | 0 | 0 | PASS |
| claims.PATIENTID → patients.Id | 1,113,827 | 100% | 0 | 0 | PASS |
| claims.PROVIDERID → providers.Id | 1,113,827 | 100% | 0 | 0 | PASS |

### Findings

All 13 tested foreign key relationships passed referential integrity validation. No missing foreign keys or orphaned references were identified.

### Business Implications

The validated relationships support patient-level aggregation, healthcare utilization analysis, provider-level reporting, and the integration of clinical and modeled financial records.

### Limitations

Validation was limited to selected analytical relationships. Supplemental datasets and additional relationships require further testing as the project scope expands.

Referential integrity does not establish clinical accuracy, logical consistency across related records, or the absence of duplicate records.

**Status: PASS — All 13 selected relationships validated.**

## 4. Missing Value Assessment

**Date performed:** December 13, 2026

**Method:** Python-based column-level completeness profiling

**Script:** [03_data_profiling.py](../python/03_data_profiling.py)

### Scope

Nine selected datasets were evaluated across 151 columns to identify missing values and establish preliminary data cleaning requirements.

### Key Findings

- Essential patient identifiers, birth dates, demographic categories, and modeled financial fields contain no missing values.
- Encounter identifiers, timestamps, encounter classifications, and modeled cost fields are complete.
- Condition identifiers, onset dates, and clinical classification codes are complete.
- Organization and provider tables contain no missing values.
- Missing condition, care plan, and medication stop dates may represent ongoing clinical activities.
- Secondary insurance and additional diagnosis fields demonstrate substantial missingness.
- Referring provider information is entirely unavailable.
- Payer address and contact information is entirely unavailable.

### Data Cleaning Strategy

| Field | Missing Rate | Proposed Treatment |
|---|---:|---|
| patients.DEATHDATE | 89.23% | Preserve NULL |
| patients.MARITAL | 35.09% | Categorize as unknown when required |
| patients.FIPS | 5.51% | Investigate geographic classification |
| encounters.REASONCODE | 37.31% | Retain records with unknown reasons |
| conditions.STOP | 25.58% | Preserve NULL |
| careplans.STOP | 47.73% | Preserve NULL |
| medications.STOP | 5.47% | Preserve NULL |
| claims.PRIMARYPATIENTINSURANCEID | 8.09% | Investigate coverage status |
| claims.SECONDARYPATIENTINSURANCEID | 72.85% | Preserve NULL pending interpretation |
| claims.REFERRINGPROVIDERID | 100% | Exclude from referral analysis |
| Payer contact fields | 100% | Exclude from analytical views |

### Business Implications

The completeness of core analytical fields supports the planned healthcare utilization, patient segmentation, and modeled expenditure analyses.

Missing referral information and encounter reason codes limit certain assessments of care coordination and referral pathways.

### Data Governance

- Preserve original source datasets.
- Perform transformations in the analytical layer.
- Avoid indiscriminate removal of incomplete records.
- Document missing value treatment.
- Exclude unnecessary personal identifiers from analytical views.

### Limitations

Completeness does not establish accuracy, clinical validity, or logical consistency. Missing value interpretations require validation against source definitions.

**Status:** Initial completeness assessment completed; cleaning rules proposed.

## 5. Duplicate Record Assessment

**Method:** Python-based SHA-256 row hashing

**Script:** [04_duplicate_validation.py](../python/04_duplicate_validation.py)

### Scope

Nine selected datasets containing a combined 2,670,063 records were evaluated for exact duplicate rows.

| Table | Total Records | Unique Records | Duplicates | Duplicate Rate | Status |
|---|---:|---:|---:|---:|---|
| patients | 11,207 | 11,207 | 0 | 0.00% | PASS |
| encounters | 616,188 | 616,188 | 0 | 0.00% | PASS |
| conditions | 385,536 | 385,536 | 0 | 0.00% | PASS |
| organizations | 4,886 | 4,886 | 0 | 0.00% | PASS |
| providers | 4,886 | 4,886 | 0 | 0.00% | PASS |
| careplans | 35,884 | 35,884 | 0 | 0.00% | PASS |
| medications | 497,639 | 497,639 | 0 | 0.00% | PASS |
| claims | 1,113,827 | 1,113,827 | 0 | 0.00% | PASS |
| payers | 10 | 10 | 0 | 0.00% | PASS |

### Methodology

Each CSV record was converted into a SHA-256 hash and compared against previously processed records. Repeated hashes were counted as potential exact duplicate records.

### Findings

All nine tested datasets passed duplicate record validation. No exact duplicate records were detected.

### Business Implications

- Reduced risk of inflated healthcare utilization metrics caused by duplicate source records.
- Increased confidence in patient-level and encounter-level aggregation.
- Improved structural reliability of the analytical data foundation.
- No exact-row deduplication required for the tested datasets.

### Limitations

This assessment detects exact duplicate rows but does not identify near-duplicates, clinically redundant events, or logically inconsistent records.

One-to-many joins may still introduce analytical double counting if aggregation is performed at an incorrect level of granularity.

Supplemental datasets outside the initial analytical scope have not yet been assessed.

**Status: PASS — All nine selected datasets validated.**

## 6. Data Type and Logical Consistency Validation

**Method:** Python-based temporal and numerical business rule validation

**Scripts:**
- [05_logical_validation.py](../python/05_logical_validation.py)
- [06_medication_anomaly_analysis.py](../python/06_medication_anomaly_analysis.py)

### Scope

Five selected datasets containing 1,546,454 records were evaluated for date validity, temporal consistency, and selected numerical constraints.

### Validation Results

| Table | Records Assessed | Issue Flags | Status |
|---|---:|---:|---|
| patients | 11,207 | 0 | PASS |
| encounters | 616,188 | 0 | PASS |
| conditions | 385,536 | 0 | PASS |
| careplans | 35,884 | 0 | PASS |
| medications | 497,639 | 525 | REVIEW |
| **Total** | **1,546,454** | **525** | **REVIEW** |

### Medication Chronology Anomaly Investigation

An additional investigation was conducted after identifying medication records with recorded stop dates preceding their start dates.

| Metric | Result |
|---|---:|
| Medication records assessed | 497,639 |
| Anomalous records | 525 |
| Affected patients | 99 |
| Affected encounters | 175 |
| Medication anomaly rate | 0.1055% |
| Minimum date discrepancy | 0.15 days |
| Median date discrepancy | 6.00 days |
| Maximum date discrepancy | 6.00 days |

### Key Findings

- Medication chronology anomalies affect approximately 0.11% of medication records.
- Anomalies are distributed across medication start years from 1978 through 2026.
- Lisinopril, Humulin insulin, hydrochlorothiazide, and amlodipine account for approximately 61.5% of detected anomalies.
- The median and maximum date discrepancies are both six days, suggesting a potentially systematic data generation or export issue.
- The underlying cause has not been independently verified.

### Data Remediation Strategy

- Preserve all original source records.
- Introduce a medication chronology quality flag in the analytical layer.
- Exclude invalid intervals from medication duration calculations.
- Retain affected patients and encounters for other applicable analyses.
- Avoid automatically modifying or reversing medication dates.
- Document analytical exclusions and their impact.

### Business Implications

Invalid medication intervals may affect longitudinal treatment analysis, medication duration estimates, and care management assessments.

The identified anomalies do not independently invalidate patient segmentation or encounter utilization analyses.

### Limitations

The investigation evaluates selected temporal and numerical rules rather than comprehensive clinical validity.

Medication-level and annual anomaly counts have not been normalized against their respective record volumes.

The synthetic nature of the dataset prevents these findings from being interpreted as evidence of actual healthcare provider performance.

**Status:** Assessment completed; medication chronology issue documented with proposed analytical controls.

## 7. Validation Progress

- [x] Primary key uniqueness
- [x] Primary key completeness
- [x] Foreign key integrity
- [x] Orphaned record assessment
- [x] Missing value assessment
- [x] Duplicate record assessment
- [x] Data type validation
- [ ] Temporal consistency validation
- [ ] Final data quality assessment
