# Getting started with uv

In this guide, you will create an application project, see what `uv` generates,
and run Python without manually creating or activating a virtual environment.

## 1. Verify uv

Open a terminal and check that `uv` is installed:

```bash
uv --version
```

If that command is unavailable, follow the official
[`uv` installation guide](https://docs.astral.sh/uv/getting-started/installation/),
then run it again.

## 2. Initialize the application

From the directory where you keep projects, run:

```bash
uv init --app --python 3.12 uv-python-tutorial
cd uv-python-tutorial
```

The generated project starts with four important files:

- `.python-version` tells `uv` which Python version the project expects.
- `pyproject.toml` describes the project and its dependencies.
- `README.md` is the project landing page.
- `main.py` is the starter Python program.

The `.venv` directory and `uv.lock` file are created lazily when a project
command first needs them. The environment is local, disposable state; the
lockfile records the resolved dependency graph and belongs in version control.

## 3. Run inside the project

```bash
uv run python main.py
```

`uv run` checks that the lockfile and project environment are current, then
runs the command in that environment. A `.venv` now exists, even though you did
not create or activate it yourself.

## 4. Make the starter program ours

Replace `main.py` with:

```python
def main():
    name = input("What is your name? ")
    print(f"Welcome, {name}! Let's analyze some expenses.")


if __name__ == "__main__":
    main()
```

Run it once more:

```bash
uv run python main.py
```

You now have an isolated Python 3.12 application with no third-party packages.
Next, [add a package from PyPI](01-adding-pip-modules.md).
