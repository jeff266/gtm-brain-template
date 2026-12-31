# SE Scoping

Use when scoping, tracking, or reporting on a sales engineering engagement (POC, POV, demo, or technical validation).

1. Check `se_engagements.csv` for an existing row on the opportunity before assuming none exists.
2. For a new POC/POV, confirm written success criteria exist before treating `start_date` as set. No criteria is a flag, not a formality.
3. For a status question, report `type`, `start_date`, `end_date` (or "still open" if blank), and `outcome` exactly as recorded. Do not infer a win from a quiet engagement.
4. For a portfolio question ("how are our POCs doing"), call `query-metric poc_win_rate` and `query-metric technical_validation_completion_rate` rather than estimating from memory.
5. Flag any opportunity with `is_se_engaged: true` and no matching `se_engagements.csv` row as a data hygiene gap.

Forbidden: declaring a POC won or lost without a recorded outcome, and treating `demo` engagements as having the same win/loss meaning as `poc`/`pov`.
