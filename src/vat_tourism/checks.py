"""All checks. Fails loudly if an identity does not hold or a key result differs from reference/expected_results.json
(the numbers in the report). Identity failures mean a code error; reference differences after a new download usually
mean that Eurostat revised the data."""
import json
import pandas as pd
from . import paths

TOL = 1e-9


def key_results(tables=None):
    """The key numbers of the report, read from the result tables."""
    d = tables or paths.TABLES
    T = lambda n, **k: pd.read_csv(d / n, **k)
    e = T("keen_pt_2015_2024.csv").iloc[0]; w = T("tourism_pt_periods.csv", index_col="window")
    f = T("tourism_pt_factors.csv", index_col=0); v = T("tourism_pt_visitor_vat.csv", index_col=0); a = T("tourism_pt_annual.csv", index_col="year")
    cw = T("tourism_countries_periods.csv").set_index(["geo", "window"]); cs = T("tourism_cross_section.csv").set_index(["geo", "year"])
    out = {f"keen_2015_2024.{k}": e[k] for k in ["observed", "c_efficiency", "real_intensity", "relative_prices"]}
    for win in ["2015-2019", "2019-2020", "2020-2022", "2022-2024", "2015-2024"]:
        for k in ["observed", "c_efficiency", "c_efficiency_adj", "tourism", "real_intensity", "relative_prices"]: out[f"periods.{win}.{k}"] = w.loc[win, k]
    for y in [2015, 2019, 2020, 2024]:
        for k in ["c_efficiency", "c_efficiency_adj", "n"]: out[f"pt.{y}.{k}"] = f.loc[y, k]
    out["annual.2021.c_efficiency_adj"] = a.loc[2021, "c_efficiency_adj"]; out["annual.2022.tourism"] = a.loc[2022, "tourism"]
    for y in [2015, 2024]:
        for k in ["visitor_vat_central", "visitor_vat_low", "visitor_vat_high", "visitor_vat_central_share"]: out[f"visitor_vat.{y}.{k}"] = v.loc[y, k]
    for g in ["PT", "ES", "FR", "IT", "DE"]:
        for k in ["c_efficiency", "c_efficiency_adj"]: out[f"covid.{g}.{k}"] = cw.loc[(g, "2019-2020"), k]
    for g in ["PT", "HR", "MT", "CY", "ES"]:
        for k in ["c_efficiency", "c_efficiency_adj", "n"]: out[f"cross_section_2024.{g}.{k}"] = cs.loc[(g, 2024), k]
    out["na_crosscheck.max_abs_difference"] = T("tourism_na_crosscheck.csv").difference.abs().max()
    return {k: float(x) for k, x in out.items()}


def run():
    T = lambda n, **k: pd.read_csv(paths.TABLES / n, **k); res = []

    def check(name, value, tol=TOL):
        res.append({"check": name, "max_abs_error": value, "passed": abs(value) <= tol})

    f = T("keen_pt_factors.csv"); tf = T("tourism_pt_factors.csv")
    check("Keen identity V/Y = tau E (C*/Y*) (P/P_Y), all years", f.identity_error.abs().max())
    check("Keen annual contributions sum to observed change", T("keen_pt_annual.csv").sum_error.abs().max())
    check("Keen 2015-2024 contributions sum to observed change", T("keen_pt_2015_2024.csv").sum_error.abs().max())
    check("Tourism split E = E_T (1 + n), all years", tf.split_error.abs().max())
    check("Five-factor identity V/Y = tau E_T (1+n) (C*/Y*) (P/P_Y)", tf.identity5_error.abs().max())
    check("Tourism table keeps Keen's C-efficiency unchanged", (tf.c_efficiency - f.c_efficiency).abs().max())
    for n in ["tourism_pt_annual.csv", "tourism_pt_periods.csv", "tourism_countries_periods.csv", "robustness_tourism_credit_only.csv"]:
        x = T(n); check(f"Tourism contributions sum ({n})", max(x.sum_error.abs().max(), x.split_sum_error.abs().max()))
    check("Robustness variants sum to observed change", T("robustness_consumption_definition.csv").sum_error.abs().max())
    check("Net tourism: balance of payments vs national accounts within EUR 1 bn", max(0, T("tourism_na_crosscheck.csv").difference.abs().max() - 1000), 0)
    ref = json.loads((paths.REFERENCE / "expected_results.json").read_text()); now = key_results()
    for k, v in ref["values"].items(): check(f"Report value: {k}", now[k] - v, ref["tolerance"])
    out = pd.DataFrame(res); out.to_csv(paths.TABLES / "verification.csv", index=False)
    failed = out[~out.passed]
    print(f"  {len(out) - len(failed)}/{len(out)} checks passed (details: output/tables/verification.csv)")
    if len(failed): print(failed.to_string(index=False))
    return failed.empty
