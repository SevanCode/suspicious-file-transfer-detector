# Shared Module Interfaces

## Project Pipeline

Raw logs
    -> Python parsing and validation
    -> Python grouping and sliding windows
    -> Bash baseline and threat detection
    -> Bash incident correlation
    -> Python reporting

## Validated Transfers

File: transfers.tsv

Columns:

id, timestamp, source, destination, size_bytes

Requirements:

- Tab-separated columns.
- Include a header row.
- Each transfer has a unique ID.
- Timestamps use Unix epoch seconds.
- Transfer sizes use integer bytes.
- Invalid records are excluded.
- Fields must not contain tabs or newlines.

## Sliding Windows

File: windows.tsv

Columns:

window_id, transfer_id

Requirements:

- Include a header row.
- Each row links a transfer to a window.
- Windows contain transfers from the same directional pair.
- Overlapping windows are allowed.

## Suspicious Transfers

File: suspicious.tsv

Columns:

id, timestamp, source, destination, size_bytes, reasons

Requirements:

- Include a header row.
- Each flagged transfer appears only once.
- Multiple detection reasons must be preserved.

## Incidents

File: incidents.tsv

Columns:

incident_id, source, destination, start_time, end_time,
transfer_count, total_bytes, reasons, transfer_ids

Requirements:

- Include a header row.
- Each incident belongs to one directional pair.
- Count each suspicious transfer only once.
- Preserve all applicable detection reasons.

## Bash Integration

Proposed script interfaces:

bash baseline.sh transfers.tsv

bash detector.sh transfers.tsv windows.tsv \
    LARGE_BYTES REPEATED_BYTES MIN_COUNT

bash incidents.sh suspicious.tsv MERGE_GAP_SECONDS

Scripts produce structured output through stdout.
Errors and diagnostic messages use stderr.

## Decisions To Confirm

- Actual sample input format.
- Decimal or binary file size units.
- Timestamp timezone.
- Time-window boundary inclusion.
- Incident merging time gap.
- Baseline output format.
- Reason codes and list separators.

These interfaces are proposals and should be finalized
after examining the professor's sample files and answer key.
