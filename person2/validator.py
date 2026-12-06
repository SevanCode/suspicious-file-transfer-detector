Exit codes:
    0  all records are valid
    1  file was read, but one or more records are invalid
    2  file could not be read or has an unusable structure
"""

import csv
import json
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple

from parse import Transfer, build_transfer

REQUIRED_FIELDS = ("transfer_id", "timestamp", "sender", "receiver", "amount", "currency")
OPTIONAL_FIELDS = ("method", "status")
SUPPORTED_EXTENSIONS = (".csv", ".json")


class FileReadError(Exception):
    """Raised when a file cannot be read or its structure is unusable."""


@dataclass
class RecordError:
    location: str      # e.g. "line 5" for CSV or "record 3" for JSON
    message: str


@dataclass
class ValidationReport:
    source: str
    records_read: int = 0
    valid: List[Transfer] = field(default_factory=list)
    errors: List[RecordError] = field(default_factory=list)

    @property
    def is_clean(self) -> bool:
        return not self.errors


# ---------------------------------------------------------------------------
# File reading
# ---------------------------------------------------------------------------

def check_file(path: Path) -> None:
    """Confirm the path points to a readable, non-empty CSV or JSON file."""
    if not path.exists():
        raise FileReadError(f"file not found: {path}")
    if not path.is_file():
        raise FileReadError(f"not a regular file: {path}")
    if path.suffix.lower() not in SUPPORTED_EXTENSIONS:
        raise FileReadError(
            f"unsupported file type '{path.suffix}' (use .csv or .json)"
        )
    if path.stat().st_size == 0:
        raise FileReadError("file is empty")


def read_csv_records(path: Path) -> List[Tuple[str, Dict[str, Any]]]:
    """Read CSV rows as (location, row) pairs, checking the header first."""
    try:
        # utf-8-sig silently strips a BOM that Excel often adds to CSV exports.
        with path.open(newline="", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            if not reader.fieldnames:
                raise FileReadError("CSV has no header row")

            # Normalize header names so " Amount " and "AMOUNT" both work.
            headers = [h.strip().lower() for h in reader.fieldnames]
            reader.fieldnames = headers

            missing = [c for c in REQUIRED_FIELDS if c not in headers]
            if missing:
                raise FileReadError(
                    f"missing required column(s): {', '.join(missing)}"
                )

            # Line 1 is the header, so the first data row is line 2.
            return [(f"line {n}", row) for n, row in enumerate(reader, start=2)]
    except UnicodeDecodeError as exc:
        raise FileReadError(f"file is not valid UTF-8 text: {exc}") from exc
    except csv.Error as exc:
        raise FileReadError(f"malformed CSV: {exc}") from exc


def read_json_records(path: Path) -> List[Tuple[str, Any]]:
    """Read a JSON array of transfer objects as (location, item) pairs."""
    try:
        with path.open(encoding="utf-8-sig") as f:
            data = json.load(f)
    except json.JSONDecodeError as exc:
        raise FileReadError(
            f"invalid JSON at line {exc.lineno}, column {exc.colno}: {exc.msg}"
        ) from exc
    except UnicodeDecodeError as exc:
        raise FileReadError(f"file is not valid UTF-8 text: {exc}") from exc

    if not isinstance(data, list):
        raise FileReadError("JSON root must be a list of transfer objects")

    return [(f"record {i}", item) for i, item in enumerate(data, start=1)]


def read_records(path: Path) -> List[Tuple[str, Any]]:
    """Dispatch to the correct reader based on the file extension."""
    if path.suffix.lower() == ".csv":
        return read_csv_records(path)
    return read_json_records(path)


# ---------------------------------------------------------------------------
# Validation
# ---------------------------------------------------------------------------

def validate_record(row: Any, seen_ids: Set[str]) -> Tuple[Optional[Transfer], Optional[str]]:
    """Validate one record. Returns (transfer, None) on success or (None, message)."""
    if not isinstance(row, dict):
        return None, "record is not a JSON object"

    # csv.DictReader stores extra values under the key None.
    if None in row:
        return None, "row has more values than the header has columns"

    for name in REQUIRED_FIELDS:
        value = row.get(name)
        if value is None or (isinstance(value, str) and not value.strip()):
            return None, f"missing required field '{name}'"

    # Drop optional fields that are null so build_transfer applies its defaults.
    cleaned = {k: v for k, v in row.items() if v is not None}

    try:
        transfer = build_transfer(cleaned)
    except (ValueError, KeyError, TypeError) as exc:
        return None, str(exc)

    if transfer.transfer_id in seen_ids:
        return None, f"duplicate transfer_id '{transfer.transfer_id}'"

    seen_ids.add(transfer.transfer_id)
    return transfer, None


def validate_file(path_str: str) -> ValidationReport:
    """Read and validate an entire file, collecting every record error."""
    path = Path(path_str)
    check_file(path)
    records = read_records(path)

    report = ValidationReport(source=str(path), records_read=len(records))
    seen_ids: Set[str] = set()

    for location, row in records:
        transfer, error = validate_record(row, seen_ids)
        if error:
            report.errors.append(RecordError(location, error))
        else:
            report.valid.append(transfer)

    return report


# ---------------------------------------------------------------------------
# Output and entry point
# ---------------------------------------------------------------------------

def print_report(report: ValidationReport) -> None:
    print(f"=== Validation report: {report.source} ===")
    print(f"Records read: {report.records_read}")
    print(f"Valid:        {len(report.valid)}")
    print(f"Invalid:      {len(report.errors)}")
    if report.errors:
        print("\nErrors:")
        for err in report.errors:
            print(f"  {err.location}: {err.message}")
    else:
        print("\nAll records passed validation.")


def main(argv: List[str]) -> int:
    if len(argv) != 2:
        print(__doc__)
        return 2
    try:
        report = validate_file(argv[1])
    except FileReadError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    print_report(report)
    return 0 if report.is_clean else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
