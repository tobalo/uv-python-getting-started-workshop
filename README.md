# Build a grocery inflation calculator with uv

Build a small calculator that tracks tomato and Campbell's soup prices across
five grocery stores over five years. It imports annual observations into
DuckDB and uses Rich to show total, annualized, and compounded daily inflation.

## Prerequisites

You need a terminal and [`uv`](https://docs.astral.sh/uv/getting-started/installation/).
No prior Python environment setup is required.

## Start here

| Guide | What you will learn |
| --- | --- |
| [00 — Getting started + packages](guides/00-getting-started.md) | Initialize Python 3.12 and add Rich from PyPI. |
| [01 — Building with DuckDB](guides/01-building-duckdb.md) | Calculate five-year and daily grocery inflation. |
| [02 — Using uv with PyTorch](guides/02-using-uv-with-pytorch.md) | Optional advanced integration for CPU and GPU environments. |

## Run the finished project

```bash
uv sync
uv run python main.py
```

The first run creates `data/inflation.duckdb` from the tracked CSV fixture. The
database file is generated local state and is ignored by Git.

## Data

The CSV contains deterministic tutorial values, not an official inflation
index. Roma tomatoes are normalized per pound and Campbell's tomato soup per
10.75-ounce can across H-E-B, Kroger, Publix, Walmart, and Target.

## What uv manages

- The expected Python version in `.python-version`
- The isolated project environment in `.venv`
- Runtime and development dependencies in `pyproject.toml`
- Exact resolved versions in `uv.lock`
- Commands run inside the project with `uv run`

Learn more in the official [`uv` project guide](https://docs.astral.sh/uv/guides/projects/).
