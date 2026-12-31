import json, subprocess, sys, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def run(*args):
    return subprocess.run([sys.executable,str(ROOT/"scripts/query_metric.py"),*args],capture_output=True,text=True)
class QueryMetricTests(unittest.TestCase):
    def test_list_metrics(self):
        out=run("list-metrics"); self.assertEqual(out.returncode,0)
        names=[m["name"] for m in json.loads(out.stdout)]
        self.assertIn("qualified_pipeline",names)
    def test_query_qualified_pipeline(self):
        out=run("query-metric","qualified_pipeline","--period","2026-Q3","--group-by","segment")
        self.assertEqual(out.returncode,0,out.stderr)
        result=json.loads(out.stdout)
        self.assertEqual(result["metric"],"qualified_pipeline")
        self.assertIn("SMB",result["values"])
    def test_rejects_invalid_dimension(self):
        out=run("query-metric","qualified_pipeline","--period","2026-Q3","--group-by","shoe_size")
        self.assertNotEqual(out.returncode,0)
    def test_unknown_metric(self):
        out=run("query-metric","made_up_metric")
        self.assertNotEqual(out.returncode,0)
if __name__=="__main__": unittest.main()
