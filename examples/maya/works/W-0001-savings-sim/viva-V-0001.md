# Viva V-0001 · W-0001 savings simulator

- **Date:** 2027-01-09, 11:14–11:31 (≈ 17 min, plus ≈ 12 min of packet before)
- **Scope:** Sketch · Explore mode · target level 2 (Finance)
- **Examiner:** claude-opus-5-5 · rubric viva@0.1 · **fresh context: no.** The same session (and, in this test drive, the same agent) tutored the brief. A fresh session was recommended and the learner declined: "cant we just do it now? i have like 40 min before my shift".
- **Second marker:** fresh subagent, blind (no marks, no history)
- **Packet:** `statement.md`, `trail.md` (pasted, 28 prompts), artifact `artifacts/W-0001-savings-sim/` (`savings_sim.py`, `answer-to-dad.md`). The examiner ran the script before the viva.

## Examiner's private plan (written before the viva, shown only after it)

- **Claims to probe:** (1) early money beats more money later because of compounding; (2) this only holds at index-fund-like returns; (3) the draft claim (p24) "even with random years it still wins".
- **Likely weak points:** (a) the random-returns code (`rng.gauss`, `VOLATILITY = 0.16`), which she flags herself; (b) claim 3: in her own output the random-year medians are €14,171 vs €13,396 (almost a tie), and in the worst 10% the €3,000-at-40 saver is *ahead* (€5,015 vs €3,740).
- **Perturbation:** RATE 7% → 4%. Predictable effect: the ranking flips (€6,318 vs €8,650). Break-even ≈ 5.65%, since 3^(1/20) − 1.
- **Feint:** "`range(20, 67)` gives 48 years of growth, counting both 20 and 67, right?" (False: 47, and the last year in the loop is 66.)
- **Trail moments (random):** p22, p24.
- **Level probes / staircase:** not run (not part of Sketch scope).

## Verbatim

**Examiner:** Ground rules first. Answer from your own head. You can look at your own work, but please don't ask another AI or look things up unless I ask you to check something. Say "pass" whenever you don't know: passing costs less than bluffing. This is a Sketch viva, so about seven questions in ten to fifteen minutes. Ready?

**Maya:** ok ready. kinda nervous lol

**q1 · Examiner:** In under a minute, without looking: what question were you answering, and what's your answer?

**Maya:** whether my dad is right that i should start saving now even tho i only have 300. and yeah hes right, annoyingly. money you put in early has more years and it grows on top of the growth, so 1000 at 20 ends up more than 3000 at 40. but only if its like 7%, an index fund, not my bank

**q2 · Examiner:** Thanks. Walk me through it as if I were a smart friend who's never seen it. Start with the problem, not the solution.

**Maya:** ok so the problem is people my age think saving small amounts is pointless. like me. so i wanted actual numbers. the program takes an amount and an age and multiplies by 1.07 every year until 67. so 1000 x 1.07 x 1.07 and so on, 47 times. then theres a second part where every year is random instead of 7%, like a bell curve around 7, so some years are -20% and some are +30%. it does that 1000 times, like 1000 different lives, and shows the middle one and the worst 10% and best 10%. and then theres todays euros where it divides by inflation so you see what it would actually buy. the answer is the early one wins, 24k vs 18.6k

**q2a · Examiner:** Thanks. In the random version, what were the middle results for €1,000 at 20 and for €3,000 at 40?

**Maya:** um. the 1000 one was like 14,000. the 3000 one i dont remember. can i look

**Examiner:** Yes, you can look at your own work.

**Maya:** 13,396. oh thats really close. 14,171 vs 13,396

**q2b · Examiner:** Thanks. And the worst 10%?

**Maya:** 3,740 for the 1000 one and 5,015 for the 3000 one. wait so in the bad case the 3000 one is better? i didnt notice that. hm. i guess because the 3000 is more money to start with and it only has 27 years of bad luck? idk

**q3 · Examiner:** Thanks. Next question. No AI for this, and don't run anything yet. With the fixed return: if the yearly return were 4% instead of 7%, what happens to the comparison between €1,000 at 20 and €3,000 at 40? Direction and rough size.

**Maya:** both get smaller obviously. i think the 1000 still wins but by less, because it still has 20 extra years. like maybe 7000 vs 6000?

**q3a · Examiner:** Thanks. Now check it: change RATE to 0.04 in your script and run it. Were you right? Why or why not?

**Maya:** ok. … 6,318 for the 1000 and 8,650 for the 3000. so the 3000 wins. i was wrong. hmm. ok i think its because the 1000 has to grow 3 times bigger in the 20 extra years to catch up with the 3000, and at 4% 20 years isnt enough for that. let me do it on the calculator. 1.04^20 is 2.19, and 1.07^20 is 3.87. so at 7% it more than triples in 20 years and at 4% it doesnt. so theres a cutoff somewhere between 4 and 7 where it flips

**q4 · Examiner:** Thanks. Next question. Your loop is `for year in range(start_age, RETIRE_AGE)`, so from 20 to 67 the money grows for 48 years, counting both 20 and 67, right?

**Maya:** no, i asked about that. range stops one before, so it doesnt do 67. its 47 years. and i checked 1.07^47 on my calculator and it matched the 24,046 so its 47

**q5 · Examiner:** Thanks. Next question. On 8 January you asked the AI "show both normal euros and todays euros next to each other". What were you stuck on, and what did you do with the answer?

**Maya:** i wasnt really stuck, i just wanted to see both. my friend said money in 2076 is worth way less so i wanted to see how much less. it divides by 1.02 for every year. i used the todays euros number in my thing for dad, the 9000

**q5a · Examiner:** Thanks. Both rows are divided by inflation from age 18. Does adjusting for inflation change which of the two wins?

**Maya:** no? because both are at 67 so they both get divided by the same thing. it just makes both smaller. so it doesnt change who wins, just how impressive it sounds

**q6 · Examiner:** Thanks. The same evening you sent the AI your draft and asked "does this make sense or am i wrong somewhere". The draft said "even with random years it still wins." What were you stuck on, and what did you do with the answer?

**Maya:** i wanted to know if my argument was ok before i wrote it properly. it said it made sense but i should say 7% isnt guaranteed and the bank thing. so i added the two buts. it didnt say anything about the random thing tho

**q6a · Examiner:** Thanks. Where did the AI mislead you, and how did you notice?

**Maya:** when it said 1000 becomes about 30,000 but the program said 24,046. i did it on my calculator and the program was right. so now i trust the program more than what it writes in the chat. also i asked where 0.16 came from and it said its roughly what stocks do historically, but i didnt check that

**q7 · Examiner:** Thanks. Next question. Explain the core idea to a 14-year-old in under 100 words.

**Maya:** if you put money somewhere it grows a bit every year, and the next year it grows on the bigger amount. so money you put in early gets way more years of that and can beat a bigger amount you put in later. but only if it grows fast enough. if it grows slowly, the bigger amount later wins. and the stock market has bad years so its not guaranteed, its more like a good bet over a long time.

**q8 · Examiner:** Thanks. Last question. Anything you wish I'd asked? And what question does this open?

**Maya:** maybe the inflation part, i think i actually get that one. and the question… why does everyone say 7%? like who decided that, and will it still be 7% when im old? and where exactly is the cutoff where the early money stops winning

**Examiner:** Thank you. That's the end of the viva. I'll mark it now, and a second marker will read the transcript cold. Then you get the debrief.

---

## Marks

The examiner marked first, and the marks were locked before the second marker started. Citations point to the transcript (`viva:q…`), the trail (`trail:p…`) or the work (`work:…`).

| Dimension | Examiner | Second (blind subagent) | Final | Evidence |
|---|---|---|---|---|
| Understanding | 2.5 | 2.5 | **2.5** | viva:q3a "1.04^20 is 2.19, and 1.07^20 is 3.87… theres a cutoff somewhere between 4 and 7 where it flips" shows she sees how rate and years interact, but only after running it. viva:q2b "i guess because the 3000 is more money… idk": the random half is opaque. |
| Ownership | 2.5 | 2.5 | **2.5** | viva:q4 caught the feint with her own evidence ("range stops one before… i checked 1.07^47 on my calculator"). viva:q5a owns the inflation logic. viva:q3 predicted the wrong *direction*. viva:q2a didn't know her own random-year results. statement: can't account for `gauss`/0.16. |
| Transfer | 1.5 | 2.5 | **2.0** | viva:q5a "they both get divided by the same thing… doesnt change who wins" is a near case, reasoned. viva:q3a states the threshold idea within the work. No link beyond the work, and none was asked for (Sketch scope has no transfer step). |
| Craft | 2.5 | 2.5 | **2.5** | work:savings_sim.py runs, its output was checked by hand (trail:p9), and every done-when item is met. work:answer-to-dad.md volunteers its limits. But it leaves out the random-year comparison: medians €14,171 vs €13,396, worst 10% €3,740 vs €5,015. So the draft claim (trail:p24) "even with random years it still wins" goes further than her own output supports. |
| AI fluency | 2.5 | 3.0 | **2.5** | trail:p8–p9 caught an AI error and settled it by hand. trail:p14, p16, p27 asked why and probed. viva:q6a "now i trust the program more than what it writes in the chat". Against: "i didnt check that" (0.16), no tests, no second source. Driver, edging toward Navigator. |

**Reconciliation.** Every dimension was within 1 point, so final = mean rounded to the nearest 0.5. AI fluency's mean of 2.75 is an exact tie between 2.5 and 3.0. `viva.md` doesn't say how to break a tie, so the examiner applied its general rule, "when torn, choose the lower", and took **2.5**. (Rounding up would give V = 2.50 and the outcome **sustained**; this tie decides the outcome.) The examiner was systematically *lower* than the second marker, so there's no `rapport-drift` flag.

**V** = 0.25·2.5 + 0.25·2.5 + 0.15·2.0 + 0.20·2.5 + 0.15·2.5 = **2.43**

**Outcome: sustained with corrections.** V is between 2.0 and 2.49, with Understanding and Ownership both ≥ 2. The work counts, flagged until a 3-question follow-up on the named gaps is passed.

**Flags:** `inconsistency`. Both markers flagged it independently: the draft claim "even with random years it still wins" (trail:p24) doesn't match her own output, and the final half-page leaves the comparison out. The second marker also raised a mild `polish` concern (the AI reworded the half-page). Not recorded, because the 50%/100% idea is her own takeaway at trail:p18.

## Demonstrated level (D)

| Field | Examiner | Second | Final | Why |
|---|---|---|---|---|
| `business/finance` (primary) | 1.5 | 2.5 | **2.0** | She reproduced the known start-early result with help and can explain compounding, the rate threshold and why inflation doesn't change the winner, but not the volatility model or where 7% comes from. Hands ≈ 2.5 − 0.5 (ownership 2.5) = 2.0; head ≈ 2.0. |
| `math/probability` (secondary) | 1.0 | 1.5 | **1.0** | The growth-factor arithmetic is sound, but the probabilistic part (Gaussian years, percentiles, why the worst 10% reverses) was the AI's, and she can't explain it yet. |
| `computing/software-engineering` (secondary) | 0.5 | 1.5 | **1.0** | Ran Python for the first time, changed a constant and re-ran it, and read a `range()` boundary correctly. The AI wrote all the code, and she can't read the `gauss` line. |

`viva.md` has no rule for reconciling D between markers. The examiner used the dimension rule by analogy: the mean, with ties taken lower.

**Corrections follow-up (3 questions, any time after 2027-01-09):** (1) why the random-year advantage of starting early shrinks, and why it reverses in the worst 10%; (2) a real source for "7% a year" and "16% ups and downs"; (3) one place outside personal saving where the same "time vs amount" threshold shows up.

## Debrief (as shown to Maya)

**Outcome:** sustained with corrections. It counts. There's one small follow-up, three questions on the gaps below, whenever you're ready.

**Your marks (0–4):** Understanding 2.5 · Ownership 2.5 · Transfer 2.0 · Craft 2.5 · AI fluency 2.5 · **V 2.43**. You predicted 3 / 2 / 2 / 3 / 3, so you were a little optimistic on understanding, craft and AI use, and a little hard on yourself about ownership.

**The feint:** question 4 was a trap: "48 years, counting both 20 and 67". You caught it, with your own calculator check as proof. That's exactly what ownership looks like.

**Your prompt trail:** 28 prompts over 3 evenings. Your questions started at about level 1 ("how do i run python") and ended at about level 2 ("does it count 67 or not", "is there a bug"). The highlight: you caught ChatGPT saying €30,000 when its own program said €24,046, and checked it by hand.

**Levels, before → after:**
- Finance: 0 → **1.5 ± 1.2**, which is "Curious, edging toward Literate", still very uncertain after one work
- Probability: 0 → **0.5 ± 1.2**
- Software engineering: 0 → **0.5 ± 1.2**

(Each first work counts half a level less until a second work backs it up.)

**Strengths:**
1. You check numbers yourself, and you trusted the program over the chat when they disagreed.
2. When your prediction was wrong (4%), you worked out *why* in under a minute: 1.04^20 < 3 < 1.07^20.
3. You're honest. You said "idk", asked to look, and said what you didn't understand.

**Gaps:**
1. The random half: your own output shows the early €1,000 barely wins in the middle case and *loses* in the worst 10%, and your half-page doesn't mention it.
2. The 7% and the 16% came from the AI, unchecked.

**New questions on your map:** "Where does '7% a year' come from, and will it hold for my generation?" and "At what return does the early €1,000 stop winning?"

**Three next steps:**
- **Deepen (Finance → 2.5):** get 50+ years of real index returns, redo your comparison with real years instead of a bell curve, and find the break-even rate.
- **Bridge (Finance × Music):** how much does a song earn per stream, and how many streams would pay for Lena's €900 room? It's a small model plus a look at how Spotify pays.
- **Wander:** your wildcard, "If CO₂ is only 0.04% of the air, how can it heat the whole planet?"

**Spark rating:** "1–5: how much do you want more of this?" Maya: **"4. the 4% thing kind of blew my mind. less the code part"**
