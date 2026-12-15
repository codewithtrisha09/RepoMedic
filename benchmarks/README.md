# Phase 6 — Synthetic repair benchmark

## Results (15 December 2026)

One full comparative trial, 20 authored synthetic Python cases, 60 case/configuration evaluations, 63 recorded generation attempts. Model: `gemini-3.1-flash-lite`. No provider errors were recorded in this trial. Pilot runs are excluded. The supplied attempt log was preserved and all 63 outcomes were independently replayed with the original restricted interpreter, without API calls. Summary and metadata were reconstructed from the supplied records; the dataset SHA-256 matches the supplied metadata.

| Metric | A: issue + signatures | B: source context | C: context + feedback |
|---|---:|---:|---:|
| First-attempt passes | 17/20 | 18/20 | 18/20 |
| Final passes | 17/20 | 18/20 | 19/20 |
| Final success | 85% | 90% | 95% |
| Requests | 20 | 20 | 23 |
| Multi-file passes | 3/4 | 3/4 | 4/4 |
| Total recorded seconds | 43.749 | 45.280 | 52.236 |
| Mean seconds per case | 2.187 | 2.264 | 2.612 |
| Median seconds per case | 1.438 | 1.500 | 1.704 |
| Mean seconds per request | 2.187 | 2.264 | 2.271 |

C improved by 10 percentage points over A and 5 over B in this trial, with three additional requests. This is descriptive, not evidence of statistical superiority.

## Method

A receives the issue, filenames and signatures; B additionally receives the full buggy source (not a retrieval ranking experiment). C uses B's input plus prior proposal and failed-check feedback on revisions. A/B have one attempt, C up to three. All use JSON output, temperature zero, sequential requests with five-second pacing and a restricted AST interpreter. The interpreter evaluates model functions against authored checks; model source is not executed directly as Python. The separate dataset verifier executes bundled authored source only. Do not use it with untrusted datasets. Recorded seconds include generation and local scoring, not pacing or total wall-clock time.

## Failure analysis

- Interval: A returned clamped numeric values rather than a Boolean membership predicate; B/C passed.
- Eligibility: A returned numeric values rather than predicates; B/C passed.
- Shipping: B and C initially added an unnecessary 10 to weight times rate. C received failed checks and removed the extra term on attempt two, passing both checks. A passed initially.
- Member: all modes proposed a loop, which the interpreter rejects as unsupported syntax. C exhausted three attempts. This is an evaluator compatibility limitation; retain the original invalid outcomes rather than silently rescoring.

## Reproduction

From this directory, using the existing RepoMedic Python environment:

```powershell
python benchmark.py --dry-run
# Optional new live trial; consumes quota. Use a new output directory.
python benchmark.py --env "..\.env" --cases all --out repeat_trial --budget 100
```

The original runner defaults to the three pilot cases unless `--cases all` is supplied. Keep the archived results unchanged. The request budget is per invocation. Never commit actual API credentials. The results directory contains only synthetic benchmark records; review before publishing.

## Limitations

Small synthetic dataset, one full trial, limited checks, unequal attempt budgets, fixed mode order, and evaluator restrictions. Revision feedback and final scoring use the same checks, so hidden-test generalisation is unverified. A is a context ablation, not a strong standalone coding baseline. C is a standalone approximation of the test-feedback strategy, not the production FastAPI/LangGraph pipeline. No claim of general repair accuracy, production live self-correction or secure sandboxing follows from this benchmark. The pilot and duplicate pilot logs were not supplied for this archive.
