# Sales Engineering

Sales engineering engagements are tracked separately from the opportunity record in `se_engagements.csv`, with one row per POC, POV, demo, or technical validation. `opportunities.csv` carries a lightweight `is_se_engaged` flag so attach rate can be computed without joining two files.

## Engagement types

- `demo` — standard product walkthrough, usually no formal outcome tracked beyond the deal's own stage.
- `poc` / `pov` — scoped technical proof against the prospect's own data or environment, with a stated start and end date and a win/lose/no-decision outcome.
- `technical_validation` — security review, architecture review, or integration check that must complete before the deal can move forward, whether or not it has a win/lose outcome of its own.

## Entry and exit criteria

Replace these with your own team's agreement:

- A POC/POV needs a written success criteria document before `start_date` is set. No criteria, no POC.
- `end_date` is set only when the engagement actually concluded, not when it went quiet. An engagement with no written outcome after 30 days should be flagged in `deal-hygiene` review, not left open indefinitely.
- `outcome` is `won`/`lost` only when it maps to the opportunity's own `Closed Won`/`Closed Lost` stage. `no_decision` is for a technical win where the deal still died on commercial terms, or died for reasons unrelated to the technical evaluation.

## Metrics this feeds

- `poc_win_rate` — technical win rate, isolated from commercial win rate.
- `technical_validation_completion_rate` — share of engagements that actually closed out.
- `se_attach_rate` — how often SE gets engaged at all, and on which segment of deals.
- `avg_se_cycle_days` — how long POCs/POVs actually run versus how long they were scoped to run.

## Working with deal review

A deal with `is_se_engaged: true` and no `se_engagements.csv` row is a data hygiene problem: flag it the same way `deal-hygiene` flags a missing qualification reason. A deal desk exception and an open SE engagement on the same opportunity usually means the technical and commercial tracks are moving at different speeds — call that out explicitly in a deal review rather than averaging over it.
