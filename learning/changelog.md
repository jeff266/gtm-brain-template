# Learning Changelog

Approved lessons land here. An entry only gets added after it clears the decision rule in `governance/change-control.md`: the full eval suite ran before and after, nothing regressed, and an owner signed off. This file is the record of what changed and why — read it before proposing something that sounds familiar.

## Entry format

```
### <id> — <one-line summary>
- date: YYYY-MM-DD
- owner: <who approved it>
- source: <the correction or evidence that started this, usually copied from learning/inbox.md>
- affected: <file path(s) changed>
- failing_golden_questions_before: <count>
- failing_golden_questions_after: <count — must not be greater than before>
- validators: <pass | fail — validate_definitions.py, validate_contracts.py, pytest>
- decision: kept
- tie_break: <only if this proposal tied with another on eval result — note which was simpler and why it won; omit otherwise>
```

## The decision rule, restated

A proposal is eligible to land here only if:
1. `failing_golden_questions_after` <= `failing_golden_questions_before` (no new eval regressions — ties are fine, improvements are fine, a new failure is not)
2. `scripts/validate_definitions.py`, `scripts/validate_contracts.py`, and `pytest tests/` all pass
3. An owner approved the exact text/fields/permissions being changed — not a description of the change, the actual diff

If a proposal fails any of these, it goes to `learning/rejected/` instead, tagged `crash` (failed a validator) or `discard` (passed validation, rejected on the merits). See `learning/rejected/README.md`.

When two proposals solve the same problem and land on an identical eval result, the simpler one wins: fewer new fields, fewer files touched, a shorter clarification trigger over a longer one, reusing an existing measure type over adding a new one. Log which one won and why in `tie_break`.

## Worked example (fictional, for format reference only)

```
### li-001 — "churn rate" is ambiguous between logo and ARR churn
- date: 2026-12-21
- owner: @jeff266
- source: learning/inbox.md#li-001 — Jeff corrected the agent in Slack after it answered with logo_churn_rate when he meant arr_churn_rate
- affected: definitions/metrics/arr-churn-rate.yml, definitions/metrics/logo-churn-rate.yml
- failing_golden_questions_before: 0
- failing_golden_questions_after: 0
- validators: pass
- decision: kept
```
