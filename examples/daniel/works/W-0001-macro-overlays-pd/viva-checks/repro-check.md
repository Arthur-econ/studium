# Examiner check 1: does a rerun reproduce the numbers? (2027-02-08)

Two runs of `python3 analysis.py --reps 5 --out <dir>` with the default seed 2027, nothing else changed. Diff of the two summary.md files (first lines):

```
13,17c13,17
< | M0 TTC, no overlay | 0.50 [0.44, 0.56] | 1.33 [1.12, 1.69] | 1.754 [1.630, 2.326] | 0.25 [0.17, 0.32] |
< | M1 scalar overlay | 0.98 [0.75, 1.07] | 0.91 [0.86, 1.04] | 1.756 [1.607, 2.316] | 0.25 [0.18, 0.33] |
< | M2 Vasicek Z-shift | 0.99 [0.74, 1.06] | 0.95 [0.89, 1.05] | 1.749 [1.605, 2.308] | 0.25 [0.18, 0.40] |
< | M3 GDP in the logit | 1.01 [0.74, 1.07] | 0.98 [0.91, 1.09] | 1.750 [1.605, 2.310] | 0.25 [0.17, 0.32] |
< | Oracle (true PD) | 1.04 [0.99, 1.06] | 1.01 [0.96, 1.06] | 1.739 [1.594, 2.292] | 0.00 [0.00, 0.07] |
---
> | M0 TTC, no overlay | 0.41 [0.34, 0.54] | 1.03 [0.89, 1.67] | 1.820 [1.623, 2.173] | 0.42 [0.27, 0.42] |
> | M1 scalar overlay | 0.86 [0.76, 1.25] | 0.78 [0.72, 0.94] | 1.808 [1.612, 2.156] | 0.42 [0.35, 0.50] |
> | M2 Vasicek Z-shift | 0.86 [0.77, 1.22] | 0.80 [0.74, 0.97] | 1.801 [1.599, 2.150] | 0.42 [0.27, 0.50] |
> | M3 GDP in the logit | 0.89 [0.82, 1.30] | 0.83 [0.74, 0.99] | 1.801 [1.607, 2.154] | 0.42 [0.25, 0.50] |
> | Oracle (true PD) | 0.98 [0.95, 1.05] | 1.03 [0.99, 1.07] | 1.791 [1.591, 2.135] | 0.00 [0.00, 0.07] |
```

With `PYTHONHASHSEED=0` set, two runs are identical. Cause: the per-case seed uses Python's built-in `hash((sc, dgp))`, which is salted per process for strings.
