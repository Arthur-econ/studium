# Prompt trail: W-0001 (macro overlays and PD calibration)

- **Source:** pasted. Daniel copied his own messages from a Claude.ai project ("overlay note") into this file on 2027-02-07. AI replies are not included. Timestamps are from the Claude.ai conversation view (CET).
- **Reviewed by the learner:** yes. One prompt removed (p27, referenced internal bank figures). Pasted code and drafts are marked, not shown.
- **Not included:** time spent writing the note in a text editor and running the code locally, which has no prompts.

## Prompts

### Session 1 · Tue 2027-01-12
- **p1** `20:41` I want to write a short research note: do simple macro overlays improve PD calibration in downturns, when the history has only one or two downturns? I can't use bank data. Plan: simulate a retail portfolio with a one-factor Vasicek model where the systematic factor is partly GDP and partly something unobserved, fit a TTC logit on the first half, test overlays on the second half. Before we write code: what's wrong with this plan?
- **p2** `20:58` Fair point on the DGP being Vasicek making the Vasicek overlay look good. Let's keep Vasicek as the main DGP but add a second one. What's a reasonable non-Vasicek alternative for conditional PDs that a practitioner would accept?
- **p3** `21:10` ok, logit shift: logit(PD_t) = logit(PD_ttc) - gamma*Z_t. what gamma gives roughly the same downturn severity as rho=0.15 in vasicek? rough number is fine
- **p4** `21:22` Write the simulation: 24 years, 5000 obligors/year fresh cross-section, two features (score, LTV), true TTC PD from a logit, Z_t = 0.8 g_t + 0.6 u_t, g AR(1). Two engineered downturns at years 6-7 and 18-19. numpy + scipy only.

### Session 2 · Thu 2027-01-14
- **p5** `21:05` *(+2,140 pasted chars: code)* the downturn years have LOWER default rates than the good years. something's backwards
- **p6** `21:19` are you sure about the sign convention? in Basel the conditional PD is N((G(PD) + sqrt(R) G(0.999))/sqrt(1-R)) which has a plus. so which is it
- **p7** `21:34` ok so it's plus with the quantile of the bad tail, minus with Z if negative Z is the bad state. I'll use asset = sqrt(rho)Z + sqrt(1-rho)eps, default if below threshold, so minus. fix it that way and add a comment
- **p8** `21:50` now the models: M0 logit on x1,x2 pooled over years 1-12. M1 scalar overlay: regress log(ODR_t / mean PD_t) on g_t over training years, apply exp(a + k g). M2 Vasicek Z-shift: invert each training year's ODR to a Z_hat given rho, regress Z_hat on g, apply. M3: put g in the logit. write them
- **p9** `22:12` why does the bisection for Z_hat need the mean of shifted PDs rather than shifting the mean PD? isn't it the same

### Session 3 · Sat 2027-01-16
- **p10** `14:10` what metrics should I use to judge calibration in a downturn year? I was going to use Brier but I suspect it's dominated by noise
- **p11** `14:31` ok: predicted/observed ratio over the downturn years, the same in benign test years, Brier, and a per-year binomial-type test. for the test use normal approx with sum p(1-p), one-sided 99%. I know it ignores correlation, I'll say so in the note.
- **p12** `14:52` write the metrics + a monte carlo loop over replications, report median and 5-95%
- **p13** `15:20` give each scenario/DGP combination its own random stream derived from the main seed so the cases are independent
- **p14** `15:41` runtime is 6 minutes for 100 reps. profile it
- **p15** `15:58` the bisection calls norm.ppf every iteration on 5000 values, precompute it. do that
- **p16** `16:20` first results: in the macro-led scenario all three overlays are within 0.02 of each other. that surprises me, I expected the Vasicek shift to clearly win on Vasicek data. is there a reason they'd be so close or is it a bug?
- **p17** `16:38` convince me: compute by hand for one year what exp(a+kg) and the Z-shift give for the mean PD when g=-2. are they close because the shift is small in log space?

### Session 4 · Tue 2027-01-19
- **p18** `20:30` credit-led scenario: the scalar overlay gives 0.34 vs 0.37 for no overlay in the downturn. so the overlay makes the downturn WORSE. why?
- **p19** `20:51` right, the intercept a is negative because the TTC average includes downturn A and the benign years are below it. so the overlay first pulls everything down and the small GDP move doesn't make up for it. that's actually a good point for the note
- **p20** `21:15` argue against my whole setup as a hostile model validator would. be harsh
- **p21** `21:37` the "you get out what you put in" point. how do people in the literature deal with that when they use simulation studies to evaluate credit models?

### Session 5 · Sat 2027-01-23
- **p22** `10:02` add an option to set the rho the Z-shift model assumes separately from the rho in the data, so I can test misspecification
- **p23** `10:25` if the data has rho=0.30 but the model assumes 0.15, I'd expect the Z_hat to be bigger in magnitude to compensate, and the downturn fit to still be ok because the regression absorbs it. is that right?
- **p24** `10:48` ran it with 20 reps: the ratios are about the same, confirms it. the mis-specified rho mostly changes the slope m. ok
- **p25** `11:05` what's the right way to show uncertainty of k estimated from 12 years with one downturn? the MC spread over replications, or a bootstrap within one replication?
- **p26** `11:30` I'll report the MC spread, it's cleaner and it's what a bank would face: one draw of history. write the elasticity line into the summary
- **p27** `12:10` *[removed by learner: referenced internal bank overlay figures]*

### Session 6 · Wed 2027-01-27
- **p28** `21:00` Draft an outline for a 6-page research note for practitioners. Sections: question, setup, results, what it means for IFRS 9 overlays, limitations. I'll write the text myself, give me just headings and one line each
- **p29** `21:20` what are the standard references for the Z-factor approach to PIT/TTC conversion? only give me ones you're sure exist, with year and venue
- **p30** `21:41` Belkin Suchower Forest 1998 — is that CreditMetrics Monitor? and is Aguais et al the one on PIT-TTC ratings frameworks, which year? if you're not sure say so
- **p31** `22:05` what does IFRS 9 actually say about forward-looking information, paragraph number? I'll check the text myself

### Session 7 · Sun 2027-01-31
- **p32** `15:00` *(+3,870 pasted chars: draft of the results section)* tighten this. don't add claims. keep my numbers
- **p33** `15:35` you changed "no improvement" to "a modest improvement" in the credit-led paragraph. that's wrong, the numbers show no improvement. revert
- **p34** `16:02` is it fair to say Brier is useless for this? or just insensitive? give me the decomposition argument
- **p35** `16:30` calibration-refinement decomposition: so the calibration term is tiny relative to refinement when PDs are ~2%. ok I'll say "insensitive" and give the numbers
- **p36** `17:05` write a README section on how to reproduce every number in the note

### Session 8 · Wed 2027-02-03
- **p37** `20:45` final read of the note as a skeptical head of model validation. list the 5 weakest sentences
- **p38** `21:10` point 3 is fair, I claim "reproducible". is the code actually deterministic with a fixed seed?
- **p39** `21:25` ok good. last: a 3-sentence abstract, plain English, no hype

### Session 9 · Fri 2027-02-05
- **p40** `19:30` I'm posting this on my blog and LinkedIn. write a 4-line LinkedIn post, no emojis, no "excited to share"
