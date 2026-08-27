"""Evaluate a trained checkpoint on a held-out split.

    python -m card_grader.training.evaluate --checkpoint models/best.pt
"""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Any

from card_grader.utils.config import load_config


def mae(preds: list[float], targets: list[float]) -> float:
    """Mean absolute error in grade points."""
    raise NotImplementedError


def rmse(preds: list[float], targets: list[float]) -> float:
    """Root mean squared error in grade points."""
    raise NotImplementedError


def exact_match(preds: list[float], targets: list[float]) -> float:
    """Fraction of predictions matching the label exactly."""
    raise NotImplementedError


def within_one_grade(preds: list[float], targets: list[float]) -> float:
    """Fraction of predictions within +/- 1.0 grade points — the metric that matters."""
    raise NotImplementedError


def evaluate(checkpoint: str | Path, cfg: dict[str, Any], split: str = "test") -> dict[str, float]:
    """Score a checkpoint and return the metric dict."""
    raise NotImplementedError


def main() -> None:
    parser = argparse.ArgumentParser(description="Evaluate a card-grading checkpoint")
    parser.add_argument("--checkpoint", required=True)
    parser.add_argument("--config", default="default")
    parser.add_argument("--split", default="test", choices=["train", "val", "test"])
    args = parser.parse_args()
    print(evaluate(args.checkpoint, load_config(args.config), args.split))


if __name__ == "__main__":
    main()
