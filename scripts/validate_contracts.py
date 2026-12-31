#!/usr/bin/env python3
import csv, json, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/"examples/fictional-company/data"
contracts={
 "accounts.csv":["account_id","name","segment","industry","region","owner","is_test"],
 "contacts.csv":["contact_id","account_id","name","title","lifecycle_stage","mql_date","source","is_test"],
 "opportunities.csv":["opportunity_id","account_id","type","stage","amount","created_date","close_date","forecast_category","source","owner","is_test"],
 "subscriptions.csv":["subscription_id","account_id","segment","owner","start_date","arr","status","is_test"],
 "subscription_events.csv":["event_id","account_id","segment","owner","event_date","type","arr_delta","is_test"],
 "activities.csv":["activity_id","opportunity_id","account_id","type","date","summary","stated_facts"],
 "targets.csv":["period","segment","target_bookings"],
 "financials.csv":["period","period_start_date","period_end_date","revenue","opex_total","gross_margin_pct","sales_marketing_spend","new_customers_count","customer_count_total","logo_churn_rate_annual","arr_growth_rate_yoy","is_test"],
 "trials.csv":["trial_id","account_id","contact_id","plan_type","source","trial_start_date","trial_end_date","pql_date","activated_date","converted","conversion_date","arr_value","is_test"],
 "product_usage_events.csv":["event_id","account_id","contact_id","event_date","event_type","feature","is_test"],
 "usage_consumption.csv":["consumption_id","account_id","period","period_end_date","committed_units","actual_units","overage_units","overage_revenue","is_test"],
 "deal_exceptions.csv":["exception_id","opportunity_id","account_id","type","discount_pct","requested_date","approved_date","approver","status","is_test"],
 "se_engagements.csv":["engagement_id","opportunity_id","account_id","se_owner","type","start_date","end_date","outcome","is_test"],
 "onboarding.csv":["onboarding_id","account_id","subscription_id","kickoff_date","go_live_date","csm_owner","services_attached","status","is_test"],
}
errors=[]
for filename, required in contracts.items():
    path=DATA/filename
    if not path.exists(): errors.append(f"missing {filename}"); continue
    with path.open(newline="",encoding="utf-8") as f:
        reader=csv.DictReader(f); rows=list(reader)
        missing=[c for c in required if c not in (reader.fieldnames or [])]
        if missing: errors.append(f"{filename} missing columns {missing}")
        if not rows: errors.append(f"{filename} has no rows")
        pk=required[0]
        seen=set()
        for r in rows:
            if filename!="targets.csv" and r.get(pk) in seen: errors.append(f"{filename} duplicate {pk} {r.get(pk)}")
            seen.add(r.get(pk))
if errors:
    print("\n".join(errors)); sys.exit(1)
print("Validated synthetic data contracts.")
