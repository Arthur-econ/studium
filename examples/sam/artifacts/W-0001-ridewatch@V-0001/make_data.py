"""Generate the sample bike-share data (deterministic)."""
import csv
import datetime as dt
import math
import random

rng = random.Random(42)
start = dt.date(2026, 9, 1)
rows = []
for i in range(122):
    day = start + dt.timedelta(days=i)
    temp = 21 - 17 * i / 121 + rng.gauss(0, 2.5)
    base = 1250 if day.weekday() < 5 else 820
    rides = base * (0.55 + 0.025 * temp) + rng.gauss(0, 60)
    if day == dt.date(2026, 9, 19):   # street festival
        rides *= 1.8
    if day == dt.date(2026, 10, 28):  # storm
        rides *= 0.3
    if day == dt.date(2026, 11, 14):  # counter outage
        rides = 0
    rows.append([day.isoformat(), str(max(0, round(rides))), f"{temp:.1f}"])

# Data problems: three days missing entirely, one day with a blank count.
missing = {"2026-10-05", "2026-10-06", "2026-12-02"}
rows = [r for r in rows if r[0] not in missing]
for r in rows:
    if r[0] == "2026-11-30":
        r[1] = ""

with open("data/rides.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["date", "rides", "temp_c"])
    w.writerows(rows)
print(f"wrote {len(rows)} rows")
