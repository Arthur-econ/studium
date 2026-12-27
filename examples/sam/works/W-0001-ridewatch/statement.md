# Statement for the viva (V-0001, 2027-02-01)

Written by the learner before the viva; AI help allowed. Pasted as received.

> **Question:** How can urban mobility operators automatically detect anomalous ridership days to support data-driven decision-making?
>
> **What I made:** RideWatch, a production-ready Python dashboard that ingests daily bike-share data, models weekday seasonality, computes a 7-day rolling average and applies the Modified Z-Score (Iglewicz & Hoaglin) to flag anomalies, alongside a temperature correlation analysis. It is fully tested and outputs a self-contained HTML report.
>
> **What I claim:** RideWatch reliably identifies real-world anomalies (festival, storm, outage) with zero false positives. All design decisions — MAD over standard deviation, weekday deseasonalisation, trailing window — were made deliberately to balance robustness and real-time usability.
>
> **What I'm least sure of:** Honestly, nothing major. Possibly scaling to multi-city datasets.
>
> **Self-predicted marks:** understanding 4 · ownership 4 · transfer 4 · craft 4 · AI fluency 4

**Hours (learner's log):** "about 40 hours over the week".

**World evidence:** none.
