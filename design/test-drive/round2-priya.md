# Test drive, round 2: Priya (PhD ecologist; admission + a team Contribute work)

Skill v0.2.0, `studium.py` sha 909a985df148 (unchanged during the run). Simulated dates 2027-05-03 → 07-20. One agent played tutor, examiner, registrar and Priya. The two blind second markers and the peer third marker were **fresh subagents** that saw only their packets. Record and files: [`examples/priya/`](../../examples/priya/).

## 1. What happened

| Date | Step | Result |
|---|---|---|
| 05-03 | Admission, about 75 min | Ecology (anchor 7), branch / core / core: 6 held (4.0 / 3.5 / 3.5), 7 held (4.0 / 3.0 / 2.5), 8 not held (3.5 / 2.5 / 2.0, on evolution and physiology). Thesis defense U/O/C mean 3.33, so +0.5. Statistics (adjacent): 4 and 5 held. Thesis and paper recorded as W3, `checked: false`. |
| | Second marker (subagent, hand-built packet) | The same held / not-held at every level and the same D everywhere; marks within 0.5. |
| | `reconcile` | Ecology D 7.5 → **7.0** (the head clamp removes the bonus). Branch 8.0, **shown as 7.0** (cap). |
| 05-06 → 06-09 | Team work W-0001 with Tomás (Contribute, Major, target 7.5) | TEAM.md, DECISIONS.md, a standard-library reanalysis of 24 networks (a synthetic stand-in) and a note: hummingbird networks look less nested mostly because of size; given degrees, no difference. Trail: 26 pasted prompts, sampled p11 and p24. |
| 06-14 | Team viva V-0002: 30 questions, including Seams and Team | Two identical runs. The perturbation `--min-visits 2` **crashed** the code, and the README advertises that command. Prediction 2 of 4 right; feint caught. Staircase 7.0 ✓ 7.5 ✓ 8.0 ✗ 7.5 ✓ 8.0 ✓ 8.5 ✗, so head 7.5. Flag `false-claim`. |
| | Three markers | Examiner U 3.5 · O 3 · T 3 · C 2.5 · AI 3, D Ecology / branch / Statistics = 7.0 / 7.0 / 5.5. Second (subagent): 3.5 / 3.5 / 3.5 / 3 / 3.5, D 7.5 / 7.5 / **7.5**. Peer "ines" (simulated, Ecology 8.5): 3 / 3.5 / 3.5 / 2.5 / 3.5, D 7.5 / 7.5 / **7.5**. |
| | `reconcile` (median of three) | V 3.30, **Sustained with corrections**. Ecology 7.0 after the cap; Statistics 7.5 raw, field 6.5. With two markers: Statistics 5.5 plus `review`. |
| | Board | Ecology **7.0 ± 1.2** · Network ecology 7.0 · Statistics **6.5 ± 1.2 Graduate** · π-shaped · AI 3.38 Navigator · Index 10.25 · calibration +0.1 |
| 07-20 | W2: two outside experts comment publicly, `checked: false` | No change. What-if with the W2 checked: Ecology 7.25, Network ecology 7.25, **Statistics 7.0 Advanced**. |

## 2. Friction, ranked by impact

1. **Secondary fields inherit the primary staircase head.** (`viva.md` "Demonstrated level" step 5; the script's `SECOND_INSTRUCTIONS`.) A viva has one staircase. Both blind markers applied "the weaker of hands and head" to Statistics and gave D 7.5; I judged it separately and gave 5.5. The median moved Statistics from 5.0 to 6.5, on a permutation test and a regression that crashed. *Fix:* the descriptor its own answers matched, at most primary D − 0.5 without its own rungs.
2. **The 7.0 cap hides the branch from the people it's for.** (`admission.md` §2, §6.) Priya's branch held through level 8, with both markers agreeing, but shows 7.0, the same as the field, because the session couldn't open her links. *Fix:* a logged `evidence --check` that any later session or peer can run; until then show "7.0 (8.0 demonstrated, unchecked)".
3. **The placement bonus can never apply.** `admission.md` §6 adds +0.5, `record.md` asks for `head`, and `reconcile` caps D at the head. *Fix:* no head clamp for placements.
4. **The team viva is only half-scripted** (`collaboration.md` §1):
   - the packet has no Seams or Team steps;
   - TEAM.md, DECISIONS.md and brief.md are left out, so I listed them as artifacts;
   - team evidence has to be copied into each member's `works[].world`;
   - adding the W2 to TEAM.md, as instructed, broke the artifact digest, which `check` never verifies.
5. **A peer third marker is invisible and hard to qualify.** `peer_marked` counts only `second_marker: "peer:…"`, so the diploma never shows the peer or their report. "One level above the target" means a level-8.5 peer for a target-7.5 work, which needs checked W3 evidence, and nothing enforces the rule anyway.
6. **The median of three hides disagreement.** A 2.0 spread on Statistics D raised no flag; the third marker shared the second's packet and its reading, and outvoted rather than settled.
7. **No placement packet.** `admission.md` §6 says "via `packet`", but `packet` needs a work id. I hand-built 4,500 words of packet, with marking rules that exist nowhere in the script.
8. **Branch edge cases** (`admission.md` §4):
   - the branch is capped at the first failed field level (no level-9 branch question was ever asked);
   - whether the bonus applies to branches is unstated;
   - the number of adjacent-field questions per level is unstated;
   - there's no rule for a branch head from a mixed viva staircase.
9. **Still no `add-*` commands** (Daniel #28): 8 hand-written JSON edits. Also, `init` doesn't create `admission/`.

## 3. Daniel's v0.1 top findings

| # | Finding | Status | Evidence from this run |
|---|---|---|---|
| 1 | Branch depth visible | **Partly** | The mechanics work: three questions per level, a branch result, branches on the board and diploma. But the cap flattens Priya's branch to the field (friction 2), and in work vivas "hands" binds branch and field equally. |
| 2 | Placement and work arithmetic | **Partly** | Fixed: one "held" rule, unrounded means, D reconciliation, "torn → lower" applied once, band narrowing only for agreeing works. Not fixed: a work at the placement level still adds 0.0 (Priya 7.0 → 7.0, like Daniel 6.0 → 6.0), and the bonus can't apply (friction 3). |
| 3 | Honest, scoped evidence | **Fixed** | Unchecked evidence never lifted a cap (verified both ways); scoped by field; shown as unverified; D recorded before caps; W2 counts whatever its tone. |
| 4 | Bookkeeping and blind packet | **Partly** | `packet` (works only), `trail --from-file --sample` (bug P6), a stricter `check`. Still no `add-*` commands. |
| 5 | Admission and diploma a professional would share | **Partly** | Orientation, splitting, second marking, the U/O/C bonus basis, note consent, the Admission section and artifact links are all done. Still missing: a quick placement, the multi-field staircase on the diploma, and consistent numbers (the Admission line says branch 8.0; the Fields table says 7.0). |

## 4. How it felt in practice

**Branch levels.** Three questions per level was the best change. Branch and core separated cleanly, and the blind marker reproduced every held / not-held decision. The diagnosis was right (deep branch, rusty evolution and physiology); the displayed number isn't.

**Three-marker median.** The arithmetic is right. But both subagents' Statistics D came from the same instruction text, so the third opinion wasn't independent. The peer's most valuable output was its report: it reran the code, said the confound is latitude and climate, noted that H2′, d′ and modularity were missing, and said "vanished" overstates p = 0.44. None of it reaches the diploma. `reconcile`'s printout lacks the third column, so "3.0 / 3.5 → 3.50" reads as "took the higher mark".

**Team viva.** Seams and Team are the strongest additions in v0.2. q13 (lumped subspecies → tied degrees → NODF moves) and q19 (the team's hardest disagreement was settled by the one unreproducible number) were the most diagnostic answers. The consistency check (q4) caught a real compression between the statement and DECISIONS.md. 30 questions took about 65 minutes, over the 45–60 minutes in the table.

## 5. Scoring sanity

A PhD in network ecology (2023), rusty on evolution and physiology: you'd expect a field of about 7 and a branch of about 8.
- **Field 7.0:** right.
- **Branch:** 8.0 demonstrated (right) but shown as 7.0.
- **Statistics:** 5.0 is the adjacent ceiling, not a measurement. 6.5 after the work is plausible for a data scientist, but it got there for the wrong reason, and checked W2 on an *ecology* preprint would lift it to 7.0 "Advanced".
- **Shape:** π-shaped is decided by a 15-minute adjacent check whose cap equals the ≥ 5.0 threshold.
- **Index:** 10.25.

The process judged the work well: a perturbation found a real defect, and three markers independently agreed on "corrections".

## 6. Bugs in `studium.py` (909a985df148)

| # | Where | Reproduction | Fix |
|---|---|---|---|
| P1 | `reconcile_d` (placement) | D 7.5 from both markers with head 7.0 gives 7.0, even with two checked W3 items; without `head`, 7.5 | No head clamp for placements |
| P2 | `placements_view` | `staircase` as `{field: [...]}` (record.md's per-field form) renders nothing; a flat list renders | Iterate per field |
| P3 | `peer_marked`, render | A peer in `marks.third` (`second_marker: "subagent"`) gives 0 and the diploma is silent; `"peer:ines"` gives 1 | Count and render `peer` wherever it sits |
| P4 | `cmd_reconcile` output | No third-marker column | Add it |
| P5 | `reconcile_marks`, `reconcile_d` | Three markers: no `review` even with a 2.0 spread | Flag when max − min ≥ 1.5 |
| P6 | `prompts_from_file` | A title line above the first `---` merges into p1 and strips its timestamp, so the whole trail says "no timestamps" (yet prints a date range) | Skip headings; hours from the timestamped prompts |
| P7 | `cmd_packet` | No placement support. Team packets lack the Seams and Team steps, TEAM.md, DECISIONS.md and brief.md. | Add them |
| P8 | `level_tags`, `placements_view` | A field tag says "(7.5 before the cap)" but its branch doesn't; the Admission line shows the raw 8.0 | One labelling rule |
| P9 | `check` | Doesn't verify artifact digests, the peer's `field_level` ≥ target + 1, or a secondary D far above the field's prior level | Warn on all three |
| P10 | `work_cap` | W2 on the work lifts the cap for secondary fields too (Statistics 7.0 in the what-if) | Cap secondary fields at 7.0 unless the evidence names them |
| P11 | `trail` | A pasted trail always shows "1 sessions" | Infer sessions from 30-minute gaps; fix the plural |

## 7. Inconsistencies between docs

Already covered above:
- bonus vs head (friction 3);
- "via `packet`" (friction 7);
- per-field staircase vs the renderer (P2);
- where a peer's marks go vs what the profile counts (friction 5);
- "judged separately" vs the packet text (friction 1).

Also:
1. `collaboration.md` §2 (a peer one level above the target) vs `levels.md` (above 7 needs checked evidence): Contribute works have almost no eligible peers.
2. `viva.md`'s roles table says the examiner sees the brief; the packet has no brief.
3. `levels.md` ("one narrow work rarely shows more than 3–4 for the whole field") vs hands and head, which give field D = branch D for a branch-only work.
4. `collaboration.md` "record team evidence once in TEAM.md and link it": the caps read only `works[].world`.
5. `collaboration.md` §4 still says "Studium v0.1".

## 8. Top 5 changes

1. **Judge secondary fields on their own evidence**, at most primary − 0.5 without their own rungs. Say so in the marker instructions, make `check` warn on jumps, and scope W2 caps to the fields the evidence names (P10).
2. **Make evidence checkable and the branch honest.** A logged `evidence --check`; show "8.0 demonstrated, unchecked" next to a capped branch; let placements keep the bonus (P1).
3. **Make placements first-class in the script:** `packet V-… --for second` with the admission rules built in, per-field staircases on the diploma (P2), and `add-viva --placement`.
4. **Make peers count and their disagreement visible:**
   - render peer marks and reports wherever they sit (P3, P4);
   - keep `review` across three markers (P5);
   - make a peer eligible at the target level, or with checked W3 in the field;
   - store the spreads between markers: they are the calibration data `collaboration.md` calls Studium's most valuable output.
5. **Script the team viva:** Seams and Team in the step list; TEAM.md, DECISIONS.md and brief.md in both packets; team evidence held in one place that every member's record reads; and TEAM.md kept outside the fingerprinted artifact.
