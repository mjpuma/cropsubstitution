# Economic rationale

## Why a cross-crop term

Wheat, rice and maize prices rose together in 2007/08 and again in 2010/11. Part of that co-movement had common causes: energy prices, biofuel demand for maize, exchange rates and export restrictions. But economists have long argued that the grains are also linked on the demand side. When one becomes expensive, households switch toward cheaper staples, livestock producers reformulate rations, and governments reallocate public stocks. A market model that simulates each crop separately leaves all of these links out. The standard way to quantify demand-side linkage is the **cross-price elasticity of demand**, and the proposed term is a simple way to give a crop-by-crop model a set of such elasticities.

## Cross-price elasticities: concepts that matter for interpretation

The cross-price elasticity of demand for good \(g\) with respect to the price of good \(h\) is

\[
e_{gh} = \frac{\partial \ln q_g}{\partial \ln p_h}.
\]

A positive value means the goods are substitutes; a negative value means they are complements. Two versions must be kept apart, because they can have opposite signs.

- **Marshallian (uncompensated, gross)** elasticities hold money income fixed.
- **Hicksian (compensated, net)** elasticities hold utility fixed. They remove the loss of real income caused by the price rise.

The Slutsky equation links the two:

\[
e^{M}_{gh} \;=\; e^{H}_{gh} \;-\; w_h\, \varepsilon^{Y}_{g},
\tag{5}
\]

where \(w_h\) is the budget share of good \(h\) and \(\varepsilon^Y_g\) is the income elasticity of demand for \(g\). For staple grains the income term can be large. In a poor household where rice takes a quarter of the budget, a rice price rise cuts real income enough to lower demand for wheat, even if wheat is a substitute in the compensated sense. This is why, as the [evidence page](evidence.md) shows, Marshallian cross-price elasticities between staples are often negative while Hicksian ones are mostly positive.

Compensated elasticities also satisfy **Slutsky symmetry**:

\[
w_g\, e^{H}_{gh} \;=\; w_h\, e^{H}_{hg}.
\tag{6}
\]

Equation (6) implies that cross-price elasticities are generally **asymmetric**. The good with the smaller budget share responds more to the price of the good with the larger share than the reverse. Empirically, this is the dominant pattern among cereals: the minor staple responds strongly to the main staple's price.

## What the toy's \(\eta\) corresponds to

In the proposed mechanism, each crop's purchaser has its own budget, and that budget does not fall when a partner crop becomes more expensive. There is therefore no income effect from the partner's price. In that respect \(\eta_{gh}\) behaves like a compensated (Hicksian) cross-price elasticity, and the compensated estimates in the literature are the more natural comparison. It is not a full compensated demand system either: total grain spending is not held fixed, and nothing offsets the extra spending on rice and maize against other goods. The [results page](results.md) shows combined rice and maize spending rising by up to 4.1% at \(\xi = 0.3\).

## Asymmetry in the toy versus in demand theory

Since \(\rho_{gh} = \rho_{hg}\), the toy's elasticities have the ratio

\[
\frac{\eta_{gh}}{\eta_{hg}} = \frac{\varepsilon^g_d}{\varepsilon^h_d} = \frac{\alpha_h}{\alpha_g},
\]

whereas Slutsky symmetry (6) requires \(e^H_{gh}/e^H_{hg} = w_h/w_g\). In the toy, maize responds to wheat (\(\eta = 0.08\) at \(\xi = 0.3\)) twice as strongly as wheat responds to maize (\(0.04\)), because \(\alpha_{\text{wheat}}/\alpha_{\text{maize}} = 3/1.5 = 2\). That is consistent with symmetry only where wheat's budget share is about twice maize's. This holds in many wheat-consuming regions of South Asia, the Middle East and North Africa, but not in maize-staple regions. In rural Mexico, for example, the compensated elasticity of wheat demand with respect to the maize price is 0.31 and the reverse is 0.05 ([Attanasio et al., 2013](https://doi.org/10.1016/j.jdeveco.2013.03.009)): the opposite direction to the toy. The source of the asymmetry, each crop's own-price elasticity rather than budget shares, is one of the [open design choices](design-choices.md).

## Why scale the budget share

In equation (1) the budget share \(A_d\) is the distribution parameter of a CES aggregate. Multiplying it by a factor is a **preference (demand) shifter**: at the crop's own baseline price, purchases rise in proportion to the factor (see [calculations](calculations.md)). Making that shifter a constant-elasticity function of partner prices gives the familiar double-log form for cross-price effects. The same form is used for food demand in IFPRI's IMPACT model, where demand is a product of own- and cross-price power terms with an elasticity matrix ([Robinson et al., 2015](https://doi.org/10.2139/ssrn.2741234)). The toy's \(\eta_{gh}\) plays the role of IMPACT's off-diagonal elasticity entries. What the toy adds is a structure for those entries: one scale \(\xi\), a fixed symmetric closeness \(\rho\), and the responding crop's own elasticity.

## Why measure against an undisturbed run

The factor compares each partner price with its value in an undisturbed run, not with a fixed number. In an agent-based model, price indices carry seasonality, slow drift and region-specific levels. Using the model's own counterfactual as the reference isolates the deviation caused by a shock, and it makes \(M = 1\) exactly whenever nothing is disturbed. This is a useful property for testing. The cost is that every irregularity of the reference run is imported into the coupled run (see [the reference spike](results.md#a-spike-in-the-reference-price)).

## Why include the crop's own demand elasticity

Multiplying by \(\varepsilon^g_d\) encodes the intuition that a crop whose demand barely responds to its own price is also hard to substitute away from or into. It also ties the cross response to a parameter the model already has, so no new crop-specific parameter is needed. The intuition is not a result of demand theory, and the evidence does not single it out (see [design choices](design-choices.md)).

## Food, feed and other uses

A regional purchaser in a market model buys for every use: food, livestock feed, processing, biofuel and public stocks. The use mix differs sharply by crop. In FAOSTAT food balance sheets for 2020, feed accounts for about 59% of world maize use, 22% of wheat use and under 5% of rice use (see [evidence](evidence.md#food-feed-and-other-uses)). Feed substitution between wheat and maize is technically easy, since both are energy grains in compound rations, and the measured feed responses are among the largest cross-crop responses in the literature. Rice hardly enters feed rations. The toy's ranking, with \(\rho\) largest for wheat–maize (0.40) and smallest for rice–maize (0.20), is consistent with this. The household food-demand studies that make up most of the evidence describe only part of what a regional purchaser does.

## Channels the term does not represent

- **Supply-side substitution.** Farmers reallocate land between crops when relative prices change. Most global computable general equilibrium (CGE) models link crops mainly through land-allocation functions rather than through demand.
- **Policy substitution.** In 2007/08 the link from wheat to rice ran largely through government decisions, not household switching. Short of wheat, India held back rice for public distribution and restricted rice exports, which helped set off the world rice price spike ([Mitchell, 2008](https://doi.org/10.1596/1813-9450-4682); [Timmer, 2010](https://doi.org/10.1016/j.foodpol.2009.09.002)). A demand term alone will not reproduce that channel.
