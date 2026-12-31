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
