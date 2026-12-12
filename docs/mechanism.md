# The mechanism

This page sets out the demand functions that the substitution term modifies, the term itself, and the timing with which it enters. A table of every symbol is at the end.

## Demand in a crop-by-crop market model

In Agrimate ([Kuhla, Kubiczek and Otto, 2025](https://doi.org/10.1016/j.ecolecon.2025.108546)) each region \(s\) has a **purchaser**, which buys grain from suppliers and holds the region's strategic stocks, and a **consumer**, which draws on those stocks. Time advances in steps \(t\) of half a month (24 steps per year). For crop \(g\), the purchaser faces a price index \(P^g_s(t)\): a weighted average of the prices offered by all suppliers to that region, normalised so that it is close to one in normal conditions.

Purchases follow a budget-share demand function. With the price of all other goods normalised to one,

\[
D^g_s(t) \;=\; \frac{B^g_s\, A^g_{d,s}(t)\, P^g_s(t)^{-\varepsilon^g_d}}{1 + A^g_{d,s}(t)\left[P^g_s(t)^{\,1-\varepsilon^g_d} - 1\right]} ,
\tag{1}
\]

where \(D\) is the quantity purchased, \(B\) the purchaser's budget, \(A_d\) the share of that budget allocated to the crop, and \(\varepsilon_d\) the price elasticity of demand. In the published Agrimate code, \(\varepsilon_d = 1/\alpha\), where \(\alpha\) is the inverse demand elasticity that suppliers assume when they plan sales (default \(\alpha = 3\)).

Equation (1) is the Marshallian demand implied by a constant-elasticity-of-substitution (CES) aggregate of the grain and a composite "other good", with elasticity of substitution \(\varepsilon_d\) and distribution parameter \(A_d\). At \(P = 1\) it reduces to \(D = B A_d\): purchases are proportional to the budget share. This is why scaling the share is a natural lever for a demand shift. The purchase share has two parts, a seasonal baseline \(A^{*g}_{d,s}(t)\) and a correction that restocks toward a target, and the total is limited to the interval \([0,1]\).

Consumption follows the same functional form, with the household budget \(H\), a separate baseline consumption share \(A^{*g}_{c,s}\), the consumer price \(p_c\) and a consumption elasticity \(\varepsilon_c\) (default 0.1), capped by what is available:

\[
C^g_s(t) \;=\; \min\!\left\{ \frac{H^g_s\, A^g_{c,s}(t)\, p^g_{c,s}(t)^{-\varepsilon_c}}{1 + A^g_{c,s}(t)\left[p^g_{c,s}(t)^{\,1-\varepsilon_c} - 1\right]},\ \text{available stocks} \right\}.
\tag{2}
\]

The purchase and consumption shares are separate parameters, so raising one does not by itself change the other.

## The substitution factor

The proposal introduces, for crop \(g\) in region \(s\), a substitution factor

\[
M^g_s(t) \;=\; \prod_{h \neq g} \left( \frac{P^h_s(t)}{\bar P^h_s(t)} \right)^{\eta_{gh}},
\qquad
\eta_{gh} \;=\; \xi\, \rho_{gh}\, \varepsilon^g_d .
\tag{3}
\]

- \(h\) runs over the other two crops.
- \(\bar P^h_s(t)\) is the **reference price index**: the same purchaser's index for crop \(h\) at the same step in an undisturbed run of the same period, meaning a run with the shock or the coupling switched off.
- \(\xi\) is a single **substitution scale**, reported at 0, 0.3 and 0.6.
- \(\rho_{gh}\) is the **pairwise substitutability** of crop \(h\) for crop \(g\): 0.30 for wheat and rice, 0.40 for wheat and maize, and 0.20 for rice and maize, with \(\rho_{gh} = \rho_{hg}\).
- \(\varepsilon^g_d\) is crop \(g\)'s own price elasticity of demand.
- \(\eta_{gh}\) is therefore the exponent that converts a proportional change in crop \(h\)'s price into a proportional change in crop \(g\)'s budget share. As shown on the [calculations page](calculations.md), it equals the cross-price elasticity of crop \(g\)'s purchases with respect to crop \(h\)'s price, at \(g\)'s baseline price.

## Timing

The factor enters both shares, but at different steps:

\[
A^g_{d,s}(t) = \min\{\max[A^{*g}_{d,s}(t)\, M^g_s(t) + \text{restocking},\,0],\,1\},
\qquad
A^g_{c,s}(t) = A^{*g}_{c,s}\, M^g_s(t-1).
\tag{4}
\]

The factor multiplies only the baseline share; the restocking correction is left as it is in the single-crop model (the toy has no restocking term). Consumption uses the previous step's factor because, in the model's sequence of operations within a step, consumption is settled before the purchasers compute the current step's price indices. Scaling both shares by the same factor keeps purchases in line with the higher consumption, so stocks stay near their target instead of absorbing the shift.

## Two properties that follow directly

1. **Exact off switch.** At \(\xi = 0\) every exponent is zero and \(M = 1\) exactly, so each crop reproduces its single-crop behaviour.
2. **Exact identity in the reference run.** Because the reference is the undisturbed run itself, \(P^h = \bar P^h\) there and \(M = 1\) at any \(\xi\).

## What the term is not

The term is not derived from a utility function. Each crop keeps its own budget, so higher spending on rice is not offset elsewhere, and the cross responses need not satisfy Slutsky symmetry. The [economic rationale page](rationale.md) discusses what this means and how the term relates to standard demand systems.

## Symbols

| Symbol | Meaning |
|---|---|
| \(s,\ t\) | region; time step (24 per year) |
| \(g,\ h\) | the crop whose demand is adjusted; a partner crop |
| \(P^g_s(t)\) | purchaser's price index for crop \(g\) (supplier-weighted, near 1 in normal times) |
| \(\bar P^g_s(t)\) | the same index in the undisturbed reference run |
| \(r\) | a price ratio \(P/\bar P\) |
| \(M^g_s(t)\) | substitution factor applied to crop \(g\)'s budget shares |
| \(\xi\) | substitution scale (0, 0.3, 0.6) |
| \(\rho_{gh}\) | pairwise substitutability (wheat–rice 0.30, wheat–maize 0.40, rice–maize 0.20) |
| \(\alpha\) | inverse demand elasticity assumed by suppliers (default 3) |
| \(\varepsilon_d = 1/\alpha\) | price elasticity of purchaser demand |
| \(\eta_{gh} = \xi\rho_{gh}\varepsilon^g_d\) | exponent; cross-price elasticity of \(g\) with respect to \(h\) at baseline prices |
| \(\varepsilon_c\) | price elasticity of consumption (default 0.1) |
| \(\varepsilon_s\) | short-run supply elasticity (zero in the toy) |
| \(A_d,\ A^*_d\) | purchase budget share; its seasonal baseline |
| \(A_c,\ A^*_c\) | consumption budget share; its baseline |
| \(B,\ H\) | purchaser and household budgets |
| \(D,\ C\) | purchases and consumption |
| \(p_c\) | consumer price |
