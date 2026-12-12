"""
Compare the toy model's implied cross-price elasticities with published
estimates for wheat, rice and maize.

Reads cereal_cross_price_elasticities.csv (one row per published estimate),
writes a figure and prints a summary table in Markdown.

Run:  python evidence/evidence_plot.py [--outdir DIR]
"""

import argparse
import csv
import os
from collections import defaultdict

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
CSV = os.path.join(HERE, "cereal_cross_price_elasticities.csv")

# Toy model parameters (see substitution_toy.py).
RHO = {frozenset(("wheat", "rice")): 0.30,
       frozenset(("wheat", "maize")): 0.40,
       frozenset(("rice", "maize")): 0.20}
ALPHA = {"wheat": 3.0, "rice": 2.2, "maize": 1.5}
XI_BAND = (0.3, 0.6)

PAIRS = [("rice", "wheat"), ("wheat", "rice"),
         ("maize", "wheat"), ("wheat", "maize"),
         ("maize", "rice"), ("rice", "maize")]

STYLE = {  # concept -> marker
    "M": ("o", "Marshallian (uncompensated)"),
    "H": ("^", "Hicksian (compensated)"),
    "unstated": ("s", "concept not stated"),
    "feed": ("D", "feed demand (model-simulated)"),
}
COLOR = {  # verification -> colour
    "primary": ("#1f4e79", "value read in primary source"),
    "working-paper": ("#5b9bd5", "read in working-paper version"),
    "secondary": ("#c55a11", "secondary source only"),
    "not-reverified": ("#a6a6a6", "not re-verified"),
}


def toy_eta(g, h, xi):
    return xi * RHO[frozenset((g, h))] / ALPHA[g]


def load():
    with open(CSV, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def symlog(x, c=0.1):
    """Signed log scale that is linear near zero: sign(x) log10(1 + |x|/c)."""
    return np.sign(x) * np.log10(1.0 + np.abs(x) / c)


def figure(rows, path):
    fig, ax = plt.subplots(figsize=(11.5, 6.2))
    rng = np.random.default_rng(1)
    for k, (g, h) in enumerate(PAIRS):
        y0 = len(PAIRS) - 1 - k
        lo, hi = toy_eta(g, h, XI_BAND[0]), toy_eta(g, h, XI_BAND[1])
        ax.fill_betweenx([y0 - 0.38, y0 + 0.38], symlog(lo), symlog(hi), color="#ffd966", zorder=1)
        for r in rows:
            if r["demand_for"] != g or r["price_of"] != h:
                continue
            m = STYLE[r["concept"]][0]
            c = COLOR[r["verification"]][0]
            ax.plot(symlog(float(r["value"])), y0 + rng.uniform(-0.28, 0.28), m, color=c,
                    mec="k", mew=0.4, ms=6.5, alpha=0.9, zorder=3)
    ax.axvline(0, color="k", lw=0.8)
    ticks = [-1.5, -0.5, -0.2, -0.1, 0, 0.05, 0.1, 0.2, 0.5, 1, 2, 4]
    ax.set_xticks(symlog(np.array(ticks)))
    ax.set_xticklabels([f"{t:g}" for t in ticks], fontsize=8)
    ax.set_yticks(range(len(PAIRS)))
    ax.set_yticklabels([f"{g} demand\nwrt {h} price" for g, h in reversed(PAIRS)], fontsize=9)
    ax.set_xlabel("cross-price elasticity (signed log scale)")
    ax.set_title("Published cross-price elasticities among wheat, rice and maize\n"
                 "against the toy model's implied range (yellow: $\\xi$ = 0.3 to 0.6)", fontsize=11)
    from matplotlib.lines import Line2D
    from matplotlib.patches import Patch
    h1 = [Line2D([], [], ls="", marker=m, color="w", mec="k", label=lab) for m, lab in STYLE.values()]
    h2 = [Patch(color=c, label=lab) for c, lab in COLOR.values()]
    h3 = [Patch(color="#ffd966", label="toy model, $\\eta = \\xi\\rho\\varepsilon_d$")]
    ax.legend(handles=h1 + h2 + h3, fontsize=8, loc="center left", bbox_to_anchor=(1.01, 0.5))
    ax.text(0.01, 0.99, "complements  \u2190", transform=ax.transAxes, ha="left", va="top", fontsize=8)
    ax.text(0.53, 0.99, "\u2192  substitutes", transform=ax.transAxes, ha="left", va="top", fontsize=8)
    ax.set_ylim(-0.6, len(PAIRS) - 0.4)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def summary(rows):
    """Markdown table: per directed pair and concept, n, median, range, share positive.

    Counts estimates, not studies, and leaves out secondary, not re-verified and
    feed-model values.
    """
    groups = defaultdict(list)
    for r in rows:
        if r["verification"] in ("secondary", "not-reverified") or r["data_type"] == "feed-model":
            continue
        concept = r["concept"] if r["concept"] in ("M", "H") else None
        if concept:
            groups[(r["demand_for"], r["price_of"], concept)].append(float(r["value"]))
    lines = ["| Demand for | wrt price of | Concept | n | Median | Range | Share positive | Toy $\\eta$ ($\\xi$ = 0.3 to 0.6) |",
             "|---|---|---|---|---|---|---|---|"]
    for g, h in PAIRS:
        for c in ("H", "M"):
            v = groups.get((g, h, c))
            if not v:
                continue
            v = np.array(v)
            lines.append(f"| {g} | {h} | {'Hicksian' if c == 'H' else 'Marshallian'} | {len(v)} | "
                         f"{np.median(v):+.2f} | {v.min():+.2f} to {v.max():+.2f} | "
                         f"{np.mean(v > 0):.0%} | {toy_eta(g, h, 0.3):.3f} to {toy_eta(g, h, 0.6):.3f} |")
    return "\n".join(lines)


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    p.add_argument("--outdir", default=os.path.join(HERE, ".."),
                   help="folder whose figures/ subfolder receives the PNG")
    out = os.path.join(p.parse_args().outdir, "figures")
    os.makedirs(out, exist_ok=True)
    rows = load()
    figure(rows, os.path.join(out, "fig7_evidence_vs_toy.png"))
    print(summary(rows))


if __name__ == "__main__":
    main()
