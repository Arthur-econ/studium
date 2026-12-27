# Learner's live run in the viva, step 4 (2027-02-08)

Command: `python3 analysis.py --reps 60 --rho 0.30 --rho-model 0.15 --out check-rho30`

# Results

60 replications per case · seed 2027 · rho 0.3 (data) / 0.15 (Z-shift model) · gamma 0.45 · 5000 obligors per year · train years 1-12, test 13-24 · downturn A years (6, 7), downturn B years (18, 19)

Cells: median [5th, 95th percentile] over replications.

**ratio** = predicted defaults / observed defaults (1.00 is perfect calibration-in-the-large; below 1 under-predicts).

## DGP vasicek · downturn B is macro-led

| Model | ratio in downturn B | ratio in benign test years | Brier (test) ×100 | test years rejected (99%) |
|---|---|---|---|---|
| M0 TTC, no overlay | 0.42 [0.26, 0.70] | 1.78 [0.71, 3.44] | 1.586 [1.061, 2.452] | 0.17 [0.08, 0.42] |
| M1 scalar overlay | nan [nan, nan] | nan [nan, nan] | nan [nan, nan] | 0.29 [0.08, 0.59] |
| M2 Vasicek Z-shift | 1.01 [0.56, 1.76] | 0.87 [0.56, 1.35] | 1.527 [1.011, 2.375] | 0.33 [0.08, 0.59] |
| M3 GDP in the logit | 1.01 [0.60, 1.90] | 1.01 [0.64, 1.68] | 1.531 [1.006, 2.404] | 0.25 [0.00, 0.50] |
| Oracle (true PD) | 0.99 [0.92, 1.08] | 1.00 [0.94, 1.08] | 1.510 [1.000, 2.353] | 0.00 [0.00, 0.08] |

Overlay elasticity k (M1, fitted on 12 years with one downturn): nan [nan, nan]
Z-shift slope m (M2): 1.23 [0.95, 1.64]

## DGP vasicek · downturn B is credit-led

Afterwards the examiner counted NaN elasticities in mc.json: 2 of 60 replications in the Vasicek/macro case, 0 elsewhere.
