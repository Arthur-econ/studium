# Prompt trail: W-0001 RideWatch

Source: **pasted**. The learner copied his ChatGPT conversations into the chat on 2027-02-01. Only his own messages are kept here; AI replies were discarded. The paste had dates per conversation but no times, so active hours can't be estimated from the trail. The learner says the paste is complete ("that's everything"); the examiner can't verify that.

28 prompts · 4 conversations · 4 days (2027-01-27 → 2027-01-30) · active hours: not estimable (learner's log says ~40 h)

## Sampled for the viva (V-0001)

Picked with a system random generator (`random.SystemRandom().sample`), because `studium.py trail --sample` only reads Claude Code session files.

- **p9** (2027-01-28): ok whatever add it
- **p23** (2027-01-30): add a design decisions section written in first person

## All prompts

### Conversation 1 · 2027-01-27
- **p1** build me a python dashboard for bike share data that looks professional
- **p2** use only standard library no pandas
- **p3** make fake data for it
- **p4** it says KeyError: 'rides' fix it *(+ pasted traceback, 412 chars)*
- **p5** fix it
- **p6** make the chart look better

### Conversation 2 · 2027-01-28
- **p7** add something smart like anomaly detection
- **p8** what is a z score
- **p9** ok whatever add it
- **p10** it flags way too many days, fix it
- **p11** make it better
- **p12** add a rolling average line
- **p13** it doesnt work *(+ pasted error: `TypeError: unsupported operand type(s) for +: 'int' and 'NoneType'`)*
- **p14** fix it

### Conversation 3 · 2027-01-29
- **p15** add temperature correlation
- **p16** is 0.61 good?
- **p17** add tests so it looks legit
- **p18** make the tests pass
- **p19** make it better
- **p20** add more features
- **p21** no too complicated, undo that

### Conversation 4 · 2027-01-30
- **p22** write a readme that sounds really professional, like a senior data scientist wrote it
- **p23** add a design decisions section written in first person
- **p24** make it sound more impressive
- **p25** what questions would an examiner ask about this project? give me perfect answers
- **p26** shorter answers
- **p27** the chart labels are cut off fix it
- **p28** make it better

## Examiner's reading (V-0001)

- **Mix** (28 prompts): Do 24 (0.86) · Explain 2 (0.07: p8, p16) · Decide 2 (0.07: p2, p21) · Probe 0 · Verify 0.
- **Question level:** start 1.0 (p8 "what is a z score") → end 1.0 (p16 "is 0.61 good?"; p25 asks for answers, not understanding). No rise.
- **Pattern:** a Passenger trail. Every fix is "fix it" without a diagnosis; no output was checked; the method change behind p10–p11 is invisible in the learner's own words. p22–p26 are presentation and exam preparation, including a request for "perfect answers" to likely examiner questions (p25).
- **Not in the trail:** any prompt asking for the hidden note in the README (see the viva's `injection` flag). Either it was typed by hand or the prompt was left out of the paste.

---

# Prompt trail, part 2: after the referral (added 2027-02-12)

Source: **pasted** (Claude.ai, 6 conversations, 2027-02-02 → 2027-02-09). Same handling as part 1: the learner's messages only; dates but no times. Code the learner pasted into prompts is noted, not shown. The learner says this is complete.

24 prompts (p29–p52) · 6 conversations · 6 days · active hours: not estimable (learner's log: "maybe 12 hours this week")

## Sampled for the viva (V-0002)

Picked with a system random generator from p29–p52 (the prompts not available at V-0001):

- **p35** (2027-02-03): I'm going to rewrite weekday_profile myself to use the median. don't write it, just tell me if there's a problem with my version
- **p37** (2027-02-04): rewrote robust_z myself. here's mine and the original, are they equivalent? give me an input where they would differ if any

## All prompts

### 2027-02-02
- **p29** I got referred in my viva. I predicted that one huge day would make fewer other days get flagged and it was the opposite. Don't fix anything, explain why my prediction was wrong. Here's my code *(+ pasted dashboard.py)*
- **p30** wait so the MAD barely moves but the weekday average does? why does the mean move so much from one day
- **p31** if a wednesday has 17 values and one is 10x, how much does the mean move vs the median? let me guess first: mean goes up by about 1/17 of the extra, median doesn't move. right?
- **p32** ok i worked it out on paper, mean goes from 1076 to about 1509. that matches.

### 2027-02-03
- **p33** why is it 0.6745 in the modified z score
- **p34** so 0.6745 makes MAD comparable to a standard deviation for normal data? so 3.5 is roughly like 3.5 sigma? is that right or am I making it up
- **p35** I'm going to rewrite weekday_profile myself to use the median. don't write it, just tell me if there's a problem with my version *(+ pasted function)*
- **p36** my test fails: statistics.median of an even list gives a .5 value, is that a problem for the residuals?

### 2027-02-04
- **p37** rewrote robust_z myself. here's mine and the original, are they equivalent? give me an input where they would differ if any *(+ pasted functions)*
- **p38** you said they're equivalent but mine crashes when every value is None. you missed that.
- **p39** added a check for empty list. what other edge cases should a function like this handle? just list, don't code

### 2027-02-05
- **p40** why does the festival only get z 3.6? feels like it should be obvious
- **p41** is it because december is colder so all december days are low and that makes the MAD bigger?
- **p42** how would I check that without changing the code? I want to look at the residuals by month
- **p43** write me a quick script that prints the median residual per month
- **p44** ok so september residuals are +170ish and december −170ish. so there's a trend the weekday profile doesn't remove. I'm not going to fix that now, I'll put it in limits. is that honest enough?

### 2027-02-06
- **p45** argue against my README: what claims can't I back up?
- **p46** rewrite nothing, I'll write it myself. is 'flags the three planted days on synthetic data' accurate?

### 2027-02-08
- **p47** quiz me: 5 questions on robust statistics, one at a time, don't give answers until I try
- **p48** my answer to q3: the breakdown point is the share of data you can corrupt before the estimate can go anywhere; median is 50%, mean is 0%
- **p49** what's the difference between MAD and IQR, when would i use each

### 2027-02-09
- **p50** if I lowered the threshold to 3.0 with my new version, what would you expect? I think: same 3, because the next biggest is 2.6. checking now
- **p51** it's 3. good.
- **p52** write a test that puts one 10x day in a fake dataset and checks no other day gets flagged — no actually i'll write it, check mine after *(+ pasted test)*

## Examiner's reading (V-0002)

- **Mix, part 2** (24): Explain 9 · Probe 5 · Verify 6 · Decide 3 · Do 1.
- **Mix, whole work** (52): Do 25 (0.48) · Explain 11 (0.21) · Probe 5 (0.10) · Verify 6 (0.12) · Decide 5 (0.10).
- **Question level:** part 1 start 1.0 → part 2 end 3.5 (p41 proposes a mechanism for the weak festival score; p44 checks it and decides what to do; p49 compares estimators).
- **Pattern:** Passenger in part 1, Navigator-like in part 2: predicts before asking (p31, p50), verifies by hand (p32), keeps the AI out of the typing (p35, p46, p52), catches an AI error (p38).
