"""Scoring: required maturity (from the program profile) versus actual maturity."""

from __future__ import annotations

from dataclasses import asdict, dataclass

from .framework import DIMENSIONS, ITEMS_BY_ID
from .models import Assessment, ProgramProfile

BASE_REQUIRED = 3.0
MAX_REQUIRED = 4.5
RED_GAP = 1.0
AMBER_GAP = 0.4
FOUNDATION = {"governance", "front_end"}


@dataclass(frozen=True)
class DimensionResult:
    id: str
    name: str
    weight: float
    score: float
    required: float
    gap: float
    readiness_pct: float
    status: str  # green | amber | red
    reasons: list[str]


@dataclass(frozen=True)
class Action:
    item_id: str
    dimension: str
    question: str
    action: str
    priority: float


@dataclass(frozen=True)
class ReadinessReport:
    dimensions: list[DimensionResult]
    overall_index: float
    verdict: str
    actions: list[Action]

    def to_dict(self) -> dict:
        return asdict(self)


def required_levels(profile: ProgramProfile) -> dict[str, tuple[float, list[str]]]:
    """Maturity each dimension needs, with the reasons the bar was raised above 3.0."""
    adj = {d.id: 0.0 for d in DIMENSIONS}
    why: dict[str, list[str]] = {d.id: [] for d in DIMENSIONS}

    def add(dim: str, amount: float, reason: str) -> None:
        adj[dim] += amount
        why[dim].append(f"+{amount:.2f} {reason}")

    n = profile.concurrent_projects
    bump = 0.6 if n >= 10 else 0.3 if n >= 5 else 0.0
    if bump:
        add("delivery_capacity", bump, f"{n} concurrent projects")
        add("market", bump, f"{n} concurrent projects competing for the same market")

    local = {"low": 0.0, "medium": 0.25, "high": 0.5}[profile.local_content]
    if local:
        add("market", local, f"{profile.local_content} local-content requirement")

    if profile.timeline_pressure == "compressed":
        add("governance", 0.5, "compressed timeline needs fast decisions")
        add("schedule_cost", 0.5, "compressed timeline leaves no room for late surprises")
        add("front_end", 0.3, "compressed timeline tempts early FID")

    e = profile.stakeholder_entities
    ent = 0.5 if e >= 6 else 0.25 if e >= 3 else 0.0
    if ent:
        add("governance", ent, f"{e} government/owner entities involved")

    c = profile.capex_busd
    if c >= 10:
        fe, ct, sc, label = 0.4, 0.3, 0.3, f"USD {c:g}B giga-scale program"
    elif c >= 2:
        fe, ct, sc, label = 0.2, 0.15, 0.15, f"USD {c:g}B large program"
    else:
        fe = ct = sc = 0.0
        label = ""
    if label:
        add("front_end", fe, label)
        add("contracting", ct, label)
        add("schedule_cost", sc, label)

    return {d.id: (min(BASE_REQUIRED + adj[d.id], MAX_REQUIRED), why[d.id]) for d in DIMENSIONS}


def _status(gap: float) -> str:
    return "red" if gap >= RED_GAP else "amber" if gap >= AMBER_GAP else "green"


def score(assessment: Assessment, top_actions: int = 8) -> ReadinessReport:
    required = required_levels(assessment.profile)
    results: list[DimensionResult] = []
    for d in DIMENSIONS:
        value = sum(assessment.answers[i.id] for i in d.items) / len(d.items)
        req, reasons = required[d.id]
        gap = max(0.0, req - value)
        results.append(
            DimensionResult(
                id=d.id,
                name=d.name,
                weight=d.weight,
                score=round(value, 2),
                required=round(req, 2),
                gap=round(gap, 2),
                readiness_pct=round(min(value / req, 1.0) * 100, 1),
                status=_status(gap),
                reasons=reasons,
            )
        )

    overall = round(sum(r.weight * r.readiness_pct for r in results), 1)
    reds = [r for r in results if r.status == "red"]
    ambers = [r for r in results if r.status == "amber"]
    if any(r.id in FOUNDATION for r in reds) or len(reds) >= 2:
        verdict = "Not ready"
    elif reds or len(ambers) >= 2:
        verdict = "Ready with conditions"
    else:
        verdict = "Ready"

    by_dim = {r.id: r for r in results}
    actions = []
    for d in DIMENSIONS:
        for item in d.items:
            answer = assessment.answers[item.id]
            if answer <= 2:
                priority = d.weight * (by_dim[d.id].required - answer)
                actions.append(
                    Action(item.id, d.id, ITEMS_BY_ID[item.id].question,
                           ITEMS_BY_ID[item.id].action, round(priority, 3))
                )  # fmt: skip
    actions.sort(key=lambda a: (-a.priority, a.item_id))
    return ReadinessReport(results, overall, verdict, actions[:top_actions])
