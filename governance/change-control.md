# Change Control

Definition, lifecycle, stage, permission, and approval-rule changes need a pull request, business reason, owner approval, eval update, and changelog entry.

The agent may propose. Humans decide.

## The decision rule

A proposal is approvable only if it clears all three:

1. **No eval regression.** The number of failing cases in `python3 scripts/run_golden_questions.py` after the change is not greater than before. Improving the count is good; holding it at 0 is fine; a new failure is an automatic no, whatever the business reason.
2. **All validators pass.** `scripts/validate_definitions.py`, `scripts/validate_contracts.py`, and `pytest tests/` all exit clean. A proposal that fails here never reaches the "humans decide" step — it's a `crash`, not a `discard` (see `learning/rejected/README.md`).
3. **An owner approves the actual diff.** Not a summary of the change — the real field values, the real permission scope, the real recipient if it's a writeback. Changed text, recipient, record, field, or timing voids a prior approval, same as everywhere else in this repo's approval rules.

When two proposals reach the same eval result, the simpler one wins: fewer new fields, fewer files touched, reusing an existing measure type in `scripts/query_metric.py` over adding a new one, a shorter clarification trigger over a longer one. Record which one won and why in `learning/changelog.md`.

## The evaluator doesn't move to make a metric pass

`scripts/validate_definitions.py`, `scripts/validate_contracts.py`, `scripts/run_golden_questions.py`, and the `pytest` suite are what every proposal gets graded against — they stay independent of whatever they're grading. A PR that changes a metric's logic should not also change the validator logic that checks it. The one narrow exception: adding *new* golden questions to cover a *new* metric introduced in the same PR is normal (that's new ground truth, not a moved goalpost). Editing an *existing* golden question's expected value to make a failing proposal pass is not — that always needs its own separate, explicitly justified entry in `learning/changelog.md` (a genuine data refresh, an approved redefinition), never bundled into the PR it happens to unblock.

## Where this is tracked

Open proposals live in `learning/inbox.md`. Approved ones move to `learning/changelog.md` with their before/after eval numbers. Rejected ones move to `learning/rejected/`, split into `crash` (failed a validator, never reached human review) and `discard` (passed validation, rejected on the merits) — see `learning/rejected/README.md` for the format and why the split matters.
