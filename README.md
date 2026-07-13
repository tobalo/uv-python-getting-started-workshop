# Build a Python project with uv

Build a small personal expense analyzer that imports a CSV into DuckDB and
prints a category summary with Rich. Along the way, learn how `uv` manages a
Python version, environment, project dependencies, lockfile, and commands.

## Prerequisites

You need a terminal and [`uv`](https://docs.astral.sh/uv/getting-started/installation/).
No prior Python environment setup is required.

## Start here

| Guide | What you will learn |
| --- | --- |
| [00 — Getting started + packages](guides/00-getting-started.md) | Initialize Python 3.12 and add Rich from PyPI. |
| [01 — Building with DuckDB](guides/01-building-duckdb.md) | Import, query, test, and reproduce the expense analyzer. |
| [02 — Using uv with PyTorch](guides/02-using-uv-with-pytorch.md) | Optional advanced integration for CPU and GPU environments. |

## Run the finished project

```bash
uv sync
uv run python main.py
```

The first run creates `data/expenses.duckdb` from the tracked CSV fixture. The
database file is generated local state and is ignored by Git.

## What uv manages

- The expected Python version in `.python-version`
- The isolated project environment in `.venv`
- Runtime and development dependencies in `pyproject.toml`
- Exact resolved versions in `uv.lock`
- Commands run inside the project with `uv run`

## Follow the recording checkpoints

This repository has a tag at the starting state of each guide:

```text
guide-00-start
guide-01-duckdb
guide-02-pytorch
```

For example, `git switch --detach guide-01-duckdb` opens the project just
before DuckDB is added. Return to the finished project with `git switch main`.

Learn more in the official [`uv` project guide](https://docs.astral.sh/uv/guides/projects/).
