# Open design choices

The following features of the mechanism are choices, not consequences of market economics. The toy shows what each one implies; it does not settle any of them. Where the [evidence review](evidence.md) bears on a choice, we say so.

## 1. The product (constant-elasticity) form of \(M\)

The factor is a product of power terms. It therefore responds to the logarithm of each price ratio, combines the two partner crops multiplicatively, and is symmetric in logs: a halving of a partner's price lowers demand by the same proportion that a doubling raises it. That symmetry is what turns a reference spike into a spurious negative signal ([Figure 5](results.md#a-spike-in-the-reference-price)).

Alternatives:

- a one-sided factor that responds only to prices above the reference;
- a bounded ratio, for example \(\min\{\max(P/\bar P, r_{\min}), r_{\max}\}\);
- attaching substitution elsewhere in the purchaser's or consumer's problem, for example through a nested CES across grains.

*Evidence:* the constant-elasticity form is standard in partial-equilibrium models such as IMPACT. Demand systems estimated on household data (AIDS, QUAIDS, EASI) imply elasticities that vary with budget shares and price levels; the evidence does not single out any particular functional form.

## 2. A single scale \(\xi\)

One scale multiplies every pair. The values 0, 0.3 and 0.6 are a sensitivity band declared before any coupled run, not an estimate. The toy shows the response is close to linear in \(\xi\) for shocks of this size.

*Evidence:* the published estimates are too dispersed, and too inconsistent in sign, to pin down \(\xi\). That supports treating it as a sensitivity range rather than a calibrated value.

## 3. Fixed, symmetric \(\rho\)

The pairwise substitutability \(\rho\) is fixed at 0.30 (wheat–rice), 0.40 (wheat–maize) and 0.20 (rice–maize), and is symmetric. It is not estimated. Fixing it in advance guards against tuning it to fit a particular historical spillover, such as 2007/08, which also involved biofuel demand for maize and export restrictions on rice that a demand term does not represent.

*Evidence:* the ranking (wheat–maize highest) agrees with the feed-demand evidence, where wheat and maize are close substitutes and rice barely enters. The household food-demand evidence gives no consistent ranking, and in several studies maize and wheat are complements.

## 4. Scaling by each crop's own \(\varepsilon_d\)

Multiplying by the responding crop's own demand elasticity makes the cross response proportional to \(1/\alpha\): crops with less elastic demand also substitute less. It also makes the cross elasticities asymmetric, with \(\eta_{gh}/\eta_{hg} = \alpha_h/\alpha_g\). The toy shows that this choice matters much more for the demand shift than for the price response ([Figure 3](results.md#sweep-over-the-demand-parameter-alpha)).

Alternatives:

- a cross response independent of each crop's own price sensitivity (\(\eta_{gh} = \xi\rho_{gh}\));
- a share-weighted form consistent with Slutsky symmetry, for example \(\eta_{gh} \propto \rho_{gh}\, w_h\), in which the crop with the smaller budget share responds more.

*Evidence:* in the literature, asymmetry follows budget shares: the minor staple responds more to the dominant staple's price. The toy's asymmetry follows own-price elasticities instead. The two coincide in some regions and are reversed in others (for example maize-staple Mexico and Malawi). See the [economic rationale](rationale.md#asymmetry-in-the-toy-versus-in-demand-theory).

## 5. The undisturbed-run reference

Measuring prices against an undisturbed run makes \(M\) exactly one in that run and removes drift, at the cost of one extra run per experiment. It also imports every irregularity of the reference run into the coupled run, as the spike example shows. An alternative is a single baseline price path per crop set at initialisation. That avoids the noise but does not track each purchaser's realised index.

## 6. Only positive substitution

Because every \(\rho > 0\) and \(\xi \ge 0\), the term can only produce substitutes. Many estimates, especially Marshallian ones and those from national time series, find cereals to be complements. If the term is read as a compensated (Hicksian) effect, positive values are the natural choice. But the model then carries no income effect from staple price rises, which in poor regions is the main channel by which a rice price spike reduces wheat or maize consumption.

## 7. Food and feed: one smooth term or two channels?

The factor applies one smooth response to everything a regional purchaser buys. Households and feed buyers behave differently, though. Households that eat a grain directly switch little and gradually, which is what the household elasticities measure. Feed buyers mix wheat and maize by least-cost rations: they hardly switch at all until the price of one relative to the other passes a break-even point, and then they switch a lot. In the United States, the share of wheat used as feed has ranged from under 1% to about 20% as the wheat-to-maize price ratio moved (Zulauf, 2016; [feed evidence](evidence-appendix.md#d-feed-demand)). How much of each grain goes to feed differs widely by region, so the strength and the shape of substitution should differ too.

The published Agrimate has one purchaser and one consumer per region and crop, buying for every use, so a single factor has to stand in for both behaviours. The toy now includes an optional second channel to show what separating them would do. It is off by default, and with it off every result on this site is unchanged.

**Two channels.** For crop \(g\) with feed share \(\phi_g\) of its use,

\[
M^g \;=\; (1-\phi_g)\, M^g_{\text{food}} \;+\; \phi_g\Big[1 - \sum_h F\!\big(P^g/P^h\big)\Big] \;+\; \sum_h \phi_h\,\frac{V_h}{V_g}\, F\!\big(P^h/P^g\big),
\]

where \(M^g_{\text{food}}\) is the smooth factor of equation (3), \(V\) is each crop's total use, and the sums run over the other feed grain (only wheat and maize; rice is treated as food). The switching function

\[
F(q) \;=\; s_{\max}\, S(z), \qquad z = \min\!\left\{\max\!\left[\frac{\ln q - \ln(1+\tau)}{\ln(1+w)},\,0\right],1\right\}, \qquad S(z) = 3z^2 - 2z^3,
\]

is zero until the dearer grain's price exceeds the other's by the threshold \(\tau\), rises smoothly over a further band \(w\), and moves at most a share \(s_{\max}\) of the dearer grain's feed use. The toy uses \(\tau = 0.15\), \(w = 0.25\) and \(s_{\max} = 0.5\); these are illustrative, not estimated. Prices are compared with their normal ratio (here 1), not with an undisturbed run.

**Regional dependence comes from data.** The feed shares and use ratios are observed, so no region needs a hand-set \(\rho\):

| Region (USDA PSD, 2025) | Wheat used as feed | Maize used as feed | Wheat use / maize use |
|---|---|---|---|
| India | 6% | 58% | 2.25 |
| China | 22% | 74% | 0.47 |
| European Union | 44% | 73% | 1.55 |
| United States | 10% | 48% | 0.09 |

![Figure 8](figures/fig8_feed_threshold.png)

**Figure 8.** Largest maize price rise in the toy as the wheat shock grows, at \(\xi = 0.3\) with fixed supply. The dashed line is the smooth term alone; the coloured lines add the feed channel with each region's feed shares. The grey band marks where feed switching would start and finish if the maize price did not move. Produced by `substitution_toy.py`.

The figure shows three things:

- **Below the threshold, feed-heavy regions substitute less.** At a 10% wheat rise, maize prices rise by 0.3–0.6% with the feed channel, against 1.1% with the smooth term alone, because the smooth response now covers only the food share. This is why substitution is hard to see in normal-times data.
- **Past the threshold, the response depends on how much wheat is fed.** At a 50% wheat rise, maize prices rise by 22% with the European Union's shares, 11% with India's, 8.5% with China's and 3% with those of the United States, against 5% with the smooth term. The European Union feeds a lot of wheat relative to its maize use; the United States feeds very little. India moves despite feeding little wheat, because it uses twice as much wheat as maize.
- **Arbitrage pins the price ratio.** Once switching starts, maize prices rise until the wheat-to-maize ratio is back inside the switching band, so maize follows wheat. The response then levels off as switching reaches \(s_{\max}\). All toy numbers are upper bounds, because supply is fixed.

**What separating the channels would need in a full model:**

- feed shares by region and crop (USDA PSD has them for wheat and maize, not for rice), and a decision on whether processing and biofuel use, which PSD reports together, belong with food or with neither;
- a normal price ratio for each grain pair and region, instead of the undisturbed run. This avoids the reference-spike problem of [choice 5](#5-the-undisturbed-run-reference) but has to be set at calibration;
- values for \(\tau\), \(w\) and \(s_{\max}\). The US feed-share evidence and least-cost feed formulation could constrain them; no cross-country estimates exist;
- a market-clearing step that copes with a sharp threshold. In the toy the simple fixed-point iteration flips between "no switching" and "full switching", so the toy falls back to bisection on the maize price;
- ideally, a separate feed buyer in each region, so that the threshold sits with the agent that makes the decision rather than inside an averaged factor.

*Evidence:* the feed-demand studies are the only evidence of large cross-grain responses, and they come almost entirely from the United States. Household studies cannot speak to this channel at all.

## Consequences to report alongside results

Two further features are consequences, not choices, but should be stated alongside any results:

- the **one-step lag** of consumption behind purchases ([Figure 4](results.md#the-one-step-lag-in-consumption));
- the **absence of a shared regional budget**, which lets total grain spending rise by several per cent at \(\xi > 0\) ([Figure 1](results.md#a-50-wheat-price-rise)).
