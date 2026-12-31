# Rejected Lessons

Rejected proposals stay here with the reason so the agent does not propose the same fix twice. A rejection is not a failure of the process — most proposals that get caught here are doing their job, catching a bad idea before it reaches `main`.

## Two kinds of rejection

Keep these separate; they mean different things to a future agent reading this file.

- **`crash`** — the proposal never reached human review. It failed `validate_definitions.py`, `validate_contracts.py`, `run_golden_questions.py`, or `pytest tests/` before anyone judged it on the merits. Usually a malformed YAML field, a registry/yml mismatch, or a golden-question value that was guessed instead of computed by actually running the tool. Fix the mechanics and resubmit — a `crash` says nothing about whether the underlying idea was good.
- **`discard`** — the proposal passed every validator and still got rejected by an owner, because it regressed a golden question, because it solved the wrong problem, or because a simpler alternative won the tie-break. A `discard` is a judgment call and the reason matters more than for a `crash`.

## Entry format

```
### <id> — <one-line summary>
- date: YYYY-MM-DD
- status: crash | discard
- source: <where this came from — learning/inbox.md#<id>, a PR number, a Slack correction>
- affected: <file path(s) the proposal would have changed>
- failing_golden_questions_before: <count>
- failing_golden_questions_after: <count, if the proposal got far enough to run the suite — omit for a crash caught by a validator>
- reason: <why it was rejected — be specific enough that the agent recognizes this exact proposal if it comes back reworded>
```

## Never edit an existing golden question to make a failing proposal pass

This is the one rule that matters more than the others. If a proposal fails because an existing golden question in `evals/golden-questions.json` disagrees with it, the fix is almost never to change that golden question's expected value — that's moving the goalposts, not fixing the proposal. Reject it here instead, with the golden question id in `reason`. The only time an existing expected value should change is a genuine data refresh or an approved redefinition of that metric, logged in `learning/changelog.md` on its own, separate from whatever proposal was failing against it. Adding *new* golden questions to cover a *new* metric in the same PR that introduces it is normal and expected — that's not touching the evaluator, that's adding ground truth for something that didn't exist before.

## Worked examples (fictional, for format reference only)

```
### li-002 — crash: new onboarding_sla metric used a made-up measure type
- date: 2026-12-19
- status: crash
- source: learning/inbox.md#li-002
- affected: definitions/metrics/onboarding-sla.yml
- failing_golden_questions_before: 0
- reason: proposal used measure.type "sla_breach_rate", which scripts/query_metric.py does not implement — validate_definitions.py doesn't catch missing engine support, but run_golden_questions.py failed with a ValueError. Needs a real measure type (ratio, with an SLA-breach filter, would work) before resubmitting.
```

```
### li-003 — discard: redefine GRR to include expansion
- date: 2026-12-22
- status: discard
- source: learning/inbox.md#li-003 — a rep asked why GRR didn't credit upsell
- affected: definitions/metrics/grr.yml
- failing_golden_questions_before: 0
- failing_golden_questions_after: 0
- reason: this is the standard definition of NRR, not GRR — the rep wanted nrr.yml, which already exists and already includes expansion (include_expansion: true). Pointed them at the existing metric instead of redefining GRR out from under every report that depends on the current definition.
```
