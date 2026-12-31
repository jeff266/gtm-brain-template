#!/usr/bin/env python3
"""Governed metric query tool for the GTM brain template.

The agent selects a certified metric and allowed dimensions. This script applies
the definition to synthetic CSV data. It does not accept raw SQL or free-form filters.
"""
from __future__ import annotations
import argparse, csv, json, sys
from collections import defaultdict
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "examples/fictional-company/data"
REGISTRY = ROOT / "definitions/registry.json"

def load_csv(name):
    with (DATA / name).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def load_registry():
    return json.loads(REGISTRY.read_text(encoding="utf-8"))["metrics"]

def parse_period(period):
    if not period:
        return date(2026,1,1), date(2026,12,31), "2026"
    p = period.strip().upper()
    if "-Q" in p:
        year_s, q_s = p.split("-Q"); year=int(year_s); q=int(q_s)
        start_month = (q-1)*3+1
        start=date(year,start_month,1)
        end=date(year,12,31) if q==4 else date(year,start_month+3,1).fromordinal(date(year,start_month+3,1).toordinal()-1)
        return start,end,p
    if len(p)==4 and p.isdigit():
        return date(int(p),1,1), date(int(p),12,31), p
    if len(p)==7 and p[4]=="-":
        y,m=map(int,p.split("-")); start=date(y,m,1)
        end=date(y,12,31) if m==12 else date(y,m+1,1).fromordinal(date(y,m+1,1).toordinal()-1)
        return start,end,p
    raise ValueError("Period must look like 2026, 2026-Q3, or 2026-09")

def dval(row, field):
    v=row.get(field,"")
    return date.fromisoformat(v) if v else None

def num(row, field):
    try: return float(row.get(field,"") or 0)
    except ValueError: return 0.0

def enriched(entity):
    accounts={r["account_id"]:r for r in load_csv("accounts.csv")}
    rows=load_csv(entity+".csv")
    for r in rows:
        acct=accounts.get(r.get("account_id",""),{})
        for k in ["segment","industry","region","icp_tier"]:
            r.setdefault(k, acct.get(k,""))
            if not r.get(k): r[k]=acct.get(k,"")
        r.setdefault("account_name", acct.get("name",""))
    return [r for r in rows if r.get("is_test") != "true"]

def match(row, filt):
    field=filt["field"]; op=filt["operator"]; expected=filt.get("value"); actual=row.get(field,"")
    if op=="eq": return str(actual)==str(expected)
    if op=="in": return str(actual) in [str(x) for x in expected]
    if op=="not_in": return str(actual) not in [str(x) for x in expected]
    if op=="not_empty": return bool(str(actual).strip())
    if op=="lte": return num(row,field) <= float(expected)
    if op=="gte": return num(row,field) >= float(expected)
    raise ValueError(f"Unsupported operator {op}")

def apply_filters(rows, filters):
    return [r for r in rows if all(match(r,f) for f in filters)]

def in_period(rows, field, start, end):
    out=[]
    for r in rows:
        d=dval(r,field)
        if d and start <= d <= end: out.append(r)
    return out

def group_rows(rows, group_by):
    if not group_by: return {"all": rows}
    groups=defaultdict(list)
    for r in rows: groups[str(r.get(group_by,"") or "(blank)")].append(r)
    return dict(sorted(groups.items()))

def starting_arr(start, group_by=None):
    rows=enriched("subscriptions")
    active=[]
    for r in rows:
        s=dval(r,"start_date"); e=dval(r,"end_date")
        if s and s < start and (e is None or e >= start): active.append(r)
    return group_rows(active, group_by)

def event_sum(start,end,types,group_by=None,absolute=False):
    rows=in_period(enriched("subscription_events"),"event_date",start,end)
    rows=[r for r in rows if r.get("type") in types]
    result={}
    for key, grp in group_rows(rows,group_by).items():
        val=sum(num(r,"arr_delta") for r in grp)
        result[key]=abs(val) if absolute else val
    return result, rows

def compute(metric, period, group_by=None):
    start,end,label=parse_period(period)
    measure=metric["measure"]; mtype=measure["type"]
    if group_by and group_by not in metric["dimensions"]:
        raise ValueError(f"Dimension {group_by} is not allowed for {metric['name']}. Allowed: {', '.join(metric['dimensions'])}")
    rows=enriched(metric["entity"])
    base=apply_filters(rows, metric.get("filters",[]))
    evidence_rows=[]
    values={}
    if mtype in {"sum","count","average","absolute_sum"}:
        scoped=in_period(base, metric["date_field"], start, end); evidence_rows=scoped
        for key, grp in group_rows(scoped,group_by).items():
            if mtype=="count": values[key]=len(grp)
            elif mtype=="average": values[key]=(sum(num(r,measure["field"]) for r in grp)/len(grp)) if grp else 0
            else:
                val=sum(num(r,measure["field"]) for r in grp)
                values[key]=abs(val) if mtype=="absolute_sum" else val
    elif mtype=="ratio":
        scoped=in_period(base, metric["date_field"], start, end); evidence_rows=scoped
        field=measure.get("field")
        for key, grp in group_rows(scoped,group_by).items():
            den=apply_filters(grp, measure.get("denominator_filters",[]))
            numr=apply_filters(grp, measure.get("numerator_filters",[]))
            if field:
                den_val=sum(num(r,field) for r in den); num_val=sum(num(r,field) for r in numr)
            else:
                den_val=len(den); num_val=len(numr)
            values[key]=(num_val/den_val) if den_val else 0
    elif mtype=="days_between_average":
        scoped=in_period(base, metric["date_field"], start, end); evidence_rows=scoped
        for key, grp in group_rows(scoped,group_by).items():
            days=[]
            for r in grp:
                a=dval(r,measure["start_field"]); b=dval(r,measure["end_field"])
                if a and b: days.append((b-a).days)
            values[key]=(sum(days)/len(days)) if days else 0
    elif mtype=="snapshot_sum":
        scoped=[]
        for r in base:
            s=dval(r,"start_date"); e=dval(r,"end_date")
            if s and s<=end and (e is None or e>end): scoped.append(r)
        evidence_rows=scoped
        for key, grp in group_rows(scoped,group_by).items():
            values[key]=sum(num(r,measure["field"]) for r in grp)
    elif mtype=="forecast_rollup":
        scoped=in_period(base,"close_date",start,end); evidence_rows=scoped
        cats=set(measure["categories"])
        for key, grp in group_rows(scoped,group_by).items():
            values[key]=sum(num(r,"amount") for r in grp if r.get("stage")=="Closed Won" or (r.get("stage") not in {"Closed Won","Closed Lost"} and r.get("forecast_category") in cats))
    elif mtype=="coverage":
        scoped=in_period(base,"close_date",start,end); evidence_rows=scoped
        targets=load_csv("targets.csv")
        target_by_segment={r["segment"]:float(r["target_bookings"]) for r in targets if r["period"]==label}
        segments=sorted(target_by_segment) if group_by=="segment" else ["all"]
        for seg in segments:
            grp=[r for r in scoped if group_by!="segment" or r.get("segment")==seg]
            open_q=sum(num(r,"amount") for r in grp if r.get("stage") not in {"Closed Won","Closed Lost"} and r.get("qualification_reason"))
            booked=sum(num(r,"amount") for r in grp if r.get("stage")=="Closed Won")
            target=sum(target_by_segment.values()) if seg=="all" else target_by_segment.get(seg,0)
            remaining=max(target-booked,0)
            values[seg]=(open_q/remaining) if remaining else 0
    elif mtype=="net_new_arr":
        scoped=in_period(base,"event_date",start,end); evidence_rows=scoped
        for key, grp in group_rows(scoped,group_by).items():
            values[key]=sum(num(r,"arr_delta") for r in grp if r.get("type") in {"new","expansion","contraction","churn"})
    elif mtype in {"retention","churn_rate"}:
        starts=starting_arr(start,group_by)
        exp,_=event_sum(start,end,{"expansion"},group_by)
        con,_=event_sum(start,end,{"contraction"},group_by,absolute=True)
        chu,evidence_rows=event_sum(start,end,{"churn"},group_by,absolute=True)
        keys=set(starts)|set(exp)|set(con)|set(chu)
        for key in sorted(keys):
            start_arr=sum(num(r,"arr") for r in starts.get(key,[]))
            if mtype=="churn_rate":
                values[key]=(chu.get(key,0)/start_arr) if start_arr else 0
            else:
                numerator=start_arr-con.get(key,0)-chu.get(key,0)
                if measure.get("include_expansion"): numerator+=exp.get(key,0)
                values[key]=(numerator/start_arr) if start_arr else 0
    elif mtype=="stale_rate":
        scoped=in_period(base,"close_date",start,end); evidence_rows=scoped
        for key, grp in group_rows(scoped,group_by).items():
            stale=0
            for r in grp:
                close=dval(r,"close_date"); last=dval(r,"last_activity_at")
                if close and last and (close-last).days>14: stale+=1
            values[key]=(stale/len(grp)) if grp else 0
    elif mtype=="distinct_count":
        scoped=in_period(base, metric["date_field"], start, end); evidence_rows=scoped
        for key, grp in group_rows(scoped,group_by).items():
            values[key]=len({r.get(measure["field"],"") for r in grp if r.get(measure["field"],"")})
    elif mtype=="field_divide":
        scoped=in_period(base, metric["date_field"], start, end); evidence_rows=scoped
        for key, grp in group_rows(scoped,group_by).items():
            num_sum=sum(num(r,measure["numerator_field"]) for r in grp)
            den_sum=sum(num(r,measure["denominator_field"]) for r in grp)
            values[key]=(num_sum/den_sum) if den_sum else 0
    elif mtype=="logo_churn_rate":
        starts=starting_arr(start,group_by)
        churn_events=in_period(enriched("subscription_events"),"event_date",start,end)
        churn_events=[r for r in churn_events if r.get("type")=="churn"]
        evidence_rows=churn_events
        churn_by_key=group_rows(churn_events,group_by)
        keys=set(starts)|set(churn_by_key)
        for key in sorted(keys):
            start_count=len(starts.get(key,[]))
            churn_count=len(churn_by_key.get(key,[]))
            values[key]=(churn_count/start_count) if start_count else 0
    elif mtype=="ltv_to_cac":
        scoped=in_period(base, metric["date_field"], start, end); evidence_rows=scoped
        for key, grp in group_rows(scoped,group_by).items():
            if not grp: values[key]=0; continue
            revenue=sum(num(r,"revenue") for r in grp)
            customers=sum(num(r,"customer_count_total") for r in grp)
            margin=sum(num(r,"gross_margin_pct") for r in grp)/len(grp)
            churn=sum(num(r,"logo_churn_rate_annual") for r in grp)/len(grp)
            sm_spend=sum(num(r,"sales_marketing_spend") for r in grp)
            new_custs=sum(num(r,"new_customers_count") for r in grp)
            arpa=(revenue/customers) if customers else 0
            ltv=(arpa*margin/churn) if churn else 0
            cac=(sm_spend/new_custs) if new_custs else 0
            values[key]=(ltv/cac) if cac else 0
    elif mtype=="rule_of_40":
        scoped=in_period(base, metric["date_field"], start, end); evidence_rows=scoped
        for key, grp in group_rows(scoped,group_by).items():
            if not grp: values[key]=0; continue
            growth=sum(num(r,"arr_growth_rate_yoy") for r in grp)/len(grp)
            revenue=sum(num(r,"revenue") for r in grp)
            opex=sum(num(r,"opex_total") for r in grp)
            margin=((revenue-opex)/revenue) if revenue else 0
            values[key]=growth+margin
    else:
        raise ValueError(f"Unsupported measure type {mtype}")
    if not values: values={"all":0}
    return {"metric":metric["name"],"label":metric["label"],"period":label,"group_by":group_by,
            "values":{k:round(v,6) if isinstance(v,float) else v for k,v in values.items()},
            "definition":metric["definition"],"owner":metric["owner"],"date_field":metric["date_field"],
            "filters":metric.get("filters",[]),"exclusions":metric.get("exclusions",[]),
            "caveats":metric.get("caveats",[]),"row_count":len(evidence_rows),"source":"synthetic CSV data"}

def main(argv=None):
    parser=argparse.ArgumentParser(description="Governed GTM metric tool")
    sub=parser.add_subparsers(dest="cmd",required=True)
    sub.add_parser("list-metrics")
    p=sub.add_parser("describe-metric"); p.add_argument("metric")
    p=sub.add_parser("list-dimensions"); p.add_argument("metric")
    p=sub.add_parser("query-metric"); p.add_argument("metric"); p.add_argument("--period",default="2026-Q3"); p.add_argument("--group-by")
    p=sub.add_parser("explain-metric"); p.add_argument("metric")
    args=parser.parse_args(argv)
    metrics={m["name"]:m for m in load_registry()}
    if args.cmd=="list-metrics":
        print(json.dumps([{"name":m["name"],"label":m["label"],"definition":m["definition"],"synonyms":m["synonyms"]} for m in metrics.values()],indent=2)); return 0
    metric=metrics.get(args.metric)
    if not metric:
        print(f"Unknown metric: {args.metric}. Run list-metrics first.",file=sys.stderr); return 2
    if args.cmd=="describe-metric" or args.cmd=="explain-metric":
        print(json.dumps(metric,indent=2)); return 0
    if args.cmd=="list-dimensions":
        print(json.dumps({"metric":args.metric,"dimensions":metric["dimensions"]},indent=2)); return 0
    if args.cmd=="query-metric":
        try: result=compute(metric,args.period,args.group_by)
        except ValueError as e: print(str(e),file=sys.stderr); return 2
        print(json.dumps(result,indent=2)); return 0
    return 0

if __name__=="__main__":
    raise SystemExit(main())
