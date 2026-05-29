#!/usr/bin/env python3
"""Score supply-chain bottleneck nodes from CSV.

Required columns:
node,demand_acceleration,supply_inelasticity,expansion_lag,
supplier_concentration,qualification_difficulty,technical_difficulty,
pricing_power,capital_intensity

Scores are 1-5. Output is CSV to stdout or --output.
"""
from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path
from typing import Dict, Iterable, List

WEIGHTS = {
    "demand_acceleration": 0.18,
    "supply_inelasticity": 0.18,
    "expansion_lag": 0.14,
    "supplier_concentration": 0.14,
    "qualification_difficulty": 0.12,
    "technical_difficulty": 0.10,
    "pricing_power": 0.08,
    "capital_intensity": 0.06,
}
REQUIRED_COLUMNS = ["node", *WEIGHTS.keys()]


def parse_score(value: str, column: str, row_number: int) -> float:
    try:
        score = float(value)
    except ValueError as exc:
        raise ValueError(f"Row {row_number}: {column} must be numeric") from exc
    if not 1 <= score <= 5:
        raise ValueError(f"Row {row_number}: {column} must be 1-5, got {score}")
    return score


def rating(score: float) -> str:
    if score >= 85:
        return "Severe chokepoint"
    if score >= 70:
        return "Strong bottleneck"
    if score >= 55:
        return "Moderate bottleneck"
    if score >= 40:
        return "Related / elastic"
    return "Not a bottleneck"


def score_row(row: Dict[str, str], row_number: int) -> Dict[str, str]:
    weighted_sum = sum(parse_score(row.get(col, ""), col, row_number) * weight for col, weight in WEIGHTS.items())
    score = 100 * weighted_sum / 5
    result = dict(row)
    result["bottleneck_pressure_score"] = f"{score:.1f}"
    result["rating"] = rating(score)
    return result


def read_rows(path: Path) -> List[Dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames:
            raise ValueError("Input CSV has no header row")
        missing = [col for col in REQUIRED_COLUMNS if col not in reader.fieldnames]
        if missing:
            raise ValueError(f"Missing required columns: {', '.join(missing)}")
        rows = [score_row(row, i + 2) for i, row in enumerate(reader)]
    rows.sort(key=lambda row: float(row["bottleneck_pressure_score"]), reverse=True)
    return rows


def write_rows(rows: Iterable[Dict[str, str]], output: Path | None) -> None:
    rows = list(rows)
    if not rows:
        print("No rows found", file=sys.stderr)
        return
    fieldnames = list(rows[0].keys())
    if output:
        with output.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(rows)
        print(f"Wrote {len(rows)} rows to {output}")
    else:
        writer = csv.DictWriter(sys.stdout, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def main() -> int:
    parser = argparse.ArgumentParser(description="Score supply-chain bottleneck nodes.")
    parser.add_argument("csv_path", type=Path)
    parser.add_argument("--output", "-o", type=Path)
    args = parser.parse_args()
    try:
        write_rows(read_rows(args.csv_path), args.output)
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
