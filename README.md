# Payroll Report App

A small Python command line app that reads employees from a CSV file, validates every row, calculates monthly pay for three employee types, and generates a report.

## Features

- **OOP design:** an abstract `Employee` base class with three subclasses (`FullTime`, `PartTime`, `Contractor`)
- **File input:** employees are loaded from a CSV file
- **Error handling and validation:** bad rows are reported with line numbers and skipped, and file problems are handled cleanly
- **Automation:** one command produces `report.txt` and `payroll.csv`
- **Tests:** 21 pytest tests

## OOP concepts used

| Concept | Where |
|---|---|
| Inheritance | `FullTime`, `PartTime`, `Contractor` extend `Employee` (`payroll/models.py`) |
| Polymorphism | Each subclass implements `gross_pay()` differently, and `Contractor` overrides `tax()`. The report calls the same methods on every employee without checking its type. |
| Encapsulation | Attributes are private (`_annual_salary`) and exposed through properties whose setters validate values |
| Abstraction | `Employee` is an abstract class, so it cannot be instantiated directly |

## Project structure

```
payroll-app/
  payroll/
    models.py       # Employee class hierarchy
    loader.py       # CSV reading and row validation
    report.py       # report generation (text + CSV)
    cli.py          # command line interface
    exceptions.py   # PayrollError, ValidationError, DataFileError
    __main__.py     # enables: python -m payroll
  data/
    employees.csv       # valid sample data
    bad_employees.csv   # sample with every kind of error
  tests/
  docs/
    screenshots/
    WALKTHROUGH.md
```

## Setup

Requires Python 3.8 or newer.

```
git clone <your-repo-url>
cd payroll-app
pip install -r requirements.txt   # only needed for the tests
```

## Run

```
python -m payroll data/employees.csv
python -m payroll data/bad_employees.csv      # shows validation errors
python -m payroll data/employees.csv --out my_reports
```

Output files are written to `output/` by default: `report.txt` and `payroll.csv`.

Exit codes: `0` success, `1` file problem, `2` no valid employees found.

## Input format

```
id,name,type,amount,units
E001,Asha Rao,fulltime,960000,        # amount = annual salary
E002,Ben Carter,parttime,25,80        # amount = hourly rate, units = hours
E003,Chen Wei,contractor,200,15       # amount = day rate, units = days
```

## Pay rules

| Type | Gross (monthly) | Tax |
|---|---|---|
| Full-time | annual salary / 12 | 20% |
| Part-time | hourly rate x hours | 12% |
| Contractor | day rate x days | 0% (overridden) |

## Validation rules

- id and name cannot be empty, and ids must be unique
- type must be `fulltime`, `parttime` or `contractor`
- amounts must be numbers and cannot be negative
- part-time hours cannot exceed 250, and contractor days cannot exceed 31

## Tests

```
python -m pytest -v
```

## Screenshots

**Sample run**

![Sample run](docs/screenshots/1_sample_run.png)

**Validation errors (bad rows skipped, valid rows still processed)**

![Validation errors](docs/screenshots/2_validation_errors.png)

**Missing file handled cleanly**

![Missing file](docs/screenshots/3_missing_file.png)

**Tests passing**

![Tests](docs/screenshots/4_tests_passing.png)

## Ideas for next steps

- Add a `Manager` subclass with a bonus
- Add JSON input or an API data source
- Add a `--format html` report option
