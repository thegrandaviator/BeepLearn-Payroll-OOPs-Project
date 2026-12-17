import pytest

from payroll.exceptions import ValidationError
from payroll.models import Contractor, Employee, FullTime, PartTime


def test_fulltime_pay_and_tax():
    e = FullTime("E1", "Asha", 120000)
    assert e.gross_pay() == 10000
    assert e.tax() == 2000
    assert e.net_pay() == 8000


def test_parttime_pay():
    e = PartTime("E2", "Ben", 25, 80)
    assert e.gross_pay() == 2000
    assert e.net_pay() == 1760


def test_contractor_overrides_tax():
    e = Contractor("E3", "Chen", 200, 15)
    assert e.gross_pay() == 3000
    assert e.tax() == 0
    assert e.net_pay() == 3000


def test_polymorphism_same_call_different_result():
    staff = [FullTime("1", "A", 120000), PartTime("2", "B", 10, 100), Contractor("3", "C", 100, 10)]
    assert [e.gross_pay() for e in staff] == [10000, 1000, 1000]
    assert all(isinstance(e, Employee) for e in staff)


def test_base_class_is_abstract():
    with pytest.raises(TypeError):
        Employee("E", "Nobody")


@pytest.mark.parametrize(
    "build",
    [
        lambda: FullTime("", "A", 1000),
        lambda: FullTime("E1", "  ", 1000),
        lambda: FullTime("E1", "A", -1),
        lambda: PartTime("E1", "A", "abc", 10),
        lambda: PartTime("E1", "A", 10, 999),
        lambda: Contractor("E1", "A", 100, 40),
    ],
)
def test_invalid_values_rejected(build):
    with pytest.raises(ValidationError):
        build()


def test_setter_validates_after_creation():
    e = FullTime("E1", "A", 1000)
    with pytest.raises(ValidationError):
        e.annual_salary = -5
    assert e.annual_salary == 1000


def test_str_includes_role_name_id():
    assert str(PartTime("E2", "Ben", 1, 1)) == "Part-time Ben (E2)"
