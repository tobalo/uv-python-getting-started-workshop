from decimal import Decimal

from main import analyze_expenses, overall_total


def test_category_totals_are_ordered_by_spend(tmp_path):
    category_totals = analyze_expenses(database_path=tmp_path / "expenses.duckdb")

    assert [category for category, _ in category_totals] == [
        "Groceries",
        "Transport",
        "Dining",
        "Software",
    ]


def test_overall_total_matches_fixture_data(tmp_path):
    category_totals = analyze_expenses(database_path=tmp_path / "expenses.duckdb")

    assert overall_total(category_totals) == Decimal("210.72")
