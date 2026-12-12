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

## Consequences to report alongside results

Two further features are consequences, not choices, but should be stated alongside any results:

- the **one-step lag** of consumption behind purchases ([Figure 4](results.md#the-one-step-lag-in-consumption));
- the **absence of a shared regional budget**, which lets total grain spending rise by several per cent at \(\xi > 0\) ([Figure 1](results.md#a-50-wheat-price-rise)).
