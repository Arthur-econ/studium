# Test drive: Daniel (experienced professional, admission + one Contribute work)

*Simulated 2027-01-10 → 2027-03-01. One model played the skill (tutor, examiner, registrar) and the learner. The blind second marker was a separate fresh subagent. Record: `examples/daniel/`.*

**Persona.** Daniel, 34. MSc Finance (2016), 8 years building credit-risk models (PD/LGD, IFRS 9) at a bank, now lead retail modeller. Uses AI daily for code and drafting. Strong in his niche, rusty outside it, a bit overconfident.

**Version caveat.** I started on the skill as it was at about 15:50. At 16:07 SKILL.md, viva.md and record.md changed, `collaboration.md` was added, and `studium.py` grew by about 40 lines. The version number stayed at 0.1.0. The scoring code is unchanged. Every computation after the placement, and every bug below, was checked against the 16:07 version.

**Self-play caveat.** I wrote Daniel's answers knowing the rubric, and a real learner will be messier. The second marker was blind and independent: it matched my D values exactly and every mark within 0.5. That is reassuring for consistency, not proof of validity.

---

## 1. What happened

| Date | Step | Result |
|---|---|---|
| 01-10 | `init`, then Start → admission (~80 min in one sitting) | Finance claimed at master's + 8 years (anchor 7). Staircase: held 6 (3.5, 4.0); level 7 split (4.0 on Vasicek/IRB, 1.5 on forward-start pricing, a confident error, flagged `bluff`); level 8 split (3.0, 2.5). Work-defense V = 3.10, missing the +0.5 bonus by 0.1. **Finance D 6.0.** Statistics (adjacent): held 4; level 5 failed on inference with 15 persistent annual default rates (i.i.d. bootstrap). **Statistics D 4.0.** AI-fluency baseline 2.5. |
| | Board | Finance 6.0 ± 1.5 · Statistics 4.0 ± 1.5 · **Index 8.0** · I-shaped · AI 2.5 Driver |
| 01-12 | Brief W-0001 (Contribute, Major, target 7) | "Do simple macro overlays improve PD calibration in downturns?" Daniel raised the question himself in the placement. |
| 01-12 → 02-05 | Work | 40 prompts in 9 sessions (pasted Claude.ai trail, one removed as private), about 10.5 active hours by timestamps. Artifact: a 6-page note plus `analysis.py` (simulation, 4 models, 2 DGPs, 200 replications). |
| 02-05 | W1 | Blog and LinkedIn post, `checked: false` |
| 02-08 | Viva V-0002, Major (~60 min) | Running the code found two real defects. The "fully reproducible" claim is false: Python's salted `hash()` sits in the seed. The scalar overlay returns NaN under the perturbation ρ = 0.30 (log of a zero-default year). The feint was not caught. Staircase: 6.5 ✓, 7.0 ✓, 7.5 ✗, 7.0 ✓, 7.5 ✓, 8.0 ✗. Blind second marker: D Finance 6.0 and Statistics 4.5, identical to mine. Final marks U 3 · O 2.5 · T 3 · C 2.5 · AI 3, **V 2.78, Sustained.** |
| | Levels | **Finance 6.0 ± 1.5 → 6.0 ± 1.2** (no change) · **Statistics 4.0 → 4.25 ± 1.2** · Index 8.12 · AI fluency 2.75 Driver · calibration bias +0.7 (over-predicted his own marks) |
| 03-01 | W2 | Two practitioners replied with substantive critique (unverified). **No change**: D 6.0 is under the 7.0 cap, so the cap never bound. |
| 03-01 | `render` | Diploma: "Finance 6.0 ± 1.2 Graduate". The placement is invisible and there is no link to the note. |

Total examination time for Daniel was about 2.5 hours (placement 80 min, viva 60 min, brief and statement 30 min), on top of roughly 30 hours of real work.

---

## 2. Friction log

Each entry gives the file and section, the problem, and a fix.

### Admission

1. **`admission.md` §4, "A level is held if both its questions score ≥ 3".** One question outside the learner's branch decides between 6 and 7. For Daniel, a derivatives question outweighed an excellent credit-risk answer. The section's own example questions at 7 and 8 are both market microstructure, which pushes the examiner toward one branch. Nothing says whether staircase questions should come from the learner's branch or the core of the field. *Fix:* three questions per level (one from the branch, two from the core); a level is held if the mean is ≥ 3 and no answer is below 2. Record the branch result separately (see change 1).
2. **`admission.md` §4: no rule for descending or for non-monotone results.** What if anchor − 1 isn't held? What if 8 scores higher than 7 (Daniel scored 3.0 at 8 while 7 was not held)? *Fix:* "descend one level at a time until a level is held; the result is the highest level with every level below it held."
3. **`admission.md` §6: the +0.5 bonus uses V, but the work defense doesn't examine all of V.** Steps 1, 2, 3, 4 and 6 never probe Transfer (step 8), and AI fluency comes from the §5 baseline. Daniel missed the bonus by 0.1 because of a Transfer mark that nothing in the protocol examines. *Fix:* base the bonus on the mean of Understanding, Ownership and Craft, or add step 8 to the work defense.
4. **`admission.md` §6, adjacent fields:** which two levels? Does the ±0.5 adjustment apply to them? Neither is said. I used levels 4 and 5 because of the 5.0 cap, and applied no adjustment. *Fix:* say "levels 4 and 5; no work-defense adjustment".
5. **`admission.md` §2: confidential evidence.** "Record each as world evidence where it qualifies" says nothing about evidence that can't be verified. A model in production at a bank, through internal validation and a supervisory inspection, reads like W3 "institutional adoption". Recorded as claimed and unverified, it lifts the placement cap to 8.5 for every field in the placement (bug B1). Professionals mostly have this kind of evidence. *Fix:* an **attestation** path (a colleague or employer signs two lines, kept in `private/` and hashed). Unverified evidence never lifts caps.
6. **No second marker for placements.** A placement can set the highest level on the record, is never discounted, and acts as a floor (B4), yet it is single-marked. *Fix:* second-mark placements with the same blind subagent packet.
7. **No orientation for experienced learners.** SKILL.md routes "Experienced → admission.md", and admission.md opens with the claim. Daniel had to ask how long it takes and got no picture of what he'd receive. The "how it works" paragraph exists only in `matriculation.md`. *Fix:* three sentences before the claim covering what this is, about 60–90 minutes, what you get, and that it can be split and redone.
8. **Length for a busy professional:** 30–60 minutes per field plus the adjacent field came to 80 minutes in one sitting. *Fix:* state that it can be split across sessions. Offer a 20-minute "quick placement" (staircase only, ±2.0) that a full admission later replaces.
9. **`record.md`: no home for placement transcripts.** `works/` is per work. I used `admission/V-0001-placement.md`. *Fix:* document `admission/`.
10. **`record.md`: placement schema.** It doesn't say where the AI baseline goes (`marks.final`?) or how to record the claim and the staircase. I invented `claim` and `staircase`. *Fix:* document them; the script reads `marks.final.ai_fluency`.
11. **Admission never collects a statement,** so the diploma's opening quote is missing for every experienced learner. *Fix:* ask for the 100-word statement at the end of admission.

### Levels and world evidence

12. **`levels.md`, "A field level is about the field": specialists are under-described.** Branches carry no level, so the diploma says "Finance 6.0 · Graduate" for an MSc credit-risk lead whose branch answers were at 7–8. Daniel: *"Nobody hiring a credit modeller cares about forward-start options."* This is the single biggest adoption risk for professionals. *Fix:* see change 1.
13. **`levels.md`, "Placement for experienced people": the placement is an undiscounted, permanent floor.** The code keeps it in the max forever, and a later work that *contradicts* it still narrows the band (B4). The text says the first defended work "turns it into a normal, evidence-backed level", which suggests the placement should stop counting on its own.
14. **The arithmetic barely rewards a placed expert's first work.** The placement counts at full D, while a work at the same D is discounted by 0.25. A month of Contribute work moved Finance by **0.0**. Combined with "when torn, choose the lower" applied at four separate points (Ownership, the Ownership penalty on hands, hands, head) and the reconciliation rounding, the downward corrections compound. With the upper choice at each torn point, the same viva gives Finance 6.75. *Fix:* apply "torn → lower" once, on the final D, not at every layer. Let a work within 0.5 of a placement **confirm** it (both count as corroborated), not add nothing.
15. **`levels.md` §"The world as examiner": the caps never bound.** A realistic 2–4 week Contribute work lands at D ≤ 7, so W2 changed nothing. That is fine, but the "the paper gets accepted… and the level updates" promise is something most learners will never see. Say plainly that world evidence mainly shows on the diploma.
16. **W2 ignores valence.** "Comments from experts" counts the same whether they endorse or dismantle the work, and Daniel's W2 was critique. That may be the right call (engagement is the signal), but say so explicitly.
17. **D before or after the cap: viva.md and record.md contradict each other.** `viva.md` "Demonstrated level" step 3 says "D = the lower of the two, *then capped*", so the record would store the capped D. `record.md` says "the script enforces the mode and world-evidence caps and warns when it clamps", which implies the uncapped D. If the examiner follows viva.md literally, later world evidence can never raise anything. *Fix:* record the uncapped D, and let the script cap and un-cap.
18. **The Index looks like a level.** On the HTML page the largest number is "8.12 Studium Index", right above "6 ≈ bachelor's, 7 ≈ master's, 8 ≈ doctorate". It can exceed 10 (10.12 in test T3a). *Fix:* show it last, on its own scale, or drop it from the headline.

### Viva

19. **`viva.md` step 9: "held" is undefined for the viva staircase.** Daniel went ✓ then ✗ at 7.5. I used admission's two-question rule (not held); the second marker called it "split". *Fix:* define it once for both.
20. **`viva.md` "Length by scope": Major says "with 2 level probes".** The plan also lists "1–2 level probes", and step 9 is a staircase of up to 6 questions. It isn't clear whether probes are extra questions or the staircase. *Fix:* call them the staircase everywhere.
21. **`viva.md` "Second marking and reconciliation":** no tie rule for means of x.25 (two of mine landed exactly there), no rule for reconciling D, and no rule for merging flags. *Fix:* round ties down; take the lower D if the two are within 0.5, and a third marker beyond that; take the union of flags, with a written reason for any the examiner drops.
22. **`viva.md` "Outcome": a false claim in a published artifact can't trigger corrections.** Unless Craft is ≤ 1, a public note with a false reproducibility claim is plainly "Sustained". The second marker wrote "the note needs corrections", but no rule allows it. *Fix:* "Sustained with corrections" also when an `inconsistency` flag names a factual claim in a public artifact.
23. **`viva.md` "Getting the trail":** `trail --sample` works only on Claude Code sessions. For pasted trails, which is everyone on Claude.ai or ChatGPT, I sampled with a hand-written `random.Random(seed)`, which undermines "so the choice isn't the examiner's". *Fix:* `trail --from-file trail.md --sample 2` (B12).
24. **Nothing tells the examiner to run the artifact.** The two decisive craft findings came from running the code twice and running the perturbation. *Fix:* for code artifacts: "run it; run it twice; run the step-4 perturbation live."
25. **"Fresh context" isn't really fresh.** A new session still reads `record.json` (prior levels, placement notes, the earlier debrief), so the examiner anchors on them even though the second marker is blind. *Fix:* the examiner reads only the packet, and a `studium.py packet W-0001` command builds it.
26. **The debrief teaches the rubric (Goodhart risk).** The placement debrief told Daniel what "Navigator" requires, and his trail then showed exactly those behaviours. Learning from feedback is the point, but the trail becomes performable. *Fix:* weight live step-7 answers over trail behaviours for AI fluency, and say so.
27. **SKILL.md, the second-marker packet: "[then paste…]".** In practice the packet was about 10,500 words assembled by hand. *Fix:* script it (see 25).

### Record, privacy and the diploma

28. **Every record change is hand-edited JSON.** There is no `add-work`, `add-viva`, `add-evidence` or `new-id`. I wrote six ad-hoc Python snippets, and each was a chance to corrupt the record. *Fix:* add those commands, with `check` run automatically after each.
29. **IDs:** one sequence for all kinds or one per kind? The example (W-0003 with V-0004) is ambiguous.
30. **`questions[].status` values are undefined.** I used `active`. `status` counts only `open`, while the HTML lists `open` and `active`. With the new `public` flag defaulting to false, Daniel's open question appears nowhere, and no flow asks him whether to make it public.
31. **Publishing the viva note.** `record.md` says "Ask the learner before publishing an *excerpt*", but the examiner's `note` ("…did not survive checking") goes on the public diploma without asking. That is a strong reason not to share. *Fix:* ask about the note too, or let the learner choose between the examiner note and their own summary.
32. **The diploma can't be checked.** Artifact links render only for `http` URLs; local paths are dropped. The footer says "Don't trust the number: check the work", but there's no way to reach the work. The placement (background claim, staircase, evidence) is invisible: "6.0 ± 1.2 · 1 work" reads as if the work produced the 6.0.

---

## 3. Scoring sanity

**Does the placement match an MSc and 8 years?** For "Finance" as the whole field, 6.0–6.5 is defensible, since Daniel was genuinely shaky on derivatives and microstructure. The ±1.5 band (4.5–7.5) contains the "obvious" 7. But the result depends on one question per level and on which branch the examiner draws it from. It also hides the thing that matters about Daniel: his credit-risk answers were level 7–8. A recruiter or peer reading "6.0 Graduate" learns the wrong thing. Statistics 4.0 matched the persona well: solid applied regression, weak small-sample time-series inference.

**Does the Contribute work move levels sensibly?** Statistics +0.25 is sensible. Finance **+0.0 after a month of real, public research** is not wrong under the rules, since the work honestly demonstrated 6.0, but it will feel absurd to the learner. The causes are structural: the placement counts undiscounted, a corroborating work at the same level adds nothing, and the "torn → lower" corrections stack (friction 14). The work had real defects, and both markers independently landed at D 6.0, so the *judgement* is consistent. The *arithmetic around it* is what discourages.

**Are the world-evidence rules workable?**
- Mechanically, yes: the cap code works and warns.
- In practice:
  - The caps never bound for this work.
  - Unverified claims lift caps exactly like verified ones (B1, B2). An unverified W3 claim placed Finance at 8.0 "Researcher / Founder" in test T3a.
  - Placement evidence isn't scoped to a field, isn't counted in the profile and isn't shown on the diploma.
  - Critical replies count as W2.
  - The D-before-or-after-cap ambiguity (friction 17) decides whether "evidence arrives later and the level updates" works at all.
  - There is no attestation route for confidential professional work.

## 4. Would a professional find this worth their time?

**The viva, yes.** For about 2.5 hours, Daniel got a hostile reviewer that found two real defects in a note he had already posted (irreproducible results, a crash under his own robustness claim), a recurring blind spot (inference from 10–20 persistent observations), and a sharper next question. Practitioners pay for that kind of review. The blind second marker agreeing exactly on D makes the process feel fair.

**The diploma, no, not as it stands.** It says "Finance 6.0 · Graduate", hides the admission, has no link to the work, and publishes an examiner sentence saying his claims "did not survive checking". He would share it if it showed:
- **branch depth on the headline**, e.g. "Finance 6.0 · credit-risk modelling: staircase held at 7, work at 7";
- **verified attestations** (employer, co-authors) and links to the actual note and code;
- an **excerpt and note he approved**, plus a line on what was fixed after the viva (a v2);
- **peer second markers in his field**: a human credit-risk lead counter-signing would be worth more than any number;
- an export to a LinkedIn-friendly card or an Open Badge.

## 5. Bugs in `studium.py` (16:07 version)

| # | Command / function | What goes wrong (test) | Suggested fix |
|---|---|---|---|
| B1 | `placement_cap` | Ignores `checked` and isn't field-scoped. An unverified W3 claim lifts *every* field in that placement to 8.5 (T3a: Finance 8.0 "Researcher / Founder", Index 10.12) | Count only `checked: true` evidence; add a `field` key to evidence and cap per field |
| B2 | `work_cap` | Ignores `checked`. An unverified W2 lifts the cap from 7.0 to 8.0 (T1a: Finance 7.0 instead of 6.75) | Same |
| B3 | `observations` (placement) | Adjacent-field cap 5.0 not enforced. Statistics placed at 6.5 without a warning, and the Shape flips to π (T2) | `"adjacent": true` on a placement level → cap 5.0 |
| B4 | `field_level` / `uncertainty` | A placement is a permanent, undiscounted floor. A later work at D 4.0 leaves Finance at 6.0 while ± narrows from 1.5 to 1.2 (T4) | Once a work is defended in the field, drop the placement from the max, or treat it as an ordinary observation |
| B5 | `render_md` / `render_html` | Work tags show the raw D ("demonstrated: Finance 7.5") when the computation used the capped 7.0 (T1c) | Show the capped D, with "(7.5 before cap)" |
| B6 | display (`compute`, `status`, `render`) | `f"{x:.1f}"` of quarter levels: 4.25 → "4.2" but 6.75 → "6.8". The board disagrees with the debrief's 4.25 | Show two decimals for quarter steps, or round half-up with `Decimal` |
| B7 | `compute`, AI fluency | Regrades are double-counted: the original and the regrade both enter the mean (T7: 3.17 vs 3.25) | Apply the `replaced` map in the AI-fluency loop |
| B8 | `cmd_status` | `p['ai_fluency'] or '—'` prints "— Outsourcer" when AI fluency is 0.0 (T8) | Test `is None` |
| B9 | `compute`, `works_referred_ever` | Counts placements (and regrades) whose marks give "referred" (T12) | Filter to `kind == "work"` |
| B10 | `compute`, `profile.world`; render | Placement world evidence isn't counted (T11) or shown anywhere on the diploma | Include it, labelled "admission evidence" |
| B11 | `cmd_check` | Catches the two-primaries error, but misses: tier "W5", status "done", date "2027-13-45" (silently becomes None), a missing transcript file, and D recorded on a referred viva (T6) | Validate enums, dates, paths, and "no D on referred" |
| B12 | `trail` | Can't read a pasted or exported trail, so no sampling and no active hours for `source: pasted`. It exits with "No Claude Code sessions found" | Add `--from-file` that parses `p<n>` lines with timestamps |
| B13 | `digest` | Hashes `.DS_Store`, `__pycache__` and generated outputs. Opening the folder in Finder or rerunning the code changes the fingerprint (verified with `.DS_Store`) | Exclude dotfiles and caches by default; add `--exclude` |
| B14 | `render_html` CSS | Axis labels 39 px left of the tracks: `.axis` and `.f` columns are sized in `em` at 12 px vs 15 px font, and labels use `space-between` rather than tick positions (measured in the browser) | Size the columns in `rem`, and place labels absolutely at `i*10%` |
| B15 | minor | `status` counts only `open` questions while HTML shows `open` and `active`; `Index 0` prints as an int on an empty record; "1 works"; `digest` missing from the module docstring's command list | Small fixes |

## 6. Top 5 recommended changes (ranked)

1. **Give branches a visible depth.** Split each staircase into branch and core questions, store a branch result (`fields.*.branches[].held`), and show it on the board and diploma ("Finance 6.0 · credit-risk modelling 7.5"). Without this, experienced specialists will under-rate the diploma and won't share it.
2. **Fix the placement and work arithmetic.** A placement stops being a permanent floor once a work is defended (B4). A work within 0.5 of the placement *confirms* it rather than adding nothing. "When torn, choose the lower" applies once, to the final D, not at every layer. Define "held" once for both staircases, the x.25 tie rule, and how to reconcile D.
3. **Make evidence honest and scoped.** Unverified evidence never lifts caps (B1, B2). Scope placement evidence to a field and show it on the diploma (B10). Add an attestation route for confidential work. Settle the cap question (record uncapped D; the script caps). Say plainly that W2 counts regardless of valence.
4. **Script the bookkeeping and the blind packet.** Add `studium.py packet` (blind second-marker packet; the examiner reads only it), `add-work`, `add-viva`, `add-evidence`, `trail --from-file --sample`, and a stricter `check` (B11, B12). Tell examiners to run code artifacts twice and run the perturbation live.
5. **An admission and diploma a busy professional will finish and share.** Add an orientation (time, what you get, can be split). Offer a quick-placement option, second-mark placements, and base the +0.5 bonus on examined dimensions only. Ask consent before publishing the examiner's note. Render an Admission section and working links to the artifacts (friction 31–32), and fix B5, B6 and B14 so the page doesn't contradict the debrief.
