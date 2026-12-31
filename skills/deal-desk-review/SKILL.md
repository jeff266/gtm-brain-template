# Deal Desk Review

Use when reviewing a deal for discount depth, non-standard terms, or deal desk exception history.

1. Pull the opportunity's `discount_pct` and `has_exception` fields.
2. If `has_exception` is true, look up the matching rows in `deal_exceptions.csv` for type, requested date, approver, and status.
3. Compare the discount against `discount_depth_avg` for the same segment (call `query-metric discount_depth_avg --group-by segment`) so the number has context, not just a raw percentage.
4. State whether the exception was approved, rejected, or still pending. Pending exceptions are not approved; do not imply otherwise.
5. If asked to approve, change, or override an exception, prepare an approval packet (record ID, field, before, after, evidence, reason, risk, approver, expiry) and wait for deal desk sign-off. Do not write back a status change without it.

Forbidden: inventing a discount approval, treating a pending exception as approved, or averaging over rejected exceptions when reporting discount depth.
