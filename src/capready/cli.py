"""Command line: ``capready assess`` and ``capready template``."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from .framework import ITEMS_BY_ID
from .models import Assessment
from .report import to_markdown
from .scoring import score


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="capready", description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    a = sub.add_parser("assess", help="Score an assessment file")
    a.add_argument("--input", type=Path, required=True)
    a.add_argument("--format", choices=["markdown", "json"], default="markdown")
    t = sub.add_parser("template", help="Write a starter assessment file")
    t.add_argument("--out", type=Path, default=Path("assessment.json"))
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.command == "template":
        template = {
            "profile": {"concurrent_projects": 1, "local_content": "low",
                        "timeline_pressure": "normal", "stakeholder_entities": 1, "capex_busd": 1.0},
            "answers": {item_id: 3 for item_id in ITEMS_BY_ID},
        }  # fmt: skip
        args.out.write_text(json.dumps(template, indent=2))
        print(f"Wrote starter assessment to {args.out}")
        return 0

    assessment = Assessment.model_validate_json(args.input.read_text())
    report = score(assessment)
    print(json.dumps(report.to_dict(), indent=2) if args.format == "json" else to_markdown(report))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
