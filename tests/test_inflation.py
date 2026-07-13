from decimal import Decimal

import pytest

from main import analyze_inflation, calculate_inflation_rates


def test_summaries_cover_five_stores_and_five_years(tmp_path):
    summaries = analyze_inflation(database_path=tmp_path / "inflation.duckdb")

    assert {summary.product for summary in summaries} == {
        "Campbell's tomato soup",
        "Roma tomatoes",
    }
    assert all(summary.store_count == 5 for summary in summaries)
    assert all(summary.days == 1_826 for summary in summaries)


def test_daily_rate_compounds_to_total_inflation():
    total, _, daily = calculate_inflation_rates(
        Decimal("1.00"),
        Decimal("1.50"),
        1_826,
    )

    compounded_total = ((1 + daily / 100) ** 1_826 - 1) * 100
    assert total == pytest.approx(50.0)
    assert compounded_total == pytest.approx(total)


def test_products_are_ordered_by_five_year_inflation(tmp_path):
    summaries = analyze_inflation(database_path=tmp_path / "inflation.duckdb")

    assert [summary.product for summary in summaries] == [
        "Roma tomatoes",
        "Campbell's tomato soup",
    ]
    assert summaries[0].total_percent > summaries[1].total_percent
