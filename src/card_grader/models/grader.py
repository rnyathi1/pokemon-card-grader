"""Fuse sub-scores into a single final grade.

Kept deliberately transparent: a weighted combination with a documented
"weakest link" cap, so a report can explain *why* a card graded the way it did.
"""

from __future__ import annotations

from dataclasses import dataclass, field

DEFAULT_WEIGHTS: dict[str, float] = {
    "centering": 0.35,
    "surface": 0.35,
    "corners": 0.20,
    "edges": 0.10,
}


@dataclass
class GradeReport:
    """Final grade plus the sub-scores and reasoning behind it."""

    grade: float
    sub_scores: dict[str, float] = field(default_factory=dict)
    weights: dict[str, float] = field(default_factory=dict)
    limiting_factor: str | None = None
    notes: list[str] = field(default_factory=list)


def weighted_grade(sub_scores: dict[str, float], weights: dict[str, float] | None = None) -> float:
    """Weighted mean of the available sub-scores, renormalized over present keys."""
    raise NotImplementedError


def apply_weakest_link_cap(grade: float, sub_scores: dict[str, float]) -> float:
    """Cap the grade so one badly damaged category cannot be averaged away."""
    raise NotImplementedError


def grade_card(sub_scores: dict[str, float], cfg: dict | None = None) -> GradeReport:
    """Combine sub-scores into a `GradeReport`."""
    raise NotImplementedError
