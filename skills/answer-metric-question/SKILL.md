# Answer Metric Question

Use when the user asks for a GTM number.

1. Call `python3 scripts/query_metric.py list-metrics`.
2. Pick the certified metric that matches the words used.
3. Call `describe-metric` and check synonyms, exclusions, date logic, and do-not-confuse guidance.
4. If pipeline, win rate, ARR, churn, forecast, or coverage is ambiguous, ask or state the documented default.
5. Call `list-dimensions` before grouping.
6. Call `query-metric` with period and allowed group-by only.
7. Answer with value, metric name, definition, period, filters, date logic, owner, source, row count, and caveats.

Forbidden: raw SQL for certified numbers, invented filters, silent definition changes.
