
import csv
from pathlib import Path
from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation
from collections import Counter

DATA_DIR = Path.home() / "Documents/synthea/output/csv"

DATE_RULES = {
    "patients": ("BIRTHDATE", "DEATHDATE"),
    "encounters": ("START", "STOP"),
    "conditions": ("START", "STOP"),
    "careplans": ("START", "STOP"),
    "medications": ("START", "STOP")
}

NUMERIC_RULES = {
    "patients": [
        "HEALTHCARE_EXPENSES",
        "HEALTHCARE_COVERAGE",
        "INCOME"
    ],
    "encounters": [
        "BASE_ENCOUNTER_COST",
        "TOTAL_CLAIM_COST",
        "PAYER_COVERAGE"
    ],
    "medications": [
        "BASE_COST",
        "TOTALCOST",
        "PAYER_COVERAGE",
        "DISPENSES"
    ]
}


def parse_date(value):
    value = value.strip()

    if not value:
        return None

    parsed = datetime.fromisoformat(
        value.replace("Z", "+00:00")
    )

    if parsed.tzinfo is not None:
        parsed = parsed.astimezone(
            timezone.utc
        ).replace(tzinfo=None)

    return parsed


def validate_table(table):
    issues = Counter()
    total = 0

    start_col, stop_col = DATE_RULES[table]
    numeric_cols = NUMERIC_RULES.get(table, [])

    file_path = DATA_DIR / f"{table}.csv"

    with open(file_path, newline="",
              encoding="utf-8-sig") as f:

        reader = csv.DictReader(f)

        for row in reader:
            total += 1

            start = None
            stop = None

            try:
                start = parse_date(row[start_col])

                if start is None:
                    issues["Missing start date"] += 1

            except ValueError:
                issues["Invalid start date"] += 1

            try:
                stop = parse_date(row[stop_col])

                if stop is None and table == "encounters":
                    issues["Missing encounter end"] += 1

            except ValueError:
                issues["Invalid end date"] += 1

            if start is not None and stop is not None:
                if stop < start:
                    issues["End before start"] += 1

            for column in numeric_cols:
                value = row[column].strip()

                if not value:
                    issues[f"{column}: missing"] += 1
                    continue

                try:
                    number = Decimal(value)

                    if not number.is_finite():
                        issues[f"{column}: non-finite"] += 1

                    elif number < 0:
                        issues[f"{column}: negative"] += 1

                    elif column == "DISPENSES":
                        if number != number.to_integral_value():
                            issues[f"{column}: non-integer"] += 1

                except InvalidOperation:
                    issues[f"{column}: invalid number"] += 1

    print(f"\nTable: {table}")
    print(f"Total records: {total:,}")

    if issues:
        for issue, count in sorted(issues.items()):
            print(f"{issue}: {count:,}")
    else:
        print("No issues detected")

    print(f"Total issue flags: {sum(issues.values()):,}")
    print(f"Status: {'REVIEW' if issues else 'PASS'}")


print("NORTHSTAR HEALTH GROUP")
print("Data Type and Logical Consistency Report")
print("=" * 50)

for table in DATE_RULES:
    validate_table(table)

