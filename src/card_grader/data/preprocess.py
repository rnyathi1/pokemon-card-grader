"""Raw image -> aligned, card-only crop written to `data/interim/`.

Pipeline: detect card quad -> perspective warp to a canonical size ->
optional denoise -> save.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np

CANONICAL_SIZE = (750, 1050)  # w, h — 2.5" x 3.5" at 300 dpi


def warp_card(image: np.ndarray, quad: np.ndarray, size: tuple[int, int] = CANONICAL_SIZE):
    """Perspective-warp the four-point `quad` onto a `size` rectangle."""
    raise NotImplementedError


def order_quad(quad: np.ndarray) -> np.ndarray:
    """Order four corner points as top-left, top-right, bottom-right, bottom-left."""
    raise NotImplementedError


def normalize(image: np.ndarray, mode: str = "imagenet") -> np.ndarray:
    """Scale to [0, 1] and apply the configured mean/std normalization."""
    raise NotImplementedError


def preprocess_file(src: str | Path, dst_dir: str | Path) -> Path:
    """Run the full raw -> interim preprocessing for one file; return the output path."""
    raise NotImplementedError


def preprocess_dir(raw_dir: str | Path, interim_dir: str | Path) -> list[Path]:
    """Preprocess every image under `raw_dir`."""
    raise NotImplementedError
