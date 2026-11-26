"""Compute every result table of the report (output/tables). The comment after each table names where it is used."""
import pandas as pd
from . import paths, keen, tourism
from .paths import settings


def country(panel, geo):
    return panel[panel.geo == geo].set_index("year").sort_index()


def run():
    paths.ensure(); T = paths.TABLES
    panel = pd.read_csv(paths.PROCESSED / "panel.csv")
    pt = country(panel, "PT"); a, b = settings.START_YEAR, settings.END_YEAR

    # --- Portugal: Keen decomposition (Section 6.1)
    f = keen.factors(pt)
    f.to_csv(T / "keen_pt_factors.csv")                                        # Figure 1b, Figure A3
    keen.annual(f).to_csv(T / "keen_pt_annual.csv", index=False)               # Figure 3
    keen.period(f, a, b).to_csv(T / "keen_pt_2015_2024.csv", index=False)      # Conclusion

    # --- Portugal: tourism-adjusted decomposition (Sections 6.2 and 6.3)
    ft = tourism.factors(pt)
    ft.to_csv(T / "tourism_pt_factors.csv")                                    # Figure 2b, Figure A1, Section 6.4 levels
    tourism.annual(ft).to_csv(T / "tourism_pt_annual.csv", index=False)        # Figure 4
    tourism.periods(ft, settings.PERIODS).to_csv(T / "tourism_pt_periods.csv", index=False)               # Figure 5
    tourism.visitor_vat(pt, ft, settings.PT_RATES).to_csv(T / "tourism_pt_visitor_vat.csv")               # Figure 6
    tourism.na_crosscheck(pt, settings.NA_CROSSCHECK_YEARS).to_csv(T / "tourism_na_crosscheck.csv")       # Section 5, Figure 2b

    # --- Country comparison (Section 6.4)
    rows = []
    for g in settings.COUNTRIES:
        rows += [dict(geo=g, **r) for r in tourism.periods(tourism.factors(country(panel, g)), settings.COUNTRY_PERIODS).to_dict("records")]
    pd.DataFrame(rows).to_csv(T / "tourism_countries_periods.csv", index=False)                           # Figure 7
    tourism.cross_section(panel, settings.CROSS_SECTION_YEARS, settings.COUNTRY_NAMES).to_csv(T / "tourism_cross_section.csv", index=False)  # Figure 8

    # --- Robustness (Appendix)
    variants = [("Main: total consumption P3, net of VAT", f),
                ("Total consumption P3, incl. VAT", keen.factors(pt, vat_exclusive=False)),
                ("Household and NPISH consumption P31_S14_S15, incl. VAT", keen.factors(pt, "household_nominal", "household_real", vat_exclusive=False))]
    pd.DataFrame([dict(variant=n, **keen.decompose(x, a, b)) for n, x in variants]).to_csv(T / "robustness_consumption_definition.csv", index=False)  # Figure A2
    fc = tourism.factors(pt, credit_only=True)
    windows = [(a, b), (2019, 2020), (2020, 2022)]
    pd.DataFrame([dict(variant=n, window=f"{w0}-{w1}", **tourism.decompose(x, w0, w1))
                  for n, x in [("Net tourism X - D (main)", ft), ("Travel credit X only", fc)] for w0, w1 in windows]
                 ).to_csv(T / "robustness_tourism_credit_only.csv", index=False)                         # text check
    print("  result tables written to output/tables")
