# Deal Desk

Deal desk practices live on top of the opportunity record, not beside it. Two fields carry the governed signal: `discount_pct` and `has_exception` on `opportunities.csv`, plus the detail trail in `deal_exceptions.csv`.

## What counts as an exception

Four exception types: `discount` (above the standard discount band), `non_standard_terms`, `multi_year`, and `custom_msa`. A deal can carry more than one; `deal_exceptions.csv` holds one row per request, not one row per deal.

## Thresholds and routing

Replace these with your own numbers before using this in production:

- Discounts under the standard band approve at the AE/manager level and never touch `deal_exceptions.csv`.
- Discounts at or above the standard band, any non-standard legal term, any multi-year structure, or any custom MSA routes to deal desk and gets a row in `deal_exceptions.csv` with `requested_date`, `approver`, and `status`.
- `approved_date` is blank until a human approves. A rejected request stays in the file with `status: rejected` so the pattern is visible later, not deleted.

## Metrics this feeds

- `deal_desk_exception_rate` — share of closed-won new business deals that needed deal desk.
- `discount_depth_avg` — average discount on closed-won deals, including zero-discount deals.
- `deal_desk_cycle_time_days` — days from request to approval, approved requests only.
- `non_standard_terms_rate` — share of exceptions that are not a simple discount.

## Approval rule

A discount, non-standard term, multi-year structure, or custom MSA is a writeback-style action. Prepare the approval packet (exact discount, term, expiry) and wait for deal desk sign-off before it is reflected anywhere a rep or finance would read it as approved. Do not infer approval from a verbal "that should be fine."
