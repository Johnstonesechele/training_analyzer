"""
Training Analytics Tool package.
Provides utilities for loading data, computing metrics, and generating reports
related to training program effectiveness.
"""

from .data_loader import load_data
from .metrics import (
    calculate_performance_metrics,
    calculate_engagement_metrics,
    calculate_roi_metrics,
)
from .reporting import generate_html_report

__all__ = [
    "load_data",
    "calculate_performance_metrics",
    "calculate_engagement_metrics",
    "calculate_roi_metrics",
    "generate_html_report",
]