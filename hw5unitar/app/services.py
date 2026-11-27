from collections import defaultdict


def calculate_totals_by_category(expenses: list[dict]) -> dict[str, float]:
    totals: dict[str, float] = defaultdict(float)
    for item in expenses:
        totals[item["category"]] += item["amount"]
    return {
        category: round(total, 2)
        for category, total in sorted(totals.items(), key=lambda pair: pair[1], reverse=True)
    }


def calculate_budget_summary(expenses: list[dict]) -> dict:
    if not expenses:
        raise ValueError("No valid expense records available for calculation.")
    by_category = calculate_totals_by_category(expenses)
    total_spent = round(sum(item["amount"] for item in expenses), 2)
    average_expense = round(total_spent / len(expenses), 2)
    return {
        "valid_count": len(expenses),
        "total_spent": total_spent,
        "average_expense": average_expense,
        "by_category": by_category,
    }
