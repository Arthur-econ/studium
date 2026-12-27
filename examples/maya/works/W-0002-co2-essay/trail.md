# Prompt trail: W-0002 · the 0.04% essay

Source: **pasted**. Maya copied her side of one Claude.ai conversation (on her phone and laptop) into the viva packet on 2027-01-16. She reviewed it and removed nothing. Only her own messages are included. The draft she pasted at p17 is kept as `artifacts/W-0002-co2-essay/draft-v1.md`.

22 prompts · 3 sittings · 3 days (2027-01-11 → 2027-01-14) · ~3.25 h in the chat by her own estimate, plus ~45 min writing the first draft by herself.

## Sampled for the viva

Picked at random (Python `random.SystemRandom().sample`, 2 of 22):

- **p8**: "give me an example of something tiny in amount that has a big effect, for the essay"
- **p20**: "my friend jonas says co2 is plant food so more is good. what do i say to that"

## All prompts

### Sitting A · Mon 2027-01-11 · ~17:00–18:00 (phone, on the bus)

- **p1** why does co2 heat the planet if its only 0.04% of the air. explain simple
- **p2** wait so its not the ozone hole? i always thought those were the same thing
- **p3** what does infrared mean. is it like heat
- **p4** so the sun light goes in and the earth sends heat back out as infrared and co2 catches that?
- **p5** but why doesnt oxygen or nitrogen catch it, theres way more of them
- **p6** whats a dipole. i stopped chemistry after 10th grade
- **p7** ok so basically molecules with 2 of the same atom cant wiggle the right way to catch infrared. is that a fair way to say it
- **p8** give me an example of something tiny in amount that has a big effect, for the essay

### Sitting B · Wed 2027-01-13 · ~20:00–21:15 (laptop)

- **p9** is it true that without the greenhouse effect earth would be -18 degrees?? whats the source
- **p10** how did they figure out co2 absorbs heat in the first place
- **p11** who was tyndall, the studium thing mentioned him
- **p12** wait if water vapour is the biggest greenhouse gas why does everyone only talk about co2
- **p13** explain the feedback thing again. i dont get why water vapour "follows" the temperature
- **p14** how much co2 is in the air now in ppm and how much was it before factories
- **p15** ok i want to do my own comparison. i want to work out how many co2 molecules are in one breath. dont tell me the answer, tell me what i need
- **p16** i got about 10^19 molecules per breath. i did 0.5 liters / 22.4 = 0.022 mol, x 6x10^23, x 0.0004. is that right

### Sitting C · Thu 2027-01-14 · ~21:30–22:30 (laptop)

- **p17** heres my draft, fix grammar and make it flow but dont change what i say: [draft, ~400 words; kept as draft-v1.md]
- **p18** you changed "the co2 bounces the heat back down" to "re-emits it in all directions, partly back towards the surface". whats the difference, is bouncing wrong
- **p19** is the ink comparison good or is it misleading
- **p20** my friend jonas says co2 is plant food so more is good. what do i say to that
- **p21** ok whatever logarithmic means lol. is the essay good enough now
- **p22** check all the numbers in my essay are right pls

## Examiner's summary (rated 2027-01-16)

- **Mix** (22 prompts): Do 3 (0.14: p8, p17, p21) · Explain 8 (0.36) · Probe 5 (0.23: p2, p5, p18, p19, p20) · Verify 4 (0.18: p7, p9, p16, p22) · Decide 2 (0.09: p4, p15)
- **Question level**: start ≈ 1.0 ("explain simple", "is it like heat") → end ≈ 2.0 (p18 notices the AI's polish changed the physics; p19 asks whether her own analogy misleads; p15 asks for the method, not the answer)
- **Highlight**: p15–p16. She asked for the method instead of the answer and did the breath calculation herself, landing within a factor of 2 (true value ≈ 5 × 10¹⁸).
- **Weak spots**: p21 waves away "logarithmic". p22 hands the number check to the same AI. The ink comparison came from the AI (p8).
