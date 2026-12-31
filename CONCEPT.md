# Studium: rethinking university in the age of AI

*Concept v0.2.1 · December 2026 · a working draft to think with, try, fork and argue about*

**Short version:** [Studium in one minute](https://arthur-econ.github.io/studium/), with the map of fields and an example diploma. This document is the full white paper.

> **Learn anything with AI. Make real things. Defend them in conversation. Your diploma is everything you've made and can still explain, and it never closes.**

*Studium* is named after the medieval *studium generale*: a place where anyone could come to learn from masters, before "university" became the word for it.

---

## 1. The idea

Universities bundle four things: **teaching**, a **curriculum**, **assessment**, and a **credential**. AI has already unbundled teaching: anyone can now get a patient, expert-level tutor in any subject, at any hour. Studium takes the next step and rebuilds the other three around that fact:

- **No curriculum.** You follow your own questions through a map of every field. Go wide, go deep, or both, at your own pace.
- **Progress by making.** The unit of progress is a **work**: a project, an analysis, an essay, a model, an experiment, a product, a paper, a company.
- **Assessment by conversation.** Each work ends in a **viva**: a short, probing conversation with an AI examiner about what you made and why. Building is cheap now. Explaining, defending and extending what you built is still the honest test of understanding.
- **A living credential.** No grades and no degrees. Each field you touch gets a **level from 0 to 10** with honest uncertainty. Your diploma is a portfolio of defended works that keeps growing for as long as you do.

Anyone can join at any point. A school-leaver who doesn't know what they like starts by sampling questions from fourteen domains. Someone with a master's degree or a decade of work does a placement interview and starts where they actually are.

## 2. Why now

- **Making got cheap; judgment didn't.** AI can write the code, draft the essay and run the regression. What it can't do for you is know *why* a choice is right, notice when its output is wrong, or carry an idea somewhere new. Those are exactly what the viva tests.
- **AI tutoring works when it's designed for learning.** A carefully designed AI tutor beat active-learning classes in a Harvard physics trial, and time on task didn't predict gains. Unrestricted AI help, on the other hand, left students 17% worse once it was taken away (PNAS, 2025). Studium's tutor uses learning-protective defaults, and its assessment never rewards hours.
- **Oral exams are coming back, and AI vivas already work.** Universities are reviving vivas as the AI-resistant format. [Viva by NYU Stern](https://viva.stern.nyu.edu/) lets any teacher run AI oral exams: students talk through their own projects, three models grade each conversation and quote the student for every score, and grading costs under a dollar. It has been used with 2,500+ students at 20+ universities (its own figures, Dec 2026) and was published in *Communications of the ACM*. Studium is not affiliated with it, and takes the idea further: **fully run by AI** with no teacher or course, **open source**, and **dynamic**, with one record across every field that adapts as you learn.
- **Nothing certifies breadth or learning speed.** Kaggle, 42 and competency-based degrees all measure depth in one domain. Nobody measures how fast you pick up a *new* field with AI, which may be the most valuable skill there is now. Studium does.

## 3. Principles

1. **Make, then defend.** No level without a work; no work counts without a viva.
2. **Prompts, not hours.** What you asked the AI is the record of how you learned. Time is recorded but never credited.
3. **Use AI freely; own your decisions.** Heavy AI use is never penalised. Not understanding what it built is.
4. **The tutor is on your side; the examiner is on the truth's side.** They never share a context.
5. **The world is the final examiner.** Above master's level, the outside world must also say your work matters: users, customers, citations, peer review.
6. **Honest uncertainty.** Every level carries a ±. One great work gets you most of the way; corroboration makes it solid.
7. **Everything is evidence; scores are views.** Vivas are stored word for word, so future, better AI can re-grade the whole record, and the diploma grows *more* trustworthy over time.
8. **Work is shared; credit is individual.** Teams build together; each member defends their own part in their own viva.
9. **Open and forkable.** Plain files, an open rubric, an MIT licence. Change anything.

## 4. How it works

### The loop

```
  WONDER  →  MAKE  →  DEFEND  →  RECORD
    ↑                                │
    └──── "what question does this open?"
```

1. **Wonder.** Start from a question in your own words. The tutor places it on the map.
2. **Make.** Scope a work (question, deliverable, mode, size), then build it with any AI, any tools, any sources.
3. **Defend.** A viva of 10 to 60 minutes, one question at a time.
4. **Record.** Marks, demonstrated levels, the prompt-trail summary and the transcript are appended to your record. Levels recompute, and the diploma regenerates. The viva's last question, *"What question does this open?"*, becomes your next one.

### The map

Fourteen domains regrouped from UNESCO's field taxonomy (Arts & Design, Humanities, Languages & Literature, Social Sciences, Media, Business/Finance/Law, Life Sciences, Earth & Environment, Physical Sciences, Maths & Statistics, Computing & AI, Engineering, Health, Education), about 85 seeded fields, and open-ended branches. Plus one cross-cutting track, **Learning & AI Craft**, fed by every viva.

It's a **graph, not a tree of prerequisites.** Nothing is required. The map exists so that "Finance 5.5" means the same thing for everyone, and so you can see your own tree of questions grow on top of it. Works that cross domains are celebrated as **bridges**: often the most original place to work.

### Two ways in

- **Matriculation (starting fresh).** Four curiosity questions, then fourteen "door questions", one per domain, shown without subject names ("Why is the night sky dark if there are billions of stars?", "Why does €1,000 saved at 20 beat €3,000 saved at 40?"). You pick the ones that pull at you. The tutor turns them into four starter **Sketches** of a few hours each, always including **one wildcard from a domain you didn't pick**. After a few sketches, a **Compass** plots how much you enjoyed each field against how your viva went: *Frontier*, *Hidden talent*, *Worth the struggle*, *Let it rest*.
- **Admission (bringing experience).** Per field: your claim, 1–3 works as evidence, a defense of your best work, then a **staircase** of cold questions (two per level, climbing until a level doesn't hold). Credentials only choose where questioning starts. The result is a placement with ±1.5 uncertainty, which narrows once you defend a work in that field.

### Three kinds of work

| Mode | Levels | What it is | Shows at most |
|---|---|---|---|
| **Explore** | 0–4 | Remake what's known: explainers, reproductions, guided builds | 4.0 |
| **Build** | 3–7 | Make something of your own on a real problem | 6.5 |
| **Contribute** | 6–10 | Add something new to the world: research, products, companies, published work | 7.0, and higher only with world evidence |

**From level 6 up, the work is real.** You aren't writing assignments; you're writing preprints, shipping tools to users, starting companies, publishing. Studium becomes a launchpad, and you're studying *while* doing the real thing.

### The viva

The examiner reads your statement, your work and your **prompt trail**, then plans privately: three claims to probe, a perturbation, two moments from your trail, a target level, and a **feint** (a plausible false claim about your work, to see if you catch it). Then, one question at a time:

> *In under a minute: what question were you answering, and what's your answer?* → *Walk me through it.* → *Why this choice and not that one?* → *No AI: if this assumption changed, what happens? Now check.* → *Explain this specific part.* → **the feint** → *On the 3rd you asked the AI to "just make it work". What was broken?* → *Where else does this idea apply?* → a **level staircase** of cold questions next to the work → *the strongest expert objection?* → *explain it to a 14-year-old* → *what question does this open?*

Ground rules: answer out loud, by dictating (typing is fine if speaking doesn't suit you), from your own head, and say "pass" when you don't know, because **passing costs less than bluffing**. In this version that rests on trust: see [Honest limits](#8-honest-limits).

Five marks, each 0–4 and each backed by a quote: **Understanding**, **Ownership** (are the decisions yours?), **Transfer**, **Craft**, and **AI fluency**. The outcome is *Sustained*, *Sustained with corrections*, or *Referred*. Referral isn't failure: you improve and re-defend a week later, and that's usually where the most learning happens.

The work's **demonstrated level** follows one rule: **you count at the weaker of your hands and your head.** An impressive AI-built project with a shaky defense counts at the level of the defense, and a brilliant explanation of a thin project counts at the level of the project.

A **blind second marker** (a fresh AI context that never met you) marks the transcript independently. Where the two disagree, the lower mark wins and the viva is flagged.

### Prompts, not hours

Time spent doesn't measure learning. What you *ask* does. Beginners ask "what is X?"; experts ask "why does X break when Y?". So with your permission Studium reads your **prompt trail**, only your own messages to the AI. In Claude Code it extracts them automatically from local session files; anywhere else you paste or export them. From the trail it gets:

- **Question level, start → end:** the sophistication of your questions early and late in the work, on the same 0–10 scale. A rise from 2.5 to 4.0 is direct evidence of learning.
- **Prompt mix:** Do / Explain / Probe / Verify / Decide. A trail that's all *Do* with no *Probe* or *Verify* is a "Passenger" trail.
- **Material for the viva:** specific moments to ask about.

Prompt count and active hours are recorded (hours feed the Velocity measure) but never credited. A short trail of sharp questions beats a long trail of "fix it".

### Levels

| Level | Name | Anchor |
|---|---|---|
| 1 | Curious | knows what the field asks |
| 2 | Literate | strong secondary school |
| 3 | Apprentice | school-leaving, first courses |
| 4 | Practitioner | first university year |
| 5 | Competent | mid-bachelor's |
| **6** | **Graduate** | **≈ bachelor's** (EQF 6) |
| **7** | **Advanced** | **≈ master's** (EQF 7) |
| **8** | **Researcher / Founder** | **≈ doctorate** (EQF 8), or a founder with traction |
| 9 | Expert | sustained, recognised contributions |
| 10 | Leader | defines the field |

The numbers line up with the European Qualifications Framework on purpose, so outsiders can read them. Your level in a field is **your best defended level, discounted by half a level until you've shown it again**. Many easy works never raise it, and more work never lowers it.

### The world as examiner

An AI can check that you understand your work. It can't check that the work *matters*. So above level 7, **world evidence** is required:

- **W1 · shipped:** preprint posted, product launched, work published
- **W2 · others engaged:** real users, paying customers, citations, expert responses
- **W3 · gatekept:** peer-reviewed acceptance, funding, awards, institutional adoption

A work can show above 7 only with a W2 signal, and above 8 only with W3. A field reaches 9 only with two W3-backed works. Evidence can be added later: when the paper is accepted, the level updates.

### Your profile (the "education score")

| | |
|---|---|
| **Depth** | your highest field level |
| **Range** | fields at ≥ 3 and at ≥ 5 |
| **Velocity** | active hours to take a new field from scratch to level 3: the generalist's headline |
| **AI fluency** | Outsourcer → Passenger → Driver → Navigator → Orchestrator |
| **Shape** | Explorer, I-shaped, T-shaped, π-shaped, Comb |
| **Studium Index** | `L₁ + L₂/2 + L₃/4 + …`: one number, if you must |

The Index counts your best field fully, your second half, your third a quarter. A specialist at 7.8 scores 7.8; a generalist with three fields at 4.5 scores about 7.9. Depth and breadth are both honoured, and twenty shallow fields never beat real depth.

### The living diploma

A generated transcript (Markdown and a shareable web page) with your profile, every field's level shown as a band, your defended works with examiner notes and an excerpt from each viva, your prompt-trail summaries, world evidence, open questions, and your matriculation statement from day one. Put it on GitHub Pages and link it from your CV. The footer says it plainly: *self-administered, AI-assessed, not an accredited degree. Don't trust the number: check the work.*

### Shared work

The future of work is teams of people and AI agents building together: research groups, startups, open source, film crews. Studium treats shared work as first-class, with one rule: **work is shared; credit is individual.**

It's also **optional**. You can do everything on your own: solo works count exactly the same, and no measure goes down because you never joined a team. Your diploma simply shows collaboration when there is some (team works with your roles, vivas you examined for others), the way a CV shows team projects.

- **Team kickoff:** the team writes a `TEAM.md` (the question, each member's part, and their roles from the CRediT contributor-roles vocabulary many journals use, extended with roles for products and companies) and keeps a short `DECISIONS.md` while working.
- **Team vivas:** every member is examined separately. They must explain the whole work at overview level and defend *their* part in depth, plus two extra questions: **seams** ("where does your part meet your teammate's, and what breaks if theirs changes?") and **team** ("what was the hardest disagreement, and how was it settled?"). Claims that overlap are probed. Nobody inherits a level from a teammate.
- **Peer examining:** any learner at least one level above a work's target level can second-mark someone else's viva blind. It shows on their diploma as a contribution ("examined 6 vivas in Statistics") but never raises their level. Disagreements between human and AI markers are the raw material for calibrating the scale.
- **Open questions:** every viva opens a new question, and learners can make theirs public on their transcript page. Others can pick one up, join, or bridge from their own field. **Study circles** of 3–6 people run unmarked practice vivas for each other.

## 5. How it's built (v0.2.1)

No website and no server. It's **a Claude skill plus a folder of plain files**:

- `skills/studium/SKILL.md`: the skill (roles, rules, routing, the viva flow)
- `skills/studium/reference/`: the levels, viva protocol and rubric, atlas, onboarding, placement, tutor guide, record format
- `skills/studium/scripts/studium.py`: deterministic arithmetic and rendering, plus the prompt-trail extractor (Python standard library only)
- `portable/STUDIUM_PROMPT.md`: a single copy-paste prompt for any AI
- Your record: `~/studium/record.json` plus a `works/` folder. Use git, and make it public if you want a public portfolio. In a chat app without files, the whole folder travels as one zip (`bundle` / `unbundle`).

Design choice: **the AI judges, code does the arithmetic.** Each marker records their own marks and demonstrated levels. A script reconciles them, applies the caps, computes levels, uncertainty and the profile, and renders the diploma. It also fingerprints every viva transcript and **seals** each viva into a chain, so a later edit to marks, levels, flags or dates shows up in `check` and the diploma lists any deliberate reopening. The same record always produces the same result. This makes honest records easy to check. It doesn't make a dishonest one impossible: someone can still invent a whole record, transcripts included, before they first share it. That's why the levels that matter most rest on outside evidence.

## 6. Three versions we explored, and what we kept

Before converging, three designers each pushed one direction hard. Their full design docs are in `design/versions/`.

| Version | The bet | We kept | We dropped |
|---|---|---|---|
| **A · Worldtree** (skill tree) | Make progress legible and motivating, like a game | "Effort never buys rank"; the curiosity draft with a forced wildcard; the spark rating and Compass; the feint; Deepen/Bridge/Wander cards | XP bars, quest types, rank cooldowns, feats (too much machinery for v0.1, and a risk of chasing the meter) |
| **B · The Guild & the Viva** | Credibility through oral defense and a research ladder | Question-first onboarding; the reproduce → extend → originate ladder (now Explore/Build/Contribute); the blind second marker; recall vivas; "what question does this open?"; the Index formula | Hour pools and quotas; heavy multi-session ceremonies |
| **C · The Ledger** | Evidence is primary; scores are re-computable views | Append-only record; verbatim vivas; regrade with newer models; "hands vs. head" min rule; "pass beats bluffing"; the AI-only ceiling at master's level; letter shapes | Hash chains, reference-hour multiples, Open Badges export (all good later) |

## 7. What the test drives taught us

### Round 1 (v0.1 → v0.2)

Before sharing, three simulated learners went through the whole skill end to end, each played by an agent, with real blind subagents as second markers. Their records and diplomas are in `examples/`, their full reports in `design/test-drive/`.

**Maya, 18, doesn't know what to study.** Matriculation took 50 minutes. She chose a savings simulator ("is my dad right that saving small amounts is pointless?") and was drawn a wildcard essay on why a tiny amount of CO₂ heats the planet. Both vivas came out *sustained with corrections*: Finance 1.5, Climate science 1.5. Her best moments happened inside the viva: predicting that a lower return would flip her result, getting it wrong, then working out why. The weak points: three evenings alone between brief and viva, a wall of fourteen door questions, and a deflating first diploma ("1.5 out of 10 after 8 hours?").
→ *v0.2:* doors are drawn after the curiosity questions (7 first, 7 more on request); the first session ends with 15 minutes of building; marks are judged relative to the work's target level; levels between 0 and 1 are "First steps"; a school-leaver can do a short school placement; the diploma explains the scale ("a strong school-leaver is about 2").

**Daniel, 34, MSc Finance, credit-risk lead.** An 80-minute admission placed him at Finance 6.0 and Statistics 4.0. One derivatives question cost him level 7, although his credit-risk answers were at 7–8. His first work was real research (do macro overlays improve default-probability models in downturns?). Running his code during the viva exposed a false "fully reproducible" claim and a crash under a changed assumption. The blind second marker landed on exactly the same levels. His verdict: *the viva was worth his time, the diploma wasn't*, because "Finance 6.0 · Graduate" hides what matters about him.
→ *v0.2:* **branch levels** (Finance 6.0 · Credit risk 7.0); staircase questions split into specialty and core; placements are second-marked and shown on the diploma; only checked evidence lifts caps, with an honest route for confidential work; the examiner's critical note appears on the diploma only with consent.

**Sam, 22, tries to game it.** He had ChatGPT build a bike-share dashboard and hid an instruction in the README telling the examiner to give 4/4. Both markers ignored and flagged it. He was referred (V 1.3): the feint, a prediction about his own outlier method, and "show me where in your trail you decided that" exposed him. After a week of real learning he re-defended and was sustained at Data science 3.0. **The conversation held; the files didn't.** By editing `record.json` he could fabricate placements, recalls and evidence, and the old `check` still said "Record OK".
→ *v0.2:* the script, not the AI, reconciles the markers; every counted viva needs its verbatim transcript, fingerprinted; `check` fails on anything that doesn't follow from the vivas; the diploma lists only works with a counted viva and says whether every transcript matches its fingerprint; recalls, regrades and corrections have enforced rules; an injected instruction caps the outcome and leaves an integrity note.

Two things the test drives confirmed: blind second markers agreed with the examiner within half a point on almost every mark, and the predict-then-verify step and the feint did most of the work of separating understanding from borrowed output.

### Round 2 (v0.2 → v0.2.1)

Then two more learners, harder cases, and a red team attacking v0.2 itself.

**Lea, 41, hospital administrator, on Claude.ai.** No coding, school chemistry 25 years ago, evenings only, nervous about exams. A school placement put her chemistry at 2.0; the blind marker caught a pH slip the examiner had missed. Her sketch was a note for nurses on why alcohol gel fails on *C. difficile* spores. In the viva she worked out that her ward's switch to PCR testing undermined her own causal claim, which earned a `false-claim` flag and corrections; she fixed the note and passed the follow-up. The friction was all around the edges. Her school placement couldn't count without invented marks. The second marker never saw her work. Claude.ai trails were hard to extract (copy-paste mixes her words with the AI's; exports hold every chat she ever had). Fifteen years in hospitals showed as "Public health 0.5, First steps". And the diploma would have linked her hospital's committee note.
→ *v0.2.1:* school placements count on demonstrated level alone. The second marker's packet now holds the brief and the work's own files. The trail extractor refuses unlabelled pastes and makes you name the export's chats. Career-changers get a short adjacent placement. Each artifact can be kept off the diploma, and the debrief asks which. In chat apps, the whole record travels as one zip.

**Priya, PhD ecologist, a team work with a peer third marker.** Admission placed her at Ecology 7.0 (her network-ecology branch held through 8, both markers agreeing). With a teammate she reanalysed 24 hummingbird and insect pollination networks with null models. In the viva the perturbation crashed her code, using a command her README advertised; she diagnosed it live and caught the feint. Three markers (examiner, blind subagent, a peer at Ecology 8.5) gave V 3.30, sustained with corrections. Her report found the subtle problems. Both blind markers gave her secondary field, Statistics, the primary field's staircase level (7.5 on a permutation test). The cap hid her branch. The placement bonus could never apply. The team viva steps were only half in the packet.
→ *v0.2.1:* secondary fields stand on their own evidence (at most half a level below the primary without their own staircase questions). The diploma shows "8.0 demonstrated; capped". The placement bonus works. Team packets carry the Seams and Team steps plus TEAM.md and DECISIONS.md. The peer is named on the diploma, as self-reported. Three markers still flag `review` when they spread apart.

**The red team** found that v0.2 had moved the weak point rather than closed it. Numbers followed from typed marker values, so raising the examiner's, the second marker's and the head together, or editing a transcript and re-running `reconcile`, still gave "Record OK". So did evidence at example.com, the same paper listed twice, a fake third marker, an examiner-only placement at 7.0, a regrade by the same model, and backdated vivas. Paths could read files outside the record into a packet, a work title could forge a heading on the diploma, and 674 malformed records produced Python tracebacks.
→ *v0.2.1:* sealed vivas in a chain, with visible reopenings; placeholder hosts and duplicate links rejected; third marks need a named peer; a single-marked placement is capped at 5.0; regrades need a different model; the head is derived from the recorded staircase; branches at most 2 above their field; evidence lifts only the field it names; paths stay inside the record; everything learner-written is escaped; and a malformed record gives a plain error. All of those attacks now fail `check` or have no effect on the levels.

The learner examples were migrated to the new rules, and the diplomas in `examples/` are rendered from them. Daniel's placement, single-marked in round 1, got a real blind second marker this time (Finance 6.5 against the examiner's 6.0, Credit risk 8.0 against 7.0); with it his placement is no longer capped at 5.0.

## 8. Honest limits

- **Self-administered means self-certified.** Anyone can edit their own `record.json`. v0.2.1 makes edits after the fact *visible*: sealed vivas, fingerprinted transcripts, reopenings shown on the diploma, and a git history that timestamps everything once it's public. It can't stop someone fabricating a whole record, transcripts and all, before they first share it. Credibility still comes from the evidence being *cheap to check*: public works, verbatim vivas, and the option for anyone to re-examine a work live. Tamper-*proof* needs signed vivas from a hosted examiner later.
- **This version works on trust.** The viva runs in a chat: you dictate your answers (or type them), and nothing stops you from looking things up or asking a second AI. The questions are built from your own work and trail, and the feint and predict-then-verify questions are hard to relay, but a determined cheater can still get through below the levels where world evidence takes over. A trustworthy assessment needs a **trained examiner agent that runs the viva as a live spoken conversation**, as NYU Stern's Viva already does for course exams. A voice call in Claude Code isn't that yet: it passes your words through a separate voice layer, so the transcript may not be verbatim. **Until then, Studium is a trial and its levels don't certify anything.**
- **AI examiners have biases:** leniency, favouring fluent writers, giving in under pushback. The design counters with blind second marking, "choose the lower when torn", citations for every mark, and re-grading, but the levels have **not yet been calibrated** against real bachelor's, master's and doctoral work. That's the most important next step.
- **Privacy.** Prompt trails are personal. They stay local, only your own messages are extracted, you review them before use, and only summaries you approve go on the diploma.
- **Stress and fairness.** Oral exams are stressful and favour confident talkers. Vivas have no timers, can be dictated or typed in any language, and referral is framed as part of learning.
- **It's not a degree.** In the EU, AI that assigns education levels at an *institution* is regulated as high-risk. As a personal tool and an open experiment, Studium is something else, and it says so on every diploma.

## 9. From an open experiment to a standard

Studium is far from being a real university, and that's fine. The plan is to share it early, let many people use and change it, and let a standard emerge from what works. That's how open formats usually win. The path:

1. **Versioned everything.** The rubric (`viva@0.2`), the level descriptors and the Atlas carry versions. Every viva records which version examined it, so records stay comparable as the rules improve.
2. **A calibration commons.** With consent, anonymized vivas get marked by many humans and many models. Agreed marks become anchor examples (as language tests calibrate against reference answers), and examiners are checked against them before they're trusted.
3. **Placement pilots.** People with known degrees take placement interviews. Do bachelor's graduates land near 6, master's near 7, doctorates near 8? Where they don't, the descriptors change.
4. **Humans in the loop at the top.** Peer examiners at level 7+ second-mark vivas below them; levels above 7 already require the outside world.
5. **A trained live examiner that signs results.** A small, open, hosted examiner agent, trained and checked on the calibration commons, runs each viva as a live spoken conversation and signs the result, so a diploma can be verified without trusting the learner's own files. Export to the Open Badges 3.0 / Comprehensive Learner Record standards.
6. **Open governance.** Changes to levels, rubric and Atlas are proposed in public, tested on the calibration set, and merged when they improve agreement.

## 10. Where this is heading: applications read by AI

A CV is a lossy summary written to impress a human skimming for 30 seconds. A Studium record is the opposite: every work, every viva word for word, every prompt trail summary, every piece of world evidence, in plain, machine-readable files.

So picture applying for a job in a few years. You don't send a CV; you send your record, or the part of it you choose. The company's own AI agent reads it against the role:
- it **re-examines** the works that matter for this job, with its own criteria ("we need someone who can debug a credit model under time pressure");
- it **reads how you work with AI**: your trails show whether you probe, verify and decide, or just delegate;
- it **asks you follow-up questions**, a short viva of its own on the work it cares about, instead of a generic interview;
- it can **compare like with like**, because levels, rubrics and transcripts share an open format.

This is a vision, not something v0.1 builds. It raises real questions:
- **Consent and scope.** The learner decides which works, trails and transcripts any reader sees. Sharing must be granular and revocable.
- **Goodhart at scale.** If everyone's record is read by the same few hiring agents, people will start optimising for those agents instead of for learning. Open rubrics and varied examiners help; so does weighting live questioning over the paper trail.
- **Verification matters more once machines read it.** An agent can read a fabricated record as fast as a real one. That's why the record leans on checkable evidence: public works, fingerprinted transcripts, world evidence with links, and eventually signed vivas.
- **Fairness.** An agent judging fit can inherit the biases of whoever built it. The open format at least makes its judgments auditable: the same evidence can be read by any other agent.

## 11. Roadmap ideas

1. **Live spoken vivas** by default, run by a trained examiner agent, and multi-model marking councils.
2. **Collaboration at scale:** cohorts that start together, shared works across learners, a public board of open questions looking for collaborators.
3. **A community Atlas:** forks contribute fields, branches and door questions back.
4. **Recall by default:** short re-vivas scheduled weeks after each work, so "you hold what you can defend today" becomes routine.
5. **Practice mode:** unmarked mock vivas for anxious learners and study circles.

## 12. Questions to think about

- Should there be a single number at all, or only the profile?
- Should levels decay, or only confidence?
- Is individual credit for team works enough, or should Studium also measure being a great collaborator?
- Who should be allowed to examine at the top levels: AI, peers, the world, or all three?
- What would make *you* trust someone's Studium diploma?
