import pytest
from matplotlib.figure import Figure

from mini_projects.query_complexity import matched_phrases, rate
from mini_projects.zone_plot import SAMPLE_ZONES, draw


def test_simple_request_gets_the_lowest_rating():
    assert rate("What time is it?") == 1


def test_phrases_are_matched_across_case_and_spacing():
    assert matched_phrases("A Strategic   PLAN") == ["strategic plan"]


def test_only_whole_words_count():
    assert matched_phrases("a heroic costume") == []


def test_rating_is_capped():
    query = "Develop a strategic plan for digital transformation, considering cost, ROI, and industry trends."
    assert rate(query) == 5


def test_draw_adds_every_zone_largest_first():
    ax = Figure().subplots()
    draw(ax, SAMPLE_ZONES, "Test")
    radii = [p.radius for p in ax.patches]
    assert len(radii) == len(SAMPLE_ZONES)
    assert radii == sorted(radii, reverse=True)


def test_draw_needs_a_zone():
    with pytest.raises(ValueError):
        draw(Figure().subplots(), [], "Empty")
