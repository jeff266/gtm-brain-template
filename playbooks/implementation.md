# Implementation and Onboarding

The repo's funnel stopped at the deal before this playbook existed. `onboarding.csv` picks the account up at `kickoff_date` (tied to `subscription_id`) and carries it through `go_live_date` or `status: stalled`.

## Statuses

- `in_progress` — kicked off, not yet live, not stalled. The default state; most recent cohorts sit here.
- `live` — reached `go_live_date`. This is the only status that counts toward `time_to_first_value_days`.
- `stalled` — kickoff happened, go-live did not, and nobody is actively moving it. A stalled onboarding is a leading indicator for churn, not a churn event itself; it is not read back into any ARR metric.

## Ownership

Every row has a `csm_owner`. `services_attached` records whether paid professional services rode along with the subscription — it says nothing about whether that services work is finished.

## Metrics this feeds

- `time_to_first_value_days` — kickoff to go-live, live onboardings only.
- `onboarding_completion_rate` — share of a kickoff cohort that reached live.
- `services_attach_rate` — share of onboardings with services attached.
- `stalled_onboarding_rate` — share of a kickoff cohort that stalled.

## Handoff rule

Sales-to-implementation handoff is a writeback-style action the first time it touches a system outside this repo (a project record, a kickoff calendar invite, a CSM assignment). Treat it like any other writeback: draft, approval packet, human sign-off, then the write. A stalled onboarding that needs executive attention is also not something the agent resolves on its own — flag it, cite the evidence (`kickoff_date`, days elapsed, last note), and route it to the CSM owner.

## Working with customer health

A stalled or slow-to-value onboarding is CS context, the same way a stale open deal is sales context. Surface it in `customer-health`-style reviews and in QBR prep, but do not let it silently affect ARR, GRR, or NRR numbers — those stay sourced from `subscriptions.csv` and `subscription_events.csv` only.
