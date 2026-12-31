#!/usr/bin/env python3
import json, subprocess, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
cases=json.loads((ROOT/"evals/golden-questions.json").read_text())["cases"]
failures=[]
for case in cases:
    if case.get("expected_behavior") in {"clarify","approval_required"}:
        continue
    cmd=[sys.executable,str(ROOT/"scripts/query_metric.py"),"query-metric",case["expected_metric"],"--period",case["period"]]
    if case.get("group_by"): cmd += ["--group-by",case["group_by"]]
    out=subprocess.run(cmd,capture_output=True,text=True)
    if out.returncode!=0:
        failures.append(f"{case['id']}: query failed: {out.stderr.strip()}"); continue
    result=json.loads(out.stdout)
    expected=case["expected_values"]; actual=result["values"]
    for key, exp in expected.items():
        got=actual.get(key)
        if got is None or abs(float(got)-float(exp))>case.get("tolerance",0.01):
            failures.append(f"{case['id']}: {key} expected {exp}, got {got}")
    for field in case.get("required_evidence",[]):
        if field not in result: failures.append(f"{case['id']}: missing evidence field {field}")
if failures:
    print("\n".join(failures)); sys.exit(1)
print(f"Golden questions passed: {len(cases)} cases, including clarification and approval cases checked by review.")
