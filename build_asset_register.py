#!/usr/bin/env python3
"""Rebuild asset_register.csv and run validation for Task 01."""
import csv
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
INPUT = ROOT / "input_practice_data.csv"
OUTPUT = ROOT / "asset_register_rebuilt.csv"
REQUIRED = ["event_id", "asset", "service", "severity", "event_type", "decision"]
SEVERITIES = {"low", "medium", "high"}
DECISIONS = {"allow", "deny", "review"}

def load(path):
    with path.open(newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))

def validate(records):
    if not records:
        return False, "Rejected: input is empty or missing."
    if not set(REQUIRED).issubset(records[0]):
        return False, "Rejected: required columns are missing."
    for i, row in enumerate(records, 1):
        if not row.get("event_id") or not row.get("asset"):
            return False, f"Rejected: required identifier missing at data row {i}."
        if row.get("severity") not in SEVERITIES:
            return False, f"Rejected: invalid severity '{row.get('severity')}' at data row {i}."
        if row.get("decision") not in DECISIONS:
            return False, f"Rejected: invalid decision '{row.get('decision')}' at data row {i}."
    return True, f"Accepted: {len(records)} records; {len({r['asset'] for r in records})} unique assets."

def main():
    records = load(INPUT)
    passed, message = validate(records)
    if not passed:
        raise SystemExit(message)
    grouped = defaultdict(list)
    for row in records:
        grouped[row["asset"]].append(row)
    header = ["asset_id", "owner", "event_record_count", "services_observed",
              "severities_observed", "event_types_observed", "decisions_observed", "notes"]
    with OUTPUT.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        for asset in sorted(grouped):
            items = grouped[asset]
            vals = lambda key: "; ".join(sorted({x[key] for x in items}))
            writer.writerow([asset, "Not supplied", len(items), vals("service"),
                vals("severity"), vals("event_type"), vals("decision"),
                "Fictional practice asset; owner not present in supplied data"])
    print(message)
    print(f"Created: {OUTPUT.name}")

if __name__ == "__main__":
    main()
