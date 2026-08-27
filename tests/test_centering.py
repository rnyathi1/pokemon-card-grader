"""Tests for the geometric centering measurement."""

import pytest

from card_grader.models.centering import (
    CenteringResult,
    border_ratio,
    measure_centering,
    score_from_ratio,
)


class TestBorderRatio:
    def test_perfectly_centered_is_half(self):
        assert border_ratio(10.0, 10.0) == pytest.approx(0.5)

    def test_sixty_forty_split(self):
        assert border_ratio(60.0, 40.0) == pytest.approx(0.6)

    def test_is_symmetric(self):
        assert border_ratio(30.0, 70.0) == border_ratio(70.0, 30.0)

    def test_scale_invariant(self):
        assert border_ratio(6.0, 4.0) == pytest.approx(border_ratio(600.0, 400.0))

    def test_rejects_zero_total(self):
        with pytest.raises(ValueError):
            border_ratio(0.0, 0.0)

    def test_rejects_negative(self):
        with pytest.raises(ValueError):
            border_ratio(-1.0, 10.0)


class TestScoreFromRatio:
    def test_dead_centered_scores_ten(self):
        assert score_from_ratio(0.50) == 10.0

    def test_boundary_is_inclusive(self):
        assert score_from_ratio(0.55) == 10.0

    def test_just_past_boundary_drops_a_grade(self):
        assert score_from_ratio(0.56) == 9.0

    def test_badly_off_center_floors_at_one(self):
        assert score_from_ratio(0.95) == 1.0

    def test_monotonically_non_increasing(self):
        ratios = [0.50, 0.58, 0.63, 0.68, 0.73, 0.90]
        scores = [score_from_ratio(r) for r in ratios]
        assert scores == sorted(scores, reverse=True)


class TestMeasureCentering:
    def test_returns_both_axes(self):
        result = measure_centering((10.0, 10.0, 10.0, 10.0))
        assert isinstance(result, CenteringResult)
        assert result.horizontal == pytest.approx(0.5)
        assert result.vertical == pytest.approx(0.5)
        assert result.score == 10.0

    def test_worst_axis_drives_the_score(self):
        # horizontal is perfect, vertical is 70/30
        result = measure_centering((10.0, 10.0, 70.0, 30.0))
        assert result.horizontal == pytest.approx(0.5)
        assert result.vertical == pytest.approx(0.7)
        assert result.score == score_from_ratio(0.7)

    def test_worst_axis_is_reported(self):
        assert measure_centering((70.0, 30.0, 10.0, 10.0)).worst_axis == "horizontal"
        assert measure_centering((10.0, 10.0, 70.0, 30.0)).worst_axis == "vertical"
