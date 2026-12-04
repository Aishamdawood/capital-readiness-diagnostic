"""Validated inputs (Pydantic v2)."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field, model_validator

from .framework import ITEMS_BY_ID


class ProgramProfile(BaseModel):
    """Facts about the program that raise or lower the maturity it needs."""

    concurrent_projects: int = Field(
        ge=1, le=200, description="Projects delivered at the same time"
    )
    local_content: Literal["low", "medium", "high"] = "low"
    timeline_pressure: Literal["relaxed", "normal", "compressed"] = "normal"
    stakeholder_entities: int = Field(ge=1, le=100, description="Government/owner bodies involved")
    capex_busd: float = Field(gt=0, description="Program capital cost, USD billions")


class Assessment(BaseModel):
    profile: ProgramProfile
    answers: dict[str, int]

    @model_validator(mode="after")
    def _check_answers(self) -> Assessment:
        missing = sorted(set(ITEMS_BY_ID) - set(self.answers))
        unknown = sorted(set(self.answers) - set(ITEMS_BY_ID))
        if missing:
            raise ValueError(f"Missing answers for: {', '.join(missing)}")
        if unknown:
            raise ValueError(f"Unknown question ids: {', '.join(unknown)}")
        bad = {k: v for k, v in self.answers.items() if not 1 <= v <= 5}
        if bad:
            raise ValueError(f"Answers must be between 1 and 5: {bad}")
        return self
