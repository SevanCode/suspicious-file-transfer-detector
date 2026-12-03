# Person 1 - Cybersecurity and Threat Detection

## Objective

Develop the cybersecurity detection engine using Bash,
awk, grep, and Linux command-line utilities.

## Assigned Tasks

- Task 4: Establish normal transfer behavior baselines.
- Task 5: Detect suspicious file transfers.
- Task 6: Merge related suspicious transfers into incidents.

## Files Owned

- baseline.sh
- detector.sh
- incidents.sh
- tests/test_baseline.sh
- tests/test_detector.sh
- tests/test_incidents.sh

## Responsibilities

### baseline.sh

- Calculate average and median transfer sizes.
- Calculate transfer counts and frequencies.
- Analyze normal behavior by source-destination pair.
- Provide contextual baseline statistics.
- Do not use baseline statistics to override detection rules.

### detector.sh

- Detect individual transfers of 1 GB or more.
- Detect at least three transfers exceeding 30 MB each
  within the configured time window.
- Ensure repeated transfers belong to the same pair.
- Use configurable detection thresholds.
- Identify reasons for suspicious activity.
- Avoid duplicate detections from overlapping windows.

### incidents.sh

- Merge related suspicious transfers between the same pair.
- Identify incident start and end times.
- Count unique suspicious transfers.
- Calculate total suspicious bytes.
- Preserve all applicable detection reasons.
- Prevent duplicate counting.

### Cybersecurity Analysis

- Explain potential data exfiltration indicators.
- Identify possible false positives.
- Explain limitations of rule-based detection.
- Distinguish suspicious activity from confirmed attacks.

## Technologies

- Bash
- awk
- grep
- sort
- uniq
- cut
- wc
- Pipes and redirection
- AWK associative arrays

## Dependencies

Person 2 supplies validated transfer records in TSV format.

Person 3 supplies sliding window membership and
configuration parameters.

Person 4 receives structured incident records and
baseline statistics.

## Testing Requirements

- Transfers exactly equal to 1 GB.
- Transfers smaller than 1 GB.
- Transfers exactly equal to 30 MB.
- Three qualifying transfers within a window.
- Transfers outside the configured window.
- Different source-destination pairs.
- Overlapping suspicious windows.
- Duplicate detections.
- Multiple detection reasons.
- Legitimate large transfers.

## Integration Requirements

- Accept input paths and thresholds through arguments.
- Produce machine-readable TSV output.
- Send diagnostic messages to stderr.
- Return appropriate exit codes.
- Support macOS and Linux.

## Deliverables

- Baseline analysis script.
- Threat detection script.
- Incident correlation script.
- Bash tests.
- Documented security analysis and limitations.

## Branch

feature/cybersecurity
