# Toy setting and results

## The toy setting

The toy keeps the demand functions and the substitution factor exactly as on the [mechanism page](mechanism.md), and replaces everything else with the simplest closure that still produces prices.

- **Region and time.** One region, three crops, 24 steps per year, three years. Each crop's reference price follows a gentle seasonal cycle around one, with an amplitude of 4–6%.
- **Wheat shock.** The wheat price is imposed. From the start of year two it rises over three months to 50% above its reference, holds for three months, then decays back with a half-life of three months. Wheat does not respond to rice or maize in the toy.
- **Rice and maize markets.** Each step, rice and maize purchases must equal a fixed supply, set equal to what the purchaser buys in the undisturbed run. Rice and maize prices therefore adjust until demand, shifted by the substitution factor, equals that supply. Each crop's factor depends on the other's price, so the two markets are solved jointly.
- **Parameters.** Baseline purchase and consumption shares of 0.15 for each crop (illustrative); \(\varepsilon_c = 0.1\); \(\alpha = 3\) for wheat, 2.2 for rice and 1.5 for maize, so \(\varepsilon_d = 0.33\), 0.45 and 0.67; no restocking term.

The toy has no suppliers, trade network, storage or export restrictions. Fixed supply is the most important simplification. In a full market model, suppliers release stocks and adjust their offers as prices rise, so quantities move and prices move less. The toy's price responses are therefore an **upper bound** for a given demand shift, and none of its numbers is a prediction of a coupled multi-crop run.

## The reference run and the off switch

In the undisturbed run (no wheat shock), the largest deviation of the substitution factor from one is zero at \(\xi = 0.3\): the factor is exactly one at every step. With the wheat shock and \(\xi = 0\), both the largest deviation of \(M\) from one and the largest relative difference between rice or maize prices and their references are zero. The identity is exact in floating-point arithmetic, not merely within a tolerance.

## A 50% wheat price rise

![Figure 1](figures/fig1_wheat_shock_xi03.png)

**Figure 1.** Response to a 50% wheat price rise at \(\xi = 0.3\). (a) Imposed wheat price and its reference. (b) Substitution factor for rice and maize; dotted lines show the undisturbed run, where \(M = 1\). (c) Change in the purchase share (solid, same step) and consumption share (dashed, one step later). (d) Change in price (solid) and consumption (dashed) relative to the undisturbed run. Grey shading marks the rise and plateau of the shock.

The substitution factor (panel b) follows the wheat price ratio, peaking at 1.018 for rice and 1.034 for maize. Maize responds about twice as strongly as rice because both its substitutability with wheat (\(\rho = 0.4\) against 0.3) and its demand elasticity (0.67 against 0.45) are larger. The purchase share moves with the factor at the same step, and the consumption share follows one step later (panel c). Rice and maize prices rise by up to 3.4% and 4.8%, and consumption by up to 1.1% and 2.3% (panel d). Consumption rises less than the share because the higher price works against it.

Two smaller features are worth noticing. At the first step of the shock, consumption dips slightly below the reference: prices have already risen, but the consumption share still carries the previous step's factor of one. When the wheat price starts to fall at the end of the plateau the reverse happens, and consumption briefly ticks up. Both are consequences of the one-step lag. Spending by the rice and maize purchasers together rises by up to 4.1% at \(\xi = 0.3\) (8.8% at \(\xi = 0.6\)). Nothing in the model offsets this against wheat spending: each crop keeps its own budget.

## Sweep over the substitution scale \(\xi\)

![Figure 2](figures/fig2_xi_sweep.png)

**Figure 2.** Sweep over \(\xi\) for a 50% wheat price rise. (a) Substitution factor. (b) Price relative to the undisturbed run. (c) Consumption relative to the undisturbed run. Line style indicates \(\xi\); the \(\xi = 0\) curves coincide with zero change.

At \(\xi = 0\) every curve lies exactly on its reference. The response is close to proportional to \(\xi\). Doubling \(\xi\) from 0.3 to 0.6 raises the peak maize factor from 1.034 to 1.073 and the peak maize price change from 4.8% to 10.3%. Because the factor is a power of the price ratio, the response is linear in the logarithm of the ratio, not in the ratio itself.

## Sweep over the demand parameter \(\alpha\)

![Figure 3](figures/fig3_alpha_sweep.png)

**Figure 3.** Response to a 50% wheat price rise at \(\xi = 0.6\) as a function of the responding crop's \(\alpha\). (a) Demand shift at an unchanged own price, \(M - 1\). (b) Own price change with fixed supply. Dots mark the toy's values (rice 2.2, maize 1.5); the dotted line marks \(\alpha = 3\).

Because \(\eta_{gh}\) contains the responding crop's own demand elasticity \(\varepsilon_d = 1/\alpha\), the demand shift at an unchanged own price is inversely proportional to \(\alpha\) (panel a). The price response is much less sensitive to \(\alpha\) (panel b), because the same elasticity appears twice. A larger \(\varepsilon_d\) enlarges the demand shift, but it also makes demand more responsive to the crop's own price, which damps the price rise needed to clear the market. The [calculations page](calculations.md#price-response-under-fixed-supply) derives this.

## The one-step lag in consumption

![Figure 4](figures/fig4_consumption_lag.png)

**Figure 4.** Timing of the response to a permanent 50% step in the wheat price at step \(t_0\) (\(\xi = 0.6\)). (a) Wheat price relative to reference. (b, c) Change in the purchase share, which uses the current factor, and in the consumption share, which uses the previous step's factor.

The rice purchase share rises by 3.92% at \(t_0\) itself. The consumption share is unchanged at \(t_0\) and rises by the same amount one step later. Maize behaves the same way (7.31%). These values are slightly larger than the wheat channel alone would give, because rice and maize also respond to each other's higher prices. With half-month steps the lag is short relative to the shocks of interest. Its visible effects are the small dip and tick in consumption at turning points, and a temporary mismatch between purchases and consumption that a restocking term would absorb.

## A spike in the reference price

The reference \(\bar P\) is a recorded model run, not a smooth curve. Suppose the undisturbed run shows a spike in a partner crop's index at some step that the coupled run does not, for example because a supplier optimisation failed to converge at that step. Then the ratio \(P/\bar P\) falls far below one, and the factor reads it as a collapse in that crop's price. Ratios this extreme can occur in recorded runs; we use 0.21 as an illustrative value. With \(\xi = 0.3\), \(\rho = 0.4\) and \(\alpha = 3\), the exponent is \(0.3 \times 0.4/3 = 0.04\), and \(0.21^{0.04} = 0.939\). That is about a 6% cut in the affected crop's purchase share for that step, with the consumption share cut one step later.

![Figure 5](figures/fig5_reference_spike.png)

**Figure 5.** Effect of a one-step spike in the recorded wheat reference (\(P/\bar P = 0.21\)) with the actual wheat price unchanged, \(\xi = 0.3\). (a) Actual wheat index and recorded reference. (b) Substitution factor for rice and maize with \(\alpha = 3\) for all crops (solid) and with the toy's crop-specific \(\alpha\) values (dashed). (c) Resulting price change under fixed supply.

With \(\alpha = 3\) for all crops, the maize factor falls to 0.937 and the rice factor to 0.951. The maize value is slightly below the single-channel 0.939 because rice prices also fall and feed back. With the crop-specific \(\alpha\) values, the maize factor falls to 0.878 and the rice factor to 0.933. Under fixed supply this lowers maize prices by 17% and rice prices by 12% for one step. That is a large artefact relative to the genuine spillovers above.

![Figure 6](figures/fig6_response_curve.png)

**Figure 6.** Substitution factor from the wheat channel alone as a function of the wheat price ratio (logarithmic axis), at the toy's crop-specific \(\alpha\). Vertical lines mark the reference-spike ratio of 0.21 and wheat rises of 50% and 100%. The maize curve at \(\xi = 0.3\) nearly coincides with the rice curve at \(\xi = 0.6\) because their exponents are almost equal (0.080 and 0.082).

Because the factor responds to the logarithm of the ratio, a ratio of 0.21 (\(\ln 0.21 = -1.56\)) moves it about four times as far as a 50% rise (\(\ln 1.5 = +0.41\)). Three remedies are possible:

- inspect the reference run to find out why it spiked;
- smooth the reference over a few steps;
- bound the ratio, or make it one-sided so that only prices above the reference trigger substitution.

Each changes the mechanism and should be decided before any coupled run is scored (see [design choices](design-choices.md)).
