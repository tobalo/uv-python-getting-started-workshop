from dataclasses import dataclass
from datetime import date
from decimal import Decimal
from pathlib import Path

import duckdb
from rich.console import Console
from rich.table import Table


PROJECT_ROOT = Path(__file__).parent
CSV_PATH = PROJECT_ROOT / "data" / "grocery_prices.csv"
DATABASE_PATH = PROJECT_ROOT / "data" / "inflation.duckdb"


@dataclass(frozen=True)
class InflationSummary:
    product: str
    unit: str
    store_count: int
    start_date: date
    end_date: date
    start_price: Decimal
    end_price: Decimal
    days: int
    total_percent: float
    annualized_percent: float
    daily_percent: float


def calculate_inflation_rates(
    start_price: Decimal,
    end_price: Decimal,
    days: int,
) -> tuple[float, float, float]:
    """Return total, annualized, and compounded daily percentage changes."""
    if start_price <= 0 or end_price <= 0:
        raise ValueError("Prices must be greater than zero.")
    if days <= 0:
        raise ValueError("The observation window must be at least one day.")

    price_ratio = float(end_price / start_price)
    total_percent = (price_ratio - 1) * 100
    daily_percent = (price_ratio ** (1 / days) - 1) * 100
    annualized_percent = (price_ratio ** (365.2425 / days) - 1) * 100
    return total_percent, annualized_percent, daily_percent


def analyze_inflation(
    csv_path: Path = CSV_PATH,
    database_path: Path = DATABASE_PATH,
) -> list[InflationSummary]:
    """Average five stores, then calculate each product's inflation rates."""
    database_path.parent.mkdir(parents=True, exist_ok=True)

    with duckdb.connect(str(database_path)) as connection:
        connection.execute(
            """
            CREATE OR REPLACE TABLE grocery_prices AS
            SELECT * FROM read_csv(?, header = true)
            """,
            [str(csv_path)],
        )
        rows = connection.execute(
            """
            WITH annual_prices AS (
                SELECT
                    observation_date,
                    product,
                    unit,
                    COUNT(DISTINCT store) AS store_count,
                    AVG(price_usd) AS average_price
                FROM grocery_prices
                GROUP BY observation_date, product, unit
            )
            SELECT
                product,
                unit,
                MIN(store_count) AS store_count,
                MIN(observation_date) AS start_date,
                MAX(observation_date) AS end_date,
                CAST(ARG_MIN(average_price, observation_date) AS DECIMAL(10, 4)),
                CAST(ARG_MAX(average_price, observation_date) AS DECIMAL(10, 4))
            FROM annual_prices
            GROUP BY product, unit
            ORDER BY product
            """
        ).fetchall()

    summaries = []
    for product, unit, stores, start, end, start_price, end_price in rows:
        days = (end - start).days
        total, annualized, daily = calculate_inflation_rates(
            Decimal(str(start_price)),
            Decimal(str(end_price)),
            days,
        )
        summaries.append(
            InflationSummary(
                product=str(product),
                unit=str(unit),
                store_count=int(stores),
                start_date=start,
                end_date=end,
                start_price=Decimal(str(start_price)),
                end_price=Decimal(str(end_price)),
                days=days,
                total_percent=total,
                annualized_percent=annualized,
                daily_percent=daily,
            )
        )

    return sorted(summaries, key=lambda summary: summary.total_percent, reverse=True)


def build_inflation_table(summaries: list[InflationSummary]) -> Table:
    table = Table(title="Five-year daily food inflation")
    table.add_column("Product")
    table.add_column("2021 avg", justify="right")
    table.add_column("2026 avg", justify="right")
    table.add_column("5-year", justify="right")
    table.add_column("Annual", justify="right")
    table.add_column("Daily", justify="right")

    for summary in summaries:
        table.add_row(
            summary.product,
            f"${summary.start_price:,.2f}",
            f"${summary.end_price:,.2f}",
            f"{summary.total_percent:+.2f}%",
            f"{summary.annualized_percent:+.2f}%",
            f"{summary.daily_percent:+.4f}%",
        )

    return table


def main() -> None:
    summaries = analyze_inflation()
    first = summaries[0]

    console = Console()
    console.print(build_inflation_table(summaries))
    console.print(
        f"[bold]Window:[/bold] {first.start_date} to {first.end_date} "
        f"([cyan]{first.days:,} days[/cyan])"
    )
    console.print(f"[dim]Average prices from {first.store_count} grocery stores.[/dim]")


if __name__ == "__main__":
    main()
