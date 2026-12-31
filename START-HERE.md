# Start Here

This repo is a GTM brain template. It gives an AI agent governed context, shared definitions, repeatable skills, evals, and approval rules for revenue work.

You do not need to understand every file before you begin. Start with the fictional company, run the examples, then replace the fictional context with your own.

## What you need

- A GitHub account
- An agent harness that can read a repo and call tools, such as Claude Code, Cowork, Codex, Cursor, or Hermes
- Python 3 for the local synthetic-data examples

A harness is the app around the model. It lets the agent read files, call tools, run code, and follow permissions. Chat alone can read uploaded files, but it gives you weaker guardrails.

## Step 1: Make your copy

On GitHub, click **Use this template** and create your own repository. Make it private if you will add real company context.

If you are only testing, clone the template locally.

## Step 2: Open the repo in your agent harness

Open the folder in Claude Code, Cowork, Codex, Cursor, or Hermes.

Ask the agent:

```text
Read START-HERE.md, CLAUDE.md, and AGENTS.md. Explain what this repo does, where the fictional company context lives, and what rules you must follow before answering GTM questions.
```

The agent should explain the repo back to you before doing work.

## Step 3: Run the fictional company examples

Run the checks:

```bash
python3 scripts/validate_definitions.py
python3 scripts/validate_contracts.py
python3 scripts/run_golden_questions.py
```

Try these prompts before changing anything:

```text
What was qualified pipeline in 2026-Q3 by segment? Use the governed metric definition and show the definition, filters, date logic, and row count.
```

```text
Grade this deal against MEDDICC. Separate what was stated from what you inferred, and cite the source line for each claim.
```

```text
Write a forecast narrative from the synthetic deals. Use only governed definitions and flag any deal where the evidence is weak.
```

For numeric questions, the agent should call the metric tool. It should not invent SQL, filters, or definitions.

## Step 4: Replace the fictional company

Edit these files first:

- `context/company.md`
- `context/icp.md`
- `context/positioning.md`
- `context/offers.md`
- `context/competitors.md`
- `context/objections.md`
- `context/proof-points.md`
- `context/systems.md`

Keep it plain. Short, true statements beat polished marketing copy.

## Step 5: Replace the definitions

Review the metric definitions in `definitions/metrics/`.

For each metric, confirm:

- What counts
- What gets excluded
- Which date controls the period
- Which amount field gets summed
- Who owns the definition
- Which dimensions can slice the result
- Which nearby metric could get confused with it

If your team argues about a definition, write the argument down. The repo is where the decision lives after the argument.

## Step 6: Run the evals

Run the golden questions before you trust the brain:

```bash
python3 scripts/run_golden_questions.py
```

If an answer changes after you edit a definition, decide whether the change was intentional. Update the expected answer only after a human approves the definition change.

## Step 7: Connect real systems later

Start read-only. Connect CRM, warehouse, call, or Notion data only after the fictional examples work.

Rules:

- Secrets stay in `.env` or connector settings, never in Git.
- The agent drafts before it sends.
- The agent proposes CRM changes before it writes.
- Definition and permission changes require human approval.
- Every numeric answer shows the metric and definition used.

## Change management

The hard part is rarely the score math. The hard part is getting sales, marketing, finance, and CS to believe the same definition and use it under pressure.

Train the team on the menu. Show the near-duplicate terms. Let people challenge definitions in pull requests. Keep the approval gate visible until the agent earns trust.

RevOps builds the play once. Everybody runs that play. That is how you avoid AI sprawl across the org.

## How learning works

When the agent gets something wrong, capture the correction in `learning/inbox.md` with evidence.

The agent may propose a change to context, a skill, an example, or an eval. It may not silently change metric definitions, lifecycle stages, permissions, or approval rules.

Approved lessons become Git commits. Rejected lessons stay in `learning/rejected/` so the agent does not relearn them.

## Plain rule

Prompts guide. Tools constrain. Code computes. Humans approve.

Good luck out there. Go forth and operate 👋
