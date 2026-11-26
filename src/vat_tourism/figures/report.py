"""Figures 1-8 of the report, one function per figure (numbering as in the report)."""
import numpy as np, pandas as pd
from .style import (plt, DARK, MID, LIGHT, GREY, TOUR, COL, LAB, OBSERVED, table, fmt, grid, hatched, stack,
                    mark_events, legend_below, save)
from .. import paths
from ..paths import settings

K3 = ["c_efficiency", "real_intensity", "relative_prices"]                    # Keen (standard rate is constant in Portugal)
K4 = ["c_efficiency_adj", "tourism", "real_intensity", "relative_prices"]     # with tourism
TICKS = [2015, 2017, 2019, 2021, 2024]


def fig01_vat_revenue():
    """Figure 1 (Section 1): VAT revenue in EUR billion and in % of GDP."""
    pt = pd.read_csv(paths.PROCESSED / "panel.csv").query("geo == 'PT'").set_index("year")
    f = table("keen_pt_factors.csv", index_col=0)
    fig, ax = plt.subplots(1, 2, figsize=(9, 3.3))
    ax[0].plot(pt.index, pt.vat / 1000, color=DARK, marker="o", lw=1.6); ax[0].set_title("(a) VAT revenue, EUR billion", loc="left")
    ax[1].plot(f.index, 100 * f.vat_gdp, color=DARK, marker="o", lw=1.6); ax[1].set_title("(b) VAT revenue, % of GDP", loc="left")
    for a in ax: a.set_xticks([2015, 2017, 2019, 2021, 2023, 2024]); grid(a)
    save(fig, "fig01_vat_revenue", pt[["vat", "gdp_nominal"]].assign(vat_gdp=f.vat_gdp))


def fig02_tourism_flows():
    """Figure 2 (Section 5): travel credit and debit; net tourism n with the national-accounts cross-check."""
    pt = pd.read_csv(paths.PROCESSED / "panel.csv").query("geo == 'PT'").set_index("year")
    f = table("tourism_pt_factors.csv", index_col=0); br = table("tourism_na_crosscheck.csv", index_col=0); yrs = list(f.index)
    fig, ax = plt.subplots(1, 2, figsize=(9, 3.4))
    ax[0].bar(np.array(yrs) - .2, pt.travel_credit / 1000, .4, color=TOUR, lw=.5, **hatched(TOUR), label="Spending of foreign visitors in Portugal (credit, X)")
    ax[0].bar(np.array(yrs) + .2, pt.travel_debit / 1000, .4, color=MID, label="Spending of residents abroad (debit, D)")
    for y in [2019, 2020, 2024]: ax[0].text(y - .2, pt.travel_credit[y] / 1000 + .4, f"{pt.travel_credit[y] / 1000:.1f}", ha="center", fontsize=8)
    ax[0].set_title("(a) Travel spending, EUR billion", loc="left"); ax[0].set_xticks(TICKS); grid(ax[0])
    ax[0].legend(frameon=False, fontsize=7.5, loc="upper left")
    ax[1].plot(yrs, 100 * f.n, color=DARK, marker="o", lw=2, label="Balance of payments (main)")
    n_na = 100 * br.net_travel_na / (f.loc[br.index, "net_travel"] / f.loc[br.index, "n"])      # same denominator C - V
    ax[1].scatter(br.index, n_na, marker="x", color=MID, s=28, zorder=5, label="National accounts cross-check")
    for y in [2019, 2020, 2024]: ax[1].text(y, 100 * f.n[y] + .5, f"{100 * f.n[y]:.1f}%", ha="center", fontsize=8)
    ax[1].set_ylim(0, 12.5); ax[1].set_title("(b) Net tourism n, % of resident consumption net of VAT", loc="left")
    ax[1].set_xticks(TICKS); grid(ax[1]); ax[1].legend(frameon=False, fontsize=7.5, loc="lower right")
    save(fig, "fig02_tourism_flows", pt[["travel_credit", "travel_debit"]].join(f[["n"]]).join(br.net_travel_na))


def _annual(stem, data, keys, title):
    x = np.arange(len(data))
    fig, ax = plt.subplots(figsize=(8, 3.9))
    stack(ax, x, [(data[k], COL[k], LAB[k]) for k in keys])
    ax.scatter(x, data.observed, **OBSERVED)
    ax.axhline(0, color="black", lw=.8); ax.set_xticks(x, data.index); ax.set_ylabel("Annual contribution (log points)"); grid(ax)
    ax.set_title(title, loc="left", pad=22); mark_events(ax, x, data.index); legend_below(ax)
    save(fig, stem, data)


def fig03_keen_annual():
    """Figure 3 (Section 6.1): annual Keen decomposition of VAT/GDP."""
    _annual("fig03_keen_annual", table("keen_pt_annual.csv", index_col="year"), K3, "Annual decomposition of VAT/GDP, Portugal, 2016–2024")


def fig04_tourism_annual():
    """Figure 4 (Section 6.2): annual decomposition with the tourism factor."""
    a = table("tourism_pt_annual.csv", index_col="year")
    _annual("fig04_tourism_annual", a, K4, "Annual decomposition of VAT/GDP with tourism, Portugal, 2016–2024")


def fig05_periods():
    """Figure 5 (Section 6.2): before, during and after Covid, and 2015-2024."""
    w = table("tourism_pt_periods.csv").set_index("window").loc[["2015-2019", "2019-2020", "2020-2022", "2022-2024", "2015-2024"]]
    x = np.arange(len(w)).astype(float); x[-1] += .6
    fig, ax = plt.subplots(figsize=(8, 3.8))
    stack(ax, x, [(w[k], COL[k], LAB[k]) for k in K4], width=.62)
    ax.scatter(x, w.observed, **OBSERVED)
    for xi, (_, r) in zip(x, w.iterrows()):
        ax.text(xi, max(r[K4].clip(lower=0).sum(), r.observed) + .5, f"tourism {fmt(r.tourism)}", ha="center", fontsize=8, color=".25")
    ax.axvline(x[-1] - .8, color=".6", lw=.6, ls=":"); ax.axhline(0, color="black", lw=.8)
    ax.set_xticks(x, [i.replace("-", "–") for i in w.index]); ax.set_ylabel("Contribution (log points)"); grid(ax)
    ax.set_title("VAT/GDP before, during and after Covid: the tourism contribution, Portugal", loc="left"); legend_below(ax)
    save(fig, "fig05_periods", w)


def fig06_visitor_vat():
    """Figure 6 (Section 6.3): estimated VAT paid by foreign visitors."""
    v = table("tourism_pt_visitor_vat.csv", index_col=0)
    fig, ax = plt.subplots(figsize=(8, 3.3))
    ax.bar(v.index, v.visitor_vat_central / 1000, .6, color=TOUR, lw=.5, **hatched(TOUR), label="Central: average effective rate on the domestic base (τ·E_T)")
    ax.errorbar(v.index, v.visitor_vat_central / 1000, fmt="none", ecolor=DARK, capsize=3, lw=1, label="Range: all spending at 6% (low) to 13% (high)",
                yerr=[(v.visitor_vat_central - v.visitor_vat_low) / 1000, (v.visitor_vat_high - v.visitor_vat_central) / 1000])
    for y, r in v.iterrows(): ax.text(y, r.visitor_vat_high / 1000 + .08, f"{100 * r.visitor_vat_central_share:.0f}%", ha="center", fontsize=8, color=".25")
    ax.set_xticks(v.index); ax.set_ylim(0, 3.8); ax.set_ylabel("EUR billion"); grid(ax); ax.legend(frameon=False, fontsize=8, loc="upper left")
    ax.set_title("Estimated VAT paid by foreign visitors, Portugal (labels: share of VAT revenue)", loc="left")
    save(fig, "fig06_visitor_vat", v)


def fig07_covid_countries():
    """Figure 7 (Section 6.4): change in C-efficiency 2019-2020 with and without the tourism adjustment."""
    cw = table("tourism_countries_periods.csv"); s = cw[cw.window == "2019-2020"].set_index("geo").loc[settings.COUNTRIES]
    xx = np.arange(len(s)); h = .36
    fig, ax = plt.subplots(figsize=(8, 3.3))
    ax.bar(xx - h / 2, s.c_efficiency, h, color=MID, label="Keen C-efficiency (national consumption)")
    ax.bar(xx + h / 2, s.c_efficiency_adj, h, color=DARK, label="Tourism-adjusted C-efficiency")
    for i, (v1, v2) in enumerate(zip(s.c_efficiency, s.c_efficiency_adj)):
        for xp, v in [(i - h / 2, v1), (i + h / 2, v2)]:
            ax.text(xp, v + (.15 if v >= 0 else -.15), fmt(v), ha="center", va="bottom" if v >= 0 else "top", fontsize=8)
    ax.axhline(0, color="black", lw=.8); ax.set_xticks(xx, [settings.COUNTRY_NAMES[g] for g in s.index]); ax.set_ylim(-9, 2.5); grid(ax)
    ax.set_ylabel("Change 2019–2020 (log points)"); ax.legend(frameon=False, loc="lower right", fontsize=8.5)
    ax.set_title("Covid drop in C-efficiency with and without the tourism adjustment", loc="left")
    save(fig, "fig07_covid_countries", s[["c_efficiency", "c_efficiency_adj", "tourism"]])


def fig08_cross_section():
    """Figure 8 (Section 6.4): C-efficiency levels in 2024 with and without the tourism adjustment, ten countries."""
    cs = table("tourism_cross_section.csv"); c = cs[cs.year == 2024].sort_values("c_efficiency_adj")
    fig, ax = plt.subplots(figsize=(8, 4)); y = np.arange(len(c))
    for yi, (_, r) in zip(y, c.iterrows()):
        ax.plot([100 * r.c_efficiency_adj, 100 * r.c_efficiency], [yi, yi], color=MID if r.n > 0 else LIGHT, lw=2.4, zorder=1)
        ax.text(max(r.c_efficiency, r.c_efficiency_adj) * 100 + 1, yi, f"net tourism {100 * r.n:+.1f}%".replace("-", "−"), va="center", fontsize=8, color=".3")
    ax.scatter(100 * c.c_efficiency, y, facecolor="white", edgecolor=MID, s=40, zorder=3, label="Keen C-efficiency")
    ax.scatter(100 * c.c_efficiency_adj, y, color=DARK, s=[80 if g == "PT" else 44 for g in c.geo], zorder=4, label="Tourism-adjusted")
    ax.set_yticks(y, [f"{n} ({100 * r:.0f}%)" for n, r in zip(c.country, c.standard_rate)]); ax.set_xlim(35, 92); grid(ax, "x")
    for lab, g in zip(ax.get_yticklabels(), c.geo): lab.set_fontweight("bold" if g == "PT" else "normal")
    ax.set_xlabel("C-efficiency in 2024 (%); standard rate in brackets"); ax.legend(frameon=False, loc="lower right", fontsize=8.5)
    ax.set_title("Tourism raises measured C-efficiency most where it is largest relative to consumption", loc="left")
    save(fig, "fig08_cross_section", c.set_index("geo"))


ALL = [fig01_vat_revenue, fig02_tourism_flows, fig03_keen_annual, fig04_tourism_annual, fig05_periods,
       fig06_visitor_vat, fig07_covid_countries, fig08_cross_section]
