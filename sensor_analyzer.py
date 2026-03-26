from __future__ import annotations

import csv
import math
from pathlib import Path
from typing import Dict, List


def load_sensor_data(csv_path: str) -> Dict[str, List[float]]:
    path = Path(csv_path)
    if not path.exists():
        raise FileNotFoundError(f"CSV file not found: {csv_path}")

    with path.open(newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        if not reader.fieldnames:
            raise ValueError("CSV file must include a header row.")

        numeric_columns: Dict[str, List[float]] = {}
        for row in reader:
            for key, value in row.items():
                if key == "timestamp":
                    continue
                try:
                    numeric_value = float(value)
                except (TypeError, ValueError):
                    continue
                numeric_columns.setdefault(key, []).append(numeric_value)

    if not numeric_columns:
        raise ValueError("No numeric sensor columns were found in the CSV file.")

    return numeric_columns


def summarize_columns(data: Dict[str, List[float]]) -> Dict[str, Dict[str, float]]:
    summary: Dict[str, Dict[str, float]] = {}
    for column, values in data.items():
        if not values:
            continue
        mean_value = sum(values) / len(values)
        variance = sum((value - mean_value) ** 2 for value in values) / len(values)
        summary[column] = {
            "count": float(len(values)),
            "mean": mean_value,
            "min": min(values),
            "max": max(values),
            "std": math.sqrt(variance),
        }
    return summary


def parse_thresholds(threshold_args: List[str]) -> Dict[str, float]:
    thresholds: Dict[str, float] = {}
    for item in threshold_args:
        if "=" not in item:
            raise ValueError(
                f"Invalid threshold format: {item}. Use column=value, for example temperature=30"
            )
        column, raw_value = item.split("=", 1)
        column = column.strip()
        if not column:
            raise ValueError(f"Invalid threshold column name in: {item}")
        try:
            thresholds[column] = float(raw_value)
        except ValueError as exc:
            raise ValueError(f"Invalid threshold value in: {item}") from exc
    return thresholds


def check_thresholds(data: Dict[str, List[float]], thresholds: Dict[str, float]) -> Dict[str, Dict[str, float | bool]]:
    results: Dict[str, Dict[str, float | bool]] = {}
    for column, limit in thresholds.items():
        values = data.get(column)
        if values is None:
            results[column] = {
                "threshold": limit,
                "exceeded": False,
                "max": float("nan"),
                "column_found": False,
            }
            continue
        max_value = max(values)
        results[column] = {
            "threshold": limit,
            "exceeded": max_value > limit,
            "max": max_value,
            "column_found": True,
        }
    return results
