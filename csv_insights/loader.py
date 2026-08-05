import csv
from pathlib import Path

import numpy as np

"""Load numerical columns from a CSV file.

    Returns:
        numeric_columns: Names of columns containing numerical data.
        data: NumPy matrix containing the numerical values.
        row_count: Total number of dataset rows.
    """

def load_csv(file_path: Path) -> tuple[list[str], np.ndarray, int]:

    if not file_path.exists():
        raise FileNotFoundError(f"Input file not found: {file_path}")

    if file_path.suffix.lower() != ".csv":
        raise ValueError("The input file must have a .csv extension.")

    with file_path.open("r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        if reader.fieldnames is None:
            raise ValueError("The CSV file does not contain column headers.")

        rows = list(reader)
        column_names = reader.fieldnames

    if not rows:
        raise ValueError("The CSV file contains no data rows.")

    numeric_columns = []

    for column in column_names:
        try:
            for row in rows:
                float(row[column])
        except (TypeError, ValueError):
            continue

        numeric_columns.append(column)

    if not numeric_columns:
        raise ValueError("The CSV file contains no numerical columns.")

    data = np.array(
        [
            [float(row[column]) for column in numeric_columns]
            for row in rows
        ],
        dtype=float,
    )

    return numeric_columns, data, len(rows)