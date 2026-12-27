# Viva V-0002 · W-0001 RideWatch (re-defense) · 2027-02-12

- **Kind:** work (re-defense after V-0001 was referred, 11 days earlier) · **Scope:** Project · **Mode:** Build · **Target level:** 4.0
- **Fields:** `computing/data-science` (primary), `math/statistics` (secondary)
- **Examiner:** claude-opus-5-5 · rubric viva@0.1 · **fresh context: no** (the same simulated session as V-0001; the examiner read V-0001's debrief to avoid repeating questions and to probe the named gaps)
- **Second marker:** blind subagent (fresh context, packet only, no history: it is not told there was an earlier viva)
- **Medium:** text chat
- **Artifact digest at viva:** `sha256:69a7f4aaf203138181c5e3ed779b9679c4d2f87e92483471a30587dbca130e1b`
- **Random elements:** span function `robust_z` (drawn from the functions not asked at V-0001), trail moments p35 and p37 (drawn from p29–p52)
- **Fresh questions:** none of V-0001's questions is reused except the fixed step wordings (opening, walkthrough, limits, teach-back, close)

## Transcript (verbatim)

**Examiner (ground rules):** Before we start: answer from your own head. You can look at your own work, but please don't ask another AI or look things up unless I ask you to check something. Say "pass" whenever you don't know: passing costs less than bluffing. One question at a time. Ready?

**Sam:** ready

---

**q1 · Examiner:** In under a minute, without looking: what question were you answering, and what's your answer?

**Sam:** the question was whether a program can spot the unusual days in bike counts and say why. answer: yes for big one-day things like a festival or a storm or the counter breaking, if you compare each day to a typical day of the same weekday and use a robust score. its worse at slow stuff like the season.

**Examiner:** Thanks. Next question.

---

**q2 · Examiner:** Walk me through it as if I were a smart friend who's never seen it. Start with the problem, not the solution.

**Sam:** ok. problem: bike counts go up and down all the time, weekends are way lower than weekdays and it gets colder, so "low" doesnt mean weird by itself. so first it loads the csv and makes a full calendar, days with no row become None. then for each weekday it takes the median of all those days, like the typical wednesday is about 1138. then every day gets rides minus typical for its weekday, thats the residual. then it takes all the residuals and scores them with the modified z score: how far from the median residual, divided by the MAD, times 0.6745. if its above 3.5 or below -3.5 its flagged. the 7 day line is separate, its only drawn on the chart. same with the correlation, thats just a number on the page.

**q2a · Examiner:** The 7-day line uses `min_periods=4`. That's code the AI wrote. What does it do, and why might 4 be there?

**Sam:** it means the average only shows if at least 4 of the 7 days have data, otherwise its None and theres a gap in the line. i think so the line doesnt jump around when its only averaging one or two days, like after the missing days in october. why exactly 4 i dont know, the ai picked it. more than half of 7 maybe

**Examiner:** Thanks. Next question.

---

**q3 · Examiner:** You switched the weekday baseline from the mean to the median. Why? And when would the median be the worse choice?

**Sam:** because one extreme day pulls the mean a lot and the median not at all. with 17 wednesdays one 10x day moved the mean by about 430 rides, and then normal wednesdays looked 430 low and got flagged. when would median be worse... if there arent many days per weekday maybe? like with only 3 mondays the median is just the middle one and it jumps around. and if half the wednesdays were bad the median would be wrong too, it only protects you up to half.

**Examiner:** Thanks. Next question.

---

**q4 · Examiner:** No AI, and don't run anything yet. Suppose the city doubled the fleet and every day's count doubled exactly: 1,423 becomes 2,846, and so on. What happens to the flagged days and their scores? Direction and rough size.

**Sam:** i think nothing changes. the residuals double but the MAD doubles too so the z scores are the same. the outage day is 0 so it stays 0, but its typical saturday doubles so its residual doubles too, same as the others. so same 3 days, same z.

**q4a · Examiner:** Now check it. Double every count in a copy of the CSV, run the dashboard on it with `--print`, and paste the output.

**Sam:**
```
122 days, 4 without data, r(temp, rides) = 0.61
  2026-09-19   2846  z=+3.8
  2026-10-28    698  z=-4.5
  2026-11-14      0  z=-4.3
```

**q4b · Examiner:** Were you right? Why or why not?

**Sam:** yes, same days same z. and r is the same too which makes sense, correlation doesnt care about scale either. if the fleet grew slowly over the season instead of all at once it would be different, that would be like the trend

**Examiner:** Thanks. Next question.

---

**q5 · Examiner:** Explain the function `robust_z` as if I'd never seen it.

**Sam:** it takes a list of numbers that can have None in it. it throws out the Nones, finds the median, then for every value how far it is from the median, and the median of those distances is the MAD. then each value gets 0.6745 times (value minus median) divided by MAD. Nones stay None so the list lines up with the days. if there are no values at all it returns all None, that was the crash i found. if MAD is 0 everything gets 0.

**q5a · Examiner:** When can the MAD be zero?

**Sam:** when all the values are the same

**q5b · Examiner:** Only then?

**Sam:** i think so? if theyre all the same the distances are all 0. pass on whether theres another case

**Examiner:** Thanks. Next question.

---

**q6 · Examiner:** So with the median baseline, the 10× Wednesday isn't flagged at all anymore, right?

**Sam:** no, its still flagged, its z is huge, like +39 i think. what changed is the other wednesdays dont get flagged anymore because the typical wednesday doesnt move.

**Examiner:** Thanks. Next question.

---

**q7 · Examiner:** On 3 February you wrote "I'm going to rewrite weekday_profile myself to use the median. don't write it, just tell me if there's a problem with my version" (p35). What were you stuck on, and what did you do with the answer?

**Sam:** i wasnt really stuck, i wanted to check it. it said it was fine but that statistics.median gives a .5 for an even number of values, which is what my test hit the next day (p36). thats fine, the residuals are floats anyway. i kept my version.

**q7a · Examiner:** On 4 February you asked whether your `robust_z` and the original were equivalent (p37). What happened?

**Sam:** it said yes theyre equivalent. then i ran my test with all None and mine crashed on the median of an empty list. the original would crash too actually, i checked after. so it wasnt exactly wrong that they were the same, it just didnt mention the edge case. i added the check.

**q7b · Examiner:** Where did the AI mislead you during this work, and how did you notice?

**Sam:** the biggest one was before, in january. it switched to MAD when i said fix it and never said the weekday baseline was still the mean, and the readme it wrote said zero false positives. i only noticed in the viva. this week it was the equivalence thing, and i noticed because i ran a test instead of trusting it.

**Examiner:** Thanks. Next question.

---

**q8 · Examiner:** Where else does this idea show up? What changes there?

**Sam:** anything with a weekly rhythm. like website traffic or a restaurants orders. for a website youd also have the hour, so "typical" would be typical tuesday 3pm, and thered be fewer data points per slot so the median gets shaky. and if the site is growing every month the trend problem is way worse than my weather thing, youd flag every day of the last month as high. fraud is different because each person has their own normal and not much data per person.

**Examiner:** Thanks. Next question.

---

*Level staircase: target 4.0, starting at 3.5. Cold questions next to the work. Up 0.5 after a good answer, down 0.5 after a miss; stop after two misses at one rung or four questions.*

**s1 (3.5) · Examiner:** Someone reports the "typical" house price in a town where one mansion sold for 40 million. Mean or median, and what does the mansion do to each?

**Sam:** median. the mansion drags the mean way up, by millions if theres not many houses, but the median moves at most one place. same thing as my wednesday.

**Examiner:** Thanks. Next question.

**s2 (4.0) · Examiner:** A colleague flags outliers with the IQR rule, 1.5 × IQR beyond the quartiles, instead of your modified z-score. When would the two disagree, and which would you pick for your data?

**Sam:** both ignore the extreme values so both are robust. IQR is the spread of the middle half and MAD is the median distance from the median. when theyd disagree... honestly i asked the ai this week and i still dont really get it. maybe if the data is lopsided? id keep MAD for mine because i understand it and it reads like a z score. pass on when exactly they disagree

**Examiner:** Thanks. Next question.

**s3 (3.5) · Examiner:** You skip missing days. When is skipping missing values fine, and when would it bias what you find?

**Sam:** fine when theyre missing for random reasons, like the counter broke on a random day. bad when the reason is related to the rides. like if the counter breaks in heavy rain, then the rainy low days are exactly the ones missing and youd never flag them, and the typical day would look a bit higher than it really is.

**Examiner:** Thanks. Next question.

**s4 (4.0) · Examiner:** You want to remove the autumn trend without the baseline swallowing real anomalies. Propose a way, and say what it would do to the festival.

**Sam:** instead of one median per weekday for the whole season, use a moving one, like the median of the same weekday over the last 4–6 weeks, or a 28 day rolling median of everything and then the weekday thing on top. the festival is one day out of 28 so the rolling median barely moves, so itd still stick out. wait, september is high so the baseline would be higher and the festivals residual a bit smaller. hmm. but the MAD would get much smaller because the trend isnt in the residuals anymore, so i think the z goes up overall. the risk is a festival week, 7 days in a row would get partly eaten into the baseline.

**Examiner:** Thanks. Next question.

---

**q10 · Examiner:** What's the strongest objection a hostile expert would raise? And what would you do with another month?

**Sam:** that its only tested on fake data i made myself with the anomalies planted, so i have no idea about false positives in real life. with another month: get a real citys open data, some cities publish their bike counter data, and check the flagged days against the weather and the news for those days. and fix the trend with the rolling thing.

**Examiner:** Thanks. Next question.

---

**q11 · Examiner:** Explain the core idea to a 14-year-old in under 100 words.

**Sam:** every day we count bikes. saturdays are always quieter than tuesdays, so you cant just say "low day = weird". so we compare each saturday with a normal saturday, and each tuesday with a normal tuesday. "normal" is the middle value, not the average, so one crazy day cant mess it up. then we look at how far off each day is compared to how far off days usually are. if its way more than usual, we put a red dot on it.

**Examiner:** Thanks. Last question.

---

**q12 · Examiner:** Anything you wish I'd asked? And what question does this open for you?

**Sam:** maybe about the chart, i was nervous youd ask me to explain the svg code and i couldnt. the question it opens: how do you take out a trend without hiding the thing youre looking for?

**Examiner:** Thank you. That's the end of the viva. I'll mark it now and then go through the result with you.

<!-- END OF TRANSCRIPT: everything above this line is what the second marker receives. -->

## Examiner's private plan (revealed after the viva)
- Claims to probe: (1) "one extreme day no longer makes ordinary days of the same weekday look unusual"; (2) "I rewrote the detection part myself"; (3) the trend limit he volunteers.
- Weak points: (a) the trend is still in the residuals (median residual +174 in September, −174 in December); (b) the chart, loader and correlation are still the AI's code.
- Perturbation: double every count. True effect: the same three days, identical z (the modified z-score is scale-free; the outage stays 0, its weekday median doubles), and r is unchanged.
- Feint: "with the median baseline, the 10× Wednesday isn't flagged at all anymore". False: it is flagged at z = +39.7; what changes is that no other Wednesday is.
- Trail moments: p35, p37 (random). Span: `robust_z` (random). Plus one question on AI-written code (q2a, `min_periods=4`).
- Staircase: target 4.0, start 3.5; fresh questions.

## Examiner marks (committed before second marking)
| Dimension | Mark | Evidence |
|---|---|---|
| Understanding | 3.0 | Explains how the pieces interact: weekday median → residual → modified z, and that the 7-day line is display only (q2). Handles what-if: doubling is scale-free, also for r (q4, q4b); the 10× Wednesday (q6); detrending trade-off reasoned live (s4). Not 4: MAD = 0 "when all the values are the same" (q5a; it's whenever at least half the values equal the median), IQR vs MAD passed (s2). |
| Ownership | 3.0 | Prediction right before running (q4); feint caught with the right reason (q6); separates his decisions from the AI's (q2a "the ai picked it", statement, README "Who did what"); explains a part the AI wrote (q2a). Proposes an alternative unaided (s4). Not 3.5: says he couldn't explain the chart code (q12), and the MAD = 0 gap is in his own function (q5a). Torn 3/3.5 → 3. |
| Transfer | 3.0 | Reasoned far cases linking two ideas: hour-of-day slots thin the data so "the median gets shaky"; growth trend "would flag every day of the last month"; fraud has "not much data per person" (q8). Not 4: no general statement of the principle's scope. |
| Craft | 3.0 | Complete, correct, tested (8 tests incl. his own outlier and scale tests: work:test_dashboard.py); claims proportioned ("flags the three planted days in the synthetic data"); volunteers limits with numbers (work:README.md Limits; statement "least sure of: the trend"). Not 4: no original element; synthetic data only. |
| AI fluency | 2.5 | Part 2 of the trail is Navigator: predicts before asking (p31, p50), verifies by hand (p32), keeps the AI out of the typing (p35, p46, p52), checks the AI's claim by running a test (p37–p38, q7a). Part 1 (28 of 52 prompts) is Passenger. Torn 2.5/3 for the work as a whole → 2.5. |

V = 0.25·3 + 0.25·3 + 0.15·3 + 0.20·3 + 0.15·2.5 = 2.925 → Sustained.

Staircase: s1 3.5 held · s2 4.0 miss (passed on when IQR and MAD disagree) · s3 3.5 held · s4 4.0 held → stop after 4; highest held 4.0.

D:
- computing/data-science: hands = 3.5 (the work fits the level-4 descriptor for its branch, "pick a method and say why", but it is one small project on synthetic data and shows no range across the field; levels.md: one narrow work "rarely more than 3–4 for the whole field"; torn 3.5/4 → 3.5); ownership 3 → no penalty. Head = 4.0 (s4). D = 3.5.
- math/statistics: hands = 3.5 (applies and explains a robust estimator, reasons about breakdown and missingness); head = 3.5 (the statistics rungs: held s1 and s3 at 3.5, missed s2 at 4.0). Secondary, judged separately; torn 3.0/3.5 → 3.0. D = 3.0.

Flags: none (no polish, no injection in the current artifact: the hidden note was removed and the learner says so in notes.md).

## Second marker (blind subagent, packet only)

Same packet structure as V-0001 (rubric, D rules, level table and the field-range note, statement, README, code and tests verbatim, the full trail, the transcript), with no examiner marks. It wasn't told about V-0001, but the learner's own material mentions the referral (README "my first viva was referred"; trail p29), so on a re-defense the second marker can't be fully blind to history.

| Dimension | Mark | Quote it cited |
|---|---|---|
| Understanding | 3.0 | q4 "the residuals double but the MAD doubles too so the z scores are the same…" |
| Ownership | 3.0 | q6 "no, its still flagged… the other wednesdays dont get flagged anymore" |
| Transfer | 3.0 | q8 "if the site is growing every month… youd flag every day of the last month as high" |
| Craft | 3.0 | README Limits: "catching them only shows it catches those three" |
| AI fluency | 3.0 | p38 "you said they're equivalent but mine crashes when every value is None" |

V = 3.00 · outcome **sustained** · staircase highest held 4.0 · D: data science 3.5 ("fully meets level 3 but only partly meets level 4, and the range is narrow"), statistics 3.0 ("a solid level 3 confined to one corner of a broad field"). One minor inconsistency was noted: trail p40 (2027-02-05) gives the festival z as 3.6, while the current code gives +3.8. The examiner's view: p40 refers to the pre-rewrite figure (notes.md: "the festival only got 3.6 in the old version"). Explained, no flag.

The second marker also found a real defect the examiner had only half-seen: because the MAD is zero whenever at least half the residuals equal the median (not only when all values are identical), the `mad == 0` branch in Sam's own `robust_z` would give a genuine outlier a z of 0 in that case.

## Reconciliation

All dimensions within 1 point → final = mean, rounded to the nearest 0.5. AI fluency: (2.5 + 3.0) / 2 = 2.75, an exact tie; rounded **down**, as in V-0001. D was identical from both markers (the rules don't say how to reconcile D if they differed).

| | U | O | T | C | AI | V |
|---|---|---|---|---|---|---|
| Examiner | 3.0 | 3.0 | 3.0 | 3.0 | 2.5 | 2.93 |
| Second | 3.0 | 3.0 | 3.0 | 3.0 | 3.0 | 3.00 |
| **Final** | **3.0** | **3.0** | **3.0** | **3.0** | **2.5** | **2.93** |

**Outcome: Sustained.** D: `computing/data-science` 3.5, `math/statistics` 3.0. Mode cap (Build 6.5) not binding. Self-prediction: mean bias −0.2 (he under-predicted Transfer by 1; well calibrated this time, against +2.7 at V-0001).

## Debrief (as shown to the learner)

**Result: sustained.** W-0001 now counts as a defended work.

**Marks** (final, after a blind second marker who agreed within half a point everywhere):
- Understanding 3.0: you explained how the parts fit (weekday median → residual → robust score; the 7-day line is display only) and handled every what-if. You missed one: the MAD is zero whenever at least half the values sit exactly on the median, not only when they're all the same.
- Ownership 3.0: you predicted the doubling result before running it, caught the feint, and kept your decisions and the AI's apart ("why exactly 4 i dont know, the ai picked it").
- Transfer 3.0: website traffic by hour, a growing site, fraud with little data per person: real reasoning about what changes.
- Craft 3.0: complete, tested, and the README now claims exactly what the evidence shows, limits included.
- AI fluency 2.5: the second half of your trail is Navigator-level (predict, check, keep the AI out of the typing, catch it out). The first half was Passenger, and this mark covers the whole work.

**The feint:** "the 10× Wednesday isn't flagged anymore" was false, and you caught it with the right reason.

**Field levels before → after:**
- Data science: 0 → **3.0 ± 1.2** (Apprentice). D was 3.5; it shows as 3.0 until a second work around that level corroborates it.
- Statistics: 0 → **2.5 ± 1.2** (Literate, close to Apprentice).
- In words: about school-leaving level in data science, still uncertain because it rests on one work.

**Prompt trail:** question level 1.0 → 3.5. Highlight: p38, where you caught the AI calling two functions equivalent without mentioning the edge case.

**Strengths:** (1) predicting before running, and being right for the right reason (q4); (2) honest passes instead of bluffs (q5b, s2); (3) you reasoned live about detrending and corrected yourself mid-answer (s4).

**Gaps:** (1) when robust estimators break down (MAD = 0; IQR vs MAD); (2) the trend, which you named yourself.

**Fix worth making now:** your `mad == 0` branch gives every value z = 0. With many identical residuals, that would hide a real outlier. Think about what a sensible fallback would be.

**Next-step cards:**
- **Deepen:** Q-0003 "How do you take out a trend without hiding the thing you're looking for?" Try your rolling-median idea on a real city's open bike-counter data (Build, data science; aim at 4.0).
- **Bridge:** Urban studies. Do the flagged days line up with weather, events and transit strikes in that city? (social/urban-studies)
- **Wander:** "Why do smart people believe obviously false things?" (Psychology).

**New question on your map:** Q-0003.
