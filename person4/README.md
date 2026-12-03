# Person 4 - Reporting, Integration and Testing

## Objective

Integrate the Python and Bash modules into a complete,
usable command-line cybersecurity application.

## Assigned Tasks

- Task 7: Display suspicious activity and reasons.
- Task 10: Create the main README and keywords.
- Additional: System integration and end-to-end testing.

## Files Owned

- main.py
- reporter.py
- analyze.sh
- tests/test_integration.py
- README.md
- requirements.txt

## Responsibilities

### main.py

- Create the command-line interface.
- Accept an input file path.
- Accept configurable detection parameters.
- Execute Python parsing and sliding window modules.
- Execute Bash cybersecurity scripts using subprocess.
- Pass input paths and thresholds to Bash.
- Capture structured output and check exit codes.
- Handle missing files and execution errors.
- Avoid using shell=True with subprocess.

### reporter.py

Display the following information:

- Incident identifier.
- Source and destination.
- Incident start and end timestamps.
- Number of suspicious transfers.
- Total suspicious bytes transferred.
- Detection reasons.
- Baseline statistics.
- Valid and invalid record counts.
- Total detected incidents.
- A message when no incidents are detected.

### analyze.sh

- Provide a convenient shell entry point.
- Use grep and awk for useful report filtering.
- Ensure compatibility with Linux and macOS.
- Preserve all valid records for detection.

### Integration Testing

- Integrate all project modules.
- Execute individual Bash and Python tests.
- Test against the provided sample files.
- Compare detected incidents with the answer key.
- Identify integration problems.
- Coordinate fixes with the responsible members.

### Documentation

Update the main README with:

- Installation instructions.
- Execution commands.
- Configuration options.
- Example reports.
- Testing instructions.
- Project architecture.
- Team responsibilities.
- Two or three project keywords.

## Dependencies

Person 1 provides Bash cybersecurity scripts.

Person 2 provides validated records and validation statistics.

Person 3 provides sliding windows and configuration.

## Testing Requirements

- Valid input files.
- Invalid records.
- Suspicious transfers.
- No suspicious activity.
- Custom thresholds.
- Missing input files.
- Bash execution errors.
- Sample answer key comparison.

## Deliverables

- Complete command-line application.
- Human-readable reports.
- Python and Bash integration.
- Shell entry point.
- End-to-end tests.
- Final project documentation.

## Branch

feature/integration
