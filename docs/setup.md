# Setup

## Requirements

- Python 3.10+
- `make` (optional, for the shortcuts below)

## Environment

```bash
python3 -m venv .venv
source .venv/bin/activate
make install-dev      # installs requirements-dev.txt, the package in editable mode, and pre-commit hooks
cp .env.example .env  # then fill in any values
```

## Everyday commands

| Command | What it does |
| --- | --- |
| `make lint` | Ruff lint and format check |
| `make format` | Auto-fix lint issues and format the code |
| `make test` | Run the test suite |
| `make clean` | Remove build artefacts and caches |

## Configuration

All settings live in `configs/`. `configs/default.yaml` holds the defaults; an experiment config only needs the keys it changes:

```python
from aumere.utils import load_config
config = load_config("configs/experiments/my_run.yaml")
```

## Dependencies

- Runtime dependencies go in `requirements.txt` (read by `pyproject.toml`).
- Development-only tools go in `requirements-dev.txt`.
