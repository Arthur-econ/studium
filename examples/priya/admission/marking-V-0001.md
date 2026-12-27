# V-0001 · Placement marking (private) · priya

Examiner: claude-opus-5-5 · rubric viva@0.2 · fresh context (first contact) · 2027-05-03

## Plan (written before the interview)

- Anchor: doctorate → 7; staircase starts at 6, three questions per level (one network-ecology branch, two core), climb while held.
- Core questions spread over the field's main branches: population (q13), community/ecosystem (q14), coexistence theory (q16), macroecology/physiology (q17), evolutionary ecology (q19), physiological/global-change ecology (q20). Branch: network ecology (q12, q15, q18).
- Work defense on the thesis: viva steps 1, 2, 3, 4, 6, 8. Feint (q10): "bumblebees took over from flies at the top sites, so the networks became more nested" (false on both counts, per q7).
- Perturbation (q9): halve sampling effort at the two highest sites → rewiring component. Checkable only against her own appendix (no artifact to run).
- Adjacent: statistics at 4 and 5, three core questions each.

## Evidence recorded

| Item | Tier | Field | url | checked |
|---|---|---|---|---|
| PhD thesis (2023), university open repository | W3 (doctorate) | life/ecology | placeholder, not opened | false |
| Peer-reviewed paper (2024) from thesis chapter 2 | W3 (peer-review) | life/ecology | placeholder, not opened | false |

The examiner can't open links in this session, so both are unchecked: the placement cap stays 7.0 for ecology. Two checked W3 items for ecology would lift it to 10.

## Examiner marks: work defense

| Dimension | Mark | Evidence |
|---|---|---|
| Understanding | 3.5 | q7: problem-first walkthrough; q6 corrects her own headline ("rewiring is real but smaller than I claimed") |
| Ownership | 3.5 | q5 proposes a better method unaided; q9 prediction with direction, mechanism and size from her appendix; q10 feint caught at once. Torn 3.5/4 → 3.5 |
| Transfer | 3.0 | q11: microbiome sequencing depth as the same artefact; food webs as a case with less rewiring. Torn 3.0/3.5 → 3.0 |
| Craft | 3.0 | q5, q8: volunteers that the rewiring headline was too high and robustness optimistic; the thesis as defended had an overclaimed central number |
| AI fluency | 3.0 | q28: null-calibration test written before the null model; caught a NODF tie bug by testing on known matrices. Navigator; one designed check isn't yet an Orchestrator workflow |

Mean of U, O, C = 3.33 ≥ 3.2 → **+0.5** to the ecology placement.

## Examiner: staircase scores (Understanding)

| Level | Branch | Core | Core | Mean | Min | Held |
|---|---|---|---|---|---|---|
| Ecology 6 | q12 4.0 | q13 3.5 | q14 3.5 | 3.67 | 3.5 | yes |
| Ecology 7 | q15 4.0 | q16 3.0 | q17 2.5 | 3.17 | 2.5 | yes |
| Ecology 8 | q18 3.5 | q19 2.5 | q20 2.0 | 2.67 | 2.0 | no |
| Statistics 4 | q21 4.0 | q22 3.5 | q23 3.5 | 3.67 | 3.5 | yes |
| Statistics 5 | q24 4.0 | q25 3.5 | q26 3.5 | 3.67 | 3.5 | yes |

- q17 needed the plain-words follow-up; the plain version held the main point but not the temperature term (2.5).
- q19, q20: honest partial answers with passes; no bluff.
- The staircase stopped at 8 for the field. The branch question at 8 held (3.5), so the branch result is 8, ceiling-limited: no branch question was asked at 9, because admission.md stops the staircase when the level isn't held.

## Examiner D (before caps)

| Field | Staircase | Adjustment | D | head | Why |
|---|---|---|---|---|---|
| life/ecology | 7 | +0.5 | **7.5** | 7.0 | Held 6 and 7 across the field; 8 failed on evolutionary and physiological questions (q19, q20); strong thesis defense. |
| life/ecology · network-ecology | 8 | (none applied; the doc doesn't say whether the bonus applies to branches) | **8.0** | — | Branch answers at 4.0, 4.0, 3.5 at levels 6–8; q18 designs a sampling-null for rewiring. |
| math/statistics (adjacent) | 5 | none (adjacent) | **5.0** | 5.0 | Held 4 and 5 cleanly; ceiling of the adjacent staircase, not of the learner. |

## Second marker

Fresh subagent, given only `admission/packet-second-V-0001.md` (hand-assembled, since `packet` needs a work id). Its JSON reply and the reconciliation are appended below.

### Second marker's reply (verbatim JSON, fresh subagent, 2027-05-03)

```json
{"marks": {"understanding": 3.5, "ownership": 3.5, "transfer": 3.5, "craft": 3, "ai_fluency": 3.5},
 "cites": {"understanding": "q8: \"my robustness results are optimistic exactly where it matters, at the top\"", "ownership": "q10: \"No, the other way round... the top networks were less nested, not more\" (feint caught; q5 proposes coverage standardization unaided)", "transfer": "q11: \"In microbiome data the 'sampling effort' is sequencing depth... shallow samples invent rewiring\"", "craft": "q5: \"My headline 'rewiring explains about 40%...' is probably too high\" (volunteers limits; rarefaction appendix, pollen-load check)", "ai_fluency": "q28: \"Before you write the null model, write a test... z-scores... must be centred on zero\"; caught the NODF tied-degree error"},
 "staircase_scores": {"q12": 4, "q13": 3.5, "q14": 3.5, "q15": 4, "q16": 3, "q17": 3, "q18": 3.5, "q19": 2.5, "q20": 2.5, "q21": 4, "q22": 4, "q23": 4, "q24": 4, "q25": 3.5, "q26": 4},
 "levels": {"life/ecology": {"D": 7.5, "head": 7, "why": "Levels 6 (mean 3.67) and 7 (mean 3.33) held, level 8 not (mean 2.83: hedged on adaptive dynamics, passed on acclimation); strong defense (U/O/C mean 3.33) adds 0.5.", "branches": {"network-ecology": {"D": 8, "why": "Branch questions scored 4, 4 and 3.5 at levels 6 to 8 with no gaps, so the branch result is 8; no adjustment applied."}}},
            "math/statistics": {"D": 5, "head": 5, "why": "Level 4 (mean 4.0) and level 5 (mean 3.83) held; adjacent field, so no work-defense adjustment."}},
 "flags": [], "comment": "A credible, self-critical defense. She volunteered that sampling inflates her headline rewiring figure, gave a correct effort prediction with magnitudes, and caught the feint at once. Branch knowledge is strong through level 8. Core ecology fades at level 8 (hedged adaptive dynamics, passed acclimation). Evidence is unchecked, so the 7.0 cap applies. No polish flag: the hedges and passes look genuine, though the text-mode answers are long. A live or voice follow-up would firm up calibration."}
```

Agreement: same held/not-held decision at every level, identical D in every field and branch. Largest per-answer gap: q20 (2.0 vs 2.5) and q17 (2.5 vs 3.0).

### `reconcile V-0001` (studium.py 909a985df148)

```
understanding 3.5/3.5 → 3.50 · ownership 3.5/3.5 → 3.50 · transfer 3.0/3.5 → 3.25 · craft 3.0/3.0 → 3.00 · ai_fluency 3.0/3.5 → 3.25
V 3.33 → SUSTAINED
D Ecology: 7.0 · Network ecology 8.0
D Statistics: 5.0
```

**Registrar note.** Both markers recorded Ecology D 7.5 (staircase 7 + 0.5 for the strong defense, as admission.md §6 says) and `head` 7.0 (as record.md asks for placements). `reconcile` clamps D to the head ("D is never above the staircase head"), so the +0.5 is silently lost: D_raw is 7.0. Here it changes nothing, because the unchecked evidence caps the placement at 7.0 anyway. The branch has no head, so it keeps 8.0 raw and shows as 7.0 after the cap.

## Debrief (shown to Priya)

1. **Placed:** Ecology **7.0 ± 1.5**, about master's level across the whole field, which is the ceiling for a placement without checked evidence. Statistics **5.0 ± 1.5**, the adjacent ceiling.
2. **Best moment:** q18, designing a within-site split as a sampling null for rewiring.
3. **Main gap:** core ecology at level 8, especially evolutionary ecology (q19) and thermal physiology (q20).
4. **Network ecology:** your branch held through level 8 (8.0 demonstrated), but it shows as 7.0 until the thesis or paper link is checked against the work. Checking both W3 items would let the branch show at 8.0.

What would raise it: check the evidence links; a Contribute work defended at 7+; a refresher in evolutionary ecology before the next staircase. Suggested first work: the team reanalysis with Tomás (Contribute mode, Major scope).

Note public? Priya: "Not yet. Ask me after the first work." (`note_public: false`)
