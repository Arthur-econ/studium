# Test drive: Maya, a school-leaver who doesn't know what to study

**Skill:** `skills/studium/` v0.1.0, rubric viva@0.1
**Learner:** Maya, 18, simulated. No coding background, decent at school maths, curious about cities, music and money.
**Simulated dates:** 2027-01-04 → 2027-01-16
**Record:** `examples/maya/` (record.json, works/, artifacts/, transcript.md, transcript.html)
**Full conversation:** `design/test-drive/maya-session-log.md`. Vivas are verbatim in `examples/maya/works/W-…/viva-V-….md`.

One agent played the skill and the learner, kept strictly separate. Two fresh blind subagents did the second marking. The door cards and trail moments were drawn with `random.SystemRandom`. The examiner's marks were locked in a file before each second marker ran.

> **The skill changed during the test.** Around 16:06–16:07, `SKILL.md`, `viva.md`, `record.md` and `studium.py` were edited and `reference/collaboration.md` was added (team works, peer marking, public questions). The flows tested here (matriculation, tutor, Sketch viva, levels, board, render) were unchanged by those edits. The final `compute`/`render` ran on the new script, and every bug below was re-checked against it.

---

## 1. What happened

| Date | Step | Result |
|---|---|---|
| 01-04 | `/studium` with no record → Start → "starting fresh" → matriculation | ~50 min. The Wondering (4 questions), 14 door cards, 4 starter questions (3 on her pull, 1 wildcard), a matriculation statement in her voice, `init`, then the first brief and a field map. |
| | The door draw was random | Neither music door came up (arts gave the logo question, letters gave "literally"). She picked 5 (€1,000 at 20), 6 (traffic jams), 10 (viral video) and 12 (placebos). |
| | Starter questions | Q-0001 savings (Finance), Q-0002 bus app (Urban studies), Q-0003 playlists (Digital culture, which she edited from TikTok to Spotify), Q-0004 **wildcard** CO₂ (Climate science). |
| 01-05→08 | W-0001 savings simulator (Explore · Sketch) | ChatGPT wrote `savings_sim.py` (it runs: fixed vs random returns, inflation) and she wrote `answer-to-dad.md`. Trail: 28 prompts, ~3.8 h. She caught one AI arithmetic error. |
| 01-09 | Viva V-0001 (not fresh: she declined a new session) | She predicted the 7%→4% perturbation backwards, then explained the flip herself. She caught the feint. Examiner V 2.35, second marker V 2.58, **reconciled V 2.43 (2.42 in the script) → sustained with corrections**. D: Finance 2.0, Probability 1.0, Software engineering 1.0. Spark 4. |
| 01-11→14 | W-0002 wildcard essay on CO₂ (Explore · Sketch) | 685-word essay plus her own first draft. Trail: 22 prompts, ~4 h. She caught the AI's "grammar fix" changing the physics. |
| 01-16 | Viva V-0002 | She missed the logarithmic response unaided, then reasoned it out after checking. She caught the feint. Examiner V 2.50, second marker V 2.43, **reconciled V 2.43 → sustained with corrections**. D: Climate 2.0, Physics 1.0. Spark 3. |
| 01-16 | `status` + `render` | **Finance 1.5 ± 1.2 · Climate science 1.5 ± 1.2 · Probability, Software engineering, Physics 0.5 ± 1.2.** Index 2.47, Depth 1.5, Seedling, AI fluency 2.5 (Driver), calibration +0.3 (she overestimates). |

Both outcomes came down to one rounding tie (see F1).

---

## 2. Friction log

Ordered by impact. "→" gives the proposed fix.

### Viva and marking

**F1. Reconciliation ties are undefined, and they decided both outcomes.** viva.md, *Second marking and reconciliation*: "final = mean of the two, rounded to the nearest 0.5." In both vivas the AI-fluency marks were 2.5 and 3.0, so the mean was exactly 2.75. Rounding down gives V 2.43 (corrections); rounding up gives V 2.50 (sustained). I applied the general rule "when torn, choose the lower". Each single marker alone would have produced the opposite outcome on one of the two vivas. So outcomes near V 2.5 are coin flips, decided by an unstated tie rule.
→ State it: "ties go to the lower mark". Better still, compute V from the *unrounded* means and let `studium.py reconcile V-…` do the whole step (both mark sets in, final marks, V, outcome and drift check out).

**F2. Sketch scope leaves out the feint and every Transfer question, but the rest of the skill assumes both.** viva.md, *Length by scope*: Sketch = "1, 2, 4, 7, 11, 12". Step 6 (feint) isn't in that list, yet SKILL.md step 4 says to plan "a **feint**", the debrief requires "the feint revealed", and Ownership 4 requires "catches the feint". Transfer is 15% of V, but steps 8 and 10, the only ones that feed it, aren't in Sketch. Transfer was therefore marked from incidental remarks, and that's where the markers disagreed most (1.5 vs 2.5 in V-0001). I ran the feint anyway, following SKILL.md.
→ Sketch = 1, 2, 4, **6**, 7, **8**, 11, 12. That adds about 2 minutes.

**F3. There's no rule for reconciling D.** viva.md reconciles the five dimensions only. Finance D was 1.5 (examiner) vs 2.5 (second); Physics was 1.0 vs 1.5. I used the dimension rule by analogy.
→ Add: "D: same rule as the dimensions (mean, ties to the lower); if 2+ apart, take the lower and flag `review`." Better: recompute the hands half from the *final* Ownership.

**F4. The second-marker packet isn't blind enough and misses context it needs.** SKILL.md, *Second-marker packet*: "[paste]… the trail summary". The summary is written by the examiner: question level, highlight, mix. That anchors the second marker's AI-fluency mark. The packet also doesn't say which question was the feint or which steps the scope runs, and without those the second marker can't apply "catches the feint" or judge Transfer fairly. (I added both.)
→ Send the raw trail (or at least the sampled prompts plus counts), the scope's step list and the feint's question id.

**F5. Corrections have no procedure.** viva.md, *Outcome*: "flagged until a 3-question follow-up on the named gaps is passed." Nothing says who runs it, when, how it's marked or what "passed" means. record.md says a corrections viva needs only `"corrects": "V-…"`, but `check` rejects that without a `work` key (B11). The script ignores corrections vivas, so the flag never clears and the diploma says "viva corrections" forever. `status` doesn't show pending follow-ups (B12). Both of Maya's works now carry open flags that nothing will remind her about.
→ Write a 5-line procedure (3 questions, each held at ≥ 2 on its dimension = passed), give it a schema (`result: passed|failed`), have the script flip the work to `sustained`, and show "Due:" on the board.

**F6. The learner can't self-predict marks she has never seen.** viva.md, *Before the viva*, item 1: "their self-predicted marks (0–4 on each dimension)". Maya asked "what even is transfer and craft". No learner-facing rubric exists, so I improvised one.
→ Put five one-line, plain-English dimension descriptions in viva.md for the statement step.

**F7. Trail tooling only works for Claude Code trails.** viva.md: "pick them at random with `scripts/studium.py trail --sample 2`". Pasted trails (the normal case for ChatGPT or Claude.ai users) have no tool for numbering, sampling or summarising, so the examiner ends up choosing the "random" moments. Active hours aren't available either, because chat exports have no per-message times, so velocity falls back on a self-estimate.
→ `studium.py trail --from-file pasted.md` that numbers prompts, samples, counts and writes `trail.md`.

**F8. There's no template for the viva file, and flags aren't defined.** SKILL.md step 8 lists what goes in `viva-V-….md` but not its shape. I invented: private plan → verbatim → marks table → D table → debrief. record.md lists the flags (`polish`, `inconsistency`, …) without saying what they mean. The second marker read "polish" and "inconsistency" its own way.
→ Ship a viva-file template, and a one-line definition per flag.

**F9. The debrief is a wall of text.** SKILL.md step 9 asks for outcome, five marks with quotes, the feint, the trail summary, levels before → after, 3 strengths, 2 gaps, the new question, 3 cards and the spark rating. That's about 400 words, landing on a nervous 18-year-old.
→ Lead with a 4-line headline (outcome, best moment, one gap, level change) and offer "want the full breakdown?". Keep the full version in the file.

**F10. The examiner's voice is cold, with nothing for nerves.** "Thanks. Next question." comes about 10 times per viva. Maya said "kinda nervous lol" and the only guidance on anxiety is in admission.md.
→ One line in viva.md: a brief reassurance is allowed before the ground rules ("this isn't pass/fail for you as a person; referral is normal").

### Matriculation and tutor

**F11. Door cards: 14 at once, chosen blind to the Wondering, with a wildcard loophole.** matriculation.md §3. Fourteen numbered questions is a wall on a phone. Because one of two doors per domain is drawn at random, Maya's strongest interest (music) had no door at all. The wildcard rule, "a domain they did **not** pick", could legally make *arts/music* her "wildcard", since she didn't pick the logo door. It also doesn't say how the wildcard is chosen. And LLMs aren't random, so "pick one of the two at random" needs a tool.
→ Draw doors after the Wondering, let one strong Wondering theme add its matching door, and show 7 + "show me 7 more". Define the wildcard as a domain touched by neither the picks nor the Wondering, chosen at random. Add `studium.py doors` (real randomness, plus a record of what was shown).

**F12. Record creation leaves details undefined.** matriculation.md §6: "fields touched set to `visited` (level 0)". record.md has no `visited` status, and "touched" isn't defined (primaries only? bridges? picked doors?). I added all 8 fields named in the starter questions as `{}`. Question statuses (`open`/`active`/`answered`) are used but never defined. There's no field for the wildcard (I added `"wildcard": true`), and nowhere to keep the Wondering answers or the doors shown and picked, which the Compass and the tutor will want later.
→ Define these in record.md, and add `learner.matriculation: {wondering:[…], doors_shown:[…], doors_picked:[…]}`.

**F13. The first session ends just before the fun part.** matriculation.md says 30–45 min. With the first brief and field map it was ~50 min, ending with "come back and say defend", after which Maya was alone with ChatGPT for three evenings with no check-in. That's the likeliest drop-off point.
→ Start the sketch inside session 1 (first 15–20 min of building with the tutor), and suggest a check-in ("/studium" after the first evening shows "W-0001 · day 2 · stuck?").

**F14. The field map is sized for a project, not a Sketch.** tutor.md, *Learning-protective defaults*: "start with a 15-minute map". For a 3–5 hour sketch that's out of proportion. I did a 2-minute version.
→ "2 minutes for a Sketch, 15 for a Project or more."

**F15. The brief has no anchor for target levels or field choice.** tutor.md, *Scoping a work*: "Target level: what level the work is aiming at". Nothing says what a first sketch should target (I used 2). And for "AI wrote my code", should `computing/software-engineering` be listed as a field? The second marker gave SE 1.5 and I gave 0.5.
→ "A first sketch in a new field targets 1.5–2.5. List a field only if the learner will be asked about it in the viva."

**F16. The build lane is ambiguous.** tutor.md, *The build lane*: "When they ask, build it." If the tutor builds it, the trail sits in the tutoring conversation and the viva can't be fresh. If the learner builds elsewhere, the trail is pasted (F7). The skill doesn't recommend either.
→ Recommend building in a separate session or project folder, so `trail` can extract it and the viva starts fresh.

### Levels and diploma

**F17. The Index reads like a level.** levels.md, *Studium Index*. The board says "Index 2.47 · Depth 1.5". Maya: "whats the 2.47 then, i thought that was my level".
→ Label it everywhere as "Index (sum of fields, not a level)", or put it last.

**F18. No stage name for levels between 0 and 1.** levels.md level table. A level of 0.5 shows the stage "—", which the table defines as "Nothing yet; the field is unexplored", although she made something.
→ Add "0.1–0.9 · First steps".

**F19. School knowledge doesn't count.** SKILL.md, *Start*: fresh learners go straight to matriculation and skip placement. Maya's decent school maths shows as Probability 0.5 because only defended work counts (see §3).
→ Offer an optional 10-minute "school placement" in matriculation for up to two subjects she was good at (staircase from 2, capped at 3).

**F20. The diploma's "Don't trust the number: check the work" has nothing to check.** Local artifact paths and viva transcripts aren't linked (B19), so a learner without a public repo has an uncheckable diploma.
→ Render relative links to `artifacts/` and `works/…/viva-*.md`, and offer "publish to GitHub Pages" as a flow.

**F21. Questions are never made public.** collaboration.md / record.md, `questions[].public`. The new render shows open questions only when `public: true`, but no flow ever asks the learner, so Maya's diploma has none.
→ Ask in the debrief: "Put this question on your public page?"

**F22. The board example promises more than the script delivers.** SKILL.md, *The board*: "· 6 days in" and "Next [1]…". `status` prints neither, and it hides works in `corrections`.
→ Have the script print days-in and the "Due" lines; Claude adds the next actions.

---

## 3. Scoring sanity

| Field | Result | What Maya can really do | Verdict |
|---|---|---|---|
| Finance | 1.5 ± 1.2 Curious | Explains compounding, why inflation doesn't change the winner, and the rate threshold (after checking). Can't explain volatility. Knows nothing about corporate finance, banking or markets. | **Fair field-wide.** About 2 in personal finance, which the branch records. |
| Climate science | 1.5 ± 1.2 Curious | Explains the greenhouse mechanism, energy balance and water-vapour feedback in her own words, better than many adults. Didn't know the response is logarithmic. Knows nothing about the carbon cycle, models or impacts. | **Fair.** |
| Probability | 0.5 ± 1.2 "—" | School-level probability and exponents. Reads a median and percentiles. Can't explain the Gaussian or volatility drag. | **Too harsh.** A strong school-leaver is about 2 by Studium's own table. The secondary-field D (1.0) minus the first-work discount (−0.5) wipes out what she brought with her. |
| Software engineering | 0.5 ± 1.2 | Has run Python, edited a constant and read a `range()` boundary. Wrote no code. | **Fair**, though arguably the field shouldn't be listed at all (F15). |
| Physics | 0.5 ± 1.2 | Did the mole arithmetic and explained radiative balance qualitatively. | **Slightly harsh.** 1.0 would match "Curious". |
| AI fluency | 2.5 Driver | Caught an AI arithmetic error and a meaning-changing "polish". Asked for the method instead of the answer once. Delegated the final check and waved off a key term. | **Fair.** |

**Patterns:**
- **The discounts stack at the bottom of the scale.** Ownership 2.5 (−0.5) plus the first work's corroboration discount (−0.5) turns a level-2 sketch into a 1.5 field level and a secondary field into 0.5. That's honest for a whole field, but it makes the first weeks look like nothing happened in the secondary fields.
- **"Corrections" is the normal beginner outcome.** U/O/T/AI aren't scaled to level (only Craft says "for its level"), so a well-defended level-2 sketch by a level-2 learner lands at V 2.25–2.5. Sustained needs ≥ 2.5. Combined with F1 and F2, both of Maya's outcomes depended on a tie and an unasked Transfer question. Either say clearly that corrections is the expected first outcome, or add the Transfer step and the tie rule and see where V lands.
- **Neither marker was lenient.** The non-fresh examiner was *lower* than the blind second marker in V-0001 and higher in V-0002, so there was no rapport drift. "When torn, choose the lower" pulled the examiner down 0.5 several times. If anything the system errs harsh, which matches its stated intent.
- **The marking substance worked.** Both markers independently found the same main weakness in V-0001 (her own random-year output contradicts the "still wins" draft) and in V-0002 (the "All checked" claim versus delegated checking). Their D for the primary field matched in V-0002. That's encouraging for inter-rater reliability.

---

## 4. Experience

**Times (simulated, real-world):**

| Part | Time |
|---|---|
| Matriculation | ~40 min |
| First brief + field map | ~10 min |
| Building W-0001 | ~3.8 h over 3 evenings |
| V-0001: packet | ~12 min (statement, pasting the trail) |
| V-0001: viva | ~17 min |
| V-0001: marking + second marker | ~2–3 min (each subagent took 85–100 s) |
| V-0001: debrief | ~5 min |
| Wildcard brief | ~9 min |
| Building W-0002 | ~4 h |
| V-0002 + board + diploma | ~50 min |

Studium overhead was about 2.5 h, against about 8 h of making: a healthy ratio.

**Would she stay?** Probably, for these two sketches. The best moments were the **predict-then-verify** steps: "the 4% thing kind of blew my mind", and the logarithm she'd skipped. Those are real learning moments, and they happened *inside the viva*, which is the design's strongest idea. The wildcard worked too: "sounds like school" became spark 3 and a new question ("why is 2 degrees a big deal?").

**Where she'd drop off:**
1. **Between the brief and the viva** (F13). Three evenings alone with no check-in, and "defend" is a scary word.
2. **The 14-door wall** on a phone (F11). Not fatal, but it's where attention dipped.
3. **The diploma moment.** After about 8 hours of work: "Seedling", "0 · 0" fields at ≥ 3, three fields shown as "—", and both works with an unexplained "viva corrections". Maya: "1.5 out of 10 after like 8 hours?" The tutor's explanation rescued it ("a strong school-leaver is about 2, you got to 1.5 in two fields in two weeks"), but none of that framing is in the skill (F17, F18).
4. **Corrections that pile up silently** (F5). A month later she'd have four open flags and no idea what they mean.
5. **Viva tone.** Robotic repetition. She was fine, but a more anxious learner might not be (F10).

---

## 5. Bugs in `studium.py`

All reproduced on scratch copies of the record (not Maya's). Commands assume `SP=skills/studium/scripts/studium.py`.

| # | Command | Problem | Suggested fix |
|---|---|---|---|
| B1 | `studium.py --home X status` | `error: argument cmd: invalid choice: 'X'`. `--home`/`--today` work only *after* the subcommand, and SKILL.md never mentions `--home`. The "No record" hint omits `--home`. | Add the common args to the top-level parser too, and document `--home`. |
| B2 | `trail --project …/ring-road` | `d.name.startswith(enc + "-")` also matches a sibling project `…/ring-road-old`. Its prompts were **included and sampled for the viva** in my test. That's a privacy problem (rule 8) and a validity problem. | Exact directory match. Optionally check each entry's `cwd`. |
| B3 | `trail` on a prompt that is only pasted content | Prints `[pasted] AAAA…` with the pasted text, contradicting the header "Pasted material is noted but not shown". It can leak private documents into `trail.md`. | Print `[pasted, N chars]` only. |
| B4 | `trail` | No way to read a pasted or exported trail (F7). | `--from-file` mode. |
| B5 | `digest <folder>` | The hash changed after macOS created `.DS_Store` (`d496…` → `28a0…`). `__pycache__` would do the same. | Skip dotfiles and `__pycache__`, or honour `.gitignore`. |
| B6 | `compute` with a regrade | AI fluency counts **both** the regrade and the viva it replaces (test: 1.83 instead of 1.5). | Apply the same `replaced` map used in `observations()`. |
| B7 | `render` with a regrade | The regrade has no `work` key, so the work card keeps showing the *original* D and V ("Finance 2.0", "V 2.42") while the field level uses the regrade (2.5). The diploma contradicts itself. | Resolve `regrades` → the original's `work`. |
| B8 | `check` | A D for a field **not in the work's `fields`** is accepted. Test: a CO₂-essay viva with `arts/music: 3.5` gave Maya **Music 3.0 Apprentice**, Index 4.23, Shape Explorer, with no warning. | Error (or at least warn) when `levels` keys ⊄ `work.fields`. |
| B9 | `check` | A work `status` that disagrees with its viva outcome isn't flagged. A work left `active` after a corrections viva vanishes from the diploma and shows as Active on the board. | Cross-check status against the latest counted viva. |
| B10 | `check` | Accepts unknown slugs (`earht/climate-sciense`), marks off the 0.5 grid (2.3) and dangling refs (`opens: ["Q-9999"]`). | Ship `atlas.json` and validate against it, plus step and reference checks. |
| B11 | `check` on a corrections viva written per record.md (`"corrects": "V-0001"`) | `ERROR V-0003: refers to unknown work None`. Even with `work` set, nothing clears the flag: the card still reads "viva corrections". | Derive the work from `corrects`, add `result`, and flip the work to sustained when passed. |
| B12 | `status` | Works in `corrections` aren't listed (no "follow-up due"), and there's no days-in. | Add a "Due" line and days since `started`. |
| B13 | `status` | `AI fluency {p['ai_fluency'] or '—'}` prints "— Outsourcer" for a real 0.0. | `if p['ai_fluency'] is None`. |
| B14 | `status` | Bars use banker's rounding: 0.5 → 0 blocks, 1.5 → 2, 2.5 → 2, 3.5 → 4. | `int(level + 0.5)`, or half blocks. |
| B15 | `compute`/`render` | `round(2.425, 2)` gives 2.42, so the diploma says **V 2.42** where the debrief (by hand) says 2.43. Neither `compute` nor `status` prints a viva's V, so Claude has to compute it by hand. | Round half up (Decimal), and print V and the outcome per viva in `compute`. |
| B16 | `transcript.html` (desktop) | The axis ticks don't line up with the tracks. The axis spans 209–881 px and the track 248–859 px, so the 1.5 dot sits right under the "2" label. Cause: `13em`/`7.5em` grid columns resolve against 12px in `.axis` vs 15px in `.f`. Mobile is fine. | Use rem/px columns, or position the tick labels absolutely at `i·10%` inside a track-width box. |
| B17 | `transcript.html` | The velocity note says "needs 2 fields started from scratch". Maya has 5; the real condition is 2 from-scratch fields *reaching 3.0*. | Fix the wording. |
| B18 | md + html | The outcome is printed raw ("viva corrections"). | Map it to "sustained with corrections (follow-up pending)". |
| B19 | md + html | Only `http` artifact URLs are linked. Local `path`s and viva transcripts aren't, and the schema has no `path` key (I added one). | Document `artifact[].path` and render relative links. |
| B20 | `level_name` | Levels between 0.1 and 0.9 get the name "—". | See F18. |

Everything else checked out. `init`, `--today`, compute's arithmetic (levels, ±, Index, calibration, AI-fluency tier) and the mode caps matched my hand calculations. The new `check` catches two primary fields.

---

## 6. Top 5 recommended changes (ranked)

1. **Make reconciliation deterministic and script-owned.** Add `studium.py reconcile`: unrounded means (or an explicit "ties go lower" rule), a D-reconciliation rule, drift detection, and V and the outcome printed back. Both of Maya's outcomes flipped on a 2.75 tie (F1, F3, B15).
2. **Fix the Sketch viva.** Add the feint (step 6) and one Transfer question (step 8). Send the second marker the scope's step list, the feint's id and the raw trail instead of the examiner's summary (F2, F4). As it stands, the skill's own documents contradict each other and 15% of V is unevidenced.
3. **Implement corrections end to end.** A short procedure, a `result` field, the script clearing the flag, "Due" on the board and a readable diploma label (F5, B11, B12, B18). Otherwise every beginner collects permanent, unexplained flags.
4. **Harden the data layer.** `check` should validate D fields ⊆ work fields, status vs outcome, slugs against a shipped `atlas.json`, 0.5 steps and references. Fix `trail`'s sibling-project leak and pasted-content leak, and add `trail --from-file` for non-Claude-Code learners. Make `digest` ignore dotfiles (B2–B10).
5. **Smooth the beginner's first two weeks.** Fewer, Wondering-aware door cards with a proper wildcard rule (F11). Start building inside session 1, with a check-in (F13). A plain-English rubric before self-prediction (F6). A headline-first debrief (F9). Diploma framing for low levels: a "First steps" stage, an Index labelled "not a level", no bare "0 · 0", the axis fixed, local links (F17, F18, F20, B16). An optional school placement so that strong school subjects don't show as 0.5 (F19).
