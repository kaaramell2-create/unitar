from app import config
from app.data_loader import load_expenses
from app.exceptions import BudgetError
from app.report import format_report
from app.services import calculate_budget_summary


def main() -> int:
    try:
        expenses, warnings = load_expenses(config.DATA_FILE)
        summary = calculate_budget_summary(expenses)
    except BudgetError as error:
        print(f"Data error: {error}")
        return 1
    except ValueError as error:
        print(f"Calculation error: {error}")
        return 1

    print(format_report(summary, warnings))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
