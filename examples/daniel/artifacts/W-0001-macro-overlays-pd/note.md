# Do simple macro overlays improve PD calibration in downturns?

*A synthetic-data experiment for practitioners*

Daniel · research note · February 2027 · code: `analysis.py` in this folder

**Abstract.** Banks adjust through-the-cycle PD models for IFRS 9 with macro overlays whose sensitivity is estimated from very short histories, often a single downturn. I simulate a retail portfolio for 24 years and test three common overlays on a second downturn that the models never saw. If the next downturn is driven by the same macro variable as the last one, any of the three overlays removes most of the under-prediction, but with a wide range: from one downturn, the overlay is as likely to overshoot by 60% as to undershoot by a third. If the next downturn is credit-led and GDP moves little, none of the overlays helps at all, and the simplest one is slightly worse than no overlay. The choice of overlay *form* barely matters; the choice of *driver* matters a lot.

## 1. The question

Under IFRS 9, expected credit losses must reflect forecasts of future conditions. Most banks get there by taking a through-the-cycle (TTC) PD model and adding a macro overlay: a scalar multiplier, a Vasicek-style shift of the systematic factor (the "Z-factor" approach, Belkin, Suchower and Forest 1998), or macro variables inside the model. The overlay's sensitivity to the macro variable is estimated from the bank's own default history. For many retail portfolios that history is 10–15 years long and contains one real downturn.

Two practical questions follow:

1. When the next downturn comes, does the overlay actually fix the calibration of the TTC model?
2. Does it matter which overlay you use?

I can't use bank data for this, so I use a simulation in which the truth is known.

## 2. Setup

**Portfolio.** 24 years, a fresh cross-section of 5,000 borrowers each year with two standardised features (a behavioural score and LTV). Each borrower has a true TTC PD from a logistic model (average about 2%).

**Defaults.** A one-factor model (Vasicek 2002) with asset correlation ρ = 0.15, the IRB value for residential mortgages. The systematic factor is

  Z_t = 0.8 · g_t + 0.6 · u_t

where g_t is standardised GDP growth (observable, AR(1)) and u_t is an unobserved credit component (for example, a lending-standards or housing shock). A borrower defaults if √ρ·Z_t + √(1−ρ)·ε < Φ⁻¹(PD).

**Two downturns.** Downturn A (years 6–7) is GDP-led: g falls to −2.0 and −1.2. Models are fitted on years 1–12 and tested on years 13–24, which contain downturn B (years 18–19) in one of two versions:

- *macro-led:* GDP falls about as much as in A;
- *credit-led:* GDP falls only a little (−0.6, −0.3) while u falls hard. The overall shock to Z is about as large as in A.

**Second data-generating process.** To check that the results are not an artefact of simulating Vasicek data and then fitting a Vasicek overlay, I repeat everything with a logit shift, logit(PD_t) = logit(PD) − γ·Z_t, with γ = 0.45.

**Models,** all fitted on years 1–12:

| | Model | How the macro variable enters |
|---|---|---|
| M0 | TTC logit (score, LTV) | not at all |
| M1 | Scalar overlay | M0 × exp(a + k·g_t), with a and k from OLS of log(ODR / mean PD) on g |
| M2 | Vasicek Z-shift | invert each year's ODR to Ẑ_t, OLS of Ẑ on g, shift M0's PDs |
| M3 | Macro in the model | g_t as a third covariate in the logit |
| — | Oracle | the true conditional PD (knows Z_t; a benchmark only) |

**Metrics.** Calibration-in-the-large as the ratio of predicted to observed defaults, over the downturn years and over the benign test years; the Brier score; and the share of test years in which a one-sided 99% test rejects the model. The test assumes independent defaults, which overstates rejections, but it is the same for all models. Each case is replicated 200 times; tables show the median and the 5th–95th percentile range across replications. Each replication is one possible "history" a bank could have lived through.

## 3. Results

**Table 1. Ratio of predicted to observed defaults in downturn B (Vasicek DGP).** Median [5%, 95%].

| Model | macro-led B | credit-led B |
|---|---|---|
| M0 no overlay | 0.53 [0.35, 0.82] | 0.37 [0.28, 0.48] |
| M1 scalar overlay | 0.96 [0.66, 1.61] | 0.34 [0.28, 0.41] |
| M2 Z-shift | 0.97 [0.66, 1.60] | 0.36 [0.29, 0.43] |
| M3 GDP in logit | 0.99 [0.66, 1.66] | 0.36 [0.29, 0.44] |
| Oracle | 1.00 [0.93, 1.09] | 1.00 [0.93, 1.07] |

**Finding 1: when the next downturn looks like the last one, overlays work on average.** Without an overlay, the TTC model predicts about half the defaults in a macro-led downturn (0.53). Every overlay brings the median to about 1.0. They also fix the opposite problem in good years: the TTC model, calibrated to an average that includes downturn A, over-predicts benign years by about 40% (1.39), and the overlays bring that to 0.95–1.01.

**Finding 2: but from one downturn, the overlay is a coin with a wide edge.** The 5–95% range for the overlays in a macro-led downturn is roughly 0.66 to 1.6. The elasticity k of the scalar overlay, estimated from 12 years with one downturn, ranges from −0.95 to −0.51 across replications: the bank's estimate can be off by a factor of almost two simply because of which history it lived through. A bank should report its overlay with a band, not a point.

**Finding 3: when the next downturn is credit-led, overlays give no improvement.** If GDP barely moves, a GDP overlay has nothing to react to. All overlays stay at 0.34–0.36, the same as or slightly worse than no overlay at all (0.37). The scalar overlay is *worse* than nothing because its intercept a is negative: it first pulls all PDs down to match the benign years, and the small GDP move doesn't make up for it. In other words, the overlay trades better calibration in good years for worse calibration in the one downturn it can't see.

**Finding 4: the form of the overlay barely matters.** M1, M2 and M3 are within 0.03 of each other in every case, on both data-generating processes. The Z-shift has the "right" functional form for the Vasicek data and still doesn't win in a visible way. In the range of shocks seen in practice, the three are close to the same curve.

**Table 2. Logit DGP (robustness).** Ratio in downturn B, median [5%, 95%].

| Model | macro-led B | credit-led B |
|---|---|---|
| M0 no overlay | 0.69 [0.55, 0.90] | 0.58 [0.50, 0.70] |
| M1 / M2 / M3 | 0.98–0.99 [0.79, 1.28] | 0.60 [0.53, 0.68] |

Same pattern: overlays fix a macro-led downturn and do nothing for a credit-led one.

**Finding 5: standard model metrics can't see any of this.** All four models rank borrowers identically within a year (the overlays are monotone shifts), so within-year AUC/Gini is unchanged by construction. The Brier score moves by about 1% (for example 1.858 vs 1.830 ×10⁻² in Table 1's macro case), because at PD levels of a few percent the Brier score is dominated by the refinement term, not by calibration. Overlays have to be judged on calibration-in-the-large, year by year.

## 4. What this means for IFRS 9 overlays

- An overlay estimated from one downturn is a bet that the next downturn will have the same driver. That bet should be stated explicitly in model documentation, not hidden in the choice of macro variable.
- Spending effort on the overlay's functional form is mostly wasted. Spending it on *which drivers* and on scenario design (including a credit-led scenario) is not.
- Overlays should be reported with an uncertainty band from the estimation (here, roughly ±40% around the downturn PD), and the band should feed into the judgement on management adjustments rather than being replaced by them.
- Back-testing in benign years will make an overlay look good (Finding 1) even when it gives no protection in the next credit-led downturn (Finding 3).

## 5. Limitations

- **The data are synthetic.** The two downturn types are my design. A hostile reader can say the results are partly what I put in, and for Finding 3 that is true by construction: if GDP doesn't move, a GDP overlay can't help. What the simulation adds is the size: how much the overlays help when they do, how wide the range is, and that the overlay form doesn't matter.
- **Annual data, no lags,** one macro variable, one portfolio, a fresh cross-section each year (no migration, no seasoning, no vintage effects).
- **ρ is known to the Z-shift model.** A misspecified ρ (data 0.30, model 0.15) mostly changes the fitted slope and leaves the ratios close to unchanged (`--rho 0.30 --rho-model 0.15`).
- **The rejection test ignores default correlation,** so its rejection rates are too high for every model; it is only used to compare models.
- **No real data.** The obvious next step is to repeat the exercise on a public default-rate series, for example rating-agency default studies, where downturns of different types (2001, 2009, 2020) are visible.

## Reproducing

```
pip install numpy scipy
python3 analysis.py --reps 200
```

All numbers in this note come from `results/summary.md`, produced by that command with the default seed (2027). The results are fully reproducible with the fixed seed.

## References

- Basel Committee on Banking Supervision (2005). *An Explanatory Note on the Basel II IRB Risk Weight Functions.*
- Belkin, B., Suchower, S. and Forest, L. (1998). A one-parameter representation of credit risk and transition matrices. *CreditMetrics Monitor*, third quarter.
- EBA (2017). *Guidelines on PD estimation, LGD estimation and the treatment of defaulted exposures* (EBA/GL/2017/16).
- Gordy, M. (2003). A risk-factor model foundation for ratings-based bank capital rules. *Journal of Financial Intermediation* 12(3).
- IFRS 9 *Financial Instruments*, section 5.5 (impairment) and B5.5.
- Vasicek, O. (2002). The distribution of loan portfolio value. *Risk*, December.
