"""Geometric centering measurement.

Centering is measured from the border widths between the card's outer edge and
its inner art frame. Graders express it as a ratio like 55/45 — the wider border
over the narrower one, per axis. The reported score is driven by the *worse* of
the two axes.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

# Max allowed off-center fraction per grade, worst axis. 0.55 == a 55/45 split.
DEFAULT_THRESHOLDS: dict[float, float] = {
    10.0: 0.55,
    9.0: 0.60,
    8.0: 0.65,
    7.0: 0.70,
    6.0: 0.75,
}


@dataclass(frozen=True)
class CenteringResult:
    """Per-axis centering ratios and the resulting sub-score."""

    horizontal: float      # wider / (left + right), in [0.5, 1.0]
    vertical: float        # wider / (top + bottom), in [0.5, 1.0]
    score: float           # 1-10 centering sub-score

    @property
    def worst_axis(self) -> str:
        return "horizontal" if self.horizontal >= self.vertical else "vertical"


def border_ratio(near: float, far: float) -> float:
    """Ratio of the wider border to the total, as a value in [0.5, 1.0].

    A perfectly centered card gives 0.5; a 60/40 card gives 0.6.
    """
    total = near + far
    if total <= 0:
        raise ValueError("border widths must sum to a positive value")
    if near < 0 or far < 0:
        raise ValueError("border widths must be non-negative")
    return max(near, far) / total


def score_from_ratio(ratio: float, thresholds: dict[float, float] | None = None) -> float:
    """Map a worst-axis border ratio to a 1-10 centering sub-score."""
    table = thresholds or DEFAULT_THRESHOLDS
    for grade in sorted(table, reverse=True):
        if ratio <= table[grade]:
            return grade
    return 1.0


def measure_centering(
    borders: tuple[float, float, float, float],
    thresholds: dict[float, float] | None = None,
) -> CenteringResult:
    """Compute centering from `(left, right, top, bottom)` border widths."""
    left, right, top, bottom = borders
    horizontal = border_ratio(left, right)
    vertical = border_ratio(top, bottom)
    score = score_from_ratio(max(horizontal, vertical), thresholds)
    return CenteringResult(horizontal=horizontal, vertical=vertical, score=score)


def find_inner_frame(card: np.ndarray, search_margin_px: int = 60) -> tuple[float, float, float, float]:
    """Locate the inner art frame and return `(left, right, top, bottom)` border widths.

    Expects an already-warped, card-only image.
    """
    raise NotImplementedError
