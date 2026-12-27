# W-0001 · Statement (written by Daniel, 2027-02-07; AI used to shorten it)

**Question.** Do simple macro overlays improve PD calibration in a downturn when the model only had one downturn to learn from?

**What I made.** A 6-page research note and a Python simulation (24 years, 5,000 borrowers a year, 200 replications, two data-generating processes, two kinds of second downturn). Posted on my blog and LinkedIn on 5 February.

**What I claim.** (1) If the next downturn has the same driver as the last, any of the three common overlays fixes most of the under-prediction, but with a wide range (roughly 0.66 to 1.6 of observed defaults). (2) If the next downturn is credit-led, overlays don't help at all and the scalar one is slightly worse than nothing. (3) The form of the overlay barely matters; the choice of driver does. (4) AUC and Brier can't see any of this.

**What I'm least sure of.** Whether a practitioner will accept a synthetic study at all, since Finding 2 is partly built in by my design. And whether my uncertainty range is the right one (spread over simulated histories, not a bootstrap).

**Self-predicted marks (0–4).** Understanding 4 · Ownership 4 · Transfer 3 · Craft 3.5 · AI fluency 3
