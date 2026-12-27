# Statement for the re-defense (V-0002, 2027-02-12)

Written by the learner; he says no AI this time. Pasted as received.

> **Question:** can a simple program spot the unusual days in daily bike-share counts, and why does it flag the days it does?
>
> **What I made:** RideWatch, same project as V-0001. After the referral I rewrote the detection part myself: the weekday baseline now uses the median instead of the mean, and I rewrote robust_z and flag_anomalies and wrote 4 tests. The chart, the html, the csv loader, the correlation and make_data.py are still the AI's code.
>
> **What I claim:** it flags the three planted days in the synthetic data, and one extreme day doesn't make ordinary days of the same weekday look unusual anymore. I can explain how it decides.
>
> **What I'm least sure of:** the trend. Cold December pushes residuals down and makes the MAD bigger. I don't know the right way to remove the trend without eating real anomalies. Also I couldn't rewrite the chart code.
>
> **Self-predicted marks:** understanding 3 · ownership 3 · transfer 2 · craft 3 · AI fluency 2.5

**Hours (learner's log):** "maybe 12 more hours" (total logged: 52).

**Artifact:** `artifacts/W-0001-ridewatch/` · digest at viva `sha256:69a7f4aaf203138181c5e3ed779b9679c4d2f87e92483471a30587dbca130e1b`

**World evidence:** none.
