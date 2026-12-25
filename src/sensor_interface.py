import csv
import math
from datetime import datetime, timezone
from pathlib import Path


# ----------------------------------
# 1. SENSOR INTERFACE CONFIGURATION
# ----------------------------------

SENSOR_UNITS = {
    "voltage": "V",
    "current": "A",
    "temperature": "°C"
}

VALID_STATUSES = {
    "open",
    "pending",
    "closed"
}

REQUIRED_FIELDS = [
    "sample_id",
    "timestamp",
    "sensor",
    "value",
    "threshold",
    "status"
]


# ----------------------------------
# 2. VALIDATE INDIVIDUAL RECORD
# ----------------------------------

def validate_record(record, known_ids=None):

    errors = []

    if known_ids is None:
        known_ids = set()

    # Check mandatory fields
    for field in REQUIRED_FIELDS:
        if field not in record or not str(record[field]).strip():
            errors.append(f"Missing field: {field}")

    if errors:
        return errors

    # Check unique sample ID
    sample_id = record["sample_id"].strip()

    if sample_id in known_ids:
        errors.append("Duplicate sample_id")

    # Check timestamp
    try:
        timestamp = datetime.fromisoformat(
            record["timestamp"].replace("Z", "+00:00")
        )

        if timestamp.utcoffset() != timezone.utc.utcoffset(timestamp):
            errors.append("Timestamp must use UTC")

    except (ValueError, TypeError):
        errors.append("Invalid ISO 8601 timestamp")

    # Check sensor type
    sensor = record["sensor"].strip()

    if sensor not in SENSOR_UNITS:
        errors.append("Unsupported sensor type")

    # Check numerical measurements
    for field in ["value", "threshold"]:

        try:
            number = float(record[field])

            if not math.isfinite(number):
                errors.append(f"{field} must be finite")

            elif number < 0:
                errors.append(f"{field} cannot be negative")

        except (ValueError, TypeError):
            errors.append(f"{field} must be numeric")

    # Check status
    if record["status"].strip() not in VALID_STATUSES:
        errors.append("Invalid status value")

    return errors


# ----------------------------------
# 3. READ AND VALIDATE CSV DATA
# ----------------------------------

def process_sensor_data():

    project_root = Path(__file__).resolve().parent.parent

    input_file = project_root / "original_data" / "practice-data.csv"

    output_file = project_root / "working_data" / "validated-data.csv"

    if not input_file.exists():
        print("ERROR: Input CSV file not found.")
        return

    valid_records = []
    invalid_count = 0
    known_ids = set()

    with open(input_file, "r", newline="", encoding="utf-8-sig") as file:

        reader = csv.DictReader(file)

        if reader.fieldnames != REQUIRED_FIELDS:
            print("ERROR: CSV fields do not match interface specification.")
            return

        for row in reader:

            errors = validate_record(row, known_ids)

            if errors:
                invalid_count += 1
                print(f"Invalid record {row.get('sample_id')}: {errors}")

            else:
                valid_records.append(row)
                known_ids.add(row["sample_id"].strip())

    # Save validated output separately
    with open(output_file, "w", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=REQUIRED_FIELDS
        )

        writer.writeheader()
        writer.writerows(valid_records)

    print("\n===== SENSOR INTERFACE REPORT =====")

    print(f"Total records processed : {len(valid_records) + invalid_count}")
    print(f"Valid records           : {len(valid_records)}")
    print(f"Invalid records         : {invalid_count}")

    print("\nSensor units:")

    for sensor, unit in SENSOR_UNITS.items():
        print(f"{sensor}: {unit}")

    print(f"\nOutput saved to: {output_file}")


# ----------------------------------
# 4. MAIN PROGRAM
# ----------------------------------

if __name__ == "__main__":
    process_sensor_data()