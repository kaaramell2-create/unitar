import csv
from pathlib import Path

from app.exceptions import DataFileError, InvalidExpenseRowError


def parse_expense_row(row: dict[str, str], line_number: int) -> dict:
    try:
        raw_category = row["category"]
        raw_amount = row["amount"]
    except KeyError as error:
        raise InvalidExpenseRowError(f"line {line_number}: missing column {error}") from error

    category = raw_category.strip() if raw_category is not None else ""
    if not category:
        raise InvalidExpenseRowError(f"line {line_number}: empty category")

    amount_text = raw_amount.strip() if raw_amount is not None else ""
    if not amount_text:
        raise InvalidExpenseRowError(f"line {line_number}: empty amount")

    try:
        amount = float(amount_text)
    except ValueError as error:
        raise InvalidExpenseRowError(f"line {line_number}: invalid amount {amount_text!r}") from error

    if amount <= 0:
        raise InvalidExpenseRowError(f"line {line_number}: amount must be positive, got {amount}")

    return {"category": category, "amount": round(amount, 2)}


def load_expenses(file_path: Path) -> tuple[list[dict], list[str]]:
    try:
        with file_path.open(mode="r", encoding="utf-8", newline="") as csv_file:
            reader = csv.DictReader(csv_file)
            if reader.fieldnames is None:
                raise DataFileError(f"Empty CSV file: {file_path}")
            raw_rows = list(reader)
    except FileNotFoundError as error:
        raise DataFileError(f"Data file not found: {file_path}") from error
    except OSError as error:
        raise DataFileError(f"Could not read file {file_path}: {error}") from error

    valid_expenses: list[dict] = []
    warnings: list[str] = []

    for line_number, row in enumerate(raw_rows, start=2):
        try:
            expense = parse_expense_row(row, line_number)
        except InvalidExpenseRowError as error:
            warnings.append(str(error))
        else:
            valid_expenses.append(expense)

    return valid_expenses, warnings
