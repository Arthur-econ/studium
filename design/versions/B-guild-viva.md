# Version B: STUDIUM, The Guild & the Viva

*Design doc. One of three competing versions (A: skill-tree game, B: guild and viva, C: evidence ledger).*

## 1. Name & pitch

**Studium.** In the Middle Ages, a *studium generale* was a place where anyone could come to study under masters. The word was used before "universitas" took over.

> **A university with no courses, only questions, works, and defenses. Learn anything, any way, with any AI. You rise only by defending what you made, out loud, to an examiner who has read all of it.**

Four rules:
1. **Make, then defend.** There is no standing without a work, and no work counts without a viva.
2. **You hold what you can defend today.** Not what you once submitted, and not the hours you claim.
3. **The tutor is on your side; the examiner is on the truth's side.** They never share an AI context.
4. **Open examination.** Every line of the diploma comes with the evidence needed to re-mark it.

Lineage: the Oxford tutorial; the UK doctoral viva and its outcomes; the guild ladder of apprentice, journeyman and master (with the masterpiece judged by the guild); the research ladder of reproduce, extend, originate; and the SOLO taxonomy behind the rubric.

## 2. Core loop

| Session | Length | Who | What happens |
|---|---|---|---|
| **Work** | open | You + any AI | Build, read, write. You log hours, sources, key AI transcripts and moments of confusion in the *Commonplace Book*. |
| **Tutorial** | 30–45 min | Tutor | You present your work in progress in your own words, Oxford style. The tutor questions you, teaches, and sets a *provocation* for next week. It ends with a 3-question teach-back. |
| **Viva** | 15–180 min | Examiner, then a blind Second Marker | Oral defense of a submitted work. Produces marks, an outcome, and credited hours. |
| **Recall** | 10 min | Examiner | Unannounced re-defense of an old work, 30–90 days later. |
| **Convocation** | 20 min, monthly | Registrar | Map review (which questions opened, which to drop). Standings are recomputed and the diploma is re-rendered. |

**A session.** You type `/studium` and the Registrar answers: *"Active: W-0004 'Why did Lisbon rents double?' (11.5 h logged). Tutorial due. Recall due on W-0001 (parallax). Open questions: 6."* You pick one.

**A month** at 10–15 h/week: 4 tutorials, 1–3 defended works, about one recall, and one convocation. Work sessions are deliberately unstructured. Studium never tells you *how* to learn; it only examines *what* you learned.

## 3. The map

- **Faculties.** There are 12, fixed, running from Mathematics and the Physical Sciences through Economics & Finance to Languages & Literature and Law & Governance.
- **Fields.** About 90, seeded in `map-seed.yaml`: Microeconomics, Finance, Urban Economics, and so on.
- **Branches.** Open-ended. Each field is seeded with 4–8; Finance has Asset Pricing, Fixed Income, Derivatives, Market Microstructure and others. If a question fits no branch, the Registrar proposes a new one. It is tagged `origin: learner` and can be merged upstream when forks are shared.
- **Questions.** This is the living layer. All work starts as a question in the learner's own words. The Registrar places each question on 1–3 branches. Every viva ends with *"What question does this open?"*, and the answer becomes a child question. Over time your map becomes a tree of your own questions laid over the seeded map.

Rank is held per **field**. Branches show concentration, as in "Master of Finance (Market Microstructure)".

### Level 1: Matriculation (question first, 45 min)

1. **The Wondering.** The tutor asks, one at a time:
   - "What do you use every day but couldn't explain how it works?"
   - "What did you believe as a child that turned out wrong, and how did you find out?"
   - "What argument have you had where you felt right but couldn't prove it?"
   - "What news story annoyed you because nobody explained *why*?"
   - "With a free year, what would you be doing at 10am on a Tuesday?"

   If nothing comes, the tutor offers 12 *door questions*, one per faculty, such as "Why is the night sky dark if there are billions of stars?" or "Why does the same flight cost a different amount every hour?"
2. **Sharpening.** The tutor turns the answers into 6–10 *workable questions* (each answerable by a 5–20 h work). It shows that one question can cross fields: "Why do songs get stuck in my head?" touches Cognitive Science, Music Theory and Neuroscience.
3. **Three Doors.** The learner picks three questions from three *different* faculties for month one. Each gets a suggested first work in Reproduce mode.
4. **Matriculation statement.** The learner writes 100 words, without AI, on why they are here. It becomes the first entry of the diploma.

A door closed after one tutorial is recorded as `visited`. It costs nothing and stays on the map.

## 4. Levels

Each field has a continuous **standing** from 0.0 to 10.0, split into guild bands. You climb continuously inside a band. Crossing into the next band requires passing a **gate**: one specific kind of work, defended to a specific standard.

| Rank | Band | Anchor | Home mode | Gate to enter |
|---|---|---|---|---|
| **Auditor** | 0–1 | school-leaver ≈ 0.5 | teach-back | — |
| **Apprentice** | 1–3 | first-year ≈ 1.5–2 | Reproduce | First sustained work in the field |
| **Journeyman** | 3–5 | **Bachelor ≈ 4.0** | Extend | *Journeyman piece:* an Extend work with ≥20 accepted h, V ≥ 0.70 and Reach ≥ 3. Requires standing ≥ 2.2. |
| **Master** | 5–7 | **Master's ≈ 5.5** | Extend | *Masterwork:* an Originate work with ≥60 accepted h and V ≥ 0.75, which the second marker independently confirms. Requires standing ≥ 4.0, works in ≥2 branches, and ≥1 work in another field (the *Wanderjahre*). |
| **Doctor** | 7–9 | **PhD ≈ 7.5** | Originate | *Contribution:* first a prospectus viva, then Originate work totalling ≥300 accepted h at V ≥ 0.80. Two examiners plus a second marker; public deposit with a 30-day comment period. Requires standing ≥ 6.0. |
| **Fellow** | 9–10 | established researcher | — | External evidence only: citations, adoption, publication. **The AI can never award it.** |

**Modes** follow the research ladder:
- **Reproduce:** re-derive, replicate or re-implement a known result.
- **Extend:** change an assumption, dataset or domain and report what happens, or synthesize sources into a defended position.
- **Originate:** answer a question that, as far as you and the examiner can find, has not been answered in this form.

`ranks.md` lists, for each band, what a holder can do *without preparation*. Examiners mark against that list.

**Why it can't be grinded:**
- Standing is capped at 90% of a band (2.8, 4.8, 6.8, 8.8) until its gate is passed. Fifty reproductions leave you at 2.8, and the Registrar says so: *"You're capped. Your next step is a Journeyman piece, not another reproduction."*
- A gate requires one *excellent* work. The volume prerequisites only stop people from attempting a gate on talent alone.
- A work one mode below your band's home mode earns 25% credit. Two modes below earns nothing.
- Hours count only when defended, and only up to what the examiner finds plausible.
- One gate viva per field per 30 days. A work that fails a gate twice is retired for that gate.
- Recalls halve the credit of work whose understanding has faded.

## 5. Scoring

The AI judges; `scripts/registrar.py` does the arithmetic. The formulas are simple enough for an LLM to compute by hand when no script runtime is available.

**Viva score V** (0–1) is computed from five rubric dimensions, each marked 0–4 (see §6) *relative to the band being examined*. A 3 at Apprentice means "a strong first-year"; at Master it means "a strong master's student".

```
V = (0.30·Command + 0.20·Authorship + 0.20·Reach + 0.15·Rigor + 0.15·Inquiry) / 4
```

**Defended hours (DH)** are the only currency:

```
accepted_hours = min(hours_logged, examiner_plausibility_cap)
DH[field]      = accepted_hours × V × mode_factor × outcome_factor × split[field]
mode_factor    = 1.0 if mode ≥ band home mode | 0.25 one below | 0 two below   (reproduce < extend < originate)
outcome_factor = 1.0 if sustained (or corrections accepted), else 0
```

This is how time counts. An hour is rewarded only to the extent it turned into understanding you could defend. Forty hours at V 0.5 equal twenty hours at V 1.0. Padding the log does nothing because of the cap. Slow struggle is never punished, and never multiplied.

The examiner states a plausible range of hours for the artifact. If the logged hours fall *below* that range, the work is flagged and Authorship is probed harder.

**Field standing.** Each band has a pool of DH and a quota Q. For the learner's current band:

```
standing = floor + width × min(0.9, pool / Q)
```

| Band | floor | width | Q (DH) |
|---|---|---|---|
| Auditor | 0 | 1 | 20 (teach-backs only) |
| Apprentice | 1 | 2 | 200 |
| Journeyman | 3 | 2 | 500 |
| Master | 5 | 2 | 1200 |
| Doctor | 7 | 2 | 3000 |

Passing a gate moves you to the next band's floor, and new DH go into that band's pool. The constants are set so each anchor costs about 45% of the focused hours a traditional degree puts into that field. That works out to roughly 430 DH (about 650 logged hours) for a bachelor, 930 DH for a master's, and 2,500 DH for a PhD. The bet is that AI tutoring about doubles efficiency. **These are the constants most likely to need recalibration.**

**Uncertainty (±)** depends on *n*, the number of examined vivas in the field:

| n | 0 (placement only) | 1 | 2–3 | 4–6 | 7+ |
|---|---|---|---|---|---|
| ± | 1.0 | 0.8 | 0.6 | 0.4 | 0.3 |

Add 0.2 if any of the last three vivas needed a third marker. Subtract 0.1 for each retained recall, down to a floor of 0.2.

**Overall: three numbers, not one.**
- **Depth:** your highest standing.
- **Range:** the number of fields at Journeyman or above, and at Apprentice or above.
- **Acquisition:** the median logged hours to reach 2.0 in a field you entered from scratch (needs at least two such fields). This is the generalist's headline: *"picks up a field to first-year level in ~70 h."*
- **Standing Index** (for those who want a single number): `SI = S1 + S2/2 + S3/4`. A PhD-level specialist (7.8 alone) scores 7.8. A generalist with three fields at 4.5 scores 7.9.

**Also reported, not scored:**
- **Signature:** the DH-weighted mean of each rubric dimension. Its Inquiry value is the "how well do you use AI" number.
- **Calibration:** the mean of |self-predicted V − actual V|.

**Worked example.** W-0005 is an Extend work split {finance 0.7, statistics 0.3}, with 46 h logged and an examiner cap of 40 h.
- Final marks: Command 3, Authorship 3, Reach 2.5, Rigor 2.5, Inquiry 3.5.
- V = (0.9 + 0.6 + 0.5 + 0.375 + 0.525) / 4 = **0.725**.
- Finance (Master band, home mode Extend, so mode factor 1.0): 40 × 0.725 × 0.7 = **20.3 DH**. The pool goes from 539 to 559.3, so standing = 5 + 2 × 559.3/1200 = **5.93**.
- Statistics: 8.7 DH go to its Journeyman pool.

## 6. Assessment: the viva

### Roles

| Role | Sees | May | May not |
|---|---|---|---|
| **Tutor** | Everything | Teach, hint, set provocations, mark teach-backs (Auditor pool only, so never past 0.9) | Award work marks |
| **Examiner** | The *packet* only: statement, artifact, provenance, band descriptors | Ask questions, follow up at most twice per question, pick spans, set live tasks | Teach, hint, praise, reveal marks |
| **Second Marker** | The anonymized packet and transcript. No name, history, standing, or examiner marks. | Mark independently, write a 150-word report | Talk to the learner |
| **Third Marker** | Both reports and the transcript | Adjudicate | — |
| **Registrar** | The record | Compute, schedule, render | Judge quality |

**Fresh context is enforced:**
- **Claude Code:** the examiner and markers run as subagents with fresh context.
- **Claude apps:** the skill writes a packet file and tells you to open a new chat for the viva, and another for marking (`/studium mark V-0007`).

The examiner must not be warmed up by weeks of rapport. The second marker never feels the social pull of the conversation, which makes it the most important safeguard.

### Before the viva

You submit a **Statement** of at most 300 words: the question, what you did, what you claim, what you're least sure of, and your predicted V. AI may help, but you sign it. You also submit a **provenance log**: key AI transcripts, sources and hours.

The examiner privately drafts an **examination plan**: 3 claims to probe, 2 suspected weak points, 1 perturbation, 2 random spans and 1 quodlibet (cold) question.

### Question sequence (Project scope, ~30 min, ~15 questions)

1. **Opening.** "Without looking: what question were you answering, and what's your answer, in under a minute?" Then "What made you ask it?"
2. **Spine.** "Walk me through the step you're least sure about." Then "Why this method rather than [named alternative]?"
3. **Claims.** "Section 3 says rents rose mainly because of short-term lets. What's the strongest evidence, and what evidence would make you abandon it?"
4. **Authorship.** "Which parts did an AI draft first? Pick one: what did you change, and why?" Then "Tell me about a moment the AI was wrong and how you noticed." Then a random span: "Explain lines 40–55 of `model.py` as if I'd never seen it."
5. **Live perturbation (predict, then verify).** "Suppose short-term lets were banned overnight. Before computing anything: which direction does your estimate move, and roughly how far?" Then: "Now change it and check. Were you right? Why or why not?"
6. **Reach.** "Where else does this mechanism show up?" Then "Would your conclusion hold for Berlin? What would you check first?"
7. **Quodlibet.** A cold question at band level, adjacent to the work but not in it: "Why can a rent cap reduce rental supply in the long run but not the short run?"
8. **Limits.** "What's the strongest objection a hostile expert would raise?" Then "With another month, what would you do?"
9. **Close.** "Anything you wish I'd asked?" Then "What question does this open?" The answer goes on the map.

**Length by scope:**

| Scope | Work size | Viva | Questions |
|---|---|---|---|
| Study | under 10 h | 15 min | 8 |
| Project | 10–40 h | 30 min | 15 |
| Major | 40–150 h | 60 min | 25 |
| Thesis | over 150 h | 2 × 90 min | — |

**Rules:** one question at a time, no materials beyond the artifact, and the examiner never says "great answer".

### Rubric (each dimension 0–4, marked against the band being examined)

| | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| **Command** (can you explain it?) | Can't say what the work does | Restates *what*, not *why*; uses jargon they can't unpack | Main line right; stumbles on parts they didn't do themselves | Explains every step and why it's needed; can pitch it at two levels | Economical and insightful; separates essential from incidental |
| **Authorship** (are the decisions yours?) | Contradicts the provenance log | Knows what the AI did, not why; can't change things live | Owns the main decisions; some "the AI did that" | Justifies choices against rejected alternatives; predicts live changes correctly | Every element traces to their judgment; rebuilds a key part unaided |
| **Reach** (transfer) | Nothing on perturbation | Guesses | Handles near perturbations; makes one sensible link | Reasoned predictions on far perturbations; links 2+ ideas | States the principle, its scope and where it breaks |
| **Rigor** (evidence, candor) | Unsupported claims; denies errors | Key claim unverified; defends mistakes | Main claim supported; concedes limits when pushed | Claims proportioned to evidence; volunteers limits | Raises and answers the strongest objection unprompted |
| **Inquiry** (AI and research craft) | *Outsourcer*: AI made it and they can't account for it | *Passenger*: "do X for me", outputs unverified | *Driver*: clear specs, checks some outputs | *Interrogator*: uses AI to learn (asks why, asks for counter-arguments, tests it on known answers), verifies outputs, logs AI errors | *Research partner*: designs AI workflows (adversarial review, cross-model replication) with full command retained |

Heavy AI use is **not** penalized. A learner whose AI wrote 90% of the code, but who can explain, change and defend every line, scores high on Authorship. Authorship means owning the decisions, not doing the typing.

### Outcomes (from the UK viva)

| Outcome | Condition | Result |
|---|---|---|
| **Sustained** | V ≥ 0.60, Command ≥ 2, Authorship ≥ 2 | DH credited |
| **Sustained with corrections** | V 0.50–0.59 (with Command and Authorship ≥ 2), *or* V ≥ 0.60 with Rigor ≤ 1 | DH credited after a 5-question corrections check within 30 days |
| **Referred** | V < 0.50, *or* Command ≤ 1, *or* Authorship ≤ 1 | Re-sit after ≥7 days with fresh questions |
| **Not sustained** | Authorship 0 *and* answers contradict the provenance log | Shown on the diploma as withdrawn |

**Reconciliation between markers:**
- If examiner and second marker are within 1 point on every dimension, the final mark is the mean, rounded to 0.5.
- If they differ by 2 or more on any dimension, or reach different outcomes, a third marker reads everything. The final mark is the median of three.
- If the examiner is systematically higher than the second marker, the record flags *rapport drift*.
- Gate vivas need both markers to answer `gate_met: true`.

### Anti-gaming

1. **Random spans and predict-then-verify perturbations** (steps 4–5). Work the AI built collapses here, because predicting requires a model of the thing in your head.
2. **Provenance cross-check.** "I chose a log-linear model because…" fails when the transcript shows the AI chose it and you never asked why.
3. **Blind second marking** guards against drift, sycophancy under pushback and verbosity bias.
4. **Recalls.** Five cold questions 30–90 days later. If Command drops by 2 or more, the work's DH are halved (*faded*). Re-defending restores them.
5. **Self-prediction.** Chronic over-predictors are flagged.
6. **Honor rule.** No other AI during the viva, plus "say that again in half the words" when an answer is suspiciously polished. This is the weakest measure (§11).

## 7. Placement: the admission viva

`/studium admit`. The learner submits a **dossier**:
- **Claimed credentials.** These only pick the band where examination *starts*; they never count as standing.
- **Up to 3 existing works** (thesis, papers, repositories, reports). Share only what you are allowed to share.
- **A Statement of Standing,** e.g. *"Master in Finance, Journeyman in Statistics."*

**Each claimed field gets 45–60 min:**
1. **Work defense (20 min),** examined at the claimed band. Example: "Walk me through the decision in your thesis you'd make differently today."
2. **Quodlibet staircase (25 min).** Six cold questions: two from a band below the claim, two at it, two above. Strong answers to the pair above trigger two more a band higher. Examples for a claim of Master in Finance:
   - *Below:* "Why does a callable bond have negative convexity?"
   - *At:* "A dealer quotes tighter spreads on Mondays than Fridays. Give three microstructure explanations and how you'd tell them apart in data."
   - *Above:* "What's the identification problem in measuring price impact from trade-level data, and how do the main approaches get around it?"
3. **Currency (10 min).** "What changed in your field in the last two years? What's overrated?"

**Placement rule:**
- **Placed band:** the highest band where both of its quodlibet questions score ≥ 3 *and* the work defense at that band reaches V ≥ 0.65.
- **Standing:** that band's floor plus 0.4 (V 0.65–0.79) or plus 0.8 (V ≥ 0.80). The pool is initialized to match: `pool = Q × (standing − floor)/width`.
- **Status:** **provisional** (±1.0) until the first in-house sustained work at that band, which must come within 120 days.

**Limits:**
- Doctor placement requires the submitted work itself to be an original contribution (e.g. a PhD thesis) that survives a Thesis-scope viva.
- Fellow is never possible by placement.
- Adjacent fields get a 20-minute quodlibet-only check, capped at 3.8.

Stale credentials sort themselves out, because the viva tests what you command *today*.

## 8. The diploma: the Folio

The Folio is one markdown file (rendered to HTML or PDF), regenerated at each convocation. It contains:
- the **Testamur:** rank, standing ± and last-defended date for each field;
- the **through-line:** the Registrar's narrative of your question tree, starting with your matriculation statement;
- the **works:** each with its question, mode, hours, outcome, marks, examiner's note, one verbatim viva exchange and a provenance summary;
- recalls, Signature and Calibration.

Every work links to its artifact and full transcripts, so **anyone can re-mark it** with `/studium audit`. That includes a better examiner model in 2029, which is how the diploma *gains* credibility as AI improves.

```markdown
# Folio of Tomasz W.  ·  matriculated 4 Jan 2027  ·  last convocation 1 Dec 2027

## Testamur
| Field      | Rank                            | Standing   | Concentration                                  | Last defended |
|------------|---------------------------------|------------|------------------------------------------------|---------------|
| Finance    | **Master** · Doctoral candidate | 6.18 ± 0.3 | Market Microstructure (5) · Fixed Income (1)  | 18 Nov 2027   |
| Statistics | Journeyman                      | 3.72 ± 0.6 | Causal Inference (2)                           | 2 Oct 2027    |
| Philosophy | Apprentice                      | 1.31 ± 0.8 | Philosophy of Science (1)                      | 9 Nov 2027    |

Depth 6.18 · Range 2/3 · Acquisition — (needs two fields entered from scratch) · Standing Index 8.4
Signature: Command 3.2 · Authorship 3.1 · Reach 2.8 · Rigor 3.0 · Inquiry 3.5 (Interrogator)
Calibration ±0.06 over 11 vivas · Hours: 512 logged · 468 accepted · 341 defended

## Through-line
Admitted as provisional Master of Finance (5.8) on an MSc thesis on bond-ETF arbitrage;
confirmed in March. Referred once in June: could not justify a trade-size filter that drove
his result. Re-sat and sustained. The causal-inference detour taken to fix that weakness
became a field of its own. Doctoral candidate since 18 Nov 2027: "Do all-to-all platforms
narrow spreads for small corporate-bond trades, or relocate them?"

### W-0005 · What happens to dealer spreads when the RFQ goes all-to-all?
Extend · Finance 0.7 / Statistics 0.3 · 46 h logged, 40 accepted · V-0007, 52 min, at Master
**Sustained** · V 0.73 · C 3 · A 3 · R 2.5 · Ri 2.5 · I 3.5 · Recall 30 Oct: retained

> Examiner's note: Owns the design; defended his choice of control bonds against two
> alternatives. Weaker on whether the effect is a spread reduction or a composition shift,
> which he conceded and turned into his prospectus. Had a second model independently
> replicate his headline estimate and documented a 0.3 bp discrepancy.

> Examiner: Suppose adoption was driven by bonds already becoming more liquid. What
> happens to your estimate?  Tomasz: It's biased toward finding an effect, because adopters
> were on a better trend anyway. That's why I matched on pre-period trends, though with 14
> weeks of pre-period I can only rule out large differences…

Provenance: ~70% of code AI-drafted · modelling choices learner-initiated · 3 AI errors logged
---
Examined by AI (Claude Opus 5.5), Studium viva protocol 0.1, blind second marking.
Not an accredited degree. Re-mark any work with `/studium audit`.
```

## 9. Implementation as a Claude skill

The skill and the learner's record are kept separate. Anyone can fork the skill without touching their record, and a newer skill version can re-examine an old record.

```
studium/                         # the skill: fork it, change it
  SKILL.md                       # router: commands, four rules, role-switch rules
  roles/{tutor,examiner,marker,registrar}.md
  reference/
    ranks.md                     # bands, gates, "can do without preparation" per band
    rubric.md                    # 5×5 descriptors + band-calibrated example answers
    scoring.md                   # formulas, versioned constants, worked examples
    matriculation.md  admission.md  folio-template.md
  map/map-seed.yaml              # 12 faculties → ~90 fields → branches
  scripts/registrar.py  packet.py  folio.py      # stdlib-only Python

studium-record/                  # the learner's data (git repo recommended)
  record.yaml  matriculation.md
  works/W-0005/{statement.md, provenance.md, artifact/}
  vivas/V-0007/{plan.md, transcript.md, examiner.md, second.md, packet.md}
  tutorials/  commonplace/  folio/{folio.md, folio.html}
```

| Command | Role | Writes |
|---|---|---|
| `/studium` | Registrar | — (status, what's due) |
| `/studium matriculate` | Tutor | `matriculation.md`, 6–10 questions, 3 fields `visited` |
| `/studium admit` | Examiner | admission vivas, provisional fields with initialized pools |
| `/studium ask "…"` · `log 2.5h W-0005 "…"` | Registrar | question with placement · log entry plus commonplace note |
| `/studium tutorial` | Tutor | tutorial note, teach-back viva |
| `/studium submit W-id` | Registrar | statement, provenance, self-prediction, packet |
| `/studium viva W-id` | Examiner (fresh) | plan, transcript, examiner marks |
| `/studium mark V-id` | Second Marker (fresh) | second marks; final marks, V, outcome, DH; recall scheduled; opened questions |
| `/studium recall` · `prospectus` | Examiner | recall result and DH adjustment · Doctor candidacy |
| `/studium convocation` | Registrar | runs `registrar.py`, writes `indices`, re-renders the Folio, prompts a git commit |
| `/studium audit <folio>` | Examiner | audit report on someone else's Folio |

**Rule:** standings and indices are written only by `registrar.py`. Without a runtime, the LLM computes them from `scoring.md` and tags the result `computed_by: llm`.

```yaml
schema: studium.record/0.1
constants: studium.constants/0.1
learner: {id: L-7f3a2c, display_name: Tomasz W., matriculated: 2027-01-04, language: en}
fields:
  finance:
    path: [economics-finance, finance]
    rank: master                      # auditor|apprentice|journeyman|master|doctor|fellow
    standing: 6.18
    uncertainty: 0.3
    status: confirmed                 # visited|provisional|confirmed
    candidacy: {prospectus: V-0014, question: Q-0012, since: 2027-11-18}
    pools: {auditor: 0, apprentice: 0, journeyman: 0, master: 710.0, doctor: 0}
    gates: {master: {passed: 2027-01-09, via: V-0001, kind: admission}}
    branches: {market-microstructure: [W-0002, W-0003, W-0005, W-0006, W-0007], fixed-income: [W-0001]}
    hours_to_2: null                  # null if placed above 2.0
    last_defended: 2027-11-18
questions:
  - {id: Q-0012, text: "Do all-to-all platforms narrow spreads for small trades, or relocate them?",
     asked: 2027-09-14, origin: V-0007, parent: Q-0009,
     places: [finance/market-microstructure, statistics/causal-inference],
     status: active}                  # open|active|answered|dropped|visited
works:
  - id: W-0005
    title: "What happens to dealer spreads when the RFQ goes all-to-all?"
    question: Q-0009
    mode: extend                      # reproduce|extend|originate
    scope: major                      # study|project|major|thesis
    split: {finance: 0.7, statistics: 0.3}
    artifact: works/W-0005/artifact/
    hours_logged: 46
    plausibility: [25, 40]
    hours_accepted: 40
    self_predicted_V: 0.78
    viva: V-0007
    status: sustained                 # in_progress|submitted|sustained|corrections|referred|not_sustained|withdrawn
    dh: {finance: 20.3, statistics: 8.7}
    recall: {due: 2027-10-30, viva: V-0010, result: retained}   # pending|retained|faded
vivas:
  - id: V-0007
    kind: work                        # teachback|work|gate|admission|recall|prospectus|corrections
    work: W-0005
    band_examined: master
    date: 2027-09-14
    minutes: 52
    examiner_model: claude-opus-5-5
    marks:
      examiner: {command: 3, authorship: 3, reach: 2, rigor: 3, inquiry: 4}
      second:   {command: 3, authorship: 3, reach: 3, rigor: 2, inquiry: 3}
      third: null
      final:    {command: 3, authorship: 3, reach: 2.5, rigor: 2.5, inquiry: 3.5}
    V: 0.725
    outcome: sustained
    gate_met: null
    opens: [Q-0012]
log:
  - {date: 2027-09-02, work: W-0005, hours: 3.5, kind: build, note: "matched controls on pre-trend"}
indices:                              # written only by registrar.py
  {computed_by: registrar.py, depth: 6.18, range: {journeyman_plus: 2, apprentice_plus: 3},
   acquisition_hours_to_2: null, standing_index: 8.37, calibration_error: 0.06,
   signature: {command: 3.2, authorship: 3.1, reach: 2.8, rigor: 3.0, inquiry: 3.5},
   hours: {logged: 512, accepted: 468, dh: 341}}
```

## 10. Two example journeys

### (a) Ines, 18, Lisbon: three months of exploring (~12 h/week, 155 h logged)

**Week 1.** Her Wondering produces three questions about earworms, Lisbon rents and star distances. These become her Three Doors: Cognitive Science, Urban Economics and Astronomy.

**Weeks 2–4: one Reproduce work behind each door.**
- **Astronomy:** derive parallax and compute distances to 10 stars from Gaia data. 7 h, 15-min viva, V 0.70. Astronomy goes to **Apprentice 1.05**; her first rank is the big moment.
- **Cognitive Science:** run a published earworm questionnaire with 25 friends. V 0.62, sustained.
- **Economics:** a supply-demand model of Lisbon rents. **Referred.** Asked "Your elasticity is −0.3. Where does that come from and what does it mean?", she said "the AI calculated that part" (Authorship 1). After two tutorials on elasticity she re-sits with fresh questions: V 0.66, 11.9 DH. In her words, the referral "taught me more than the pass."

**Month 2.** At convocation she closes Astronomy, which stays on her map at 1.05. Economics becomes home: a 30-hour replication of a published link between short-term-let density and rents (V 0.72, 21.6 DH), and a synthesis of three competing explanations (V 0.68, 13.6 DH). She also completes one Cognitive Science project.

**Month 3.** An Extend work: "Did the 2019 short-term-let restrictions show up in rents?" (35 h, V 0.74, 25.9 DH). Her standing is below 2.2, so it is not a gate attempt; it counts as ordinary credit. Its viva opens "Who actually owns the short-term lets?", a question that lands in Law & Governance.

**End of month 3:**
- Economics **1.73 ± 0.6**: honest for about 100 focused hours, roughly "a strong intro course".
- Cognitive Science 1.18, Astronomy 1.05.
- Standing Index 2.6; Inquiry 2.4 (*Driver*, rising).
- The Registrar's next step for her: *"About three more Economics works to reach 2.2, then your Journeyman piece. The restrictions study is a strong candidate to extend into it."*

### (b) Tomasz, 34: MSc Finance (2016), fixed-income analyst, going deep (~11 h/week, 11 months)

**Week 1: admission.** He submits his MSc thesis and a sanitized liquidity report, claiming Master in Finance and Journeyman in Statistics.
- **Finance:** thesis defense V 0.82 at Master band; both Master-band quodlibet questions scored ≥3; Doctor-band answers 3 and 2, so not placed at Doctor. Result: **Master 5.8, provisional ±1.0**.
- **Statistics:** quodlibet-only check, placed at 3.4.

**Months 1–3.** An Extend work in Fixed Income confirms his placement. He then replicates a dealer-inventory spread study on public TRACE data. The Registrar warns him beforehand: *"Reproductions count at 25% at Master. Consider making this the first half of an Extend work."* He does it anyway because he needs the foundation: 40 h at V 0.78 earns only 7.8 DH, and the Folio shows exactly that.

**Months 4–6: referred as an expert.** His extension to the period after platforms went all-to-all hinges on a filter excluding trades under $100k. Asked "Why is that filter there, and what happens without it?", he admits the AI applied a standard cleaning recipe that he never questioned. Authorship 1, **Referred**. He re-runs the analysis without the filter, explains the change, and is sustained at V 0.74.

**Months 6–11.** Three parallel tracks:
- **Statistics.** To fix his identification weakness, he does two Extend works, including re-estimating a classic minimum-wage difference-in-differences study with staggered-adoption estimators. Statistics reaches **3.72**.
- **Microstructure.** W-0005 (§8) plus two Major works, about 200 accepted hours together.
- **Philosophy.** A curiosity door, "What makes an empirical finance result 'established'?", gives **Philosophy of Science 1.31**.

Finance reaches 6.18, so in month 11 he files a prospectus. Two examiners sustain it, and he becomes a **Doctoral candidate**.

**Ahead:** 12–18 months on a Contribution of 300 or more accepted hours, then a public preprint and repository, a 30-day comment period, and a full viva, ending at about 7.0–7.5. Fellow comes only if others build on his work. His Folio shows unmistakable depth: five of his six Finance works are in one branch.

## 11. Strengths, weaknesses, open questions

**Strengths**
- **Credibility first.** The oral defense is the hardest format to fake. Perturbations and random spans expose outsourced work even in experts (see Tomasz's referral).
- **Legible to outsiders.** Bands map onto known degrees, so both examiners and readers of the Folio can calibrate against something familiar.
- **Trains the scarce skill.** Producing is cheap now. Judgment, verification and ownership are scarce, and Authorship, Rigor and Inquiry measure exactly those.
- **Re-examinable.** Because the evidence is kept, the diploma grows *stronger* as AI examiners improve.
- **Fair to both shapes of learner.** Depth highlights the specialist; Range and Acquisition highlight the generalist.

**Weaknesses (where this version fails)**
1. **Text vivas are the weak link.** A determined cheater can paste each question into another AI. Chained follow-ups and artifact-specific perturbations raise the cost but don't close the hole. The real fix is timed voice vivas; until then the credibility claim is partly aspirational.
2. **LLM examiners have known biases:** toward long answers, toward leniency, and toward giving in under pushback ("are you sure? I think I was right"). Band-relative marking also assumes a stable model of "bachelor level in X". That is plausible in mainstream fields, shaky in niches, and varies by culture. Blind second marking helps, but the real work is *calibration transcripts* (answers with agreed marks, per band and faculty), and none exist yet.
3. **AI can't reliably judge novelty,** which the Masterwork and Contribution gates depend on. Public deposit and an external-only Fellow rank are honest patches. An AI-awarded "Doctor" will still be doubted, and rightly.
4. **It's heavy.** Frequent examination is stressful. Orals disadvantage some brilliant people, such as the anxious and non-native speakers (vivas can be held in any language). For 18-year-olds it is less fun than a game, so expect churn.
5. **Self-hosted means self-certified.** Anyone can edit `record.yaml`. Attached transcripts, audit and git history only help if someone bothers to look. Real trust needs a hosted examination service that signs results.
6. **Hands-on fields.** In lab work, surgery or performance, the viva examines understanding *about* the practice, not the practice itself.
7. **Small items.** Hours are self-reported, and the plausibility cap is a judgment call. Discounting reproductions at higher bands may discourage experts from relearning foundations. Three-marker vivas cost a lot of tokens.

**Open questions**
- **Calibration.** Are the quotas (200/500/1200/3000) and the 45% principle right? A pilot with degree holders could test it: do they place where their credentials say?
- **Decay.** Should standing decay over time, or are "last defended" dates and recalls enough?
- **Human examiners.** Confirmed Masters could act as human second markers for Journeymen, and Doctors could examine Masters. When should that start, and how would human and AI marks be reconciled?
- **Examiner model.** Should the examiner come from a different model family than the tutor, to avoid self-preference?
- **Map merging.** How can learner-created branches merge across forks without fragmenting the map?
- **The single number.** Should the Standing Index exist at all, or does it invite the grade-chasing this version exists to resist?
