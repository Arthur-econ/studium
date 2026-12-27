# Prompt trail: W-0001 savings simulator

Source: **pasted**. Maya copied her side of one ChatGPT conversation into the viva packet on 2027-01-09. She reviewed it and removed nothing. Only her own messages are included, not the AI's replies.

28 prompts · 3 sittings · 3 days (2027-01-05 → 2027-01-08) · ~3.8 hours by her own estimate. The chat export has no per-message times, so the times below are session-level, from Maya.

## Sampled for the viva

Picked at random (Python `random.SystemRandom().sample`, 2 of 28), because `studium.py trail --sample` only reads Claude Code sessions:

- **p22**: "show both normal euros and todays euros next to each other"
- **p24**: "ok heres what i want to say to him, does this make sense or am i wrong somewhere: [draft]"

## All prompts

### Sitting A · Tue 2027-01-05 · ~20:10–21:40

- **p1** ok so i want to make a program that shows how much money i'd have if i save 300 euros now vs later. i have never coded anything. can you just write it and tell me how to run it
- **p2** how do i run python on a mac?? i typed python savings.py and it says command not found
- **p3** ok it works!! it says 300 becomes 8,259 at 67?? thats with 7% right. where does 7% come from, is that like what a bank gives
- **p4** wait my bank gives me 0.5% lol. so this is fake?
- **p5** whats an index fund in normal words
- **p6** can you make it compare starting at 18, 28 and 40 with the same 300
- **p7** now do the thing from the question. 1000 at 20 vs 3000 at 40, until 67
- **p8** you wrote in your message that 1000 at 20 becomes about 30,000 but the program says 24,046. which one is right
- **p9** ok i did 1.07^47 x 1000 on my phone calculator and got 24045.7 so the program is right and you were wrong lol
- **p10** why does it get so big at the end tho. like most of the money comes in the last 10 years?

### Sitting B · Wed 2027-01-06 · ~18:30–19:35

- **p11** my dad says the stock market isnt 7% every year, some years it crashes like 2008. can the program do that
- **p12** what does rng.gauss(RATE, VOLATILITY) mean
- **p13** so VOLATILITY = 0.16 is like how crazy the ups and downs are?
- **p14** why 0.16 and not something else, did you make that up
- **p15** why do we need to run it 1000 times
- **p16** the median is lower than the fixed 7% one. that cant be right if the average is still 7%. is there a bug
- **p17** explain that again but simpler. like im 12
- **p18** ok so if you lose 50% you need +100% to get back. thats actually crazy. can you put that in the program as a note
- **p19** can it show the worst 10% too. and the best

### Sitting C · Fri 2027-01-08 · ~21:00–22:15

- **p20** add inflation. my friend said 1000 euros in 2076 is worth way less
- **p21** is 2% inflation normal? it was way higher in 2022 right
- **p22** show both normal euros and todays euros next to each other
- **p23** my dad says i should put it in a savings account because stocks are gambling. is he right
- **p24** ok heres what i want to say to him, does this make sense or am i wrong somewhere:
  > you were right that i should start now but not in the bank because 0.5% is nothing, it has to be in an index fund which gives 7%. 1000 at 20 is 24000 at 67 and 3000 at 40 is only 18600 so time matters more than how much. even with random years it still wins.
- **p25** is this enough for the viva thing or do i need more
- **p26** help me make this half page sound less like a school essay but keep my words pls
- **p27** what does for year in range(start_age, RETIRE_AGE) do exactly. does it count 67 or not
- **p28** last thing can you put comments in the code so i can explain it

## Examiner's summary (rated 2027-01-09)

- **Mix** (28 prompts): Do 10 (0.36) · Explain 10 (0.36) · Probe 4 (0.14: p4, p14, p16, p23) · Verify 2 (0.07: p8, p9) · Decide 2 (0.07: p24, p25)
- **Question level**: start ≈ 1.0 ("how do i run python", "whats an index fund") → end ≈ 2.0 (p16 treats a surprising result as a possible bug; p23 weighs a counter-claim; p27 checks a loop boundary)
- **Highlight**: p8–p9. She noticed the AI's prose said ~€30,000 while the program said €24,046, then settled it with a hand calculation. That's one caught AI error.
- **Missing**: no tests and no second source for the 7% or 16% figures. p14 asked "did you make that up", but she didn't follow up on the answer.
