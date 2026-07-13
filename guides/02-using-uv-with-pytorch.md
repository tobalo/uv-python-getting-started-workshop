# Using uv with PyTorch across CPU and GPU environments

This optional guide keeps PyTorch isolated from the inflation calculator so the root
quick start does not download a large machine-learning dependency.

## 1. Create a standalone application

From the inflation calculator's repository root:

```bash
uv init --app --python 3.12 --no-workspace --vcs none examples/pytorch
cd examples/pytorch
uv add torch
uv add numpy
uv run python main.py
```

`--no-workspace` makes this a standalone project with its own `pyproject.toml`,
`.python-version`, `.venv`, and `uv.lock`. NumPy keeps tensor interoperability
available and avoids a missing-NumPy warning in current PyTorch 2.13 builds.

## 2. Make CPU resolution explicit

PyTorch publishes different builds for CPU, CUDA, ROCm, and Intel GPUs across
specialized package indexes. The shortest `uv add torch` path uses PyPI, but its
platform behavior differs: current PyPI releases provide CPU-only wheels on
macOS and Windows while Linux may resolve a CUDA-enabled build.

For a predictable CPU-only tutorial, add this to `pyproject.toml`:

```toml
[tool.uv.sources]
torch = [
  { index = "pytorch-cpu" },
]

[[tool.uv.index]]
name = "pytorch-cpu"
url = "https://download.pytorch.org/whl/cpu"
explicit = true
```

`explicit = true` means only packages deliberately assigned to this index use
it. NumPy and other ordinary dependencies continue to resolve from PyPI.

Refresh and run the project:

```bash
uv sync
uv run python main.py
```

The example reports its PyTorch version, selects CUDA or Apple's MPS backend
when available, falls back to CPU, and performs a 2×2 matrix multiplication.

## 3. Choose accelerators deliberately

Do not copy an old CUDA index from memory. Accelerator versions and platform
markers change; use the current
[`uv` PyTorch integration guide](https://docs.astral.sh/uv/guides/integration/pytorch/)
when configuring CUDA, ROCm, or Intel GPU builds.

`uv` can also detect a backend through its pip-compatible interface:

```text
uv pip install torch --torch-backend=auto
```

That is a callout, not this tutorial's installation path. As of July 13, 2026,
Astral documents `--torch-backend` only for `uv pip`; the project interface used
above keeps `torch` declared and locked in the standalone application.
