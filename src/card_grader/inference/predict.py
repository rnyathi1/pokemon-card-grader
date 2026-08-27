"""End-to-end inference: photo in, `GradeReport` out.

    python -m card_grader.inference.predict card.jpg
"""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Any

from card_grader.models.grader import GradeReport
from card_grader.utils.config import load_config


class CardGrader:
    """Bundles the detector, centering, and surface models behind one call."""

    def __init__(self, cfg: dict[str, Any], model_dir: str | Path = "models", device: str = "cpu"):
        self.cfg = cfg
        self.model_dir = Path(model_dir)
        self.device = device
        self._loaded = False

    def load(self) -> None:
        """Load all sub-model weights."""
        raise NotImplementedError

    def predict(self, image_path: str | Path) -> GradeReport:
        """Grade a single image."""
        raise NotImplementedError

    def predict_batch(self, image_paths: list[str | Path]) -> list[GradeReport]:
        """Grade many images."""
        raise NotImplementedError


def main() -> None:
    parser = argparse.ArgumentParser(description="Grade a Pokemon card image")
    parser.add_argument("image", nargs="+", help="path(s) to card image(s)")
    parser.add_argument("--config", default="default")
    parser.add_argument("--model-dir", default="models")
    parser.add_argument("--device", default="cpu")
    args = parser.parse_args()

    grader = CardGrader(load_config(args.config), args.model_dir, args.device)
    grader.load()
    for report in grader.predict_batch(args.image):
        print(report)


if __name__ == "__main__":
    main()
