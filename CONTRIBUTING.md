# Contributing

Thanks for helping improve the GTM Brain Template.

## Ground rules

- Keep examples fictional unless you have permission to share real material.
- Strip client, student, guest, and customer details before opening a pull request.
- Definition changes need a business reason, owner approval, eval updates, and a changelog entry.
- Skill changes need an example or eval case that shows the failure being fixed.
- Docs should stay plain. Define technical terms. Prefer concrete examples over abstract summaries.

## Before you open a pull request

Run:

```bash
python3 scripts/validate_definitions.py
python3 scripts/validate_contracts.py
python3 scripts/run_golden_questions.py
python3 -m unittest discover -s tests -v
```

## Definition changes

State what counts, what gets excluded, which date controls the period, who owns the definition, and which nearby metric could get confused with it. Update the YAML file, `definitions/registry.json`, and golden questions together.
