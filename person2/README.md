# Person 2 - Data Processing and Validation

## Objective

Read, validate, and prepare transfer records for
the cybersecurity detection engine.

## Assigned Tasks

- Task 1: Define the transfer information to analyze.
- Task 2: Implement file reading.
- Task 9: Handle broken and invalid records.

## Files Owned

- parser.py
- validator.py
- tests/test_parser.py
- tests/test_validator.py

## Responsibilities

### parser.py

- Examine the provided sample files.
- Identify the input format and required columns.
- Read the input records using Python.
- Extract timestamps, sources, destinations, and sizes.
- Convert timestamps into Unix epoch seconds.
- Normalize transfer sizes into bytes.
- Assign unique identifiers to valid records.
- Export validated records as TSV.

### validator.py

- Detect missing and empty values.
- Detect invalid timestamps.
- Detect invalid and negative transfer sizes.
- Detect malformed records.
- Skip broken rows without crashing.
- Track valid and invalid record counts.
- Exclude invalid records from all calculations.

## Dependencies

Provide validated transfer records to Persons 1 and 3.

Provide validation statistics to Person 4.

## Proposed Output Columns

- id
- timestamp
- source
- destination
- size_bytes

The final format must be agreed upon by the team.

## Testing Requirements

- Valid transfer records.
- Empty files and rows.
- Missing values.
- Invalid timestamps.
- Invalid file sizes.
- Malformed records.
- Mixed valid and invalid records.

## Deliverables

- Working Python parser.
- Working validation module.
- Structured TSV output.
- Documented input format.
- Unit tests and sample records.

## Branch

feature/data-processing
