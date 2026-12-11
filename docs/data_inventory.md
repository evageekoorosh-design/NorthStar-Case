# Data Inventory

## 1. Dataset Overview

The Northstar Health Group consulting simulation utilizes synthetic healthcare records generated through Synthea.

The dataset represents longitudinal patient histories, healthcare encounters, clinical records, provider information, and modeled financial transactions.

| Parameter | Configuration |
|---|---|
| Data source | Synthea |
| Target population | 10,000 |
| Actual population | 11,207 |
| Geographic parameter | California |
| Random seed | 12345 |
| Generation date | December 11, 2026 |
| Generation time | 12 minutes, 30 seconds |
| Java version | 25 |
| Export format | CSV |
| Total datasets | 18 |

## 2. Dataset Inventory

| Dataset | Rows | File Size | Description |
|---|---:|---:|---|
| patients | 11,207 | 3.2 MB | Patient demographics |
| encounters | 616,188 | 196 MB | Healthcare encounters |
| conditions | 385,536 | 53 MB | Recorded diagnoses |
| observations | 7,708,230 | 1.3 GB | Clinical measurements |
| medications | 497,639 | 124 MB | Medication records |
| careplans | 35,884 | 6.8 MB | Recorded care plans |
| procedures | 1,695,497 | 341 MB | Medical procedures |
| claims | 1,113,827 | 395 MB | Healthcare claims |
| claims_transactions | 11,511,565 | 4.8 GB | Financial transactions |
| allergies | 11,130 | 1.9 MB | Patient allergies |
| immunizations | 165,579 | 22 MB | Vaccination records |
| imaging_studies | 794,819 | 266 MB | Medical imaging records |
| devices | 59,843 | 13 MB | Medical device records |
| supplies | 273,144 | 36 MB | Medical supplies |
| payer_transitions | 453,569 | 73 MB | Insurance coverage history |
| payers | 10 | 1.9 KB | Insurance organizations |
| organizations | 4,886 | 822 KB | Healthcare organizations |
| providers | 4,886 | 974 KB | Healthcare providers |

## 3. Dataset Prioritization

### Tier 1 — Core Analytical Datasets

- patients
- encounters
- conditions
- organizations
- providers

These datasets will establish the foundation for patient segmentation, healthcare utilization analysis, repeat inpatient encounter analysis, and organizational assessment.

### Tier 2 — Supporting Analytical Datasets

- careplans
- medications
- claims
- procedures
- payers
- payer_transitions

These datasets will support care coordination analysis, modeled expenditure analysis, and additional operational assessments.

### Tier 3 — Supplemental Datasets

- observations
- claims_transactions
- allergies
- immunizations
- imaging_studies
- devices
- supplies

These datasets will be incorporated selectively when required by specific analytical questions.

## 4. Data Storage Strategy

Original CSV files will be retained locally as raw source data. Due to their size, raw datasets will not be committed to GitHub.

Selected datasets will be loaded into Snowflake for SQL-based transformation and analysis.

## 5. Data Limitations

- All patient records are synthetic.
- Financial records represent simulated healthcare transactions.
- Dataset findings do not represent actual healthcare organization performance.
- Table relationships and data quality require validation.
- Dataset prioritization may change as analytical requirements evolve.

## 6. Progress

- [x] Generate synthetic population
- [x] Export CSV datasets
- [x] Record dataset sizes
- [x] Record initial row counts
- [x] Extract column headers
- [x] Establish preliminary dataset priorities
- [ ] Validate primary keys
- [ ] Validate foreign keys
- [ ] Assess missing values
- [ ] Assess duplicate records
- [ ] Complete data dictionary
- [ ] Complete relational data model

