import csv
import sys
from pathlib import Path

# Locate the main project directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Allow importing the existing sensor interface
sys.path.insert(0, str(PROJECT_ROOT))

from src.sensor_interface import validate_record


# ----------------------------------
# 1. DEFINE TEST INPUTS
# ----------------------------------

normal_record = {
    "sample_id": "TEST-001",
    "timestamp": "2026-01-01T08:00:00Z",
    "sensor": "voltage",
    "value": "42",
    "threshold": "60",
    "status": "open"
}

missing_record = {
    "sample_id": "TEST-002",
    "timestamp": "2026-01-01T08:00:00Z",
    "sensor": "current",
    "threshold": "50",
    "status": "open"
}

invalid_record = {
    "sample_id": "TEST-003",
    "timestamp": "2026-01-01T08:00:00Z",
    "sensor": "humidity",
    "value": "45",
    "threshold": "60",
    "status": "open"
}


# ----------------------------------
# 2. EXECUTE VALIDATION TESTS
# ----------------------------------

tests = [
    {
        "test_id": "T01",
        "test_case": "Normal input",
        "record": normal_record,
        "expected": "Record accepted",
        "expected_error": None
    },
    {
        "test_id": "T02",
        "test_case": "Missing or empty input",
        "record": missing_record,
        "expected": "Missing field: value",
        "expected_error": "Missing field: value"
    },
    {
        "test_id": "T03",
        "test_case": "Constraint violation",
        "record": invalid_record,
        "expected": "Unsupported sensor type",
        "expected_error": "Unsupported sensor type"
    }
]


# ----------------------------------
# 3. RUN TESTS AND RECORD RESULTS
# ----------------------------------

results = []

evidence_dir = PROJECT_ROOT / "evidence"
evidence_dir.mkdir(exist_ok=True)

print("\n===== SENSOR INTERFACE VALIDATION =====")

for test in tests:

    errors = validate_record(test["record"])

    if test["expected_error"] is None:
        passed = len(errors) == 0
        observed = "Record accepted" if passed else "; ".join(errors)

    else:
        passed = test["expected_error"] in errors
        observed = "; ".join(errors) if errors else "Record accepted"

    status = "PASS" if passed else "FAIL"

    print(f"\n{test['test_id']} - {test['test_case']}")
    print(f"Expected : {test['expected']}")
    print(f"Observed : {observed}")
    print(f"Result   : {status}")

    # Save individual test evidence
    evidence_file = evidence_dir / f"{test['test_id']}.txt"

    with open(evidence_file, "w", encoding="utf-8") as file:
        file.write(f"Test ID: {test['test_id']}\n")
        file.write(f"Test Case: {test['test_case']}\n")
        file.write(f"Expected: {test['expected']}\n")
        file.write(f"Observed: {observed}\n")
        file.write(f"Result: {status}\n")

    results.append({
        "test_id": test["test_id"],
        "test_case": test["test_case"],
        "expected": test["expected"],
        "observed": observed,
        "pass_fail": status,
        "evidence": f"evidence/{test['test_id']}.txt"
    })


# ----------------------------------
# 4. SAVE COMPLETED VALIDATION REPORT
# ----------------------------------

template_file = (
    PROJECT_ROOT / "original_data" / "validation-template.csv"
)

output_file = (
    PROJECT_ROOT / "validation" / "validation-results.csv"
)

# Verify that the supplied template has the expected columns
with open(template_file, "r", newline="", encoding="utf-8-sig") as file:

    reader = csv.DictReader(file)

    required_columns = [
        "test_id",
        "test_case",
        "expected",
        "observed",
        "pass_fail",
        "evidence"
    ]

    if reader.fieldnames != required_columns:
        raise ValueError("Validation template columns do not match.")

# Write results using the company's column format
with open(output_file, "w", newline="", encoding="utf-8") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=required_columns
    )

    writer.writeheader()
    writer.writerows(results)


# ----------------------------------
# 5. FINAL TEST SUMMARY
# ----------------------------------

passed_count = sum(
    result["pass_fail"] == "PASS"
    for result in results
)

failed_count = len(results) - passed_count

print("\n===== FINAL VALIDATION SUMMARY =====")
print(f"Total tests : {len(results)}")
print(f"Passed      : {passed_count}")
print(f"Failed      : {failed_count}")

print(f"\nReport saved: {output_file}")