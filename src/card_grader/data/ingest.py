"""Discover raw scans/photos and pair them with labels.

Raw images live in `data/raw/` (gitignored). Labels are a CSV with columns:
`image_id,grade,centering,surface,corners,edges`.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

IMAGE_SUFFIXES = {".jpg", ".jpeg", ".png", ".tif", ".tiff", ".webp"}


@dataclass(frozen=True)
class CardRecord:
    """One card image plus whatever labels are known for it."""

    image_id: str
    path: Path
    grade: float | None = None
    centering: float | None = None
    surface: float | None = None
    corners: float | None = None
    edges: float | None = None


def find_images(raw_dir: str | Path) -> list[Path]:
    """Recursively list supported image files under `raw_dir`."""
    root = Path(raw_dir)
    return sorted(p for p in root.rglob("*") if p.suffix.lower() in IMAGE_SUFFIXES)


def load_labels(labels_csv: str | Path) -> dict[str, dict[str, float]]:
    """Read the labels CSV into `{image_id: {field: value}}`."""
    raise NotImplementedError


def build_index(raw_dir: str | Path, labels_csv: str | Path | None = None) -> list[CardRecord]:
    """Join discovered images with labels into a list of `CardRecord`."""
    raise NotImplementedError


def split_records(
    records: list[CardRecord],
    train: float = 0.7,
    val: float = 0.15,
    test: float = 0.15,
    seed: int = 42,
) -> dict[str, list[CardRecord]]:
    """Split records into train/val/test."""
    raise NotImplementedError
