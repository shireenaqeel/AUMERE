# AUMÉRE

A machine learning project for modelling fragrances: learning how scents are composed and described, so that a target scent can be analysed and approximated.

> Status: early development. The problem definition, data sources and modelling approach are being worked out and are tracked in [`docs/`](docs/).

## Project layout

```
AUMERE/
├── configs/            # YAML experiment and pipeline configs
├── data/
│   ├── raw/            # original, immutable data (not committed)
│   ├── interim/        # intermediate transformed data
│   ├── processed/      # final datasets used for modelling
│   └── external/       # third-party reference data
├── docs/               # project documentation, research notes, experiment log
├── models/             # trained model artifacts (not committed)
├── notebooks/          # exploration and analysis notebooks
├── reports/figures/    # generated plots for docs and reports
├── scripts/            # command-line entry points
├── src/aumere/         # the Python package
└── tests/              # unit tests
```

## Getting started

Requires Python 3.10 or newer.

```bash
git clone https://github.com/shireenaqeel/AUMERE.git
cd AUMERE
python3 -m venv .venv
source .venv/bin/activate
make install-dev
```

Run the checks:

```bash
make lint
make test
```

See [`docs/setup.md`](docs/setup.md) for more detail.

## Documentation

| Document | What it covers |
| --- | --- |
| [Project overview](docs/project_overview.md) | Problem statement, goals and scope |
| [Data](docs/data.md) | Data sources, licences and preprocessing |
| [Methodology](docs/methodology.md) | Features, models and evaluation |
| [Experiments](docs/experiments.md) | Log of training and evaluation runs |
| [Decisions](docs/decisions.md) | Design decisions and the reasoning behind them |
| [Literature review](docs/research/literature_review.md) | Related research and how it informs this work |
| [Changelog](CHANGELOG.md) | Notable changes by version |

## License

[MIT](LICENSE) © 2026 Shireen Ansari
