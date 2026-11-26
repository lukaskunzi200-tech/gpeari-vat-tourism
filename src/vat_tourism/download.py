"""Download the Eurostat series listed in config/eurostat_series.csv and record them in MANIFEST.json.

  python -m vat_tourism.download --list            show the series
  python -m vat_tourism.download --all             download all series (overwrites data/raw/eurostat)
  python -m vat_tourism.download --series vat      download selected series

Run from the src/ folder, or use `python run_all.py --download` in the project root.
"""
import argparse, csv, hashlib, json
from datetime import datetime, timezone
from . import paths
from .paths import settings


def series():
    """The series configuration, one row per raw file (key = file name without .json)."""
    with open(paths.CONFIG / "eurostat_series.csv", newline="") as f:
        return {r["key"]: r for r in csv.DictReader(f)}


def url(cfg):
    q = cfg["filters"].split("&") + [f"geo={g}" for g in cfg["geo"].split(";")]
    q += [f"sinceTimePeriod={settings.DOWNLOAD_FROM}", f"untilTimePeriod={settings.DOWNLOAD_TO}"]
    return f"{settings.EUROSTAT_API}{cfg['dataset']}?format=JSON&lang=EN&" + "&".join(q)


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_manifest():
    f = paths.RAW / "MANIFEST.json"
    return json.loads(f.read_text()) if f.exists() else {}


def download(keys=None):
    import requests                                    # only needed for downloading
    paths.ensure(); cfgs = series(); manifest = load_manifest()
    for k in keys or cfgs:
        cfg = cfgs[k]; u = url(cfg)
        r = requests.get(u, headers={"User-Agent": "vat-tourism-reproduction/1.0"}, timeout=120)
        r.raise_for_status()
        p = paths.RAW / f"{k}.json"; p.write_bytes(r.content)
        manifest[p.name] = {"url": u, "retrieved_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                            "sha256": sha256(p), "bytes": p.stat().st_size, "dataset": cfg["dataset"], "description": cfg["description"]}
        print(f"  {k:20s} {cfg['dataset']:15s} sha256={manifest[p.name]['sha256'][:12]}")
    (paths.RAW / "MANIFEST.json").write_text(json.dumps(manifest, indent=1, ensure_ascii=False))


def verify():
    """Problems with the archived raw files: missing files or changed contents (hash)."""
    problems = []
    for name, meta in load_manifest().items():
        p = paths.RAW / name
        if not p.exists(): problems.append(f"missing: {name}")
        elif sha256(p) != meta["sha256"]: problems.append(f"contents changed: {name}")
    missing_in_manifest = [k for k in series() if f"{k}.json" not in load_manifest()]
    problems += [f"not in MANIFEST.json: {k}.json (run the download)" for k in missing_in_manifest]
    return problems


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--list", action="store_true"); ap.add_argument("--all", action="store_true"); ap.add_argument("--series", nargs="*")
    a = ap.parse_args()
    if a.list:
        for k, c in series().items(): print(f"{k:20s} {c['dataset']:15s} {c['filters']:55s} {c['description']}")
    elif a.all or a.series: download(a.series)
    else: ap.print_help()
