import argparse
from pathlib import Path

from csv_insights.loader import load_csv
from csv_insights.analyser import analyze_data
from csv_insights.reporter import create_report, print_report, save_report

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

        statistics = analyze_data(
            column_names=numeric_columns,
            data=data,
        )

        report = create_report(
            input_file=args.input,
            row_count=row_count,
            statistics=statistics,
        )

        print_report(report)
        save_report(report, args.output)

        print(f"\nJSON report saved to: {args.output}")

    except (FileNotFoundError, ValueError, OSError) as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()