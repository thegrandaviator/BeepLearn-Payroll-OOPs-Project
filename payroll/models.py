"""Employee class hierarchy.

Employee (abstract base)
 |- FullTime    monthly pay = annual salary / 12
 |- PartTime    monthly pay = hourly rate * hours
 |- Contractor  monthly pay = day rate * days, and overrides tax()

OOP concepts: inheritance, polymorphism (overridden methods), encapsulation
(private attributes exposed through validated properties).
"""
from abc import ABC, abstractmethod

from .exceptions import ValidationError


def _non_negative(value, label, maximum=None):
    """Convert value to a float and check it is within range."""
    try:
        number = float(value)
    except (TypeError, ValueError):
        raise ValidationError(f"{label} must be a number, got {value!r}")
    if number < 0:
        raise ValidationError(f"{label} cannot be negative, got {number:g}")
    if maximum is not None and number > maximum:
        raise ValidationError(f"{label} cannot exceed {maximum:g}, got {number:g}")
    return number


class Employee(ABC):
    ROLE = "Employee"
    TAX_RATE = 0.0

    def __init__(self, emp_id, name):
        emp_id = (emp_id or "").strip()
        name = (name or "").strip()
        if not emp_id:
            raise ValidationError("id cannot be empty")
        if not name:
            raise ValidationError("name cannot be empty")
        self._emp_id = emp_id
        self._name = name

    @property
    def emp_id(self):
        return self._emp_id

    @property
    def name(self):
        return self._name

    @abstractmethod
    def gross_pay(self):
        """Monthly pay before tax. Every subclass must implement this."""

    def tax(self):
        return round(self.gross_pay() * self.TAX_RATE, 2)

    def net_pay(self):
        return round(self.gross_pay() - self.tax(), 2)

    def __str__(self):
        return f"{self.ROLE} {self.name} ({self.emp_id})"


class FullTime(Employee):
    ROLE = "Full-time"
    TAX_RATE = 0.20

    def __init__(self, emp_id, name, annual_salary):
        super().__init__(emp_id, name)
        self.annual_salary = annual_salary

    @property
    def annual_salary(self):
        return self._annual_salary

    @annual_salary.setter
    def annual_salary(self, value):
        self._annual_salary = _non_negative(value, "annual salary")

    def gross_pay(self):
        return round(self._annual_salary / 12, 2)


class PartTime(Employee):
    ROLE = "Part-time"
    TAX_RATE = 0.12

    def __init__(self, emp_id, name, hourly_rate, hours):
        super().__init__(emp_id, name)
        self.hourly_rate = hourly_rate
        self.hours = hours

    @property
    def hourly_rate(self):
        return self._hourly_rate

    @hourly_rate.setter
    def hourly_rate(self, value):
        self._hourly_rate = _non_negative(value, "hourly rate")

    @property
    def hours(self):
        return self._hours

    @hours.setter
    def hours(self, value):
        self._hours = _non_negative(value, "hours", maximum=250)

    def gross_pay(self):
        return round(self._hourly_rate * self._hours, 2)


class Contractor(Employee):
    ROLE = "Contractor"

    def __init__(self, emp_id, name, day_rate, days):
        super().__init__(emp_id, name)
        self.day_rate = day_rate
        self.days = days

    @property
    def day_rate(self):
        return self._day_rate

    @day_rate.setter
    def day_rate(self, value):
        self._day_rate = _non_negative(value, "day rate")

    @property
    def days(self):
        return self._days

    @days.setter
    def days(self, value):
        self._days = _non_negative(value, "days", maximum=31)

    def gross_pay(self):
        return round(self._day_rate * self._days, 2)

    def tax(self):
        """Overridden: contractors pay their own tax, so nothing is withheld."""
        return 0.0
