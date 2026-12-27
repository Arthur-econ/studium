# V-0002 · Viva · W-0001 "Do simple macro overlays improve PD calibration in downturns?"

- **Date:** 2027-02-08 · one sitting, ~60 minutes · text chat
- **Kind:** work · scope **Major** (Contribute mode) · target level 7.0 (Finance)
- **Examiner:** claude-opus-5-5 · rubric viva@0.1 · **fresh context: no.** Daniel started a new session with `/studium defend W-0001`, but this test run simulates every session in one context, so the examiner had seen the brief and the placement. The examiner also read `record.json` (prior levels and notes) before the viva, as any fresh session would.
- **Second marker:** fresh subagent, blind to the examiner's marks (see the end of this file).
- **Packet:** `statement.md`; artifact `artifacts/W-0001-macro-overlays-pd/` (note.md, analysis.py, results/), read in full; prompt trail `trail.md` (pasted, 40 prompts, one removed by the learner); world evidence W1 (blog and LinkedIn post, 2027-02-05, unverified).

## Examiner's plan (written before the conversation, not shown to the learner)

- **Claims to probe:** (C1) overlays fix a macro-led downturn on average but with a wide range; (C2) no help in a credit-led downturn, and the scalar overlay is worse; (C3) the overlay form barely matters.
- **Likely weak points:** (a) the note says "fully reproducible with the fixed seed", but two runs before the viva gave different numbers (`viva-checks/repro-check.md`; cause: Python's salted `hash()` in the per-case seed); (b) Finding 3 is partly true by construction, and the note's limitation claim about a misspecified ρ was only checked with 20 replications (trail p24).
- **Perturbation:** data ρ = 0.30 while the Z-shift model still assumes 0.15 (the note's own limitation claim).
- **Feint:** "the overlays also reduced the share of test years the 99% test rejects in the credit-led case." False: in `results/summary.md` (Vasicek DGP, credit-led) it rises from 0.25 to 0.42 (M1, M2) and 0.33 (M3). The note never discusses that column.
- **Trail moments:** p25 and p35, drawn at random (`random.Random(20270208).sample`, over the 39 prompts kept). `studium.py trail --sample` can't be used on a pasted trail.
- **Staircase:** next to the work, not inside it; start at 6.5, ±0.5 per answer, at most 6 questions.

---

Verbatim. **E** is the examiner, **D** is Daniel. `q…` numbers are what the marks cite.

**E:** Before we start: a viva works best in a fresh session, away from the tutoring. This is one, so let's go ahead. Ground rules: answer from your own head. You can look at your own work, but please don't ask another AI or look things up unless I ask you to check something. Say "pass" whenever you don't know: passing costs less than bluffing. I'll ask one question at a time and won't comment on answers until the debrief. It will take about an hour.

**D:** OK.

### 1. Opening

**q1 · E:** In under a minute, without looking: what question were you answering, and what's your answer?

**D:** Whether macro overlays on a TTC PD model fix calibration in the next downturn when you've only seen one downturn. Answer: yes if the next downturn has the same driver as the last one, but with a wide error band, and no if it's a different kind of downturn. And it doesn't matter much which overlay formula you use.

### 2. Walkthrough

**q2 · E:** Walk me through it as if I were a smart friend who's never seen it. Start with the problem, not the solution.

**D:** Banks have models that say how likely each borrower is to default in an average year. For accounting they have to adjust that to current conditions, so they add an overlay: when GDP falls, PDs go up by some factor. The factor is estimated from the bank's own history, and the history usually has one bad period. So the question is whether that works when the next bad period comes. I can't use real data, so I simulate one: 24 years, 5,000 borrowers a year, defaults driven by a common factor that is partly GDP and partly a hidden credit factor. There are two downturns. I fit the models on the first 12 years, which include the first downturn, and test on the last 12, which include the second. I compare no overlay, a scalar overlay, a Vasicek Z-shift, and GDP inside the logit, against an oracle that knows the true PDs. I repeat it 200 times because each run is one possible history. Main measure is predicted over observed defaults in the downturn.

### 3. Why

**q3 · E:** You used a fresh cross-section of borrowers each year rather than a panel of loans that age. Why, and what would a panel change in your findings?

**D:** Mainly simplicity: no seasoning, no migration, no survivorship, so the only thing that moves default rates is the factor. With a panel, the borrowers' own scores would deteriorate in a downturn, people miss payments before they default, so the behavioural score picks up part of the cycle. M0 would already be partly point-in-time and the gap in the downturn would be smaller. The overlays would then partly double-count. I think the main finding survives, but the size of the gap without an overlay is probably overstated for behavioural models. For application scorecards it's about right, because the score is frozen at origination.

**q4 · E (follow-up):** Who decided to use a fresh cross-section: you or the AI?

**D:** Me, in p4. The AI suggested a panel at one point and I said no, too many moving parts for a 6-page note.

### 4. Predict, then verify

**q5 · E:** No AI for this. Suppose the data's asset correlation doubles to 0.30, but the Z-shift model still assumes 0.15. What happens to (a) the no-overlay model's downturn ratio, (b) the Z-shift's downturn ratio, and (c) its slope m? Direction and rough size.

**D:** (a) Lower. Higher correlation means bigger swings, so the downturn is worse and the TTC model misses more: maybe 0.4 instead of 0.53. (b) About the same, close to 1, because the regression of Ẑ on GDP absorbs the wrong ρ: if the model thinks ρ is smaller, it needs a bigger Ẑ to explain the same default rate, but it learns that from the data. (c) m gets bigger, maybe 1.1 to 1.2 instead of 0.8. That's what I wrote in the limitations.

**q6 · E:** Now check it. Run `python3 analysis.py --reps 60 --rho 0.30 --rho-model 0.15 --out check-rho30` and tell me what you see for the Vasicek, macro-led case.

**D:** *(after about two minutes)* M0 0.42. M2 1.01. M3 1.01. m is 1.23. So that's what I said. But M1 is `nan`, the whole row, and k is `nan`.

**q7 · E:** Were you right? Why or why not?

**D:** On M0, M2 and m, yes. M1 I didn't predict at all. `nan`... it has to be the log. If a training year has zero defaults, log(ODR over mean PD) is minus infinity, the regression breaks and the median over replications is `nan`. With ρ = 0.30 the good years are very good, so with 5,000 borrowers you can get a year with no defaults. At 0.15 it never happened. When I ran this in January it was 20 reps and I must have been lucky. So the limitation sentence in the note is only half true: it's true for the Z-shift, and the scalar overlay as coded just breaks. I'd floor the default rate or fit it as a Poisson or binomial GLM instead of OLS on logs.

*(Examiner's count afterwards: 2 of 60 replications had a NaN elasticity in that case; `viva-checks/rho30-model15.md`.)*

### 5. Random span

**q8 · E:** Explain this line from `analysis.py` as if I'd never seen it:
`rng = np.random.default_rng([args.seed, hash((sc, dgp)) % 10_000])`

**D:** It makes a separate random number generator for each case, scenario and DGP. The seed is the main seed plus a number derived from the case name, so every case gets its own stream and they don't share random numbers, but it's all still determined by the main seed. The AI wrote it when I asked for independent streams (p13).

**q9 · E (follow-up):** Your note says the results are "fully reproducible with the fixed seed". How did you check that?

**D:** I asked the AI (p38) and it said yes, numpy's generator is deterministic with a fixed seed. And when I reran it the numbers looked about the same. I didn't diff two runs exactly, no.

### 6. Feint

**q10 · E:** And in the credit-led case, the overlays at least reduced the share of test years where your 99% test rejects the model, compared with no overlay.

**D:** Yes, that's what I'd expect: they're better calibrated in the benign years, so fewer rejections overall. I didn't look at that column much, to be honest, it's mainly there for completeness. I think that's right.

### 7. Your prompts

**q11 · E:** On 23 January (p25) you asked the AI whether to show the uncertainty of k with the spread over Monte Carlo replications or with a bootstrap within one replication. What were you stuck on, and what did you do with the answer?

**D:** The two answer different questions and I wasn't sure which one a reader wants. Bootstrap within one history tells a bank how uncertain its own estimate is, given its data. The spread over replications says how different the estimate would be if history had gone differently. The AI said bootstrapping 12 years with one downturn is unreliable because most resamples either have the downturn twice or not at all, and then k is either crazy or undefined. That convinced me, so I used the Monte Carlo spread, and I said in the note it's "what a bank would face: one draw of history".

**q12 · E (follow-up):** Did you check that claim about resampling 12 years, or take it from the AI?

**D:** Took it. It made sense straight away: with one downturn in 12 years, a resample drops it about a third of the time and doubles it about a quarter of the time. I didn't run a bootstrap to see.

**q13 · E:** On 31 January (p35) you concluded that "the calibration term is tiny relative to refinement when PDs are about 2%". What does that mean, and why did it matter for the note?

**D:** The Brier score splits into a calibration part, how far the predicted probabilities are from the observed frequencies, and a refinement part, basically the irreducible noise of 0-or-1 outcomes given how well you can sort people. When PDs are around 2%, nearly all of the Brier score is p(1−p) noise for each borrower, so even halving the downturn under-prediction moves the Brier by about 1%. It mattered because someone reading the note would say "the Brier barely changes, so overlays don't matter", and that's wrong. The metric just can't see it.

**q14 · E:** Where did the AI mislead you during this work, and how did you notice?

**D:** Three times that I know of. The sign in the Vasicek formula (p5 to p7): the first version had downturn years with lower defaults, I saw it in the output, and the AI's first explanation using the Basel formula's plus sign was confusing, because that plus is for the 99.9% quantile, not for Z. Then when it tightened my results section (p33) it changed "no improvement" into "a modest improvement". That's the kind of thing that ends up in a paper and is just false. And apparently the reproducibility thing, p38, which I didn't notice.

### 8. Transfer

**q15 · E:** Where else does this idea show up? What changes there?

**D:** Anywhere you calibrate a sensitivity on one episode and use it for the next. LGD downturn adjustments: same issue, one housing downturn. Climate risk is the extreme version: transition-risk overlays with no history at all, so it's pure scenario judgement, and my result says the driver choice is the whole game. Outside banking, insurance reserving after one catastrophe year, or a hospital calibrating surge staffing on one COVID wave: the next wave has a different driver and the elasticity is wrong. What changes is how much you can observe the driver. In my setup GDP is observed perfectly and the hidden factor not at all. In reality it's somewhere in between.

### 9. Level staircase (Finance, starting at 6.5)

**q16 · E (6.5):** Regulators accept through-the-cycle PDs for capital but require downturn LGDs. IFRS 9 wants point-in-time PDs. What's the logic behind the difference?

**D:** Capital is about surviving a bad year without having to raise capital in it, so you want it stable, not swinging with the cycle. The IRB formula already stresses the PD through the conditional-PD function, the 99.9% quantile of Z. But it doesn't stress LGD at all: LGD enters linearly at its expected value. Since LGDs also go up in downturns, collateral values fall, they make you plug in a downturn LGD to cover the PD–LGD correlation that the formula ignores. IFRS 9 is accounting, it's supposed to show expected losses as they are now, so point in time, including forecasts. Different purposes.

**q17 · E (7.0):** How would you estimate the asset correlation ρ from a time series of 15 annual default rates for one portfolio, and in which direction is the estimate biased?

**D:** Under Vasicek, Φ⁻¹ of the large-portfolio default rate is normal with variance ρ/(1−ρ), so method of moments: transform each year's default rate with Φ⁻¹, take the variance, solve for ρ. Or maximum likelihood on the Vasicek distribution. Biases: the portfolio isn't infinite, so observed default rates have binomial noise on top of the factor, which inflates the variance, so you overestimate ρ, especially for small portfolios or low PDs. Against that, 15 years may not contain a proper downturn, so the variance is too small and you underestimate. And with 15 points the estimate is just very noisy; the standard error is huge.

**q18 · E (7.5):** A validator says your overlay regression on 12 annual points might be spurious, because default rates and GDP are both persistent. How would you test that, and what would you do with so few observations?

**D:** Unit root tests, ADF on both series. Though default rates are bounded between 0 and 1 so they can't really have a unit root. With 12 points the tests have no power anyway, so I'd use Newey-West standard errors and be careful with the interpretation.

**q19 · E (7.0):** When is the conditional PD from a Vasicek Z-shift practically the same as a point-in-time PD from a logit with a macro covariate, and when do they differ materially?

**D:** Both are monotone shifts of the same score, so the ranking is identical. In the range of PDs and shocks we see, a few percent and Z within about two standard deviations, the probit and logit links are close, which is basically my Finding 4. They differ in the tails: for high-PD segments, or very severe scenarios, the probit's thinner tail means the Z-shift multiplies low PDs more than high PDs in relative terms, while the logit shift is a constant odds ratio. And they differ if the macro sensitivity isn't the same for every segment, because the logit can take interactions and a single Z-shift can't, unless you give each segment its own ρ.

**q20 · E (7.5):** In 2020, GDP fell more than in 2009 in most of Europe, but retail defaults barely rose. What does that say about overlay elasticities estimated from history, and how would you have handled IFRS 9 at the time?

**D:** That the link from GDP to defaults isn't a constant of nature, it depends on policy. Moratoria, furlough schemes and state guarantees cut the link between the output drop and borrowers' ability to pay, so an elasticity estimated on 2009 would have massively over-predicted. Basically the Lucas critique: the relationship changes when policy reacts. In 2020 we did what most banks did: the models spat out huge ECL increases from the GDP forecasts, and we put in negative overlays to dampen them, plus positive ones on sectors we thought were hidden by moratoria, like hospitality. The ECB told banks not to apply the models mechanically. Honestly it was judgement dressed up as a model, which is why I said overlays are overrated.

**q21 · E (8.0):** Suppose you wanted to separate the effect of macro conditions on defaults from changes in banks' lending standards across the cycle, using vintage data: loans by origination year, observed as they age. What's the identification problem, and what do people assume to get around it?

**D:** You'd have default rates by vintage and by calendar year. The vintage captures lending standards, the calendar year captures macro conditions, and you control for the loan age because defaults peak after two or three years. So you put vintage dummies, calendar-year dummies and age in one regression, and the vintage coefficients tell you about underwriting quality. The problem is that you need enough vintages through different conditions, otherwise it's noisy.

*Staircase: 6.5 ✓ · 7.0 ✓ · 7.5 ✗ · 7.0 ✓ · 7.5 ✓ · 8.0 ✗ (6 questions, stop).*

### 10. Limits

**q22 · E:** What's the strongest objection a hostile expert would raise? What would you do with another month?

**D:** That it's synthetic and I designed the two downturns, so Finding 3 is built in: if GDP doesn't move, a GDP overlay can't react, obviously. I'd say the size and the comparison between overlays are the contribution, not the direction. With another month: real data. Rating-agency default studies have a long annual series and downturns of different types, 2001 was more corporate and credit-led, 2009 macro, 2020 policy-distorted. Fit on one, test on the next. And fix the things from today: the log of zero, and the seeding.

### 11. Teach-back

**q23 · E:** Explain the core idea to a 14-year-old in under 100 words.

**D:** Banks guess how many people won't pay back their loans. When the economy gets bad, more people can't pay, so banks add a correction based on how bad things got last time. But if they've only lived through one bad time, the correction is a guess about the next one. If the next crisis is the same kind, the correction mostly works. If it's a different kind, for example caused by a housing bubble rather than by the whole economy shrinking, the correction doesn't help at all. So the important question is not how you calculate the correction but what you think will cause the next crisis.

### 12. Close

**q24 · E:** Anything you wish I'd asked? And what question does this open?

**D:** You could have asked about the 2020 overlays more, that's where I actually have scars. The question it opens: can you tell, early, which kind of downturn you're in? If there were an early signal that a downturn is credit-led rather than macro-led, from arrears roll rates or credit spreads, you'd know whether to trust the GDP overlay. That's the next note.

**E:** Thank you. That's the end of the viva. I'll mark it now and then go through the debrief with you.

---

## Marking

### Examiner (written before seeing the second marker's marks)

| Dimension | Mark | Evidence |
|---|---|---|
| Understanding | 3.5 | q3 (a panel would make M0 partly PIT, so overlays double-count), q13 (Brier calibration vs refinement), q19 (where probit and logit shifts part), q23 (economical teach-back). Held back by q10 (reasons backwards about his own one-sided test) and q18. |
| Ownership | 2.5 | Strong: q4 ("Me, in p4"), q5–q7 predictions right on all three quantities and an immediate diagnosis of the NaN. Weak: q8 explains the AI-written seed line by its intent, not its behaviour; q9 reproducibility "checked" by asking the AI; q10 feint not caught. Torn 3.0/2.5: lower. |
| Transfer | 3.0 | q15 (LGD, climate, insurance, hospital surge; "what changes is how much you can observe the driver"), q20 (policy breaks the elasticity). Torn 3.5/3.0: lower. |
| Craft | 2.5 | Complete, clear note with two DGPs, an oracle and honest limits (q22). But "fully reproducible with the fixed seed" is false (`viva-checks/repro-check.md`), the ρ-misspecification claim rests on 20 replications and breaks for M1 (q6–q7), and the literature use is thin. Torn 3.0/2.5: lower. |
| AI fluency | 3.0 | Navigator: critique loops (p1, p20, p37), hand checks (p17), reference checks (p29–p31), caught two AI errors (sign p5–p7; "modest improvement" p33). Not higher: no designed checks (tests, second model); took p38 and the bootstrap claim (q12) on trust, and p38 produced a false claim in the note. |

Demonstrated level (examiner): **Finance** hands 6.5 (torn 7.0/6.5) − 0.5 for Ownership 2.5 = 6.0; head 7.0 (7.5 was split, q18 ✗ and q20 ✓, so not held by the two-question rule of `admission.md`); **D 6.0**. **Statistics** hands 5.0 − 0.5 = 4.5; head 5.0; **D 4.5**.

### Second marker (fresh subagent, blind to the examiner's marks and the learner's prior levels)

Returned verbatim:

```json
{"marks": {"understanding": {"mark": 3, "evidence": "q7: 'If a training year has zero defaults, log(ODR over mean PD) is minus infinity, the regression breaks'; q13 Brier decomposition and q19 probit-vs-logit tails are right. Held back: in q10 he reasons backwards about his own one-sided test ('better calibrated in the benign years, so fewer rejections'), and q21 proposes the vintage + calendar + age regression without seeing that the three are perfectly collinear"}, "ownership": {"mark": 2.5, "evidence": "Strong: q4 'Me, in p4' and q5 predictions (M0 ~0.4, M2 ~1, m 1.1-1.2) confirmed in q6. Weak: q8 explains the AI-written seed line as 'all still determined by the main seed' (false, Python's hash() is salted), q9 'I didn't diff two runs', and q10 accepts the feint about his own results"}, "transfer": {"mark": 3.5, "evidence": "q15: LGD, climate, insurance, hospital surge staffing, and 'What changes is how much you can observe the driver'; q20 Lucas critique; q19 says where the overlay forms come apart (tails, segment interactions)"}, "craft": {"mark": 2.5, "evidence": "Complete note with two DGPs, an oracle benchmark and an honest limit on Finding 3 (q22). But 'fully reproducible with the fixed seed' is false (examiner check 1), the rho-robustness limitation fails for M1 (q6-q7, NaN), and the credit-led rejection column (M0 0.25 to M1/M2 0.42) cuts against the narrative and is never discussed"}, "ai_fluency": {"mark": 3, "evidence": "Navigator: p17 'convince me: compute by hand', critique loops in p20 and p37, caught the AI's 'modest improvement' change (p33) and the sign confusion (p5-p7). Not Orchestrator: he checked determinism by asking the AI (p38) and took the bootstrap claim on trust (q12 'Took it')"}}, "levels": {"business/finance": {"D": 6.0, "why": "Hands 6.5: the work integrates IRB, IFRS 9 and calibration methods, but two of its claims did not survive questioning and its use of the literature is thin, so short of 7.0; minus 0.5 for ownership 2.5 gives 6.0. Head 7.0: held at 7.0 twice, split 7.5 (q18 fail, q20 pass), failed 8.0. D = min(6.0, 7.0) = 6.0, under the Contribute cap of 7.0 without W2."}, "math/statistics": {"D": 4.5, "why": "Hands 5.0: a sound Monte Carlo design with method choices justified (MC spread versus bootstrap), but it missed its own statistical errors (OLS on log of zero, salted seeding, untested determinism); minus 0.5 for ownership gives 4.5. Head about 5.5 (q12 resampling odds, q13, q17 method of moments and its bias), so D = 4.5."}}, "flags": [{"type": "bluff", "where": "q10", "note": "Hedged but endorsed the false feint with an invented reason instead of passing. His test rejects only under-prediction, so removing benign-year over-prediction raises rejections (0.25 to 0.42)."}, {"type": "inconsistency", "where": "note 'Reproducing' and Limitations, vs examiner check 1 and q6-q7", "note": "The reproducibility claim is false, and the rho-misspecification claim rested on 20 reps and breaks for M1."}, {"type": "inconsistency", "where": "q20", "note": "Minor: 'which is why I said overlays are overrated' refers to nothing he said in this viva or wrote in the note."}, {"type": "process", "note": "The packet states the examiner was not in a fresh context and had read prior levels. These marks are blind to both."}], "comment": "Honest, strong defense of a useful synthetic study. Core findings and the q5 predictions held, and the live NaN diagnosis was excellent. But the note's reproducibility and rho-robustness claims were false or half-true, he misexplained the AI-written seeding line, and he accepted the feint with reasoning that is backwards for his own one-sided test. Staircase: 7.0 held, 7.5 split, 8.0 missed the age-period-cohort collinearity. V is about 2.85, so Sustained; the note needs corrections."}
```

### Reconciliation

| | Examiner | Second | Gap | Final |
|---|---|---|---|---|
| Understanding | 3.5 | 3.0 | 0.5 | 3.25 → **3.0** |
| Ownership | 2.5 | 2.5 | 0 | **2.5** |
| Transfer | 3.0 | 3.5 | 0.5 | 3.25 → **3.0** |
| Craft | 2.5 | 2.5 | 0 | **2.5** |
| AI fluency | 3.0 | 3.0 | 0 | **3.0** |

- All gaps are under 1 point, so final = mean rounded to the nearest 0.5. `viva.md` has no rule for a mean of exactly x.25; it was rounded **down**, in line with "when torn, choose the lower".
- No `rapport-drift`: the examiner was higher on one dimension and lower on another.
- **D:** both markers independently gave Finance 6.0 and Statistics 4.5. (`viva.md` has no rule for reconciling D; it wasn't needed here.)
- **Flags:** `bluff` (q10) and `inconsistency` (the note's reproducibility and robustness claims) adopted from the second marker. Its third note (q20 "overrated" pointing nowhere) is an artefact of blindness: Daniel said it in the placement (V-0001 q24), which the second marker didn't see. Not adopted.

**V** = 0.25·3.0 + 0.25·2.5 + 0.15·3.0 + 0.20·2.5 + 0.15·3.0 = **2.78** → **Sustained** (V ≥ 2.5, Understanding and Ownership ≥ 2, Craft > 1).

| Field | Hands | Head | D | Cap (Contribute, W1 only) |
|---|---|---|---|---|
| Finance (primary) | 6.5 − 0.5 = 6.0 | 7.0 | **6.0** | 7.0, not binding |
| Statistics (secondary) | 5.0 − 0.5 = 4.5 | 5.0 | **4.5** | 7.0, not binding |

Calibration: self-prediction (4, 4, 3, 3.5, 3) vs final (3, 2.5, 3, 2.5, 3): over-predicted by 0.7 on average.

---

## Debrief (as shown to Daniel)

**Outcome: Sustained.** V = 2.78.

- **Understanding 3.0:** "If a training year has zero defaults, log(ODR over mean PD) is minus infinity" (q7) and the Brier decomposition (q13) were strong. Held back by q10 and q18.
- **Ownership 2.5:** your predictions were right on all three numbers (q5–q6), and you clearly made the design decisions (q4). But you explained the AI-written seed line by what it was meant to do, not what it does (q8), you checked reproducibility by asking the AI (q9), and you accepted the feint (q10).
- **Transfer 3.0:** "What changes is how much you can observe the driver" (q15).
- **Craft 2.5:** a clear, complete note with honest limits. Two claims didn't survive checking: "fully reproducible with the fixed seed" (two runs give different numbers: `hash()` on strings is salted per process) and the misspecified-ρ sentence (the scalar overlay breaks on a zero-default year).
- **AI fluency 3.0, Navigator:** you used the AI to attack your own design (p20, p37) and caught it twice (p5–p7, p33). The next step up is building checks that don't depend on asking the AI: a test, or diffing two runs.

**The feint (q10):** "the overlays reduced the share of test years where your 99% test rejects the model". False. In your own results (Vasicek DGP, credit-led) it rises from 0.25 to 0.42. Your test is one-sided and only rejects under-prediction, and the overlays remove the benign-year over-prediction that had been protecting M0. Not caught.

**Prompt trail:** 40 prompts over 9 days (about 10.5 active hours by timestamps; your offline writing isn't counted). Mix: Do 28% · Explain 21% · Probe 13% · Verify 18% · Decide 20%. Question level 6.0 at the start (p1, asking for critique before any code) → 6.5 at the end (p34–p35). Highlight: **p33**, catching the AI turning "no improvement" into "a modest improvement".

**Levels:**
- Finance **6.0 ± 1.5 → 6.0 ± 1.2** (Graduate: bachelor's level across the field, a bit more certain now). This work demonstrated 6.0, the same as your placement, so the level holds and the band narrows.
- Statistics **4.0 ± 1.5 → 4.25 ± 1.2** (Practitioner, between first-year and mid-bachelor's level).

**Strengths:** (1) a well-chosen question with a clear practical message ("the choice of driver matters, not the form"); (2) honest limits, and a live diagnosis of a bug you'd never seen; (3) excellent practitioner judgement on 2020 (q20).

**Gaps:** (1) inference with very few, persistent observations (q18, and the placement's q21): when to bootstrap, block-bootstrap, or simulate; (2) checking the AI-written parts and your own claims by running them, not by asking.

**Next steps:**
- **Deepen (Finance):** your own question from q24, done on real data: fit overlays on one downturn in a public rating-agency default series and test them on the next. Fix the seeding and the log-of-zero first and post a v2.
- **Bridge (Statistics):** a short work on inference with 10–20 annual observations: compare Newey-West, block bootstrap and your Monte Carlo approach on your own simulator.
- **Wander (Psychology):** why do credit committees anchor on the last crisis? Look at availability and recency effects in expert judgement.

**New question on your map:** *Can you tell early whether a downturn is credit-led or macro-led, from arrears roll rates or credit spreads?*

**D:** So a month of evenings, a public note, and Finance is still 6.0.

**E:** Yes. This work demonstrated 6.0 in Finance, the same as your placement, so the level holds; the band narrowed from ±1.5 to ±1.2. Statistics moved up a quarter.

**D:** And if I fix the two bugs and repost it, does that count?

**E:** The fixes are worth doing for the note itself. The skill doesn't define re-defending a sustained work to raise its level. A v2 on real data would be a new work. You can appeal one mark once with new evidence about this viva.

**D:** No appeal. The feint got me fair and square. Annoying, though.
