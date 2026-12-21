
import csv
from pathlib import Path
from collections import Counter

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


def profile_table(table):
    file_path = DATA_DIR / f"{table}.csv"

    total = 0
    missing = Counter()

    with open(file_path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        columns = reader.fieldnames

        for row in reader:
            total += 1

            for column in columns:
                value = row.get(column)

                if value is None or not value.strip():
                    missing[column] += 1

    print(f"\nTABLE: {table}")
    print(f"Total records: {total:,}")
    print(f"Total columns: {len(columns)}")
    print("-" * 65)

    print(f"{'Column':<32} {'Missing':>12} {'Missing %':>12}")

    for column in columns:
        count = missing[column]
        percentage = count / total * 100 if total else 0

        print(f"{column:<32} {count:>12,} {percentage:>11.2f}%")


print("NORTHSTAR HEALTH GROUP")
print("Data Completeness Profiling Report")
print("=" * 65)

for table in TABLES:
    profile_table(table)

