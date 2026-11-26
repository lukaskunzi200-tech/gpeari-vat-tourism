"""Common look of all figures: black and white (grey shades + hatching), no sources inside the chart (they are in the
captions, output/figures/captions.md), saved as SVG for the report and PNG for quick viewing."""
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from .. import paths
from ..paths import settings

plt.rcParams.update({"font.family": "STIXGeneral", "font.size": 10, "svg.fonttype": "path", "hatch.linewidth": .6,
                     "axes.spines.top": False, "axes.spines.right": False})
DARK, MID, LIGHT, BROWN, GREY = "#1f1f1f", "#7d7d7d", "#c4c4c4", "#4f4f4f", "#9a9a9a"
TOUR = "#e6e6e6"                     # net tourism: very light grey with black hatching
HATCH = {TOUR: "////"}

# decomposition factors: colour and legend label
COL = {"c_efficiency": DARK, "c_efficiency_adj": DARK, "tourism": TOUR, "real_intensity": MID, "relative_prices": LIGHT, "standard_rate": BROWN}
LAB = {"c_efficiency": "C-efficiency (Keen)", "c_efficiency_adj": "C-efficiency, tourism-adjusted", "tourism": "Net tourism spending (1 + n)",
       "real_intensity": "Real consumption / real GDP", "relative_prices": "Relative prices (net-of-VAT consumption / GDP deflator)",
       "standard_rate": "Standard rate"}
OBSERVED = dict(facecolor="white", edgecolor="black", linewidths=1.2, s=34, zorder=5, label="Observed change in VAT/GDP")


def table(name, **kw):
    return pd.read_csv(paths.TABLES / name, **kw)


def fmt(v):
    return f"{v:+.2f}".replace("-", "−")


def grid(ax, axis="y"):
    ax.grid(axis=axis, color=".88"); ax.set_axisbelow(True)


def hatched(c):
    """Extra bar arguments for hatched fills (black outline, so the hatch is drawn in black)."""
    return {"hatch": HATCH[c], "edgecolor": "black"} if c in HATCH else {}


def stack(ax, x, series, width=.6):
    """Stacked bars with positive and negative parts stacked separately. series: (values, colour, label)."""
    pos = np.zeros(len(x)); neg = np.zeros(len(x))
    for v, c, l in series:
        v = np.asarray(v, float); bottom = np.where(v >= 0, pos, neg)
        ax.bar(x, v, bottom=bottom, color=c, lw=.5, width=width, label=l, **{"edgecolor": "white", **hatched(c)})
        pos += np.where(v >= 0, v, 0); neg += np.where(v < 0, v, 0)


def mark_events(ax, x, years):
    """Write the policy events from config/settings.py above the matching years."""
    top = ax.get_ylim()[1]
    for xi, yr in zip(x, years):
        if int(yr) in settings.POLICY_EVENTS:
            ax.text(xi, top, settings.POLICY_EVENTS[int(yr)], ha="center", va="bottom", fontsize=7, color=".25", style="italic")


def legend_below(ax):
    ax.legend(frameon=False, ncol=2, loc="upper center", bbox_to_anchor=(.5, -.09), fontsize=9)


def save(fig, stem, data):
    """Write output/figures/<stem>.svg and .png and the numbers behind the figure to output/figures/data/<stem>.csv."""
    fig.savefig(paths.FIGURES / f"{stem}.svg", bbox_inches="tight", facecolor="white")
    fig.savefig(paths.FIGURES / f"{stem}.png", dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    data.to_csv(paths.FIGURE_DATA / f"{stem}.csv")
