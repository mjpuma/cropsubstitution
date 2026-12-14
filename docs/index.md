# Cross-crop substitution among wheat, rice and maize

<p align="center">
  <img src="assets/logo.png" alt="Cross-crop substitution logo" width="160">
</p>

**A toy model of a proposed demand-side substitution term, and a review of the empirical evidence on cereal cross-price elasticities**

Michael J. Puma

---

When one grain becomes expensive, buyers may shift part of their demand to the others. Grain market models that simulate each crop separately cannot represent that spillover. This site documents a simple proposal for adding it: each crop's baseline budget share is multiplied by a *substitution factor* that rises when the other crops' prices sit above an undisturbed reference run. The proposal is meant for crop-by-crop agent-based market models such as Agrimate ([Kuhla, Kubiczek and Otto, 2025](https://doi.org/10.1016/j.ecolecon.2025.108546)), whose published version demonstrates wheat.

Before such a term goes into a full model, it is worth seeing how it behaves in a deliberately small setting. The toy model here has one region and three grains, imposes a wheat price shock from outside, and clears simple rice and maize markets against fixed supply. That is enough to show the mechanism's sign, timing, size and open choices, without suppliers, trade networks or storage getting in the way. The site also reviews the economics literature on how strongly wheat, rice and maize actually substitute for one another, and compares that evidence with the elasticities the toy implies.

The material is public so that the assumptions, the code and the evidence can be checked by anyone. You can run the toy yourself in the [interactive model](explorer.md), filter the published estimates in the [literature explorer](literature.md), and tap any term underlined with dots for a plain-language definition (all are collected in the [glossary](glossary.md)).

## Main findings

**The toy model**

- **The off switch is exact.** With the substitution scale \(\xi = 0\), the factor is exactly one and the toy reproduces its undisturbed prices with zero difference. The same holds at any \(\xi\) when no crop deviates from the reference run.
- **The effect is small and positive.** A 50% wheat price rise raises the rice and maize substitution factors by 1.8% and 3.4% at \(\xi = 0.3\), and by 3.9% and 7.3% at \(\xi = 0.6\). The implied cross-price elasticities range from **0.03 to 0.16** across all crop pairs and both non-zero scales.
- **Prices respond more than quantities.** With supply fixed in the short run, the demand shift appears entirely in price. Rice rises by up to 3.4% and maize by up to 4.8% at \(\xi = 0.3\), and by up to 7.4% and 10.3% at \(\xi = 0.6\). These are upper bounds: any supply or stock response would reduce them.
- **A noisy reference produces spurious negative substitution.** Because the factor is a ratio to the undisturbed run, a one-step spike in that reference reads as a collapse in the partner crop's price. This needs a design decision before the term is used.
- **Feed buyers may need a different rule.** Feed buyers switch between wheat and maize only once their relative price passes a break-even point, and then switch a lot. An optional feed channel in the toy, using regional feed shares from USDA, shows the consequence: below the threshold, feed-heavy regions substitute less than the smooth term implies; past it, the response depends on how much wheat a region feeds. At a 50% wheat price rise, maize prices rise by 22% with the European Union's feed shares and 3% with those of the United States, against 5% with the smooth term alone ([design choice 7](design-choices.md#7-food-and-feed-one-smooth-term-or-two-channels)).

**The empirical evidence** ([full review](evidence.md))

- **Few studies, many caveats.** We tabulate 29 studies with numerical wheat–rice–maize cross-price elasticities (131 estimates, [downloadable](https://github.com/mjpuma/cropsubstitution/blob/main/evidence/cereal_cross_price_elasticities.csv)). For 25 of them we read the values in the primary source or a working-paper version. We also review meta-analyses, feed-demand studies, global models and elasticity databases. Almost all the estimates describe household food demand in a single country.
- **The sign is not settled.** Rice–wheat estimates are positive (substitutes) in only about 50–60% of cases, and their medians are close to zero (about +0.01 to +0.02). Gross (Marshallian) cross-price elasticities between staples are often negative, because a rise in the price of a staple with a large budget share cuts real income. Compensated (Hicksian) estimates are more often positive, typically +0.02 to +0.35.
- **Only part of it speaks to Agrimate.** 79 of the 131 estimates, from 19 studies, are national in scale and verified without quality flags ([selection](evidence.md#estimates-relevant-to-agrimate)). Even these describe household food demand adjusting over a year or more, not a regional purchaser buying for every use within weeks of a shock, so they can check a region's implied elasticity but not calibrate it.
- **Direction matters more than the pair.** The minor staple responds far more to the dominant staple's price than the reverse. Examples are Malawian rice demand with respect to the maize price (0.98, against 0.15 the other way) and Bangladeshi wheat with respect to the rice price (about 3). A single "rice–wheat elasticity" is not well defined.
- **Crisis behavior is unmeasured.** Only three studies use data collected during a global price spike, four more use long series that include one, and none covers 2022 ([crisis filter](literature.md#crisis-episodes)). In 2007/08 the wheat-to-rice link ran mainly through export restrictions and public stocks, not household switching.
- **No synthesis exists.** No global meta-analysis pools cereal-pair cross-price elasticities. The main global review excludes them by design. The USDA ERS international elasticity tables aggregate all cereals. The global models that do contain cereal cross-price parameters (IMPACT, AGLINK-COSIMO) do not publish them.
- **The toy's 0.03–0.16 is plausible, but the evidence cannot confirm it.** Against all verified compensated estimates, the range sits near the medians. Against the estimates relevant to Agrimate, it is lower in five of six directions, but those medians rest on two to five studies each. It is well below the large minor-staple responses. And by construction it cannot reproduce the complementarity that many studies report. **The thinness and inconsistency of this evidence is itself a research finding:** the cross-crop demand parameters that matter for food-crisis models are poorly identified.

## How this site is organized

| Page | Content |
|---|---|
| [The mechanism](mechanism.md) | Every equation, with each symbol defined |
| [Economic rationale](rationale.md) | Why scale budget shares, how the term relates to demand theory and to existing models |
| [Toy setting and results](results.md) | Model set-up and the six figures (the optional feed channel is under [design choice 7](design-choices.md#7-food-and-feed-one-smooth-term-or-two-channels)) |
| [Back-of-the-envelope calculations](calculations.md) | Implied elasticities, worked examples, a linear approximation for price effects |
| [Open design choices](design-choices.md) | Choices that the toy illuminates but cannot settle |
| [Empirical evidence](evidence.md) | Whether the evidence can inform Agrimate; the relevant estimates; comparison with the toy; gaps |
| [Evidence appendix](evidence-appendix.md) | Every study found: demand systems, meta-analyses, feed studies, global models and databases |
| [Interactive model](explorer.md) | The toy model running in your browser, with sliders for every parameter |
| [Literature explorer](literature.md) | The published estimates, opening on those relevant to Agrimate; filterable by crop pair, concept, data and crisis episode |
| [Glossary](glossary.md) | Plain-language definitions of the economics and model terms used on the site |
| [References](references.md) | All sources, with DOIs or URLs |
| [Reproducing the results](reproduce.md) | Running the script, data files and licenses |

## Scope and caveats

This is a teaching model, not a forecast. It has no suppliers, storage, trade network, export restrictions or regional detail, and it holds wheat on an imposed path. Its budget shares, and the switching parameters of the optional feed channel, are illustrative. It shows the sign, timing and rough size of the substitution term and the consequences of the open choices. It does not predict how a coupled multi-crop market model would behave in the 2007/08 or 2010/11 crises; that test needs a full model with all three crops on a common calibration basis.

## License and citation

Code is released under the [MIT License](https://github.com/mjpuma/cropsubstitution/blob/main/LICENSE). Text, figures and the evidence table are released under [Creative Commons Attribution 4.0](https://github.com/mjpuma/cropsubstitution/blob/main/LICENSE-CC-BY-4.0.md). Please cite as:

> Puma, M. J. (2026). *Cross-crop substitution among wheat, rice and maize: a toy model and a review of the evidence.* https://github.com/mjpuma/cropsubstitution
