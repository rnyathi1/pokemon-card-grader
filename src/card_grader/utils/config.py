"""Load and compose YAML configs from `configs/`."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml

CONFIG_ROOT = Path(__file__).resolve().parents[3] / "configs"


def load_yaml(path: str | Path) -> dict[str, Any]:
    """Read a single YAML file into a dict."""
    with open(path) as fh:
        return yaml.safe_load(fh) or {}


def load_config(name: str = "default", config_root: Path | None = None) -> dict[str, Any]:
    """Load `<name>.yaml` and resolve its `defaults:` block.

    A `defaults` entry like `model: grader_baseline` pulls in
    `configs/model/grader_baseline.yaml` under the `model` key.
    """
    root = config_root or CONFIG_ROOT
    cfg = load_yaml(root / f"{name}.yaml")

    for group, choice in (cfg.pop("defaults", {}) or {}).items():
        cfg[group] = load_yaml(root / group / f"{choice}.yaml")

    return cfg
