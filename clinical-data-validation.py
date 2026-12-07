
"""
Clinical Trial Data Validation Tool
Maintained by Learning Labb Research Institute (LLRI)
Bangalore, India.

Educational use only. Uses synthetic clinical trial data.
"""

import csv
from datetime import datetime
from pathlib import Path

FILE_NAME = Path(__file__).with_name(
    "sample-clinical-trial-dataset.csv"
)

issues = []
seen_records = set()
total_records = 0

with open(FILE_NAME, "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row_number, row in enumerate(reader, start=2):
        total_records += 1
        participant = row["Participant_ID"]

        # Check missing values
        for field, value in row.items():
            if value is None or not value.strip():
                issues.append(
                    f"Row {row_number}: {participant} - "
                    f"Missing value in {field}"
                )

        # Check age against fictional study criteria
        if row["Age"]:
            try:
                age = int(row["Age"])
                if not 18 <= age <= 100:
                    issues.append(
                        f"Row {row_number}: {participant} - "
                        "Age outside study criteria"
                    )
            except ValueError:
                issues.append(
                    f"Row {row_number}: {participant} - Invalid age"
                )

        # Validate visit date
        if row["Visit_Date"]:
            try:
                datetime.strptime(
                    row["Visit_Date"], "%Y-%m-%d"
                )
            except ValueError:
                issues.append(
                    f"Row {row_number}: {participant} - "
                    "Invalid visit date"
                )

        # Check adverse event status
        if row["Adverse_Event"] not in ("Yes", "No", ""):
            issues.append(
                f"Row {row_number}: {participant} - "
                "Invalid adverse event status"
            )

        # Check duplicate participant visits
        record_key = (
            participant,
            row["Visit_Number"]
        )

        if record_key in seen_records:
            issues.append(
                f"Row {row_number}: {participant} - "
                "Duplicate participant visit"
            )
        else:
            seen_records.add(record_key)

# Display validation results
print("=" * 50)
print("LLRI - Clinical Trial Data Validation Report")
print("=" * 50)

print(f"Total records reviewed: {total_records}")
print(f"Total issues identified: {len(issues)}")

print("\nValidation Findings:")
for issue in issues:
    print(f"- {issue}")

if not issues:
    print("No data quality issues found by these checks.")

print("\nEducational resource by LLRI, Bangalore.")
print(
    "https://llri.in/"
    "clinical-research-training-institute-in-bangalore/"
)
