
# Relational Data Model

## 1. Overview

The Northstar Health Group analytical data model integrates
synthetic patient, clinical, organizational, and financial
records generated through Synthea.

The initial model consists of nine prioritized datasets
connected through 13 validated foreign key relationships.

## 2. Entity Relationship Diagram

```mermaid
erDiagram
    PATIENTS ||--o{ ENCOUNTERS : has
    ORGANIZATIONS ||--o{ ENCOUNTERS : hosts
    PROVIDERS ||--o{ ENCOUNTERS : conducts
    PAYERS ||--o{ ENCOUNTERS : covers

    PATIENTS ||--o{ CONDITIONS : has
    ENCOUNTERS ||--o{ CONDITIONS : records

    ORGANIZATIONS ||--o{ PROVIDERS : includes

    PATIENTS ||--o{ CAREPLANS : receives
    ENCOUNTERS ||--o{ CAREPLANS : records

    PATIENTS ||--o{ MEDICATIONS : receives
    ENCOUNTERS ||--o{ MEDICATIONS : records

    PATIENTS ||--o{ CLAIMS : associated_with
    PROVIDERS ||--o{ CLAIMS : associated_with

    PATIENTS {
        string Id PK
        date BIRTHDATE
        date DEATHDATE
        string GENDER
        string RACE
        string ETHNICITY
        decimal INCOME
        decimal HEALTHCARE_EXPENSES
        decimal HEALTHCARE_COVERAGE
    }

    ENCOUNTERS {
        string Id PK
        string PATIENT FK
        string ORGANIZATION FK
        string PROVIDER FK
        string PAYER FK
        timestamp START
        timestamp STOP
        string ENCOUNTERCLASS
        decimal BASE_ENCOUNTER_COST
        decimal TOTAL_CLAIM_COST
        decimal PAYER_COVERAGE
    }

    CONDITIONS {
        string PATIENT FK
        string ENCOUNTER FK
        date START
        date STOP
        string CODE
        string DESCRIPTION
    }

    ORGANIZATIONS {
        string Id PK
        string NAME
        string CITY
        string STATE
        decimal REVENUE
        integer UTILIZATION
    }

    PROVIDERS {
        string Id PK
        string ORGANIZATION FK
        string SPECIALITY
        integer ENCOUNTERS
        integer PROCEDURES
    }

    PAYERS {
        string Id PK
        string NAME
    }

    CAREPLANS {
        string Id PK
        string PATIENT FK
        string ENCOUNTER FK
        date START
        date STOP
        string CODE
        string DESCRIPTION
    }

    MEDICATIONS {
        string PATIENT FK
        string ENCOUNTER FK
        timestamp START
        timestamp STOP
        string CODE
        string DESCRIPTION
        decimal BASE_COST
        decimal TOTALCOST
        integer DISPENSES
    }

    CLAIMS {
        string Id PK
        string PATIENTID FK
        string PROVIDERID FK
    }
```

## 3. Table Granularity

| Table | Record Granularity | Records |
|---|---|---:|
| patients | One patient | 11,207 |
| encounters | One healthcare encounter | 616,188 |
| conditions | One recorded condition occurrence | 385,536 |
| organizations | One healthcare organization | 4,886 |
| providers | One healthcare provider | 4,886 |
| payers | One payer | 10 |
| careplans | One care plan | 35,884 |
| medications | One medication record | 497,639 |
| claims | One claim | 1,113,827 |

## 4. Relationship Validation

- Seven primary keys validated successfully.
- Thirteen foreign key relationships validated successfully.
- No missing primary keys detected.
- No duplicate primary keys detected.
- No missing foreign keys detected in tested relationships.
- No orphaned records detected in tested relationships.
- No exact duplicate rows detected across nine tables.

See [Data Quality Assessment](data_quality.md)
for detailed validation results.

## 5. Analytical Design Principles

- Preserve original source data.
- Maintain patient-level and encounter-level granularity.
- Avoid double counting during one-to-many joins.
- Aggregate clinical records before combining multiple
  one-to-many relationships where appropriate.
- Exclude unnecessary personal identifiers from
  analytical views.
- Flag medication chronology anomalies.
- Separate source records from transformed analytical
  datasets.

## 6. Model Limitations

The ERD represents the initial analytical scope rather
than the complete Synthea database.

Conditions and medications do not have explicit source
primary keys.

Foreign key validation confirms referenced records exist
but does not establish complete cross-table logical
consistency.

The diagram includes selected columns rather than
every available source field. Data types are proposed
analytical types.

Additional datasets and relationships may be incorporated
as business requirements evolve.

All records are synthetic and do not represent actual
healthcare organization performance.

## 7. Next Steps

- Establish Snowflake environment.
- Create database and schema architecture.
- Ingest prioritized source datasets.
- Develop SQL-based transformations.
- Construct analytical views and business metrics.

**Status:** Initial relational data model documented.

