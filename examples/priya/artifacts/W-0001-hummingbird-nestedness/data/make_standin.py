"""Synthetic stand-in for the 24 curated public networks (Tomás's part of the team work).

SIMULATION NOTE: in the Studium test drive no public dataset could be downloaded, so this script
generates a stand-in with the same structure as the curated set: 12 insect-plant and 12
hummingbird-plant visitation networks, with per-network sampling hours. Interactions follow
abundance x trait matching x effort. Hummingbird networks get stronger trait matching (bill vs
corolla length), which is the mechanism the team's question is about.

Writes interactions.csv (network, plant, animal, visits) and networks.csv (metadata).
Standard library only. Deterministic: same seed, same files.
"""
import csv
import math
import random
from pathlib import Path

SEED = 20270506
HERE = Path(__file__).resolve().parent


def lognormal_abundances(rng, n, sigma=1.1):
    return [math.exp(rng.gauss(0, sigma)) for _ in range(n)]


def make_network(rng, nid, guild):
    if guild == "insect":
        n_pl, n_an = rng.randint(12, 28), rng.randint(20, 55)
        match_sd, hours = 1.6, rng.uniform(20, 120)
    else:
        n_pl, n_an = rng.randint(12, 30), rng.randint(5, 14)
        match_sd, hours = 0.55, rng.uniform(30, 200)
    ab_pl = lognormal_abundances(rng, n_pl)
    ab_an = lognormal_abundances(rng, n_an)
    tr_pl = [rng.gauss(0, 1) for _ in range(n_pl)]  # corolla length (standardized)
    tr_an = [rng.gauss(0, 1) for _ in range(n_an)]  # tongue / bill length (standardized)
    scale = 0.004 if guild == "insect" else 0.007  # hummingbirds visit more flowers per hour
    rows = []
    for i in range(n_pl):
        for j in range(n_an):
            match = math.exp(-((tr_pl[i] - tr_an[j]) ** 2) / (2 * match_sd ** 2))
            lam = scale * ab_pl[i] * ab_an[j] * match * hours
            # Poisson draw (Knuth; lam is small)
            L, k, p = math.exp(-lam), 0, 1.0
            while True:
                p *= rng.random()
                if p <= L:
                    break
                k += 1
            if k > 0:
                rows.append((nid, f"{nid}_pl{i:02d}", f"{nid}_{'hb' if guild == 'hummingbird' else 'in'}{j:02d}", k))
    meta = {"network": nid, "guild": guild, "sampling_hours": round(hours, 1),
            "region": rng.choice(["Andes", "Atlantic forest", "Caribbean", "Mesoamerica"]) if guild == "hummingbird"
            else rng.choice(["Alps", "Iberia", "Scandinavia", "North America"]),
            "standin_for": "curated public visitation network (simulated stand-in)"}
    return rows, meta


def main():
    rng = random.Random(SEED)
    inter, meta = [], []
    for k in range(24):
        guild = "insect" if k < 12 else "hummingbird"
        rows, m = make_network(rng, f"N{k + 1:02d}", guild)
        inter += rows
        meta.append(m)
    with (HERE / "interactions.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["network", "plant", "animal", "visits"])
        w.writerows(inter)
    with (HERE / "networks.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(meta[0]))
        w.writeheader()
        w.writerows(meta)
    print(f"wrote {len(inter)} links in {len(meta)} networks")


if __name__ == "__main__":
    main()
