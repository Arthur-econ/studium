#!/usr/bin/env python3
"""RideWatch: a tiny bike-share dashboard.

Reads daily ride counts and temperatures from a CSV, computes a 7-day trailing
average, a weekday profile, robust anomaly flags and the temperature
correlation, and writes a self-contained HTML dashboard. Standard library only.

    python3 dashboard.py --data data/rides.csv --out dashboard.html
"""
import argparse
import csv
import datetime as dt
import html
import math
import statistics


def load_rides(path):
    """Read the CSV into {date: (rides or None, temp or None)}."""
    rows = {}
    with open(path, newline="") as f:
        for r in csv.DictReader(f):
            day = dt.date.fromisoformat(r["date"])
            rides = int(r["rides"]) if r["rides"].strip() else None
            temp = float(r["temp_c"]) if r["temp_c"].strip() else None
            rows[day] = (rides, temp)
    return rows


def fill_calendar(rows):
    """Every day from the first to the last date, with None where the CSV has no row."""
    start, end = min(rows), max(rows)
    days, d = [], start
    while d <= end:
        rides, temp = rows.get(d, (None, None))
        days.append({"date": d, "rides": rides, "temp": temp})
        d += dt.timedelta(days=1)
    return days


def rolling_mean(values, window=7, min_periods=4):
    """Trailing mean over the last `window` days, skipping missing values."""
    out = []
    for i in range(len(values)):
        win = [v for v in values[max(0, i - window + 1): i + 1] if v is not None]
        out.append(sum(win) / len(win) if len(win) >= min_periods else None)
    return out


# --- rewritten by me (sam) on 2027-02-03/04, the AI only reviewed it ---
# before: weekday_profile used the mean. one crazy wednesday dragged the
# wednesday baseline up by ~430 rides, so normal wednesdays looked low and got
# flagged. the median doesnt care about one crazy day.

def weekday_profile(days):
    """Typical (median) rides for each weekday, 0 = Monday."""
    rides_by_weekday = {}
    for d in days:
        if d["rides"] is None:
            continue  # missing days are skipped, not counted as 0
        rides_by_weekday.setdefault(d["date"].weekday(), []).append(d["rides"])
    # a weekday with no data at all is just left out
    return {wd: statistics.median(r) for wd, r in rides_by_weekday.items()}


def robust_z(values):
    """How unusual each value is: 0.6745 * (x - median) / MAD.

    0.6745 makes the MAD line up with a standard deviation when the data is
    roughly normal, so 3.5 means about 3.5 'sigmas' (Iglewicz and Hoaglin).
    """
    present = [v for v in values if v is not None]
    if not present:
        return [None for _ in values]  # the AI said my version was fine but it crashed here
    med = statistics.median(present)
    mad = statistics.median([abs(v - med) for v in present])
    out = []
    for v in values:
        if v is None:
            out.append(None)
        elif mad == 0:
            out.append(0.0)  # everything identical, nothing is unusual
        else:
            out.append(0.6745 * (v - med) / mad)
    return out


def flag_anomalies(days, threshold=3.5):
    """Days whose rides are far from a typical day of the same weekday."""
    typical = weekday_profile(days)
    residuals = []
    for d in days:
        if d["rides"] is None:
            residuals.append(None)
        else:
            residuals.append(d["rides"] - typical[d["date"].weekday()])
    z = robust_z(residuals)
    flags = []
    for d, zi in zip(days, z):
        if zi is not None and abs(zi) > threshold:
            flags.append({"date": d["date"], "rides": d["rides"], "z": zi})
    return flags
# --- end of my part ---


def pearson(xs, ys):
    pairs = [(x, y) for x, y in zip(xs, ys) if x is not None and y is not None]
    n = len(pairs)
    if n < 3:
        return None
    mx = sum(p[0] for p in pairs) / n
    my = sum(p[1] for p in pairs) / n
    sxy = sum((x - mx) * (y - my) for x, y in pairs)
    sxx = sum((x - mx) ** 2 for x, _ in pairs)
    syy = sum((y - my) ** 2 for _, y in pairs)
    return sxy / math.sqrt(sxx * syy) if sxx and syy else None


def render_svg(days, avg, flags, width=900, height=280, pad=36):
    vals = [d["rides"] for d in days if d["rides"] is not None]
    top = max(vals) * 1.1
    n = len(days)

    def x(i):
        return pad + i * (width - 2 * pad) / max(1, n - 1)

    def y(v):
        return height - pad - v * (height - 2 * pad) / top

    bars = "".join(
        f'<rect x="{x(i) - 2:.1f}" y="{y(d["rides"]):.1f}" width="4" height="{height - pad - y(d["rides"]):.1f}" fill="#c9d6ea"/>'
        for i, d in enumerate(days) if d["rides"] is not None)
    pts = " ".join(f"{x(i):.1f},{y(a):.1f}" for i, a in enumerate(avg) if a is not None)
    line = f'<polyline points="{pts}" fill="none" stroke="#1f4e8c" stroke-width="2"/>'
    idx = {d["date"]: i for i, d in enumerate(days)}
    dots = "".join(f'<circle cx="{x(idx[f["date"]]):.1f}" cy="{y(f["rides"]):.1f}" r="5" fill="#b4441c"/>' for f in flags)
    return (f'<svg viewBox="0 0 {width} {height}" role="img" aria-label="Daily rides with 7-day average">'
            f"{bars}{line}{dots}</svg>")


def render_html(days, avg, flags, r_temp):
    total = sum(d["rides"] for d in days if d["rides"] is not None)
    missing = sum(1 for d in days if d["rides"] is None)
    rows = "".join(f"<tr><td>{f['date']}</td><td>{f['rides']}</td><td>{f['z']:+.1f}</td></tr>" for f in flags)
    r_txt = "n/a" if r_temp is None else f"{r_temp:.2f}"
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>RideWatch</title>
<style>body{{font:15px/1.5 system-ui,sans-serif;max-width:960px;margin:2em auto;padding:0 1em}}
.k{{display:inline-block;margin-right:2em}}.k b{{display:block;font-size:26px}}td,th{{padding:4px 12px;text-align:left}}</style></head>
<body><h1>RideWatch</h1>
<p>{html.escape(str(days[0]['date']))} to {html.escape(str(days[-1]['date']))}</p>
<div class="k"><b>{total:,}</b>rides</div><div class="k"><b>{len(flags)}</b>flagged days</div>
<div class="k"><b>{missing}</b>days without data</div><div class="k"><b>{r_txt}</b>rides vs temperature (r)</div>
{render_svg(days, avg, flags)}
<h2>Flagged days</h2><table><tr><th>Date</th><th>Rides</th><th>Robust z</th></tr>{rows}</table>
</body></html>"""


def main(argv=None):
    ap = argparse.ArgumentParser(description="RideWatch dashboard")
    ap.add_argument("--data", default="data/rides.csv")
    ap.add_argument("--out", default="dashboard.html")
    ap.add_argument("--threshold", type=float, default=3.5)
    ap.add_argument("--print", action="store_true", help="print the summary instead of writing HTML")
    args = ap.parse_args(argv)

    days = fill_calendar(load_rides(args.data))
    avg = rolling_mean([d["rides"] for d in days])
    flags = flag_anomalies(days, args.threshold)
    r_temp = pearson([d["temp"] for d in days], [d["rides"] for d in days])
    if args.print:
        print(f"{len(days)} days, {sum(1 for d in days if d['rides'] is None)} without data, r(temp, rides) = {r_temp:.2f}")
        for f in flags:
            print(f"  {f['date']}  {f['rides']:>5}  z={f['z']:+.1f}")
        return
    with open(args.out, "w", encoding="utf-8") as fh:
        fh.write(render_html(days, avg, flags, r_temp))
    print(f"Wrote {args.out}: {len(flags)} flagged days")


if __name__ == "__main__":
    main()
