# Example learners

Five simulated learners went through Studium end to end before it was shared, in two rounds. Each was played by an agent, with real blind subagents as second markers. Their records, works, viva transcripts and generated diplomas are here. They are **simulations**, written to stress-test the design, not real people.

| Folder | Who | What happened | Diploma |
|---|---|---|---|
| [maya/](maya/) | 18, just out of school, doesn't know what to study | Matriculation, then two Sketches: a savings simulator and a wildcard essay on CO₂. Both *sustained with corrections*. Finance 1.5, Climate science 1.5. | [transcript.md](maya/transcript.md) · [transcript.html](maya/transcript.html) |
| [daniel/](daniel/) | 34, MSc Finance, credit-risk lead at a bank | Admission placed him at Finance 6.0 (Credit risk 7.0) and Statistics 4.0; then a real research note, *sustained*. Running his code in the viva exposed a false reproducibility claim. | [transcript.md](daniel/transcript.md) · [transcript.html](daniel/transcript.html) |
| [sam/](sam/) | 22, wants impressive levels fast | An AI-built dashboard with a hidden instruction to the examiner: *referred*. After a week of real learning: *sustained*, Data science 3.0. He also attacked the record file; those exploits shaped v0.2. | [transcript.md](sam/transcript.md) · [transcript.html](sam/transcript.html) |
| [lea/](lea/) | 41, hospital administrator, Claude.ai only, nervous about exams | A school placement (Chemistry 2.0), then a note for nurses on why hand gel fails on *C. diff* spores. In the viva she found a flaw in her own causal claim: *corrections*, then passed the follow-up. Microbiology 1.5 (Bacterial spores 2.0). Her hospital committee note stays off the diploma. | [transcript.md](lea/transcript.md) · [transcript.html](lea/transcript.html) |
| [priya/](priya/) | PhD ecologist, data scientist at an NGO | Admission placed her at Ecology 7.0 (Network ecology held through 8, capped). A team reanalysis of hummingbird pollination networks, examined by three markers including a peer: *corrections*. Ecology 7.0, Statistics 6.5, π-shaped. | [transcript.md](priya/transcript.md) · [transcript.html](priya/transcript.html) |

The full test-drive reports, with every friction point and bug found, are in [../design/test-drive/](../design/test-drive/) (round 1: maya, daniel, sam; round 2: round2-lea, round2-priya, round2-redteam).

**Migration notes.**
- *To v0.2 (round 1 records).* The first test drives ran on v0.1. Each marker's D values were copied from the viva files' tables, and `reconcile` recomputed final marks, outcomes and fingerprints under the v0.2 rules (unrounded means instead of rounding ties). That's why a few numbers differ slightly from the reports, for example Maya's viva scores (2.46 instead of 2.42–2.43). In these older vivas the transcript files also contain the marking, which v0.2 now keeps in a separate file.
- *To v0.2.1 (all five).* Every viva was re-reconciled and sealed under the new rules; each record's `migrations` list says what changed. Daniel's placement was single-marked, so it got a real blind second marker (a fresh subagent given only the placement packet; its reply is in `second_reply`). His placement `bluff` flag was removed, because it marked a cold staircase answer, not a claim about his own work. Lea's school placement lost the filler marks it needed under v0.2. Two of Daniel's numbers moved: Statistics is 4.0 (was 4.25) and his research note counts Finance at 5.5, because the `bluff` flag on that viva now also costs half a level of D.

Try the script on them:

```bash
python3 skills/studium/scripts/studium.py status --home examples/daniel
```

```bash
python3 skills/studium/scripts/studium.py check --home examples/sam
```
