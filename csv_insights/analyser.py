import numpy as np


def analyze_data(
    column_names: list[str],
    data: np.ndarray,
) -> dict[str, dict[str, float | int]]:
    """Calculate descriptive statistics for each numerical column."""

    statistics: dict[str, dict[str, float | int]] = {}

    for column_index, column_name in enumerate(column_names):
        column_data = data[:, column_index]

        statistics[column_name] = {
            "count": int(column_data.size),
            "mean": round(float(column_data.mean()), 3),
            "median": round(float(np.median(column_data)), 3),
            "minimum": round(float(column_data.min()), 3),
            "maximum": round(float(column_data.max()), 3),
            "standard_deviation": round(float(column_data.std()), 3),
        }

    return statistics