"""The diagnostic framework: six dimensions, four questions each, rated 1 (absent) to 5 (best practice).

This is an original, illustrative framework for portfolio and learning purposes.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Item:
    id: str
    question: str
    action: str


@dataclass(frozen=True)
class Dimension:
    id: str
    name: str
    weight: float
    items: tuple[Item, ...]


DIMENSIONS: tuple[Dimension, ...] = (
    Dimension(
        "governance",
        "Governance & decision rights",
        0.20,
        (
            Item(
                "gov_gates",
                "Stage-gate criteria are defined and enforced, and projects have been stopped or redirected at gates.",
                "Define explicit gate criteria and give the gate board authority to stop or redirect projects.",
            ),
            Item(
                "gov_owner",
                "One accountable executive owns delivery outcomes, with authority matching the accountability.",
                "Appoint a single accountable program executive with documented authority.",
            ),
            Item(
                "gov_rights",
                "Decision rights are documented and followed across owner, PMC and contractors.",
                "Publish a decision-rights matrix (RACI/DACI) and retire ambiguous approval paths.",
            ),
            Item(
                "gov_escalate",
                "Issues reach a decision-maker within days, not weeks.",
                "Set escalation SLAs and a standing weekly decision forum.",
            ),
        ),
    ),
    Dimension(
        "front_end",
        "Front-end definition",
        0.20,
        (
            Item(
                "fe_feed",
                "FEED (front-end engineering design) is substantially complete before the investment decision.",
                "Hold FID until FEED maturity meets a defined threshold, or explicitly price the residual risk.",
            ),
            Item(
                "fe_scope",
                "Scope is frozen at FID with a formal change-control process.",
                "Install change control with a cost and schedule impact review for every scope change.",
            ),
            Item(
                "fe_baseline",
                "Cost and schedule baselines are tested against comparable past projects.",
                "Run reference-class forecasting on baselines before approval.",
            ),
            Item(
                "fe_reqs",
                "Requirements and interfaces are stable and agreed with stakeholders.",
                "Run a requirements and interface freeze review with all stakeholders.",
            ),
        ),
    ),
    Dimension(
        "delivery_capacity",
        "Delivery capacity",
        0.15,
        (
            Item(
                "dc_owner_team",
                "The owner team can oversee contractors on a program of this size.",
                "Fill key owner-team roles with experienced leads, using secondments or an integrated PMC.",
            ),
            Item(
                "dc_controls",
                "Project controls (planning, cost, risk) are staffed and use consistent tools and data.",
                "Standardize controls tooling and data definitions across projects.",
            ),
            Item(
                "dc_pmo",
                "A PMO provides portfolio visibility and enforces standards.",
                "Establish a PMO with portfolio dashboards and enforced reporting standards.",
            ),
            Item(
                "dc_load",
                "Delivery capacity has been checked against the number of concurrent projects.",
                "Run a capacity-versus-demand check and re-sequence projects that exceed capacity.",
            ),
        ),
    ),
    Dimension(
        "contracting",
        "Contracting & procurement",
        0.15,
        (
            Item(
                "ct_strategy",
                "Contract models fit each package's risk and scope maturity.",
                "Review each package's contract model against scope maturity and risk allocation.",
            ),
            Item(
                "ct_vendor",
                "Contractor performance is measured regularly, with consequences and incentives.",
                "Introduce a contractor scorecard with performance-linked incentives.",
            ),
            Item(
                "ct_longlead",
                "Long-lead items are identified early and procured on a critical-path schedule.",
                "Place long-lead orders early with expediting and delivery-slot tracking.",
            ),
            Item(
                "ct_claims",
                "Change orders and claims are tracked, trended and resolved quickly.",
                "Create a change-order and claims log with trending and a fast-resolution process.",
            ),
        ),
    ),
    Dimension(
        "schedule_cost",
        "Schedule & cost control",
        0.15,
        (
            Item(
                "sc_integrated",
                "An integrated schedule links engineering, procurement, construction and commissioning.",
                "Build an integrated master schedule that includes owner and contractor interfaces.",
            ),
            Item(
                "sc_risk",
                "Schedule and cost risk are quantified, not just listed, and drive contingency.",
                "Run quantitative schedule and cost risk analysis and set contingency from the results.",
            ),
            Item(
                "sc_evm",
                "Progress is measured objectively (earned value or equivalent), not by self-reported percent complete.",
                "Adopt objective progress measurement with defined rules of credit.",
            ),
            Item(
                "sc_warning",
                "Leading indicators trigger intervention before milestones are missed.",
                "Define early-warning triggers (float erosion, productivity drift) with named owners.",
            ),
        ),
    ),
    Dimension(
        "market",
        "Market & supply-chain capacity",
        0.15,
        (
            Item(
                "mk_capacity",
                "Contractor and supplier capacity has been tested against demand from other concurrent programs.",
                "Run a market-capacity study and secure framework agreements early.",
            ),
            Item(
                "mk_local",
                "Local-content and localization targets are planned and achievable within the schedule.",
                "Build a local-content plan with supplier development tied to the schedule.",
            ),
            Item(
                "mk_labor",
                "Labor mobilization, accommodation and logistics are planned for peak demand.",
                "Plan peak workforce, camps and logistics with contractors before award.",
            ),
            Item(
                "mk_regulator",
                "Permits, utilities and authority interfaces are mapped and owned.",
                "Map permit and utility interfaces and assign an owner and date for each.",
            ),
        ),
    ),
)

ITEMS_BY_ID: dict[str, Item] = {i.id: i for d in DIMENSIONS for i in d.items}
DIMENSION_OF: dict[str, str] = {i.id: d.id for d in DIMENSIONS for i in d.items}
