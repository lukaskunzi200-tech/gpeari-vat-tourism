"""Raw Eurostat files -> one tidy panel (data/processed/panel.csv): one row per country and year."""
import csv, json
import numpy as np, pandas as pd
from . import paths, download
from .paths import settings


def read_jsonstat(path):
    """Read one Eurostat JSON-stat response with one value per country x year."""
    j = json.loads(path.read_text()); dims, size = j["id"], j["size"]
    for d, n in zip(dims, size):
        if d not in ("geo", "time"): assert n == 1, f"{path.name}: dimension {d} has {n} categories"
    stride = {d: int(np.prod(size[i + 1:])) for i, d in enumerate(dims)}
    geos = j["dimension"]["geo"]["category"]["index"]; times = j["dimension"]["time"]["category"]["index"]
    rows = []
    for g, gi in geos.items():
        for t, ti in times.items():
            k = str(gi * stride["geo"] + ti * stride["time"])
            rows.append({"geo": g, "year": int(t), "value": j["value"].get(k), "flag": j.get("status", {}).get(k, "")})
    return pd.DataFrame(rows)


def standard_rates():
    rows = []
    with open(paths.CONFIG / "vat_standard_rates.csv", newline="") as f:
        for r in csv.DictReader(f):
            for y in range(int(r["year_from"]), int(r["year_to"]) + 1):
                rows.append({"geo": r["country"], "year": y, "standard_rate": float(r["rate"])})
    return pd.DataFrame(rows)


def build():
    long = pd.concat([read_jsonstat(paths.RAW / f"{k}.json").assign(series=k) for k in download.series()])
    long.to_csv(paths.PROCESSED / "eurostat_long.csv", index=False)          # all values incl. 2025 and Eurostat flags
    w = (long[long.year.between(settings.START_YEAR, settings.END_YEAR)]
         .pivot_table(index=["geo", "year"], columns="series", values="value").reset_index())
    w = w.merge(standard_rates(), on=["geo", "year"], how="left")
    full = ["vat", "gdp_nominal", "gdp_real", "consumption_nominal", "consumption_real", "travel_credit", "travel_debit", "standard_rate"]
    assert w[w.geo.isin(settings.COUNTRIES)][full].notna().all().all(), "gap in the five-country decomposition data"
    assert w[["vat", "gdp_nominal", "consumption_nominal", "travel_credit", "travel_debit"]].notna().all().all(), "gap in the cross-section data"
    w.to_csv(paths.PROCESSED / "panel.csv", index=False)
    return w


def run():
    paths.ensure()
    problems = download.verify()
    if problems: raise SystemExit("Raw data check failed:\n  " + "\n  ".join(problems))
    build(); print("  panel written to data/processed/panel.csv")
