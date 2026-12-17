"""Custom exceptions so callers can handle each failure type separately."""


class PayrollError(Exception):
    """Base class for every error raised by this app."""


class ValidationError(PayrollError):
    """A single value (or row) is invalid."""


class DataFileError(PayrollError):
    """The input file is missing, unreadable, or has the wrong columns."""
