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

---

## IMPORTANT: Mandatory Team Collaboration Workflow

> [!WARNING]
> Do not start writing code before switching to your assigned
> Git branch. Never develop directly on the main branch.
> Read all instructions below before starting your work.

### Step 1: Clone the Repository

Accept the GitHub collaborator invitation first.

Open your terminal and execute:

```bash
git clone https://github.com/SevanCode/suspicious-file-transfer-detector.git
cd suspicious-file-transfer-detector
```

If you have already cloned the repository, do not clone it again.

### Step 2: Download the Latest Changes

Before starting development, execute:

```bash
git fetch origin
git switch main
git pull --ff-only origin main
```

Make sure you have no uncommitted changes before switching branches.

### Step 3: Switch to Your Assigned Branch

Each member has a dedicated branch and workspace.

| Member | Branch | Workspace |
|--------|--------|-----------|
| Person 1 | feature/cybersecurity | person1/ |
| Person 2 | feature/data-processing | person2/ |
| Person 3 | feature/transfer-analysis | person3/ |
| Person 4 | feature/integration | person4/ |

Person 1:

```bash
git switch feature/cybersecurity
```

Person 2:

```bash
git switch feature/data-processing
```

Person 3:

```bash
git switch feature/transfer-analysis
```

Person 4:

```bash
git switch feature/integration
```

Only execute the command corresponding to your assigned role.

### Step 4: Synchronize Your Branch

Before beginning implementation for the first time:

```bash
git pull --ff-only
git merge --ff-only origin/main
```

These commands update your branch without creating merge
commits. If either command fails, contact the project
coordinator before continuing.

Do not force any updates.

### Step 5: Verify Your Branch

```bash
git branch --show-current
git status
```

Confirm that you are on your assigned feature branch.

If the current branch is main, STOP and switch to your
assigned branch before writing any code.

### Step 6: Read Your Individual Instructions

Read the README.md file inside your assigned directory.

Also read INTERFACE.md in the repository root to understand
the shared input formats, output formats, and module interfaces.

Do not modify shared interfaces without discussing the
changes with the team.

### Step 7: Prepare Your Environment

Python developers should create a virtual environment
from the repository root:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

The Bash developer should verify that Bash, awk, and grep
are available.

### Step 8: Start Development

Work exclusively inside your assigned folder.

- Person 1: person1/
- Person 2: person2/
- Person 3: person3/
- Person 4: person4/

Do not modify another member's implementation files.

Do not modify shared root files without team approval.

Each member is responsible for implementing, testing,
and documenting their own module.

### Step 9: Commit Your Changes

Regularly save your progress with Git.

From the repository root, use the commands corresponding
to your assigned directory.

For example, Person 2:

```bash
git status
git add person2/
git diff --cached
git commit -m "Implement transfer parsing and validation"
```

Replace person2/ with your assigned directory.

Avoid using git add . because it may accidentally stage
files outside your assigned workspace.

Always review staged changes before committing.

### Step 10: Push Your Changes to GitHub

Push only to your assigned branch.

Person 1:

```bash
git push -u origin feature/cybersecurity
```

Person 2:

```bash
git push -u origin feature/data-processing
```

Person 3:

```bash
git push -u origin feature/transfer-analysis
```

Person 4:

```bash
git push -u origin feature/integration
```

Do not wait until the entire module is finished before
pushing. Push completed portions regularly to preserve
your progress.

### Step 11: Continue Working on Another Day

Before starting a new coding session:

```bash
git branch --show-current
git status
git pull --ff-only
```

Confirm that you are still on your assigned branch.

If Git reports a conflict or divergent branches,
contact the project coordinator.

### Step 12: Submit Your Completed Work

Before submitting:

- Complete all assigned requirements.
- Run your individual tests.
- Document your implementation.
- Verify compatibility with INTERFACE.md.
- Commit and push all completed changes.
- Verify that your changes appear on GitHub.
- Notify the project coordinator.

Open a pull request from your assigned branch into main
when your module is ready for review.

DO NOT merge your own pull request.

The project coordinator will review the changes and
coordinate the final integration with Person 4.

### Strict Git Rules

- NEVER develop directly on main.
- NEVER push directly to main.
- NEVER modify another member's workspace without approval.
- NEVER merge another feature branch independently.
- NEVER merge your own pull request.
- NEVER use git push --force.
- NEVER commit passwords, credentials, or confidential logs.
- ALWAYS verify your current branch before writing code.
- ALWAYS review your changes before committing.
- ALWAYS test your implementation before final submission.
- ALWAYS communicate interface changes with the team.

### Final Integration

All four modules will be reviewed and integrated in a
controlled manner.

The integration stage will include:

1. Data parsing and validation.
2. Transfer grouping and sliding windows.
3. Cybersecurity detection and incident correlation.
4. Reporting and application integration.
5. End-to-end testing against the sample answer key.

The main branch should contain only reviewed and approved
project changes.

