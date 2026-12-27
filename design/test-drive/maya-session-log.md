# Maya: simulated session log (test drive of Studium 0.1.0)

This is the simulated conversation that produced `examples/maya/`. One agent played both sides. **Studium** lines follow the skill's instructions literally. **Maya** lines are an 18-year-old with no coding background, written to know only what she would know. Timestamps are simulated. Viva transcripts are not repeated here: they're verbatim in `examples/maya/works/W-…/viva-V-….md`.

---

## Session 1 · Mon 2027-01-04 · 19:32–20:21 (≈ 50 min) · matriculation + first brief

**Maya:** /studium

*(The skill runs `status`. There's no record, so it routes to **Start**.)*

**Studium:** Hi, welcome to Studium. One question before anything else: are you starting fresh, or do you already have a degree, a career or work in some field?

**Maya:** starting fresh i guess? i finished school in june and ive been working in a café since. i have no idea what to study tbh thats kind of why im here

**Studium:** That's exactly what the first session is for. Here's how this works, in one breath. You learn anything you want, any way you want, with any AI. When you've made something (an essay, a little program, an experiment, whatever), you defend it in a short conversation called a *viva*. That's the only way your levels grow. There are no grades and no fixed courses, and your diploma is a living record of what you've made and defended. It never closes.

We'll start with questions, not subjects. First one: what's something you looked up recently just because you wanted to know?

**Maya:** um. ok this is dumb but my spotify wrapped said my top genre was "bedroom pop" and i looked up who even decides genres. also how much rent is in the city bc my friend lena is moving out and she said its like 900 for a tiny room which is insane

**Studium:** Not dumb at all. Who names a genre and why rent is so high are both proper research questions. Second one: what do you use every day but couldn't explain how it works?

**Maya:** my bank app? like the money isnt actually anywhere right its just a number. and the bus app. it says 4 min and then its 9 min and then the bus comes in 2. how does it not know

**Studium:** Ha, the bus app that lies. That one has a real answer, and it's more interesting than "the app is bad". Third: what's an argument you've had where you felt right but couldn't prove it?

**Maya:** my dad keeps saying i should start saving now. i have like 300 euros lol. i said it doesnt matter until i have a real salary, saving 20 euros a month does nothing. i still kinda think im right but i couldnt explain why

**Studium:** Good. That's an argument with numbers in it, so it can be settled. Last one: if you had a completely free year, what would you be doing at 10am on a Tuesday?

**Maya:** probably sitting in a café in some big city i dont know, making beats on my laptop. or just walking around a new city. honestly idk

**Studium:** Cities, music, money. Hold on to those. Now a quick game: below are 14 questions from all over. Pick the 3 or 4 that pull at you. Don't think too hard.

1. How did "literally" end up meaning "figuratively", and who decides?
2. Why does ice float when almost every other solid sinks in its own liquid?
3. How can a message be secret if everyone can see it being sent?
4. Can you learn a skill faster by teaching it?
5. Why does €1,000 saved at 20 beat €3,000 saved at 40?
6. Why do traffic jams appear when nobody crashed?
7. What makes a logo instantly recognisable from three lines?
8. Why are there exactly as many even numbers as whole numbers?
9. How can two siblings with the same parents look nothing alike?
10. How does a video with no famous people get 50 million views?
11. How does a 400-tonne plane stay in the air?
12. Why do placebos work even when you know they're placebos?
13. Was the fall of Rome a fall at all, or just a change of management?
14. If CO₂ is only 0.04% of the air, how can it heat the whole planet?

**Maya:** 5 obviously (my dad would love that one 🙄). 6 and 10. and 12 sounds kind of wild?? wait 8 is that even true, there have to be more whole numbers

**Studium:** It's true, and it's one of the strangest ideas in maths. It can go on your map whenever you want. So: 5, 6, 10 and 12. Here are four starter questions. Three follow your pull, and the fourth is a **wildcard** from somewhere you didn't pick. That part's fixed on purpose: some people find their thing in the wildcard.

> **Is my dad right that I should start saving my €300 now?** Finance (branch: compounding and saving), with a bridge into Mathematics.
> *Sketch:* have an AI write a small savings simulator, then compare starting at 18, 20, 28 and 40, first with a fixed return, then with random good and bad years. Deliverable: the script and a half-page answer to your dad.

> **Why does the bus app say 4 minutes, then 9, then the bus shows up in 2?** Urban Studies (branch: public transport), with a bridge into Data Science.
> *Sketch:* log 15 real arrivals at your stop against what the app predicted, and explain where buses lose time (look up "bus bunching"). Deliverable: a small table or chart and a one-page explanation.

> **How does a song by someone nobody's heard of blow up?** Digital Culture (branch: virality), with a bridge into Music.
> *Sketch:* pick 5 songs from unknown artists that went viral in 2026 and trace each one's path from first upload to the charts. Deliverable: a short case study with a timeline per song, and the pattern you see.

> **Wildcard: if CO₂ is only 0.04% of the air, how can it heat the whole planet?** Climate Science, with a bridge into Physics.
> *Sketch:* write a ~700-word explainer that a sceptical friend would accept, including one comparison you work out yourself. Deliverable: the essay.

Want to edit, swap or replace any of these?

**Maya:** the co2 one sounds like school lol. but ok fine. can the song one be about spotify playlists instead of tiktok? like how a song gets onto the big playlists. thats what i actually wonder

**Studium:** Done: "How does a song by someone nobody's heard of end up on everyone's playlists?" Last step before we set up your record, and this one's yours alone. In about 100 words, **in your own words and without AI**: why are you here, and what would you love to be able to do a year from now? Typos welcome. It becomes the first entry on your diploma.

**Maya:** ok um. I'm here bc everyone keeps asking me what im going to study and I genuinly dont know and it stresses me out. I like cities and music and I want to understand money stuff so nobody can scam me lol. School was mostly learning things for tests and then forgetting them. I want to actually understand stuff and maybe make something real. In a year I want to know what Im into, like really into, and have made a few things I can show people. Maybe a little app or a song or idk. And win the argument with my dad.

**Studium:** Saved exactly as you wrote it. Your record's set up: four open questions on your map and eight fields marked as visited.

*(Registrar: `init`, then the statement, four questions Q-0001…Q-0004 and the visited fields are written into `record.json`.)*

Which sketch do you want to start with?

**Maya:** the money one. i want to prove my dad wrong

**Studium:** Love it, though fair warning: the sketch might prove him right. That's still a win, because you'll know *why*. It sits in **Finance** (branch: compounding), with a bridge into Mathematics, and probably a first taste of code.

Before diving in, a two-minute map of Finance so you know where you're standing:
- **Big questions:** what money is worth over time, how risk and return trade off, and why prices move.
- **Branches:** personal finance, investing, corporate finance, banking, markets.
- **Three classic results:** compound interest; diversification (don't put everything in one basket); and the finding that most professional stock-pickers don't beat a simple index fund over the long run.
- **Tools:** a spreadsheet, a calculator, a bit of Python.
- **Where beginners get stuck:** thinking "7% a year" means 7% *every* year, and mixing up the interest rate with the amount of interest.

Quick prediction before you build anything: €1,000 at 20 at 7% a year, left alone until 67. Roughly how much? Just guess.

**Maya:** idk like 5000? maybe 10000

**Studium:** Write that guess down. The script will tell you. Here's the brief I'd suggest:

- **Question:** Is my dad right that I should start saving my €300 now?
- **Deliverable:** a small Python savings simulator (fixed and random yearly returns, with an inflation adjustment) plus a half-page answer to your dad, in your words
- **Mode / scope:** Explore · Sketch (about 3–5 hours)
- **Fields:** Finance (primary, branch: compounding), with Software engineering (your first code) and Probability (random years) as secondary
- **Target level:** 2 in Finance
- **Done when:** the script runs, compares at least three starting ages with fixed and random returns, and your half-page says who's right and why, in your own words.

Use any AI you like to build it, and let it write the code. One thing: in the viva you'll be asked to predict what changing a number does, so make sure you own it. When you're done, come back and say "defend".

**Maya:** ok cool. can i use chatgpt or does it have to be you

**Studium:** Any AI. Just keep the chats, because you'll paste your side of them in before the viva.

*(Registrar: `works/W-0001-savings-sim/brief.md` written; `works[]` entry W-0001 with status `active`; Q-0001 → `active`.)*

---

## Between sessions · 2027-01-05 → 01-08 · Maya builds (≈ 3 h 50 min over 3 evenings)

Maya works in a separate AI chat. Her side of it is in `examples/maya/works/W-0001-savings-sim/trail.md`. The artifact is in `examples/maya/artifacts/W-0001-savings-sim/`.

---

## Session 2 · Sat 2027-01-09 · 11:05–11:52 (≈ 47 min) · viva V-0001

**Maya:** /studium defend

**Studium (examiner):** Before we start: I've been your tutor on this one, and examiners who've been friendly with you tend to go easy. I'd recommend a fresh session for the viva: open a new one and type `/studium defend W-0001`. Do you want to do that, or go ahead here?

**Maya:** cant we just do it now? i have like 40 min before my shift

**Studium (examiner):** Fine, we'll go ahead. I'll note that it wasn't a fresh session, and a second, independent marker will read the transcript cold. First, the packet. Please write your statement (under 200 words; AI can help): the question, what you made, what you claim, **what you're least sure of**, and your own guess at your marks from 0–4 on understanding, ownership, transfer, craft and AI fluency. Then the artifact, and your side of the AI chats.

**Maya:** wait how am i supposed to guess my marks, what even is transfer and craft

**Studium (examiner):** Fair question. Understanding: can you explain how and why. Ownership: are the decisions yours. Transfer: does the idea travel to other situations. Craft: is the thing itself good for its size. AI fluency: how well you learned and built with AI. Each is 0–4, and a guess is fine.

*(The skill gives no learner-facing version of the rubric, so the examiner improvised this one.)*

*(Statement → `works/W-0001-savings-sim/statement.md`. Artifact read in full. Maya pastes her chat; the examiner asks permission to store it, she removes nothing, and it's saved as `trail.md` with source `pasted`. Two trail moments sampled at random with Python, because `studium.py trail --sample` only works on Claude Code sessions. Private plan made. Viva: see `viva-V-0001.md`.)*

*(Debrief, second marking and spark rating: see the end of `viva-V-0001.md`.)*

---

## Session 3 · Sat 2027-01-09 · 11:55–12:04 · wildcard brief (same session, after the debrief)

**Maya:** ok what now. the cards thing. i guess wander? i have to do the co2 thing at some point

**Studium (tutor):** The CO₂ question is already your wildcard, so it counts as Wander. It sits in **Climate Science** (branch: greenhouse effect), with a bridge into Physics. Two-minute map:
- **Big questions:** what sets a planet's temperature, how fast it's changing, and what happens next.
- **Branches:** atmospheric physics, the carbon cycle, climate models, impacts.
- **Classic results:** Tyndall (1859) measured that CO₂ absorbs heat radiation; Arrhenius (1896) estimated the warming from doubling CO₂; the Keeling curve (CO₂ measured since 1958).
- **Tools:** reading, simple energy-balance arithmetic, and later, models.
- **Where beginners get stuck:** mixing up the greenhouse effect with the ozone hole, and thinking a gas has to be abundant to matter.

Before you look anything up: what's your current best guess for how 0.04% can matter?

**Maya:** honestly i thought it was the ozone hole thing? like the co2 makes a hole and the sun gets in more. or its like a blanket. one of those

**Studium (tutor):** Keep that guess. Your essay will tell you whether it survives. Brief:
- **Question:** If CO₂ is only 0.04% of the air, how can it heat the whole planet?
- **Deliverable:** a ~700-word explainer for a sceptical friend, with one comparison you work out yourself
- **Mode / scope:** Explore · Sketch
- **Fields:** Climate science (primary, branch: greenhouse effect), Physics (secondary)
- **Target level:** 2
- **Done when:** a sceptical friend could follow it, and every number in it has a source you checked.

---

## Between sessions · 2027-01-11 → 01-14 · Maya writes (≈ 3 h over 3 days)

Trail in `works/W-0002-co2-essay/trail.md`; essay in `artifacts/W-0002-co2-essay/`.

---

## Session 4 · Sat 2027-01-16 · 10:30–11:22 (≈ 52 min) · viva V-0002, board, diploma

Maya typed `/studium defend W-0002` in a new session. (In this test drive the same agent still played every role, so the viva is recorded as `fresh_context: false`.) Viva and debrief are in `viva-V-0002.md`. During the debrief the examiner asked whether the two excerpts could go on her public diploma, and she said "ya sure".

**Maya:** can i see my diploma thing

**Studium:** *(runs `status`, then `render`)*

```
STUDIUM · maya · since 2027-01-04
Index 2.47 · Depth 1.5 · Shape Seedling · AI fluency 2.5 Driver
Fields   Finance              ▰▰▱▱▱▱▱▱▱▱ 1.5 ± 1.2
         Climate science      ▰▰▱▱▱▱▱▱▱▱ 1.5 ± 1.2
         Probability          ▱▱▱▱▱▱▱▱▱▱ 0.5 ± 1.2
         Software eng.        ▱▱▱▱▱▱▱▱▱▱ 0.5 ± 1.2
         Physics              ▱▱▱▱▱▱▱▱▱▱ 0.5 ± 1.2
Due      corrections follow-ups for W-0001 and W-0002 (3 questions each; not shown by `status`, added by hand)
Next     [1] clear the W-0001 follow-up (break-even rate + a source for 7%)   [2] Bridge: streams → rent   [3] Deepen: the 2 °C bell curve
```

Finance and Climate science are both at 1.5 ± 1.2, about "curious, edging toward literate", and still very uncertain because each rests on one work. Your diploma is at `transcript.html`.

**Maya:** wait im a seedling lol. so 1.5 out of 10 after like 8 hours? and whats the 2.47 then, i thought that was my level

**Studium:** The 2.47 is the Index, which adds up all your fields (your best one counts fully, the next half, and so on). It isn't a level. On the level scale, a strong school-leaver in a subject is about 2, and you've reached 1.5 in two fields in two weeks, each from zero and each defended under questioning. Two more works around that level and the "± 1.2" shrinks a lot.

**Maya:** ok that makes it sound better. the 0 · 0 thing on the website looks kinda sad tho

*(The board's "Due" line and the Index explanation were improvised: the script doesn't show pending corrections, and no reference file says how to explain the Index to a beginner.)*
