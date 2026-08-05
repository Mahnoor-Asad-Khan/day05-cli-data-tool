import argparse
from pathlib import Path

from csv_insights.loader import load_csv

def parse_arguments() -> argparse.Namespace:
    #Read command-line arguments supplied by the user.

    parser = argparse.ArgumentParser(
        description="Analyze numerical columns from a CSV dataset."
    )

    parser.add_argument(
        "--input",
        type=Path,
        required=True,
        help="Path to the input CSV file.",
    )

    parser.add_argument(
        "--output",
        type=Path,
        default=Path("output/report.json"),
        help="Path where the JSON report will be saved.",
    )

    return parser.parse_args()


def main() -> None:
    args = parse_arguments()

    try:
        numeric_columns, data, row_count = load_csv(args.input)

        print("Input file:", args.input)
        print("Output file:", args.output)

        print("\nDataset loaded successfully")
        print("Total rows:", row_count)
        print("Numerical columns:", numeric_columns)
        print("Data shape:", data.shape)

        print("\nFirst three numerical rows:")
        print(data[:3])

    except (FileNotFoundError, ValueError) as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()