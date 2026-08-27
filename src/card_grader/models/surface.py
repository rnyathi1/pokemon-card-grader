"""Surface-condition model: scratches, print lines, whitening, dents.

Scores a warped card image on a 1-10 surface sub-score. High-resolution defects
are small relative to the card, so the model optionally scores overlapping tiles
and aggregates.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import torch
from torch import nn


@dataclass(frozen=True)
class SurfaceResult:
    """Surface sub-score plus an optional per-tile defect heatmap."""

    score: float                       # 1-10
    heatmap: np.ndarray | None = None


class SurfaceNet(nn.Module):
    """CNN regressor over a warped card (or card tile)."""

    def __init__(
        self,
        backbone: str = "resnet34",
        pretrained: bool = True,
        num_outputs: int = 1,
        dropout: float = 0.2,
    ) -> None:
        super().__init__()
        self.backbone_name = backbone
        self.pretrained = pretrained
        self.num_outputs = num_outputs
        self.dropout = dropout
        raise NotImplementedError

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        raise NotImplementedError


def tile_image(image: np.ndarray, tile_size: int = 256, stride: int = 192) -> list[np.ndarray]:
    """Split a card image into overlapping tiles for high-resolution scoring."""
    raise NotImplementedError


def aggregate_tiles(scores: list[float], method: str = "mean") -> float:
    """Reduce per-tile scores to a single surface sub-score."""
    raise NotImplementedError


def predict_surface(model: SurfaceNet, card: np.ndarray, cfg: dict) -> SurfaceResult:
    """Run the surface model over a warped card image."""
    raise NotImplementedError
