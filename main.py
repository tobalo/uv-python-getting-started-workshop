from rich.console import Console
from rich.table import Table


def main():
    expenses = [
        ("H-E-B", "Groceries", 84.32),
        ("GitHub", "Software", 4.00),
        ("Shell", "Transport", 41.18),
    ]

    table = Table(title="Recent expenses")
    table.add_column("Merchant")
    table.add_column("Category")
    table.add_column("Amount", justify="right")

    for merchant, category, amount in expenses:
        table.add_row(merchant, category, f"${amount:,.2f}")

    Console().print(table)


if __name__ == "__main__":
    main()
