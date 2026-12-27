# Marking · V-0002 · W-0001 · lea

Private. The plan was written on 2027-04-13 before the viva, from `packet-examiner.md` and the two artifact files only (not the record, not the placement). Marks were locked before the second marker ran.

## Plan (before the viva)

- **Claims to probe**
  1. Alcohol kills ordinary bacteria by denaturing their proteins, which needs water, so 70% beats 100% (explainer, statement).
  2. Spores survive because of a dry core inside a tough coat. Alcohol doesn't kill spores at all. Soap removes spores rather than killing them; bleach kills them (explainer).
  3. Committee note: "The switch to gel-only is very likely the main reason for our increase" (41 → 54 cases).
- **Likely weak points**
  - (a) Claim 3: a two-year before/after count can't separate the gel switch from anything else that changed in 2025 (the test method, antibiotic prescribing, case mix, admissions). The trail shows she *strengthened* the AI's hedge (p17), and the doubt she raised about chance (p18) didn't reach the note.
  - (b) The chemistry of "denaturing needs water", which she flags herself.
- **Perturbation (step 4):** gel on visibly soiled hands (blood, stool), for ordinary bacteria. Prediction: worse, because organic matter shields the cells and takes up, or dilutes, the alcohol. Verify against her own saved CDC text (it advises soap and water for visibly soiled hands).
- **Feint (step 6):** "Your explainer says 100% alcohol is the most effective concentration, because it penetrates fastest, right?" (False: the page says 70% works better than pure alcohol.)
- **Trail moments (random, `trail --sample 2`, seed 613407186):** p2, p4. The trail has no dates, so I ask by prompt number.
- **"I decided" claims:** (i) writing for nurses, not doctors → p1; (ii) putting the hospital's own numbers in the note → p16, then p17.
- **Staircase:** none (Sketch). Head = the descriptor the answers match.
- **Target level:** 2.0 in microbiology. Secondary fields: chemistry about 2, public health about 1–1.5.

## Examiner's marks (locked 2027-04-13, 21:10, before the second marker)

Relative to the target level (2.0). "Torn → lower" applied once per mark.

| Dimension | Mark | Evidence |
|---|---|---|
| Understanding | **3.0** | q2: the pieces interact (denaturing needs water → 70%; dry core + coat → alcohol fails; removal vs kill). q6: reasons that the "drying" theory would predict the wrong concentration. q3: right direction on soiled hands with one sound mechanism, the second hedged. Torn with 3.5 (q6, q10 are economical) → 3.0. |
| Ownership | **3.0** | q4: caught the feint, with the reason. q3: prediction right. q7, q7a, q8a: separates her decisions from the AI's precisely, and owns the p17 change. Not 4: no better alternative proposed unaided beyond "take the line out". |
| Transfer | **3.0** | q9: seeds; botulism and pressure canning, with what changes (heat under pressure instead of a chemical). q9a: predicts that sporicides must be harsher, and flags her guess about hand gel as a guess. |
| Craft | **2.0** | The explainer is complete, correct and plain, and the scope is right (a 3 on its own). The committee note's key claim, "very likely the main reason", is unsupported: a two-year before/after count with a known co-occurring change (PCR testing, q2a). She inserted it against the AI's hedge (p17) and it didn't survive q2b. The note is the half of the deliverable meant for decision-makers. |
| AI fluency | **2.5** | Caught an AI overstatement and checked it against a primary source (p12–p13, q8). Asked why and for counter-cases (p4, p6, p10), explained it back (p7), set constraints (p1, p14, p15). But overrode a correct hedge (p17) and set aside the AI's caution about chance (p18, q8a): she checked the outputs that surprised her, not the ones that agreed with her. Torn between Driver and Navigator → 2.5. |

V (examiner) = 0.25·3 + 0.25·3 + 0.15·3 + 0.20·2 + 0.15·2.5 = **2.73**.

**Flags:** `false-claim`. The note is a draft for the committee's May meeting, so it's shared beyond the learner, and its main factual claim didn't survive the viva (q2a–q2b). The correction is to fix the claim. (viva.md defines `false-claim` for "a public artifact"; I'm reading "shared with others as fact" as public. See the report.)

**D per field (before caps)**

| Field | Hands | Head (Sketch: the descriptor the answers matched) | D | Why |
|---|---|---|---|---|
| life/microbiology | 2.0 | 2.5 | **2.0** | The explainer uses the core vocabulary correctly (spore, vegetative cell, denaturing, sporicidal) and redoes a guided explanation: Literate. Her answers reached a bit further (q6, q9). Ownership 3, so no deduction. |
| physical/chemistry | 2.0 | 1.5 | **1.5** | Uses "denaturing needs water" correctly for predictions (q4, q6), but couldn't say why at the molecular level, and said so in her statement. |
| health/public-health | 1.0 | 1.5 | **1.0** | The work's public-health part is a naive before/after causal claim. Prompted, she found the surveillance artifact herself (q2a–q2b). |

## Second marker (fresh subagent, blind, given only `packet W-0001 --for second --viva V-0002`)

Marks: U 3 · O 3 · T 3 · C 2 · AI 2.5. D: microbiology 2.0, chemistry 1.5, public health 1.5. Flags: `false-claim`. Its comment is stored in the viva entry (`second_comment`).

It agreed with all five examiner marks and raised `false-claim` independently. The only difference was public-health D (1.5 against 1.0). Note that the second marker gave Craft 2 without the artifact text: the packet lists the explainer and the note by path only. It inferred Craft from the transcript (q2b), and didn't say it hadn't seen the files.

## Reconciled (`studium.py reconcile V-0002`)

Final U 3 · O 3 · T 3 · C 2 · AI 2.5 → **V 2.73**. The marks alone would give *sustained*; the `false-claim` flag makes it **sustained with corrections**. D: microbiology 2.0 (spores branch 2.5), chemistry 1.5, public health 1.0 (the mean of 1.0 and 1.5 is 1.25, rounded down to the 0.5 grid).

## Debrief (2027-04-13, shown to Lea)

**Headline**
1. **Sustained with corrections.** The work counts. One thing to fix: the committee note's line that the gel switch is "very likely the main reason".
2. **Best moment:** q6, where you worked out on your own that the nurse's "it dries them out" theory would predict the wrong concentration. That's how scientists test an explanation.
3. **The gap that matters most:** claims against evidence. A before/after count, with another change in the same year (the PCR test), can't show what caused the rise. And the AI told you so (p18).
4. **Levels:** Microbiology 0 → **1.5 ± 1.2** (first steps toward strong-school level; still uncertain). Chemistry **2.0**, from your placement, now backed by a work (± 1.5 → ± 1.2). Public health 0 → **0.5**.

Lea: "Corrections. OK. That's fair, honestly. I'd rather find out here than in front of the committee. Yes, the full breakdown, but short."

**Full breakdown**
- Marks, both markers: U 3, O 3, T 3, C 2, AI 2.5 (quotes above).
- **Feint revealed:** q4, "100% alcohol is most effective". You caught it with the right reason.
- **Trail:** 21 prompts, pasted (hours self-reported, about 4.5). Mix: Do 3 · Explain 7 · Probe 6 · Verify 3 · Decide 2. Question level about 1.0 at the start (p2, "what is C. diff") → about 2.0 at the end (p10, p18, p21). Highlight: p6–p7, questioning why 70% beats 100% and saying it back before accepting it.
- **Strengths:** you checked a claim you'd heard before using it (p4, q6); you caught the AI overstating soap (p12–p13); your transfer to home canning was reasoned, not guessed (q9).
- **Gaps:** (1) the causal claim, plus setting the AI's correct caution aside (p17–p18); (2) the chemistry of *why* denaturing needs water (you flagged it yourself).
- **Self-prediction vs result:** you predicted 2 / 2.5 / 1.5 / 2.5 / 2 and got 3 / 3 / 3 / 2 / 2.5. You underestimated everything except Craft, the one you were most confident about.

**Consent:** note public: yes. Excerpt (q10, the teach-back) approved: yes. "But nothing with the hospital's numbers in it goes public, please. Not the committee note." (See the report: the script has no per-artifact switch, so `render` still links the note.)

**The question it opened:** Lea doesn't want "did *our* C. diff really go up?" public ("it's our data"). She agreed to a general version going public: *"How much does switching from toxin testing to PCR inflate a hospital's C. diff rate?"*

**Three cards**
- **Deepen** (Microbiology): *Why do antibiotics let C. diff take over?* A Sketch on the gut microbiome as a defence (your "wish I'd been asked" answer).
- **Bridge** (Public health × Statistics): the PCR question above, with published surveillance data. It's also a first step toward your 95%-occupancy argument (Q-0003).
- **Wander** (Earth): your wildcard, *why one anaesthetic gas is thousands of times worse for the climate than CO₂*.

**Spark:** 4. "Mostly because of q2a. Annoying, but that's the bit I'll remember."

**Corrections follow-up:** due within about 30 days: 3 cold questions on the named gaps, starting with the fixed note. Lea booked it for 2027-04-27.
