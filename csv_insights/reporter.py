import json
from pathlib import Path


def create_report(
    input_file: Path,
    row_count: int,
    statistics: dict[str, dict[str, float | int]],
) -> dict:
    """Create the complete report structure."""

    return {
        "source_file": str(input_file),
        "row_count": row_count,
        "numerical_column_count": len(statistics),
        "statistics": statistics,
    }


def print_report(report: dict) -> None:
    """Print a readable report in the terminal."""

    print("\nCSV DATA ANALYSIS REPORT")
    print("=" * 40)

    print(f"Source file: {report['source_file']}")
    print(f"Total rows: {report['row_count']}")
    print(
        f"Numerical columns: "
        f"{report['numerical_column_count']}"
    )

    for column_name, column_statistics in report["statistics"].items():
        print(f"\n{column_name}")
        print("-" * len(column_name))

        for statistic_name, value in column_statistics.items():
            readable_name = statistic_name.replace("_", " ").title()
            print(f"{readable_name}: {value}")


def save_report(report: dict, output_file: Path) -> None:
    """Save the report as a formatted JSON file."""

    output_file.parent.mkdir(parents=True, exist_ok=True)

    with output_file.open("w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)