# The record: where a learner's Studium lives

Everything is plain files in one folder that the learner owns. The default is `~/studium/`, or `$STUDIUM_HOME`. A git repo is recommended: commits timestamp the record and make tampering visible, and a public repo can be the public portfolio.

```
~/studium/
  record.json              ← the source of truth (schema below)
  transcript.md            ← the living diploma, generated
  transcript.html          ← the same, as a shareable web page, generated
  admission/
    V-0001-placement.md    ← verbatim placement interview
  works/
    W-0003-traffic-ca/
      brief.md             ← question, deliverable, mode, scope, fields, target level, done-when
      statement.md         ← the learner's pre-viva statement and self-prediction
      trail.md             ← the prompt trail (the learner reviewed it; private parts removed)
      packet-examiner.md   ← built by `studium.py packet`
      viva-V-0004.md       ← the verbatim viva transcript, nothing else (fingerprinted)
      marking-V-0004.md    ← private plan, both markers' marks with citations, D reasoning, debrief
      notes.md             ← optional working notes
  private/                 ← git-ignored: raw exports, confidential material
```

Artifacts themselves (code, papers, products) live wherever the learner built them, or under `artifacts/`. The record links to them and stores a fingerprint (`scripts/studium.py digest <path>`; it skips dotfiles and caches).

## Rules

- **Append, don't rewrite history.** Never edit a past viva. A re-defense is a new viva; a regrade is a new entry of `kind: "regrade"`.
- **The script owns the arithmetic.** `reconcile` writes each viva's `marks.final`, `V`, `outcome`, `levels.*.D`, `transcript_sha256` and `work_snapshot` (the work's mode, scope, target level and fields when it was examined), then **seals** the viva. `compute` and `render` write `derived` and keep `works[].status` in step with the vivas. `check` exits with an error if any of these disagree with what the markers recorded. If no Python is available, compute by hand from `levels.md` and set `"computed_by": "llm"`.
- **Sealed vivas.** Each sealed viva carries `sealed: {"n", "prev", "date", "seal"}`: a sha256 over its marks, levels, flags, dates, staircase, transcript fingerprint and the previous seal. `check` fails if a sealed viva changes, disappears or is backdated behind a later one. A viva counts only once sealed. To change one, `reconcile V-… --reopen --reason "…"` appends to its `reopened` list (shown on the diploma) and re-seals the chain. Consent fields (`note_public`, `excerpt`) aren't sealed, so they can change after the debrief. Seals make silent edits visible to `check`; they can't stop someone rewriting their own files before they first share them, which is why a public git history helps.
- **Every counted viva needs its verbatim transcript**, as a file inside the record folder (relative path, no `..`). No transcript, no count.
- **IDs:** one sequence per kind: `Q-0001` questions, `W-0001` works, `V-0001` vivas (all kinds share the V sequence). `studium.py new-id work|viva|question` gives the next free one. Never reuse an ID.
- **Fields** use the Atlas slugs (`domain/field`, see `atlas.md` / `atlas.json`). A field not in the Atlas needs `"custom": true` in `fields`.
- **Dates** are `YYYY-MM-DD` in the learner's local time.

## Schema (`studium.record/0.2`)

```json
{
  "schema": "studium.record/0.2",
  "learner": {
    "handle": "maya",
    "public_name": null,
    "matriculated": "2027-01-04",
    "statement": "I want to understand why cities feel the way they do…",
    "language": "en",
    "matriculation": {
      "wondering": ["looked up why bus timetables lie", "…"],
      "doors_seed": 482113, "doors_shown": ["social: traffic jams", "…"], "doors_picked": ["social", "business", "media"],
      "wildcard": "earth"
    },
    "examined": []
  },

  "fields": {
    "social/urban-studies": { "branches": ["traffic-flow", "cycling-networks"], "spark": [5, 4] },
    "computing/computer-science": { "branches": ["simulation"] },
    "letters/literature": { "spark": [2] },
    "business/crypto-economics": { "custom": true, "label": "Crypto-economics" }
  },

  "questions": [
    { "id": "Q-0001", "text": "Why do traffic jams appear when nobody crashed?",
      "asked": "2027-01-04", "origin": "matriculation", "wildcard": false,
      "fields": ["social/urban-studies", "computing/computer-science"],
      "status": "answered", "public": false }
  ],

  "works": [
    {
      "id": "W-0003",
      "title": "Phantom jams on a ring road: a cellular-automaton model",
      "question": "Q-0001",
      "question_text": "Why do traffic jams appear when nobody crashed?",
      "mode": "build",
      "scope": "project",
      "fields": { "computing/computer-science": "primary", "social/urban-studies": "secondary" },
      "target_level": 3,
      "started": "2027-01-28",
      "finished": "2027-02-20",
      "status": "sustained",
      "folder": "works/W-0003-traffic-ca",
      "artifact": [
        { "label": "code", "url": "https://github.com/maya/ring-road", "digest": "sha256:9f2c…" },
        { "label": "write-up", "path": "artifacts/W-0003/write-up.md" }
      ],
      "hours_logged": null,
      "trail": {
        "source": "claude-code",
        "prompts": 118, "sessions": 9, "days": 12, "active_hours": 21.5,
        "mix": { "do": 0.38, "explain": 0.31, "probe": 0.12, "verify": 0.09, "decide": 0.10 },
        "question_level": { "start": 2.0, "end": 3.5 },
        "highlight": "p87: asked the AI to argue *against* her own explanation of why jams move backwards"
      },
      "world": [
        { "tier": "W1", "kind": "published", "detail": "code and write-up public on GitHub",
          "url": "https://github.com/maya/ring-road", "checked": true, "date": "2027-02-21" }
      ],
      "spark": 5,
      "public": true
    }
  ],

  "vivas": [
    {
      "id": "V-0004",
      "kind": "work",
      "work": "W-0003",
      "date": "2027-02-20",
      "answers": "dictated",
      "examiner": { "model": "claude-opus-5-5", "rubric": "viva@0.2", "fresh_context": true },
      "second_marker": "subagent",
      "self_prediction": { "understanding": 3, "ownership": 3, "transfer": 2, "craft": 3, "ai_fluency": 3 },
      "feint": "q6",
      "trail_sample": ["p23", "p87"], "trail_seed": 77120934,
      "staircase": [ { "level": 2.5, "held": true }, { "level": 3.0, "held": true }, { "level": 3.5, "held": false }, { "level": 3.0, "held": true } ],
      "marks": {
        "examiner": { "understanding": 3, "ownership": 3, "transfer": 3, "craft": 3, "ai_fluency": 3 },
        "second":   { "understanding": 3, "ownership": 2.5, "transfer": 3, "craft": 3, "ai_fluency": 3 },
        "final":    { "understanding": 3, "ownership": 2.75, "transfer": 3, "craft": 3, "ai_fluency": 3 }
      },
      "V": 2.94,
      "outcome": "sustained",
      "cites": { "ownership": ["viva:q4", "viva:q6"], "ai_fluency": ["trail:p87", "viva:q7"] },
      "levels": {
        "computing/computer-science": { "examiner": 3.0, "second": 3.0, "D": 3.0, "head": 3.0,
          "why": "Implemented and explained NaSch rules; held 3.0 on the staircase, missed 3.5 on complexity.",
          "branches": { "simulation": { "examiner": 3.5, "second": 3.0, "D": 3.0 } } },
        "social/urban-studies": { "examiner": 2.5, "second": 3.0, "D": 2.5,
          "why": "Explains phantom jams and stop-and-go waves; little on demand or policy." }
      },
      "feint_caught": true,
      "flags": [],
      "note": "Rewrote the random-slowdown rule herself and now predicts its effect correctly. Weakest on why jam speed is roughly constant.",
      "note_public": true,
      "excerpt": { "q": "If the slowdown probability went from 0.1 to 0.5, what happens to the jams?",
                   "a": "They start at lower density and they're longer, because each random brake now has a bigger chance to cascade backwards…",
                   "approved": true },
      "opens": ["Q-0007"],
      "transcript": "works/W-0003-traffic-ca/viva-V-0004.md",
      "transcript_sha256": "sha256:…written by reconcile…"
    }
  ],

  "derived": { "computed_by": "studium.py", "…": "written by the script" }
}
```

## Field reference

**works[].status:** `planned` → `active` → `submitted`, then set by the script from the work's current (latest) viva: `sustained` | `corrections` | `referred` | `faded`. Also `dropped`. A referred work goes back to work, then gets a new viva.

**works[].mode:** `explore` | `build` | `contribute`. **scope:** `sketch` | `project` | `major`. **target_level:** what the brief aims at (a first sketch in a new field: 1.5–2.5).

**works[].fields:** `{slug: "primary" | "secondary"}`. Exactly one primary. List a field only if the viva will ask about it. Active hours count fully toward the primary field and at half weight toward secondary fields (Velocity only).

**works[].artifact[]:** `label`, and `url` (public link) or `path` (relative to the record folder), plus `digest` from `studium.py digest`. Both kinds are linked from the diploma.

**works[].trail:** a summary only; the prompts go in `trail.md`. `source` is `claude-code` | `export` | `pasted` | `pasted-timestamped` | `none`. Only `claude-code` and `export` count as measured hours; everything else is self-reported (and labelled so on the diploma).

**works[].world[] and placement world[]:** `tier` (`W1` | `W2` | `W3`), `kind` (`published` | `users` | `customers` | `revenue` | `citations` | `peer-review` | `funding` | `award` | `adoption` | `attestation` | …), `detail`, `url`, `checked`, `date`. Only evidence with `checked: true` **and** a public `url` lifts a cap; the rest is shown as unverified. Placement evidence names its `field`. Engagement counts whatever its tone: two experts publicly critiquing a preprint is W2. Confidential work can be recorded as `kind: "attestation"` (the attestation itself goes in `private/`); it shows on the diploma but doesn't lift caps.

**works[].team** (team works only, see `collaboration.md`):
```json
"team": {
  "id": "T-maya-20270302-bike-lanes",
  "file": "https://github.com/maya/bike-lanes/blob/main/TEAM.md",
  "members": [
    { "handle": "maya",  "roles": ["software", "formal-analysis"], "part": "simulation engine and calibration", "me": true },
    { "handle": "jonas", "roles": ["data-curation", "visualization"], "part": "sensor data and dashboard" }
  ],
  "show_teammates": true
}
```
Exactly one member has `"me": true`. Each teammate keeps the same work in their own record, with the same `team.id`.

**vivas[].kind:**
- `work`: a viva of a work. The work's latest viva is its current one.
- `placement`: an admission interview (`admission.md`). `work` is null; add `claim`, `staircase` per field (`{"<field>": [{"level": 6, "held": true}, …]}` or `{"<field>": {"6": [scores…]}}`), `world` (every item names its `field`), and per-field `adjacent: true` (cap 5.0) or `school: true` (cap 3.0). Needs marks for the work defense and a transcript. A **school placement** has no work defense, so no marks: it counts on the markers' D alone. A placement with `second_marker: "none"` is capped at 5.0.
- `recall`: a cold re-viva at least 30 days later. Add `"recalls": "V-…"` (the work's current viva) and an Understanding mark; `reconcile` sets `result` to `retained` or `faded`.
- `corrections`: the follow-up after "sustained with corrections", dated after it. Add `"corrects": "V-…"` and `"questions": [{"q": "…", "mark": n}, …]`; `reconcile` sets `result` (`passed` when all 3 are at 2+). If the fixed artifact changed, add a new `artifact` entry with its digest and `"corrects": "V-…"`.
- `regrade`: a re-marking of a stored transcript by a **different, newer** model. Add `"regrades": "V-…"`, `batch`, `examiner.model`, fresh `marks` and `levels`, and its own report as `transcript`. It inherits the original's staircase and head. The latest regrade replaces the original in the computation; the original stays in the file.

**vivas[].marks:** `examiner`, `second` (and optionally `third`): each the five marks, 0–4 in steps of 0.5, all five present. `final` is written by `reconcile`. If one marker's marks are incomplete, the viva doesn't count; the script never falls back to the other marker silently.

**vivas[].levels:** `{slug: {"examiner": n, "second": n, "D": n, "head": n, "why": "…", "branches": {"<branch>": {"examiner": n, "second": n, "why": "…"}}}}`. Per-marker D before any cap, in steps of 0.5; `head` is the staircase head (the script also derives it from the recorded `staircase` and uses the lower); `D` is written by `reconcile`. Only fields listed on the work. A branch counts at most 2 levels above its field's D.

**vivas[].answers:** how the learner answered: `dictated` (spoken into the message box; the default), `typed` (counts the same), or `voice` (a voice call, experimental: a voice layer relays the answers, so the transcript may not be verbatim).

**vivas[].second_marker:** `subagent` | `self-reread` (counts as single-marked) | `peer:<handle>` | `none`. **second_reply:** the second marker's whole JSON reply (citations, flags, comment), kept for the record. A **human peer** as third marker adds `marks.third`, `levels.<field>.third` and `peer: {"handle", "field", "field_level", "comment"}`; without a `peer` block, third marks are ignored. Peer marking shows on the diploma as self-reported.

**vivas[].flags:** see the flags table in `viva.md`. Markers' flags stay; the script recomputes its own (`review`, `rapport-drift`, `single-marked`) on every `reconcile`.

**works[].artifact[]:** `{"label", "path" | "url", "digest", "public"}`. Paths are relative to the record folder. `"public": false` keeps an artifact off the diploma (it's still in the packet the markers read). Set it for anything from an employer, patients or clients unless the learner is sure.

**vivas[].note / excerpt:** shown on the diploma only with the learner's consent: `note_public: true`, `excerpt.approved: true`.

**learner.public_url / contact:** optional. `public_url` is where the diploma is hosted (adds share buttons and a link preview image); `contact` (an `https://` or `mailto:` link) appears under the open questions so collaborators can get in touch.

**learner.examined[]:** vivas this learner peer-marked for others: `{"date", "learner", "field", "viva"}`. Shown as self-reported; never changes levels.

**questions[].status:** `open` (on the map), `active` (a work is answering it), `answered`, `dropped`. **public:** `true` lists it on the diploma, inviting collaborators. **wildcard:** `true` for the matriculation wildcard.

## Portable mode (no persistent files)

In Claude.ai or any chat without a file system that persists between conversations, the learner keeps **one zip of the whole folder**: `studium.py bundle` writes it (leaving out `private/` and dotfiles), `studium.py unbundle <zip>` restores it. Keep the latest zip in the Claude Project's files; at the start of a session, unbundle it, and at the end, bundle again and give the learner the new zip. `record.json` alone isn't enough: transcripts, trails and the work itself live beside it, and `check` needs them. Without Python, follow the rules in `levels.md` and `viva.md` by hand and mark `"computed_by": "llm"`; run the script later on a computer to check.
