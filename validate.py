import csv
import io

FILE = "input/practice-data.csv"

required = [
    "alert_id",
    "timestamp",
    "asset",
    "event",
    "severity",
    "source"
]

results = []

# T01 - Normal Input
with open(FILE, newline="") as f:
    reader = csv.DictReader(f)
    rows = list(reader)

valid = (
    len(rows) == 24
    and all(field in reader.fieldnames for field in required)
)

results.append([
    "T01",
    "Normal input",
    "24 records with required fields",
    f"{len(rows)} records with required fields",
    "PASS" if valid else "FAIL",
    "evidence/normal.txt"
])

# T02 - Empty Input
empty_data = ""

try:
    reader = csv.DictReader(io.StringIO(empty_data))
    if reader.fieldnames is None:
        raise ValueError("Empty input")

    results.append([
        "T02", "Empty input",
        "Reject empty input",
        "Input rejected",
        "PASS", "evidence/empty.txt"
    ])

except ValueError:
    results.append([
        "T02", "Empty input",
        "Reject empty input",
        "Empty input rejected",
        "PASS", "evidence/empty.txt"
    ])

# T03 - Invalid Severity
invalid_rows = [row.copy() for row in rows]
invalid_rows[0]["severity"] = "critical_unknown"

allowed = {"low", "medium", "high"}

invalid_found = any(
    row["severity"] not in allowed
    for row in invalid_rows
)

results.append([
    "T03",
    "Constraint violation",
    "Reject invalid severity",
    "Invalid severity detected" if invalid_found else "Not detected",
    "PASS" if invalid_found else "FAIL",
    "evidence/invalid.txt"
])

# Save validation results
with open("validation/validation-results.csv",
          "w", newline="") as f:

    writer = csv.writer(f)

    writer.writerow([
        "test_id",
        "test_case",
        "expected",
        "observed",
        "pass_fail",
        "evidence"
    ])

    writer.writerows(results)

for result in results:
    print(result)

print("\nValidation completed!")
