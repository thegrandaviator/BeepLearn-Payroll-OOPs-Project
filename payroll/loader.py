"""Read employees from a CSV file, validating every row."""
import csv
from pathlib import Path

from .exceptions import DataFileError, ValidationError
from .models import Contractor, FullTime, PartTime

REQUIRED_COLUMNS = {"id", "name", "type", "amount", "units"}

# Maps the "type" column to a function that builds the right subclass.
BUILDERS = {
    "fulltime": lambda r: FullTime(r["id"], r["name"], r["amount"]),
    "parttime": lambda r: PartTime(r["id"], r["name"], r["amount"], r["units"]),
    "contractor": lambda r: Contractor(r["id"], r["name"], r["amount"], r["units"]),
}


def load_employees(path):
    """Return (employees, errors). Bad rows are reported, not fatal.

    Raises DataFileError if the file itself cannot be used.
    """
    employees, errors, seen_ids = [], [], set()
    try:
        with Path(path).open(newline="", encoding="utf-8") as handle:
            reader = csv.DictReader(handle)
            missing = REQUIRED_COLUMNS - set(reader.fieldnames or [])
            if missing:
                raise DataFileError(f"missing columns: {', '.join(sorted(missing))}")
            for line, row in enumerate(reader, start=2):  # line 1 is the header
                try:
                    employee = _build(row)
                    if employee.emp_id in seen_ids:
                        raise ValidationError(f"duplicate id {employee.emp_id!r}")
                    seen_ids.add(employee.emp_id)
                    employees.append(employee)
                except ValidationError as err:
                    errors.append(f"line {line}: {err}")
    except FileNotFoundError:
        raise DataFileError(f"file not found: {path}")
    except (PermissionError, IsADirectoryError):
        raise DataFileError(f"cannot read file: {path}")
    except UnicodeDecodeError:
        raise DataFileError(f"file is not valid UTF-8 text: {path}")
    except csv.Error as err:
        raise DataFileError(f"malformed CSV: {err}")
    return employees, errors


def _build(row):
    kind = (row.get("type") or "").strip().lower()
    if kind not in BUILDERS:
        raise ValidationError(f"unknown type {row.get('type')!r}")
    return BUILDERS[kind](row)
