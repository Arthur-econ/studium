# Team work: Are hummingbird networks really less nested?

Team id: T-priya-20270506-hummingbird-nestedness
Question: Are hummingbird–plant networks less nested than insect–plant networks once network size, connectance and sampling completeness are accounted for?
Mode / scope: contribute · major          Started: 2027-05-06          Preprint posted: 2027-06-09

Members:
- priya: Conceptualization, Methodology, Software, Formal analysis, Writing (original draft). Part: the network metrics (NODF, connectance, link completeness), both null models, the guild comparison (permutation test and regression), `analysis.py`, and the note's Methods and Results.
- tomas: Conceptualization, Data curation, Investigation, Validation, Writing (review & editing). Part: assembling the 24 visitation networks from the public repository, harmonizing hummingbird and plant names, the sampling-effort metadata, the exclusion rules, and the natural-history reading of the hummingbird results (Discussion).

How we decide: a call every Tuesday; a disagreement goes to whoever owns that part, and is written down in DECISIONS.md with both views.
AI agents used: Claude Code for most of `analysis.py` (Priya) and for name-harmonization scripts (Tomás); Tomás also used Claude.ai for a literature scan.
Teammates shown on each other's diplomas: yes (both agreed 2027-05-06).

World evidence (belongs to the whole team, linked from each member's record):
- W1 · 2027-06-09 · preprint and code posted publicly.
- W2 · 2027-07-12 · public comment by an outside network ecologist (critical: modularity, H2'/d').
- W2 · 2027-07-18 · public comment by a second outside ecologist who reran the code and confirmed the fixed-fixed result.

Simulation note: in this Studium test drive the curated public networks are replaced by a seeded synthetic stand-in (`data/make_standin.py`), because no dataset could be downloaded. Tomás is simulated only as a teammate.
