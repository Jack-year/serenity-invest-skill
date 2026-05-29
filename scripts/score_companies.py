#!/usr/bin/env python3
"""Score company opportunity candidates from CSV.

Required columns:
company,ticker,node,node_quality_scaled_1_to_5,revenue_exposure,
evidence_quality,awareness_gap,operating_leverage,financial_quality,
liquidity_fit,risk_penalty

Scores are 1-5 except risk_penalty, which is 0-25.
"""
from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path
from typing import Dict, Iterable, List

WEIGHTS = {
    "node_quality_scaled_1_to_5": 0.25,
    "revenue_exposure": 0.20,
    "evidence_quality": 0.18,
    "awareness_gap": 0.14,
    "operating_leverage": 0.10,
    "financial_quality": 0.08,
    "liquidity_fit": 0.05,
}
REQUIRED_COLUMNS = ["company", "ticker", "node", *WEIGHTS.keys(), "risk_penalty"]


def parse_score(value: str, column: str, row_number: int) -> float:
    try:
        score = float(value)
    except ValueError as exc:
        raise ValueError(f"Row {row_number}: {column} must be numeric") from exc
    if column == "risk_penalty":
        if not 0 <= score <= 25:
            raise ValueError(f"Row {row_number}: risk_penalty must be 0-25, got {score}")
    elif not 1 <= score <= 5:
        raise ValueError(f"Row {row_number}: {column} must be 1-5, got {score}")
    return score


def rating(score: float) -> str:
    if score >= 85:
        return "A - high-priority research candidate"
    if score >= 70:
        return "B - watchlist candidate"
    if score >= 55:
        return "C - relevant but needs proof"
    if score >= 40:
        return "D - weak or crowded"
    return "Exclude"


def score_row(row: Dict[str, str], row_number: int) -> Dict[str, str]:
    weighted_sum = sum(parse_score(row.get(col, ""), col, row_number) * weight for col, weight in WEIGHTS.items())
    risk_penalty = parse_score(row.get("risk_penalty", "0"), "risk_penalty", row_number)
    score = max(0.0, 100 * weighted_sum / 5 - risk_penalty)
    result = dict(row)
    result["company_opportunity_score"] = f"{score:.1f}"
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
    rows.sort(key=lambda row: float(row["company_opportunity_score"]), reverse=True)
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
    parser = argparse.ArgumentParser(description="Score company opportunity candidates.")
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
