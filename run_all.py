"""Reproduce every table and figure of the report.

  python run_all.py                  offline: archived raw data -> panel -> tables -> figures -> series list -> checks
  python run_all.py --download       first download fresh data from Eurostat (results may then differ: data revisions)
  python run_all.py --steps figures  run selected steps only

Steps: download, data, results, figures, series, checks. The run ends with "N/N checks passed".
"""
import argparse, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))
from vat_tourism import download, data, results, figures, series_list, checks

STEPS = {"download": download.download, "data": data.run, "results": results.run, "figures": figures.run,
         "series": series_list.run, "checks": checks.run}

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--download", action="store_true", help="download fresh raw data first")
    ap.add_argument("--steps", nargs="*", choices=list(STEPS), help="run only these steps")
    a = ap.parse_args()
    steps = a.steps or (["download"] if a.download else []) + ["data", "results", "figures", "series", "checks"]
    ok = True
    for s in steps:
        print(f"[{s}]"); r = STEPS[s]()
        if s == "checks": ok = r
    sys.exit(0 if ok else 1)
