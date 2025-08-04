from __future__ import annotations

from typing import Any, Dict

import pandas as pd


# ---------------------------------------------------------------------------
# Performance Metrics
# ---------------------------------------------------------------------------

def calculate_performance_metrics(perf_df: pd.DataFrame) -> Dict[str, float]:
    """Compute aggregate performance metrics.

    Expected columns in *perf_df*:
        employee_id, pre_score, post_score
    """
    df = perf_df.copy()

    if {"pre_score", "post_score"}.issubset(df.columns):
        df["improvement"] = df["post_score"] - df["pre_score"]
        avg_pre = df["pre_score"].mean()
        avg_post = df["post_score"].mean()
        avg_improvement = df["improvement"].mean()
        improvement_pct = (avg_improvement / avg_pre) * 100 if avg_pre else 0.0
    else:
        raise KeyError("Input dataframe must contain 'pre_score' and 'post_score' columns")

    return {
        "average_pre_score": round(avg_pre, 2),
        "average_post_score": round(avg_post, 2),
        "average_score_improvement": round(avg_improvement, 2),
        "improvement_percentage": round(improvement_pct, 2),
    }


# ---------------------------------------------------------------------------
# Engagement Metrics
# ---------------------------------------------------------------------------

def calculate_engagement_metrics(engagement_df: pd.DataFrame) -> Dict[str, float]:
    """Compute engagement-related metrics.

    Expected columns in *engagement_df*:
        employee_id, sessions_attended, total_sessions, completion_rate(optional)
    """
    df = engagement_df.copy()

    if {"sessions_attended", "total_sessions"}.issubset(df.columns):
        attendance_rates = df["sessions_attended"] / df["total_sessions"].replace(0, pd.NA)
        avg_attendance_rate = attendance_rates.mean()
    else:
        raise KeyError("Input dataframe must contain 'sessions_attended' and 'total_sessions' columns")

    avg_completion_rate: float | None = None
    if "completion_rate" in df.columns:
        avg_completion_rate = df["completion_rate"].mean()

    metrics: Dict[str, Any] = {
        "average_attendance_rate": round(avg_attendance_rate * 100, 2),
    }
    if avg_completion_rate is not None:
        metrics["average_completion_rate"] = round(avg_completion_rate * 100, 2)

    return metrics


# ---------------------------------------------------------------------------
# ROI Metrics
# ---------------------------------------------------------------------------

def calculate_roi_metrics(costs_df: pd.DataFrame) -> Dict[str, float]:
    """Compute Return on Investment (ROI) metrics.

    Expected columns in *costs_df*:
        training_program_cost, benefit_estimate

    ROI is calculated as: (benefit_estimate - training_program_cost) / training_program_cost
    """
    df = costs_df.copy()

    if {"training_program_cost", "benefit_estimate"}.issubset(df.columns):
        total_cost = df["training_program_cost"].sum()
        total_benefit = df["benefit_estimate"].sum()
    else:
        raise KeyError("Input dataframe must contain 'training_program_cost' and 'benefit_estimate' columns")

    if total_cost == 0:
        raise ZeroDivisionError("Total training cost cannot be zero when calculating ROI.")

    roi_value = (total_benefit - total_cost) / total_cost

    return {
        "total_training_cost": round(total_cost, 2),
        "total_benefit": round(total_benefit, 2),
        "roi": round(roi_value * 100, 2),  # Percentage ROI
    }