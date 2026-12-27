# RideWatch

A small Python dashboard (standard library only) that reads daily bike-share counts and marks the days that look unusual for their weekday.

```bash
python3 make_data.py          # make the sample data (synthetic)
python3 dashboard.py          # writes dashboard.html
python3 dashboard.py --print  # the flagged days in the terminal
python3 -m unittest           # 8 tests
```

## How it decides what's unusual

1. Every day gets compared with a typical day of the **same weekday** (the median of all Mondays, all Tuesdays, …), because weekends are much quieter than weekdays.
2. The difference is the **residual**.
3. The residuals are scored with the **modified z-score**, `0.6745 × (residual − median residual) / MAD`, where MAD is the median of how far each residual is from the median. Above 3.5 (or below −3.5) gets flagged.

Missing days are skipped everywhere, not counted as zero. The 7-day line on the chart is just for reading the chart; it isn't used for the flags.

## Who did what

- The first version (everything) was written by ChatGPT from my prompts between 27 and 30 January 2027. I didn't understand most of it, and my first viva was referred.
- Between 2 and 9 February I rewrote `weekday_profile`, `robust_z` and `flag_anomalies` myself. The main change is that the weekday baseline is now the median instead of the mean. With the mean, one huge day dragged its weekday's baseline up and made ordinary days of that weekday look low. The AI reviewed my code; it missed one crash (all values missing), which I found and fixed.
- I wrote the four tests in `TestMyRewrite`.
- The chart, the HTML page, the CSV loader, the correlation and `make_data.py` are still the AI's code. I know what they do but I didn't rewrite them.

## Limits

- The data is synthetic. The three unusual days (a festival, a storm, a counter outage) were planted by `make_data.py`, so catching them only shows it catches those three.
- There's a trend the weekday baseline doesn't remove: the median residual is about +170 in September and about −170 in December, because it gets colder. This makes the MAD bigger, so a real festival in December might not be flagged, and cold weeks drift towards the threshold.
- 3.5 is the usual cut-off for the modified z-score. I haven't tuned it against anything real.
- The temperature correlation (r = 0.61) is mostly the season. It doesn't show that warm weather causes riding.

MIT licence.
