SWYNEX Technologies – Embedded Systems Internship

Task 1: Define Interfaces

1. Project Overview

Project Name: Sensor Monitor (Simulated)

This project defines a standardized virtual sensor interface for voltage, current, and temperature measurements.

The objective is to establish a consistent data structure, define acceptable sensor values, validate incoming records, and generate a validated dataset.

The project uses synthetic practice data supplied for educational purposes.

2. Interface Structure

Each sensor record contains six mandatory fields:

Field| Data Type| Description
sample_id| String| Unique sample identifier
timestamp| ISO 8601 String| UTC date and time
sensor| Enum| Sensor type
value| Float| Sensor measurement
threshold| Float| Comparison threshold
status| Enum| Sample status

3. Supported Sensors and Units

Sensor| Unit| Symbol
Voltage| Volts| V
Current| Amperes| A
Temperature| Degrees Celsius| °C

The threshold uses the same unit as the corresponding sensor value.

4. Allowed Interface Values

Sensor types:

- voltage
- current
- temperature

Status values:

- open
- pending
- closed

5. Validation Rules

The implementation checks the following constraints:

1. All six interface fields are mandatory.
2. Sample IDs must be non-empty and unique.
3. Timestamps must follow ISO 8601 format and represent UTC.
4. Sensor names must match supported sensor types.
5. Measurement and threshold values must be finite, non-negative numeric values.
6. Status must match one of the documented status values.
7. Missing values must not be silently replaced.

8. Project Structure

SWYNEX-Define-interfaces/
│
├── original_data/
├── working_data/
│ └── validated-data.csv
│
├── src/
│ └── sensor_interface.py
│
├── docs/
│ ├── interface-specification.md
│ ├── learning-guide.pdf
│ ├── task-brief.pdf
│ └── submission-checklist.pdf
│
├── Validation/
│ ├── test_sensor_interface.py
│ ├── validation-template.csv
│ └── validation-results.csv
│
├── Evidence/
│ ├── 01-interface-execution.png
│ ├── 02-validation-tests.png
│ ├── 03-validation-report.png
│ ├── T01.txt
│ ├── T02.txt
│ └── T03.txt
│
└── README.md

7. Execution Instructions

Requirements: Python 3.x

Run the sensor interface:

python src/sensor_interface.py

Run the validation tests:

python validation/test_sensor_interface.py

The validation program checks normal input, missing input, and constraint violations.

8. Validation Results

Three test cases were executed.

Test ID| Test Case| Result
T01| Normal input| PASS
T02| Missing or empty input| PASS
T03| Constraint violation| PASS

Validation Summary:

- Total test cases: 3
- Passed: 3
- Failed: 0

The validation results are stored in "Validation/validation-results.csv".

Individual test logs and execution screenshots are available in the "Evidence/" directory.

9. Engineering Assumptions

- Voltage readings are represented in volts (V).
- Current readings are represented in amperes (A).
- Temperature readings are represented in degrees Celsius (°C).
- Threshold values use the same unit as the corresponding sensor.
- Supplied practice values are fictional and are not calibrated physical measurements.
- Status values are treated as categorical labels.

10. Limitations

- No physical sensors or hardware are connected.
- No sensor calibration information is supplied.
- Real-time acquisition is not implemented.
- Physical measurement ranges are not specified.
- The exact operational meaning of status values is unknown.
- Threshold alert behavior is outside the defined interface.

11. Conclusion

A standardized virtual sensor interface has been defined for voltage, current, and temperature measurements.

The interface establishes a consistent data structure, supported sensor types, allowed status values, and validation constraints.

The implementation demonstrates record validation using synthetic practice data and includes test evidence for normal input, missing input, and constraint violations.

---

Project: Sensor Monitor (Simulated)
Organization: SWYNEX Technologies
Internship Domain: Embedded Systems
Task: 1 – Define Interfaces

# sensor-monitor-interface

Standardized Virtual Sensor interface with Python Based data validation and testing .
