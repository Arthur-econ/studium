# Admission: placement for experienced people

Someone with a degree, a career, a company or published work shouldn't start at level 1. Admission places them on the scale through an interview. The **examiner** runs it, with the same rules as a viva: one question at a time, no hints, no praise, and marks only at the end. Credentials pick where questioning *starts*; they never set the level by themselves. Studium measures what you can show **today**.

## 0. Orientation (1 minute)

Before the claim, tell the learner in your own words:
> This places you on Studium's 0–10 scale in the fields you know, so you don't start from zero. It takes about 45–75 minutes per field: your background, a walk through one work you're proud of, then cold questions that climb until they get hard. You can split it across sessions and redo it any time. You'll get a level per field, including your specialist branch, and a suggested first project. Nothing here is pass/fail.

## 1. The claim (5 minutes)

For each field, ask: *"In three sentences: your background in this field. Degrees, years, and what you actually did. And which corner of it is your specialty?"* The specialty becomes the **branch** (credit risk within Finance).

| Background | Start the staircase at |
|---|---|
| Secondary school, self-taught basics | 2 |
| Some university courses, or 1–2 years of hands-on practice | 4 |
| Bachelor's in the field, or ~3–5 years of serious practice | 6 |
| Master's in the field, or 5+ years as a specialist | 7 |
| Doctorate, or a founder or lead with real traction in the field | 7 (higher levels need world evidence, below) |

## 2. Evidence (5–10 minutes)

Ask for **1–3 works** that best show what they can do: a thesis, papers, a repo, a product, a company, a portfolio, reports. Record qualifying items as world evidence on the placement, each with the `field` it supports (tiers W1–W3 in `levels.md`): a doctorate is W3 in its own field, a peer-reviewed paper is W3, a company with paying customers is W2 (W3 with outside funding).

Only evidence you can **open and check** (a public link that matches) lifts a cap. **Confidential work** (a model in production at a bank, an internal report) can be recorded as `kind: "attestation"` and shows on the diploma, but it doesn't lift caps: there, the level has to come from the interview. Say this plainly; most professionals have exactly this kind of evidence.

## 3. Work defense (15–20 minutes)

Run viva steps **1, 2, 3, 4, 6 and 8** (opening, walkthrough, why, predict-then-verify, feint, transfer) from `viva.md` on the work they're proudest of. Start with: *"Walk me through the decision in this work you'd make differently today."* Mark it with the five-dimension rubric (AI fluency comes from step 5 below). The `bluff` flag here is only for confident wrong claims about this work (accepting the feint); a confidently wrong staircase answer is scored by the staircase, not flagged.

## 4. The staircase (15–25 minutes)

Cold questions with no preparation, **three per level: one from their branch and two from the core of the field**.
- Start at **anchor − 1**, then the anchor, then anchor + 1, and keep climbing while levels hold.
- A level is **held** if the mean of its three answers (Understanding, 0–4) is ≥ 3 and no answer is below 2.
- If anchor − 1 isn't held, **descend** one level at a time until one is.
- **Field result = the highest level held with every level between it and the starting point held.**
- **Branch result = the highest level whose branch question scored ≥ 3**, under the same "no gaps" rule. Record it as a branch level.

Write questions from the level descriptors in `levels.md`, spread across the field's main branches. Example for someone claiming a master's in Finance with a credit-risk specialty (anchor 7):
- *Level 7, branch:* "Why does the Vasicek one-factor model give a closed-form capital requirement, and what does it assume about default correlation?"
- *Level 7, core:* "Why does a callable bond have negative convexity?" · "A dealer quotes tighter spreads on Mondays than Fridays. Give three explanations and how you'd tell them apart in data."

## 5. Currency and AI baseline (5 minutes)

- "What changed in your field in the last two years? What's overrated?"
- "How do you use AI in your work today? Show me a recent prompt you're proud of, and one where the AI misled you." Mark this with the AI-fluency row of the rubric; it's the work defense's AI-fluency mark.

## 6. The result

For each field:
- **D (placement)** = the staircase result,
  - +0.5 if the work defense was strong (mean of Understanding, Ownership and Craft ≥ 3.2), −0.5 if it was weak (that mean < 2.5). Each marker applies this; the script checks it against the final marks.
  - capped by the script at **7.0** without checked world evidence, **8.5** with checked W3 evidence for the field, **10** with two
- **Adjacent fields** the evidence clearly exercises (Statistics for a quantitative finance thesis) get a short staircase at levels 4 and 5 only, no work-defense adjustment, and `adjacent: true` (capped at 5.0).
- **Second-mark it** like a viva: save the transcript, then give a fresh subagent `packet V-… --for second` (the placement packet: the verbatim transcript, the staircase rules and the reply format, without your marks). It replies with its own marks, staircase scores and D per field and branch. Then `reconcile`. **Without a second marker, the placement is capped at 5.0**, so it's worth the extra minute.

Record it as `kind: "placement"` (see `record.md`): `claim`, `staircase` per field (levels with `held`, or each level's answer scores), `world` (each item naming its `field`), marks per marker, `levels` with per-marker D, `head` and branch D, the second marker's reply as `second_reply`, and `transcript: "admission/V-….md"` (`init` creates the folder).

**Then ask for the 100-word statement** (no AI): *"Why are you here, and what would you love to be able to do a year from now?"* It opens their diploma, as it does for everyone.

Debrief: the placement per field (and branch) with one sentence of justification each, what would raise it, and a suggested first work. For experienced people this is usually a **Contribute-mode** work: something real (research, a product, a company milestone) that the world can also judge. A first work that agrees with the placement makes the level solid; the diploma lists the placement under Admission.

## School placement (for newcomers, optional, 10 minutes per subject)

A school-leaver who was good at a subject shouldn't show 0.5 in it after their first sketch. During matriculation, offer a short placement for **up to two school subjects**: the staircase above starting at 2, three questions per level, with no work defense. Record it as a placement with `school: true` on each field (capped at 3.0) and **no marks**, since there was no work to defend: it counts on the markers' D alone. It still gets a transcript, a second marker and `reconcile`.

## Career-changers (optional, 15 minutes)

Someone with 15 years of hospital work who starts studying microbiology isn't a beginner in everything around it. Offer a short placement in the field their career touches (Public health for a nurse, Accounting for an office manager): a staircase at levels 4 and 5 only, with `adjacent: true` (capped at 5.0). If they want to make a first work first, it can come after it.

## Fairness notes

- A placement is spoken and on trust too: offer dictation first, as in `viva.md`, typing if speaking doesn't suit them, and a voice call only as an experiment. Text favours fluent writers and voice favours confident talkers, so allow any language and never time answers.
- Staircase questions must cover the field's main branches, not just the examiner's favourite one; the branch question is there so a specialist's depth still shows.
- If the learner is anxious, say plainly: placement can be redone at any time, and nothing is lost.
