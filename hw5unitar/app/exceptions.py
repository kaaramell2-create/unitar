class BudgetError(Exception):
    """Base exception for the budget application."""


class DataFileError(BudgetError):
    """Raised when the data file is missing or cannot be read."""


class InvalidExpenseRowError(BudgetError):
    """Raised when a data row is invalid."""
