# Suspicious File Transfer Detector

## Project Overview

A cybersecurity tool that analyzes file transfer records,
identifies potentially suspicious activity, and generates
human-readable security incident reports.

The project combines Python, Bash, awk, grep, and standard
Linux command-line utilities.

## Detection Rules

- Single transfers of 1 GB or more.
- Three or more transfers exceeding 30 MB each between
  the same source and destination within 10 minutes.
- Related suspicious transfers are merged into incidents.
- Detection thresholds and time windows are configurable.
- Invalid records are skipped without interrupting execution.
- Normal behavior baselines provide context only.

## Team Responsibilities

| Member | Responsibility | Language | Tasks |
|--------|----------------|----------|-------|
| Person 1 | Cybersecurity and Threat Detection | Bash, awk, grep | 4, 5, 6 |
| Person 2 | Data Processing and Validation | Python | 1, 2, 9 |
| Person 3 | Transfer Analysis and Configuration | Python | 3, 8 |
| Person 4 | Reporting, Integration and Testing | Python, Bash | 7, 10 |

## Individual Instructions

- [Person 1 - Cybersecurity](README_PERSON_1_CYBERSECURITY.md)
- [Person 2 - Data Processing](README_PERSON_2_DATA_PROCESSING.md)
- [Person 3 - Transfer Analysis](README_PERSON_3_TRANSFER_ANALYSIS.md)
- [Person 4 - Integration](README_PERSON_4_INTEGRATION.md)

## Architecture

1. Python reads and validates the input records.
2. Python groups transfers and constructs sliding windows.
3. Bash performs baseline analysis and threat detection.
4. Bash correlates suspicious transfers into incidents.
5. Python generates the final report.

Python and Bash exchange structured TSV records.
Python executes Bash scripts through subprocess.

## Technologies

- Python 3
- Bash
- Linux
- awk
- grep
- sort
- uniq
- Git and GitHub

## Setup

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt

## Planned Usage

    python3 main.py data/transfers.csv

Final execution instructions will be added after implementation.

## Collaboration Rules

- Each member works on their assigned branch.
- Each member tests and documents their own modules.
- Shared data formats must be agreed upon before implementation.
- Changes are merged into main through pull requests.
- Confidential transfer logs must not be uploaded.

## Compatibility

The project should support Linux and macOS.

Bash scripts should avoid platform-specific commands
unless compatible alternatives are provided.

## Project Status

Week 1 - Initial development.

## Keywords

Data Exfiltration, Anomaly Detection, Network Security
