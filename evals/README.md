# Evals

Golden questions test whether the agent picks the right metric, uses allowed dimensions, states evidence, asks when terms are ambiguous, and waits for approval before writeback-style actions.

Run:

```bash
python3 scripts/run_golden_questions.py
```

Numeric cases run through the governed query tool. Clarification and approval cases need human or model review in v0, with deterministic checks on the required behavior labels.
