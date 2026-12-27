#!/usr/bin/env python3
"""Do simple macro overlays improve PD model calibration in downturns?

A synthetic-data experiment. Companion code to note.md (Daniel, Feb 2027).

A retail portfolio is simulated for 24 years. Defaults follow a one-factor model
whose systematic factor Z_t is partly explained by an observable macro variable
(standardised GDP growth g_t) and partly by an unobserved credit component u_t:

    Z_t = w * g_t + sqrt(1 - w^2) * u_t

Four models are fitted on years 1-12 (which contain downturn A) and tested on
years 13-24 (which contain downturn B):

    M0  through-the-cycle logit on borrower features only (no overlay)
    M1  M0 times a scalar overlay exp(a + k * g_t), fitted on log(ODR / mean PD)
    M2  M0 shifted through a Vasicek Z-factor, Z_hat_t = c + m * g_t
    M3  logit with g_t as an extra covariate
    OR  oracle: the true conditional PD (knows Z_t; unattainable benchmark)

Two scenarios for downturn B:
    macro   B looks like A: GDP falls hard, the credit component is ordinary noise
    credit  B is a credit-led downturn: GDP falls a little, u_t falls hard

Two data-generating processes, so the Vasicek overlay is not tested only on
Vasicek data:
    vasicek  D_it = 1{ sqrt(rho) Z_t + sqrt(1-rho) e_it < PhiInv(PD_i) }
    logit    conditional PD = logistic(logit(PD_i) - gamma * Z_t)

Usage
    python3 analysis.py                       # 100 replications, all cases
    python3 analysis.py --reps 300 --seed 7
    python3 analysis.py --rho 0.30            # stronger correlation in the data
    python3 analysis.py --rho-model 0.30      # what the Z-shift model assumes

Requires numpy and scipy. Writes results/summary.md, results/mc.json and
results/example_years.csv. Takes a minute or two on a laptop with the defaults.
"""

import argparse
import csv
import json
import math
from pathlib import Path

import numpy as np
from scipy.stats import norm

YEARS = 24
TRAIN = 12                     # years 1..12 train, 13..24 test
DOWN_A = (6, 7)                # 1-based years
DOWN_B = (18, 19)
N_OBLIGORS = 5000
W_MACRO = 0.8                  # loading of Z on GDP growth
INTERCEPT, B_SCORE, B_LTV = -4.4, 0.9, 0.5   # true TTC log-odds


# ----------------------------------------------------------------------------- data

def macro_paths(rng, scenario):
    """Standardised GDP growth g and credit component u, with two engineered downturns."""
    g = np.zeros(YEARS)
    u = rng.normal(0.0, 1.0, YEARS) * 0.6
    eps = rng.normal(0.0, 0.5, YEARS)
    for t in range(1, YEARS):
        g[t] = 0.5 * g[t - 1] + eps[t]
    a0, a1 = DOWN_A[0] - 1, DOWN_A[1] - 1
    b0, b1 = DOWN_B[0] - 1, DOWN_B[1] - 1
    g[a0], g[a1] = -2.0 + 0.2 * eps[a0], -1.2 + 0.2 * eps[a1]
    if scenario == "macro":
        g[b0], g[b1] = -1.8 + 0.2 * eps[b0], -1.0 + 0.2 * eps[b1]
    elif scenario == "credit":
        g[b0], g[b1] = -0.6 + 0.2 * eps[b0], -0.3 + 0.2 * eps[b1]
        u[b0], u[b1] = -2.4 + 0.2 * u[b0], -1.6 + 0.2 * u[b1]
    else:
        raise ValueError(scenario)
    z = W_MACRO * g + math.sqrt(1 - W_MACRO ** 2) * u
    return g, u, z


def simulate(rng, scenario, dgp, rho, gamma):
    g, u, z = macro_paths(rng, scenario)
    n = N_OBLIGORS
    year = np.repeat(np.arange(YEARS), n)
    x1 = rng.normal(size=YEARS * n)            # behavioural score (higher = riskier)
    x2 = rng.normal(size=YEARS * n)            # loan-to-value, standardised
    pd_ttc = 1 / (1 + np.exp(-(INTERCEPT + B_SCORE * x1 + B_LTV * x2)))
    zt = z[year]
    if dgp == "vasicek":
        p_cond = norm.cdf((norm.ppf(pd_ttc) - math.sqrt(rho) * zt) / math.sqrt(1 - rho))
    elif dgp == "logit":
        lo = np.log(pd_ttc / (1 - pd_ttc)) - gamma * zt
        p_cond = 1 / (1 + np.exp(-lo))
    else:
        raise ValueError(dgp)
    d = (rng.random(YEARS * n) < p_cond).astype(float)
    return {"g": g, "u": u, "z": z, "year": year, "x1": x1, "x2": x2, "d": d, "p_true": p_cond}


# ----------------------------------------------------------------------------- models

def fit_logit(X, y, iters=25):
    """Newton-Raphson logistic regression. X includes the intercept column."""
    beta = np.zeros(X.shape[1])
    beta[0] = math.log(y.mean() / (1 - y.mean()))
    for _ in range(iters):
        p = 1 / (1 + np.exp(-(X @ beta)))
        grad = X.T @ (y - p)
        hess = (X * (p * (1 - p))[:, None]).T @ X
        step = np.linalg.solve(hess, grad)
        beta += step
        if np.max(np.abs(step)) < 1e-8:
            break
    return beta


def predict_logit(X, beta):
    return 1 / (1 + np.exp(-(X @ beta)))


def vasicek_shift(pd0, z, rho_m, ppf0=None):
    ppf0 = norm.ppf(pd0) if ppf0 is None else ppf0
    return norm.cdf((ppf0 - math.sqrt(rho_m) * z) / math.sqrt(1 - rho_m))


def invert_z(pd0, odr, rho_m):
    """Find Z so that the mean shifted PD equals the observed default rate (bisection)."""
    ppf0 = norm.ppf(pd0)
    lo, hi = -6.0, 6.0          # mean shifted PD is decreasing in Z
    for _ in range(40):
        mid = 0.5 * (lo + hi)
        if vasicek_shift(pd0, mid, rho_m, ppf0).mean() > odr:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def ols(x, y):
    X = np.column_stack([np.ones_like(x), x])
    coef, *_ = np.linalg.lstsq(X, y, rcond=None)
    return coef  # intercept, slope


def run_once(rng, scenario, dgp, rho, rho_model, gamma):
    s = simulate(rng, scenario, dgp, rho, gamma)
    yr, d = s["year"], s["d"]
    train = yr < TRAIN
    g = s["g"]

    X0 = np.column_stack([np.ones(len(d)), s["x1"], s["x2"]])
    b0 = fit_logit(X0[train], d[train])
    pd0 = predict_logit(X0, b0)

    odr = np.array([d[yr == t].mean() for t in range(YEARS)])
    mean_pd0 = np.array([pd0[yr == t].mean() for t in range(YEARS)])

    # M1: scalar overlay on log(ODR / mean PD) ~ g
    a, k = ols(g[:TRAIN], np.log(odr[:TRAIN] / mean_pd0[:TRAIN]))
    pd1 = np.minimum(pd0 * np.exp(a + k * g[yr]), 0.999)

    # M2: Vasicek Z-shift, Z_hat ~ g
    zhat = np.array([invert_z(pd0[yr == t], odr[t], rho_model) for t in range(TRAIN)])
    c, m = ols(g[:TRAIN], zhat)
    pd2 = vasicek_shift(pd0, c + m * g[yr], rho_model)

    # M3: macro variable inside the logit
    X3 = np.column_stack([X0, g[yr]])
    b3 = fit_logit(X3[train], d[train])
    pd3 = predict_logit(X3, b3)

    preds = {"M0": pd0, "M1": pd1, "M2": pd2, "M3": pd3, "OR": s["p_true"]}
    down_b = np.isin(yr, [t - 1 for t in DOWN_B])
    benign = (~train) & (~down_b)
    out = {"k": float(k), "m": float(m), "zhat_A": float(zhat[DOWN_A[0] - 1])}
    for name, p in preds.items():
        out[name] = {
            # calibration-in-the-large: predicted / observed defaults
            "ratio_downB": float(p[down_b].sum() / max(d[down_b].sum(), 1)),
            "ratio_benign": float(p[benign].sum() / max(d[benign].sum(), 1)),
            "brier_test": float(np.mean((p[~train] - d[~train]) ** 2)),
            # share of test years where a one-sided 99% test (independence assumed) rejects
            "reject_share": float(np.mean([
                (d[yr == t].sum() - p[yr == t].sum()) / math.sqrt(np.sum(p[yr == t] * (1 - p[yr == t]))) > 2.326
                for t in range(TRAIN, YEARS)])),
        }
    return out, s, preds


# ----------------------------------------------------------------------------- reporting

def q(xs, p):
    return float(np.quantile(np.array(xs), p))


def summarise(runs):
    names = ["M0", "M1", "M2", "M3", "OR"]
    res = {"k": [r["k"] for r in runs], "m": [r["m"] for r in runs]}
    for nm in names:
        for key in ("ratio_downB", "ratio_benign", "brier_test", "reject_share"):
            res[f"{nm}.{key}"] = [r[nm][key] for r in runs]
    return res


def fmt_range(xs, nd=2):
    return f"{np.median(xs):.{nd}f} [{q(xs, 0.05):.{nd}f}, {q(xs, 0.95):.{nd}f}]"


def within_year_auc(p, d):
    order = np.argsort(p)
    ranks = np.empty(len(p))
    ranks[order] = np.arange(1, len(p) + 1)
    n1 = d.sum()
    n0 = len(d) - n1
    return float((ranks[d == 1].sum() - n1 * (n1 + 1) / 2) / (n1 * n0))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--reps", type=int, default=100)
    ap.add_argument("--seed", type=int, default=2027)
    ap.add_argument("--rho", type=float, default=0.15, help="asset correlation in the data (vasicek DGP)")
    ap.add_argument("--rho-model", type=float, default=None, help="correlation the Z-shift model assumes (default: same as --rho)")
    ap.add_argument("--gamma", type=float, default=0.45, help="factor loading in the logit DGP")
    ap.add_argument("--out", default=str(Path(__file__).with_name("results")))
    args = ap.parse_args()
    rho_model = args.rho if args.rho_model is None else args.rho_model
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    cases = [(sc, dgp) for dgp in ("vasicek", "logit") for sc in ("macro", "credit")]
    allres, lines = {}, []
    lines += ["# Results", "",
              f"{args.reps} replications per case · seed {args.seed} · rho {args.rho} (data) / {rho_model} (Z-shift model) · "
              f"gamma {args.gamma} · {N_OBLIGORS} obligors per year · train years 1-{TRAIN}, test {TRAIN + 1}-{YEARS} · "
              f"downturn A years {DOWN_A}, downturn B years {DOWN_B}", "",
              "Cells: median [5th, 95th percentile] over replications.", "",
              "**ratio** = predicted defaults / observed defaults (1.00 is perfect calibration-in-the-large; below 1 under-predicts).", ""]
    labels = {"M0": "M0 TTC, no overlay", "M1": "M1 scalar overlay", "M2": "M2 Vasicek Z-shift",
              "M3": "M3 GDP in the logit", "OR": "Oracle (true PD)"}
    for sc, dgp in cases:
        rng = np.random.default_rng([args.seed, hash((sc, dgp)) % 10_000])
        runs = [run_once(rng, sc, dgp, args.rho, rho_model, args.gamma)[0] for _ in range(args.reps)]
        res = summarise(runs)
        allres[f"{dgp}/{sc}"] = res
        lines += [f"## DGP {dgp} · downturn B is {sc}-led", "",
                  "| Model | ratio in downturn B | ratio in benign test years | Brier (test) ×100 | test years rejected (99%) |",
                  "|---|---|---|---|---|"]
        for nm in ["M0", "M1", "M2", "M3", "OR"]:
            lines.append(f"| {labels[nm]} | {fmt_range(res[nm + '.ratio_downB'])} | {fmt_range(res[nm + '.ratio_benign'])} | "
                         f"{fmt_range([x * 100 for x in res[nm + '.brier_test']], 3)} | {fmt_range(res[nm + '.reject_share'])} |")
        lines += ["", f"Overlay elasticity k (M1, fitted on 12 years with one downturn): {fmt_range(res['k'])}",
                  f"Z-shift slope m (M2): {fmt_range(res['m'])}", ""]

    # One illustrative replication, year by year
    rng = np.random.default_rng([args.seed, 1])
    _, s, preds = run_once(rng, "credit", "vasicek", args.rho, rho_model, args.gamma)
    rows = []
    for t in range(YEARS):
        sel = s["year"] == t
        row = {"year": t + 1, "set": "train" if t < TRAIN else "test", "gdp_g": round(float(s["g"][t]), 3),
               "z": round(float(s["z"][t]), 3), "odr_pct": round(100 * float(s["d"][sel].mean()), 3)}
        for nm, p in preds.items():
            row[f"{nm}_pct"] = round(100 * float(p[sel].mean()), 3)
        row["auc_within_year"] = round(within_year_auc(preds["M0"][sel], s["d"][sel]), 4)
        rows.append(row)
    with (out / "example_years.csv").open("w", newline="") as f:
        wr = csv.DictWriter(f, fieldnames=list(rows[0]))
        wr.writeheader()
        wr.writerows(rows)
    lines += ["## Within-year discrimination", "",
              "All four models rank borrowers identically within a year (the overlays are monotone, and g is constant "
              "within a year), so within-year AUC is the same for M0-M3. See results/example_years.csv, column "
              "auc_within_year, for one replication (credit-led scenario, Vasicek DGP).", ""]

    (out / "summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    with (out / "mc.json").open("w") as f:
        json.dump({k: {kk: [round(x, 6) for x in vv] for kk, vv in v.items()} for k, v in allres.items()}, f)
    print("\n".join(lines))


if __name__ == "__main__":
    main()
