# Empirical evidence

How strongly do wheat, rice and maize substitute for one another, and can the published estimates inform the substitution term in Agrimate? This page first sets out what the evidence can and cannot say about a regional market model, then pulls out the estimates that are relevant to Agrimate and compares them with the toy. The full set of studies, including meta-analyses, feed-demand studies, global models and elasticity databases, is in the [evidence appendix](evidence-appendix.md).

!!! abstract "Summary"
    - **The evidence is thin, scattered and inconsistent in sign.** We found 29 studies with numerical pairwise cross-price elasticities among wheat, rice and maize (131 estimates; [CSV](https://github.com/mjpuma/cropsubstitution/blob/main/evidence/cereal_cross_price_elasticities.csv)). For 25 of them we read the values in the primary source or a working-paper version. Almost all describe household food demand in a single country, often decades ago.
    - **Only part of the evidence speaks to Agrimate.** 79 of the 131 estimates, from 19 studies, are national in scale and verified without quality flags. Even these describe household food demand, adjusting over a year or more, not a regional purchaser buying for every use within weeks of a shock. They can check whether a region's implied elasticity is plausible; they cannot calibrate it.
    - **For rice and wheat, the sign is close to a coin toss.** Only 50–60% of estimates are positive, and the medians are about +0.01 to +0.02. Compensated (Hicksian) estimates involving maize are more consistently positive, with medians of +0.05 to +0.22.
    - **Direction matters more than the pair.** The minor staple responds far more to the dominant staple's price than the reverse, as Slutsky symmetry predicts.
    - **No synthesis exists.** No global meta-analysis pools cereal-pair cross-price elasticities. Standard elasticity databases aggregate cereals. The two global models with explicit cereal cross-price matrices (IMPACT and AGLINK-COSIMO) do not publish the values, and the standard GTAP model sets intermediate-input (including feed) substitution to zero by default.
    - **Feed links wheat and maize far more than food does.** Feed-demand evidence (mostly from the US) shows wheat feeding responding strongly to the maize price. Rice is essentially absent from feed.
    - **In 2007/08 the wheat-to-rice link ran through government policy, not household switching.**
    - **The toy's 0.03–0.16 is plausible but cannot be confirmed.** It lies near the middle of the compensated estimates: above the medians for rice–wheat, below them for pairs involving maize. It cannot represent complementarity, and its asymmetry follows own-price elasticities rather than budget shares.

!!! warning "A research gap, stated plainly"
    The parameters that determine how a price shock in one grain spreads to the others are among the least well identified in the food-security modelling toolkit. There is no agreed estimate, not even of sign, for rice–wheat substitution. No estimates exist for the aggregate regional demand (food, feed, processing and stocks together) that market models simulate. And the models used for policy analysis either do not publish their cross-crop parameters or set them to zero. We regard this gap as a research finding in its own right, not a detail to be hidden. It argues for treating the substitution scale \(\xi\) as a declared sensitivity range, and for new work estimating cross-crop demand responses at the market level.

## Are these estimates relevant to Agrimate?

Agrimate's substitution term needs one thing from the literature: how strongly a region's demand for one grain responds to another grain's price. The published estimates answer a related but narrower question. The table sets out where the two match.

| What Agrimate represents | What the published estimates measure | Match |
|---|---|---|
| A region's purchaser, buying for every use: food, feed, processing, biofuel and public stocks | Mostly household food demand. One study models total national use (China); one simulates feed demand (United States) | Weak for the purchaser; closer for the consumer, whose share describes food use |
| A region, usually a country | National time series and national household surveys, but also single provinces, programme areas and small samples | Good for national studies, which are selected below |
| Responses within half-month steps after a shock | Annual series and one-off survey cross-sections, which reflect adjustment over a year or more | Weak: the estimates describe slower adjustment |
| The exponent \(\eta\), a compensated response at baseline prices ([why](rationale.md#what-the-toys-eta-corresponds-to)) | Hicksian and Marshallian estimates, sometimes without saying which | Good for Hicksian estimates |
| Behaviour during price spikes | Almost entirely normal-times data ([crisis filter](literature.md#crisis-episodes)) | Weak |

In practice this means:

- **Use the estimates as a plausibility check, not a calibration target.** A region's implied \(\eta\) should sit within the range of that country's national Hicksian estimates. Where several national studies agree in sign and rough size, a region-specific \(\rho\) is defensible; elsewhere the substitution scale \(\xi\) should stay a declared sensitivity range.
- **The evidence fits rice best and maize least.** Food takes about 84% of rice use, two thirds of wheat use and 12% of maize use (see [food, feed and other uses](#food-feed-and-other-uses)), so household food elasticities describe most of the rice market and little of the maize market, where feed dominates.
- **Crises need a different channel.** In 2007/08 the wheat-to-rice link ran through export restrictions and public stocks ([market evidence](#market-evidence-from-the-200708-spike)), which in Agrimate belong to purchaser and trade behaviour, not to the demand term.

## Estimates relevant to Agrimate

We keep an estimate if it passes two tests:

1. **National scale.** It describes a whole country, from a national time series or a nationally representative household survey. Estimates for urban or rural households, or for income groups, within a national survey are kept and labelled, because a regional model would combine them with population weights. Samples from one state or province, a programme area or a few hundred households are left out.
2. **Verified, with no quality flag.** We read the value in the primary source or a working-paper version, and neither we nor the authors flagged a problem with its reliability or its consistency with demand theory.

<!-- agrimate-counts --> The classification of every study, with the reason for each exclusion, is in [agrimate_relevance.csv](https://github.com/mjpuma/cropsubstitution/blob/main/evidence/agrimate_relevance.csv). The [literature explorer](literature.md) shows these estimates by default.

**Table 1.** Estimates relevant to Agrimate, by direction and concept, against all verified estimates (as in Table 3 below) and the toy. "rice\|wheat" is rice demand with respect to the wheat price. Feed-model values are left out. Counts are estimates, with studies in brackets.

<!-- agrimate-summary -->

Three things stand out. First, the compensated evidence relevant to Agrimate is thin: two or three national studies per direction for the wheat pairs, and five for rice and maize, where one Malian study supplies six of the eleven values in each direction. Second, every gross (Marshallian) maize–wheat estimate in the set is negative. All come from Kenya, China and Nepal, while the compensated estimates for the same pair, from Egypt and Ethiopia, are all positive. Third, against the compensated medians the toy is higher for rice demand with respect to the wheat price (0.04–0.08 against 0.01) and lower in the other five directions, most of all for maize demand with respect to the rice price (0.04–0.08 against 0.34). In every direction the toy's band lies inside the range of the relevant compensated estimates. With so few studies behind each median, these comparisons say more about where the evidence is missing than about where the toy should sit.

**Table 2.** The relevant studies. "rice\|wheat" is the elasticity of rice demand with respect to the wheat price. M is Marshallian, H Hicksian. In the notes, P means the value was read in the primary source and WP in a working-paper version.

<!-- agrimate-studies -->

### Studies left out

<!-- agrimate-excluded -->

All 131 estimates, with full study details, are in the [evidence appendix](evidence-appendix.md).

## Market evidence from the 2007/08 spike

- **Headey and Fan (2010)** describe rice as "unusual in having relatively weak substitution effects with other cereals" ([doi:10.2499/9780896291782RM165](https://doi.org/10.2499/9780896291782RM165)). Headey and Fan (2008) attribute the rice spike mainly to export restrictions and hoarding in a thin market ([doi:10.1111/j.1574-0862.2008.00345.x](https://doi.org/10.1111/j.1574-0862.2008.00345.x)).
- **Mitchell (2008)** concludes the rice price rise "was largely a response to the increase in wheat prices rather than to changes in rice production or stocks". The mechanism was concern over grain adequacy, which triggered export bans and precautionary imports ([doi:10.1596/1813-9450-4682](https://doi.org/10.1596/1813-9450-4682)).
- **Timmer (2010)** traces the wheat-to-rice link to India's public food system. Short of wheat after the 2007 harvest, it retained more rice for public distribution and restricted rice exports, which he calls "an unexpected example of inter-commodity price linkages" ([doi:10.1016/j.foodpol.2009.09.002](https://doi.org/10.1016/j.foodpol.2009.09.002)). Timmer (2008) notes that wheat and rice are consumption substitutes in parts of Asia, and soft wheat a close substitute for maize in feed ([ADB WP 128](https://www.adb.org/sites/default/files/publication/28375/economics-wp128.pdf)).
- **Dawe (2009)** shows that large Asian countries insulated domestic rice prices more than wheat prices, muting the relative-price signals that would drive household substitution ([doi:10.37801/ajad2009.6.1.1](https://doi.org/10.37801/ajad2009.6.1.1)).

The cross-crop transmission in 2007/08 thus appears to have run mainly through government stock and trade decisions, not consumer demand. We found no verified source on cross-crop demand substitution during the 2010/11 spike.

## Food, feed and other uses

World shares of domestic supply, computed from FAOSTAT Food Balance Sheets (2020; rice in milled equivalent):

| Crop | Food | Feed | Seed | Losses | Processing | Other uses |
|---|---|---|---|---|---|---|
| Wheat | 66% | 22% | 4% | 4% | 1% | 3% |
| Maize | 12% | 59% | 1% | 5% | 6% | 19% |
| Rice | 84% | 5% | 2% | 4% | 2% | 3% |

USDA PSD data give similar feed shares: about 20% of world wheat and 60–68% of world maize use in recent marketing years (PSD has no feed line for rice). Food-demand elasticities therefore describe most of rice use, about two thirds of wheat use, and little of maize use. Source: [FAOSTAT](https://www.fao.org/faostat/en/#data/FBS) and [USDA PSD](https://apps.fas.usda.gov/psdonline/), accessed December 2026.

## Synthesis: the evidence against the toy

This section compares the toy with every verified estimate, including those left out of the Agrimate set; Table 1 above gives the Agrimate-relevant counterpart. The figure plots every tabulated estimate for the six directed wheat–rice–maize pairs. The yellow bars show the toy's implied elasticities at \(\xi = 0.3\) to 0.6.

![Figure 7](figures/fig7_evidence_vs_toy.png)

**Figure 7.** Published cross-price elasticities among wheat, rice and maize (signed logarithmic scale) and the toy model's implied range. Marker shape gives the elasticity concept; colour gives how the value was verified. Produced by `evidence/evidence_plot.py` from the [evidence CSV](https://github.com/mjpuma/cropsubstitution/blob/main/evidence/cereal_cross_price_elasticities.csv).

**Table 3.** Summary of verified estimates by directed pair and concept. The table counts estimates, not studies; several studies report more than one estimate, for example by income group. Secondary, not re-verified and feed-model values are excluded.

| Demand for | w.r.t. price of | Concept | n | Median | Range | Share positive | Toy \(\eta\) (\(\xi\) = 0.3 to 0.6) |
|---|---|---|---|---|---|---|---|
| rice | wheat | Hicksian | 5 | +0.01 | −0.59 to +0.33 | 60% | 0.041 to 0.082 |
| rice | wheat | Marshallian | 16 | +0.02 | −1.35 to +0.97 | 56% | 0.041 to 0.082 |
| wheat | rice | Hicksian | 6 | +0.02 | −0.14 to +0.39 | 50% | 0.030 to 0.060 |
| wheat | rice | Marshallian | 17 | +0.02 | −0.20 to +3.22 | 59% | 0.030 to 0.060 |
| maize | wheat | Hicksian | 4 | +0.05 | +0.05 to +0.28 | 100% | 0.080 to 0.160 |
| maize | wheat | Marshallian | 5 | −0.15 | −0.43 to +0.03 | 40% | 0.080 to 0.160 |
| wheat | maize | Hicksian | 4 | +0.15 | +0.04 to +0.31 | 100% | 0.040 to 0.080 |
| wheat | maize | Marshallian | 5 | −0.27 | −0.48 to +0.00 | 20% | 0.040 to 0.080 |
| maize | rice | Hicksian | 14 | +0.22 | −0.01 to +1.30 | 86% | 0.040 to 0.080 |
| maize | rice | Marshallian | 10 | −0.01 | −0.23 to +0.15 | 40% | 0.040 to 0.080 |
| rice | maize | Hicksian | 14 | +0.10 | −0.61 to +0.54 | 79% | 0.027 to 0.055 |
| rice | maize | Marshallian | 10 | −0.01 | −0.12 to +0.98 | 40% | 0.027 to 0.055 |

### Sign

The toy's elasticities are positive by construction. For rice and wheat the evidence is split: 50–60% of estimates are positive, and the negative ones are concentrated in national time-series studies (China, Kenya, Sri Lanka, the coefficients of Huang and David), in Marshallian estimates, and in maize-staple Mexico. Compensated estimates for pairs involving maize are more consistently positive (79–100%). The evidence therefore supports a positive *compensated* effect for maize pairs. For rice–wheat it neither supports nor rules one out.

### Magnitude

Compared with the medians of the compensated estimates, the toy is **higher for rice–wheat** (0.03–0.08 against medians of about 0.01–0.02) and for maize with respect to wheat (0.08–0.16 against 0.05). It is **lower** for wheat with respect to maize (0.04–0.08 against 0.15) and for both rice–maize directions (0.03–0.08 against 0.10–0.22). In every pair the toy band lies inside the range of compensated estimates. It is far below the largest values, which are responses of a minor staple to the dominant staple's price: Bangladeshi wheat with respect to rice (about 3), urban Pakistani rice with respect to wheat (about 1), and Malawian rice and Malian maize with respect to the main staple (about 1). These samples are small: four to fourteen estimates per pair and concept.

### Direction of asymmetry

The toy makes maize respond to wheat twice as strongly as wheat responds to maize, because maize has the lower \(\alpha\). In the evidence the asymmetry follows budget shares. In maize-staple rural Mexico, wheat responds to maize (0.31) far more than maize responds to wheat (0.05). In US feed use, wheat feeding responds to the maize price (0.34–0.68) while maize feeding barely responds to the wheat price (0.003). In those settings the toy's asymmetry runs the wrong way. In wheat-staple settings it may run the right way, but we found few compensated estimates there.

### Coverage

The purchaser in a market model buys for food, feed, processing and stocks. The evidence covers mostly household food demand, plus a few decades-old US feed studies. No study estimates cross-crop elasticities for the aggregate regional demand that a market model simulates.

### Bottom line

The toy's range of 0.03–0.16 is a defensible order of magnitude for a compensated, aggregate cross-price elasticity. It sits near the middle of the compensated household estimates and is consistent with the feed evidence that wheat and maize are the closest pair. It is not an estimate, and the evidence cannot narrow it much further. The literature most clearly supports three things: that the substitution scale be treated as a declared sensitivity band; that zero remain inside that band; and that model results be reported with the caveat that cross-crop demand responses are poorly identified.

## Gaps in the evidence

The following gaps are findings of this review, not omissions.

1. **No global synthesis.** No meta-analysis pools cross-price elasticities between individual cereals across countries. The most comprehensive global review (Cornelsen et al. 2015) excludes within-food-group cross-price elasticities by design, and the global own-price meta-analyses treat cereals as one group. The only meta-analysis that pools wheat–rice cross elasticities (Chen et al. 2016) covers China and cautions that its cross-price predictions are unreliable.
2. **Databases aggregate cereals.** The USDA ERS international demand tables have one "bread and cereals" category. The ERS literature database holds about a hundred grain-pair cross-price entries, from three countries.
3. **Model parameters are opaque or absent.** IMPACT and AGLINK-COSIMO contain cereal cross-price matrices but do not publish them. GLOBIOM has no food cross-price effects. Standard GTAP sets feed substitution to zero by default, and its feed-nest extensions use calibrated, not estimated, values that differ by a factor of two to five. Policy-relevant projections thus rest on cross-crop demand parameters that cannot be inspected.
4. **The sign depends on concept and method.** Marshallian and Hicksian estimates often disagree in sign. National time-series systems tend to give complements and household surveys substitutes. Several studies do not state which concept they report or which way their elasticity matrix reads, and some tables are internally inconsistent.
5. **The level of aggregation does not match.** No estimates exist for aggregate regional demand that includes feed, processing and public stocks. Feed-demand evidence is almost entirely from the United States and mostly decades old. No feed elasticity involving rice was found.
6. **Geographic gaps.** We found no verified pairwise estimates for Brazil, Peru, Colombia, Korea, Iran, Myanmar, Senegal, Morocco, Zambia or Mozambique, and no peer-reviewed estimate of the recent wheat-for-maize feed switching in China.
7. **Crisis behaviour is unmeasured.** Almost all elasticities are estimated from normal-times variation. The best-documented crisis episode (2007/08) suggests that cross-crop transmission ran through policy and expectations, which demand elasticities do not capture.

## Method of this review

Candidate studies were identified through Crossref, OpenAlex, AgEcon Search, IFPRI, World Bank, USDA ERS, FAO, OECD and model documentation, and through the reference lists of the studies found. Each source was checked by resolving its DOI or loading its official URL and matching title, authors and year. Values were read from tables in the primary document wherever possible. Scanned documents were read by optical character recognition, and uncertain characters are flagged in the CSV. Where a working-paper version was read instead of the journal version, this is marked WP. The review is broad but not a formal systematic review: it covers the studies we could find and verify, and absence from the tables is not evidence that a study does not exist. Corrections and additions are welcome as [issues](https://github.com/mjpuma/cropsubstitution/issues) on the repository.
