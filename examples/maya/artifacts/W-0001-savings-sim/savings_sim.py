"""
Savings simulator: is it worth saving a small amount early?

Compares putting money away once at different ages and leaving it until 67.
  1. Fixed return: the same % every single year.
  2. Random years: each year's return is drawn at random (good and bad years),
     run many times, so we can see the middle result and the bad cases.
Everything is also shown in "today's euros" (after inflation).

Run it with:   python3 savings_sim.py
Change the numbers in the SETTINGS block and run it again.
"""

import random
import statistics

# ---------------- SETTINGS (change these) ----------------
RATE = 0.07          # average yearly return (7% = rough long-run stock index average, before inflation)
VOLATILITY = 0.16    # how big the ups and downs are (typical year is about 7% plus or minus 16%)
INFLATION = 0.02     # prices go up 2% a year, so money is worth less later
RETIRE_AGE = 67      # money stays invested until this age
RUNS = 1000          # how many random "lives" to simulate
SEED = 42            # makes the random results the same every time you run it

# (starting age, amount put in once)
SCENARIOS = [
    (18, 300),
    (20, 1000),
    (28, 300),
    (40, 3000),
]
# ----------------------------------------------------------


def grow_fixed(amount, start_age, rate=RATE):
    """Grow the money by the same rate every year until RETIRE_AGE."""
    money = amount
    # range(start_age, RETIRE_AGE) counts start_age, start_age+1, ... up to RETIRE_AGE - 1
    # so from 20 to 67 that's 47 years of growth
    for year in range(start_age, RETIRE_AGE):
        money = money * (1 + rate)
    return money


def grow_random(amount, start_age, rng):
    """Same as grow_fixed, but every year gets a random return."""
    money = amount
    for year in range(start_age, RETIRE_AGE):
        # random.gauss picks a number from a bell curve:
        # most years land near RATE, some much higher, some negative
        yearly_return = rng.gauss(RATE, VOLATILITY)
        money = money * (1 + yearly_return)
    return money


def todays_euros(money, years):
    """Turn future euros into what they would buy today."""
    return money / (1 + INFLATION) ** years


def percentile(values, p):
    """The value below which p% of the results fall (10 -> the worst 10%)."""
    ordered = sorted(values)
    index = int(len(ordered) * p / 100)
    return ordered[min(index, len(ordered) - 1)]


def euros(x):
    return f"{x:>10,.0f}"


def main():
    rng = random.Random(SEED)
    print(f"Savings simulator: {RATE:.1%} average return, {INFLATION:.1%} inflation, money stays in until {RETIRE_AGE}\n")

    print("FIXED RETURN (same % every year)")
    print("  start  put in  years      at 67   at 67 in today's euros")
    for start_age, amount in SCENARIOS:
        years = RETIRE_AGE - start_age
        final = grow_fixed(amount, start_age)
        # "today's euros" = what it buys at 18 (today), so we count inflation from age 18
        real = todays_euros(final, RETIRE_AGE - 18)
        print(f"  {start_age:>5}  {amount:>6}  {years:>5} {euros(final)} {euros(real)}")

    print(f"\nRANDOM YEARS ({RUNS} simulated lives, ups and downs of {VOLATILITY:.0%})")
    print("  start  put in      median   worst 10%    best 10%")
    for start_age, amount in SCENARIOS:
        results = [grow_random(amount, start_age, rng) for _ in range(RUNS)]
        print(f"  {start_age:>5}  {amount:>6} {euros(statistics.median(results))}  "
              f"{euros(percentile(results, 10))}  {euros(percentile(results, 90))}")

    print("\nNote: the median is lower than the fixed-return number because bad years hurt more")
    print("than good years help (lose 50% and you need +100% to get back).")


if __name__ == "__main__":
    main()
