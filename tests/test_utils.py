import numpy as np

from aumere import __version__
from aumere.utils import load_config, set_seed
from aumere.utils.config import _merge


def test_version():
    assert __version__ == "0.1.0"


def test_default_config_loads():
    config = load_config()
    assert config["seed"] == 42
    assert "paths" in config


def test_merge_is_deep():
    base = {"a": 1, "nested": {"x": 1, "y": 2}}
    override = {"nested": {"y": 3}}
    assert _merge(base, override) == {"a": 1, "nested": {"x": 1, "y": 3}}


def test_set_seed_is_reproducible():
    set_seed(0)
    first = np.random.rand(3)
    set_seed(0)
    assert np.allclose(first, np.random.rand(3))
