# Person 3 - Transfer Analysis and Configuration

## Objective

Develop the time-based analysis algorithms and configuration
system required by the cybersecurity engine.

## Assigned Tasks

- Task 3: Group transfers and implement sliding windows.
- Task 8: Allow configurable detection thresholds.

## Files Owned

- window.py
- config.py
- tests/test_window.py
- tests/test_config.py

## Responsibilities

### window.py

- Group transfers by source-destination pair.
- Treat source-to-destination direction as significant.
- Sort transfers chronologically.
- Implement a sliding 10-minute window.
- Make window duration configurable.
- Handle overlapping windows.
- Handle time-window boundaries.
- Support unsorted input records.
- Use efficient algorithms for large datasets.
- Export window membership in TSV format.

### config.py

Provide configurable parameters for:

- Large transfer threshold.
- Repeated transfer threshold.
- Minimum repeated transfer count.
- Sliding window duration.
- Incident merging time gap.

Default detection settings:

- Large transfer threshold: 1 GB.
- Repeated transfer threshold: 30 MB.
- Minimum repeated transfer count: 3.
- Sliding window duration: 10 minutes.

The incident merging gap must be agreed upon by the team.

### Configuration Validation

- Reject invalid thresholds.
- Reject invalid window durations.
- Require positive integer transfer counts.
- Provide clear error messages.

## Dependencies

Person 2 supplies validated transfer records.

Person 1 uses sliding window membership and configurable
thresholds in the Bash cybersecurity engine.

Person 4 uses the configuration in the command-line interface.

## Proposed Window Output Columns

- window_id
- transfer_id

Each row identifies a transfer belonging to a window.

## Testing Requirements

- Different source-destination pairs.
- Reversed source-destination pairs.
- Unsorted timestamps.
- Overlapping windows.
- Time-window boundary cases.
- Custom window durations.
- Invalid configurations.
- Large datasets.

## Deliverables

- Transfer grouping algorithm.
- Sliding window algorithm.
- Configuration module.
- Window membership TSV output.
- Unit tests.

## Branch

feature/transfer-analysis
