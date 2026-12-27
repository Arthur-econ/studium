# Results (nnull=199, min_visits=1, min_species=4, seed=7)

Excluded by the size rule: N13 (10 plants x 3 animals)
Excluded because a null had zero variance (z undefined): none

| guild | n | mean NODF | mean z (r00) | mean z (curveball) | mean completeness |
|---|---|---|---|---|---|
| insect | 12 | 56.8 | 16.72 | -1.07 | 0.52 |
| hummingbird | 11 | 45.6 | 3.42 | -0.57 | 0.58 |

- Difference hummingbird − insect in nodf: -11.17 (permutation p = 0.0613)
- Difference hummingbird − insect in z_r00: -13.30 (permutation p = 0.0001)
- Difference hummingbird − insect in z_curveball: 0.49 (permutation p = 0.4400)

OLS z_r00 ~ guild + log(species) + connectance + completeness (n = 23):
  intercept      -39.971  (SE 16.574)
  hummingbird     -5.526  (SE 3.955)
  log(species)    11.759  (SE 4.236)
  connectance     25.735  (SE 14.296)
  completeness     4.065  (SE 8.864)

OLS z_curveball ~ guild + log(species) + connectance + completeness (n = 23):
  intercept       -1.517  (SE 5.589)
  hummingbird      1.032  (SE 1.334)
  log(species)     0.448  (SE 1.428)
  connectance     -2.169  (SE 4.820)
  completeness    -1.310  (SE 2.989)

