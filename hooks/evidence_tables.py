"""
MkDocs hook: tables of the estimates relevant to Agrimate, generated at build
time from docs/data/evidence.json (written by evidence/evidence_plot.py), so
that the evidence page always matches the CSV files.

Placeholders in docs/evidence.md:
  <!-- agrimate-counts -->    one sentence with the counts
  <!-- agrimate-summary -->   medians by direction and concept, against the toy
  <!-- agrimate-studies -->   one row per relevant study
  <!-- agrimate-excluded -->  the excluded studies and why
"""

import json
import os
import statistics
from collections import OrderedDict

PAGE = "evidence.md"
PAIRS = [("rice", "wheat"), ("wheat", "rice"), ("maize", "wheat"),
         ("wheat", "maize"), ("maize", "rice"), ("rice", "maize")]
VERIF = {"primary": "P", "working-paper": "WP", "secondary": "S", "not-reverified": "U"}
_data = None


def on_config(config, **kwargs):
    global _data
    path = os.path.join(config.docs_dir, "data", "evidence.json")
    with open(path, encoding="utf-8") as f:
        _data = json.load(f)
    return config


def _num(v, plus=False):
    s = f"{v:.4g}"
    if "e" in s:
        s = f"{v:.4f}"
    if plus and v > 0:
        s = "+" + s
    return s.replace("-", "−")


def _two(v):
    return f"{v:+.2f}".replace("-", "\u2212").replace("+0.00", "0.00").replace("\u22120.00", "0.00")


def _toy(g, h, xi):
    t = _data["toy"]
    return xi * t["rho"][f"{g}|{h}"] / t["alpha"][g]


def _verified(e):
    return (e["verification"] not in ("secondary", "not-reverified")
            and e["data_type"] != "feed-model" and e["concept"] in ("M", "H"))


def _counts():
    est = _data["estimates"]
    rel = [e for e in est if e["agrimate"]]
    n_st = len({e["study"] for e in est})
    r_st = len({e["study"] for e in rel})
    return (f"**{len(rel)} of the {len(est)} estimates, from {r_st} of the {n_st} studies, pass both tests.**")


def _summary():
    est = _data["estimates"]
    lo, hi = _data["toy"]["xi_band"]
    lines = ["| Direction | Concept | Estimates (studies) | Median (range) | Share positive "
             "| All verified: median (n) | Toy \\(\\eta\\), \\(\\xi\\) = 0.3 to 0.6 |",
             "|---|---|---|---|---|---|---|"]
    for g, h in PAIRS:
        for c, name in (("H", "Hicksian"), ("M", "Marshallian")):
            sel = [e for e in est if e["agrimate"] and e["concept"] == c and e["demand_for"] == g and e["price_of"] == h]
            allv = [e["value"] for e in est if _verified(e) and e["concept"] == c and e["demand_for"] == g and e["price_of"] == h]
            toy = f"{_toy(g, h, lo):.3f} to {_toy(g, h, hi):.3f}"
            ref = f"{_two(statistics.median(allv))} ({len(allv)})" if allv else "—"
            d = f"{g}\\|{h}"
            if not sel:
                lines.append(f"| {d} | {name} | 0 | — | — | {ref} | {toy} |")
                continue
            v = [e["value"] for e in sel]
            pos = sum(x > 0 for x in v) / len(v)
            lines.append(f"| {d} | {name} | {len(v)} ({len({e['study'] for e in sel})}) | "
                         f"{_two(statistics.median(v))} ({_two(min(v))} to {_two(max(v))}) | "
                         f"{pos:.0%} | {ref} | {toy} |")
    return "\n".join(lines)


def _notes(rows):
    notes = []
    text = " ".join(e["note"].lower() for e in rows)
    if "orientation not labelled" in text or "row = demand assumed" in text:
        notes.append("table orientation assumed")
    if "not significant" in text:
        notes.append("some values not significant")
    if "ocr" in text:
        notes.append("scanned table read by OCR")
    if "proxied by bread" in text:
        notes.append("wheat measured as bread")
    if any(e["data_type"] == "feed-model" for e in rows):
        notes.append("model-simulated feed demand, not estimated")
    if any(e["data_type"] == "time-series" for e in rows):
        notes.append("national time series")
    if any(e["crisis_overlap"] == "during" for e in rows):
        notes.append("data collected during a crisis window")
    return "; ".join(notes)


def _studies():
    groups = OrderedDict()
    for e in sorted((e for e in _data["estimates"] if e["agrimate"]),
                    key=lambda e: (e["country"].split(" (")[0], e["study"])):
        groups.setdefault((e["study"], e["country"].split(" (")[0]), []).append(e)
    lines = ["| Country | Study | Data | Estimates | Notes |", "|---|---|---|---|---|"]
    for (study, country), rows in groups.items():
        pops = sorted({e["population"] for e in rows})
        if pops == ["whole country"]:
            where = country
        elif len(pops) == 1:
            where = f"{country}, {pops[0]}"
        else:
            where = f"{country}, {len(pops)} groups ({', '.join(pops)})"
        cells = OrderedDict()
        for e in rows:
            cells.setdefault((e["demand_for"], e["price_of"], e["concept"]), []).append(e["value"])
        parts = []
        for (g, h, c), vals in cells.items():
            label = {"unstated": "?"}.get(c, c)
            if len(vals) == 1:
                parts.append(f"{g}\\|{h} {_num(vals[0])} ({label})")
            else:
                parts.append(f"{g}\\|{h} {_num(min(vals))} to {_num(max(vals))} ({label}, {len(vals)} values)")
        verif = "/".join(sorted({VERIF[e["verification"]] for e in rows}))
        notes = "; ".join(x for x in (verif, _notes(rows)) if x)
        lines.append(f"| {where} | [{study}]({rows[0]['source']}) | {rows[0]['data_source']} | "
                     f"{'<br>'.join(parts)} | {notes} |")
    return "\n".join(lines)


def _excluded():
    out = OrderedDict()
    for e in _data["estimates"]:
        if e["agrimate"]:
            continue
        key = (e["study"], e["country"].split(" (")[0])
        part = "" if all(x["agrimate"] is False for x in _data["estimates"] if x["study"] == e["study"]) \
            else f" ({'Hicksian' if e['concept'] == 'H' else 'Marshallian' if e['concept'] == 'M' else e['concept']} values only)"
        out.setdefault(key, (e["agrimate_reason"], part, 0))
        r, p, n = out[key]
        out[key] = (r, p, n + 1)
    lines = []
    for (study, country), (reason, part, n) in sorted(out.items(), key=lambda kv: kv[0][1]):
        lines.append(f"- **{study}**, {country}{part}, {n} estimate{'s' if n > 1 else ''}. {reason}.")
    return "\n".join(lines)


def on_page_markdown(markdown, page, **kwargs):
    if page.file.src_uri != PAGE or _data is None:
        return markdown
    for key, fn in (("agrimate-counts", _counts), ("agrimate-summary", _summary),
                    ("agrimate-studies", _studies), ("agrimate-excluded", _excluded)):
        markdown = markdown.replace(f"<!-- {key} -->", fn())
    return markdown
