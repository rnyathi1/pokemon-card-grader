"""torch Dataset / DataLoader wiring over preprocessed cards."""

from __future__ import annotations

from collections.abc import Callable
from pathlib import Path
from typing import Any

from torch.utils.data import DataLoader, Dataset

from card_grader.data.ingest import CardRecord


class CardDataset(Dataset):
    """Yields `(image_tensor, targets)` for a list of `CardRecord`."""

    def __init__(
        self,
        records: list[CardRecord],
        transform: Callable | None = None,
        target_keys: tuple[str, ...] = ("grade",),
    ) -> None:
        self.records = records
        self.transform = transform
        self.target_keys = target_keys

    def __len__(self) -> int:
        return len(self.records)

    def __getitem__(self, idx: int) -> tuple[Any, Any]:
        raise NotImplementedError


def build_transforms(cfg: dict[str, Any], train: bool) -> Callable:
    """Build the augmentation/normalization pipeline from a data config."""
    raise NotImplementedError


def build_dataloaders(
    cfg: dict[str, Any],
    processed_dir: str | Path,
) -> dict[str, DataLoader]:
    """Return `{"train": ..., "val": ..., "test": ...}` loaders."""
    raise NotImplementedError
