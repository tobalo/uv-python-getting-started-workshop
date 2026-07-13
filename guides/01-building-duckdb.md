# Building a daily grocery inflation calculator with DuckDB

Add a second runtime dependency, import five years of grocery observations,
and turn price changes into total, annualized, and compounded daily inflation.

## 1. Add DuckDB and the fixture

```bash
uv add duckdb
```

DuckDB runs inside Python, so no database server or account is required. The
tracked `data/grocery_prices.csv` contains annual observations from July 13,
2021 through July 13, 2026 for:

- Roma tomatoes, normalized to one pound
- Campbell's condensed tomato soup, normalized to one 10.75-ounce can
- H-E-B, Kroger, Publix, Walmart, and Target

A few rows look like this:

```csv
observation_date,store,product,unit,price_usd
2021-07-13,H-E-B,Roma tomatoes,per lb,0.98
2026-07-13,H-E-B,Roma tomatoes,per lb,1.49
2021-07-13,Walmart,Campbell's tomato soup,10.75 oz can,0.88
2026-07-13,Walmart,Campbell's tomato soup,10.75 oz can,1.34
```

These are deterministic tutorial values, not an official inflation index. See
[`data/README.md`](../data/README.md) for the data-quality boundary and fields a
real receipt or product-listing tracker should preserve.

The program generates `data/inflation.duckdb`, so `data/*.duckdb` remains in
`.gitignore`.

## 2. Average comparable store prices

`main.py` imports the CSV, averages each product across all five stores for
each observation date, and returns the first and latest averages:

```sql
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
    MIN(store_count),
    MIN(observation_date),
    MAX(observation_date),
    ARG_MIN(average_price, observation_date),
    ARG_MAX(average_price, observation_date)
FROM annual_prices
GROUP BY product, unit
```

Standardizing pounds and can sizes before averaging keeps the comparison
meaningful.

## 3. Calculate daily inflation

For a starting price, latest price, and elapsed day count:

```python
price_ratio = latest_price / starting_price
total_inflation = price_ratio - 1
daily_inflation = price_ratio ** (1 / days) - 1
annualized_inflation = price_ratio ** (365.2425 / days) - 1
```

The daily number is a compounded rate: applying it once per day for the full
1,826-day window reconstructs the total price change.

Run the calculator:

```bash
uv run python main.py
```

The fixture produces approximately:

- Roma tomatoes: `+47.09%` over five years, `+0.0211%` daily
- Campbell's tomato soup: `+45.04%` over five years, `+0.0204%` daily

## 4. Add development tools

Record Pytest and Ruff separately from runtime dependencies:

```bash
uv add --dev pytest ruff
uv run pytest
uv run ruff check .
```

The tests verify five-store coverage, the five-year window, compounding math,
and output ordering.

## 5. Reproduce the environment

`.venv` is disposable local state. Remove only that environment—never the
lockfile—then reconstruct it from exact locked versions:

```bash
rm -rf .venv
uv sync --locked
uv run python main.py
```

On Windows, use the shell's normal directory-removal command for `.venv`; the
`uv` commands stay the same.

Next, optionally explore [uv with PyTorch](02-using-uv-with-pytorch.md).
