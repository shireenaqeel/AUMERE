"""Load YAML configs, with experiment configs layered over the defaults."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml

PROJECT_ROOT = Path(__file__).resolve().parents[3]
DEFAULT_CONFIG = PROJECT_ROOT / "configs" / "default.yaml"


def _merge(base: dict[str, Any], override: dict[str, Any]) -> dict[str, Any]:
    merged = dict(base)
    for key, value in override.items():
        if isinstance(value, dict) and isinstance(merged.get(key), dict):
            merged[key] = _merge(merged[key], value)
        else:
            merged[key] = value
    return merged


def load_config(path: str | Path | None = None) -> dict[str, Any]:
    """Return the default config, optionally overridden by the config at ``path``."""
    with DEFAULT_CONFIG.open() as f:
        config = yaml.safe_load(f) or {}
    if path is not None:
        with Path(path).open() as f:
            config = _merge(config, yaml.safe_load(f) or {})
    return config
