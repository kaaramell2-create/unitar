from pathlib import Path
import pandas as pd
import streamlit as st

from app.data_loader import load_expenses
from app.exceptions import BudgetError
from app.services import calculate_budget_summary

st.set_page_config(page_title="Аналіз домашнього бюджету", layout="wide")

st.title("Аналіз домашнього бюджету")
st.info(
    "Оберіть категорії витрат та мінімальну суму у бічній панелі зліва, "
    "щоб переглянути загальні показники, таблицю витрат і графік за категоріями."
)

DATA_FILE = Path(__file__).resolve().parent / "data" / "expenses.csv"

try:
    expenses, warnings = load_expenses(DATA_FILE)
    base_summary = calculate_budget_summary(expenses)
except BudgetError as error:
    st.error(f"Помилка даних: {error}")
    st.stop()
except (OSError, ValueError) as error:
    st.error(f"Помилка обробки: {error}")
    st.stop()

st.sidebar.header("Фільтри")
all_categories = list(base_summary["by_category"].keys())
selected_categories = st.sidebar.multiselect(
    "Категорії витрат",
    options=all_categories,
    default=all_categories,
)
min_amount = st.sidebar.number_input(
    "Мінімальна сума витрати",
    min_value=0.0,
    value=0.0,
    step=10.0,
)

filtered_expenses = [
    item
    for item in expenses
    if item["category"] in selected_categories and item["amount"] >= min_amount
]

if not filtered_expenses:
    st.warning("За обраними фільтрами записів не знайдено. Змініть категорії або зменште мінімальну суму.")
    st.stop()

summary = calculate_budget_summary(filtered_expenses)

col1, col2, col3 = st.columns(3)
col1.metric("Валідних записів", summary["valid_count"])
col2.metric("Загальні витрати", f"{summary['total_spent']:.2f}")
col3.metric("Середня витрата", f"{summary['average_expense']:.2f}")

st.subheader("Таблиця витрат")
df_expenses = pd.DataFrame(filtered_expenses)
st.dataframe(df_expenses, use_container_width=True)

st.subheader("Витрати за категоріями")
chart_df = pd.DataFrame(
    list(summary["by_category"].items()),
    columns=["Категорія", "Сума"],
).set_index("Категорія")
st.bar_chart(chart_df)

if warnings:
    with st.expander("Попередження під час читання CSV (пропущені рядки)"):
        for warning in warnings:
            st.write(f"- {warning}")