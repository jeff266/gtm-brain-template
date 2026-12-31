# Onboarding Handoff

Use when handing a closed-won deal to implementation, or reviewing onboarding status for an account.

1. Confirm the subscription exists in `subscriptions.csv` before creating or referencing an onboarding record.
2. For a new handoff, draft the kickoff record (account, subscription, CSM owner, services attached) as a proposal. Creating the actual project, calendar invite, or CSM assignment in an outside system is a writeback-style action: prepare the approval packet and wait for sign-off before it is created.
3. For a status question, report `status` (`in_progress`, `live`, or `stalled`) exactly as recorded, plus days since `kickoff_date`. Do not say "on track" or "at risk" without citing the status field and the elapsed time.
4. For a stalled onboarding, name the evidence (status, days stalled, last recorded note) and route it to the CSM owner rather than resolving it unilaterally.
5. For a portfolio question, call `query-metric time_to_first_value_days`, `onboarding_completion_rate`, or `stalled_onboarding_rate` rather than estimating.

Forbidden: creating a live kickoff record without approval, and reporting a stalled onboarding as merely slow.
