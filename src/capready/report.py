"""Human-readable report rendering."""

from __future__ import annotations

from .scoring import ReadinessReport


def to_markdown(report: ReadinessReport) -> str:
    lines = [
        "# Capital Readiness Diagnostic",
        "",
        f"**Verdict: {report.verdict}** | Readiness index {report.overall_index:.0f}/100",
        "",
        "| Dimension | Score | Required | Gap | Status |",
        "|---|---:|---:|---:|---|",
    ]
    for d in report.dimensions:
        lines.append(
            f"| {d.name} | {d.score:.2f} | {d.required:.2f} | {d.gap:.2f} | {d.status.upper()} |"
        )

    raised = [d for d in report.dimensions if d.reasons]
    if raised:
        lines += ["", "## Why the bar is higher than 3.0", ""]
        for d in raised:
            lines.append(f"- **{d.name}**: " + "; ".join(d.reasons))

    if report.actions:
        lines += ["", "## Priority actions", ""]
        for i, a in enumerate(report.actions, 1):
            lines.append(f"{i}. **{a.action}** ({a.dimension}; weak area: {a.question})")
    return "\n".join(lines)
