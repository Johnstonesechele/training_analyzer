from __future__ import annotations

import argparse
from pathlib import Path
import sys

from .data_loader import load_data
from .metrics import (
    calculate_engagement_metrics,
    calculate_performance_metrics,
    calculate_roi_metrics,
)
from .reporting import generate_html_report


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Analyze training effectiveness and generate a report.",
    )
    parser.add_argument(
        "data_dir",
        type=str,
        help="Path to directory containing CSV data files.",
    )
    parser.add_argument(
        "--output",
        "-o",
        default="training_report.html",
        help="Destination path for the generated HTML report.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> None:
    args = parse_args(argv)

    # --- Load Data
    try:
        performance_df, engagement_df, costs_df = load_data(args.data_dir)
    except FileNotFoundError as exc:
        print(f"Error: {exc}")
        sys.exit(1)

    # --- Compute Metrics
    perf_metrics = calculate_performance_metrics(performance_df)
    engagement_metrics = calculate_engagement_metrics(engagement_df)
    roi_metrics = calculate_roi_metrics(costs_df)

    metrics = {
        "performance": perf_metrics,
        "engagement": engagement_metrics,
        "roi": roi_metrics,
    }

    # --- Generate Report
    report_path = generate_html_report(metrics, args.output)
    print(f"Report generated at {report_path}")


if __name__ == "__main__":
    main()