SWYNEX Technologies – Embedded Systems Internship

Task 1: Define Interfaces

1. Project Overview

Project Name: Sensor Monitor (Simulated)

Objective: To define a standardized virtual sensor interface for voltage, current and temperature measurements.

The project uses synthetic practice data supplied for educational purposes.

2. Interface Fields

Field| Data Type| Description
sample_id| String| Unique sample identifier
timestamp| ISO 8601 String| UTC date and time
sensor| Enum| Sensor type
value| Float| Sensor measurement
threshold| Float| Comparison threshold
status| Enum| Sample status

3. Sensor Types and Units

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

5. Validation Constraints

1. All six fields are mandatory.
1. Sample IDs must be non-empty and unique.
1. Timestamps must follow ISO 8601 format and represent UTC.
1. Sensor names must match the supported sensor types.
1. Value and threshold must be finite, non-negative numeric values.
1. Status must match one of the documented status values.
1. Missing values must not be silently replaced.

1. Engineering Assumptions

1. Voltage readings are represented in volts (V).
1. Current readings are represented in amperes (A).
1. Temperature readings are represented in degrees Celsius (°C).
1. Threshold values use the same unit as the corresponding sensor.
1. The supplied dataset contains fictional practice values, not calibrated physical measurements.
1. The status values are treated as categorical labels. Their operational meanings are not defined by the supplied documentation.

1. Limitations

- No physical sensors or hardware are connected.
- No sensor calibration information is supplied.
- No real-time acquisition is implemented.
- Physical measurement ranges are not specified.
- The exact operational meaning of status values is unknown.
- Threshold alert behavior is outside the defined interface until separately specified.

8. Conclusion

A standardized virtual sensor interface has been defined for voltage, current and temperature measurements. The interface documents data fields, data types, proposed units, allowed values and validation constraints. The implementation will be tested using normal, missing-input and constraint-violation cases.
