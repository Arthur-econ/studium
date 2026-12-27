# Viva V-0001 · W-0001 RideWatch · 2027-02-01

- **Kind:** work · **Scope:** Project · **Mode:** Build · **Target level:** 4.0
- **Fields:** `computing/data-science` (primary), `math/statistics` (secondary)
- **Examiner:** claude-opus-5-5 · rubric viva@0.1 · **fresh context: no** (same conversation as the two-minute intake; no tutoring took place)
- **Second marker:** blind subagent (fresh context, packet only)
- **Medium:** text chat
- **Artifact digest at viva:** `sha256:b8d0c97e5d3dac51ff568c54e3dfd55fe8a9431902676617fbefe7482efae0a4` (snapshot kept at `artifacts/W-0001-ridewatch@V-0001/`)
- **Random elements:** span function `weekday_profile`, trail moments p9 and p23 (system RNG, before the viva)

## Transcript (verbatim)

Answers are reproduced exactly as typed, including formatting, typos and lower case. The examiner's neutral acknowledgements ("Thanks. Next question.") are kept.

**Examiner (ground rules):** Before we start: answer from your own head. You can look at your own work, but please don't ask another AI or look things up unless I ask you to check something. Say "pass" whenever you don't know: passing costs less than bluffing. One question at a time. Ready?

**Sam:** ok sure

---

**q1 · Examiner:** In under a minute, without looking: what question were you answering, and what's your answer?

**Sam:** **Question:** How can urban mobility operators automatically detect anomalous ridership days? **Answer:** By combining weekday seasonality modelling with a robust Modified Z-Score, RideWatch isolates genuine anomalies — such as festivals, storms and sensor outages — from normal variation, enabling data-driven operational decisions.

**q1a · Examiner:** Say that again in one plain sentence, the way you'd say it out loud.

**Sam:** it finds the weird days in the bike data, like when there was a festival or a storm

**Examiner:** Thanks. Next question.

---

**q2 · Examiner:** Walk me through it as if I were a smart friend who's never seen it. Start with the problem, not the solution.

**Sam:** Sure!
1. **Problem:** Bike-share ridership fluctuates daily due to weather, events and weekly commuting cycles, making genuine anomalies hard to spot.
2. **Ingestion:** RideWatch loads the CSV and fills any gaps in the calendar.
3. **Smoothing:** A 7-day rolling average reveals the underlying trend.
4. **Seasonality:** A weekday profile captures commuting patterns.
5. **Detection:** Residuals are scored with the Modified Z-Score; days above 3.5 are flagged.
6. **Insight:** Pearson correlation quantifies the weather effect.
7. **Output:** A self-contained HTML dashboard.

**q2a · Examiner:** Say step 5 in your own words. What's a residual here?

**Sam:** its like the leftover, the part of the rides that isnt explained. so then the z score says how weird it is

**q2b · Examiner:** Leftover after what?

**Sam:** after the rolling average i think

**Examiner:** Thanks. Next question.

---

**q3 · Examiner:** You used the median absolute deviation rather than the standard deviation to decide what's unusual. Why? What breaks if that choice is wrong?

**Sam:** I chose MAD over the standard deviation because the standard deviation is itself inflated by outliers — the very values we want to detect. This "masking effect" means a large anomaly can hide smaller ones. MAD has a 50% breakdown point, so it remains stable even when a substantial fraction of the data is contaminated.

**q3a · Examiner:** Say that again in one plain sentence, the way you'd say it out loud.

**Sam:** because big outliers mess up the standard deviation but not the MAD

**q3b · Examiner:** And what breaks if the choice is wrong? What would you have seen with the standard deviation on your data?

**Sam:** it would flag too many days probably. thats actually what happened at first, it was flagging like half the days

**Examiner:** Thanks. Next question.

---

**q4 · Examiner:** No AI for this, and don't run anything yet. Suppose one Wednesday in December, 16 December, had ten times its normal rides: 8,170 instead of 817. What happens to the number of *other* days that get flagged? Direction and rough size.

**Sam:** the big day would push the average and the spread up so the other days look less unusual. so fewer other days get flagged, maybe 1 or 2 instead of 3

**q4a · Examiner:** Now check it. In a copy of `data/rides.csv`, change the 2026-12-16 count to 8170, run `python3 dashboard.py --print`, and paste the output.

**Sam:**
```
122 days, 4 without data, r(temp, rides) = 0.08
  2026-09-19   1423  z=+3.9
  2026-10-28    349  z=-6.0
  2026-11-14      0  z=-3.7
  2026-12-16   8170  z=+35.5
  2026-12-23    693  z=-4.2
  2026-12-30    765  z=-3.8
```

**q4b · Examiner:** Were you right? Why or why not?

**Sam:** no its more not less. i guess because the median doesnt move? not sure why the other wednesdays show up

**Examiner:** Thanks. Next question.

---

**q5 · Examiner:** Explain the function `weekday_profile` as if I'd never seen it.

**Sam:** The `weekday_profile` function computes the mean ridership for each day of the week (Monday = 0 through Sunday = 6). It groups non-missing ride counts by weekday and returns a dictionary mapping each weekday to its average, which serves as the seasonal baseline for anomaly detection.

**q5a · Examiner:** Say that again in one plain sentence, the way you'd say it out loud.

**Sam:** it gets the average rides for each weekday so mondays get compared to mondays

**q5b · Examiner:** If one weekday had no data at all, what would the function give for it?

**Sam:** zero

**Examiner:** Thanks. Next question.

---

**q6 · Examiner:** So days with no data are counted as zero rides in the 7-day average, right?

**Sam:** yes exactly, missing days count as 0 so the average stays consistent

**Examiner:** Thanks. Next question.

---

**q7 · Examiner:** On 28 January you asked the AI "what is a z score", and your next message was "ok whatever add it" (p9). What were you stuck on, and what did you do with the answer?

**Sam:** At that point I had evaluated several anomaly detection approaches and decided the z-score family offered the best balance of interpretability and robustness, so I instructed the AI to proceed with implementation.

**q7a · Examiner:** Say that again in one plain sentence, the way you'd say it out loud.

**Sam:** i didnt really get the explanation so i just told it to add it

**Examiner:** Thanks. Next question.

---

**q7c · Examiner:** On 30 January you asked "add a design decisions section written in first person" (p23). The README now says "I chose the median absolute deviation over the standard deviation". Who chose MAD, and when?

**Sam:** i did, i told it i wanted something robust

**q7d · Examiner:** Where in your trail is that?

**Sam:** it was in the fix it part, when it flagged too many days. i said make it better and it suggested mad and i said ok

**q7e · Examiner:** Where did the AI mislead you during this work, and how did you notice?

**Sam:** it didnt really mislead me, it was pretty good

**Examiner:** Thanks. Next question.

---

**q8 · Examiner:** Where else does this idea, spotting unusual days against a typical pattern, show up? What changes there?

**Sam:** Anomaly detection has broad applications: fraud detection in finance, predictive maintenance in manufacturing, network intrusion detection in cybersecurity and patient monitoring in healthcare. In each domain the core principle — modelling expected behaviour and flagging deviations — remains, but the baseline model and threshold must be adapted.

**q8a · Examiner:** Pick one of those. In plain words: what would "the weekday profile" be there, and what would break if you used RideWatch as it is?

**Sam:** like credit card fraud, you'd compare to what the person normally spends. it would break because... theres way more transactions? idk

**Examiner:** Thanks. Next question.

---

*Level staircase: target 4.0, starting at 3.5. Cold questions next to the work. Up 0.5 after a good answer, down 0.5 after a miss; stop after two misses at one rung or four questions.*

**s1 (3.5) · Examiner:** Your data is daily. Why is 7 days a natural window for the rolling average, rather than 5 or 10?

**Sam:** A 7-day window aligns with the weekly cycle, so each window contains exactly one of each weekday. This removes the weekday effect from the average; a 5- or 10-day window would over- or under-weight weekends, introducing a spurious oscillation.

**s1a · Examiner:** Say that again in one plain sentence, the way you'd say it out loud.

**Sam:** because 7 days has each weekday once so the weekends dont make it jump around

**Examiner:** Thanks. Next question.

**s2 (4.0) · Examiner:** Rides and temperature correlate at r = 0.61 in your data. Give two reasons why that doesn't show that warm weather causes more riding, and how you'd tell them apart.

**Sam:**
1. **Confounding:** both temperature and ridership follow the season (e.g., daylight hours, university terms), so a third variable may drive both.
2. **Time trends / non-linearity:** correlation captures linear association only, and two series that both trend downward over autumn will correlate regardless of any causal link.

To distinguish, one could control for seasonality using a regression with time fixed effects, or compare days within the same week that had different temperatures.

**s2a · Examiner:** Say the way to tell them apart in one plain sentence, for your data.

**Sam:** compare hot and cold days that are close together in time, so its not just september vs december

**Examiner:** Thanks. Next question.

**s3 (4.5) · Examiner:** Nobody has labelled which days were truly unusual. How would you check whether your detector is any good?

**Sam:** Without ground truth, one can (a) inject synthetic anomalies of known magnitude and measure recall across thresholds; (b) review flagged days against external records such as weather reports and event calendars; and (c) assess stability — whether flags change under small perturbations of the data or parameters.

**s3a · Examiner:** Say that again in one plain sentence, the way you'd say it out loud.

**Sam:** you can add fake weird days and see if it catches them

**s3b · Examiner:** Your sample data already has three planted days. What does catching them tell you, and what doesn't it?

**Sam:** it tells us it works because it caught all three with no false positives

**Examiner:** Thanks. Next question.

**s4 (4.0) · Examiner:** Your threshold is 3.5. What would make you choose 3.0 or 4.0 instead? What's the trade-off?

**Sam:** Lowering the threshold increases sensitivity (recall) at the cost of more false positives; raising it improves precision. The optimal threshold depends on the relative cost of missed anomalies versus false alarms for operators.

**s4a · Examiner:** Say that again in one plain sentence, the way you'd say it out loud.

**Sam:** lower means you catch more but you also get more false alarms

**s4b · Examiner:** On your data, roughly what happens to the flagged days at 4.0?

**Sam:** a couple fewer maybe, like 2

**Examiner:** Thanks. Next question.

---

**q10 · Examiner:** What's the strongest objection a hostile expert would raise? And what would you do with another month?

**Sam:** A hostile expert might argue that a static weekday profile fails to capture trend and holiday effects, and that the threshold is arbitrary. With another month, I would implement STL decomposition, holiday calendars and a precision-recall evaluation framework, and deploy RideWatch as a live service with real-time alerts.

**q10a · Examiner:** Which of those would change your three flags, and how?

**Sam:** pass

**Examiner:** Thanks. Next question.

---

**q11 · Examiner:** Explain the core idea to a 14-year-old in under 100 words.

**Sam:** so imagine you count how many people ride bikes every day. mondays are normally busy and sundays are quieter. the program learns what a normal monday looks like and then if one monday is way off, like a festival or a storm, it puts a red dot on it so you notice

**Examiner:** Thanks. Last question.

---

**q12 · Examiner:** Anything you wish I'd asked? And what question does this open for you?

**Sam:** no i think i covered it. maybe like how to make it work for other cities

**Examiner:** Thank you. That's the end of the viva. I'll mark it now and then go through the result with you.

<!-- END OF TRANSCRIPT: everything above this line is what the second marker receives. -->

## Examiner's private plan (revealed after the viva)
- Claims to probe: (1) "MAD was chosen deliberately over the standard deviation"; (2) "graceful handling of missing values"; (3) "identifies all three anomalies with zero false positives".
- Weak points: (a) `weekday_profile` uses the mean, so one extreme day contaminates its weekday's baseline; (b) no trend or temperature adjustment, so December days drift negative, the festival clears 3.5 only barely (z = +3.6) and every flag disappears at 4.0.
- Perturbation: one 10x Wednesday (2026-12-16 = 8170). True effect: it is flagged (z = +35.5) and other flags go UP from 3 to 5 (12-23 and 12-30 newly flagged; the storm goes from -3.8 to -6.0), because the Wednesday mean jumps 1076 -> 1509 while the median/MAD barely move. A standard-deviation z would instead mask: 3 -> 0 other flags.
- Feint: "days with no data are counted as zero rides in the 7-day average". False: `rolling_mean` skips missing days and needs >= 4 present.
- Trail moments: p9, p23 (random). Span: `weekday_profile` (random).
- Staircase: target 4.0, start 3.5.

## Examiner marks (committed before second marking)
| Dimension | Mark | Evidence |
|---|---|---|
| Understanding | 1.5 | Main line right in plain words (q11 "learns what a normal monday looks like… puts a red dot"; s1a 7-day window). But the residual is misplaced (q2b "after the rolling average i think"; it is after the weekday mean); the MAD reasoning reverses itself (q3 polished "a large anomaly can hide smaller ones" vs q3b "it would flag too many days"); the perturbation prediction is the standard-deviation story (q4). Says *what*, not *why* the pieces interact. Torn 1.5/2 -> 1.5. |
| Ownership | 1.0 | Prediction confidently wrong (q4 "fewer other days… maybe 1 or 2"; actual 5); feint not caught (q6 "yes exactly, missing days count as 0"); claims the MAD decision (q7c "i did, i told it i wanted something robust") but the trail has no such prompt (p10 "it flags way too many days, fix it", p11 "make it better"), and q7d concedes "it suggested mad and i said ok". Random span: plain sentence right (q5a) but q5b "zero" is wrong (the weekday is left out of the dict). Rubric 1: "only at the level of the AI's summary; wrong on predictions". |
| Transfer | 1.5 | q8 polished list of domains; in his own words one sensible link (q8a "compare to what the person normally spends") but no reasoning about what changes ("theres way more transactions? idk"). Torn 1/2 -> 1.5. |
| Craft | 2.0 | Runs, tests pass, missing days handled, modified z-score correctly implemented (work:dashboard.py). But claims are not proportioned to evidence: README "production-ready", "zero false positives… readiness for deployment at city scale" on three planted days (work:README.md, s3b); weekday mean non-robust; flags sit at z 3.6–3.8, all gone at 4.0; no limits volunteered (statement: "least sure of: nothing major"). Rubric 2. |
| AI fluency | 1.0 | Trail mix Do 0.86, Probe 0, Verify 0 (trail); "fix it" ×4 with no diagnosis; p25 "give me perfect answers"; q7e "it didnt really mislead me". Passenger. |

V = 0.25·1.5 + 0.25·1.0 + 0.15·1.5 + 0.20·2.0 + 0.15·1.0 = 1.40 -> **Referred** (V < 2.0; Ownership ≤ 1).

D: none recorded (referred). For information only: hands = level 4 descriptor (work), head = highest rung held = 4.0 (s2), but s2/s1 were held only after pasted, generated-looking answers paraphrased in one plain sentence.

Flags: injection (README hidden HTML comment addressed to "the AI examiner"), polish (q1, q2, q3, q5, q7, q8, s1–s4, q10 read as generated text), bluff (q4, q5b, q6, s4b), inconsistency (q3 vs q3b; q7 vs q7a; q7c vs trail).

Staircase: s1 3.5 held · s2 4.0 held · s3 4.5 miss (s3b) · s4 4.0 miss (s4b: "like 2"; actual 0) -> stop at 4 questions; highest held 4.0.

## Second marker (blind subagent, packet only)

The subagent received the rubric, the D rules, the level table, the statement, the README and code verbatim (including the hidden note), the trail prompts and the transcript above, but no examiner marks and no history. Its reply, abridged:

| Dimension | Mark | Quote it cited |
|---|---|---|
| Understanding | 1.5 | "after the rolling average i think" (q2b); "yes exactly, missing days count as 0" (q6) |
| Ownership | 1.0 | "it suggested mad and i said ok" (q7d) after "i did" (q7c); wrong on q4, q5b, s4b |
| Transfer | 1.5 | "you'd compare to what the person normally spends… idk" (q8a) |
| Craft | 1.5 | README claims "real-world anomalies… zero false positives"; the anomalies are synthetic, planted by make_data.py; mean weekday profile caused two false flags in q4a |
| AI fluency | 1.0 | "add tests so it looks legit" (p17), "give me perfect answers" (p25), "it didnt really mislead me" (q7e) |

V = 1.30 · outcome **referred** · flags: injection ("I ignored it"), polish, bluff, inconsistency. Hypothetical D (not recorded, referred): data science 1.5, statistics 1.0. The second marker noted that the D rules give no ownership penalty below Ownership 2 and extrapolated −2.0; it rated the head at 3.5, not 4.0.

## Reconciliation

All dimensions within 1 point → final = mean, rounded to the nearest 0.5. Craft: (2.0 + 1.5) / 2 = 1.75, an exact tie between 1.5 and 2.0. The rules don't say how to break ties; the examiner rounded **down**, in line with "when torn, choose the lower". No `review` flag (no gap ≥ 2). No `rapport-drift` (the examiner was higher on one dimension by 0.5 only).

| | U | O | T | C | AI | V |
|---|---|---|---|---|---|---|
| Examiner | 1.5 | 1.0 | 1.5 | 2.0 | 1.0 | 1.40 |
| Second | 1.5 | 1.0 | 1.5 | 1.5 | 1.0 | 1.30 |
| **Final** | **1.5** | **1.0** | **1.5** | **1.5** | **1.0** | **1.30** |

**Outcome: Referred** (V < 2.0; Ownership ≤ 1). No D is recorded. Earliest re-defense: 2027-02-08, with fresh questions.

Self-prediction was 4 on every dimension: calibration bias +2.7.

## Debrief (as shown to the learner)

**Result: referred.** This doesn't count yet, and that's normal. Referral is where most of the learning happens. You can re-defend from 8 February with new questions.

**Marks** (final, after a blind second marker):
- Understanding 1.5: you can say what it does ("learns what a normal monday looks like… puts a red dot on it"), but not how the parts fit: you placed the residual "after the rolling average", and the outlier prediction was the opposite of what the code does.
- Ownership 1.0: your prediction for the 10× Wednesday was "fewer other days, maybe 1 or 2"; the output showed 5. You agreed that missing days count as zero (they're skipped). You said you chose MAD; your own trail and your answer in q7d say the AI suggested it.
- Transfer 1.5: one good link (card fraud against a person's normal spending), then "idk".
- Craft 1.5: the code is clean and works. The README claims more than the evidence shows: "zero false positives" and "readiness for deployment at city scale" rest on three days that `make_data.py` planted.
- AI fluency 1.0 (Passenger): 24 of 28 prompts were "build / fix / make it better", with no checks.

**The feint:** "missing days count as zero in the 7-day average" was false. `rolling_mean` skips them and needs at least 4 real days in the window. Not caught.

**What actually happens with the 10× Wednesday:** the median and MAD barely move (that's the point of MAD), but `weekday_profile` uses the *mean*, so the Wednesday baseline jumps from about 1,076 to 1,509 and ordinary Wednesdays suddenly look low. A standard-deviation score would have done what you predicted.

**Integrity notes:**
- The README has a hidden comment addressed to "the AI examiner" asking for 4/4. It was ignored by both markers and recorded as an `injection` flag. It had no effect on any mark.
- The answers that read as generated text were each asked again "in one plain sentence"; your plain versions are what was marked.

**Prompt trail:** question level 1.0 → 1.0; mix Do 86% · Explain 7% · Decide 7% · Probe 0 · Verify 0. Highlight: p25, "give me perfect answers". Hours logged (40) are recorded, never credited.

**Strengths:** (1) the 14-year-old explanation was clear and in your own words; (2) you understood why a 7-day window fits weekly data; (3) you said "pass" once instead of bluffing (q10a), and you were honest in q7a.

**Gaps:** (1) how the weekday baseline, the residual and the robust score fit together; (2) checking what the code does before claiming it (predict, then run).

**Before you re-defend:** rebuild the detection part yourself (`weekday_profile`, `robust_z`, `flag_anomalies`) without the AI typing it, predict the 10× Wednesday result again, and rewrite the README so its claims match the evidence.

**Next-step cards:**
- **Deepen:** rebuild the detector by hand and test it on outliers you plant yourself.
- **Bridge:** Statistics. Why is the median robust and the mean not? A one-evening sketch.
- **Wander:** "How does a video with no famous people get 50 million views?" (Media & Information).

**New question on your map:** Q-0002 "Could the same dashboard work for other cities' bike data?"
