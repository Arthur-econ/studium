# Are hummingbird–plant networks really less nested? A null-model reanalysis of 23 visitation networks

Priya · Tomás · preprint, 2027-06-09 · code and data: this folder (`python3 data/make_standin.py && python3 analysis.py`)

> Simulation note (added by the test driver, not part of the preprint): the 24 curated public networks are replaced by a seeded synthetic stand-in with the same structure (`data/make_standin.py`).

**Code availability.** Every number in this note can be regenerated with `python3 data/make_standin.py && python3 analysis.py`.

## Abstract

Hummingbird–plant networks are often described as less nested than insect–plant networks, which is read as evidence of stronger specialization. But nestedness metrics depend on network size, fill and the degree distribution, and hummingbird networks are small. We compared 12 insect and 11 hummingbird visitation networks (one excluded for size) using NODF against two null models. Raw NODF was lower in hummingbird networks (difference −11.2, permutation p = 0.06), and z-scores against an equiprobable null were much lower (−13.3, p < 0.001). After adjusting for size, connectance and link completeness, the guild difference against the equiprobable null shrank to −5.5 (SE 4.0). Against a fixed-fixed null that keeps every species' degree, the difference vanished (+0.49, p = 0.44), and both guilds were slightly less nested than their degrees imply (mean z −1.1 and −0.6). The apparent low nestedness of hummingbird networks is largely a size and degree effect.

## 1. Question

Is the difference in nestedness between hummingbird and insect networks more than a consequence of how many species and links they have? Nestedness, the tendency of specialists to interact with subsets of the generalists' partners, is one of the most reported properties of mutualistic networks. Comparisons between guilds usually rely on raw NODF or on z-scores against a null model that keeps only the number of links. Both scale with network size and degree heterogeneity, and hummingbird networks typically have 5–15 bird species against 20–60 insect species.

## 2. Data

24 visitation networks (12 insect, 12 hummingbird), curated by T. from a public repository: species names harmonized, one network per study and site, sampling hours recorded (Methods details in `DECISIONS.md`). Networks with fewer than 4 plants or 4 animals were excluded (one hummingbird network, 10 × 3).

## 3. Methods

- **Metric:** binary NODF (Almeida-Neto et al. 2008), 0–100, where pairs with equal degree contribute zero.
- **Covariates:** log number of species, connectance, and link completeness, i.e. observed links divided by the Chao1 estimate of total links from links seen once and twice.
- **Null models**, 199 matrices each:
  - r00, equiprobable: the same number of links placed uniformly at random;
  - curveball, fixed-fixed: row and column sums kept (Strona et al. 2014), with a burn-in of 10 × rows trades and rows trades between draws.
- **z-score:** (observed − null mean) / null SD.
- **Comparison:**
  - two-sided permutation tests (9,999 permutations) of the hummingbird − insect difference in means;
  - OLS of each z on guild plus the three covariates.
- One seeded random number generator; two runs give byte-identical results.

## 4. Results

| guild | n | mean NODF | mean z (r00) | mean z (curveball) | mean link completeness |
|---|---|---|---|---|---|
| insect | 12 | 56.8 | 16.72 | −1.07 | 0.52 |
| hummingbird | 11 | 45.6 | 3.42 | −0.57 | 0.58 |

- Hummingbird − insect, raw NODF: −11.17 (p = 0.061); z (r00): −13.30 (p = 0.0001); z (curveball): +0.49 (p = 0.44).
- OLS on z (r00): hummingbird −5.53 (SE 3.96); log(species) +11.76 (SE 4.24); connectance +25.7 (SE 14.3).
- OLS on z (curveball): hummingbird +1.03 (SE 1.33); no covariate distinguishable from zero.

## 5. Discussion

The r00 z-scores mostly measure size: one unit of log(species) is worth about 12 units of z, and insect networks are about twice as species-rich. Once degrees are fixed, hummingbird networks are no less nested than insect networks. They are no more modular in a way that NODF can detect either: both guilds sit slightly below their degree-preserving expectation. Hummingbird specialization is real in the natural-history sense (T.'s reading: bill–corolla matching and territoriality structure who visits whom). But a lower NODF is not evidence of it unless it survives a degree-preserving null.

## 6. Limitations

- 23 networks; the permutation tests have little power for modest differences.
- Visits are not pollination; for hummingbirds, nectar robbing inflates links.
- Weighted nestedness was not analysed, because weighted NODF tracks sampling hours (r ≈ 0.6 in the insect networks) and effort differs by guild.
- The curveball chain was not checked for convergence. Its thinning (rows trades between draws) is a default, not a tested choice, so curveball z-scores may be too extreme if successive null matrices are correlated.
- Link completeness by Chao1 assumes that unseen links are like links seen once, which is doubtful for forbidden links (bill too short for the corolla).
