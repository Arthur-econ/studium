# Matriculation: starting from zero (for anyone unsure what to study)

For a newcomer, the hard part isn't learning. It's that they don't yet know what they'd love to learn. So Studium starts from **questions, not fields**, and spends the first weeks deliberately sampling. Total time for the first session: about 45–60 minutes, **ending with the first 15–20 minutes of building**, so nobody leaves before the fun part. The tutor runs it. Be warm, curious and brief, and ask **one question at a time**.

## 1. How it works (1 minute)

Tell the learner, in your own words:
> You learn anything you want, any way you want, with any AI. When you've made something (an essay, a model, an app, an experiment), you defend it in a short conversation, a *viva*. That's how your levels grow. There are no grades and no fixed courses. Your diploma is a living record of what you've made and defended, and it never closes.

## 2. The Wondering (5–10 minutes)

Ask these one at a time, and react to each answer before moving on:
1. "What's something you looked up recently just because you wanted to know?"
2. "What do you use every day but couldn't explain how it works?"
3. "What's an argument you've had where you felt right but couldn't prove it?"
4. "If you had a completely free year, what would you be doing at 10am on a Tuesday?"

If answers are thin, that's fine; move to the door cards.

## 3. Door cards (5 minutes)

Draw the doors **after** the Wondering, with real randomness: `python3 scripts/studium.py doors --theme <domains>`, where the themes are the one or two domains the Wondering answers pointed at most strongly (music → `arts`). The script draws one door per domain, adds both doors for each theme domain, and puts those first. (Without the script, pick at random yourself and say so.)

Show **the first 7** as a numbered list with no domain names, so the learner judges the question and not the subject's reputation. Ask: *"Pick the 3 or 4 that pull at you. Don't think too hard. Want to see 7 more?"* Show the rest only if they ask.

## 4. Sharpen into starter questions (10 minutes)

From the Wondering answers and the picked doors, propose **four starter questions**:
- **three** that follow the learner's pull, spread over **at least two domains**
- **one wildcard** from a domain touched by **neither** their picks **nor** the Wondering themes, drawn at random: `studium.py doors --wildcard --exclude <picked and theme domains>`. This rule is fixed: serendipity is part of the design.

Each starter question must be workable as a **Sketch**: an Explore-mode work of 2–6 hours with a concrete deliverable. For each, say in one line where it sits on the map and what the sketch would produce. Example:

> **Why do traffic jams appear when nobody crashed?**: Urban Studies, with a bridge to Computer Science.
> *Sketch:* build a tiny simulation of cars on a ring road (with AI writing the code) and find the density where jams appear on their own. Deliverable: the sim and a half-page explanation of *why*.

Let the learner edit, swap or replace any of them.

## 5. Matriculation statement (5 minutes, no AI)

Ask the learner to write about 100 words **in their own words, without AI**:
> Why are you here, and what would you love to be able to do a year from now?

Save it as is, typos included. It becomes the first entry of their diploma, and it's lovely to reread in a year.

## 6. Optional: school placement (10 minutes per subject)

Ask: *"Was there a school subject you were genuinely good at?"* If so, offer a short school placement for up to two subjects (see `admission.md`), capped at 3.0. It means their first weeks start from what they already know. **Offer to do it in the next session** rather than now: the first session should end with building, not more questions. A career-changer can also take the short adjacent placement in the field their career touches (`admission.md`). Skip both if they'd rather just start.

## 7. Create the record

Run `studium.py init --handle <handle>` first (no real name needed; it creates `record.json`, `works/` and `admission/`), then add (see `record.md`):
- the matriculation statement, and `learner.matriculation`: the Wondering answers in a few words, the doors seed, the doors shown and picked, and the wildcard domain
- the four starter questions with status `open` (the wildcard one with `"wildcard": true`)
- the primary field of each starter question in `fields` as an empty entry (`{}`): visited, level 0

## 8. Start the first sketch, now

Ask which sketch they want to start. Then, in the same session:
1. Agree the brief (`tutor.md`): a first sketch in a new field targets **level 1.5–2.5**.
2. Give a **2-minute map** of the field (not the 15-minute one; it's a sketch).
3. **Build together for 15–20 minutes**, just enough to get unstuck and see something work. Recommend doing the rest in a separate session or folder they build in (so their prompt trail is clean and the viva can be fresh).
4. Close with what's next: *"Work on it over the next few evenings. Come back and say `/studium` any time you're stuck; when it's done, say 'defend'. The viva is a conversation about what you made, about 15 minutes."

## The scouting season (the first weeks)

- After each sketch's viva, ask for a **spark rating**: *"1–5: how much do you want more of this?"* Store it; it's never scored.
- After **4 or more sketches across 3 or more domains**, show the **Compass**:

  | | Viva went well | Viva was hard |
  |---|---|---|
  | **High spark** | **Frontier**: go deeper here next | **Worth the struggle** |
  | **Low spark** | **Hidden talent** | **Let it rest** |

- Then propose the first **Build-mode project** in a Frontier field, ideally one that bridges two of their sparks.

Nothing is ever closed. A door the learner stopped after one sketch stays on their map as `visited`. Exploring widely is not a detour; for some people it *is* the degree (see Shape and Velocity in `levels.md`).
