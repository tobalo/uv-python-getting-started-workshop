# uv Python Getting Started Workshop

Three small, standalone Python programs for learning the `uv` project workflow.
Each workshop owns its Python version, virtual environment, dependencies, and
lockfile. The repository root is intentionally not a Python project.

## Prerequisite

Install [`uv`](https://docs.astral.sh/uv/getting-started/installation/), then
choose a workshop:

| Workshop | Project |
| --- | --- |
| [`00-getting-started`](00-getting-started/) | Add Rich and print a grocery price table. |
| [`01-building-duckdb`](01-building-duckdb/) | Calculate five-year grocery inflation with DuckDB. |
| [`02-using-uv-with-pytorch`](02-using-uv-with-pytorch/) | Run a small tensor example with CPU-only PyTorch. |

## Run a workshop

```bash
cd 00-getting-started
uv sync --locked
uv run python main.py
```

Use the same three commands with either other workshop directory. Workshop 01
also supports `uv run ruff check .`.

The grocery prices are deterministic teaching data, not an official inflation
index. Workshop 02 downloads PyTorch and is intentionally the largest example.

Learn more in the official [`uv` project guide](https://docs.astral.sh/uv/guides/projects/).
