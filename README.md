# Cross-crop substitution among wheat, rice and maize

<p align="center">
  <img src="docs/assets/logo.png" alt="Cross-crop substitution logo" width="160">
</p>

A toy model of a proposed demand-side substitution term for crop-by-crop grain market models, and a review of the empirical evidence on cross-price elasticities among wheat, rice and maize.

**Website:** https://mjpuma.github.io/cropsubstitution/

When one grain becomes expensive, buyers may shift part of their demand to the others. The proposed term multiplies each crop's baseline budget share by a factor that rises when the other crops' prices sit above an undisturbed reference run:

    M^g(t) = prod_{h != g} ( P^h(t) / Pbar^h(t) ) ** (xi * rho_gh * eps_d^g)

The toy model has one region and three grains. It imposes a wheat price shock and clears rice and maize markets against fixed supply, to show the term's sign, timing, size and open design choices. The implied cross-price elasticities range from 0.03 to 0.16. The website compares that range with the published evidence and highlights where the evidence is thin or conflicting. It also has an [interactive version of the model](https://mjpuma.github.io/cropsubstitution/explorer/) and a [literature explorer](https://mjpuma.github.io/cropsubstitution/literature/) that filters the estimates by crop pair, concept and crisis episode.

## Contents

| Path | Content |
|---|---|
| `substitution_toy.py` | The toy model; writes `figures/` and `toy_results.json` and prints the tables |
| `evidence/cereal_cross_price_elasticities.csv` | 131 published cross-price elasticity estimates from 29 studies, each with its source and verification status |
| `evidence/agrimate_relevance.csv` | Which estimates are relevant to Agrimate (national scale, verified, no quality flag), with the reason for each exclusion |
| `evidence/crisis_episodes.csv` | Global grain price crises (1972–74, 2007/08, 2010/11, 2022) used to tag estimates in the literature explorer |
| `evidence/evidence_plot.py` | Plots the evidence against the toy's implied range, writes `data/evidence.json` for the literature explorer and prints a summary table |
| `docs/javascripts/toy-model.js` | JavaScript port of the toy model for the interactive page; matches the Python results to rounding error |
| `docs/` | Website source (MkDocs Material, MathJax) |
| `glossary.yml` | Plain-language definitions of economics and model terms; shown as tap-or-hover bubbles across the site and on the Glossary page |
| `hooks/glossary.py` | MkDocs build hook that marks glossary terms in the pages and builds the Glossary page |
| `.github/workflows/pages.yml` | Rebuilds figures and publishes the website on every push to `main` |

## Running

```bash
pip install -r requirements.txt
python substitution_toy.py            # toy model: figures/ and toy_results.json
python evidence/evidence_plot.py      # evidence figure and summary table
```

Only `numpy` and `matplotlib` are needed. Both scripts run in a few seconds.

## License

Code is released under the [MIT License](LICENSE). Text, figures and the evidence table are released under [Creative Commons Attribution 4.0 International](LICENSE-CC-BY-4.0.md).

## Citation

Puma, M. J. (2026). *Cross-crop substitution among wheat, rice and maize: a toy model and a review of the evidence.* https://github.com/mjpuma/cropsubstitution

The demand functions follow the Agrimate market model: Kuhla, K., Kubiczek, P. and Otto, C. (2025). Understanding agricultural market dynamics in times of crisis: the dynamic agent-based network model Agrimate. *Ecological Economics* 231, 108546. https://doi.org/10.1016/j.ecolecon.2025.108546
