import os
import tomllib
from pathlib import Path
from typing import Any


def _config_path() -> Path:
    xdg = os.environ.get("XDG_CONFIG_HOME", "")
    base = Path(xdg) if xdg else Path.home() / ".config"
    return base / "clipy" / "config.toml"


def load_config() -> dict[str, Any]:
    """Load config from XDG TOML path. Returns empty dict if not found."""
    path = _config_path()
    if not path.exists():
        return {}
    with open(path, "rb") as f:
        return tomllib.load(f)
