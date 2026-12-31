# Learning Inbox

Capture a correction here the moment it happens — before the fix, not after. Every entry is a candidate change to a definition, a skill, a contract, or context. Nothing here is approved yet; this is the queue, not the record. An approved lesson moves to `learning/changelog.md`. A rejected one moves to `learning/rejected/` with the reason, so the agent does not propose the same fix twice.

## Why structured, not prose

A one-line note like "fixed the churn rate confusion" tells you nothing six months later: what changed, why, and whether it actually helped. Every entry below carries a before/after eval result, the same way every entry in `learning/changelog.md` and `learning/rejected/` does. The three files share one format so a lesson can move between them without being rewritten.

## Entry format

```
### <id> — <one-line summary>
- date: YYYY-MM-DD
- classification: context | definition | skill | data-contract | one-off-exception
- source: <who corrected the agent, and on what — a human message, a failed golden question, a support ticket>
- affected: <file path(s) that would change>
- proposed_change: <what would change, in one or two sentences>
- failing_golden_questions_before: <count — run `python3 scripts/run_golden_questions.py` first; should be 0 on a healthy main>
- owner: <who decides>
- status: open
```

`id` is `li-NNN` (learning-inbox number) or a short slug — anything stable enough to reference from `learning/changelog.md` or `learning/rejected/` later. Don't reuse the `gqNN` prefix; that's reserved for `evals/golden-questions.json` cases. `classification` matters because `definition` and `permission` changes always need human approval (see `governance/change-control.md`); `context` and `one-off-exception` entries can move faster.

`failing_golden_questions_before` is the baseline. If it isn't 0, something is already broken on `main` — fix that first, separately, before layering a new proposal on top of an already-failing suite.

## Worked example (fictional, for format reference only)

```
### li-001 — "churn rate" is ambiguous between logo and ARR churn
- date: 2026-12-20
- classification: definition
- source: Jeff corrected the agent in Slack after it answered "churn rate" with logo_churn_rate when he meant arr_churn_rate
- affected: definitions/metrics/arr-churn-rate.yml, definitions/metrics/logo-churn-rate.yml
- proposed_change: add a clarification_trigger to both metrics so "churn rate" without a qualifier prompts the agent to ask which one, instead of guessing
- failing_golden_questions_before: 0
- owner: @jeff266
- status: open
```

This example resolved to `learning/changelog.md#li-001` once approved. See that file for what the entry looks like after a decision is made.
