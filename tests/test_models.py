import pytest
from conftest import BASELINE, make
from pydantic import ValidationError

from capready.models import Assessment, ProgramProfile


def test_valid_assessment():
    assert len(make().answers) == 24


def test_missing_answer_rejected():
    answers = make().answers
    answers.pop("gov_gates")
    with pytest.raises(ValidationError, match="gov_gates"):
        Assessment(profile=ProgramProfile(**BASELINE), answers=answers)


def test_out_of_range_and_unknown_rejected():
    with pytest.raises(ValidationError, match="between 1 and 5"):
        make(gov_gates=6)
    answers = make().answers | {"bogus": 3}
    with pytest.raises(ValidationError, match="bogus"):
        Assessment(profile=ProgramProfile(**BASELINE), answers=answers)


def test_profile_validation():
    with pytest.raises(ValidationError):
        ProgramProfile(**{**BASELINE, "local_content": "extreme"})
    with pytest.raises(ValidationError):
        ProgramProfile(**{**BASELINE, "capex_busd": 0})
