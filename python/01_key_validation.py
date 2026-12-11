
import csv
from pathlib import Path

DATA_DIR = Path.home() / "Documents/synthea/output/csv"

TABLES = {
    "patients": "Id",
    "encounters": "Id",
    "organizations": "Id",
    "providers": "Id",
    "payers": "Id",
    "careplans": "Id",
    "claims": "Id"
}


def validate_primary_key(table, key):
    file_path = DATA_DIR / f"{table}.csv"

    seen = set()
    total = 0
    missing = 0
    duplicates = 0

    with open(file_path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)

        for row in reader:
            total += 1
            value = row[key].strip()

            if not value:
                missing += 1
            elif value in seen:
                duplicates += 1
            else:
                seen.add(value)

    status = "PASS" if missing == 0 and duplicates == 0 else "FAIL"

    print(f"\nTable: {table}")
    print(f"Primary key: {key}")
    print(f"Total records: {total:,}")
    print(f"Unique keys: {len(seen):,}")
    print(f"Missing keys: {missing:,}")
    print(f"Duplicate keys: {duplicates:,}")
    print(f"Status: {status}")


print("NORTHSTAR HEALTH GROUP")
print("Primary Key Validation Report")
print("=" * 40)

for table, key in TABLES.items():
    validate_primary_key(table, key)
