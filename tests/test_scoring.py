import pytest
from conftest import BASELINE, GIGA, make

from capready.framework import DIMENSIONS
from capready.models import ProgramProfile
from capready.scoring import MAX_REQUIRED, required_levels, score


def test_baseline_profile_needs_exactly_three():
    levels = required_levels(ProgramProfile(**BASELINE))
    assert all(v == 3.0 and not why for v, why in levels.values())


def test_giga_profile_raises_the_bar_and_is_capped():
    levels = required_levels(ProgramProfile(**GIGA))
    assert all(v >= 3.0 for v, _ in levels.values())
    assert max(v for v, _ in levels.values()) <= MAX_REQUIRED
    assert levels["market"][0] > 3.5 and levels["market"][1]


def test_best_practice_is_ready():
    report = score(make(GIGA, value=5))
    assert report.verdict == "Ready"
    assert report.overall_index == 100.0
    assert report.actions == []
    assert all(d.status == "green" for d in report.dimensions)


def test_everything_absent_is_not_ready():
    report = score(make(GIGA, value=1))
    assert report.verdict == "Not ready"
    assert all(d.status == "red" for d in report.dimensions)
    assert len(report.actions) == 8  # capped at top 8


def test_foundation_gap_alone_makes_it_not_ready():
    low_gov = {i.id: 1 for i in DIMENSIONS[0].items}
    report = score(make(BASELINE, value=4, **low_gov))
    assert report.dimensions[0].status == "red"
    assert report.verdict == "Not ready"


def test_non_foundation_gap_is_ready_with_conditions():
    low_market = {i.id: 1 for i in DIMENSIONS[5].items}
    report = score(make(BASELINE, value=4, **low_market))
    assert report.dimensions[5].status == "red"
    assert report.verdict == "Ready with conditions"


def test_actions_only_for_weak_items_and_sorted_by_priority():
    report = score(make(BASELINE, value=4, gov_gates=1, ct_claims=2))
    assert [a.item_id for a in report.actions] == ["gov_gates", "ct_claims"]
    assert report.actions[0].priority >= report.actions[1].priority


def test_stress_never_improves_readiness():
    easy = score(make(BASELINE, value=3))
    hard = score(make(GIGA, value=3))
    assert hard.overall_index <= easy.overall_index


def test_dimension_score_is_item_mean():
    report = score(make(BASELINE, value=3, gov_gates=1, gov_owner=5))
    assert report.dimensions[0].score == pytest.approx(3.0)
