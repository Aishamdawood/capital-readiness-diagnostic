import pytest

from capready.framework import ITEMS_BY_ID
from capready.models import Assessment, ProgramProfile

BASELINE = dict(
    concurrent_projects=1, local_content="low", timeline_pressure="normal",
    stakeholder_entities=1, capex_busd=0.5,
)  # fmt: skip
GIGA = dict(
    concurrent_projects=12, local_content="high", timeline_pressure="compressed",
    stakeholder_entities=8, capex_busd=40,
)  # fmt: skip


def make(profile=None, value=3, **overrides):
    answers = {i: value for i in ITEMS_BY_ID}
    answers.update(overrides)
    return Assessment(profile=ProgramProfile(**(profile or BASELINE)), answers=answers)


@pytest.fixture
def make_assessment():
    return make
