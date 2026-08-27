"""Locate / segment the card within a frame.

Two interchangeable strategies:
  - `contour`:      classical edge + quad-approximation. No training data needed.
  - `segmentation`: learned mask (e.g. U-Net / SAM-style), for messy backgrounds.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class Detection:
    """A detected card: its four corners (TL, TR, BR, BL) and a confidence."""

    quad: np.ndarray          # shape (4, 2), float
    confidence: float
    method: str


class ContourDetector:
    """Find the card as the largest well-formed quadrilateral in the frame."""

    def __init__(self, min_area_ratio: float = 0.05, approx_epsilon: float = 0.02) -> None:
        self.min_area_ratio = min_area_ratio
        self.approx_epsilon = approx_epsilon

    def detect(self, image: np.ndarray) -> Detection | None:
        """Return the detected card quad, or None if no plausible card was found."""
        raise NotImplementedError


class SegmentationDetector:
    """Learned segmentation fallback for cluttered or low-contrast backgrounds."""

    def __init__(self, weights_path: str | None = None, device: str = "cpu") -> None:
        self.weights_path = weights_path
        self.device = device

    def load(self) -> None:
        """Load weights from `self.weights_path`."""
        raise NotImplementedError

    def detect(self, image: np.ndarray) -> Detection | None:
        raise NotImplementedError


def build_detector(cfg: dict) -> ContourDetector | SegmentationDetector:
    """Instantiate the detector named by `cfg["type"]`."""
    raise NotImplementedError
