# Levels, work modes, and the world as examiner

## The level scale (0–10, continuous, per field)

Every field you touch has a **level** between 0 and 10, shown with its uncertainty, e.g. **Finance 5.5 ± 0.8**. There are no grades and no degrees. Degrees appear only as **anchors**, so an outsider can read the number. Levels 1–8 deliberately line up with the eight levels of the European Qualifications Framework (EQF), so "level 6" means roughly what EQF level 6 (a bachelor's) means.

| Level | Name | What someone at this level can do *without preparation* | Anchor (EQF / degree) | Typical work |
|---|---|---|---|---|
| 0 | — | Nothing yet; the field is unexplored | — | — |
| 0.1–0.9 | First steps | Has made and defended a first small thing that touched the field | — | Explore |
| 1 | Curious | Say what questions the field asks and name its main branches; has made one small thing | EQF 1–2 | Explore |
| 2 | Literate | Use the core vocabulary correctly; follow and redo a guided example | EQF 3 · strong secondary school | Explore |
| 3 | Apprentice | Do small projects with some help; reproduce a known result and explain each step | EQF 4 · school-leaving, first courses | Explore → Build |
| 4 | Practitioner | Do independent projects on standard problems; pick a method and say why | EQF 5 · first university year | Build |
| 5 | Competent | Plan and justify an approach to a non-standard problem; catch their own errors | between EQF 5 and 6 · mid-bachelor's | Build |
| 6 | Graduate | Integrate the field: combine methods, handle unfamiliar problems, read primary literature | **EQF 6 · bachelor's** | Build → Contribute |
| 7 | Advanced | Critical command of the literature; original analysis that holds up to expert questioning | **EQF 7 · master's** | Contribute |
| 8 | Researcher / Founder | Produce new results or real products that the outside world accepts | **EQF 8 · doctorate** · founder with traction | Contribute + world |
| 9 | Expert | A sustained record of contributions that others build on | postdoc, established professional | Contribute + world |
| 10 | Leader | Creates the frameworks, tools or companies that define the field | field leader | Contribute + world |

Decimals mean what you'd expect: 5.5 is solidly between Competent and Graduate.

**A field level is about the field, not just one corner of it.** "Can do without preparation" means the descriptor holds for problems across the field. A single excellent work in a narrow branch shows depth in that *branch* but rarely more than 3–4 for the *whole field* until other works or cold questions show range. That's why the viva's level staircase asks questions next to the work, not inside it.

**Branch levels show depth.** Examiners can also record a demonstrated level for the branch a work sits in (credit risk within Finance, cycling networks within Urban Studies). Branch levels are computed the same way as field levels and shown next to them: **Finance 6.0 · Credit risk 7.0**. A specialist's depth is visible without inflating the field. A branch can sit at most **2 levels above its field** in any one viva, and the same caps apply to it as to its field (when a cap binds, the diploma shows "7.5 demonstrated; capped").

**Secondary fields stand on their own evidence.** A work's primary field (the first listed) gets the viva's staircase. Another field counts at the level its own answers matched; if it had no staircase rungs of its own, it counts at most half a level below the primary.

## The three work modes

What counts as a "milestone" changes as you rise. At the start you learn what's known; in the middle you make things of your own; at the top you add something new to the world. Studium isn't a set of assignments: from level 6 up, **the work is real**: research others can use, products people pay for, companies, works that reach an audience.

| Mode | Levels | What it is | Examples | Highest level it can show |
|---|---|---|---|---|
| **Explore** | 0–4 | Learn what's known by remaking it | Explainer essay, reproduce a classic result, rebuild a known model, guided small build | 4.0 |
| **Build** | 3–7 | Make something of your own on a real problem | Independent analysis, a tool people use, an extension that changes one assumption, a policy memo built on data | 6.5 |
| **Contribute** | 6–10 | Add something new to the world | Research paper or preprint, a product with users, a company, open source others depend on, a published novel, a performance, a policy adopted | 10 (above 7 only with world evidence) |

A work can't show a higher level than its mode allows. Fifty reproductions don't make you a researcher. They make you a very good level-4 reproducer, and the board says so.

## The world as examiner (levels above 7)

The AI viva can check that you **understand** your work. It can't check that the work **matters**. Beyond level 7, the world has to say so too. Attach **world evidence** to a work:

| Tier | What it means | Research | Building | Creative / professional |
|---|---|---|---|---|
| **W1 · shipped** | You put it out into the world | Preprint posted, dataset or code published | Product launched, repo public, company registered | Published, exhibited, released |
| **W2 · others engaged** | Real people used, paid, read or responded | Citations, replications, comments from experts | Active users, paying customers, revenue, outside contributors, dependents | Audience, sales, reviews, commissions |
| **W3 · gatekept** | An independent gatekeeper accepted it | Peer-reviewed acceptance, conference talk, grant | Funding round, acquisition, institutional adoption | Award, selective festival, licence, employer or client attestation |

Rules:
- A work can show **above 7.0** only if it has at least one **W2** signal tied to it.
- It can show **above 8.0** only with a **W3** signal, or two or more independent W2 signals.
- A field can reach **9.0 or more** only with at least **two W3-backed works** in that field.
- **Only checked evidence counts.** The examiner opens the link, checks that it matches the work, and sets `checked: true`. Evidence without a real public link (not example.com, localhost or a test host), or not checked, is shown as *unverified* and never lifts a cap. The same link counts once, however often it's listed.
- **Evidence lifts caps only for the field it names** (`"field"` on the item). Evidence that names no field counts for the work's primary field. Confidential professional work can be recorded as an attestation: it shows on the diploma, but the level must come from the viva.
- **Engagement counts whatever its tone.** Experts publicly picking a preprint apart is W2: the world took it seriously.
- World evidence can be added at any time (`/studium evidence`). Examiners record D before any cap, so when the paper is accepted later, the cap lifts and the level can rise without a new viva.

To be honest about it: most Contribute works defend at 7 or below, where the caps don't bind. For them, world evidence mostly shows on the diploma rather than moving a number. It matters most for the people doing genuinely advanced work.

## How a field's level is computed

Each defended work records a **demonstrated level D** for every field it meaningfully exercised (see `viva.md`). A work counts through its **current viva** (its latest one), after the caps. The script then computes:

1. **Sources** in the field: each counted work, each retained recall of a work, and the latest placement. Duplicated or repeated vivas of the same work are one source.
2. For each work observation *i*, count how many **other** sources have D ≥ Dᵢ − 1.0. Call that cᵢ (its corroboration).
3. Candidate level: `candidateᵢ = Dᵢ − 0.5` if cᵢ = 0, `Dᵢ − 0.25` if cᵢ = 1, `Dᵢ` if cᵢ ≥ 2. A placement's candidate is its D, undiscounted.
4. **Field level = the highest candidate.**

In words: *your level is the best level you've defended, discounted by half a level until something else agrees with it.* One excellent work gets you most of the way; three works around that level make it solid. Doing more work never lowers a level, and many easy works never raise it. The only way down is a faded recall (see `viva.md`).

**Uncertainty (±)** depends on n, the number of defended works that agree with the level (D ≥ level − 1.0). A later work far below a placement doesn't narrow the band:

| n | placement only | 1 | 2 | 3–5 | 6+ |
|---|---|---|---|---|---|
| ± | 1.5 | 1.2 | 0.8 | 0.5 | 0.3 |

Add 0.3 if nothing in the field was defended in the last 18 months. **Levels don't decay; confidence does.**

Referred vivas (see `viva.md`) don't count as defended works. Neither does any viva that isn't sealed, or whose verbatim transcript is missing or changed since it was fingerprinted. `check` and the diploma say which.

## The overall profile (your "education score")

A single number can't tell a brilliant generalist from a deep specialist, so the profile has several parts. The diploma shows all of them.

| Measure | Definition | What it shows |
|---|---|---|
| **Depth** | Highest field level | How far you've gone in anything |
| **Range** | Number of fields at ≥ 3.0, and at ≥ 5.0 | Working breadth |
| **Velocity** | Median active hours to take a field from scratch to 3.0, counting all work in that field, over fields whose first defended work showed 2.5 or less (needs ≥ 2 such fields). *Measured* only when every work's hours come from a timestamped trail written by the script; otherwise *self-reported* | How fast you pick up new fields with AI, the generalist's headline |
| **AI fluency** | Mean AI-fluency mark over the current vivas of your last 5 counted works, plus placement baselines (0–4) → tier | How well you learn and build *with* AI |
| **Shape** | Rule-based label (below) | What kind of learner you are |
| **Studium Index** | Sort field levels high to low: `L₁ + L₂/2 + L₃/4 + L₄/8 + …` | One number, if you must have one. It's a sum, **not a level**: it can pass 10, so the diploma shows it last |

The Index counts your best field fully, your second half, your third a quarter, and so on. A specialist at 7.8 alone scores 7.8. A generalist with three fields at 4.5 scores about 7.9. Breadth can at most double your top level, so twenty shallow fields never beat real depth.

**AI-fluency tiers:** 0–0.9 Outsourcer · 1–1.9 Passenger · 2–2.9 Driver · 3–3.4 Navigator · 3.5–4 Orchestrator.

**Shape** (first rule that matches; the letter shapes are borrowed from how teams describe skill profiles):
1. **Comb:** 3 or more fields at ≥ 5.0 (a polymath)
2. **π-shaped:** 2 fields at ≥ 5.0
3. **T-shaped:** 1 field at ≥ 5.0 and at least 2 others at ≥ 3.0
4. **I-shaped:** 1 field at ≥ 5.0 (a specialist)
5. **Explorer:** 3 or more fields at ≥ 1.0 (most people in their first months, and that's the point)
6. **Seedling:** just getting started

**For a sense of scale (rough, not a measurement):** a traditional route to level 3 in a field takes on the order of 400 focused hours of courses, and a bachelor's-level command (6) several thousand. "Reached level 3 in Statistics in 60 active hours" is the sentence Velocity is for. Studium deliberately doesn't print a "×-times faster" multiple: the reference hours are too uncertain to divide by.

**Active hours** are never credited. They exist only to compute Velocity. They're estimated from prompt timestamps when a prompt trail is available, otherwise from the learner's own log. See `viva.md` for why Studium measures prompts, not time.

## Placement for experienced people

Experienced learners enter through an admission interview (see `admission.md`). Its result is recorded as a **placement**: a demonstrated level per field, marked `kind: placement`, second-marked like a viva, with uncertainty ±1.5. Caps: interview alone places you at most at **7.0**; 8.5 with checked W3 evidence in that field; 10 with two. Adjacent fields are capped at 5.0, and an optional school placement for a newcomer at 3.0. **A placement nobody second-marked is capped at 5.0**, since one model's single interview is the weakest evidence Studium has. The script sets a placement's D from the staircase head, plus half a level for a strong work defense (U, O and Craft averaging 3.2 or more) or minus half for a weak one (below 2.5), within the caps.

In the computation above, a placement is a source **with no discount** (it was examined at several levels), and it corroborates later works. A first work that agrees with it (D within 1) narrows the band to the normal table; one that disagrees doesn't. Placements are listed on the diploma under Admission, so a reader can see where a level came from.
