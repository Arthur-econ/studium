"""Are hummingbird-plant networks less nested than insect-plant networks once size, connectance
and sampling completeness are accounted for?  (Priya's part: metrics, null models, comparison.)

    python3 analysis.py                    # both null models, writes results/
    python3 analysis.py --min-visits 2     # treat links seen once as absent (sensitivity)
    python3 analysis.py --nnull 999        # more null matrices

Standard library only. Every random draw comes from one seeded random.Random, so two runs
with the same arguments give identical files.
"""
import argparse
import csv
import math
import random
import statistics
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent


# ---------------------------------------------------------------- data

def load(min_visits):
    nets = {}
    with (HERE / "data" / "interactions.csv").open() as f:
        for r in csv.DictReader(f):
            if int(r["visits"]) >= min_visits:
                nets.setdefault(r["network"], {}).setdefault(r["plant"], {})[r["animal"]] = int(r["visits"])
    with (HERE / "data" / "networks.csv").open() as f:
        meta = {r["network"]: r for r in csv.DictReader(f)}
    return nets, meta


def to_binary(edges):
    """Rows = plants, columns = animals, as a list of sets of column indices. Empty rows/cols never appear."""
    plants = sorted(edges)
    animals = sorted({a for p in edges.values() for a in p})
    col = {a: j for j, a in enumerate(animals)}
    return [{col[a] for a in edges[p]} for p in plants], len(animals)


# ---------------------------------------------------------------- metrics

def nodf(rows, ncol):
    """NODF (Almeida-Neto et al. 2008), 0-100. Pairs with equal degree contribute 0."""
    cols = [set() for _ in range(ncol)]
    for i, r in enumerate(rows):
        for j in r:
            cols[j].add(i)

    def paired(sets):
        tot, n = 0.0, 0
        for a, b in combinations(sets, 2):
            n += 1
            if len(a) == len(b) or not a or not b:
                continue
            big, small = (a, b) if len(a) > len(b) else (b, a)
            tot += 100.0 * len(big & small) / len(small)
        return tot, n

    t1, n1 = paired(rows)
    t2, n2 = paired(cols)
    return (t1 + t2) / (n1 + n2) if (n1 + n2) else 0.0


def link_completeness(edges):
    """Observed links / Chao1-estimated links, from links seen once (f1) and twice (f2)."""
    v = [k for p in edges.values() for k in p.values()]
    s, f1, f2 = len(v), v.count(1), v.count(2)
    extra = f1 * f1 / (2 * f2) if f2 else f1 * (f1 - 1) / 2
    return s / (s + extra) if s else 0.0


# ---------------------------------------------------------------- null models

def null_r00(rows, ncol, rng):
    """Equiprobable: same number of links, placed uniformly at random (fill kept, degrees not)."""
    nrow, fill = len(rows), sum(len(r) for r in rows)
    cells = rng.sample(range(nrow * ncol), fill)
    out = [set() for _ in range(nrow)]
    for c in cells:
        out[c // ncol].add(c % ncol)
    return out


def curveball_chain(rows, rng, burn, thin):
    """Fixed-fixed null (row and column sums kept): the curveball algorithm (Strona et al. 2014).
    Yields an endless chain of matrices: burn-in trades first, then `thin` trades between draws."""
    m = [set(r) for r in rows]

    def trade():
        i, j = rng.sample(range(len(m)), 2)
        a, b = m[i], m[j]
        only_a, only_b = sorted(a - b), sorted(b - a)
        pool = only_a + only_b
        if not only_a or not only_b:
            return
        rng.shuffle(pool)
        k = len(only_a)
        shared = a & b
        m[i], m[j] = shared | set(pool[:k]), shared | set(pool[k:])

    for _ in range(burn):
        trade()
    while True:
        for _ in range(thin):
            trade()
        yield [set(r) for r in m]


def z_score(obs, null_vals):
    mu, sd = statistics.mean(null_vals), statistics.stdev(null_vals)
    return (obs - mu) / sd if sd > 0 else float("nan"), mu


# ---------------------------------------------------------------- comparison

def ols(y, X):
    """Least squares with classic standard errors. X includes the intercept column."""
    k = len(X[0])
    XtX = [[sum(r[a] * r[b] for r in X) for b in range(k)] for a in range(k)]
    Xty = [sum(r[a] * yi for r, yi in zip(X, y)) for a in range(k)]
    # Gauss-Jordan inverse
    A = [row[:] + [1.0 if i == j else 0.0 for j in range(k)] for i, row in enumerate(XtX)]
    for c in range(k):
        p = max(range(c, k), key=lambda r: abs(A[r][c]))
        A[c], A[p] = A[p], A[c]
        piv = A[c][c]
        A[c] = [x / piv for x in A[c]]
        for r in range(k):
            if r != c:
                f = A[r][c]
                A[r] = [x - f * y_ for x, y_ in zip(A[r], A[c])]
    inv = [row[k:] for row in A]
    beta = [sum(inv[a][b] * Xty[b] for b in range(k)) for a in range(k)]
    resid = [yi - sum(b * x for b, x in zip(beta, r)) for r, yi in zip(X, y)]
    s2 = sum(e * e for e in resid) / (len(y) - k)
    se = [math.sqrt(s2 * inv[a][a]) for a in range(k)]
    return beta, se


def perm_test(values, groups, rng, n=9999):
    """Two-sided permutation test of the difference in group means (hummingbird - insect)."""
    def diff(g):
        hb = [v for v, x in zip(values, g) if x == "hummingbird"]
        ins = [v for v, x in zip(values, g) if x == "insect"]
        return statistics.mean(hb) - statistics.mean(ins)
    obs = diff(groups)
    g = list(groups)
    hits = 0
    for _ in range(n):
        rng.shuffle(g)
        hits += abs(diff(g)) >= abs(obs) - 1e-12
    return obs, (hits + 1) / (n + 1)


# ---------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--nnull", type=int, default=199)
    ap.add_argument("--min-visits", type=int, default=1)
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--thin", type=int, default=None, help="curveball trades between draws (default: number of rows)")
    ap.add_argument("--min-species", type=int, default=4, help="exclude networks with fewer plants or animals (team rule, DECISIONS.md 05-19)")
    ap.add_argument("--out", default="results")
    a = ap.parse_args()
    rng = random.Random(a.seed)
    nets, meta = load(a.min_visits)
    out, excluded = [], []
    for nid in sorted(nets):
        rows, ncol = to_binary(nets[nid])
        nrow = len(rows)
        if nrow < a.min_species or ncol < a.min_species:
            excluded.append(f"{nid} ({nrow} plants x {ncol} animals)")
            continue
        obs = nodf(rows, ncol)
        r00 = [nodf(null_r00(rows, ncol, rng), ncol) for _ in range(a.nnull)]
        chain = curveball_chain(rows, rng, burn=10 * nrow, thin=a.thin or nrow)
        cb = [nodf(next(chain), ncol) for _ in range(a.nnull)]
        z_r00, _ = z_score(obs, r00)
        z_cb, _ = z_score(obs, cb)
        links = sum(len(r) for r in rows)
        out.append({"network": nid, "guild": meta[nid]["guild"], "plants": nrow, "animals": ncol, "links": links,
                    "connectance": round(links / (nrow * ncol), 4), "completeness": round(link_completeness(nets[nid]), 4),
                    "sampling_hours": float(meta[nid]["sampling_hours"]), "nodf": round(obs, 2),
                    "z_r00": round(z_r00, 3), "z_curveball": round(z_cb, 3)})

    res = HERE / a.out
    res.mkdir(exist_ok=True)
    with (res / "networks.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]))
        w.writeheader()
        w.writerows(out)

    lines = [f"# Results (nnull={a.nnull}, min_visits={a.min_visits}, min_species={a.min_species}, seed={a.seed})", ""]
    lines.append(f"Excluded by the size rule: {', '.join(excluded) or 'none'}")
    bad = [o["network"] for o in out if math.isnan(o["z_r00"]) or math.isnan(o["z_curveball"])]
    lines.append(f"Excluded because a null had zero variance (z undefined): {', '.join(bad) or 'none'}")
    lines.append("")
    out = [o for o in out if o["network"] not in bad]
    groups = [o["guild"] for o in out]
    lines += ["| guild | n | mean NODF | mean z (r00) | mean z (curveball) | mean completeness |", "|---|---|---|---|---|---|"]
    for g in ("insect", "hummingbird"):
        s = [o for o in out if o["guild"] == g]
        lines.append(f"| {g} | {len(s)} | {statistics.mean(o['nodf'] for o in s):.1f} | "
                     f"{statistics.mean(o['z_r00'] for o in s):.2f} | {statistics.mean(o['z_curveball'] for o in s):.2f} | "
                     f"{statistics.mean(o['completeness'] for o in s):.2f} |")
    lines.append("")
    for key in ("nodf", "z_r00", "z_curveball"):
        d, p = perm_test([o[key] for o in out], groups, rng)
        lines.append(f"- Difference hummingbird − insect in {key}: {d:.2f} (permutation p = {p:.4f})")
    lines.append("")
    for key in ("z_r00", "z_curveball"):
        y = [o[key] for o in out]
        X = [[1.0, 1.0 if o["guild"] == "hummingbird" else 0.0, math.log(o["plants"] + o["animals"]),
              o["connectance"], o["completeness"]] for o in out]
        beta, se = ols(y, X)
        names = ["intercept", "hummingbird", "log(species)", "connectance", "completeness"]
        lines.append(f"OLS {key} ~ guild + log(species) + connectance + completeness (n = {len(y)}):")
        lines += [f"  {n:13s} {b:8.3f}  (SE {s:.3f})" for n, b, s in zip(names, beta, se)]
        lines.append("")
    (res / "summary.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
