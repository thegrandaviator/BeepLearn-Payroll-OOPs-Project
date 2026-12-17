# 3-Minute Walkthrough Script

Record your screen with the repo open in your editor and a terminal beside it. Target times are in brackets.

## 1. Intro [0:00 - 0:20]
"This is a payroll report app. It reads employees from a CSV file, validates them, calculates monthly pay for three employee types, and generates a report. It covers OOP, file input, error handling, automation and tests."

Show the folder structure in the editor.

## 2. OOP design [0:20 - 1:10]
Open `payroll/models.py`.
- "`Employee` is an abstract base class. It holds the shared data and the shared `net_pay()` method."
- "`FullTime`, `PartTime` and `Contractor` inherit from it. Each implements `gross_pay()` its own way. That is polymorphism."
- Scroll to `Contractor.tax()`: "This overrides the base method, because contractors pay their own tax."
- Point at a property setter: "Attributes are private and the setters validate values. That is encapsulation."

## 3. Data input and validation [1:10 - 1:50]
Open `payroll/loader.py`.
- "The loader reads the CSV and builds the right subclass for each row."
- "A bad row raises `ValidationError`. The loader records the line number and carries on, so one bad row does not stop the run."
- "A missing file or wrong columns raises `DataFileError`."

## 4. Live demo [1:50 - 2:35]
In the terminal:
1. `python -m payroll data/employees.csv` and show the report and the saved files.
2. `python -m payroll data/bad_employees.csv` and show the skipped rows with line numbers.
3. `python -m payroll data/nope.csv` and show the clean error message.

## 5. Tests and wrap-up [2:35 - 3:00]
Run `python -m pytest -v` and show 21 passing tests.
"Tests cover pay calculations, polymorphism, validation, the loader, the report and the CLI exit codes. The README has setup steps and screenshots. Thanks for watching."
