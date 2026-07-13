# Adding PyPI packages without pip commands

In this guide, you will add Rich as a project dependency and use it to display
expense data as a terminal table.

## Package, module, PyPI, and pip

These related terms describe different things:

- A **module** is Python code that you can import.
- A **package** is a distributable collection of Python code.
- **PyPI** is the public index where most Python packages are published.
- **pip** is one tool that installs Python packages.

People sometimes say “install a pip module.” More precisely, this project is
adding the Rich package from PyPI. `uv add` also records Rich as a dependency of
this project instead of only changing whichever environment happens to be
active.

## 1. Add Rich

From the repository root, run:

```bash
uv add rich
```

Now inspect `pyproject.toml`. Rich appears in `project.dependencies`. The
command also updates `uv.lock` with exact resolved versions for Rich and its
transitive dependencies.

Commit both files. Do not hand-edit `uv.lock`; `uv` manages it for you.

## 2. Build a terminal table

Replace `main.py` with:

```python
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
```

The expense rows remain ordinary Python data so the package-management change
is easy to see.

## 3. Run and inspect the environment

```bash
uv run python main.py
uv tree
```

`uv run` checks and uses the managed project environment. `uv tree` shows both
your direct Rich dependency and any packages it depends on.

For a quick demonstration of dependency removal, you can optionally run:

```bash
uv remove rich
uv add rich
```

Watch `pyproject.toml` and `uv.lock` change, but there is no need to compare
lockfile internals line by line.

Next, [build the DuckDB expense analyzer](02-building-duckdb.md).
