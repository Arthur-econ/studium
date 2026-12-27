# Results

200 replications per case · seed 2027 · rho 0.15 (data) / 0.15 (Z-shift model) · gamma 0.45 · 5000 obligors per year · train years 1-12, test 13-24 · downturn A years (6, 7), downturn B years (18, 19)

Cells: median [5th, 95th percentile] over replications.

**ratio** = predicted defaults / observed defaults (1.00 is perfect calibration-in-the-large; below 1 under-predicts).

## DGP vasicek · downturn B is macro-led

| Model | ratio in downturn B | ratio in benign test years | Brier (test) ×100 | test years rejected (99%) |
|---|---|---|---|---|
| M0 TTC, no overlay | 0.53 [0.35, 0.82] | 1.39 [0.89, 2.18] | 1.858 [1.463, 2.373] | 0.25 [0.08, 0.42] |
| M1 scalar overlay | 0.96 [0.66, 1.61] | 0.95 [0.72, 1.26] | 1.834 [1.457, 2.348] | 0.25 [0.08, 0.50] |
| M2 Vasicek Z-shift | 0.97 [0.66, 1.60] | 0.96 [0.74, 1.29] | 1.830 [1.450, 2.345] | 0.25 [0.08, 0.50] |
| M3 GDP in the logit | 0.99 [0.66, 1.66] | 1.01 [0.78, 1.38] | 1.831 [1.456, 2.348] | 0.25 [0.00, 0.50] |
| Oracle (true PD) | 1.00 [0.93, 1.09] | 1.00 [0.94, 1.06] | 1.821 [1.428, 2.341] | 0.00 [0.00, 0.08] |

Overlay elasticity k (M1, fitted on 12 years with one downturn): -0.72 [-0.95, -0.51]
Z-shift slope m (M2): 0.79 [0.58, 1.03]

## DGP vasicek · downturn B is credit-led

| Model | ratio in downturn B | ratio in benign test years | Brier (test) ×100 | test years rejected (99%) |
|---|---|---|---|---|
| M0 TTC, no overlay | 0.37 [0.28, 0.48] | 1.29 [0.83, 2.03] | 2.096 [1.676, 2.567] | 0.25 [0.17, 0.50] |
| M1 scalar overlay | 0.34 [0.28, 0.41] | 0.94 [0.74, 1.17] | 2.091 [1.665, 2.558] | 0.42 [0.17, 0.58] |
| M2 Vasicek Z-shift | 0.36 [0.29, 0.43] | 0.95 [0.76, 1.21] | 2.086 [1.661, 2.552] | 0.42 [0.17, 0.58] |
| M3 GDP in the logit | 0.36 [0.29, 0.44] | 0.99 [0.79, 1.27] | 2.086 [1.661, 2.549] | 0.33 [0.17, 0.58] |
| Oracle (true PD) | 1.00 [0.93, 1.07] | 1.00 [0.94, 1.06] | 2.035 [1.619, 2.501] | 0.00 [0.00, 0.08] |

Overlay elasticity k (M1, fitted on 12 years with one downturn): -0.72 [-0.95, -0.54]
Z-shift slope m (M2): 0.81 [0.58, 1.06]

## DGP logit · downturn B is macro-led

| Model | ratio in downturn B | ratio in benign test years | Brier (test) ×100 | test years rejected (99%) |
|---|---|---|---|---|
| M0 TTC, no overlay | 0.69 [0.55, 0.90] | 1.11 [0.89, 1.37] | 2.106 [1.801, 2.408] | 0.17 [0.08, 0.42] |
| M1 scalar overlay | 0.98 [0.79, 1.25] | 0.98 [0.88, 1.13] | 2.103 [1.798, 2.398] | 0.17 [0.00, 0.33] |
| M2 Vasicek Z-shift | 0.98 [0.79, 1.26] | 0.99 [0.88, 1.13] | 2.102 [1.798, 2.397] | 0.17 [0.00, 0.33] |
| M3 GDP in the logit | 0.99 [0.79, 1.28] | 0.99 [0.89, 1.14] | 2.102 [1.797, 2.398] | 0.17 [0.00, 0.33] |
| Oracle (true PD) | 0.99 [0.92, 1.09] | 1.00 [0.94, 1.05] | 2.098 [1.791, 2.392] | 0.00 [0.00, 0.08] |

Overlay elasticity k (M1, fitted on 12 years with one downturn): -0.34 [-0.44, -0.23]
Z-shift slope m (M2): 0.38 [0.26, 0.49]

## DGP logit · downturn B is credit-led

| Model | ratio in downturn B | ratio in benign test years | Brier (test) ×100 | test years rejected (99%) |
|---|---|---|---|---|
| M0 TTC, no overlay | 0.58 [0.50, 0.70] | 1.12 [0.89, 1.38] | 2.199 [1.942, 2.474] | 0.25 [0.17, 0.42] |
| M1 scalar overlay | 0.60 [0.53, 0.67] | 0.99 [0.86, 1.11] | 2.194 [1.932, 2.473] | 0.25 [0.17, 0.42] |
| M2 Vasicek Z-shift | 0.60 [0.54, 0.68] | 0.99 [0.87, 1.11] | 2.193 [1.930, 2.471] | 0.25 [0.17, 0.42] |
| M3 GDP in the logit | 0.60 [0.54, 0.68] | 1.00 [0.88, 1.13] | 2.193 [1.931, 2.472] | 0.25 [0.17, 0.42] |
| Oracle (true PD) | 1.00 [0.92, 1.07] | 1.00 [0.95, 1.05] | 2.184 [1.922, 2.461] | 0.00 [0.00, 0.08] |

Overlay elasticity k (M1, fitted on 12 years with one downturn): -0.34 [-0.46, -0.22]
Z-shift slope m (M2): 0.39 [0.25, 0.52]

## Within-year discrimination

All four models rank borrowers identically within a year (the overlays are monotone, and g is constant within a year), so within-year AUC is the same for M0-M3. See results/example_years.csv, column auc_within_year, for one replication (credit-led scenario, Vasicek DGP).

