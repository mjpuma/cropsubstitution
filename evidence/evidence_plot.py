"""
Compare the toy model's implied cross-price elasticities with published
estimates for wheat, rice and maize.

Reads cereal_cross_price_elasticities.csv (one row per published estimate),
writes a figure, writes the table with crisis-episode and Agrimate-relevance tags
to DIR/data/evidence.json for the literature explorer and the evidence page, and prints a summary table in Markdown.

Run:  python evidence/evidence_plot.py [--outdir DIR]
"""

import argparse
import csv
import json
import os
import re
from collections import defaultdict

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
CSV = os.path.join(HERE, "cereal_cross_price_elasticities.csv")
EPISODES = os.path.join(HERE, "crisis_episodes.csv")
RELEVANCE = os.path.join(HERE, "agrimate_relevance.csv")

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


def parse_period(period):
    """First and last calendar year of a data period such as '1963-2005',
    '1991/92', '1964-79 (evaluated 1976)' or '85 studies 1987-2012'.
    Returns (None, None) when no year is given."""
    m = re.search(r"(1[89]\d\d|20\d\d)(?:\s*[-/–]\s*(\d{2,4}))?", period)
    if not m:
        return None, None
    y0 = int(m.group(1))
    if not m.group(2):
        return y0, y0
    tail = m.group(2)
    y1 = int(tail) if len(tail) == 4 else int(str(y0)[: 4 - len(tail)] + tail)
    return y0, y1


def crisis_tags(y0, y1, episodes):
    """Which crisis windows a data period overlaps, by calendar year.

    'during': a short sample (three years or fewer) that overlaps a window,
              for example a household survey fielded in a crisis year.
    'spans':  a longer series that includes a window among normal years.
    'none':   no overlap.  'unknown': period not stated.
    """
    if y0 is None:
        return "unknown", []
    hits = [e["id"] for e in episodes
            if y0 <= int(e["end_year"]) and y1 >= int(e["start_year"])]
    if not hits:
        return "none", []
    return ("during" if y1 - y0 + 1 <= 3 else "spans"), hits


def agrimate_tags(rows):
    """Relevance to Agrimate, from agrimate_relevance.csv.

    An estimate is relevant when it describes a whole country, or a population
    group within national data, and was verified with no quality flag. Rules
    are matched on study id, country and concept ('*' matches anything); the
    most specific rule wins. Every estimate must be covered by a rule.
    """
    with open(RELEVANCE, newline="", encoding="utf-8") as f:
        rules = list(csv.DictReader(f))
    out = []
    for r in rows:
        best, score = None, -1
        for rule in rules:
            if rule["id"] != r["id"]:
                continue
            if rule["country"] not in ("*", r["country"]) or rule["concept"] not in ("*", r["concept"]):
                continue
            sc = (rule["country"] != "*") + (rule["concept"] != "*")
            if sc > score:
                best, score = rule, sc
        if best is None:
            raise ValueError(f"agrimate_relevance.csv has no rule for {r['id']} ({r['country']}, {r['concept']})")
        pop = best["population"]
        if pop == "(from country)":
            m = re.search(r"\((.*)\)", r["country"])
            pop = m.group(1) if m else "whole country"
        out.append({"scale": best["scale"], "population": pop, "data_source": best["data"],
                    "agrimate": best["agrimate"] == "yes", "agrimate_reason": best["reason"]})
    return out


def export_json(rows, path):
    """Write the evidence table, with crisis tags, for the literature explorer."""
    with open(EPISODES, newline="", encoding="utf-8") as f:
        episodes = list(csv.DictReader(f))
    est = []
    for r, tag in zip(rows, agrimate_tags(rows)):
        y0, y1 = parse_period(r["period"])
        overlap, hits = crisis_tags(y0, y1, episodes)
        est.append({**r, "value": float(r["value"]), "year_start": y0, "year_end": y1,
                    "crisis_overlap": overlap, "crisis_episodes": hits, **tag})
    toy = {"rho": {f"{g}|{h}": RHO[frozenset((g, h))] for g, h in PAIRS}, "alpha": ALPHA,
           "xi_band": list(XI_BAND)}
    with open(path, "w", encoding="utf-8") as f:
        json.dump({"estimates": est, "episodes": episodes, "toy": toy}, f, indent=1,
                  ensure_ascii=False)


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    p.add_argument("--outdir", default=os.path.join(HERE, ".."),
                   help="folder whose figures/ subfolder receives the PNG and data/ the JSON")
    outdir = p.parse_args().outdir
    out = os.path.join(outdir, "figures")
    os.makedirs(out, exist_ok=True)
    rows = load()
    figure(rows, os.path.join(out, "fig7_evidence_vs_toy.png"))
    os.makedirs(os.path.join(outdir, "data"), exist_ok=True)
    export_json(rows, os.path.join(outdir, "data", "evidence.json"))
    print(summary(rows))


if __name__ == "__main__":
    main()
