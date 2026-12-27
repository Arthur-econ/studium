# V-0001 · Placement (admission) · daniel

- **Date:** 2027-01-10 (one sitting, ~80 minutes: Finance ~65, Statistics ~15)
- **Kind:** placement · rubric viva@0.1 · examiner claude-opus-5-5 · fresh context: yes (first contact)
- **Fields:** `business/finance` (claimed: master's + 8 years) · `math/statistics` (adjacent)
- **Second marker:** none (admission.md does not call for one)
- **Mode:** text chat. Voice was offered; Daniel chose text.

Verbatim. Examiner turns are **E**, Daniel's are **D**. Numbering (`q1`…) is what the marks cite.

---

## Start

**E:** Are you starting fresh, or do you already have a degree, a career or work in some field?

**D:** Already have one. MSc Finance 2016, then 8 years in credit risk at a bank, PD and LGD models, IFRS 9. I want to see where I land and then do some actual research on the side. How long does this take?

**E:** For a placement, about 30 to 60 minutes for each field you want placed, plus a shorter part for any adjacent field. You can stop and continue another day; nothing is lost. Which fields should I place? Finance is clear. Anything else?

**D:** Finance, and I guess statistics, since half my job is regressions. Let's do it now, I have about an hour and a half.

**E:** Then Finance first, Statistics after as an adjacent field. Ground rules: answer from your own head. You can look at your own work, but please don't ask another AI or look things up unless I ask you to check something. Say "pass" whenever you don't know: passing costs less than bluffing. I won't comment on answers until the end.

---

## 1. Claim

**q1 · E:** In three sentences: your background in Finance. Degrees, years, and what you actually did.

**D:** MSc in Finance 2016, thesis on CDS spreads and rating announcements. Since then 8 years in the credit risk modelling team at a mid-size European bank: I built and maintain the retail mortgage PD model (IRB and the IFRS 9 PIT version), worked on LGD and on the stress-testing satellite models. Last two years I'm the lead modeller for retail, two juniors report to me.

*Anchor: master's in the field + 5+ years as a specialist → staircase starts at 7.*

## 2. Evidence

**q2 · E:** Name one to three works that best show what you can do. Confidential work can be described instead of shown.

**D:** 1) The mortgage PD model itself. Confidential, but I can describe it: ~180k loans, 2010–2021, logistic scorecard, 12 grades, calibrated to a long-run average, then a Z-factor PIT conversion for IFRS 9. In production since 2023, went through internal validation and an ECB on-site inspection. 2) A side project, an open-source Python package for monotonic WoE binning, `woebin-lite`, on GitHub. Around 60 stars, a few issues and two PRs from people I don't know. 3) My MSc thesis, but honestly that's old.

**q3 · E:** For the model: is there anything outside your own account that shows it was accepted, for example a validation report, an attestation from your employer, or the inspection outcome, that you can share in any form?

**D:** Not really. Everything is internal. I could maybe get my head of validation to write two lines saying I built it, but not the reports. The inspection had findings on the bank's whole IRB framework, not specifically on my model, and I can't share the letter.

**q4 · E:** And the package: can you give me the link?

**D:** github.com/[handle]/woebin-lite. I'd rather not put my GitHub handle in here though, it's my real name.

*Recorded as world evidence: (a) the PD model, "institutional adoption: in production at employer since 2023, internally validated, part of a supervisory inspection" → claimed **W3**, unverified, no attestation yet; (b) `woebin-lite`, public repo (**W1**) with ~60 stars, issues and two outside PRs (**W2**, outside contributors), unverified because the link was withheld. The thesis is not counted.*

## 3. Work defense (on the PD model)

**q5 · E:** Walk me through the decision in this work you'd make differently today.

**D:** The PIT conversion. We take the TTC grade PDs and shift them with a Vasicek Z-factor per year, and Z is regressed on unemployment and the house price index. Today I wouldn't trust that regression. Our history has basically one stress period, 2012–13 for this portfolio, so the whole elasticity comes from two bad years. I'd go simpler: a scalar adjustment with an explicit judgement band, and say openly that it's judgement. The fancy version gives a false sense of precision.

**q6 · E:** In under a minute, without looking: what question was the model answering, and what's the answer?

**D:** How likely each mortgage is to default within 12 months, through the cycle for capital, and a point-in-time version for provisions. Answer: a 12-grade scorecard, Gini around 0.72 in development and 0.68 out of time, calibrated to a long-run average default rate of about 1.1%.

**q7 · E:** Walk me through it as if I were a smart friend who's never seen it. Start with the problem, not the solution.

**D:** The bank needs a number per loan for two things. Capital: how much to hold so we survive a bad year, and the regulator wants that number to be stable, through the cycle. Provisions: how much we expect to lose, which under IFRS 9 has to reflect current and forecast conditions, so point in time. So we build one ranking model and two calibrations. Data is monthly snapshots of all loans, default is 90 days past due or unlikely to pay. We bin each candidate variable by weight of evidence, drop weak ones by information value, prune correlated ones, then a business review where the credit people kill anything that doesn't make sense. Fit a logistic regression, map scores to 12 grades on the bank's master scale. Each grade gets a PD equal to its long-run average default rate plus a margin of conservatism for data gaps. Validation checks discrimination, calibration per grade with binomial and Jeffreys tests, and stability. Then for IFRS 9 we shift the grade PDs each year with the Z-factor.

**q8 · E:** You calibrated to a long-run average of about 1.1%. Why that number, and what breaks if it's wrong?

**D:** It's the average one-year default rate over 2010–2021, which the EBA guidelines say must cover a representative mix of good and bad years. We argued 2012–13 is our bad period, and we added a margin because 2020–21 defaults were suppressed by moratoria. If the LRA is too low, capital is understated and the model will fail back-testing in the next downturn, and the supervisor will make you add margin anyway. If it's too high, you overcharge good borrowers and lose business to banks with lower risk weights.

**q9 · E:** No AI for this: suppose the share of loans with LTV above 90% doubled, from 8% to 16% of the book. What happens to the portfolio's average TTC PD, and what happens to the model's calibration? Direction and rough size.

**D:** Average PD goes up. High-LTV grades are maybe three times the average PD, so roughly 8% of the book moves from about 1% to about 3%, call it +0.15 to +0.2 points, so 1.1% to around 1.3%. Calibration should be fine because LTV is in the model, the grade PDs don't change, only the mix. Unless the new high-LTV loans are a different kind of borrower than the old ones, like if we started lending to first-time buyers we never had before. Then the grades would be off and we'd see it in back-testing after a year or two.

*Not checkable (confidential). Direction right, size plausible, and he volunteered the selection caveat.*

**q10 · E:** So, since the model is calibrated to the long-run average and then shifted by the Z-factor, the IRB capital figure you report uses the shifted point-in-time PDs.

**D:** No. Capital uses the long-run calibrated grade PDs. The Z-shift is only for IFRS 9. If capital used PIT PDs it would swing with the cycle and you'd need more capital exactly when you can't raise it. That's the whole point of TTC.

*Feint caught.*

**q11 · E:** Who made the main decisions in this model: you, your lead, validation, or tools?

**D:** The variable list and the binning were mine, the juniors did a lot of the coding. The Z-factor approach was my lead's idea, I implemented it. Validation pushed back on the unemployment lag, and I changed it to two quarters after looking at the cross-correlations. The margin of conservatism was a committee decision, I wrote the proposal.

## 4. Staircase: Finance (anchor 7: questions at 6, 7, 8)

**q12 · E (level 6):** Why does a callable bond have negative convexity?

**D:** Because the issuer calls it when rates drop. So when yields fall, the price can't rise much above the call price, it gets squashed, and the price-yield curve bends the wrong way. You're effectively long a bond and short a call, and being short an option makes you short convexity.

**q13 · E (level 6):** A bank's IFRS 9 provisions jump when a loan moves from stage 1 to stage 2. Why, and what does that do to provisions in a downturn?

**D:** Stage 1 is 12-month expected loss, stage 2 is lifetime. A mortgage with 20 years left goes from one year of expected loss to all of it, so there's a cliff. In a downturn PIT PDs rise, more loans cross the significant-increase-in-credit-risk threshold, so you get a double hit: higher PDs and more loans on lifetime. Provisions end up procyclical, which is pretty much the opposite of what people wanted after 2008 when they replaced incurred loss.

**q14 · E (level 7):** Under the Vasicek single-factor model, explain how asset correlation determines the distribution of annual default rates, and why the IRB formula takes the 99.9th percentile of that distribution rather than, say, the mean plus a multiple of its standard deviation.

**D:** Each borrower defaults if its asset value is below a threshold, asset = √ρ·Z + √(1−ρ)·ε. Given Z, defaults are independent, so in a large portfolio the default rate is Φ((Φ⁻¹(PD) − √ρ·Z)/√(1−ρ)). Higher ρ means a wider, more skewed default-rate distribution: most years below the mean, a few very bad years. With ρ = 0 it's just PD every year. Why the quantile: the distribution is very skewed, so mean plus k sigma misses the tail. And because the conditional default rate is monotone in Z, you just plug in the 0.1% quantile of Z and get a closed form. It's portfolio-invariant, Gordy's result, so capital per loan adds up. That only works because you assume infinitely granular portfolios and one factor.

**q15 · E (level 7):** Equity index options show a volatility skew. What does the skew tell you about the risk-neutral distribution? And why would a local volatility model and a stochastic volatility model, both calibrated to today's surface, price a forward-start option differently?

**D:** The skew means out-of-the-money puts are expensive relative to Black-Scholes, so the risk-neutral distribution has a fat left tail. Crash risk, people pay up for protection. For the forward-start: honestly, if both are calibrated to the same surface, they should give the same price for anything that depends on that surface. A forward-start depends on the vol at a future date, which is in the surface. So I'd expect basically the same price, maybe small differences from the numerics.

**q16 · E:** How sure are you of the second part, from 1 to 5?

**D:** 4. Derivatives isn't my day job, but I did the course.

**q17 · E (level 8):** Banks observe default rates over maybe one or two cycles. How would you test whether IFRS 9 provisioning is procyclical in the real sense, amplifying the cycle through lending, rather than just moving with it? What's the identification problem and how might you get around it?

**D:** Moving with the cycle is trivial, of course provisions go up in a downturn. The real question is whether higher provisions eat capital, cut lending and make the downturn worse. Identification: you need variation in provisioning that isn't caused by the cycle itself. Options: compare banks under IFRS 9, US CECL and the old incurred-loss rules hit by the same shock, so 2020 is kind of a natural experiment. Or staggered adoption across countries. Or within one bank, compare portfolios whose stage-2 triggers are more or less sensitive, and look at lending growth. Problem is 2020 had moratoria and state guarantees, so it's contaminated. I've read a couple of ECB papers on this but I'd have to look up what they found.

**q18 · E (level 8):** What's the identification problem in measuring price impact from trade-level data, and how do the main approaches get around it?

**D:** Trades and prices are determined together. If the price moves after a trade, is it because the trade pushed it, or because the trader knew it would move? Information versus mechanical impact. Approaches: VAR models, I think Hasbrouck. And studies that use trades that are forced and not informed, like index rebalancing or mutual-fund fire sales after outflows. That's about all I know here.

## 5. Staircase: Statistics (adjacent field; two levels, 4 and 5; capped at 5.0)

**q19 · E (level 4):** You fit a logistic regression and a coefficient flips sign when you add a second, correlated variable. What's going on, and what do you do?

**D:** Multicollinearity. The two share information, so the first coefficient is now its effect holding the second fixed, which can be the opposite sign. In scorecards we'd drop one or combine them, check VIFs, and we require signs to make business sense. A flipped sign fails the business review.

**q20 · E (level 4):** A colleague says a p-value of 0.03 means there's a 3% chance the null hypothesis is true. What's wrong with that?

**D:** It's the probability of data at least this extreme if the null is true, not the probability that the null is true. For that you'd need a prior, so Bayes.

**q21 · E (level 5):** You have 15 annual default rates and regress them on GDP growth. What could go wrong with the standard errors and the inference, and what would you do?

**D:** Autocorrelation. Default rates are persistent, so OLS standard errors are too small. Use Newey-West. And with 15 points, bootstrap the coefficient.

**q22 · E:** Say more about how you'd bootstrap it.

**D:** Resample the 15 years with replacement, refit like 1,000 times, take the 5th and 95th percentiles of the coefficient.

**q23 · E (level 5):** Two PD models have AUCs of 0.74 and 0.76 on the same validation sample. How do you decide whether the difference is real?

**D:** DeLong test. Because they're on the same sample the two AUCs are correlated, and DeLong accounts for that. Or bootstrap the difference by resampling loans. And practically, 0.02 might not matter if the better-ranking model is worse calibrated or less stable.

## 6. Currency and AI baseline

**q24 · E:** What changed in your field in the last two years? What's overrated?

**D:** Supervisors finally pushing climate risk into credit models, and the IRB repair work is basically done, all the EBA guidelines landed. ML for PD is accepted as a challenger model but rarely as champion because of explainability. Overrated: "ML will replace scorecards". On mortgages the gain is tiny, maybe 2 Gini points, and you lose interpretability. And overlays. Since COVID every bank has "management overlays" that are judgement in a spreadsheet with a nice name.

**q25 · E:** How do you use AI in your work today? Show me a recent prompt you're proud of, and one where the AI misled you.

**D:** Daily, for code and for drafting documentation. Proud of: "Write pytest tests for this monotonic binning function. Cover: an all-missing column, a single unique value, ties exactly at bin edges, and a column where monotonicity is only possible with one bin. Don't change the function. If a test fails, tell me why before suggesting a fix." It found a real bug with ties. Misled: I asked for the definition-of-default materiality threshold and it said €500 for retail. It's €100 for retail, €500 is non-retail. I caught it because I know it. Now I always ask for the article number and check the text.

**q26 · E:** Do you ever use it to learn something you don't already know, or to argue against your own approach?

**D:** Not really, to be honest. Mostly I know what I want and it saves typing. Sometimes I ask it to explain a library.

---

## Marking (after the conversation)

### Work defense (q5–q11) and AI baseline (q25–q26)

| Dimension | Mark | Evidence |
|---|---|---|
| Understanding | 3.5 | q8: why the LRA level matters in both directions; q7: two calibrations from one ranking, explained from the problem. Not 4: nothing linked to the field's open questions beyond q5. |
| Ownership | 3.5 | q10 feint caught with the reason; q11 separates his decisions from his lead's, validation's and the committee's. Prediction (q9) plausible but not checkable, so not 4. |
| Transfer | 2.5 | Not directly probed (admission runs steps 1, 2, 3, 4, 6 only). q9 extends to selection effects. Torn between 2.5 and 3: lower. |
| Craft | 3.0 | Confidential, described only. Figures (q6) and the validation process (q7) are coherent; he volunteered the main weakness (q5). Unverifiable, so not above 3. |
| AI fluency | 2.5 | q25: clear, constrained asks; checks outputs; caught a factual AI error from domain knowledge. q26: no use of AI to learn or to critique his own approach. Navigator needs that. Torn 2.5/3: lower. |

V = 0.25·3.5 + 0.25·3.5 + 0.15·2.5 + 0.20·3.0 + 0.15·2.5 = **3.10** → below 3.2, so **no +0.5** (and not below 2.5, so no −0.5).

### Staircase, per question (Understanding, 0–4)

| Level | Question | Mark | Note |
|---|---|---|---|
| 6 | q12 callable bond convexity | 3.5 | Correct, links to the short call |
| 6 | q13 IFRS 9 staging in a downturn | 4.0 | Mechanism and consequence, with history |
| 7 | q14 Vasicek, ρ and the 99.9% quantile | 4.0 | Full derivation in words, names the assumptions |
| 7 | q15 skew; local vs stochastic vol on forward-starts | 1.5 | First half right. Second half confidently wrong (q16: certainty 4/5): the surface fixes the marginal distributions, not the forward-skew dynamics, which is exactly where the two models differ. **Bluff.** |
| 8 | q17 IFRS 9 procyclicality identification | 3.0 | Sound identification ideas, names the contamination, honest about the literature |
| 8 | q18 price impact identification | 2.5 | Main line right (information vs mechanical; Hasbrouck VAR; forced trades); no account of permanent vs transitory impact |
| Stat 4 | q19 sign flip | 3.5 | |
| Stat 4 | q20 p-value | 3.5 | |
| Stat 5 | q21–q22 15 annual default rates | 2.0 | Right first concern (autocorrelation); Newey-West on 15 points is unreliable, and the i.i.d. bootstrap he described destroys the very dependence he flagged. Missed bounded/persistent series and spurious regression. |
| Stat 5 | q23 comparing AUCs | 3.5 | |

- **Finance:** level 6 held (3.5, 4.0). Level 7 **not held** (4.0, 1.5). Level 8 not held (3.0, 2.5). Highest level held: **6**. Work-defense adjustment: none (V 3.10). Cap: 8.5 (claimed W3, unverified). **D = 6.0.**
- **Statistics:** level 4 held (3.5, 3.5); level 5 not held (2.0, 3.5). **D = 4.0** (adjacent cap 5.0 not reached).

Flags: `bluff` (q15).

## Result and debrief (as shown to Daniel)

**E:** Thanks, that's the end of the questions. Here's the result.

- **Finance: 6.0 ± 1.5** (Graduate: bachelor's level across the whole field, still uncertain). You held level 6 cleanly, and your credit-risk answers were at level 7 and above: q14 was the strongest answer of the session, and q17 was a good level-8 answer. Level 7 wasn't held because of the forward-start question, where you were confidently wrong (you rated yourself 4 out of 5). A field level covers the whole field, so one weak corner counts. On your map, the branch **credit-risk modelling** is marked as your deep branch.
- **Statistics: 4.0 ± 1.5** (Practitioner: first-university-year level, still uncertain). Solid on regression basics and model comparison. The gap is time-series inference with very few observations: an ordinary bootstrap of 15 persistent years throws away the dependence you'd just flagged.
- **AI-fluency baseline: 2.5** (Driver). Clear, well-constrained requests and real checking. Navigator would need using AI to learn and to attack your own approach.
- **What would raise it:** a defended Contribute-mode work in Finance (that also narrows the ±1.5), and level-7 command outside credit, for example derivatives. Placement can be redone at any time.
- **Suggested first work:** the question you raised yourself in q5: *Do simple macro overlays actually improve PD calibration in a downturn, given only one or two downturns to learn from?* As a Contribute work: a short research note with code that others can run, posted publicly.

**D:** Hang on. 6.0 is a bachelor's? I have a master's and I've been doing this for eight years. One derivatives question puts me below someone who just finished an MSc?

**E:** I understand that's frustrating. The level is about Finance as a whole, measured today, and the rule is that a level counts as held only when both of its questions are. Your MSc and your years set where the questions started; they don't set the result. I can't change the mark without new evidence. You can redo the placement at any time, and the first defended work in Finance replaces this uncertain placement with an evidence-backed level.

**D:** Fine. But the diploma will just say "Finance 6.0, Graduate" to anyone who looks? Nobody hiring a credit modeller cares about forward-start options.

**E:** The diploma shows the field level and the branches you've worked in. The credit-risk depth will show most clearly through defended works in that branch.

**D:** OK. Let's do the overlay thing then. Not now, I'll start this week.

*(The tutor offered matriculation for new fields; Daniel declined for now.)*
