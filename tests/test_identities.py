"""Tests of the decomposition methods on small artificial data (no download needed): python -m pytest tests"""
import sys
from pathlib import Path
import pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from vat_tourism import keen, tourism


def toy():
    return pd.DataFrame({"vat": [10, 11, 13.0], "gdp_nominal": [100, 105, 112.0], "gdp_real": [100, 102, 103.0],
                         "consumption_nominal": [70, 74, 80.0], "consumption_real": [70, 71, 73.0], "standard_rate": [0.2, 0.2, 0.21],
                         "travel_credit": [6, 9, 4.0], "travel_debit": [2, 2.5, 3.0]}, index=[2015, 2016, 2017])


def test_keen_identity_exact():
    assert keen.factors(toy()).identity_error.abs().max() < 1e-15


def test_keen_contributions_sum_to_observed():
    assert abs(keen.decompose(keen.factors(toy()), 2015, 2017)["sum_error"]) < 1e-12
    assert keen.annual(keen.factors(toy())).sum_error.abs().max() < 1e-12


def test_gross_variant_also_exact():
    assert keen.factors(toy(), vat_exclusive=False).identity_error.abs().max() < 1e-15


def test_tourism_split_is_exact():
    f = tourism.factors(toy())
    assert f.split_error.abs().max() < 1e-12 and f.identity5_error.abs().max() < 1e-12
    r = tourism.decompose(f, 2015, 2017)
    assert abs(r["sum_error"]) < 1e-9 and abs(r["split_sum_error"]) < 1e-9


def test_no_tourism_means_no_adjustment():
    d = toy().assign(travel_credit=0.0, travel_debit=0.0); f = tourism.factors(d)
    assert (f.c_efficiency_adj - f.c_efficiency).abs().max() < 1e-15 and (f.tourism == 1).all()


def test_visitor_vat_formula():
    d = toy(); v = tourism.visitor_vat(d, tourism.factors(d), {"super_reduced": 0.06, "intermediate": 0.13})
    assert abs(v.loc[2015, "visitor_vat_low"] - 6 * 0.06 / 1.06) < 1e-12
