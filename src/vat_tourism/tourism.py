"""Tourism adjustment of Keen's decomposition (report Sections 4.2 and 4.3).

National-accounts consumption C follows the national concept: it contains residents' spending abroad (travel debit D)
and excludes non-residents' spending in the country (travel credit X). VAT revenue V is collected on the territory, so it
contains the VAT paid by foreign visitors and none of the VAT that residents pay abroad. With net tourism N = X - D:

    E   = V / (tau (C - V))                 Keen C-efficiency (national concept)
    E_T = V / (tau (C - V + N))             tourism-adjusted C-efficiency (domestic base)
    E   = E_T * (1 + n),   n = N / (C - V)

    dln(V/Y) = dln tau + dln E_T + dln(1 + n) + dln(C*/Y*) + dln(P/P_Y)      five factors, exact
"""
import numpy as np, pandas as pd
from . import keen

F5 = ["standard_rate", "c_efficiency_adj", "tourism", "real_intensity", "relative_prices"]
ln100 = keen.ln100


def factors(d, credit_only=False):
    """Keen factors plus the tourism split. d needs the keen.factors columns and travel_credit, travel_debit.
    credit_only=True ignores residents' spending abroad (robustness)."""
    f = keen.factors(d)
    net = d.travel_credit - (0 if credit_only else d.travel_debit)
    base = d.consumption_nominal - d.vat
    f["net_travel"] = net
    f["n"] = net / base
    f["tourism"] = 1 + f.n
    f["c_efficiency_adj"] = d.vat / (d.standard_rate * (base + net))
    f["split_error"] = f.c_efficiency - f.c_efficiency_adj * f.tourism        # Eq. (13), must be 0
    f["identity5_error"] = f.vat_gdp - f[F5].prod(axis=1)                       # must be 0
    return f


def decompose(f, a, b):
    r = {k: ln100(f.loc[a, k], f.loc[b, k]) for k in F5}
    r["c_efficiency"] = ln100(f.loc[a, "c_efficiency"], f.loc[b, "c_efficiency"])
    r["observed"] = ln100(f.loc[a, "vat_gdp"], f.loc[b, "vat_gdp"])
    r["sum_error"] = r["observed"] - sum(r[k] for k in F5)
    r["split_sum_error"] = r["c_efficiency"] - r["c_efficiency_adj"] - r["tourism"]
    return r


def annual(f):
    return pd.DataFrame([dict(year=y, **decompose(f, y - 1, y)) for y in f.index[1:]])


def periods(f, windows):
    return pd.DataFrame([dict(window=f"{a}-{b}", **decompose(f, a, b)) for a, b in windows])


def visitor_vat(d, f, rates):
    """VAT paid by foreign visitors, Eq. (15). Travel credit X is valued at purchaser prices, so its VAT is X t/(1+t).
      central: t = tau * E_T   (average effective rate on the domestic base)
      low:     t = 6%          (all visitor spending at the accommodation rate)
      high:    t = 13%         (all visitor spending at the restaurant rate)"""
    out = pd.DataFrame(index=f.index)
    out["travel_credit"] = d.travel_credit
    out["eff_rate_central"] = d.standard_rate * f.c_efficiency_adj
    for k, t in [("central", out.eff_rate_central), ("low", rates["super_reduced"]), ("high", rates["intermediate"])]:
        out[f"visitor_vat_{k}"] = d.travel_credit * t / (1 + t)
        out[f"visitor_vat_{k}_share"] = out[f"visitor_vat_{k}"] / d.vat
    out["vat"] = d.vat
    return out


def na_crosscheck(d, years):
    """Net tourism from the national accounts (household consumption, domestic minus national concept) vs. the BoP."""
    x = d.loc[years]
    na = x.household_domestic - x.household_national; bop = x.travel_credit - x.travel_debit
    return pd.DataFrame({"net_travel_bop": bop, "net_travel_na": na, "difference": na - bop})


def cross_section(panel, years, names):
    """C-efficiency with and without the tourism adjustment for the cross-section countries (levels, nominal data)."""
    rows = []
    for (g, y), r in panel.set_index(["geo", "year"]).iterrows():
        if y not in years or g not in names or pd.isna(r.standard_rate): continue
        base = r.consumption_nominal - r.vat; net = r.travel_credit - r.travel_debit
        rows.append(dict(geo=g, country=names[g], year=y, standard_rate=r.standard_rate,
                         c_efficiency=r.vat / (r.standard_rate * base), c_efficiency_adj=r.vat / (r.standard_rate * (base + net)),
                         n=net / base, travel_credit_gdp=r.travel_credit / r.gdp_nominal, travel_debit_gdp=r.travel_debit / r.gdp_nominal))
    return pd.DataFrame(rows)
