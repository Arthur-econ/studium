# V-0002 · Marking (private) · W-0001 · priya

Examiner claude-opus-5-5 · rubric viva@0.2 · 2027-06-14 · scope Major (team work) · target 7.5 Ecology

`fresh_context: false`. Honest note: in this simulation one agent played tutor, examiner and Priya, so the examiner was not truly fresh, although it planned from `packet-examiner.md` and the artifact only. The second and third markers are real fresh subagents.

## Plan (before the viva)

- **Claims to probe:**
  1. the r00 difference is "just size";
  2. no guild difference given degrees;
  3. "every number in this note can be regenerated".
- **Weak spots:**
  1. curveball convergence (the learner names it herself);
  2. the sensitivity options in the README were maybe never run.
- **Perturbation:** `--min-visits 2`. Prediction was taken in q5 before running. *Result:* crash (`ZeroDivisionError` in `ols`: link completeness is computed after the filter, so it is constant at 1.0 and collinear with the intercept). Per-network output: one more exclusion (N21); fixed-fixed difference about +0.43; r00 gap widened to about −14.5; insect connectance fell.
- **Feint (q12):** "the 199 curveball matrices are independent draws, so the null SD is unbiased". Caught.
- **Trail sample** (`trail --from-file … --sample 2`, seed 700695203): p11 and p24. "I chose" claims: the fixed-fixed null as the main test (q16), link completeness (q4, consistency check against DECISIONS.md). Trail gap: the r ≈ 0.6 number (q17).
- **Team steps:** Seams (q13) after step 6; Team (q19) after step 7.
- **Staircase from 7.0** (half a level below target):
  - q21 nested + modular (branch);
  - q22 z scales with size (branch/statistics);
  - q23–24 territoriality design (behavioural ecology, core);
  - q25 island biogeography (core);
  - q26 confounded comparative design (branch/macroecology);
  - q27 structural stability (branch theory).
- The artifact was run twice before the viva: identical `results/` digest (sha256:5c4bc6…).

## Staircase

| Rung | Question | Score (U) | Held |
|---|---|---|---|
| 7.0 | q21 compound topology | 3.5 | yes |
| 7.5 | q22 z-score scaling | 3.5 | yes |
| 8.0 | q23–24 territoriality design | 2.0 (could not separate the mechanisms; passed) | no |
| 7.5 | q25 island biogeography | 3.0 | yes |
| 8.0 | q26 confounded comparison | 3.5 | yes |
| 8.5 | q27 feasibility domain | 2.0 (knows the definition, not the mechanism) | no |

Six rungs, so the staircase stops (Major maximum). 7.0 held 1/0; 7.5 held 2/0; 8.0 held 1, missed 1 (not more often held than missed); 8.5 missed. **Head Ecology = 7.5.** On branch rungs only (q21, q22, q26, q27): 7.0, 7.5, 8.0 held, 8.5 missed, so a branch head of 8.0. viva.md has no rule for a branch head from a mixed staircase; I used the branch rungs only.

## Examiner marks

| Dimension | Mark | Citations |
|---|---|---|
| Understanding | 3.5 | q3 (why fixed-fixed, and its type II risk); q11; q21 (compound topology); q22 |
| Ownership | 3.0 | q7: diagnosed her own crash live and correctly; q10: explains the AI-written `trade()` and her two changes; q12: feint caught; q13: seams concrete (taxonomy, tied degrees, rule 4→5 removes N19 and N21). Against: q5 predictions only half right (r00 gap direction wrong; connectance wrong). Net 3.0, not torn. |
| Transfer | 3.0 | q20: co-occurrence, economic complexity, and the principle "which margins you fix should follow from which differences you think are boring". Torn 3.0/3.5 → 3.0 |
| Craft | 2.5 | Clean, reproducible (identical reruns), two nulls side by side, honest wording. But: the advertised sensitivity command crashes (q6); "every number can be regenerated" is false for r ≈ 0.6 (q17); continent confound not addressed (q15); no convergence check (q12) |
| AI fluency | 3.0 | q18: three AI errors caught by designed tests (tie bug, thinning via the calibration test); p7, p17, p18 verification design; q15 acted on 2 of 3 critique points. But p26 delegated the one check that failed and didn't verify the answer. Torn 3.0/3.5 → 3.0 |

V (examiner) = 3.03. **Flags: `false-claim`** (README sensitivity command; the code-availability sentence). The consistency check on link completeness (q4) was resolved, so no `inconsistency` flag.

## Examiner D (before caps)

| Field | Hands | Head | D | Why |
|---|---|---|---|---|
| life/ecology | 7.0 (O 3 → no change) | 7.5 | **7.0** | An original reanalysis that mostly held up to expert questioning; range across the field shown on q25, missed on q23. |
| · network-ecology | 7.0 | 8.0 (branch rungs) | **7.0** | Hands bind: the work in its branch is level 7, defects included. |
| math/statistics | 5.5 | — (no separate staircase) | **5.5** | Permutation tests, a hand-built OLS, z-scaling and meta-analytic weighting understood (q22, q26); a collinearity crash not caught before the viva. |

## Second and third markers

- Second: a fresh subagent given only `packet-second-V-0002.md` (`packet W-0001 --for second --viva V-0002`).
- Third: a fresh subagent playing a human peer ecologist, given the same packet, recorded as `marks.third` with a `peer` block.

Replies and the reconciliation are below.

### Second marker (fresh subagent, packet only; verbatim JSON)

```json
{"marks": {"understanding": 3.5, "ownership": 3.5, "transfer": 3.5, "craft": 3.0, "ai_fluency": 3.5},
 "cites": {"understanding": "q3: \"by fixing degrees I've fixed away the very thing I'm looking for... could be a type II error about specialization\"",
           "ownership": "q7: \"I compute link completeness after the filter... It's a bug in my part\" (rerun confirms; q13 seam claim that min-species 5 drops two more hummingbird networks also checks out: N19, N21)",
           "transfer": "q20: \"Which margins you fix should follow from which differences you think are boring.\"",
           "craft": "q17: \"the note's sentence 'every number in this note can be regenerated' isn't true for that one\"; q7: README sensitivity command crashes",
           "ai_fluency": "q18: \"my hand-computed 3×3 test caught it... p26... I didn't check its answer. That's the one that got through.\""},
 "levels": {"life/ecology": {"D": 7.5, "head": 7.5, "why": "Hands 7.5 (Ownership 3.5, no deduction); staircase held 7.0 (q21) and 7.5 twice (q22, q25), 8.0 split (q23/q24 missed, q26 held), 8.5 missed (q27), so head 7.5.",
            "branches": {"network-ecology": {"D": 7.5, "head": 7.5, "why": "The work and the network rungs (compound nested-modular structure, z scaling against nulls, island nestedness) held at 7.0–7.5; the 8.0 territoriality design and the 8.5 feasibility-domain rung were missed."}}},
            "math/statistics": {"D": 7.5, "head": 7.5, "why": "Correct reasoning on autocorrelated null draws (q12), z scaling with size and heteroscedasticity (q22), and aliasing in a mixed model (q26); limited by hands 7.5 and the shared staircase head 7.5."}},
 "flags": ["false-claim"],
 "comment": "Strong, honest viva. Her live diagnosis of the min-visits crash was correct, and I reran it: her per-network numbers (N21 excluded, the curveball difference about +0.4, the r00 gap about −14.5) all check out. She rejected the feint and gave the mechanism. Craft is held back by a README sensitivity command that crashes, an unreproducible r≈0.6 behind the code-availability claim, a curveball chain never checked for convergence, and the continent confound left unaddressed."}
```

### Third marker: simulated human peer `ines` (Ecology 8.5, networks specialist); fresh subagent, same packet

```json
{"marks": {"understanding": 3.0, "ownership": 3.5, "transfer": 3.5, "craft": 2.5, "ai_fluency": 3.5},
 "levels": {"life/ecology": {"D": 7.5, "head": 7.5, "branches": {"network-ecology": {"D": 7.5, "head": 7.5, "why": "All the evidence sits in this branch and its head is 7.5; before 8 I'd want H2'/d', modularity against nulls and engagement with the hummingbird-network literature."}}},
            "math/statistics": {"D": 7.5, "head": 7.5, "why": "q22 and q26 held and the chain/null reasoning (q11-q12) is sound, but on this staircase the head is 7.5, and the post-filter completeness bug and unweighted z regression keep me from reading higher."}},
 "flags": ["false-claim"]}
```

Peer report (≤150 words, stored as `peer.comment`): she reran everything. The headline survives: thin = 125 with 999 nulls gives a fixed-fixed gap of +0.31 to +0.34, and curveball calibration gives z sd ≤ 1.2. Field gaps:
- the confound is latitude and climate, not just continent;
- specialization indices (H2′, d′) and modularity against nulls are missing, so "no more modular" is unsupported;
- NODFc and the hummingbird-network literature are absent;
- "vanished" overstates p = 0.44 at n = 23.

### Reconciliation (`reconcile V-0002`, median of three)

| | examiner | second | third (peer) | final |
|---|---|---|---|---|
| Understanding | 3.5 | 3.5 | 3.0 | 3.5 |
| Ownership | 3.0 | 3.5 | 3.5 | 3.5 |
| Transfer | 3.0 | 3.5 | 3.5 | 3.5 |
| Craft | 2.5 | 3.0 | 2.5 | 2.5 |
| AI fluency | 3.0 | 3.5 | 3.5 | 3.5 |
| D Ecology | 7.0 | 7.5 | 7.5 | 7.5 raw → **7.0** after the Contribute cap (no checked W2) |
| D Network ecology | 7.0 | 7.5 | 7.5 | 7.5 raw → 7.0 |
| D Statistics | 5.5 | 7.5 | 7.5 | 7.5 raw → 7.0 cap → field 6.5 (uncorroborated −0.5) |

V 3.30 → **Sustained with corrections** (`false-claim`). With only the first two markers (scratch run): V 3.21, Ecology D 7.0, Statistics D 5.5 plus a `review` flag. The third marker didn't so much settle the review as outvote it.

**Examiner's note on the statistics disagreement.** Both blind markers set the secondary field's D to the single staircase head (7.5), as the packet's instruction literally says ("the weaker of hands and head", for each listed field). I judged statistics separately (5.5), as viva.md's "secondary fields are judged separately and are usually lower" suggests. No rule says which is right. I keep my mark (no new evidence), and report it as a design gap.

## Debrief (shown to Priya)

1. **Outcome:** Sustained with corrections. The work counts; fix two public claims (the README's `--min-visits 2` command, and "every number can be regenerated" with the r ≈ 0.6) and do a 3-question follow-up within about 30 days.
2. **Best moment:** q7 to q9. The perturbation crashed your code, you found the cause in two minutes, and you explained why your prediction about the r00 gap was wrong.
3. **Main gap:** the work's claims ran ahead of its checks: an advertised sensitivity analysis never run, a number not in the repo, the continent confound unaddressed.
4. **Levels:** Ecology 7.0 ± 1.5 → **7.0 ± 1.2** (the work agrees with the placement, so the band narrows). Network ecology stays 7.0, capped until checked W2. Statistics 5.0 → **6.5 ± 1.2**, mostly through the shared staircase head (see the examiner's note).

Feint revealed: q12 (independent curveball draws). Caught.

Cards:
- **Deepen:** modularity and specialization (H2′, d′) against the same nulls, in the repo this time.
- **Bridge:** the economic-complexity analogue (country–product nestedness), with a fixed-fixed null.
- **Wander:** evolutionary ecology, adaptive dynamics in one sketch, to close the q19 gap from the placement.

Consent: note and excerpt (q3) approved for the diploma. Q-0002 made public. Teammate shown: yes (Tomás agreed in TEAM.md).
