# Marking · V-0001 · school placement · Chemistry · lea

Private. Locked before the second marker ran. The transcript is `V-0001-placement.md`.

## Plan

- School placement (admission.md, *School placement*): staircase from level 2, three questions per level, no work defense, cap 3.0.
- Level 2 questions from the descriptor "use the core vocabulary correctly; follow and redo a guided example": bonding (q1), solubility and polarity (q2), pH as a log scale (q3).
- Level 3 questions from "reproduce a known result and explain each step": balancing a combustion (q4), what a catalyst does and doesn't change (q5), dilution and pH of a strong acid (q6).
- Branches: inorganic, physical, acid–base, organic (ethanol). No specialty branch for a school subject.

## Examiner's marks (Understanding per answer, 0–4)

| Rung | q | Mark | Evidence |
|---|---|---|---|
| 2 | q1 | 3.5 | Transfer vs sharing of electrons, correct examples (NaCl, H₂O) |
| 2 | q2 | 3.5 | Polarity explains why the ions are pulled apart and surrounded; oil non-polar |
| 2 | q3 | 3.5 | Log scale, a thousand times, ties it to H⁺ concentration |
| 3 | q4 | 3.0 | Correct balanced equation, built step by step by counting atoms; slow, said so |
| 3 | q5 | 2.0 | Activation energy right; didn't know that a catalyst leaves the equilibrium/ΔH unchanged; passed honestly on that part |
| 3 | q6 | 3.5 | 0.1 M, full dissociation, pH 1, and a sanity check against concentrated acid |

- Level 2: mean 3.5, nothing below 2 → **held**.
- Level 3: mean 2.83 → **not held** (needs ≥ 3).
- **Result: 2.0** (head 2.0). No work-defense adjustment (school placement). The script applies the 3.0 cap.
- D `physical/chemistry` (examiner): **2.0**. Why: held school-level chemistry vocabulary and reasoning cleanly; level 3 nearly held, missed on what a catalyst doesn't change.

## Five-dimension marks

None. A school placement has no work defense (admission.md), so there's nothing to mark for Ownership, Craft, Transfer or AI fluency. See the note at the end about what the script does with that.

## Debrief (said to Lea)

"Chemistry: placed at 2.0, about strong-secondary-school level, still uncertain (± 1.5) until a work agrees with it. Level 2 held cleanly; level 3 was close: the balanced ethanol equation and the dilution were right, and the gap was what a catalyst doesn't change. You can redo this any time."

## Second marker (fresh subagent, blind; given the verbatim transcript pasted, because `packet` needs a work id)

Reply, verbatim JSON:

```json
{"marks": {"understanding": 3, "ownership": 3, "transfer": 2.5, "craft": null, "ai_fluency": null},
 "answers": {"q1": 3, "q2": 3.5, "q3": 3, "q4": 3, "q5": 2, "q6": 3},
 "held": {"2": true, "3": false},
 "levels": {"physical/chemistry": {"D": 2, "why": "Head is rung 2: it was held with a mean of 3.17, while rung 3 averaged 2.67 because q5 scored 2; there is no work, so hands doesn't apply."}},
 "flags": [],
 "comment": "Level 2 held comfortably. Level 3 missed only because q5's 'what doesn't it change' half was passed, though both tentative guesses (final yield/equilibrium, energy released) were correct. q4 and q6 are sound level-3 answers with each step explained. q5 includes q5a. Minor slip: concentrated HCl is below pH 0, and 1 M is pH 0. Craft and AI fluency left null because there is no work. A redo could plausibly hold level 3."}
```

The second marker caught a slip I'd missed in q6 (1 M HCl is pH 0; concentrated acid is below 0), which is why it gave 3 where I gave 3.5. That doesn't change the rung results.
