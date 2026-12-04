# Capital Readiness Diagnostic

![CI](https://github.com/Aishamdawood/capital-readiness-diagnostic/actions/workflows/ci.yml/badge.svg)
**[Live demo](https://aishamdawood.github.io/capital-readiness-diagnostic/docs/index.html)** · Python 3.10+ · MIT

Is the organization actually **set up to deliver** its capital program? This tool scores six
dimensions of readiness against the maturity **this specific program needs**, gives a verdict, and
ranks the actions that close the biggest gaps. A **GCC giga-project lens** raises the bar when the
program runs many concurrent projects, has high local-content targets, a compressed timeline, or
many government entities.

> **Note:** the framework, weights, and thresholds are an original, illustrative model built for
> learning and portfolio purposes. The sample profile is synthetic, not a client assessment.

## The idea

Most readiness checks use one fixed bar. But a USD 15B program with eight concurrent projects, a
compressed timeline, and five government entities needs *more* governance and control maturity than a
single small project. The diagnostic makes that explicit:

1. **Required maturity** per dimension starts at 3.0 and rises with program stress, each rise tied to
   a stated reason (so the output explains itself).
2. **Actual maturity** is the mean of four 1-to-5 questions per dimension.
3. **Gap** = required minus actual, graded green / amber / red.
4. A **verdict** applies one rule that matters: weak foundations (governance or front-end
   definition) make a program "Not ready", however strong the rest looks.

## Architecture

```mermaid
flowchart LR
  P[Program profile<br/>scale, timeline, entities] --> R[Required maturity<br/>GCC giga-project lens]
  Q[Questionnaire<br/>24 items, 6 dimensions] --> S[Dimension scoring<br/>mean of item answers]
  R --> G[Gap analysis<br/>required minus actual]
  S --> G
  G --> V[Readiness verdict<br/>index, RAG, foundation rule]
  G --> A[Priority actions<br/>weighted by gap]
  V --> O[Report<br/>Markdown, JSON, browser demo]
  A --> O
```

## Technology

| Technology | Used for |
|---|---|
| **Python 3.10+** | Frozen dataclasses for results; a pure scoring core with no I/O |
| **Pydantic v2** | Validated inputs: profile ranges, allowed values, and an assessment validator that rejects missing, unknown, or out-of-range answers |
| **Rule-based scoring** | Transparent, explainable logic instead of a black box: every uplift to the required bar carries a reason |
| **argparse** | Dependency-free CLI (`capready assess`, `capready template`) |
| **pytest + ruff** | 18 tests: framework integrity, validation, scoring rules, verdict logic, action ranking, CLI |
| **GitHub Actions** | Lint and tests on Python 3.10 to 3.12 for every push |
| **Vanilla JS + SVG** | Browser demo with a live radar chart (`docs/index.html`), using the same rules |

## Quickstart

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"

capready assess --input data/sample_assessment.json          # Markdown report
capready assess --input data/sample_assessment.json --format json
capready template --out my_assessment.json                   # starter file to fill in
```

### Example output (synthetic giga-project)

```text
# Capital Readiness Diagnostic

**Verdict: Not ready** | Readiness index 68/100

| Dimension | Score | Required | Gap | Status |
|---|---:|---:|---:|---|
| Governance & decision rights | 2.25 | 3.75 | 1.50 | RED |
| Front-end definition | 2.00 | 3.70 | 1.70 | RED |
| Delivery capacity | 3.00 | 3.30 | 0.30 | GREEN |
| Contracting & procurement | 2.50 | 3.30 | 0.80 | AMBER |
| Schedule & cost control | 2.50 | 3.80 | 1.30 | RED |
| Market & supply-chain capacity | 2.50 | 3.80 | 1.30 | RED |
```

## The six dimensions

| Dimension | Weight | What it asks |
|---|---:|---|
| Governance & decision rights | 20% | Gate discipline, one accountable executive, decision rights, escalation speed |
| Front-end definition | 20% | FEED maturity, scope freeze, tested baselines, stable requirements |
| Delivery capacity | 15% | Owner team, project controls, PMO, capacity versus concurrent load |
| Contracting & procurement | 15% | Contract fit, vendor performance, long-lead items, claims |
| Schedule & cost control | 15% | Integrated schedule, quantified risk, objective progress, early warnings |
| Market & supply-chain capacity | 15% | Contractor capacity, local content, labor mobilization, permits |

## How the bar rises (the GCC lens)

| Factor | Effect on required maturity |
|---|---|
| 5+ concurrent projects (10+) | +0.3 (+0.6) to delivery capacity and market capacity |
| Local-content requirement (medium, high) | +0.25, +0.5 to market capacity |
| Compressed timeline | +0.5 governance, +0.5 schedule and cost, +0.3 front-end |
| 3+ (6+) government or owner entities | +0.25 (+0.5) to governance |
| Capex USD 2B+ (10B+) | front-end +0.2 (+0.4), contracting +0.15 (+0.3), schedule and cost +0.15 (+0.3) |

The required level is capped at 4.5. Status: gap of 1.0 or more is red, 0.4 or more is amber.
All rules live in `src/capready/scoring.py` and are easy to change.

## Project layout

```text
src/capready/  framework.py (dimensions, items, actions), models.py, scoring.py, report.py, cli.py
tests/         framework, models, scoring, CLI
data/          synthetic sample assessment
docs/          index.html (front page + live demo), architecture.md
```

## Live demo (GitHub Pages)

In the repository settings choose **Pages**, then **Deploy from a branch**, branch `main`, folder
`/docs`. The page appears at `https://aishamdawood.github.io/capital-readiness-diagnostic/`.

## Limitations and roadmap

- Weights, thresholds, and uplifts are judgment-based, not statistically calibrated.
- Self-assessed answers are only as honest as the people answering; compare several respondents.
- Planned: multi-respondent scoring, evidence fields per answer, and links into the sibling projects
  (the reference-class forecaster for baseline checks, the schedule risk engine for quantified risk).

## License

MIT
