# Test drive, round 2: Lea, a career-changer on Claude.ai

**Skill:** v0.2.0, viva@0.2. The docs were last edited at 16:34 and `studium.py` at 16:39 on 2026-12-27; every command below ran on those versions.
**Learner:** Lea, 41, simulated. Hospital administrator, no coding background, good at school chemistry 25 years ago, evenings only, anxious about exams. She uses Claude.ai in the browser (portable mode, pasted or exported trails).
**Record:** `examples/lea/`, 2027-04-05 → 04-27.
**Method:** one agent played the skill and Lea. Two fresh blind subagents second-marked, each given only the transcript or packet. Doors, wildcard and trail sample used real randomness. Caveat: one agent wrote both Lea's answers and the examiner's marks, so the markers' perfect agreement on V-0002 is weak evidence.

## 1. What happened

| Date | Step | Result |
|---|---|---|
| 04-05 | Start question → "both": 15 years in hospital ops, wants biology or public health. | ~80 min including the placement; she had 60 |
| | `doors --theme health,life` (seed 82489275) | Theme doors in slots 1–4; she picked 3, 2, 1 |
| | `doors --wildcard --exclude health,life` | **earth**, but the door it printed was the CO₂ card she had just passed over; the tutor offered an Earth question from her world |
| | School placement, chemistry (V-0001) | Level 2 held, 3 not held; D 2.0 from both markers (the blind marker caught a pH slip I'd missed). **Can't count as documented** (B1) |
| 04-06/08/11 | Built in three Claude.ai chats | 21 prompts, ~4.5 h self-reported; explainer for nurses plus a committee note |
| 04-07 | Check-in board | "W-0001 · day 3": works |
| 04-12 | Statement; `trail --from-file` (p2, p4 sampled); fake export through `--export` | Both work; bugs in §4 |
| 04-13 | Sketch viva V-0002 (steps 1, 2, 4, 6, 7, 8, 11, 12; 18 min) | Feint caught. Under q2a she found that the lab's switch to PCR testing undermines her own causal claim. Both markers: U3 O3 T3 C2 AI2.5, `false-claim`. **V 2.73 → corrections** (through the flag, not a tie). D: Microbiology 2.0 (spores 2.5), Chemistry 1.5, Public health 1.0 |
| | Debrief | Headline first; note and excerpt approved; "nothing with the hospital's numbers public"; a general version of her new question made public; spark 4 |
| 04-27 | Corrections V-0003 | Fixed note checked (new digest), 3/3 held → passed; "Sustained (corrections done)", Due line cleared |

**Final:** Chemistry 2.0 ± 1.2 · Microbiology 1.5 ± 1.2 (Bacterial spores 2.0) · Public health 0.5 ± 1.2 · AI fluency 2.25 Driver · Index 2.88 · Seedling · calibration −0.6.

## 2. Friction, ranked by impact

1. **The school placement can't count as documented.** admission.md, *School placement*, says "no work defense", but the script counts a placement only with five complete marks. The blind marker rightly left Craft and AI fluency `null`. My labelled workaround (filler marks) **gave Lea "AI fluency 2.00 Driver" on day 1** from a chemistry interview with no AI in it. It still drags her profile to 2.25 (2.50 without the filler). → Count placements on D alone; take AI fluency only from a real baseline question.
2. **The blind second marker never sees the work.** viva.md, *Roles*, says the packet is "brief, statement, artifact, prompt trail", but `packet` lists artifacts by path only and leaves out `brief.md`. The subagent marked Craft (20% of V) without reading either document, and didn't say so. → Embed `brief.md` and text artifacts, with a size cap.
3. **Portable mode doesn't round-trip.** SKILL.md and record.md say to give back "`record.json` and any new viva transcript". With only `record.json` uploaded, `check` errors on all three transcripts, and `packet` also needs the statement, trail and artifacts. Lea used three fresh chats, each needing the whole folder. → "Keep one zip of the folder in your Project", plus `studium.py bundle` / `unbundle`.
4. **A Claude.ai trail is the hardest step for a non-coder.** viva.md, *Getting the trail*. Claude.ai has no "copy only my messages", the natural select-all paste is misparsed (B4), and copying 21 prompts took about 15 minutes. The export is the whole account (her staffing-agency email included), uses UTC and is filtered by chat titles she never chose. → For Claude.ai, recommend one Project per work; make `--from-file` refuse unlabelled pastes; fix B7–B9.
5. **Career-changers fall between routes.** SKILL.md, *Start*, is binary. Lea reports C. diff rates to her board and spotted the PCR artifact herself, yet she shows **Public health 0.5 "First steps"**. The follow-up showed level-2+ understanding, but corrections never re-mark D. → Add a third answer, "experienced elsewhere, new here": matriculation plus an optional adjacent placement (capped at 5.0).
6. **Workplace works leak by default.** viva.md, *Debrief*: consent covers only the note and the excerpt, and `render` links every artifact (`artifact[].public: false` is ignored), so her internal committee note is linked from the diploma. → Honour a per-artifact `public` flag, ask about artifacts, and warn on employer or patient data.
7. **Session 1 is too long for evenings-only learners.** matriculation.md says 45–60 min, but the placement adds about 10 min per subject. And §6 (placement) comes before §7 (`init`). → Offer the placement in session 2, and run `init` first.
8. **`false-claim` says "public artifact"** (viva.md, *Flags*) without defining public. Lea's note was a committee draft; both markers flagged it anyway. → "Presented as fact to anyone else."
9. **The second marker's flags, citations and comment have no slot** (SKILL.md step 8). → Add `second_reply` to record.md.
10. **The session-1 building prompts belong to no trail.** matriculation.md §8 builds in the tutoring chat; tutor.md says build separately. → The registrar appends them to the work's trail at the end of session 1.

## 3. Maya's v0.1 friction points

| Maya # | Now | Note |
|---|---|---|
| F1 ties · F3 D rule | **Fixed** | Unrounded means; D 1.0 and 1.5 → 1.25 → 1.0 |
| F2 Sketch lacks feint and Transfer | **Fixed** | Steps 6 and 8 are in, and in the packet |
| F4 second-packet anchoring | **Partly** | Raw trail, feint and steps are in; the artifact and brief are missing |
| F5 corrections | **Fixed** | Procedure, schema, Due line and label all work (gap: B11) |
| F6 · F9 · F10 rubric, debrief, tone | **Fixed** | Suited an anxious learner |
| F7 non-Claude-Code trails | **Partly** | `--from-file` and `--export` exist; B4–B10 |
| F11 doors | **Fixed** | The wildcard door can repeat a card already shown |
| F13 · F16 first session, build lane | **Partly** | Friction 7, 10 |
| F17 · F18 · F22 Index, stage, board | **Fixed** | Verified |
| F19 school knowledge | **Partly** | The placement exists but needs fake marks (B1) |
| F20 · F21 links, public questions | **Fixed, over-fixed** | Now links private artifacts |

## 4. Bugs in `studium.py` (scratch copies)

| # | Reproduction | Problem → fix |
|---|---|---|
| B1 | A placement with `{school: true, examiner: 2, second: 2}` and no marks → `reconcile`, `check` | "no complete marks", `ERROR no marks`; the field stays at 0 → count on D |
| B2 | `packet V-0001 --for second --viva V-0001` | "No work V-0001", though admission.md says "via `packet`" → accept a placement id |
| B3 | `packet W-0001 --for second --viva V-0002` | Artifacts are paths only; no brief → embed them |
| B4 | `--from-file` on a Claude.ai select-all copy | 5 "prompts", 3 of them Claude's replies, no warning → refuse without labels |
| B5 | A `You:` prompt containing the line `Model: egg-white first` | The rest of the prompt is silently dropped; `You: (evening 2)` becomes a prompt → split on AI heads only if they're consistent; support comments and session markers |
| B6 | Lea's p13 (a pasted CDC quote) | Shown in full under "Pasted material is … never shown" → fix the header for pasted sources |
| B7 | `--export` with chats "Alcohol hand rub and C. diff spores" and "…C. diff, part 2" | `sessions: 1` (the key is `title[:24]`) → key on the conversation `uuid` |
| B8 | Same export (CDT evenings) with `--until 2027-04-08` | Dates are UTC: first shows 04-07 not 04-06, and the 04-08 evening is dropped → local time, `--tz` |
| B9 | A Claude.ai `attachments[].extracted_content` | `pasted_chars: 0` → count it |
| B10 | Default `--max-chars 400` with `--out` | p1 is cut before "I want to understand it first" in the evidence file → don't truncate files |
| B11 | V-0003 re-dated before V-0002 | Accepted, condition cleared → require date ≥ the corrected viva |
| B12 | `render`, Sketch | "Microbiology 2.0 · **staircase held 2.5**" with no staircase → "head", or omit |
| B13 | Placement `staircase` as a per-field dict (record.md) | Not rendered (`placements_view` iterates lists only) |
| B14 | Microbiology, first D = 2.0 | `from_scratch: false`, so excluded from Velocity → "no placement and no earlier viva in the field" |
| B15 | `reconcile V-0001` | Stores `outcome: sustained` on a placement |

Confirmed fixed: `--home` before the subcommand, Due lines and day N, outcome labels, the recall window. HTML not visually re-checked.

## 5. Doc inconsistencies not covered above

- viva.md *Corrections* step 1 asks for the fixed artifact's "new `digest`", but record.md's schema has no field for it (I used `artifact_digest` plus a new artifact entry).
- levels.md *Velocity* uses "first defended work below 2.0", while tutor.md targets a first sketch at 1.5–2.5, so a good first sketch removes the field from Velocity (B14).
- viva.md *Demonstrated level*: a Sketch's `head` is one examiner's judgement, yet `reconcile` caps both markers' D at it.

## 6. Scoring sanity

| Field | Level | What she can do | Verdict |
|---|---|---|---|
| Chemistry | 2.0 | School bonding, polarity, pH, stoichiometry; missed catalysts | **Fair**; nearly held 3 |
| Microbiology | 1.5 (spores 2.0) | Spores, denaturing, why 70% beats 100%, removal vs kill, transfer to canning; nothing else | **Fair** field-wide; the branch shows the depth |
| Public health | 0.5 | Found the PCR surveillance artifact under questioning; explained gene vs toxin and proposed a stratification in the follow-up | **Too harsh**: naive hands, minus 0.5 for no corroboration, career uncredited |
| AI fluency | 2.25 | Caught an AI overstatement, checked it against CDC; overrode a correct hedge | **2.5 is right**; the 0.25 is filler |
| Outcome | corrections | The causal claim really was unsupported | **Right**, and it landed well: "I'd rather find out here than in front of the committee" |

## 7. Top 5 changes

1. **Placements count on D alone**: no fake marks, AI fluency only from a real baseline, and `packet` for placements (B1, B2, B15).
2. **Give the blind marker the work**: `brief.md` and text artifacts in both packets, plus a `second_reply` slot (B3).
3. **A Claude.ai path that works**: `bundle`/`unbundle`; a pasted-trail flow that refuses unlabelled pastes and keeps prompts whole; export keyed by uuid, in local time, counting attachments (B4–B10).
4. **A career-changer route**: a third Start answer and an optional adjacent placement.
5. **Privacy for real-world works**: per-artifact `public`, an artifact question in the debrief consent, a warning on employer or patient data, and a definition of "public" for `false-claim`.
