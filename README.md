# Studium: rethinking university in the age of AI

**Learn anything with AI. Make real things. Defend them in a short conversation with an AI examiner. Your diploma is a living portfolio of everything you've made and can still explain.**

No courses, no fixed curriculum, no grades. Every field you touch gets a level from **0 to 10** (6 ≈ bachelor's, 7 ≈ master's, 8 ≈ doctorate) with an honest ± uncertainty, and you can go as wide or as deep as you like. Start fresh, or bring your degree and your work and get placed where you actually are.

[![Priya's living diploma: Ecology at master's level, specialising in network ecology; Statistics at bachelor's level](examples/priya/card.png)](examples/priya/transcript.html)

*An example diploma, from one of five simulated test drives: [open Priya's diploma](https://arthur-econ.github.io/studium/examples/priya/transcript.html). See all five in [examples/](examples/).*

**New here? Read [Studium in one minute](https://arthur-econ.github.io/studium/).**

## How it works

1. **Pick a question.** Anything you're curious about, in any field.
2. **Make something.** Learn with any AI, then build a real thing: an analysis, an app, an essay, a business.
3. **Defend it.** A 15-minute conversation with an AI examiner. You answer out loud, by dictating. A second AI marks the transcript blind.
4. **Grow your diploma.** Each field gets a level from 0 to 10, and the diploma never closes.

Every viva ends with *"What question does this open?"* That's your next step.

AI vivas already work in class: [Viva by NYU Stern](https://viva.stern.nyu.edu/) has been used with 2,500+ students at 20+ universities. Studium (not affiliated) goes further: fully run by AI with no teacher, open source, and one record across every field that adapts as you learn.

## The map: go deep or go wide

<p><img src="share/img/tree-deep.png" width="49%" alt="The map of fields as a tree, with a deep learner's path lit: Ecology 7.0 with a network-ecology specialty, Statistics 6.5"> <img src="share/img/tree-wide.png" width="49%" alt="The map of fields as a tree, with a wide learner's path lit: five fields at early levels"></p>

15 domains, 90 fields ([atlas.json](skills/studium/reference/atlas.json)). Each branch is a domain and each leaf a field; a leaf grows as you defend work in it. Left: Priya goes deep. Right: Maya goes wide.

<p><img src="share/img/tree-zoom.png" width="49%" align="right" alt="One branch zoomed in: Life sciences forks into fields, Ecology into branches such as network ecology, and network ecology into Priya's own research questions"></p>

**There's no bottom.** Zoom into one branch and it keeps forking. Fields split into branches you name yourself, like network ecology inside Ecology, and each branch gets its own level. Below that are your own questions. Each answer opens the next, and that's where research starts.

<br clear="right">

→ **The full white paper: [CONCEPT.md](CONCEPT.md)** · the interactive explainer: [explainer.html](https://arthur-econ.github.io/studium/explainer.html)

```
  WONDER → MAKE → DEFEND → RECORD
    ↑                         │
    └── "what question does this open?"
```

- **Progress by making:** sketches, projects, research, products, companies. From level 6 up, the work is real.
- **The viva:** one question at a time, including a planted false claim about your own work for you to catch. *Pass beats bluffing.*
- **Prompts, not hours:** your prompt trail (only your own messages to the AI) is the evidence of how you learned. Time is never credited.
- **The world as examiner:** above master's level you also need users, customers, citations or peer review.
- **Shared work, individual credit:** teams build together (roles from the CRediT vocabulary) and each member defends their own part. Peers can examine each other, and open questions can be published to find collaborators.
- **A profile, not a grade:** Depth, Range, Velocity (how fast you pick up new fields with AI), AI fluency, Shape (Explorer, T-shaped, π-shaped, Comb, …) and a single Index.

> v0.2.1 is an experiment: AI-assessed, self-administered, not an accredited degree. **It's a trial that works on trust:** the viva runs in a chat, nothing stops you from looking things up, and the levels don't mean anything yet. A trustworthy version would need a trained examiner agent that runs the viva as a live spoken conversation. It has been test-driven in two rounds by five simulated learners (a school-leaver, a finance professional, a cheater, a career-changer on Claude.ai and a PhD in a team; see [examples/](examples/)) and attacked by a red team. Try it, break it, fork it.

---

## Try it

Studium is free, MIT-licensed and runs on your own machine: it writes only local files and sends nothing anywhere. It is meant for adults (18+), and it is an open experiment, not an accredited degree.

### Option 1: Claude Code (recommended: your record and prompt trail stay on your machine)

```bash
git clone https://github.com/Arthur-econ/studium.git
```

```bash
cp -r studium/skills/studium ~/.claude/skills/studium
```

Then in any Claude Code session:

```
/studium
```

Or install it as a plugin from this repo:

```
/plugin marketplace add Arthur-econ/studium
/plugin install studium@studium
```

Then run `/studium:studium`, or just say *"I want to start Studium"*.

Or with the cross-agent skills installer (Claude Code, Codex, Cursor and others):

```bash
npx skills add Arthur-econ/studium
```

### Option 2: Claude.ai or the Claude desktop app

1. Use the ready-made zip in [dist/studium-skill-0.2.1.zip](dist/studium-skill-0.2.1.zip), or zip the folder `skills/studium` yourself (the folder itself at the root of the zip).
2. In Claude, open **Customize → Skills** (on newer versions **Plugins → Add → Upload**) and upload the zip. Code execution ("Create and edit files") must be on.
3. Start a chat: *"Start Studium."* At the end of each session Claude gives you your whole record as one zip (`studium.py bundle`); keep the latest zip in a Project and it's unpacked at the start of the next session. Keep each work's chats in their own Project too: that makes the prompt trail easy to extract.

### Option 3: Any AI (ChatGPT, Gemini, …)

Paste [portable/STUDIUM_PROMPT.md](portable/STUDIUM_PROMPT.md) into a new chat or a project's instructions.

---

## What you'll do in the first hour

1. **Start:** *"Are you starting fresh, or bringing experience?"*
2. **Fresh:** answer four curiosity questions, pick from seven door questions, and get four starter sketches (one is a wildcard from somewhere you'd never have looked). Write 100 words on why you're here, then start building your first sketch.
   **Experienced:** a placement interview per field: a defense of your best work and a staircase of cold questions, with your specialty placed as its own branch.
3. **Make** your first sketch with AI (2–6 hours).
4. **`/studium defend`**: a ~15-minute viva, ideally in a fresh session, with your answers dictated (`/voice`, the app's microphone or your computer's dictation). A blind second marker reads the transcript and your work, the script reconciles the marks and seals the viva, and you get a short debrief, your first levels, and three next-step cards: **Deepen / Bridge / Wander**.
5. **`/studium diploma`**: your living diploma as a web page you can share, plus a share image (`card.png`) for posts and link previews.

## What's in this repo

| Path | What |
|---|---|
| [CONCEPT.md](CONCEPT.md) | The full concept: principles, levels, viva, scoring, diploma, limits, roadmap |
| [index.html](index.html) | Studium in one minute: the short, visual front page ([live](https://arthur-econ.github.io/studium/)) |
| [explainer.html](explainer.html) | The in-depth explainer, with an interactive level scale ([live](https://arthur-econ.github.io/studium/explainer.html)) |
| [skills/studium/SKILL.md](skills/studium/SKILL.md) | The skill itself |
| [skills/studium/reference/](skills/studium/reference/) | Levels, viva protocol and rubric, Atlas of fields, onboarding, placement, tutor guide, record format |
| [skills/studium/scripts/studium.py](skills/studium/scripts/studium.py) | Reconciliation and sealing, levels, checks, diploma rendering, viva and placement packets, door draws, prompt-trail extraction from Claude Code, chat exports or pasted text, record bundles for chat apps (Python 3, no dependencies) |
| [portable/STUDIUM_PROMPT.md](portable/STUDIUM_PROMPT.md) | One prompt for any AI |
| [examples/](examples/) | Simulated learners' records and diplomas from the test drives |
| [design/](design/) | Research brief, three competing design versions, test-drive reports |
| `.claude-plugin/` | Plugin and marketplace manifests |
| [dist/](dist/) | The skill as one zip, for uploading to Claude.ai or the desktop app |
| [share/](share/) | The launch kit: plan, post drafts, a social carousel ([PDF](share/carousel/studium-carousel.pdf)) and the tree graphics. Rebuild them with `python3 share/build.py` |

## Make it yours

Everything is plain Markdown, JSON and one Python file. Change the levels, rewrite the rubric, add fields to the Atlas, translate it, give the examiner a different personality. If you improve something others would want (a better door question, a field that's missing, a sharper viva question), send it back as a pull request.

## License

MIT © 2026 Arthur Enders. See [LICENSE](LICENSE).
