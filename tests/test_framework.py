import pytest

from capready.framework import DIMENSIONS, ITEMS_BY_ID


def test_structure():
    assert len(DIMENSIONS) == 6
    assert len(ITEMS_BY_ID) == 24
    assert all(len(d.items) == 4 for d in DIMENSIONS)


def test_weights_sum_to_one():
    assert sum(d.weight for d in DIMENSIONS) == pytest.approx(1.0)


def test_ids_are_unique():
    ids = [i.id for d in DIMENSIONS for i in d.items]
    assert len(ids) == len(set(ids))
