from __future__ import annotations

import argparse
from sensor_analyzer import (
    check_thresholds,
    load_sensor_data,
    parse_thresholds,
    summarize_columns,
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Analyze robotics sensor CSV data and report summary statistics."
    )
    parser.add_argument("csv_path", help="Path to the CSV file to analyze")
    parser.add_argument(
        "--threshold",
        action="append",
        default=[],
        help="Threshold in the format column=value. Can be used multiple times.",
    )
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    try:
        data = load_sensor_data(args.csv_path)
        summary = summarize_columns(data)
        thresholds = parse_thresholds(args.threshold)
        threshold_results = check_thresholds(data, thresholds)
    except Exception as exc:
        print(f"Error: {exc}")
        return 1

    row_count = int(next(iter(summary.values()))["count"])
    print("Robotics CSV Analysis")
    print("=" * 22)
    print(f"Rows analyzed: {row_count}")
    print()

    print("Column Statistics")
    print("-" * 17)
    for column, stats in summary.items():
        print(f"{column}:")
        print(f"  mean = {stats['mean']:.3f}")
        print(f"  min  = {stats['min']:.3f}")
        print(f"  max  = {stats['max']:.3f}")
        print(f"  std  = {stats['std']:.3f}")
        print()

    if threshold_results:
        print("Threshold Checks")
        print("-" * 16)
        for column, result in threshold_results.items():
            if not result["column_found"]:
                print(f"{column}: column not found in CSV data")
                continue
            status = "EXCEEDED" if result["exceeded"] else "OK"
            print(
                f"{column}: {status} (max={result['max']:.3f}, threshold={result['threshold']:.3f})"
            )

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
