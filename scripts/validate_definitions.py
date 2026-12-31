#!/usr/bin/env python3
import json, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
registry=json.loads((ROOT/"definitions/registry.json").read_text())
metrics=registry["metrics"]; errors=[]; names=set(); synonyms={}
required=["name","label","definition","owner","entity","date_field","measure","filters","dimensions","synonyms","do_not_confuse_with","caveats","examples"]
for m in metrics:
    for field in required:
        if field not in m or m[field] in ("",None): errors.append(f"{m.get('name','?')} missing {field}")
    if m["name"] in names: errors.append(f"duplicate metric {m['name']}")
    names.add(m["name"])
    yml=ROOT/"definitions/metrics"/(m["name"].replace("_","-")+".yml")
    if not yml.exists(): errors.append(f"missing YAML for {m['name']}")
    for s in m.get("synonyms",[]):
        key=s.lower()
        if key in synonyms and synonyms[key]!=m["name"]: errors.append(f"synonym collision: {s} maps to {synonyms[key]} and {m['name']}")
        synonyms[key]=m["name"]
for m in metrics:
    for other in m.get("do_not_confuse_with",[]):
        if other not in names and other not in {"recognized_revenue","gross_renewal_rate_arr","logo_churn_rate"}:
            errors.append(f"{m['name']} references unknown metric {other}")
if errors:
    print("\n".join(errors)); sys.exit(1)
print(f"Validated {len(metrics)} metric definitions.")
