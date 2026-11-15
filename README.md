# margarida_course06

Python project for course exercises involving data analysis, visualization,
machine learning, and interactive applications. The project uses
[uv](https://docs.astral.sh/uv/) for dependency and environment management.

## Requirements

- Python 3.12 or newer
- [uv](https://docs.astral.sh/uv/getting-started/installation/)

## Installation

Clone the repository and install its dependencies:

```bash
git clone https://github.com/emlyon-hids-python-2026/margarida_course06.git
cd margarida_course06
uv sync
```

This creates or updates the local `.venv` environment from `pyproject.toml`
and `uv.lock`.

## Usage

Run the demo script:

```bash
uv run python scripts/demo.py
```

Run the package entry point:

```bash
uv run margarida-course06
```

The project also includes Make targets for common tasks:

```bash
make help
make install
make run
make lint
make format
```

## Project structure

```text
.
├── data/                 # Local datasets; files are ignored by Git
├── notebooks/            # Jupyter notebooks
├── scripts/              # Standalone scripts
├── src/margarida_course06/
│   └── __init__.py       # Python package and command-line entry point
├── Makefile              # Development shortcuts
├── pyproject.toml        # Project metadata and dependencies
└── uv.lock               # Reproducible dependency lockfile
```

## Development

Install dependencies before working on the project:

```bash
uv sync
```

Check the code with Ruff:

```bash
uv run ruff check .
```

Format the code with Ruff:

```bash
uv run ruff format .
```

## Author

Margarida Belo — <maria.liragomes@edu.em-lyon.com>
