from decimal import Decimal
from pathlib import Path

import duckdb
from rich.console import Console
from rich.table import Table


PROJECT_ROOT = Path(__file__).parent
CSV_PATH = PROJECT_ROOT / "data" / "expenses.csv"
DATABASE_PATH = PROJECT_ROOT / "data" / "expenses.duckdb"

CategoryTotal = tuple[str, Decimal]


def analyze_expenses(
    csv_path: Path = CSV_PATH,
    database_path: Path = DATABASE_PATH,
) -> list[CategoryTotal]:
    """Import the expense CSV and return category totals ordered by spend."""
    database_path.parent.mkdir(parents=True, exist_ok=True)

    with duckdb.connect(str(database_path)) as connection:
        connection.execute(
            """
            CREATE OR REPLACE TABLE expenses AS
            SELECT * FROM read_csv(?, header = true)
            """,
            [str(csv_path)],
        )
        rows = connection.execute(
            """
            SELECT category, CAST(SUM(amount) AS DECIMAL(12, 2)) AS total
            FROM expenses
            GROUP BY category
            ORDER BY total DESC, category
            """
        ).fetchall()

    return [(str(category), Decimal(str(total))) for category, total in rows]


def overall_total(category_totals: list[CategoryTotal]) -> Decimal:
    """Add the already-aggregated category totals."""
    return sum((amount for _, amount in category_totals), start=Decimal("0.00"))


def build_summary_table(category_totals: list[CategoryTotal]) -> Table:
    table = Table(title="Expenses by category")
    table.add_column("Category")
    table.add_column("Total", justify="right")

    for category, total in category_totals:
        table.add_row(category, f"${total:,.2f}")

    return table


def main() -> None:
    category_totals = analyze_expenses()
    total = overall_total(category_totals)
    highest_category = category_totals[0][0]

    console = Console()
    console.print(build_summary_table(category_totals))
    console.print(f"[bold]Overall total:[/bold] [green]${total:,.2f}[/green]")
    console.print(f"[bold]Highest-spend category:[/bold] {highest_category}")


if __name__ == "__main__":
    main()
