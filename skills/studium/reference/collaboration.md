# Collaboration: shared works, peer examining, open questions

Real work is collaborative: research groups, startups, open-source projects, film crews. Studium treats shared work as first-class, with one principle:

> **Work is shared; credit is individual.** A team builds one work together, but every member defends it in their **own** viva, on their own part and on their grasp of the whole. Nobody inherits a level from a teammate.

Teams can include AI agents. That changes nothing: the viva asks what *you* decided and understood, whoever (or whatever) typed it.

**Collaboration is optional.** Working alone is a perfectly good way through Studium: solo works count exactly the same, and no level or measure is lower for someone who never joins a team. The diploma simply **shows** collaboration when there is some (team works with your roles, vivas you examined for others), the way a CV shows team projects. Never nudge a solo learner into teams. Mention the option once, when it's relevant.

## 1. Team works

### Kickoff (the tutor runs it, 15 minutes, with the whole team if possible)

Agree on and write a `TEAM.md` in the shared folder or repo:

```markdown
# Team work: <title>
Question: <in the team's words>
Mode / scope: build · major          Started: 2027-03-02
Members:
- maya: Software, Formal analysis. Part: the traffic simulation engine and the calibration to city counts.
- jonas: Data curation, Visualization. Part: cleaning the sensor data and the dashboard.
- lea: Conceptualization, Writing (original draft). Part: the policy question, the literature review and the memo.
How we decide: weekly call; disagreements go to whoever owns that part, documented in DECISIONS.md.
AI agents used: Claude Code for most code; a research agent for the literature scan.
```

**Roles** use the CRediT contributor-roles vocabulary, a standard many journals use, extended for products and companies:

| Research (CRediT) | Products, companies, creative work |
|---|---|
| Conceptualization · Methodology · Software · Validation · Formal analysis · Investigation · Resources · Data curation · Writing (original draft) · Writing (review & editing) · Visualization · Supervision · Project administration · Funding acquisition | Product · Design · Engineering · Customers & sales · Operations · Community · Performance · Production |

Each member then adds the work to **their own** record with the same `team.id` (see `record.md`) and their own roles and part. The team id is `T-` plus the creator's handle, the start date and a slug, e.g. `T-maya-20270302-bike-lanes`.

Keep a short `DECISIONS.md` while working (date, decision, who, why). It's the team's equivalent of a prompt trail, and the best viva material there is.

### The team viva (each member, separately)

Run the normal viva from `viva.md`, in a session with only that member, adapted:

| Step | For team works |
|---|---|
| 1–2 Opening, walkthrough | On the **whole** work: every member must be able to explain the whole at overview level |
| 3–6 Why, predict, random span, feint | On **their declared part** |
| **Seams** (new, after step 6) | "Where does your part meet [teammate]'s? What in your part breaks if theirs changes?" |
| **Team** (new, after step 7) | "What was the hardest disagreement, and how was it settled? What did you learn from a teammate?" |
| 7 Your prompts | Their **own** trail, plus `DECISIONS.md` entries with their name |
| 8–12 | As normal |

Marking changes:
- **Ownership** is judged on the member's declared part, plus the seams answer.
- **Craft** is judged on the whole work (it's shared), but the **hands** half of D uses the level of *their part* and their grasp of the whole.
- **Consistency check:** if two members claim the same decision or the same part, ask about it directly and record an `inconsistency` flag if it doesn't resolve. Teams can fix `TEAM.md` before vivas; they can't fix it during one.

World evidence (users, a paper's acceptance, revenue) belongs to the whole team. Record it once in `TEAM.md` and link it from each member's record.

**Keep `TEAM.md` and `DECISIONS.md` out of the fingerprinted artifact** (or fingerprint the artifact before the team's last edit to them), so a teammate's later correction to `TEAM.md` doesn't make your artifact digest stale. `packet` includes both files for the examiners anyway, and adds the Seams and Team steps to the step list.

The diploma shows team works with the member's roles and part, and teammates' handles if they agreed.

## 2. Peer examining (humans in the loop)

AI examiners are a start, not the end. Any learner can act as a **peer second marker** for someone else's viva in a field where the peer's own level is **at least one level above the work's target level**. A teammate on the same work can't be the peer: they know too much.

- The peer receives the same packet as the AI second marker (`packet W-… --for second --viva V-…`): brief, statement, the work's text files, the trail and the verbatim transcript, but no examiner marks. They mark the five dimensions blind, with quotes, set D per field, and write a report of at most 150 words. The skill can guide them through it ("/studium examine", with the packet file).
- Record it on the viva with a `peer` block: `{"handle", "field", "field_level", "comment"}`. If the peer is the only second marker, their marks go in `marks.second` and `second_marker: "peer:<handle>"`; if an AI second marker also marked, the peer's marks go in `marks.third` and their D in `levels.<field>.third`. `reconcile` then takes the median of the three, and still flags `review` if the three spread 1.5 or more. Third marks without a `peer` block are ignored.
- The diploma names the peer and their stated level, labelled **self-reported**: Studium can't check another person's record yet.
- **For the peer, examining counts as a contribution but not a level.** It's listed on their diploma ("Examined 6 vivas in Statistics") under `examined`. It doesn't raise their level: examining is how a community calibrates, not something to farm.
- Disagreements between peer and AI marks are the most valuable data Studium produces. With consent, they're what a future calibration set is built from.

## 3. Open questions and finding collaborators

- Every viva ends with "What question does this open?" Learners can make their open questions **public** (`"public": true` on a question). `render` lists them on the transcript page, so others can pick one up, ask to join, or build a bridge from their own field.
- **Study circles:** 3–6 people around one field or one big question, meeting weekly. Each brings work in progress, and members run **practice vivas** for each other: unmarked, using the viva questions, a safe way to get used to being examined.
- When a learner says "I want to work with others on this", the tutor helps them write a one-paragraph **call for collaborators**: the question, what's done, what roles are open, what level each role needs. It's suitable for a forum, a Discord or a GitHub issue.

## 4. Where this is heading

Team works, peer marking and public questions are the seeds of a real community: shared projects across learners, cohorts that start together, peers examining peers, and a commons of anonymized vivas with agreed marks that makes the scale trustworthy. Studium today only provides the file formats and the protocol. The network is for the people who use it to build.
