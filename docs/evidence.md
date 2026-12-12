# Empirical evidence on substitution among wheat, rice and maize

How strongly do wheat, rice and maize substitute for one another? This page collects the economics evidence that bears on that question. It covers household and national food demand systems, meta-analyses, feed-demand studies, global market models, elasticity databases and market evidence from the 2007/08 price spike. It then compares that evidence with the cross-price elasticities implied by the toy model, about 0.03 to 0.16.

!!! abstract "Summary"
    - **The evidence is thin, scattered and inconsistent in sign.** We found 29 studies with numerical pairwise cross-price elasticities among wheat, rice and maize (131 estimates; [CSV](https://github.com/mjpuma/cropsubstitution/blob/main/evidence/cereal_cross_price_elasticities.csv)). For 25 of them we read the values in the primary source or a working-paper version. Almost all describe household food demand in a single country, often decades ago.
    - **For rice and wheat, the sign is close to a coin toss.** Only 50–60% of estimates are positive, and the medians are about +0.01 to +0.02. Compensated (Hicksian) estimates involving maize are more consistently positive, with medians of +0.05 to +0.22.
    - **Direction matters more than the pair.** The minor staple responds far more to the dominant staple's price than the reverse, as Slutsky symmetry predicts.
    - **No synthesis exists.** No global meta-analysis pools cereal-pair cross-price elasticities. Standard elasticity databases aggregate cereals. The two global models with explicit cereal cross-price matrices (IMPACT and AGLINK-COSIMO) do not publish the values, and the standard GTAP model sets intermediate-input (including feed) substitution to zero by default.
    - **Feed links wheat and maize far more than food does.** Feed-demand evidence (mostly from the US) shows wheat feeding responding strongly to the maize price. Rice is essentially absent from feed.
    - **In 2007/08 the wheat-to-rice link ran through government policy, not household switching.**
    - **The toy's 0.03–0.16 is plausible but cannot be confirmed.** It lies near the middle of the compensated estimates: above the medians for rice–wheat, below them for pairs involving maize. It cannot represent complementarity, and its asymmetry follows own-price elasticities rather than budget shares.

!!! warning "A research gap, stated plainly"
    The parameters that determine how a price shock in one grain spreads to the others are among the least well identified in the food-security modelling toolkit. There is no agreed estimate, not even of sign, for rice–wheat substitution. No estimates exist for the aggregate regional demand (food, feed, processing and stocks together) that market models simulate. And the models used for policy analysis either do not publish their cross-crop parameters or set them to zero. We regard this gap as a research finding in its own right, not a detail to be hidden. It argues for treating the substitution scale \(\xi\) as a declared sensitivity range, and for new work estimating cross-crop demand responses at the market level.

## How to read the tables

- **Direction.** "rice | wheat" means the elasticity of demand for rice with respect to the price of wheat. The two directions of a pair are different numbers.
- **Concept.** **M** is Marshallian (uncompensated, gross); **H** is Hicksian (compensated, net). For staples with large budget shares, M can be negative while H is positive (see [economic rationale](rationale.md#cross-price-elasticities-concepts-that-matter-for-interpretation)). The toy's \(\eta\) is closest in spirit to a compensated elasticity.
- **Sign.** "+" means substitutes; "−" means complements.
- **Verification.** We cite only sources whose existence we confirmed through a resolving DOI or an official URL with matching title, authors and year. For each value:
    - **P**: we read the value in the primary source (table or page given in the [CSV](https://github.com/mjpuma/cropsubstitution/blob/main/evidence/cereal_cross_price_elasticities.csv));
    - **WP**: we read it in a working-paper or conference version, so the published version may differ;
    - **S**: we saw it only in a secondary source, which is named;
    - **U**: the source exists but we could not re-verify the value.
- "n.s." means not statistically significant, as reported by the authors.

## A. Food demand systems: Asia

| Study | Country / region | Crop pair | Method | Data, period | Elasticity value or range | Type | Sign | Source | Verif. |
|---|---|---|---|---|---|---|---|---|---|
| Deaton & Grimard (1992) | Pakistan, rural and urban | wheat, rice | Unit-value (spatial prices), symmetry-constrained | HIES household survey, 1984–85 | Rural: wheat\|rice 0.07; rice\|wheat 0.30. Urban: wheat\|rice 0.22; rice\|wheat 0.97 (1.44 unconstrained) | M | + | [World Bank LSMS WP 85](https://documents.worldbank.org/curated/en/174701468774945732/Demand-analysis-and-tax-reform-in-Pakistan) | P |
| Deaton (1997) | Pakistan, rural | wheat, rice | Unit-value, re-estimated | HIES 1984–85 | Constrained: wheat\|rice 0.11; rice\|wheat 0.49. Unconstrained rice\|wheat −0.06 (very imprecise) | M | + | [doi:10.1596/0-8018-5254-4](https://doi.org/10.1596/0-8018-5254-4) | P |
| Deaton (1997), reporting Deaton, Parikh & Subramanian (1994) | India, rural Maharashtra | rice, wheat, jowar (sorghum), other coarse cereals | Unit-value, symmetry-constrained | NSS 38th round, 1983 | rice\|wheat 0.28; wheat\|rice 0.63; rice\|jowar 0.37; jowar\|rice 0.27; rice\|other coarse −0.46; other coarse\|rice −1.15 | M | Mostly + | [doi:10.1596/0-8018-5254-4](https://doi.org/10.1596/0-8018-5254-4) | P |
| Akram (2020) | Pakistan | wheat, rice | QUAIDS, 18 food groups | HIICS 2015–16, 24,153 households | wheat\|rice 0.023; rice\|wheat 0.096 (table orientation not labelled) | M | + | [doi:10.4067/s0718-52862020000100127](https://doi.org/10.4067/s0718-52862020000100127) | P |
| Hameed, Padda & Salam (2021) | Pakistan | wheat, rice | Almost Ideal Demand System (AIDS) | Household survey | rice\|wheat 0.095 (M), 0.138 (H); wheat\|rice 0.051 (M), 0.062 (H) | M, H | + | [doi:10.17582/journal.sja/2021/37.1.92.103](https://doi.org/10.17582/journal.sja/2021/37.1.92.103) | U |
| Shahzad & Sarwar (2018) | Pakistan, rural Sindh | rice, wheat | Linear expenditure system (LES) | HIES 2010–11 | rice\|wheat ≈ 0.028 | M | + | [PJAE 28(1)](https://www.aerc.edu.pk/wp-content/uploads/2018/04/Paper-673-KHURRAM-IX-1.pdf) | P |
| Haq, Nazli & Meilke (2008) | Pakistan | wheat, rice | QUAIDS | PSLM/HIES | "Limited substitution between wheat and rice" (no value seen) | — | weak + | [doi:10.1111/j.1574-0862.2008.00353.x](https://doi.org/10.1111/j.1574-0862.2008.00353.x) | S (Nazli et al. 2012) |
| Talukder (1990) | Bangladesh | wheat, rice | Double-log single equations | Household Expenditure Survey 1981–82 | wheat\|rice 3.22 (rural 3.58, urban 1.48); rice\|wheat 0.01 (n.s.) | M | + | [doi:10.22004/ag.econ.207871](https://doi.org/10.22004/ag.econ.207871) | P |
| Dorosh & Haggblade (1997) | Bangladesh, urban | wheat, rice | Not stated in secondary source | — | wheat\|rice 3.67 (poor), 1.19 (non-poor) | — | + | [doi:10.1016/S0305-750X(97)00093-4](https://doi.org/10.1016/S0305-750X(97)00093-4) | S ([WFP guide](https://docs.wfp.org/stellent/groups/public/documents/manual_guide_proced/wfp187903.pdf)) |
| Islam, Hossain & Jaim (2007) | Bangladesh | coarse, fine and aromatic rice; wheat | LA/AIDS, three-stage budgeting | Survey of 300 households, 2000 | coarse rice\|wheat −1.35 (M); wheat\|coarse rice 0.01 (M), 0.11 (H); fine rice\|wheat −0.59 (M), −0.26 (H). Wheat own-price elasticity is positive, so the system is not theory-consistent | M, H | Mostly − | [doi:10.22004/ag.econ.200310](https://doi.org/10.22004/ag.econ.200310) | P |
| Rahman, Shanoyan & Hovhannisyan (2021; journal 2023) | Bangladesh | rice, wheat | EASI demand system | HIES 2000, 2005, 2010, 2016 | M: about 0 (−0.0003, −0.007). H: rice\|wheat 0.010; wheat\|rice 0.389 (orientation not labelled) | M, H | M ≈ 0; H + | [doi:10.22004/ag.econ.314076](https://doi.org/10.22004/ag.econ.314076); [journal](https://doi.org/10.1111/1477-9552.12544) | WP |
| Prasad, Pullabhotla & Ganesh-Kumar (2011) | Nepal | rice, wheat, maize | LA/AIDS, 14 food groups | NLSS II 2003/04, 3,912 households | rice\|wheat 0.04; wheat\|rice 0.31; wheat\|maize −0.48; maize\|wheat −0.43; rice\|maize −0.02; maize\|rice −0.02 | M | Mixed | [IFPRI DP 01120](https://hdl.handle.net/10568/154949) | P |
| Rathnayake, Priyadharshanie & Weerahewa (2004) | Sri Lanka, national | rice, wheat | AIDS with structural break | Food balance sheets and prices, 1970–2000 | Before 1977: −0.16 and −0.76 (significant). After: −0.11 and −0.31 (n.s.) | not stated | − | [Trop. Agric. Res. 16](https://www.pgia.ac.lk/files/Annual_congress/journel/v16/StructuralChange.pdf) | P |
| Fan, Cramer & Wailes (1994) | China, rural | rice, wheat, coarse grain | Dynamic AIDS, provincial panel | Rural Household Survey 1982–90 | rice\|wheat 0.135; wheat\|rice 0.155; rice\|coarse 0.545; coarse\|rice 0.334; wheat\|coarse 0.443; coarse\|wheat 0.221 | M | + | [doi:10.1111/j.1574-0862.1994.tb00319.x](https://doi.org/10.1111/j.1574-0862.1994.tb00319.x) | P |
| Han, Cramer & Wahl (1997) | China, rural | wheat, rice, coarse grain | LES then LA/AIDS | Rural Household Survey 1993 | wheat\|rice −0.06; rice\|wheat 0.02; rice\|coarse 0.20; coarse\|rice 0.37 | M (conditional) | Mixed | [doi:10.22004/ag.econ.35797](https://doi.org/10.22004/ag.econ.35797) | WP |
| Zhuang & Abbott (2007) | China, national | wheat, rice, maize | LA/AIDS in a supply-utilisation model | Annual series 1978–2001 | All six between −0.010 and −0.185 (e.g. wheat\|rice −0.185; rice\|wheat −0.144; maize\|wheat −0.147) | M | − | [doi:10.1016/j.chieco.2006.02.006](https://doi.org/10.1016/j.chieco.2006.02.006) | WP |
| Huang & David (1993) | 9 Asian countries | rice, wheat, coarse grains | Two-stage LA/AIDS | National series 1960–88 | No cross-price elasticities printed. The rice–wheat AIDS price coefficient is negative in all nine countries | (coefficients) | − | [doi:10.1111/j.1574-0862.1993.tb00236.x](https://doi.org/10.1111/j.1574-0862.1993.tb00236.x) | P |
| Chern, Ishibashi, Taniguchi & Tokoyama (2002) | Japan | rice, bread, noodles | AIDS with selectivity correction | FIES 1997, 95,223 observations | rice\|bread −0.050 (M), 0.009 (H); bread\|rice −0.106 (M), −0.066 (H) | M, H | ≈ 0 / − | [doi:10.22004/ag.econ.289108](https://doi.org/10.22004/ag.econ.289108) | P |
| Sombilla, Lantican & Quilloy (2011) | Philippines | rice, maize | LA/AIDS, 15 commodities | Household data 2008–09 | rice\|maize 0.395 (M), 0.544 (H); maize\|rice 0.003 (M), 0.006 (H) | M, H | + | [doi:10.22004/ag.econ.290407](https://doi.org/10.22004/ag.econ.290407) | P |
| Timmer & Alderman (1979) | Indonesia | rice, cassava (staple pair, not cereal–cereal) | Engel equations with cross-price term, by income class | SUSENAS 1976 | cassava\|rice 0.69 to 1.00 (highest for the poorest class); rice\|cassava n.s. | M | + | [doi:10.2307/3180361](https://doi.org/10.2307/3180361) | WP |

## B. Food demand systems: Africa, Middle East, Latin America and the Caribbean

| Study | Country / region | Crop pair | Method | Data, period | Elasticity value or range | Type | Sign | Source | Verif. |
|---|---|---|---|---|---|---|---|---|---|
| Nzuma & Sarker (2010) | Kenya, national | maize, wheat, rice, sorghum | AIDS in error-correction form | Annual series 1963–2005 | Short run: maize\|wheat −0.43; maize\|rice −0.23; wheat\|maize −0.29; wheat\|rice −0.05; rice\|maize −0.08; rice\|wheat −0.10; maize\|sorghum +0.10; sorghum\|wheat +0.16. The Hicksian table is internally inconsistent | M (H) | − (sorghum +) | [doi:10.1111/j.1574-0862.2009.00424.x](https://doi.org/10.1111/j.1574-0862.2009.00424.x) | WP |
| Onyango, Gitau, Kiprop & Musyoka (2025) | Kenya | rice, maize, wheat | Zero-adjusted QUAIDS | KIHBS 2015/16, 24,778 households | M: rice\|wheat −0.61; wheat\|rice −0.20; maize pairs 0.00 to 0.03. H: rice\|wheat −0.59; wheat\|rice −0.14; maize pairs 0.05 to 0.12. Text and table signs disagree | M, H | rice–wheat −; maize + | [doi:10.5897/JDAE2022.1371](https://doi.org/10.5897/JDAE2022.1371) | P (low reliability) |
| Tafere, Taffesse, Tamru, Tefera & Paulos (2010) | Ethiopia | teff, wheat, barley, maize, sorghum | Censored QUAIDS | HICES 2004/05, 21,595 households | wheat\|maize 0.04; maize\|wheat 0.05; teff\|wheat 0.10; teff\|maize 0.05; maize\|sorghum −0.05. All cross effects within ±0.10 | H | Mostly + | [IFPRI ESSP WP 11](https://essp.ifpri.info/2010/04/30/food-demand-elasticities-in-ethiopia-estimates-using-household-income-consumption-expenditure-hice-survey-data/) | P |
| Ecker & Qaim (2011) | Malawi | maize, rice, other cereals | Multi-stage budgeting, AIDS-type | IHS-2 2004/05, 11,280 households | maize\|rice 0.15; rice\|maize 0.98; other cereals\|maize 0.53 | M | + | [doi:10.1016/j.worlddev.2010.08.002](https://doi.org/10.1016/j.worlddev.2010.08.002) | WP |
| Weliwita, Nyange & Tsujii (2003) | Tanzania | maize, rice, other cereals | Censored LA/AIDS | Household Budget Survey 1991/92 | M: maize\|rice 0.006; rice\|maize 0.019 (n.s.). H: maize\|rice 0.10; rice\|maize 0.20 | M, H | M ≈ 0; H + | [doi:10.4038/sjae.v5i0.3474](https://doi.org/10.4038/sjae.v5i0.3474) | P |
| Me-Nsope & Staatz (2016) | Mali, urban and rural, by income tercile | rice, millet, maize, sorghum | QUAIDS | ELIM 2006 | maize\|rice 0.57 to 1.30 (urban), 0.33 to 0.45 (rural); rice\|maize −0.10 to 0.12; sorghum\|rice 0.17 to 0.50; millet\|rice 0.19 to 0.67 | H | + | [doi:10.22004/ag.econ.246397](https://doi.org/10.22004/ag.econ.246397) | P |
| Traoré & Fields (2017) | Burkina Faso | maize, millet, sorghum, rice | AIDS with demographics | EICVM 2009–10 | M: maize\|rice −0.01; rice\|maize −0.07; millet\|maize 1.63; rice\|millet −0.57. Hicksian values inconsistent with Slutsky | M, H | Mixed; rice − | [doi:10.22004/ag.econ.266473](https://doi.org/10.22004/ag.econ.266473) | P |
| Savadogo & Brandt (1988) | Burkina Faso, Ouagadougou | domestic coarse grains vs imported wheat and rice | AIDS | Urban household survey | Cross-price coefficients negative but not significant; no elasticity reported | — | − (n.s.) | [doi:10.1111/j.1574-0862.1988.tb00064.x](https://doi.org/10.1111/j.1574-0862.1988.tb00064.x) | P |
| Onyeneke et al. (2020) | Nigeria | imported rice, local rice, maize, other cereals | QUAIDS, conditional on cereal spending | GHS-Panel 2012/13 | H: maize\|imported rice 0.35; maize\|local rice 0.11; imported rice\|maize 0.06. M: all cereal cross effects negative (e.g. maize\|imported rice −0.09) | M, H | H +; M − | [doi:10.18488/journal.1005/2020.10.1/1005.1.364.378](https://doi.org/10.18488/journal.1005/2020.10.1/1005.1.364.378) | P |
| Ewis, Fisher & Ghazal (1984) | Egypt | wheat, maize, rice | Translog cost function (cereal aggregate held constant) | Annual 1964–79 | wheat\|maize 0.18 to 0.20; maize\|wheat 0.28; wheat\|rice 0.10 to 0.11; rice\|wheat 0.33 to 0.35; maize–rice ≈ 0 (n.s.) | conditional (H-type) | + | [doi:10.21608/esju.1984.316602](https://doi.org/10.21608/esju.1984.316602) | WP |
| Ismail & Lotfi (2007) | Egypt | wheat, rice, maize | AIDS | Not stated | wheat\|rice 0.49; rice\|wheat 0.43; maize\|rice 0.49; rice\|maize 0.40; maize\|wheat 0.34; wheat\|maize −0.38 | not stated | Mostly + | primary not located | S ([Soliman et al. 2010](https://doi.org/10.22004/ag.econ.59510)) |
| Soliman & Mouselhi (1989); Soliman & Eid (1992) | Egypt | wheat, rice, maize | Elasticity matrix for subsidy analysis | Not stated | All six pairs +0.14 to +0.34 (e.g. rice\|wheat 0.34; wheat\|rice 0.27) | not stated | + | primary not located | S ([Soliman et al. 2010](https://doi.org/10.22004/ag.econ.59510)) |
| Attanasio, Di Maro, Lechene & Phillips (2013) | Mexico, rural | maize (incl. tortilla), rice, wheat | QUAIDS | Programme evaluation surveys 1998–2003, about 112,000 observations | H: wheat\|maize 0.31; maize\|wheat 0.05; rice\|maize 0.16; rice\|wheat −0.15; wheat\|rice −0.08. M: mostly negative (wheat\|maize −0.27; rice\|wheat −0.20) | M, H | maize pairs H +; rice–wheat − | [doi:10.1016/j.jdeveco.2013.03.009](https://doi.org/10.1016/j.jdeveco.2013.03.009) | P |
| Daméus, Tilley & Brorsen (2010) | Caribbean, aggregate imports | wheat, rice, maize by source | Source-differentiated AIDS (import demand) | Annual imports 1982–96 | Values from −8.3 to +4.4; implausible as consumer elasticities | M, H | Mixed | [doi:10.17533/udea.le.n55a4888](https://doi.org/10.17533/udea.le.n55a4888) | WP |

## C. Meta-analyses and systematic reviews

| Study | Coverage | What it reports for cereals | Cross-price among cereals? | Source | Verif. |
|---|---|---|---|---|---|
| Green et al. (2013), *BMJ* | 136 studies, 162 countries, 3,495 own-price elasticities | Own-price for cereals as one group: −0.61 (low-income countries), −0.55 (middle), −0.43 (high) | No; calls for future work on cross-price elasticities | [doi:10.1136/bmj.f3703](https://doi.org/10.1136/bmj.f3703) | P |
| Cornelsen et al. (2015), *Health Economics* | 78 studies, 38 countries, 4,162 cross-price elasticities between food groups | Cross effects of the cereal price on other food groups (for example dairy, fish) | **No, by design**: excludes "cross-price elasticities that, due to aggregation, were within one food group" | [doi:10.1002/hec.3107](https://doi.org/10.1002/hec.3107) | P |
| Femenia (2019), *German J. Agric. Econ.* | 3,334 own-price and income elasticities | Cereals own-price −0.52 on average (aggregate −0.33; individual products −0.72) | No | [doi:10.52825/gjae.v68i2.2127](https://doi.org/10.52825/gjae.v68i2.2127) | P |
| Andreyeva, Long & Brownell (2010), *Am. J. Public Health* | 160 US studies, 1938–2007 | Cereals mean absolute own-price elasticity 0.60 | No; found no studies of within-category substitution | [doi:10.2105/AJPH.2008.151415](https://doi.org/10.2105/AJPH.2008.151415) | P |
| Chen, Abler, Zhou, Yu & Thompson (2016), *AEPP* | China, 85 studies, 917 cross-price elasticities | Predicted wheat\|rice 1.33 (urban), 1.52 (rural); all grain cross elasticities positive | **Yes**, the only one found, but its abstract warns that reliable cross-price estimates are difficult to derive | [doi:10.1093/aepp/ppv006](https://doi.org/10.1093/aepp/ppv006) | WP (dissertation) |
| Clements & Si (2016), *Health Economics* | Re-analysis of Green et al. and Cornelsen et al. | Compensated own-price elasticities | Not from the abstract | [doi:10.1002/hec.3226](https://doi.org/10.1002/hec.3226) | abstract only |
| Colen et al. (2018), *Food Policy* | Africa, 66 studies | Income elasticities only | No | [doi:10.1016/j.foodpol.2018.04.002](https://doi.org/10.1016/j.foodpol.2018.04.002) | abstract only |

## D. Feed demand

| Study | Country / region | Crop pair | Method | Data, period | Elasticity value or range | Sign | Source | Verif. |
|---|---|---|---|---|---|---|---|---|
| Meilke (1974) | USA, formula-feed manufacturers | each grain vs the average price of other feed grains | Log-linear derived demand, state cross-section | 1969 | Cross-price: wheat 3.27; maize 1.47; sorghum 6.77; barley 3.88 (an upper bound for total feed use) | + | [doi:10.22004/ag.econ.147226](https://doi.org/10.22004/ag.econ.147226) | P |
| FAPRI / Meyers et al. (1993) | USA, FAPRI crops model | maize, sorghum, barley, wheat feed use | Model-simulated elasticities | 1985–89 base | wheat feed\|maize 0.34 (year 1) to 0.68 (years 2–10); maize feed\|wheat 0.003 to 0.004; sorghum feed\|maize 0.68; barley feed\|maize 0.28 to 0.84 | + | [CARD 93-TR 25](https://www.card.iastate.edu/publications/93-tr-25) | P |
| Johnson & Varghese (1993) | USA (North Dakota, Minnesota; national) | feed barley vs maize | Least-cost ration LP; regression | 1992–93 | barley\|maize 0.8 (short term), 1.8 (long term) nationally; 1.4 to 14.7 in the LP | + | [doi:10.22004/ag.econ.23127](https://doi.org/10.22004/ag.econ.23127) | P |
| Peeters & Surry (1993) | Belgium, compound feed | cereals (aggregate) vs cereal substitutes (cassava, corn gluten feed) | Generalised McFadden cost function | 1962–88 | cereals\|substitutes 0.40; substitutes\|cereals 0.45 | + | [doi:10.1111/j.1574-0862.1993.tb00261.x](https://doi.org/10.1111/j.1574-0862.1993.tb00261.x) | P |
| Richardson & Ray (1978) | USA, by livestock category | aggregate feed grains vs maize price | Feed-conversion regressions | 1961–74 | Aggregate own-price −0.14 (hogs) to −0.95 (cattle); not an inter-grain elasticity | − | [doi:10.22004/ag.econ.32407](https://doi.org/10.22004/ag.econ.32407) | P |
| Westcott & Hoffman (1999) | USA | wheat price vs maize price | Price-determination regression | 1975–96 | Wheat price elasticity w.r.t. summer maize price 0.22 (a price linkage, not a demand elasticity); wheat feed use 18–20% of disappearance in low-price years vs about 6% in high-price years | + | [doi:10.22004/ag.econ.33581](https://doi.org/10.22004/ag.econ.33581) | P |
| Zulauf (2016) | USA | share of wheat fed vs wheat/maize price ratio | Descriptive regression | 1974/75–2015/16 | Wheat feed share 0.7% to 19.9% (mean 9.1%), falling as wheat becomes dear relative to maize | + | [doi:10.22004/ag.econ.283329](https://doi.org/10.22004/ag.econ.283329) | P |
| Taheripour, Hertel & Tyner (2010) | Global CGE (GTAP-BIO) | feed nest: coarse grains vs other grains | Calibrated elasticity of substitution | 2001 database | Top feed-nest σ = 0.9, which governs wheat–maize feed substitution (calibrated, not estimated) | + | [doi:10.21642/GTAP.WP58](https://doi.org/10.21642/GTAP.WP58) | P |

We found **no** verified feed-demand cross-price elasticity involving rice, and none for individual grains in China, the post-1993 EU or Australia.

## E. Global and multi-market models

| Model | How cross-crop substitution enters | Parameter values among wheat, rice and maize | Documentation | Verif. |
|---|---|---|---|---|
| IFPRI IMPACT v3 | Food demand is a product of own- and cross-price power terms with an explicit elasticity matrix; feed and "other" demand and crop area also have cross-price terms | **Not published.** Based on the USDA elasticity database, adjusted by expert opinion | [Robinson et al. (2015), doi:10.2139/ssrn.2741234](https://doi.org/10.2139/ssrn.2741234) | structure P; values unavailable |
| GTAP standard model v7 | Household demand is CDE, so cross-price effects are implied by own-price and income parameters; intermediate inputs (including feed) are CES with a default elasticity of **0**; land is allocated by a CET function | No grain-pair values. Grains appear as paddy rice, wheat, other cereal grains and processed rice; wheat flour sits in "food products n.e.c." | [Corong et al. (2017), doi:10.21642/JGEA.020101AF](https://doi.org/10.21642/JGEA.020101AF) | P |
| GTAP-BIO; MAGNET | Feed nests added to GTAP | GTAP-BIO top feed nest σ = 0.9; MAGNET feed nests σ = 2.0 and 5.0 (all calibrated) | [Taheripour et al. (2010)](https://doi.org/10.21642/GTAP.WP58); [Woltjer & Kuiper (2014)](https://edepot.wur.nl/310764) | P |
| OECD-FAO AGLINK-COSIMO | Food demand log-linear in own and other food prices, with cross-price elasticities imposed for symmetry and homogeneity; feed demand has own- and cross-price elasticities across about 16 feed types; area allocation has symmetric cross-price elasticities | **Not published.** Sourced from the FAO World Food Model, the FAPRI elasticity database and USDA food elasticities | [OECD (2007)](https://one.oecd.org/document/AGR/CA/APM(2006)16/FINAL/en/pdf); [OECD/FAO (2022)](https://openknowledge.fao.org/server/api/core/bitstreams/568dd85a-c6dc-4a92-8728-c2b0e3233e29/content); [JRC (2015), doi:10.2791/675854](https://doi.org/10.2791/675854) | structure P; values unavailable |
| IIASA GLOBIOM | Food demand has own-price elasticities only: it "does not represent cross-price effect for its usual food products". Feed rations can substitute among grains within bounds | None | [Havlík et al. (2018)](https://iiasa.github.io/GLOBIOM_FABLE/GLOBIOM_Documentation_20180604.pdf) | P |
| CAPRI | Feed and processing demand from a normalised-quadratic function; human consumption from a generalised Leontief system | Parameters "derived from elasticities borrowed from other studies"; no table | [CAPRI documentation (2022)](https://www.capri-model.org/assets/media/docs/caprijan2022.pdf) | structure P |
| MIRAGE | One CES across all intermediate goods; land by multi-level CET; final demand calibrated to USDA own-price elasticities | No grain-pair parameters | [Al-Riffai, Dimaranan & Laborde (2010)](https://cgspace.cgiar.org/items/ff095a0e-682e-4e6a-8243-e41b41f7a2b0) | P |
| AgMIP comparison of ten global models | Among the ten models, only IMPACT has an explicit cross-price food-demand matrix; GCAM and GLOBIOM have none; CDE models use GTAP parameters | — | [Valin et al. (2014), doi:10.1111/agec.12089](https://doi.org/10.1111/agec.12089) | P |

## F. Elasticity databases

| Database | Coverage | Cereals disaggregated? Cross-price? | Source | Verif. |
|---|---|---|---|---|
| USDA ERS, Commodity and Food Elasticities | 14,173 literature estimates, 116 countries; no longer updated | Partly. By our count, 106 grain-to-grain cross-price entries from 11 studies, all for China, the USA or Indonesia, with mixed signs; no feed entries. The stated source of IMPACT's demand elasticities | [ers.usda.gov](https://www.ers.usda.gov/data-products/commodity-and-food-elasticities) | P (counts) |
| USDA ERS, International Food Consumption Patterns (Seale, Regmi & Bernstein 2003; Muhammad et al. 2011) | 114 and 144 countries | No: "bread and cereals" is one category; own-price only | [doi:10.22004/ag.econ.33580](https://doi.org/10.22004/ag.econ.33580); [ers.usda.gov](https://www.ers.usda.gov/data-products/international-food-consumption-patterns) | P |
| FAPRI elasticities (Meyers et al. 1993) | US crops model | Yes for feed (maize, sorghum, barley, oats, wheat); see table D | [CARD 93-TR 25](https://www.card.iastate.edu/publications/93-tr-25) | P |
| GTAP behavioural parameters | Global, by region and sector | Sector level only; cross-price effects implied by CDE; default intermediate-input substitution zero | [Corong et al. (2017)](https://doi.org/10.21642/JGEA.020101AF) | P |
| FAO World Food Model elasticities; IMPACT and AGLINK-COSIMO parameter files | Named as model sources | No public dataset located | — | not verified |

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

The figure plots every tabulated estimate for the six directed wheat–rice–maize pairs. The yellow bars show the toy's implied elasticities at \(\xi = 0.3\) to 0.6.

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

## Sources we could not verify

These candidates were identified but are **not** used for values above. In most cases the source exists, but we could not read the relevant numbers.

- Pitt (1983), Bangladesh ([doi:10.2307/1924414](https://doi.org/10.2307/1924414)): exists; rice–wheat cross elasticities not read (paywalled).
- Ahmed and Shams (1996), rural Bangladesh AIDS ([doi:10.57138/wbbq6071](https://doi.org/10.57138/wbbq6071)): exists; cross terms not read.
- Gao, Wailes and Cramer (1996), urban China ([doi:10.1006/jcec.1996.0003](https://doi.org/10.1006/jcec.1996.0003)): exists; paywalled.
- Jiang and Davis (2007), rural China ([doi:10.1080/00036840500428013](https://doi.org/10.1080/00036840500428013)): exists; open copies blocked.
- Kozicka, Weber and Kalkuhl (2016), India public distribution vs market wheat and rice ([doi:10.22004/ag.econ.285276](https://doi.org/10.22004/ag.econ.285276)): exists; download failed.
- Mittal (2006, 2008), India (ICRIER working papers): download blocked.
- Hameed, Padda and Salam (2021): exists; publisher site blocked re-verification, so values are marked U above.
- Gonzalez (2016), Mexico "tortilla crisis", and Arabi (2010), Mexico: download blocked.
- Rahaman and Mohammed (2014), Ghana cereal demand: page timed out.
- Primary sources for the Egyptian matrices of Ismail and Lotfi (2007), Soliman and Mouselhi (1989) and Soliman and Eid (1992): not located; values above are secondary.
- Feger (2002), German compound-feed industry ([doi:10.53846/goediss-3001](https://doi.org/10.53846/goediss-3001)), and Austin (1977), Australian feed grain demand ([doi:10.22004/ag.econ.146592](https://doi.org/10.22004/ag.econ.146592)): exist; not read.
- Rosegrant et al. (2008), IMPACT biofuel simulation implying +26% wheat and +25% rice prices through substitution: seen only as quoted in Headey and Fan (2008) and Mitchell (2008).
- FAPRI (1990) US crops model documentation, feed cross-price values: seen only in a search snippet.
- Dawe (2008), FAO ESA Working Paper 08-03: not resolved; the related Dawe (2009) article is used instead.

## Method of this review

Candidate studies were identified through Crossref, OpenAlex, AgEcon Search, IFPRI, World Bank, USDA ERS, FAO, OECD and model documentation, and through the reference lists of the studies found. Each source was checked by resolving its DOI or loading its official URL and matching title, authors and year. Values were read from tables in the primary document wherever possible. Scanned documents were read by optical character recognition, and uncertain characters are flagged in the CSV. Where a working-paper version was read instead of the journal version, this is marked WP. The review is broad but not a formal systematic review: it covers the studies we could find and verify, and absence from the tables is not evidence that a study does not exist. Corrections and additions are welcome as [issues](https://github.com/mjpuma/cropsubstitution/issues) on the repository.
