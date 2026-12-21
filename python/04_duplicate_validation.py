
import csv
import hashlib
from pathlib import Path

DATA_DIR = Path.home() / "Documents/synthea/output/csv"

TABLES = [
    "patients",
    "encounters",
    "conditions",
    "organizations",
    "providers",
    "careplans",
    "medications",
    "claims",
    "payers"
]


def validate_duplicates(table):
    file_path = DATA_DIR / f"{table}.csv"

    seen = set()
    total = 0
    duplicates = 0

    with open(file_path, newline="", encoding="utf-8-sig") as f:
        reader = csv.reader(f)
        next(reader)

        for row in reader:
            total += 1

            row_hash = hashlib.sha256(
                repr(row).encode("utf-8")
            ).digest()

            if row_hash in seen:
                duplicates += 1
            else:
                seen.add(row_hash)

    duplicate_rate = (
        duplicates / total * 100 if total else 0
    )

    status = "PASS" if duplicates == 0 else "REVIEW"

    print(f"\nTable: {table}")
    print(f"Total records: {total:,}")
    print(f"Unique records: {len(seen):,}")
    print(f"Duplicate records: {duplicates:,}")
    print(f"Duplicate rate: {duplicate_rate:.4f}%")
    print(f"Status: {status}")


print("NORTHSTAR HEALTH GROUP")
print("Duplicate Record Validation Report")
print("=" * 45)

for table in TABLES:
    validate_duplicates(table)
