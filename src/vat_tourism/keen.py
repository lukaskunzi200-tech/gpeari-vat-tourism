"""Keen (2013) decomposition of VAT/GDP with VAT-exclusive consumption (report Sections 3.1 and 4.1).

    V/Y = tau * E * (C*/Y*) * (P/P_Y)        E = V / (tau (C - V)),   P = (C - V)/C*,   P_Y = Y/Y*

    dln(V/Y) = dln tau + dln E + dln(C*/Y*) + dln(P/P_Y)                    exact, in log points (100 x dln)

V: VAT revenue, Y: nominal GDP, C: total final consumption (P3, incl. VAT), C*, Y*: chain-linked volumes, tau: standard rate.
"""
import numpy as np, pandas as pd

FACTORS = ["standard_rate", "c_efficiency", "real_intensity", "relative_prices"]


def ln100(a, b):
    """Change from a to b in log points."""
    return 100 * np.log(b / a)


def factors(d, C="consumption_nominal", Cr="consumption_real", vat_exclusive=True):
    """d: one country indexed by year with vat, gdp_nominal, gdp_real, C, Cr and standard_rate.
    vat_exclusive=False uses consumption including VAT (robustness, Figure A2)."""
    f = pd.DataFrame(index=d.index)
    base = d[C] - d.vat if vat_exclusive else d[C]
    f["vat_gdp"] = d.vat / d.gdp_nominal
    f["standard_rate"] = d.standard_rate
    f["c_efficiency"] = d.vat / (d.standard_rate * base)
    f["real_intensity"] = d[Cr] / d.gdp_real
    f["consumption_deflator"] = base / d[Cr]
    f["gdp_deflator"] = d.gdp_nominal / d.gdp_real
    f["relative_prices"] = f.consumption_deflator / f.gdp_deflator
    f["identity_error"] = f.vat_gdp - f[FACTORS].prod(axis=1)          # must be 0 (checked)
    return f


def decompose(f, a, b):
    """Log-point contributions of the four factors to the change in VAT/GDP from year a to year b."""
    r = {k: ln100(f.loc[a, k], f.loc[b, k]) for k in FACTORS}
    r["observed"] = ln100(f.loc[a, "vat_gdp"], f.loc[b, "vat_gdp"])
    r["sum_error"] = r["observed"] - sum(r[k] for k in FACTORS)       # must be 0 (checked)
    return r


def annual(f):
    return pd.DataFrame([dict(year=y, **decompose(f, y - 1, y)) for y in f.index[1:]])


def period(f, a, b):
    return pd.DataFrame([dict(period=f"{a}-{b}", **decompose(f, a, b))])
