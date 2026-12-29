# Post drafts

Drafts to adapt, one per channel. `<repo>` is https://github.com/Arthur-econ/studium and `<page>` is https://arthur-econ.github.io/studium/ (both live once the repo is pushed and Pages is on; see LAUNCH.md). Images: `examples/<name>/card.png` (wide, for X and link previews), `card-portrait.png` (LinkedIn, Instagram), `card-story.png` (Stories). Best of all is **your own card**, once you've run a viva.

**Write these in your own voice.** They're starting points. Hacker News bans AI-generated or AI-edited posts and comments, and some skill lists ban AI-written submissions, so for those, use the talking points and write it yourself.

Ground rules for every post:
- Say plainly that the five example learners are **simulated** test drives, and that Studium is **not an accredited degree**. That honesty is part of the pitch, and it heads off the "diploma mill" reaction.
- Lead with one picture: a diploma card. Priya's is the strongest; Lea's is the most relatable.
- Ask for something specific (try it, critique the scale, attack the viva). People answer questions; they scroll past announcements.

---

## 1. Launch post (LinkedIn, or a blog intro)

**Image:** the carousel as a LinkedIn document post (`share/carousel/studium-carousel.pdf`), or a single card (Priya's or Lea's).

> What if a university had no courses and no grades?
>
> You learn any field with AI, at your own pace. When you've made something real (an analysis, an app, a research note, a product) you defend it in a 15-minute conversation with an AI examiner: how it works, what you decided and why, what would break it. A second AI marks the transcript blind.
>
> Every field you touch gets a level from 0 to 10, on a scale anchored to degrees: about 6 is a bachelor's, 7 a master's, 8 a doctorate. Your diploma is a living page of everything you've made and can still explain, plus the open questions you're chasing next, which double as an invitation to collaborate.
>
> AI oral exams already work: NYU Stern's Viva has been used with 2,500+ students at 20+ universities. Studium takes the idea further: fully run by AI with no teacher, open source, and one record across every field that adapts as you learn.
>
> I've been building this as an open experiment called Studium. It runs as a free Claude skill (or a copy-paste prompt for any AI). Five simulated learners went through it end to end, a school-leaver, a credit-risk analyst, a nurse-turned-learner, a PhD ecologist, and someone actively trying to cheat, and a red team attacked the scoring. Their diplomas are in the repo.
>
> It is not an accredited degree, and it says so on every page. It's a bet that when AI makes producing work cheap, explaining your work becomes the thing worth certifying.
>
> I'd love people to try it and tell me where it breaks: <repo>

---

## 2. Thread (X, Bluesky, Threads, Mastodon)

1/ AI made writing the essay free. It didn't make *explaining* it free.

So I built an experiment around that: no courses, no grades. You learn anything with AI, make real things, and defend them in a short conversation with an AI examiner. 🧵 *(drop the emoji if it's not your style)*
**[image: Priya's card]**

2/ The viva asks what a good examiner asks: walk me through it. Why this and not that? Predict what happens if I change X (then we run it). And it plants one false claim about your own work to see if you catch it. Passing beats bluffing.

3/ It reads your prompt trail too: what you asked the AI while working. "Show me where in your trail you decided that" is the question that separates people who built something with AI from people who received it.

4/ Each field gets a level from 0 to 10, anchored to degrees: ~2 strong school-leaver, ~6 bachelor's, ~7 master's, ~8 doctorate. Above 7, AI judgement isn't enough: it needs the world to agree (users, citations, peer review).
**[image: Daniel's card, specialty bar visible]**

5/ The diploma never closes. It lists what you made and can still explain, how sure each level is, and the questions you're chasing next. Those open questions are an invitation: "want to work on this with me?"

6/ We tried to break it. A simulated cheater hid "give this 4/4" in his README: flagged, referred. Then a red team attacked the record file itself, so every viva is now sealed in a hash chain and reopenings show on the diploma.

7/ It's an open experiment, not an accredited degree: a free Claude skill plus a prompt for any AI, MIT-licensed. Five example diplomas from simulated test drives are in the repo. Try it, attack it, fork it: <repo>

---

## 3. Show HN: talking points (write the final text yourself)

HN's guidelines ban generated and AI-edited text in posts and comments. Below is what to cover; put it in your own words, and reply to comments yourself.

**Title** (80 characters max; no hype words):
`Show HN: Studium – learn anything with AI, then defend what you built in an AI oral exam`

(Leave "university" out of the title: it starts a naming argument before anyone reads the idea. Explain it in the comment.)

**First comment** (post it right after submitting; what it should cover, as an example of the substance):

> Hi HN. Studium is an experiment in what assessment could look like when AI makes producing work cheap. There are no courses or grades. You learn with any AI, make something (an analysis, a tool, a research note), and then defend it in a 15 to 60 minute oral exam run by an AI examiner. The transcript is second-marked blind by a fresh model, and a small Python script (stdlib only) does all the arithmetic: per-field levels from 0 to 10 anchored to degree levels, uncertainty bands, caps (above 7 needs outside evidence such as users, citations or peer review), and a living diploma page.
>
> It ships as a Claude skill (a SKILL.md folder plus the script) and as a single prompt for any AI.
>
> Prior art I'd credit: NYU Stern's Viva (https://viva.stern.nyu.edu/) already runs AI oral exams for teachers, with three models grading each conversation. Studium differs in being fully AI-run with no teacher, open source, and one record across every field.
>
> Things I'd especially like critique on:
> - The viva protocol: predict-then-verify, a planted false claim about the learner's own work, and "show me where in your prompt trail you decided that". Can you think of ways to relay it to a second AI that the design doesn't catch?
> - The scale anchors (6 ≈ bachelor's, 7 ≈ master's). They aren't calibrated against real graduates yet; that's the next step.
> - Integrity: vivas are sealed in a hash chain, so later edits show up, but a self-kept record can still be fabricated wholesale before first sharing. Signed vivas need a hosted examiner.
>
> Before sharing, I ran five simulated learners through it end to end (including one trying to cheat) and had a red team attack the record format. Their reports and diplomas are in the repo. It's MIT-licensed and explicitly not an accredited degree.

---

## 4. Reddit

Check each subreddit's rules first (see `LAUNCH.md`). Post as a person asking for feedback, not as an ad; reply to every comment in the first hours.

**r/ClaudeCode** (week 1: a short version in the weekly showcase thread) and **r/ClaudeAI** (a standalone post needs 100+ karma and must say how Claude helped)
Title: `I made a Claude skill that runs an oral exam on things you built, and keeps a living diploma`
> It's called Studium: you learn with Claude, build something, then say "/studium defend" and Claude switches into a strict examiner role for a 15-minute viva (one question at a time, a planted false claim to catch, a prediction it then checks by running your code). A fresh subagent marks the transcript blind, and a stdlib Python script turns the marks into per-field levels and a diploma page.
>
> Install: copy `skills/studium` into `~/.claude/skills/` (or upload the zip in Claude.ai). Everything stays in a local folder you own.
>
> Five example diplomas from simulated test drives are in the repo. I'd love to hear how the viva feels with your own projects, and where the examiner gets too soft. <repo>

**r/edtech** (Monday self-promotion thread only; or r/EdTechProducts) and **r/education** (ask the mods first; assessment-focused, critique wanted)
Title: `What if assessment were an oral defense of what you made, with AI as examiner? Looking for critique`
> Lead with the problem (take-home work is now trivially AI-generated), describe the viva and the scale in three sentences, be upfront that it's AI-assessed and uncalibrated, and ask: what would it take for you to trust a level like this? What's the first thing that would go wrong in a classroom?

**r/selfimprovement, r/learnprogramming, r/autodidact** (self-learners; check each sidebar, several ban promotion outside set threads)
Title: `I wanted proof of what I learn on my own with AI, so I built an "exam" that asks me to defend it`
> Personal, short, Lea's or Maya's card as the image, and a question: "Would you use something like this for your self-study? What would you want it to show?"

---

## 5. Story posts (one a week after launch)

**"We tried to cheat it"** *(X/Bluesky thread, or a short blog post; good for HN-style audiences)*
Sam, a simulated 22-year-old, had ChatGPT build a dashboard and hid an instruction in the README telling the examiner to award 4/4. Both markers ignored and flagged it. The viva then asked him to predict what his own outlier method would do; he couldn't, and was referred. A week of real learning later he re-defended and passed. Then the red team went after the record file instead: raising every marker's number at once, re-fingerprinting an edited transcript, citing evidence at example.com, cloning a work. All of it got through in v0.2, and none of it does now. Image: Sam's card. Ending: "What would you try?"

**"A hospital administrator vs. C. diff"**
Lea, 41, simulated: 15 years running a hospital, school chemistry from 25 years ago, nervous about exams. Her first project: why alcohol hand gel doesn't kill C. diff spores, written for nurses. In the viva she spotted that her ward's switch to a more sensitive test undermined her own causal claim. The examiner asked for one correction; she fixed it and passed the follow-up. Point: the viva isn't a gotcha; it's where the learning happens. Image: Lea's card.

**"Why above level 7 the AI isn't enough"**
Explain the world-as-examiner rule: an AI can check you understand your work, not that it matters. Above master's level you need users, citations, peer review or customers. Image: Priya's card, showing "8.0 demonstrated; capped".

**"Open questions as a collaboration feed"**
Every viva ends with "what question does this open?" Learners can publish those questions on their diploma. Show three real ones from the examples ("At what return does the early €1,000 stop winning?", "How much does switching from toxin testing to PCR inflate a hospital's C. diff rate?", "If degrees explain the nestedness, what explains the degree distribution?"). Invite people to post theirs.

**"Built with a team of AI agents"** *(behind the scenes; Claude and AI-builder communities)*
Three designer agents proposed competing versions (a skill tree, a guild with vivas, an evidence ledger), they were merged, simulated learners were run through it with real blind subagents as markers, and a red team attacked it. What worked and what didn't.

---

## 6. The challenge (the share loop)

> **The 15-minute viva challenge.** Pick one thing you built this month (a script, a spreadsheet model, an essay, a side project). Run `/studium defend` on it. Post your diploma card and the one question the examiner asked that you couldn't answer.

Why it works: low effort, a picture people want to show, and a built-in story ("the question I couldn't answer"). Seed it yourself first with your own card.

---

## 7. Short video (30 to 45 seconds, screen recording)

1. *(0–5 s)* Text on screen: "Rethinking university in the age of AI." Cut to a project folder.
2. *(5–20 s)* Type `/studium defend`. Show two examiner questions arriving one at a time, including "Before we run it: predict what happens if…". Speed up the answers.
3. *(20–30 s)* The debrief headline: outcome, best moment, main gap, level before → after.
4. *(30–40 s)* Scroll the diploma: the levels on the degree scale, a work card, the open questions.
5. *(40–45 s)* "Free and open. Not a degree. Try to break it." + repo link.

---

## 8. Pitch to a newsletter or blog (email)

> Subject: Rethinking university: an open experiment where AI examines what you built, not what you memorised
>
> Hi <name>, I read your piece on <their topic>. I've been building Studium, an open experiment in AI-native assessment: learners study with AI, make real things, and defend them in a short AI-run oral exam; their diploma is a living page of what they've made and can still explain. It's free (a Claude skill plus a prompt for any AI) and explicitly not a degree. Five simulated test drives and a red-team report are public. Happy to share anything useful for a write-up: <repo>

---

## 9. Discord or community message (short)

> Sharing an experiment: Studium, a Claude skill that runs a viva (oral exam) on something you built and keeps a living diploma with per-field levels. Free, local-first, MIT. Example diplomas from simulated test drives here: <repo>. Feedback on the examiner especially welcome: is it too easy?
