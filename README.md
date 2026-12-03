# Suspicious File Transfer Detector

## Project Overview

A cybersecurity tool that analyzes file transfer records,
identifies potentially suspicious behavior, and generates
human-readable security incident reports.

The project combines Python, Bash, awk, grep, and Linux
command-line utilities.

## Detection Rules

- Single transfers of 1 GB or more.
- Three or more transfers exceeding 30 MB each between
  the same source and destination within 10 minutes.
- Related suspicious transfers are merged into incidents.
- Configurable detection thresholds and time windows.
- Invalid records are skipped without crashing.
- Normal behavior baselines provide context only.

## Team Responsibilities

| Member | Responsibility | Language | Tasks |
|--------|----------------|----------|-------|
| Person 1 | Cybersecurity and Threat Detection | Bash, awk, grep | 4, 5, 6 |
| Person 2 | Data Processing and Validation | Python | 1, 2, 9 |
| Person 3 | Transfer Analysis and Configuration | Python | 3, 8 |
| Person 4 | Reporting, Integration and Testing | Python, Bash | 7, 10 |

## Individual Workspaces

Each team member has a dedicated directory containing
implementation files, tests, and individual instructions.

- [Person 1 - Cybersecurity](person1/README.md)
- [Person 2 - Data Processing](person2/README.md)
- [Person 3 - Transfer Analysis](person3/README.md)
- [Person 4 - Integration](person4/README.md)

## Project Architecture

    Raw Transfer Logs
            |
            v
    person2/ - Parsing and Validation
            |
            v
    person3/ - Grouping and Sliding Windows
            |
            v
    person1/ - Cybersecurity Detection
            |
            v
    person4/ - Reporting and Integration
            |
            v
    Security Incident Report

Python and Bash exchange structured TSV records.
Python executes Bash scripts using subprocess.

See [INTERFACE.md](INTERFACE.md) for shared module interfaces.

## Technologies

- Python 3
- Bash
- Linux
- awk
- grep
- sort
- uniq
- Git and GitHub

## Installation

Run from the repository root:

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt

## Planned Usage

    python3 -m person4.main data/transfers.csv

The application is currently under development.

## Git Branches

| Member | Branch |
|--------|--------|
| Person 1 | feature/cybersecurity |
| Person 2 | feature/data-processing |
| Person 3 | feature/transfer-analysis |
| Person 4 | feature/integration |

## Collaboration Rules

- Each member works in their assigned directory.
- Each member works on their assigned Git branch.
- Each member tests and documents their own implementation.
- Shared interfaces must be agreed upon by the team.
- Changes are merged through pull requests.
- Confidential transfer logs must not be uploaded.

## Compatibility

The project should support macOS and Linux.

## Project Status

Week 1 - Initial development.

## Keywords

Data Exfiltration, Anomaly Detection, Network Security
