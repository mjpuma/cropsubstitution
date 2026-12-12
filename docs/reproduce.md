# Reproducing the results

Everything on this site can be regenerated from the repository in under a minute on a laptop.

## Requirements

Python 3.9 or later, with `numpy` and `matplotlib`:

```bash
git clone https://github.com/mjpuma/cropsubstitution.git
cd cropsubstitution
pip install -r requirements.txt
```

## The toy model

```bash
python substitution_toy.py
```

This prints the identity checks, the implied elasticities (Table 1), the response to wheat price rises (Table 2), the reference-spike and lag results, and writes:

- `figures/fig1_wheat_shock_xi03.png` to `figures/fig6_response_curve.png`, and `figures/fig8_feed_threshold.png` for the optional feed channel ([design choice 7](design-choices.md#7-food-and-feed-one-smooth-term-or-two-channels));
- `toy_results.json`, with every number quoted on the [results](results.md) and [calculations](calculations.md) pages.

Use `--outdir DIR` to write them elsewhere. The website uses `--outdir docs`.

All parameters are module-level constants at the top of `substitution_toy.py`: `RHO`, `ALPHA`, `XI_BAND`, the baseline shares `A_D_STAR` and `A_C_STAR`, `EPS_C`, `SUPPLY_ELASTICITY`, and the shock shape (`RAMP`, `HOLD`, `HALF_LIFE`). Setting `SUPPLY_ELASTICITY` above zero lets quantity absorb part of the demand shift, which lowers the price responses.

## The evidence comparison

```bash
python evidence/evidence_plot.py
```

This reads `evidence/cereal_cross_price_elasticities.csv`, `evidence/crisis_episodes.csv` and `evidence/agrimate_relevance.csv`, writes `figures/fig7_evidence_vs_toy.png` and `data/evidence.json` (the data behind the [literature explorer](literature.md), with each estimate tagged by crisis episode), and prints Table 3 of the [evidence page](evidence.md).

The [interactive model](explorer.md) runs `docs/javascripts/toy-model.js`, a JavaScript port of `substitution_toy.py`. At the default parameters it reproduces the Python time series to within about 10<sup>−15</sup>.

The CSV has one row per published estimate, with the following columns:

| Column | Content |
|---|---|
| `id` | short study identifier |
| `study`, `country` | citation and country or subgroup |
| `demand_for`, `price_of` | direction: elasticity of demand for `demand_for` with respect to the price of `price_of` |
| `value` | the elasticity |
| `concept` | `M` (Marshallian), `H` (Hicksian), `unstated`, or `feed` |
| `data_type` | `household`, `time-series`, `meta-analysis` or `feed-model` |
| `method`, `period` | estimation method and data period |
| `verification` | `primary`, `working-paper`, `secondary` or `not-reverified` |
| `note` | table or page, and caveats |
| `source` | DOI or URL |

## The website

The site is built with [MkDocs Material](https://squidfunk.github.io/mkdocs-material/), with equations rendered by MathJax. To preview it locally:

```bash
pip install mkdocs-material
python substitution_toy.py --outdir docs
python evidence/evidence_plot.py --outdir docs
mkdocs serve
```

A GitHub Actions workflow (`.github/workflows/pages.yml`) regenerates the figures from the code and publishes the site on every push to `main`.

## Licenses

- Code (`substitution_toy.py`, `evidence/evidence_plot.py`, workflow and configuration): [MIT License](https://github.com/mjpuma/cropsubstitution/blob/main/LICENSE).
- Text, figures and the evidence table (`docs/`, `evidence/cereal_cross_price_elasticities.csv`): [Creative Commons Attribution 4.0 International](https://github.com/mjpuma/cropsubstitution/blob/main/LICENSE-CC-BY-4.0.md).
