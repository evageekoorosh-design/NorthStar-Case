
import csv
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter
from statistics import median

DATA_DIR = Path.home() / "Documents/synthea/output/csv"

medications = Counter()
years = Counter()
affected_patients = set()
affected_encounters = set()
date_gaps = []
total = 0
anomalies = 0


def parse_date(value):
    parsed = datetime.fromisoformat(
        value.replace("Z", "+00:00")
    )

    if parsed.tzinfo is not None:
        parsed = parsed.astimezone(
            timezone.utc
        ).replace(tzinfo=None)

    return parsed


with open(
    DATA_DIR / "medications.csv",
    newline="",
    encoding="utf-8-sig"
) as f:

    reader = csv.DictReader(f)

    for row in reader:
        total += 1

        if not row["START"].strip() or not row["STOP"].strip():
            continue

        start = parse_date(row["START"])
        stop = parse_date(row["STOP"])

        if stop < start:
            anomalies += 1

            medications[row["DESCRIPTION"]] += 1
            years[start.year] += 1

            affected_patients.add(row["PATIENT"])
            affected_encounters.add(row["ENCOUNTER"])

            gap = (start - stop).total_seconds() / 86400
            date_gaps.append(gap)


print("NORTHSTAR HEALTH GROUP")
print("Medication Chronology Anomaly Analysis")
print("=" * 50)

print(f"Total medication records: {total:,}")
print(f"Anomalous records: {anomalies:,}")
print(f"Affected patients: {len(affected_patients):,}")
print(f"Affected encounters: {len(affected_encounters):,}")

if total:
    print(f"Anomaly rate: {anomalies / total * 100:.4f}%")

if date_gaps:
    print("\nDATE DISCREPANCIES")
    print(f"Minimum gap: {min(date_gaps):.2f} days")
    print(f"Median gap: {median(date_gaps):.2f} days")
    print(f"Maximum gap: {max(date_gaps):.2f} days")

print("\nTOP 10 AFFECTED MEDICATIONS")

for medication, count in medications.most_common(10):
    print(f"{medication}: {count:,}")

print("\nANOMALIES BY START YEAR")

for year, count in sorted(years.items()):
    print(f"{year}: {count:,}")

