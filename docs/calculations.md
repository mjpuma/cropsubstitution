# Back-of-the-envelope calculations

All numbers on this page can be reproduced by hand or with `python substitution_toy.py`, which prints the same tables.

## The exponent is the cross-price elasticity

Take logarithms of the purchase demand (1) and write \(x = P^{1-\varepsilon_d}\):

\[
\ln D = \ln B + \ln A_d - \varepsilon_d \ln P - \ln\!\left[1 + A_d (x - 1)\right].
\]

The elasticity of purchases with respect to the budget share is

\[
\frac{\partial \ln D}{\partial \ln A_d} = \frac{1}{1 + A_d (x-1)},
\]

which equals one at the baseline price \(P = 1\). Since \(\partial \ln A_d / \partial \ln P^h = \eta_{gh}\) from equation (3), the cross-price elasticity of crop \(g\)'s purchases with respect to crop \(h\)'s price, holding \(g\)'s own price at baseline, is

\[
e_{gh} = \eta_{gh} = \xi\, \rho_{gh}\, \varepsilon^g_d .
\tag{7}
\]

Away from \(P = 1\) it is \(\eta_{gh}/[1 + A_d(x-1)]\), which differs from \(\eta_{gh}\) by a few per cent for price changes of the size considered here.

## Implied cross-price elasticities

Because \(\rho\) is symmetric but \(\varepsilon_d\) differs by crop, the elasticities are not symmetric: rice responds to wheat more than wheat responds to rice.

**Table 1.** Implied cross-price elasticities \(\eta_{gh} = \xi\rho_{gh}\varepsilon^g_d\).

| Demand for \(g\) | Price of \(h\) | \(\rho_{gh}\) | \(\alpha_g\) | \(\varepsilon^g_d\) | \(\xi = 0.3\) | \(\xi = 0.6\) |
|---|---|---|---|---|---|---|
| wheat | rice | 0.30 | 3.0 | 0.333 | 0.030 | 0.060 |
| wheat | maize | 0.40 | 3.0 | 0.333 | 0.040 | 0.080 |
| rice | wheat | 0.30 | 2.2 | 0.455 | 0.041 | 0.082 |
| rice | maize | 0.20 | 2.2 | 0.455 | 0.027 | 0.055 |
| maize | wheat | 0.40 | 1.5 | 0.667 | 0.080 | 0.160 |
| maize | rice | 0.20 | 1.5 | 0.667 | 0.040 | 0.080 |

At \(\xi = 0\) all entries are zero. Across both non-zero scales, the elasticities span **0.027 to 0.160**.

## The factor for a finite price rise

For a wheat price rise by a factor \(r\), the wheat channel gives \(M = r^{\eta}\), which is close to \(1 + \eta \ln r\). A 50% rise has \(\ln 1.5 = 0.405\) and a 100% rise has \(\ln 2 = 0.693\).

*Example: rice at \(\xi = 0.3\), 50% wheat rise.* Here \(\eta = 0.3 \times 0.3 / 2.2 = 0.0409\), so \(\ln M = 0.0409 \times 0.405 = 0.0166\) and \(M = 1.0167\): a 1.7% shift in rice demand at an unchanged rice price.

## Price response under fixed supply

Linearising (1) around \(P = 1\) gives the effective own-price elasticity of purchases:

\[
-\frac{\partial \ln D}{\partial \ln P}\Big|_{P=1} = \varepsilon_d + A_d (1 - \varepsilon_d).
\]

If supply responds to price with elasticity \(\varepsilon_s\), the market clears when \(\ln M - [\varepsilon_d + A_d(1-\varepsilon_d)]\,\Delta \ln P^g = \varepsilon_s\, \Delta \ln P^g\). The log price change of crop \(g\) in response to a wheat price ratio \(r\) is therefore

\[
\Delta \ln P^g \;\approx\; \frac{\eta_{gw} \ln r}{\varepsilon^g_d + A^g_d\left(1 - \varepsilon^g_d\right) + \varepsilon_s} .
\tag{8}
\]

The toy sets \(\varepsilon_s = 0\). Two implications follow.

- If budget shares were negligible (\(A_d \to 0\)) and supply fixed, the numerator and denominator would both be proportional to \(\varepsilon_d\), and the price response \(\xi\rho \ln r\) would not depend on \(\alpha\) at all. With \(A_d = 0.15\) it falls only moderately as \(\alpha\) rises, while the demand shift falls in proportion (Figure 3).
- Any positive supply or stock response, \(\varepsilon_s > 0\), shrinks the price response. A short-run supply elasticity equal to the demand elasticity would roughly halve it.

*Example: rice at \(\xi = 0.3\), 50% wheat rise.* The denominator is \(0.455 + 0.15 \times 0.545 = 0.536\), so \(\Delta \ln P = 0.0166/0.536 = 0.031\), a 3.1% rise. The exact solution is 3.13%.

*Example: maize at \(\xi = 0.6\), 100% wheat rise.* Here \(\eta = 0.6 \times 0.4/1.5 = 0.16\) and \(M = 2^{0.16} = 1.117\), an 11.7% shift in maize demand. Clearing it against fixed supply needs \(\Delta \ln P \approx 0.111/(0.667 + 0.15 \times 0.333) = 0.111/0.717 = 0.154\). The exact solution is a 16.6% rise (0.153 in logarithms).

## Consumption after the price rise

Consumption (2) has the same form with the low elasticity \(\varepsilon_c = 0.1\). The consumption change is approximately \(\ln M - [\varepsilon_c + A_c(1-\varepsilon_c)]\,\Delta\ln P\). For maize at \(\xi = 0.6\) and a 100% wheat rise this is \(0.111 - 0.235 \times 0.153 = 0.075\), about 7.5%. The exact value is 7.4%.

**Table 2.** Response of rice and maize to a wheat price rise (wheat channel only; fixed supply; \(A^* = 0.15\); \(\varepsilon_c = 0.1\)). At \(\xi = 0\) all changes are zero.

| Wheat rise | Crop | \(\xi\) | \(\eta\) | \(M\) | Demand shift at own price | Own price, fixed supply | Consumption |
|---|---|---|---|---|---|---|---|
| +50% | rice | 0.3 | 0.041 | 1.017 | 1.7% | 3.1% | 0.9% |
| +50% | rice | 0.6 | 0.082 | 1.034 | 3.4% | 6.3% | 1.8% |
| +50% | maize | 0.3 | 0.080 | 1.033 | 3.3% | 4.6% | 2.2% |
| +50% | maize | 0.6 | 0.160 | 1.067 | 6.7% | 9.4% | 4.3% |
| +100% | rice | 0.3 | 0.041 | 1.029 | 2.9% | 5.4% | 1.6% |
| +100% | rice | 0.6 | 0.082 | 1.058 | 5.8% | 11.0% | 3.1% |
| +100% | maize | 0.3 | 0.080 | 1.057 | 5.7% | 8.0% | 3.7% |
| +100% | maize | 0.6 | 0.160 | 1.117 | 11.7% | 16.6% | 7.4% |

## The reference spike in one line

With \(\xi = 0.3\), \(\rho = 0.4\) and \(\alpha = 3\): \(\eta = 0.04\) and \(0.21^{0.04} = e^{0.04 \times (-1.56)} = 0.939\), a 6% cut in the purchase share. The same exponent applied to a 50% rise gives \(1.5^{0.04} = 1.016\). The spike moves the factor about four times as far as a 50% rise, in the opposite direction.

## How large is "large"?

To put the toy's 0.03–0.16 in context: a cross-price elasticity of 0.1 means that a doubling of the partner crop's price (\(\ln 2 = 0.69\)) raises demand for the responding crop by about 7% at an unchanged own price. The [evidence page](evidence.md) compares this with published estimates.
