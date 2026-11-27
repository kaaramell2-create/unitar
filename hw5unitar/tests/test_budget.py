from pathlib import Path
import pytest
from app.data_loader import load_expenses
from app.exceptions import BudgetError
from app.services import calculate_budget_summary, calculate_totals_by_category

def test_calculate_totals_by_category_sorted():
    items = [{"category": "Transport", "amount": 60.0}, {"category": "Groceries", "amount": 200.0}, {"category": "Groceries", "amount": 83.5}]
    assert calculate_totals_by_category(items) == {"Groceries": 283.5, "Transport": 60.0}

def test_calculate_budget_summary_values():
    items = [{"category": "Groceries", "amount": 100.0}, {"category": "Internet", "amount": 50.0}]
    summary = calculate_budget_summary(items)
    assert summary["valid_count"] == 2 and summary["total_spent"] == 150.0 and summary["average_expense"] == 75.0

def test_calculate_budget_summary_empty_raises():
    with pytest.raises(ValueError):
        calculate_budget_summary([])

def test_load_expenses_missing_file_raises():
    with pytest.raises(BudgetError):
        load_expenses(Path("data/non_existent_file.csv"))
