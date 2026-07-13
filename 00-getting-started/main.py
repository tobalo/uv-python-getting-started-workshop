from rich.console import Console
from rich.table import Table


def main() -> None:
    prices = [
        ("Roma tomatoes", "H-E-B", "$1.49/lb"),
        ("Campbell's soup", "Walmart", "$1.34/can"),
        ("Campbell's soup", "Kroger", "$1.49/can"),
    ]

    table = Table(title="Grocery price observations")
    table.add_column("Product")
    table.add_column("Store")
    table.add_column("Price", justify="right")

    for product, store, price in prices:
        table.add_row(product, store, price)

    Console().print(table)


if __name__ == "__main__":
    main()
