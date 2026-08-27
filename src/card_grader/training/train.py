"""Training entrypoint.

    python -m card_grader.training.train --config default
"""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Any

from card_grader.utils.config import load_config
from card_grader.utils.logging import get_logger
from card_grader.utils.seed import set_seed

logger = get_logger(__name__)


def train_one_epoch(model, loader, optimizer, criterion, device: str) -> dict[str, float]:
    """Run a single training epoch; return averaged metrics."""
    raise NotImplementedError


def validate(model, loader, criterion, device: str) -> dict[str, float]:
    """Run validation; return averaged metrics."""
    raise NotImplementedError


def save_checkpoint(model, path: str | Path, metadata: dict[str, Any] | None = None) -> None:
    """Persist weights (plus config/metrics metadata) to `models/`."""
    raise NotImplementedError


def train(cfg: dict[str, Any]) -> None:
    """Full training run driven by a composed config."""
    set_seed(cfg.get("seed", 42))
    raise NotImplementedError


def main() -> None:
    parser = argparse.ArgumentParser(description="Train a card-grading model")
    parser.add_argument("--config", default="default", help="config name under configs/")
    args = parser.parse_args()
    train(load_config(args.config))


if __name__ == "__main__":
    main()
