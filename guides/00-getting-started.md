# Getting started and adding a package

Create a Python 3.12 application, run it without activating an environment, and
add Rich as the project's first package from PyPI.

## 1. Initialize and run the project

Verify [`uv` is installed](https://docs.astral.sh/uv/getting-started/installation/),
then start from the directory where you keep projects:

```bash
uv --version
uv init --app --python 3.12 uv-python-tutorial
cd uv-python-tutorial
uv run python main.py
```

`uv init` creates:

- `.python-version` for the expected Python version
- `pyproject.toml` for project metadata and dependencies
- `README.md` as the project landing page
- `main.py` as the starter program

The first project command creates `.venv` and `uv.lock` lazily. `uv run` checks
that both are current, then runs inside the isolated environment. You do not
need to create or activate that environment yourself.

Before adding dependencies, make `main.py` ask for a name and print a welcome
message. Run it once to establish the plain-Python baseline.

## 2. Add Rich from PyPI

A **module** is Python code you import, a **package** is distributable Python
code, and **PyPI** is the public index where most packages are published. `pip`
is one installer; here, `uv add` records the package as a project dependency:

```bash
uv add rich
```

Rich now appears in `pyproject.toml`. `uv.lock` contains the exact resolved
dependency graph for reproducible installs. Commit both files and let `uv`
manage the lockfile—do not hand-edit it.

Replace `main.py` with a small Rich table:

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

Run it and inspect the dependency graph:

```bash
uv run python main.py
uv tree
```

Optional: demonstrate removal without dwelling on lockfile internals:

```bash
uv remove rich
uv add rich
```

Next, [build the DuckDB expense analyzer](01-building-duckdb.md).
