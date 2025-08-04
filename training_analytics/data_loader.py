from pathlib import Path
from typing import Tuple

import pandas as pd


class DataNotFoundError(FileNotFoundError):
    """Raised when one of the expected data files is missing."""


EXPECTED_FILES = {
    "performance": "performance.csv",  # Expected columns: employee_id, pre_score, post_score
    "engagement": "engagement.csv",    # Expected columns: employee_id, sessions_attended, total_sessions, completion_rate (optional)
    "costs": "costs.csv",              # Expected columns: training_program_cost, benefit_estimate (optional)
}


def load_data(data_dir: str | Path) -> Tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Load training analytics data from *data_dir*.

    Parameters
    ----------
    data_dir: str | pathlib.Path
        Directory containing the CSV files defined in *EXPECTED_FILES*.

    Returns
    -------
    Tuple[pandas.DataFrame, pandas.DataFrame, pandas.DataFrame]
        *(performance_df, engagement_df, costs_df)* respectively.
    """
    data_path = Path(data_dir).expanduser().resolve()

    missing: list[str] = []
    datasets: dict[str, pd.DataFrame] = {}
    for key, filename in EXPECTED_FILES.items():
        file_path = data_path / filename
        if not file_path.is_file():
            missing.append(str(file_path))
        else:
            datasets[key] = pd.read_csv(file_path)

    if missing:
        raise DataNotFoundError(
            "One or more expected data files are missing: " + ", ".join(missing)
        )

    return datasets["performance"], datasets["engagement"], datasets["costs"]