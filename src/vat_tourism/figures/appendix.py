"""Appendix figures A1-A3."""
import pandas as pd
from .style import plt, DARK, MID, BROWN, GREY, TOUR, table, fmt, grid, save
from .. import paths
from ..paths import settings


def figA1_c_efficiency_levels():
    """Figure A1: C-efficiency with and without the tourism adjustment, Portugal (levels result of Section 6.4)."""
    f = table("tourism_pt_factors.csv", index_col=0); yrs = list(f.index)
    fig, ax = plt.subplots(figsize=(8, 3.3))
    ax.fill_between(yrs, 100 * f.c_efficiency_adj, 100 * f.c_efficiency, facecolor=TOUR, hatch="////", edgecolor=".45", lw=0, label="Contribution of net tourism spending")
    ax.plot(yrs, 100 * f.c_efficiency, color=MID, marker="s", ls="--", lw=1.4, ms=4, label="Keen C-efficiency (national consumption)")
    ax.plot(yrs, 100 * f.c_efficiency_adj, color=DARK, marker="o", lw=2, label="Tourism-adjusted C-efficiency (domestic base)")
    for y in [2015, 2019, 2020, 2024]:
        ax.text(y, 100 * f.c_efficiency[y] + .6, f"{100 * f.c_efficiency[y]:.1f}", ha="center", fontsize=8, color=MID)
        ax.text(y, 100 * f.c_efficiency_adj[y] - 1.0, f"{100 * f.c_efficiency_adj[y]:.1f}", ha="center", va="top", fontsize=8, color=DARK)
    ax.set_xticks(yrs); ax.set_ylim(42, 60); ax.set_ylabel("C-efficiency (%)"); grid(ax); ax.legend(frameon=False, fontsize=8.5, loc="upper left")
    ax.set_title("C-efficiency with and without the tourism adjustment, Portugal", loc="left")
    save(fig, "figA1_c_efficiency_levels", f[["c_efficiency", "c_efficiency_adj", "n"]])


def figA2_consumption_definition():
    """Figure A2: robustness of the 2015-2024 decomposition to the definition of consumption C."""
    rob = table("robustness_consumption_definition.csv", index_col="variant"); keys = ["c_efficiency", "real_intensity", "relative_prices"]
    fig, ax = plt.subplots(figsize=(8, 3.4)); h = .26
    for j, (name, col) in enumerate(zip(rob.index, [DARK, MID, "#d9d9d9"])):
        vals = [rob.loc[name, k] for k in keys]
        ax.barh([i + (j - 1) * h for i in range(3)], vals, height=h, color=col, edgecolor="black", lw=.4, label=name)
        for i, v in enumerate(vals):
            ax.text(v + (.25 if v >= 0 else -.25), i + (j - 1) * h, fmt(v), va="center", ha="left" if v >= 0 else "right", fontsize=7.5)
    ax.axvline(0, color="black", lw=.8); ax.set_yticks(range(3), ["C-efficiency", "Real consumption / real GDP", "Relative prices"])
    ax.invert_yaxis(); ax.set_xlim(-9, 17); grid(ax, "x")
    ax.set_xlabel("Contribution to the change in VAT/GDP 2015–2024 (log points)"); ax.legend(frameon=False, loc="lower right", fontsize=8)
    ax.set_title("Robustness of the decomposition to the consumption definition, Portugal", loc="left")
    save(fig, "figA2_consumption_definition", rob)


def figA3_deflators():
    """Figure A3: consumption prices relative to the GDP deflator (the relative-price factor)."""
    pt = pd.read_csv(paths.PROCESSED / "panel.csv").query("geo == 'PT'").set_index("year")
    f = table("keen_pt_factors.csv", index_col=0)
    ix = pd.DataFrame({"Net-of-VAT consumption deflator": f.consumption_deflator,
                       "Consumption deflator (gross, incl. VAT)": pt.consumption_nominal / pt.consumption_real,
                       "GDP deflator": f.gdp_deflator, "Relative price (net-of-VAT consumption / GDP)": f.relative_prices})
    ix = 100 * ix / ix.loc[settings.START_YEAR]
    fig, ax = plt.subplots(figsize=(8, 3.6))
    for name, ls, m, col in [("Net-of-VAT consumption deflator", "-", "o", DARK), ("Consumption deflator (gross, incl. VAT)", "-", None, MID),
                             ("GDP deflator", "--", "s", GREY), ("Relative price (net-of-VAT consumption / GDP)", ":", "^", BROWN)]:
        ax.plot(ix.index, ix[name], ls=ls, marker=m, color=col, lw=1.5, ms=4, label=name)
    ax.axhline(100, color=".65", lw=.6); ax.set_xticks(ix.index); ax.set_ylabel("Index (2015 = 100)"); grid(ax)
    ax.set_title("Consumption prices relative to the GDP deflator, Portugal", loc="left"); ax.legend(frameon=False, ncol=2, loc="upper left", fontsize=8.5)
    save(fig, "figA3_deflators", ix)


ALL = [figA1_c_efficiency_levels, figA2_consumption_definition, figA3_deflators]
