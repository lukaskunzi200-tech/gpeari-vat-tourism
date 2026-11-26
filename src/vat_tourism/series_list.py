"""Write the list of Eurostat time series (report Table A1) from config/eurostat_series.csv and MANIFEST.json:
docs/eurostat_series.md (for reading and copying) and docs/eurostat_series.csv (for Excel)."""
import pandas as pd
from . import paths, download
from .paths import settings


def run():
    paths.ensure(); man = download.load_manifest(); rows = []
    for k, c in download.series().items():
        geos = c["geo"].split(";")
        rows.append({"Variable": c["description"], "Dataset": c["dataset"], "Filter": c["filters"].replace("&", ", "), "Unit": c["unit"],
                     "Countries": "10 countries" if len(geos) == 10 else ", ".join(geos), "Used for": c["used_for"],
                     "Retrieved (UTC)": man.get(f"{k}.json", {}).get("retrieved_utc", "")[:10], "File": f"data/raw/eurostat/{k}.json"})
    t = pd.DataFrame(rows); t.to_csv(paths.DOCS / "eurostat_series.csv", index=False)
    head = ["# Table A1 – Eurostat time series", "",
            f"Annual data, {settings.START_YEAR}–{settings.END_YEAR}, downloaded from the Eurostat dissemination API (JSON-stat). "
            f"10 countries = {', '.join(settings.COUNTRY_NAMES[g] for g in settings.CROSS_SECTION)}. "
            "Standard VAT rates are not from Eurostat: see `config/vat_standard_rates.csv`.", ""]
    cols = list(t.columns)
    md = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)] + ["| " + " | ".join(str(r[c]) for c in cols) + " |" for _, r in t.iterrows()]
    (paths.DOCS / "eurostat_series.md").write_text("\n".join(head + md) + "\n")
    print("  series list written to docs/eurostat_series.md and .csv")
