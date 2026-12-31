# Capture Learning

Use when a human corrects the agent.

Record the correction as a new entry in `learning/inbox.md`, in the structured format that file defines (id, date, classification, source, affected files, proposed change, failing-golden-questions baseline, owner, status). Classify the lesson as context, definition, skill, data contract, or one-off exception. Definition and permission changes require human approval.

Before writing the entry, run `python3 scripts/run_golden_questions.py` to record the current failing-case count as the baseline — that number is what the eventual decision in `governance/change-control.md` gets compared against. Don't guess it.

Once a decision is made, move the entry out of the inbox: approved lessons go to `learning/changelog.md` with the after-change eval numbers; rejected ones go to `learning/rejected/`, tagged `crash` or `discard` per that file's rule. Never leave a decided entry sitting in `learning/inbox.md` — it stops being the open queue and starts being stale history.
