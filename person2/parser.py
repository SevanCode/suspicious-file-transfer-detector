
import csv
import json
import sys
import logging
from collections import Counter, defaultdict
from dataclasses import dataclass, asdict
from datetime import datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Iterable, List, Dict, Any

logging.basicConfig(level=logging.WARNING, format="%(levelname)s: %(message)s")
logger = logging.getLogger(__name__)

VALID_STATUSES = {"pending", "completed", "failed", "reversed"}
VALID_METHODS = {"bank_transfer", "wire", "ach", "card", "crypto", "other"}
DATE_FORMATS = ("%Y-%m-%d", "%Y-%m-%d %H:%M:%S", "%Y-%m-%dT%H:%M:%S")


@dataclass(frozen=True)
class Transfer:
    """Definition of a single transfer record to be analyzed."""
    transfer_id: str
    timestamp: datetime
    sender: str
    receiver: str
    amount: Decimal
    currency: str          # ISO 4217 code, e.g. "USD"
    method: str            # one of VALID_METHODS
    status: str            # one of VALID_STATUSES

    def __post_init__(self):
        if not self.transfer_id:
            raise ValueError("transfer_id is required")
        if self.amount <= 0:
            raise ValueError(f"amount must be positive, got {self.amount}")
        if len(self.currency) != 3 or not self.currency.isalpha():
            raise ValueError(f"invalid currency code: {self.currency}")
        if self.status not in VALID_STATUSES:
            raise ValueError(f"invalid status: {self.status}")
        if self.method not in VALID_METHODS:
            raise ValueError(f"invalid method: {self.method}")

    def to_dict(self) -> Dict[str, Any]:
        d = asdict(self)
        d["timestamp"] = self.timestamp.isoformat()
        d["amount"] = str(self.amount)
        return d


def parse_timestamp(value: str) -> datetime:
    value = value.strip()
    for fmt in DATE_FORMATS:
        try:
            return datetime.strptime(value, fmt)
        except ValueError:
            continue
    raise ValueError(f"unrecognized timestamp: {value!r}")


def build_transfer(row: Dict[str, Any]) -> Transfer:
    """Convert a raw dictionary (from CSV or JSON) into a validated Transfer."""
    try:
        amount = Decimal(str(row["amount"]).strip())
    except (InvalidOperation, KeyError) as exc:
        raise ValueError(f"invalid amount: {row.get('amount')!r}") from exc

    return Transfer(
        transfer_id=str(row["transfer_id"]).strip(),
        timestamp=parse_timestamp(str(row["timestamp"])),
        sender=str(row["sender"]).strip(),
        receiver=str(row["receiver"]).strip(),
        amount=amount,
        currency=str(row["currency"]).strip().upper(),
        method=str(row.get("method", "other")).strip().lower(),
        status=str(row.get("status", "pending")).strip().lower(),
    )


def parse_csv(path: Path) -> List[Transfer]:
    transfers = []
    with path.open(newline="", encoding="utf-8") as f:
        for line_no, row in enumerate(csv.DictReader(f), start=2):
            try:
                transfers.append(build_transfer(row))
            except (ValueError, KeyError) as exc:
                logger.warning("CSV line %d skipped: %s", line_no, exc)
    return transfers


def parse_json(path: Path) -> List[Transfer]:
    with path.open(encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, list):
        raise ValueError("JSON input must be a list of transfer objects")
    transfers = []
    for idx, row in enumerate(data):
        try:
            transfers.append(build_transfer(row))
        except (ValueError, KeyError, TypeError) as exc:
            logger.warning("JSON item %d skipped: %s", idx, exc)
    return transfers


def load_transfers(path: str) -> List[Transfer]:
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(path)
    if p.suffix.lower() == ".csv":
        return parse_csv(p)
    if p.suffix.lower() == ".json":
        return parse_json(p)
    raise ValueError(f"unsupported file type: {p.suffix}")


def analyze(transfers: Iterable[Transfer]) -> Dict[str, Any]:
    """Compute summary statistics for a collection of transfers."""
    transfers = list(transfers)
    totals_by_currency: Dict[str, Decimal] = defaultdict(Decimal)
    status_counts = Counter()
    method_counts = Counter()
    receiver_counts = Counter()

    for t in transfers:
        status_counts[t.status] += 1
        method_counts[t.method] += 1
        receiver_counts[t.receiver] += 1
        if t.status == "completed":
            totals_by_currency[t.currency] += t.amount

    timestamps = [t.timestamp for t in transfers]
    return {
        "count": len(transfers),
        "completed_totals": dict(totals_by_currency),
        "by_status": dict(status_counts),
        "by_method": dict(method_counts),
        "top_receivers": receiver_counts.most_common(5),
        "date_range": (
            (min(timestamps).isoformat(), max(timestamps).isoformat())
            if timestamps else None
        ),
    }


def print_report(summary: Dict[str, Any]) -> None:
    print("=== Transfer Analysis ===")
    print(f"Total transfers: {summary['count']}")
    if summary["date_range"]:
        start, end = summary["date_range"]
        print(f"Date range: {start} to {end}")
    print("\nCompleted totals by currency:")
    for cur, total in summary["completed_totals"].items():
        print(f"  {cur}: {total:,.2f}")
    print("\nBy status:")
    for status, n in summary["by_status"].items():
        print(f"  {status}: {n}")
    print("\nBy method:")
    for method, n in summary["by_method"].items():
        print(f"  {method}: {n}")
    print("\nTop receivers:")
    for receiver, n in summary["top_receivers"]:
        print(f"  {receiver}: {n}")


def main(argv: List[str]) -> int:
    if len(argv) != 2:
        print(__doc__)
        return 1
    try:
        transfers = load_transfers(argv[1])
    except (FileNotFoundError, ValueError) as exc:
        logger.error("%s", exc)
        return 1
    if not transfers:
        logger.error("no valid transfers found")
        return 1
    print_report(analyze(transfers))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
