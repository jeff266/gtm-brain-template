# GTM Brain Template

Steal this repo. Make it yours. Teach your agent how your revenue team actually works.

This template gives an agent governed context, shared definitions, repeatable skills, synthetic data, evals, and approval rules. Students start with a fictional company, prove the agent follows the definitions, then replace the fictional context with their own.

Feed an agent stale data and it will write a confident brief on the wrong company. The same thing happens with definitions. If pipeline means three different things across sales, marketing, and finance, the agent will pick one and sound sure about it.

This repo makes the choice visible.

## What is inside

- `START-HERE.md` for the student path
- `context/` for company, ICP, positioning, offers, competitors, objections, proof, and systems
- `definitions/` for metric definitions, lifecycle rules, and stage rules — sales-led funnel, PLG/usage-based motions, deal desk, sales engineering, implementation, and efficiency metrics (CAC, LTV:CAC, Rule of 40)
- `semantic/` for entities, dimensions, and the governed menu
- `skills/` for repeatable GTM jobs
- `playbooks/` for routing, SLAs, approvals, data hygiene, change management, deal desk, sales engineering, and implementation
- `contracts/` for synthetic data contracts
- `examples/fictional-company/` for Northstar Ops, a fictional B2B SaaS company with synthetic data
- `scripts/query_metric.py` for governed metric queries over synthetic CSV files
- `evals/` for golden questions and failure cases
- `learning/` for corrections, proposals, rejected lessons, and changelog entries
- `governance/` for metric lifecycle, change control, tool policy, and approval packets

## First run

Open the repo in Claude Code, Cowork, Codex, Cursor, Hermes, or another agent harness that can read files and call tools.

Then run:

```bash
python3 scripts/validate_definitions.py
python3 scripts/validate_contracts.py
python3 scripts/query_metric.py list-metrics
python3 scripts/query_metric.py query-metric qualified_pipeline --period 2026-Q3 --group-by segment
python3 scripts/run_golden_questions.py
```

Ask the agent:

```text
Read START-HERE.md, CLAUDE.md, and AGENTS.md. Explain what this repo does, where the fictional company context lives, and what rules you must follow before answering GTM questions.
```

## The operating rule

Prompts guide. Tools constrain. Code computes. Humans approve.

Good luck out there. Go forth and operate 👋

## License

MIT. Use it, fork it, adapt it for your team, and keep the fictional data labeled fictional when you share examples.
