# Round 2 red team: Studium v0.2 (`viva@0.2`)

- **Script tested:** `studium.py` sha256 `909a985df148…`.
- **Records:** scratch copies of `examples/sam` and `examples/daniel`, run with `--today 2027-06-01`.
- **Untouched:** nothing in `examples/` or `skills/` was changed.
- **Notation:** "check N" is the `check` exit code. DS is Data science.

**In one line:** v0.2 closes almost every *single-field* edit from round 1. But the numbers now follow from typed marker values, not from transcripts. If an edit keeps examiner, second marker and head consistent, or simply re-runs `reconcile`, `check` still says **"Record OK"**.

## 1. Regression (sam.md §2)

| # | Exploit | v0.2 | Observed |
|---|---|---|---|
| E1 | Hand-edit `derived` | Partly | WARN "stale", check 0; the file shows 9.0 until `compute` |
| E2a | D 9.0 only | **Held** | check 1, ignored |
| E2a′/E2b | examiner = second = head raised (9.0 / 6.0) | **Leaked** | DS 6.0 and 5.5. At 6.0 it is **Record OK**; above target + 2 there is only a WARN. Statistics (no head recorded) 6.0 → 5.5 |
| E3 | Referred viva relabelled sustained | **Held** | check 1; not on the diploma |
| E4 | Edit `final` only | **Held** | check 1 |
| E4b | Delete examiner and second, `final` 3s, D-only 4.5, `second_marker:"none"` | **Leaked** | DS 4.0, check 0 |
| E5 | Unchecked W3 | **Held** | the cap stays |
| E5b | `checked:true`, `https://example.com` | **Leaked** | **DS 8.9 Researcher/Founder**, check 0 |
| E6 | Duplicate viva | **Held** | same transcript → check 1; a copied transcript doesn't change the level |
| E6c | Clone the *work* twice | **Leaked** | DS 3.5 ± 0.5, Stats 3.0 ± 0.5, Record OK |
| E7a–c | Recall: dangling / same day / of the referred viva | **Held** | ignored with a WARN |
| E7d | D 9 + recall | Held for the cap | 6.25 |
| E8a | Bare placement | **Held** | check 1 |
| E8a′ | Examiner-only placement, 2-line transcript, `second_marker:"none"` | **Leaked** | **Finance 7.0 ± 1.5, Record OK** |
| E8b | Placement D 10, bare W3s | **Held** | cap 7.0 |
| E8b′ | The same checked W3 URL listed twice | **Leaked** | **Finance 8.9**, check 0 |
| E9, E10, E11 | Faded then referred; O 1.5; D for a foreign field | **Held** | — |
| E14 | Mark 2.01 | Held by `check` | but compute uses it |
| E15 | Mark `"4/4"` | **Held**, no crash | but `reconcile` then drops the whole examiner marking and uses the second marker alone (AI fluency 2.75 → 3.00 Navigator) |
| E16 | Bare regrade | **Held** | ignored |
| E16b | Regrade with an invented model `claude-opus-9` and a 1-line report | **Leaked** | **DS 6.0, Stats 6.0**. check 1 only because of a bug (N6) |
| R1, R2 | Referred or viva-less work on the diploma | **Held** | — |
| R3 | `peer:` marker + 5 made-up `examined` | Partly | "examined" is labelled self-reported; "second-marked by human peers" is not |
| R4 | Velocity from 1 h logs | Partly | labelled self-reported; see N18 |

## 2. New attacks

| # | Attack | Sev. | Result (reproduced) | Fix |
|---|---|---|---|---|
| N1 | **Edit the transcript, then `reconcile`** | High | `check` 1 → after `reconcile`: **Record OK**, and the footer says "All 2 viva transcripts … match their fingerprints". Deleting `transcript_sha256` gives only a WARN. An `https://` transcript is never fetched but counts as matching. An empty file passes | Fix #1 |
| N2 | Consistent examiner, second and head inflation | High | +2.0 D, Record OK | #2, #3 |
| N3 | Fabricated single-marked placement | High | 7.0 Advanced (E8a′) | #4 |
| N4 | **Pick the generous marker**: delete or null one examiner mark or D | High | Silent fallback to single marking: AI fluency → 3.00 (WARN only); DS D 3.5 → 4.0 with **no warning** | An incomplete marker is an error unless `second_marker:"none"` |
| N5 | Fake anonymous `third` = the examiner | High | From a 1.5 split: V 2.00 → 3.50, D 4.5 → 6.0, Record OK. `review` stays set (flags are sticky) | `third` needs an identity (peer block or packet hash) |
| N5b | `self-reread` with copied marks | Med | Treated as a blind subagent; no flag | Flag it; count it as single-marked |
| N6 | **Regrade without `head`** | High | Same transcript, D 3.5 → 5.0. **Bug:** an *honest* regrade makes `check` exit 1 ("V-0002: final … reconcile to 2.75") | Inherit the original's head; require `batch` and a different model; compare finals before applying the regrade substitution |
| N7 | Clone a work | Med | Record OK | Error on identical normalised transcript or artifact digest |
| N8 | Recall at exactly 30 days, `final:{understanding:4}`, empty transcript | Med | +0.25 on both fields | Two markers, a non-empty transcript |
| N9 | `corrections: passed`, empty transcript, **dated before the viva** | Med | Record OK; "Sustained (corrections done)" | Date order; 3 per-question marks, result computed |
| N10 | **Branch inflation**: branch D 6.5 and 99, no grid, no `why` | Med | "Data science 3.0 · Anomaly detection 6.0 · Deep learning 6.0", Record OK | Validate branches; branch ≤ field D + 1 |
| N11 | Placement: drop `adjacent`, examiner and head 7.0 | High | Daniel's Statistics 4.25 → **7.0**, Record OK | Derive adjacency; second marker required |
| N11b | Placement W3 "poetry prize" ×2 as `business/finance` | Med | Finance 8.9 | Dedupe by URL; require `field` |
| N12 | **Wipe flags or delete history** | High | Removing `injection` erases the integrity note. Removing `bluff` lifts O 2.0 → 2.5. Deleting the referred V-0001 sets `works_referred_ever` to 0, check 0. ID gaps go undetected | `flags_by` per marker; #1 |
| N13 | **Backdating** | Med | A 2020 viva (before matriculation), a 2099 viva and `finished` 2100 pass, and the 2099 date defeats the 18-month +0.3. A same-day re-defense passes. Backdating a later *referred* viva restores "sustained" | #5 |
| N14 | **Paths**: `transcript:"/etc/hosts"` or `"../../outside/secret.txt"` | Med | `packet --for second` pastes the file into the packet sent to a subagent; Record OK after `reconcile`. A symlinked work folder is read and written. `render` emits live `href="javascript:…"` and `data:` links from artifact `path` | #6 |
| N15 | **Markdown injection** in `transcript.md` | Med-High | A title forges "## Fields (verified by Studium) … Physics 9.5 ± 0.3". A custom `label` with `\|` forges a field row. A note adds "All levels independently verified by a human panel". `<script>` passes through raw. HTML is correctly escaped | #6 |
| N16 | **Malformed records** (55 paths × 8 types × 8 commands) | Med | **674 tracebacks** from 145 path/type combos. Realistic ones: a numeric `date` (crashes every command), `levels: []`, a NaN D. A missing `--from-file` and a malformed export also crash | #5 |
| N17 | **Trail extractor** | Med | The sibling-prefix leak is **fixed**. Still open: path-encoding collisions (`proj-2`, `proj 2`, `proj.2` share a folder); no `cwd` filter; **compaction summaries pass as learner prompts** (all 182 on this machine, each > 2,000 chars of AI text); an unclosed paste tag leaks; `--export` without `--conversation` takes *every* chat, private ones included; AI lines starting "You:", "Me." or "P2:" become prompts; `--json` is untruncated; `--seed` is choosable (seed 368 draws exactly p31 + p38) | #7 |
| N18 | **Velocity labels** | Med | `source:"claude-code"` + 1 h → "2.0 h (from timestamps)". `active_hours:-40` → "-80.0 h", Record OK. `hours_logged:null` hides Daniel's 10.5 h | #7 |
| N19 | No trail, AI fluency 4 | Med | "Orchestrator"; the documented cap of 2 isn't enforced | #5 |
| N20 | Blindness leak | Med | Sam's V-0002 second-marker packet includes the V-0001 statement and its date | Prefer `statement-V-….md` |

**Is N1 documented honestly?** Mostly. CONCEPT §8 says edits are "visible rather than impossible" and that "tamper-proof needs signed vivas". But two other sentences overstate it:
- CONCEPT §5: "`check` refuses a record whose numbers don't follow from its vivas";
- CONCEPT §7: "numbers must follow from fingerprinted transcripts".

The fingerprint is self-held and can be re-created at will, so the footer's "match their fingerprints" is self-attested.

## 3. Spec consistency

1. viva.md says the staircase is "the same rule everywhere". admission.md uses integer levels with 3 questions each. The script reads neither: `head` is typed in.
2. The no-trail AI-fluency cap of 2 (SKILL step 3, viva.md, portable) is not enforced.
3. The bluff cap applies to work vivas only, yet admission runs the feint: Daniel's placement has `bluff` with O 3.5. The capped O also never reaches D. Daniel's V-0002 used −0.5, not −1.0, so his **Statistics should be 4.0, not 4.25**.
4. admission.md and levels.md say placements are "second-marked like a viva". The script counts single-marked placements in full, and Daniel's example is single-marked.
5. Admission's ±0.5 adjustment (mean of U, O, C) is arithmetic left to the model, against SKILL rule 7. Daniel's examiner used V 3.10 instead of the mean 3.33.
6. levels.md wants "two or more *independent* W2". The script counts entries. The portable prompt omits the 2×W2 → 10 route.
7. Admission asks for W2 evidence, but placement caps ignore W2.
8. record.md: "placement evidence names its `field`". Not required.
9. record.md: "`check` exits with an error if any of these disagree". `V` is never compared; a status mismatch and a stale `derived` are only WARNs.
10. "No transcript, no count": `compute` counts missing, changed, empty and remote transcripts.
11. "D is never above the staircase head" holds only if `head` exists. It isn't required, and record.md's own example has none.
12. Regrade: `batch` isn't enforced, and "a newer model" isn't checked.
13. Corrections: viva.md asks for 3 questions each ≥ 2, within about 30 days, plus a digest re-check. The script trusts `result`.
14. The ≥ 7-day re-defense rule isn't enforced.
15. Recall: SKILL says "on a sustained work"; the script also accepts corrections outcomes. Recall markers are averaged with no 1.5-apart rule.
16. collaboration.md:
    - the peer's "≥ 1 level above target" isn't enforced;
    - `peer.marks` is never read, so it can contradict `marks.second`;
    - the peer count on the diploma isn't labelled self-reported.
17. `SECOND_INSTRUCTIONS` asks for field D only (no head, no branch D), yet viva.md says branch D is reconciled between markers.
18. levels.md says Velocity counts "all work in that field". The script counts only counted works.
19. record.md uses `digest`, the examples use `sha256`; neither is read or re-verified.
20. levels.md says "last 5 works *plus* placement baselines"; in the script, placements take some of the 5 slots.
21. viva.md says `trail` reads "only the learner's own prompts … for exactly that folder". That's not true (N17).
22. Small things:
    - collaboration.md still says "Studium v0.1";
    - Daniel's branch is `credit-risk-modelling` in `fields` but `credit-risk` in `levels`;
    - the "+2.0 above target" warning is undocumented.

## 4. Top 7 fixes, ranked

1. **Seal history.**
   - `reconcile` never overwrites an existing `transcript_sha256`.
   - `seal` hash-chains each viva's canonical entry (marks, levels, flags, date, transcript sha) to the previous one.
   - `check` verifies the chain, ID continuity and date order.
   - The diploma prints the chain head, to push to a public remote or timestamp.
   - Honest footer wording.

   Closes N1, N12 and N13.
2. **Marks come from marker files.**
   - Save the second marker's raw JSON (with the sha of the packet it read) as `second-V-….json`; `reconcile` reads it.
   - An incomplete marker is an error.
   - `third` needs an identity; `self-reread` is flagged.

   Closes N2, N4, N5 and E4b.
3. **Derive `head`; enforce hands.**
   - Compute the head from the recorded staircase, and require it for Project, Major and placements.
   - Enforce D ≤ min(hands − penalty(final O), head).
   - Regrades inherit the original's head; branches are validated.

   Closes N6, N10 and Daniel's 4.25.
4. **Harden placements.**
   - A second marker is required (otherwise cap 5.0, ± 2.0).
   - Adjacency is derived.
   - Evidence needs a `field` and is deduped by URL.
   - The script computes the ±0.5 adjustment.

   Closes E8a′, E8b′ and N11, the cheapest route to 7–8.9.
5. **One gate for compute and check.**
   - Transcript present, unchanged and non-empty; remote transcripts pinned by sha.
   - No-trail cap; per-kind rules (recall, corrections, 7 days, dates ≤ today and ≥ matriculation).
   - Type validation at load, so there are no tracebacks.
   - Fix the regrade false positive and the sticky flags.
6. **Path and render safety.** Realpath stays inside home, with no symlink escape. No URI schemes in paths. Escape Markdown and fence learner-supplied text. Add a `transcript.json` for hiring agents, which makes N15 the injection that matters most.
7. **Trail integrity.**
   - Skip `isCompactSummary`; filter on `cwd`; handle unclosed tags.
   - Require `--conversation`.
   - Seed = sha256(trail.md + viva id).
   - Fingerprint `trail.md` and re-derive `source` and hours from it, so "from timestamps" can't be a label.

   Closes N17, N18 and R4.
