"""Command line entry point."""
import argparse
import sys

from .exceptions import DataFileError
from .loader import load_employees
from .report import build_report, write_report


def main(argv=None):
    parser = argparse.ArgumentParser(description="Generate a payroll report from a CSV file.")
    parser.add_argument("input", help="path to the employees CSV")
    parser.add_argument("--out", default="output", help="folder for report files (default: output)")
    args = parser.parse_args(argv)

    try:
        employees, errors = load_employees(args.input)
    except DataFileError as err:
        print(f"Error: {err}", file=sys.stderr)
        return 1

    if errors:
        print(f"Skipped {len(errors)} invalid row(s):")
        for message in errors:
            print(f"  - {message}")
        print()

    print(build_report(employees))
    if not employees:
        return 2

    try:
        txt_path, csv_path = write_report(employees, args.out)
    except OSError as err:
        print(f"Error: could not write report: {err}", file=sys.stderr)
        return 1
    print(f"\nSaved: {txt_path} and {csv_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
