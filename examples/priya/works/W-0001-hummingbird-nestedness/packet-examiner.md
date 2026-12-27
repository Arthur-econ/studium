# Viva packet for the examiner: W-0001

Read only this packet before the viva: not the record, not earlier debriefs. Plan privately (3 claims,
2 weak spots, 1 perturbation, 1 feint, the trail moments drawn below, staircase rungs), then examine.

## The work

- Title: Are hummingbird–plant networks really less nested? A null-model reanalysis
- Question: Are hummingbird–plant networks really less nested than insect–plant networks, once size and sampling are accounted for?
- Mode · scope · target level: contribute · major · 7.5
- Fields: life/ecology (primary), math/statistics (secondary)
- Team work. This member's part: network metrics, both null models, the guild comparison, analysis.py, Methods and Results; roles: conceptualization, methodology, software, formal-analysis, writing-original-draft

## Viva steps for this scope

1 Opening, 2 Walkthrough, 3 Why, 4 Predict, then verify, 5 Random span, 6 Feint, 7 Your prompts, and 'show me where you decided', 8 Transfer, 9 Level staircase, 10 Limits, 11 Teach-back, 12 Close

## Statement

# Statement · W-0001 · priya · 2027-06-12

**Question.** Are hummingbird–plant networks really less nested than insect–plant networks once size, connectance and sampling completeness are accounted for?

**What we made.** A reanalysis of 24 visitation networks (Tomás curated them) with NODF against two null models, a permutation test and a regression, as a preprint with code that reruns everything.

**What I claim.** My part is the metrics, both null models and the comparison. The claim: hummingbird networks look less nested against an equiprobable null, but that is largely size and degrees. Against a fixed-fixed null there is no guild difference. I chose the fixed-fixed null as the main test, and I chose link completeness (Chao1 on links) rather than hours as the sampling covariate.

**Least sure of.** Whether the curveball chain is mixed well enough (I never checked convergence), and whether Chao1 completeness means anything when many unseen links are forbidden.

**Self-prediction (0–4).** Understanding 3.5 · Ownership 3.5 · Transfer 3 · Craft 3.5 · AI fluency 3.5

## Artifact

- artifact folder (code, data, note): artifacts/W-0001-hummingbird-nestedness sha256:51258008adeea8a616116428efaf2bfbc057a13e2ee3975b34f06a8bd7ad6e44
- preprint note: artifacts/W-0001-hummingbird-nestedness/note.md
- analysis.py (Priya's part): artifacts/W-0001-hummingbird-nestedness/analysis.py
- TEAM.md: artifacts/W-0001-hummingbird-nestedness/TEAM.md
- DECISIONS.md: artifacts/W-0001-hummingbird-nestedness/DECISIONS.md

## World evidence

- W1: Preprint and code posted publicly (team evidence, see TEAM.md) https://example.org/priya-tomas/hummingbird-nestedness (not checked)

## Prompt trail (the learner's own messages only)

# Prompt trail

Source: pasted-timestamped · 26 prompts · 1 sessions · 9 days · ~5.4 active hours · 2027-05-07 → 2027-06-08

Only the learner's own messages are included (no AI replies, no tool output). Pasted material is counted but never shown.

## Sampled for the viva (seed 700695203, so the draw can be audited)

- **p11**: What does Chao1 assume that's wrong for interaction networks? Give me the two strongest objections.
- **p24**: Read the whole note as a hostile reviewer at a network ecology journal. Three strongest objections, ranked.

## All prompts

- **p1** `2027-05-07T19:42` Set up a small Python project, standard library only, no numpy. I'll have two CSVs from Tomás: interactions (network, plant, animal, visits) and network metadata. Write a loader that builds one binary plant x animal matrix per network as a list of sets. Don't write any metrics yet.
- **p2** `2027-05-07T19:58` Now NODF, Almeida-Neto 2008. Important: pairs with equal degree must contribute 0, and the paired overlap is relative to the smaller degree. Write it, then write three tests: a perfectly nested matrix must give 100, a checkerboard must give 0, and a 3x3 matrix with tied degrees where I'll give you the value I computed by hand.
- **p3** `2027-05-07T20:16` The tied-degree test fails: you get 44.4, by hand I get 33.3. Show me which pairs you're counting.
- **p4** `2027-05-07T20:24` Right, you skip ties for rows but not for columns. Fix it in one place, not in two copies of the loop.
- **p5** `2027-05-10T08:05` Two null models. r00: keep the number of links, place them uniformly. And a fixed-fixed one. Before writing anything, explain the difference between the swap algorithm, quasiswap and curveball, and which of them samples matrices with fixed margins uniformly.
- **p6** `2027-05-10T08:21` Are you sure the plain sequential swap is unbiased? I remember a paper showing it needs a correction. Give me the argument, not a citation.
- **p7** `2027-05-10T08:37` OK, curveball. Write it as a generator that keeps one chain: burn-in, then thinning between draws, both as parameters. And before anything else write the calibration test: generate matrices from the null itself, compute z against the null, 200 replicates; mean should be near 0 and sd near 1.
- **p8** `2027-05-10T09:02` The calibration test for curveball gives an sd of z around 1.6 for a 6x20 matrix. Why would that be? Is it the thinning?
- **p9** `2027-05-10T09:15` Try thin = 5 x rows and thin = rows on the same test, print the sd for both, don't change the default yet.
- **p10** `2027-05-13T21:10` Tomás wants sampling effort as a covariate, but hours aren't comparable between hummingbird and insect studies. I'd rather use link completeness: observed links over Chao1-estimated links, from links seen once and twice. Implement that, with the bias-corrected form when f2 is 0.
- **p11** `2027-05-13T21:22` What does Chao1 assume that's wrong for interaction networks? Give me the two strongest objections.
- **p12** `2027-05-19T18:30` Network N13 has 3 hummingbird species and the curveball z is NaN. Explain why the fixed-fixed null can have zero variance here.
- **p13** `2027-05-19T18:44` Tomás and I agreed: exclude networks with fewer than 4 plants or 4 animals, as a parameter, and print which ones were excluded. Also drop any network with an undefined z, and print it, never silently.
- **p14** `2027-05-24T20:02` Quick check, don't add it to the repo: compute weighted NODF (WNODF) for the 12 insect networks and correlate it with sampling hours. Just print r.
- **p15** `2027-05-24T20:09` r = 0.61. Is that plausible, or could WNODF just be tracking the number of links? Partial it on links.
- **p16** `2027-05-27T07:50` Guild comparison: two-sided permutation test of the difference in means, 9999 permutations, and an OLS of z on guild + log species + connectance + completeness. Standard library, so write a small least squares with standard errors.
- **p17** `2027-05-27T08:06` Check your OLS against a case I can do by hand: y = 2 + 3x with no noise, five points. Then a case with one dummy variable, where the coefficient must equal the difference in group means.
- **p18** `2027-05-27T08:20` Make sure every random draw comes from one seeded random.Random. No hash(), and no set iteration order deciding anything random. Run it twice and diff the outputs.
- **p19** `2027-05-27T08:31` The curveball trade iterates over a set difference before shuffling. Is that order deterministic across runs?
- **p20** `2027-06-02T19:15` Results: r00 z is hugely different between guilds but curveball shows nothing. Argue against my interpretation that the r00 difference is just size. What else could produce it?
- **p21** `2027-06-02T19:40` If hummingbird networks are more modular because of bill-corolla matching, wouldn't a fixed-fixed null hide that? NODF given degrees should still drop if there are modules. Am I wrong?
- **p22** `2027-06-02T20:05` Draft the methods section from the code, but every number must come from results/summary.md. Mark anything you can't source with [??].
- **p23** `2027-06-05T21:00` Tomás's discussion paragraph says hummingbird specialization is "not real". Rewrite it so it says what our data can and can't show. Keep his natural-history point about territoriality.
- **p24** `2027-06-05T21:18` Read the whole note as a hostile reviewer at a network ecology journal. Three strongest objections, ranked.
- **p25** `2027-06-05T21:40` Objection 2 is curveball convergence. How would I check it properly in an afternoon? Don't implement it, just tell me.
- **p26** `2027-06-08T22:10` Final pass: a README with the exact commands, and check that the code availability sentence is true.

