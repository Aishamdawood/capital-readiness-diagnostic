# Architecture and method

```mermaid
flowchart LR
  P[Program profile] --> R[Required maturity]
  Q[Questionnaire] --> S[Dimension scoring]
  R --> G[Gap analysis]
  S --> G
  G --> V[Verdict]
  G --> A[Priority actions]
  V --> O[Report]
  A --> O
```

## Method

1. **Framework** (`framework.py`): six dimensions, four items each, rated 1 to 5. Each item carries
   the action to take if it scores low.
2. **Validation** (`models.py`): Pydantic models reject missing, unknown, or out-of-range answers.
3. **Required maturity** (`scoring.required_levels`): start at 3.0, add profile-driven uplifts, cap at
   4.5. Each uplift records a human-readable reason.
4. **Scoring** (`scoring.score`): dimension score = item mean; gap = max(0, required - score);
   readiness % = min(score / required, 1); overall index = weight-averaged readiness %.
5. **Verdict**: "Not ready" if governance or front-end is red, or two or more dimensions are red.
   "Ready with conditions" if any dimension is red, or two or more are amber. Otherwise "Ready".
6. **Actions**: items scoring 2 or below, ranked by `weight x (required - answer)`, top 8 shown.

## Design decisions

- **Explainable by construction.** No weights are hidden; every number traces to a rule.
- **Foundations gate the verdict.** A strong index cannot mask weak governance or front-end
  definition, mirroring how late-stage problems usually trace back to early decisions.
- **Pure core.** `scoring.py` has no I/O, so the same logic runs in the CLI, the browser demo, and any
  future API or agent tool.

## Known limitations

See the README. The main gap is calibration: thresholds reflect judgment, not data.
