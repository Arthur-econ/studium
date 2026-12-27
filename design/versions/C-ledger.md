# Version C: THE LEDGER

*AI University design doc, version C, v0.1 (2026-12-27)*

## 1. Name and pitch

**The Ledger.** *Nothing is graded. Everything is recorded. Your degree is a query over your evidence, and the query is re-run whenever a better judge appears.*

1. **Only evidence is primary.** The ledger stores works, logs, AI transcripts, defenses, credentials and attestations. Entries are append-only, hashed, and kept as plain files in git.
2. **Everything else is a view.** The map, levels, scores, velocity and diploma are computed by a published policy. Delete `views/` and it rebuilds in a minute.
3. **The model judges, code does the arithmetic.** The LLM only scores five dimensions per defense, and each score carries a citation. A stdlib Python script does every sum, so the same ledger always produces the same diploma.
4. **Every number has a receipt.** Any level traces back to its assessments, the quotes they cite, and the rubric version used.

Corollary: a 2029 model can regrade your 2026 defenses. Scores get *more* accurate over time, and any cheating has to survive every future model.

## 2. Core loop

The Ledger is **not a tutor**. Learn however you like; the Ledger only records and judges. Ceremony budget: **at most 5% of learning time.**

**Each session (about 1 min).** Say "log it". The skill asks three questions: *What did you work on? Roughly how long? Where did you get stuck?* It also attaches new git commits and, in Claude Code, the session transcript. Logs are optional; skipping them only costs velocity data.

**Each milestone (about 20 min).** Say "I finished something" and the skill runs five steps:

1. **Submit** (30 s). The skill hashes the work and proposes field tags.
2. **Predict** (10 s). You guess your level.
3. **Defend** (12–18 min, §6).
4. **Judge.** Two independent runs, each in a fresh context.
5. **Receipt.** You see your new levels ± σ and the constraint that bound you ("your explanation beat the part of the work you owned"), plus one next-rung suggestion.

**Each month.** Nothing for you to do. The skill writes a **monthly statement** (it is a ledger, after all) covering hours, level changes with reasons, velocity, the frontier and any flags.

## 3. The map

**Derived, not designed.** A node exists only once evidence is tagged to it. Edges come from two sources:

- **Taxonomy:** each node links to its parent field.
- **Bridges:** a work tagged to two fields links them ("Biology ↔ Software: 3 works").

**Naming backbone: ISCED-F 2013**, UNESCO's field taxonomy. It has 11 broad, 29 narrow and about 80 detailed fields (`0412` Finance, banking and insurance; `0533` Physics). It is dull, international and stable, which is exactly what shared IDs need. **Detailed fields are the unit of scoring.**

Below each field sits one flat layer of **topics** (`0412/rough-volatility`), plus a `core` topic for the field's fundamentals. Topics live in a shared `topics.json`, each with:

- a definition and aliases
- optional discipline codes (JEL `G13`, MSC2020 `91G20`, ACM CCS)

The tagger must reuse an existing topic if one fits. Otherwise it proposes a new topic as an append-only `taxonomy` entry, which can be upstreamed by pull request. IDs are never renamed; duplicates get `alias` entries.

**Seeding a level-1 newcomer.** The map starts empty on purpose.

- **Onboarding (5 min).** Three questions:
  - "When did you last lose track of time, and doing what?"
  - "Which school subject did you dislike but suspect you'd like if taught differently?"
  - "Name one thing you use daily that you'd like to understand."
- **Sweep of five.** Five tasters are drawn from `starters.json` (22 in total). They span at least four broad fields, and at least one goes *against* your stated taste. Each taster takes 2–4 h and ends with a 3-question mini-defense. Example (Physics): "Simulate a thrown ball with and without drag in about 50 lines; find the speed where drag changes the range by 10%."
- **Linger index.** Voluntary hours beyond a taster's suggested time count as evidence of preference, not skill.
- **Frontier.** The skill suggests nodes next to where you lingered and concepts you keep asking about in transcripts. It also keeps one **serendipity slot** for an untouched broad field.

```
04 Business, administration and law
└─ 0412 Finance, banking & insurance ....... 6.3 ±0.35  C4  last 2027-06
   ├─ rough-volatility [jel:G13] ........... 6.6 ±0.35  C4
   ├─ credit-risk-modelling [jel:G21] ...... 6.5 ±0.35  C4  prior
   └─ derivatives-pricing [jel:G13] ........ 4.8 ±0.60  C3
05 Natural sciences, mathematics and statistics
└─ 0542 Statistics ......................... 5.1 ±0.40  C3
bridges:  0412 ↔ 0542 (3 works)
frontier: 0541/stochastic-calculus (asked about in 11 transcripts, no evidence)
```

## 4. Levels

Each node has a level from 0 to 10, to one decimal. Degrees are anchors, not gates. **H_ref** is the cumulative study time a typical traditional student needs to reach a level. It is used only for Scope and velocity, never to award a level.

| L | Anchor | Can… | H_ref (h) |
|---|---|---|---|
| 1 | Curious newcomer | name the field's central questions | 10 |
| 2 | High school / amateur | do textbook exercises with help | 80 |
| 3 | First-year university | solve standard problems independently | 400 |
| 4 | Bachelor's | carry a substantial project end-to-end | 2,500 |
| 5 | Junior professional | handle routine real problems; spot bad methods | 4,000 |
| 6 | Master's | command the field's methods; read current literature | 5,500 |
| 7 | Senior / late PhD | contribute an original angle in a narrow area | 7,500 |
| 8 | PhD | contribute work experts recognise as new | 10,000 |
| 9 / 10 | Expert / field-shaping | shape a subfield / the field | 20,000 / 40,000 |

H_ref is interpolated linearly between rows: H_ref(5.9) = 4,000 + 0.9 × 1,500 = 5,350.

**From evidence to level.** Each assessment emits observations (node, μ, σ, class). The node's level follows in five steps:

1. **Cap.** Cap each μ at its class ceiling: μ′ = min(μ, ceiling).
2. **Top.** `top` is the observation with the highest μ′ − σ.
3. **Corroboration.** c is the number of other observations with μ′ ≥ top.μ′ − 0.75, at most 3. The node's level is μ = top.μ′ with σ = max(0.3, top.σ/√(1+c)).
4. **Gate.** μ > 5.0 requires c ≥ 1. Otherwise the node shows **5.0 provisional**.
5. **Roll-up.** L(field) = max(L(core), best_topic − 0.5 + 0.2·k), where k is the number of other topics within 1.0 of the best (at most 3).

| Class | Evidence | Ceiling | Base σ |
|---|---|---|---|
| C0 | self-claim | 2.0 | 1.5 |
| C1 | artifact or credential, no defense | 3.0 (credential: anchor − 0.5) | 1.2 |
| C2 | artifact + mini-defense | 4.0 | 0.9 |
| C3 | artifact + full AI defense | 6.0 | 0.6 |
| C4 | voice or live defense, or a human-expert attestation | 7.5 | 0.5 |
| C5 | peer review, a merged contribution to a major project, a competition result, or real users | 10 | 0.4 |

**Why this resists gaming:**

- **Hours buy nothing.**
- **Levels are ceilings, not averages.** Weak evidence never lowers a level, so there's no reason to hide failures or avoid exploring.
- **Lucky defenses stay provisional** until corroborated.
- **Self-run AI interviews cap at master's level (6.0).** A future policy can raise that cap, and a regrade applies it retroactively.

## 5. Scoring

**No blending: each number measures one thing.** The judge scores five dimensions per assessment, each with a citation:

| Dim | Question | Scale |
|---|---|---|
| **D** | What level would someone need to produce this work independently? | 0–10 |
| **U** | What level of understanding did the defense show? | 0–10 |
| **O** | What share of the key decisions were the learner's (and can they defend them)? | 0–1 |
| **A** | How skilled was the AI use? | 0–4 |
| **E** | Are the claimed hours plausible? | consistent / unclear / inconsistent |

**Observation: μ = min(D − 2·(1 − O), U).** You are as good as the weaker of your hands and your head. If Claude made the key decisions (O = 0.5), a D = 6 project counts as 5.

The observation's σ is the base σ plus the judge's own uncertainty (0–0.5). Two judge runs are made:

- If they differ by more than 1.0, a third run is made and the median taken.
- If the runs still split, the lowest is taken and σ gets +0.3.

**How the founder's inputs are weighed:**

| Input | Effect on level | Shown as |
|---|---|---|
| Explanation (U), work built (D) | hard gates (min rule) | level |
| AI dependence (1 − O) | up to −2 levels | level |
| Quality of AI use (A) | **none** | AI-craft trait |
| Time / effort | **none** | hours, velocity, plausibility flag |

**Per field**, the views show level ± σ, evidence class, hours, works, defenses and the date of the last evidence. **Overall** there are four numbers, never one:

- **Scope** = Σ over detailed fields of H_ref(L_f) / 1,500, in **equivalent years (EY)** of full-time traditional study, shown with a range from μ ± σ. Reference profiles: a bachelor's ≈ 2.5 EY, a master's ≈ 6, a PhD ≈ 11.
- **Depth** is the highest field level.
- **Breadth** is the number of fields at 3 or above.
- **Shape**:
  - **I**: one field ≥ 5 and no other ≥ 3
  - **T**: one field ≥ 5 and two or more others ≥ 3
  - **π**: two fields ≥ 5
  - **comb**: three or more fields ≥ 4
  - **explorer**: four or more fields ≥ 2 and none ≥ 4
  - **seedling**: everything else

**Learning velocity** is a first-class metric. It measures how many traditional-study hours your progress represents per hour you actually spent:

> **C(node) = s · [H_ref(L_latest) − H_ref(L_first)] / hours logged on the node between the first and latest defended observations**

- **Scale.** s = 1 for fields and s = 0.2 for topics, on the assumption that a niche is about 20% of a field.
- **Eligibility.** A node needs at least 2 defended observations (C2 or higher), at least 8 h apart, with a gain of at least 0.5. Hours flagged E = inconsistent are dropped.
- **Baseline.** The baseline is the *first defended observation*, so there's no pre-test to sandbag. Tasters double as free baselines.
- **Entry velocity** is the median C over fields first observed below 3.0. It answers *how fast do you pick up new fields?* (the jack-of-all-trades signal) and is split into near and far fields.
- **Deep velocity** is the median C over topics first observed at 4.0 or higher. It answers *how fast do you go down a niche?*
- **T3** is the median hours to reach level 3 with σ ≤ 0.6, e.g. "reaches first-year-university competence in a new field in about 50 h". **T2** is the same for level 2.
- **Uncertainty.** Velocity is shown with its range at L ± σ and its n, and is always labelled "hours self-reported". Dates are provable; hours are not.

**Traits:**

- **AI craft:** mean A over the last 10 transcripts.
- **Calibration:** mean |prediction − μ| and its bias, so overconfidence shows up.

## 6. Assessment

**Interview and judgment are decoupled.** The interviewer only asks. `ledger.py turn` stores every answer verbatim with a timestamp; the model never paraphrases. Judgment is a separate run over the stored files in a fresh context, which is what makes regrading possible.

**Full defense (12–18 min, 6–10 questions).** It opens with:

> *"Answer from your own head. You may look at your own work; don't ask another AI. Say 'pass' when you don't know. Passing costs less than bluffing."*

The defense is a **staircase**:

- The first question is pitched one level below the learner's prediction.
- Each good answer moves up 0.5; each failure moves down 0.5.
- It stops after two failures at the same rung, or after 10 questions.

Every question is grounded in *this* work:

1. **Pitch:** "In three sentences: what did you make, and what are you proudest of figuring out yourself?"
2. **Decision:** "In `pricer.py` you used the hybrid scheme, not a Cholesky factorization of the full covariance. Why? What breaks at 10,000 time steps if you hadn't?"
3. **Perturbation:** "If H were 0.5 instead of 0.1, which results survive?"
4. **Limits:** "Where is this wrong or fragile? What result would surprise you?"
5. **Transfer:** "Where in another field does this idea apply, and what would you change?"
6. **AI process:** "Show me one moment the AI was wrong, and how you caught it."
7. **Explain-down** (optional): "Explain the core idea to a smart 15-year-old in under 100 words."

The interviewer asks one question at a time, allows at most one follow-up, and never teaches, hints or reveals scores. A **mini-defense** (questions 1–3, about 4 min) closes each taster and counts as C2.

**Rubric.** D uses the §4 descriptors. U is judged from the defense alone:

| U | The learner… |
|---|---|
| 1 | names the parts; can't say why |
| 2 | explains *what* in the field's vocabulary; breaks at the first "why" |
| 3 | explains why for the standard path; handles a perturbation with a nudge |
| 4 | defends choices against alternatives; handles perturbations unaided; names limits specific to the work |
| 5 | reasons quantitatively about trade-offs; predicts failure modes |
| 6 | places the work in current literature; critiques standard methods |
| 7 | defends an original angle against strong objections |
| 8 | anticipates expert objections; contribution is new |

**O (ownership):**

| O | Meaning |
|---|---|
| 1.0 | the learner made all key decisions |
| 0.75 | the AI proposed some; the learner evaluated them and can defend all |
| 0.5 | the AI drove the approach; the learner understands most of it |
| 0.25 | the learner curated AI output |
| 0 | the learner can't explain the core decisions |

**A (AI craft):**

| A | Meaning |
|---|---|
| 0 | copy-paste |
| 1 | accepts answers |
| 2 | iterates, asks for explanations |
| 3 | decomposes, verifies with tests and sources, pushes back with reasons |
| 4 | designs checks, catches subtle errors, uses AI to learn, not just to produce |

**Scoring rules:**

- A **bluff** (confident and wrong) counts as a failed rung *and* costs 0.3 on U. A "pass" is only a failed rung.
- Every score must cite a location, e.g. `defense:t4`, `transcript:L1201-1260` or `work:src/pricer.py#L40-88`. The script rejects uncited scores.

**Anti-gaming, including "the AI built everything":**

- **Min rule.** The min rule plus the ownership penalty means an AI-built project with a weak defense scores at the level of the defense.
- **Questions quote your own logs** ("On 3 Feb you switched from Euler to the hybrid scheme. Why?"). Relaying them to another AI means handing over your whole context.
- **Latency flag.** More than 120 words in under 40 s, or uniform timing, adds +0.3 σ.
- **Consistency flags.** Style or knowledge breaks across defenses are flagged and re-checked on every regrade.
- **Implausible hours** are dropped from velocity.
- **Tamper evidence.** A hash chain, plus optional weekly OpenTimestamps, prevents silent edits.
- **Retroactive risk.** Cheating must survive all future regrades.
- **Live re-defense.** Any verifier can re-run a defense live.

**Re-runnable by design.** Each assessment stores:

- its input manifest (entry IDs, hashes, files read)
- the rubric and judge-prompt hashes
- the judge model and run number
- its context: `fresh` (Claude Code subagent) or `same` (Claude.ai, +0.1 σ)

Any future model, or a verifier's own model, can be handed the identical bundle.

## 7. Placement for experienced people

Prior work enters as **evidence, not a level**. `ledger place` takes about 2 hours:

1. **Inventory (15 min).** Each degree, role and publication becomes a `prior` entry. Its verification is one of:
   - `claim`
   - `document`: a hashed PDF
   - `registry`: a public verification URL or ORCID
   - `artifact`: a public repo or paper
2. **Best works (30 min).** Two or three works showing your ceiling, possibly redacted, are entered with `origin: prior, dated_by: claim`.
3. **Placement interview (25–40 min).** A staircase starts where the credentials point (5.5 for a master's) and covers up to 4 fields with 4 questions each. Ownership and AI craft are not scored.
4. **First observations:**
   - Credentials give C1 at anchor − 0.5, σ 1.2. A Finance MSc yields `0412/core` 5.5 ± 1.2.
   - The interview gives C3 at σ 0.8. That is wider than normal, because there are fewer questions and no process evidence.
   - An attestation from a manager, co-author or supervisor adds a C4 observation and usually lifts a field out of provisional.

**Velocity.** None is computed for placement; placement only sets baselines.

**Conservatism.** Placement is deliberately conservative. Professionals land 0.3–0.8 below their true level and close the gap with one or two in-ledger defenses. A PhD is evidence, not a level; a public, peer-reviewed thesis is C5.

## 8. The diploma

`views/diploma.md` (plus HTML and `export/clr.json`) is rebuilt on every build. It is stamped with the ledger head and policy hash, so any past version can be reproduced exactly.

```markdown
# Ledger Diploma: Daniel K.
head 9f3c2e1 · built 2027-07-02 · policy views@1.0 · rubric@1.0 · judge claude-opus-5-5 · v11 (diff vs v10)

**Shape** π (Finance 6.3, Statistics 5.1) · **Scope** 12.2 EY (8.5–15.3) · **Breadth** 5 fields ≥ 3
**Deep velocity** 4.0× (n=1 topic, range 3.2–4.8, hours self-reported) · **Entry velocity** n/a
**AI craft** 3.4/4 (n=6) · **Calibration** ±0.4, slightly underconfident
**Evidence** 214 in-ledger h · 5 works (2 prior) · 4 defenses (1 placement, 1 voice) · 3 attestations

| Field                              | Level      | Class     | Hours | Last    |
|------------------------------------|------------|-----------|-------|---------|
| 0412 Finance, banking & insurance  | 6.3 ±0.35  | C4        | 200   | 2027-06 |
|   ↳ rough-volatility               | 6.6 ±0.35  | C4        | 200   | 2027-06 |
|   ↳ credit-risk-modelling          | 6.5 ±0.35  | C4 prior  | –     | 2026-12 |
| 0542 Statistics                    | 5.1 ±0.40  | C3        | 9     | 2027-03 |
| 0311 Economics                     | 4.5 ±0.80  | C3 place. | –     | 2026-12 |

**Selected work: "Is credit-spread volatility rough?"** (preprint, 2027-06)
6.6 · C4 · voice defense E-20270619-0002 (31 min) · D 7.0 · U 6.6 · O 0.95 · A 4
> Judge: "Unprompted, he identified that microstructure noise biases the Hurst
> estimate and showed a correction (t7)."

**Weak spots** Economics and Software rest on one placement interview (σ 0.8).
Credit-risk samples are confidential: interview + one attestation only.

**Verify in 15 minutes** (1) `ledger.py verify` re-hashes 63 entries and rebuilds this page.
(2) Click any number for its assessments and quotes. (3) Re-run the judge with your own
model. (4) Ask Daniel for a live 15-minute defense of any work under defense@1.0.
```

**Verifiability tiers** (printed on the diploma):

| Tier | Meaning |
|---|---|
| **T0** | private files |
| **T1** | anchored: weekly OpenTimestamps; no backdating |
| **T2** | shared: the repo is readable; private transcripts are disclosed on request and checked against their hashes |
| **T3** | re-derivable: `verify` reproduces every number, and the verifier can regrade with their own model |
| **T4** | signed human attestations |
| **T5** | the verifier ran a live re-defense, logged as an `external` assessment |

The pitch to employers: *don't trust the score; trust that it's cheap to check.*

**Standards export.** Each field level becomes an Open Badges 3.0 `OpenBadgeCredential`:

- `achievementType: "Competency"`
- a `ScaledScore` result description (0–10), with the level as `result.value`
- `evidence[]` holding the entry URLs and hashes

The diploma itself is a 1EdTech CLR 2.0 bundle. In v0 it is self-issued (`did:key`): machine-readable, not authoritative. Authority comes from T4/T5 issuers later.

## 9. Implementation as a Claude skill

There are two repos. **The skill** is shared and forkable. **Your ledger** can be private or public.

```
ai-university-ledger/              # the skill
  SKILL.md                         # ~150 lines: axioms, intent router, ceremony rules
  reference/  levels.md defense.md rubric-v1.md judge-prompt-v1.md placement.md schema.md
              policy-v1.json       # ceilings, base σ, H_ref, roll-up constants
  taxonomy/   isced-f-2013.json  topics.json  starters.json
  calibration/anchors/*.json       # 12 reference defenses with consensus levels
  calibration/profiles.json        # bachelor / master / PhD reference profiles
  scripts/ledger.py                # stdlib only: init add turn hash build verify export stamp

~/ledger/                          # the learner's ledger (git)
  ledger.json                      # learner id, pinned policy
  entries/2027/06/E-20270619-0002.json
  blobs/sha256/ab/…                # defense turns, work digests
  private/                         # gitignored: raw transcripts, credential PDFs
  views/  map.md fields.json diploma.md velocity.md statement-2027-06.md changelog.md
  export/clr.json
```

**Entry points.** Plain-language requests route to `start`, `log`, `submit`, `defend`, `place`, `explore`, `view`, `regrade`, `export` and `verify`.

**Runtime.** The primary runtime is Claude Code, which has local files, git, and subagents to act as independent judges. Claude.ai works by uploading `ledger.zip` at the start of a session and getting it back at the end.

**Format.** One canonical JSON file per entry, with sorted keys and compact formatting for hashing. JSON beats YAML here because the hashing has to be trivial and the script has to stay stdlib-only. Humans read the views, not the entries.

```json
// envelope (all kinds)
{"v":1,"id":"E-20270619-0003","kind":"assessment","at":"2027-06-19T18:22:05+02:00",
 "by":"judge","prev":"sha256:4be1…",
 "nodes":[{"node":"0412/rough-volatility","w":0.8},{"node":"0542/core","w":0.2}],"body":{}}

// work.body
{"title":"Is credit-spread volatility rough?","origin":"ledger",
 "locations":[{"type":"git","url":"https://github.com/…/rough-credit","commit":"a1b2c3d"}],
 "tree_sha256":"…","digest_blob":"sha256:…","claimed_hours":95,
 "period":["2027-04-02","2027-06-15"],"transcripts":["E-20270615-0001"],"visibility":"public"}

// log.body
{"minutes":95,"did":"…","stuck":"…","auto":{"commits":4,"lines":312,"transcript":"E-…"}}

// defense.body
{"targets":["E-20270615-0004"],"protocol":"defense@1.0","mode":"full","modality":"voice",
 "interviewer":{"model":"claude-opus-5-5"},"self_prediction":6.0,"honor":true,
 "turns_blob":"sha256:…","stop":"two_fails_at_7.5",
 "turns":[{"n":2,"rung":6.5,"type":"decision","q":"…","a":"…",
           "t_q":"2027-06-19T18:03:10+02:00","t_a":"2027-06-19T18:04:52+02:00"}]}

// assessment.body
{"inputs":[{"id":"E-20270619-0002","sha256":"…"},{"id":"E-20270615-0004","sha256":"…"}],
 "rubric":{"id":"rubric@1.0","sha256":"…"},"policy":"views@1.0",
 "judge":{"model":"claude-opus-5-5","prompt_sha256":"…","run":"1/2","context":"fresh"},
 "regrade_batch":null,"equating_offset":0.0,
 "shared":{"O":{"v":0.95,"cite":["defense:t6"]},"A":{"v":4,"cite":["transcript:L880-940"]},
           "E":{"v":"consistent"}},
 "observations":[{"node":"0412/rough-volatility","class":"C4",
    "D":{"v":7.0,"cite":["work:paper.pdf#p4-9"]},"U":{"v":6.6,"cite":["defense:t5","defense:t7"]},
    "mu":6.6,"judge_sigma":0.0,"sigma":0.5}],
 "flags":[],"rationale":"…","next_rung":"…"}
```

**Field values:**

- **`kind`** is one of: work, log, transcript, defense, assessment, prior, attestation, taxonomy, retraction, regrade.
- **`by`** is one of: learner, interviewer, judge, `external:<name>`.
- **`prev`** chains the hashes.
- **`w`** splits hours across nodes.
- **Redacted blobs** keep their hash; dependent evidence gets +0.3 σ.

| Step | Entries appended | Then |
|---|---|---|
| log | `log` (+ `transcript`) | commit |
| submit | `work` (+ `taxonomy` if the topic is new) | commit |
| defend | `defense` + 2–3 `assessment` | commit, build, receipt |
| place | `prior`s, `work`s, `defense`, `assessment`s | commit, build |
| attest | `attestation` + `assessment` | commit, build |
| regrade | `assessment`s with batch ID + one `regrade` | build, changelog |
| month end | none | `statement-YYYY-MM.md` |

**Regrading with a newer model:**

1. **Freeze** the head.
2. **Equate**, as in psychometric test equating. The new judge scores the 12 calibration anchors; offset = mean(new − consensus). If |offset| > 0.3, the offset is subtracted. If the error grows with level, the regrade aborts and the rubric is flagged.
3. **Re-judge** every defense and every undefended work in a fresh context. New assessments are appended as `regrade_batch: "rg-2029-03"`, and old ones stay.
4. **Rebuild**, preferring the latest batch.
5. **Changelog.** `changelog.md` lists every change > 0.2 with its citations, e.g. "Statistics 5.1 → 4.7: answer t4 recited a textbook derivation without adapting it."
6. **Version.** The diploma version is bumped. Old versions can be rebuilt with `build --at <head> --policy <hash>`.

The cost is about one judge call per defense.

## 10. Two journeys

**(a) Jonas, 18, fresh out of school: 3 months at about 12 h/week (150 h).**

- **Week 1.** Onboarding shows he loses time building Minecraft redstone and disliked physics "because it was all formulas". His sweep covers a web game, a thrown-ball simulation, a poem reading, a savings model, the Bronze Age collapse, and (the serendipity slot) a 16-bar melody. The mini-defenses put him at 0.9–2.0 in each field. He lingers 9 h on the 3-hour game taster and 6 h on the ball.
- **Weeks 4–9.** He writes his own 2D platformer physics engine (60 h). When his jumps gain energy, he compares Euler, Verlet and RK4 (28 h). In the first defense O = 0.5, because Claude designed the collision broad-phase. The receipt: *"Your explanation (U 3.3) beat the part you owned (D′ 2.6). Design the next subsystem yourself."* He does.
- **Weeks 10–13.** An essay and a trade-network simulation of the Bronze Age collapse (36 h, split History 0.6 / Software 0.4).
- **Day 90.**
  - Levels: Software 2.8, Physics 2.5, History 2.3, Math 2.2, Literature 1.3, Finance 1.2, Music 0.9.
  - **Explorer** shape, Scope 0.64 EY.
  - **Entry velocity 5.1×** (n = 3), T2 median 22 h.
  - AI craft rose from 2.1 to 2.8, and his calibration bias fell from +0.7 to +0.2.
  - The frontier proposes `0541/numerical-methods`, picked up from his integrator questions.

Nobody told him to do "physics for games"; the ledger made the pattern visible.

**(b) Daniel, 36: Finance MSc and 9 years building credit-risk models at a bank.**

- **Placement (2 h).**
  - His verified MSc gives `0412/core` 5.5 ± 1.2.
  - His prior works are a public Python scorecard library and a redacted IFRS 9 PD-model document.
  - A 35-minute staircase gives: credit-risk 6.4 ± 0.8 (shown as 5.0 provisional), Statistics 4.9, Economics 4.5, Software 4.1, derivatives-pricing 3.8, Math 3.5.
  - A former manager's attestation corroborates credit risk at 6.5 ± 0.35, and Finance rolls up to 6.0.
  - Day-one Scope is 11.1 EY, the level of the PhD reference profile, reached through breadth rather than depth.
- **Months 1–6: rough volatility (200 h).**
  - **M1 (35 h).** Replicates the Hurst estimation in Gatheral–Jaisson–Rosenbaum's *Volatility is Rough*. Defense: 4.6, which becomes the deep-velocity baseline.
  - **M2–3 (70 h).** An rBergomi pricer using the hybrid scheme, calibrated to an index smile and compared with Heston. Defense: 5.6, shown as 5.0 provisional. A = 4, because he caught Claude's wrong Volterra-kernel covariance with a Monte Carlo check.
  - **M4–6 (95 h).** He bridges his two niches in a preprint, *Is credit-spread volatility rough?* Two researchers send written feedback, which is entered as C4 attestations; one is specific enough to corroborate the topic at 6.4. A 31-minute voice defense then gives 6.6 ± 0.35. Finance rolls up to 6.3 (6.6 − 0.5 + 0.2).
- **Month 6.** He is π-shaped with Scope 12.2 EY and **deep velocity 4.0×** = 0.2 · (6,700 − 3,400) / 165 h. Going above 7.5 needs C5, for example peer-review acceptance of the paper.

## 11. Strengths, weaknesses, open questions

**Strengths**

- **Future-proof.** The record outlives every model and rubric.
- **Auditable.** Every number traces back to quotes.
- **Portable.** Plain files, git and OB 3.0 / CLR; the policy is forkable.
- **Honest about uncertainty.** Every number carries a ±, and provisional levels and weak spots are printed.
- **Exploration is free**, and ceremony stays at about 5%.
- **Velocity is defined and split** into entry and deep velocity, which map onto the founder's generalist and specialist paths.

**Weaknesses: where it fails**

1. **It's cold.** There are no quests, streaks or story. A lost 18-year-old gets tasters, not a guide, so drop-off among newcomers is likely. This is where the game version wins.
2. **Self-run defenses are cheatable below 6.0.** Grounded questions, latency flags and future regrades raise the cost, but a second screen still defeats them. Until T4/T5, levels 0–6 are only as good as the learner's honesty.
3. **Velocity rests on self-reported hours.** The headline metric is the softest one.
4. **H_ref is invented.** Low-level ratios inflate. The steep 3→4 step (2,100 h) makes Scope swing on small changes: Daniel's 12.2 EY really means 8.5–15.3. The table needs empirical calibration.
5. **Regrades can feel unfair** ("my level dropped because a new model shipped").
6. **Persistence outside Claude Code is clunky**: a zip goes in and comes back out every session.
7. **Privacy and evidence are in tension.** Transcripts are the richest evidence and also the most personal.
8. **Taxonomy friction.** ISCED is bureaucratic, new interdisciplinary fields fit awkwardly, and topics will drift without curators.
9. **Goodhart on the defense.** People will learn to perform in interviews.

**Open questions**

- Who issues the diploma? Should human verifiers run T5 re-defenses and sign them?
- Should levels decay over time?
- How should ownership be split on team projects?
- Who decides when the C3 ceiling rises?
- Should any single "education score" exist? People will quote one anyway.
- Could anonymized defenses form a shared calibration commons, and with what consent?
