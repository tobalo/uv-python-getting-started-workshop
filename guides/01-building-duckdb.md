# Building a local expense analyzer with DuckDB

Add a second runtime dependency, import a CSV into a local analytical database,
summarize it with SQL, and add development tools.

## 1. Add DuckDB and the fixture

```bash
uv add duckdb
```

DuckDB runs inside Python, so no database server or account is required. Create
`data/expenses.csv`:

```csv
date,merchant,category,amount
2026-07-01,H-E-B,Groceries,84.32
2026-07-03,GitHub,Software,4.00
2026-07-05,Shell,Transport,41.18
2026-07-08,H-E-B,Groceries,62.47
2026-07-10,Astral Cafe,Dining,18.75
```

The CSV is tracked input. The program generates `data/expenses.duckdb`, so add
`data/*.duckdb` to `.gitignore`.

## 2. Import and aggregate

Keep the responsibilities visible in `main.py`:

1. Open `data/expenses.duckdb` and replace its `expenses` table from the CSV.
2. Group by category and order by spend with one aggregation query.
3. Build the presentation with Rich.
4. Add the category totals in Python.

The only SQL is one import statement and one aggregation query:

```python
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
```

Run the analyzer:

```bash
uv run python main.py
```

The output should put Groceries first, show an overall total of `$210.72`, and
name Groceries as the highest-spend category.

## 3. Add development tools

Record Pytest and Ruff separately from the application's runtime dependencies:

```bash
uv add --dev pytest ruff
uv run pytest
uv run ruff check .
```

The two tests verify the category order and overall fixture total.

## 4. Reproduce the environment

`.venv` is disposable local state. Remove only that environment—never the
lockfile—then reconstruct it from the exact locked versions:

```bash
rm -rf .venv
uv sync --locked
uv run python main.py
```

On Windows, use the shell's normal directory-removal command for `.venv`; the
`uv` commands stay the same.

Next, optionally explore [uv with PyTorch](02-using-uv-with-pytorch.md).
