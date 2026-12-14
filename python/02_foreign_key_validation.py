
import csv
from pathlib import Path

DATA_DIR = Path.home() / "Documents/synthea/output/csv"

RELATIONSHIPS = [
    ("encounters", "PATIENT", "patients", "Id"),
    ("encounters", "ORGANIZATION", "organizations", "Id"),
    ("encounters", "PROVIDER", "providers", "Id"),
    ("encounters", "PAYER", "payers", "Id"),
    ("conditions", "PATIENT", "patients", "Id"),
    ("conditions", "ENCOUNTER", "encounters", "Id"),
    ("providers", "ORGANIZATION", "organizations", "Id"),
    ("careplans", "PATIENT", "patients", "Id"),
    ("careplans", "ENCOUNTER", "encounters", "Id"),
    ("medications", "PATIENT", "patients", "Id"),
    ("medications", "ENCOUNTER", "encounters", "Id"),
    ("claims", "PATIENTID", "patients", "Id"),
    ("claims", "PROVIDERID", "providers", "Id")
]

key_cache = {}


def load_keys(table, key):
    cache_key = (table, key)

    if cache_key not in key_cache:
        file_path = DATA_DIR / f"{table}.csv"

        with open(file_path, newline="", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)

            key_cache[cache_key] = {
                row[key].strip()
                for row in reader
                if row[key].strip()
            }

    return key_cache[cache_key]


def validate_foreign_key(source, foreign_key, target, primary_key):
    valid_keys = load_keys(target, primary_key)

    total = 0
    matched = 0
    missing = 0
    orphaned = 0

    file_path = DATA_DIR / f"{source}.csv"

    with open(file_path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)

        for row in reader:
            total += 1
            value = row[foreign_key].strip()

            if not value:
                missing += 1
            elif value not in valid_keys:
                orphaned += 1
            else:
                matched += 1

    match_rate = matched / total * 100 if total else 0

    if orphaned > 0:
        status = "FAIL"
    elif missing > 0:
        status = "REVIEW"
    else:
        status = "PASS"

    print(f"\n{source}.{foreign_key} -> {target}.{primary_key}")
    print(f"Total records: {total:,}")
    print(f"Matched records: {matched:,}")
    print(f"Missing foreign keys: {missing:,}")
    print(f"Orphaned records: {orphaned:,}")
    print(f"Match rate: {match_rate:.2f}%")
    print(f"Status: {status}")


print("NORTHSTAR HEALTH GROUP")
print("Foreign Key Validation Report")
print("=" * 40)

for relationship in RELATIONSHIPS:
    validate_foreign_key(*relationship)
