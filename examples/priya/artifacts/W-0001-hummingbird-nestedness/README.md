# Hummingbird vs insect nestedness: code and data

```bash
python3 data/make_standin.py   # (simulation) writes data/interactions.csv and data/networks.csv
python3 analysis.py            # writes results/networks.csv and results/summary.md (about 4 s)
python3 analysis.py --min-visits 2 --out results-minvisits2    # sensitivity: drop links seen once
python3 analysis.py --min-species 5 --out results-minspecies5  # sensitivity: stricter size rule
```

Standard library only (Python 3.8+). Same arguments give byte-identical results.

- `analysis.py`: Priya (metrics, null models, comparison)
- `data/`: Tomás (curation; here a synthetic stand-in, see `TEAM.md`)
- `note.md`: the preprint; `TEAM.md`, `DECISIONS.md`: roles and decisions
