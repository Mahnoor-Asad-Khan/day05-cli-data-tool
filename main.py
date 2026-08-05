import argparse
from pathlib import Path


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

    print("Input file:", args.input)
    print("Output file:", args.output)


if __name__ == "__main__":
    main()