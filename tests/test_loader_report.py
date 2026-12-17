import pytest

from payroll.cli import main
from payroll.exceptions import DataFileError
from payroll.loader import load_employees
from payroll.models import Contractor, FullTime, PartTime
from payroll.report import build_report, write_report


def make_csv(tmp_path, text):
    path = tmp_path / "in.csv"
    path.write_text(text, encoding="utf-8")
    return path


GOOD = "id,name,type,amount,units\nE1,Asha,fulltime,120000,\nE2,Ben,parttime,25,80\nE3,Chen,contractor,200,15\n"


def test_loader_builds_correct_subclasses(tmp_path):
    employees, errors = load_employees(make_csv(tmp_path, GOOD))
    assert errors == []
    assert [type(e) for e in employees] == [FullTime, PartTime, Contractor]


def test_loader_collects_bad_rows_without_stopping(tmp_path):
    text = GOOD + "E4,,parttime,10,10\nE5,Eve,intern,1,1\nE1,Dup,fulltime,1,\n"
    employees, errors = load_employees(make_csv(tmp_path, text))
    assert len(employees) == 3
    assert len(errors) == 3
    assert "line 5" in errors[0]
    assert "duplicate" in errors[2]


def test_missing_file_raises(tmp_path):
    with pytest.raises(DataFileError):
        load_employees(tmp_path / "nope.csv")


def test_missing_columns_raises(tmp_path):
    with pytest.raises(DataFileError):
        load_employees(make_csv(tmp_path, "id,name\nE1,A\n"))


def test_report_contents(tmp_path):
    employees, _ = load_employees(make_csv(tmp_path, GOOD))
    text = build_report(employees)
    assert "Top earner: Asha (8,000.00)" in text
    assert "Grand net total" in text


def test_report_empty_list():
    assert build_report([]) == "No valid employees to report."


def test_write_report_creates_files(tmp_path):
    employees, _ = load_employees(make_csv(tmp_path, GOOD))
    txt, csv_file = write_report(employees, tmp_path / "out")
    assert txt.exists() and csv_file.exists()
    assert csv_file.read_text().splitlines()[0] == "id,name,role,gross,tax,net"


def test_cli_exit_codes(tmp_path):
    good = make_csv(tmp_path, GOOD)
    assert main([str(good), "--out", str(tmp_path / "o")]) == 0
    assert main([str(tmp_path / "missing.csv")]) == 1
    bad = tmp_path / "bad.csv"
    bad.write_text("id,name,type,amount,units\n,,x,,\n")
    assert main([str(bad), "--out", str(tmp_path / "o2")]) == 2
