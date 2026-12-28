# Launching Studium

How to get Studium in front of people, in order. Post drafts are in [posts.md](posts.md). The research behind this plan (channel rules, sources, the legal notes) was done on 27 Dec 2026; check each channel's current rules before posting, because they change.

**The hook:** the diploma card. Each learner gets a share image in three sizes (`card.png` 1200×630 for link previews, `card-portrait.png` 1080×1350 for LinkedIn and Instagram feeds, `card-story.png` 1080×1920 for Stories). It leads with who the person is (the profile shape and how they work with AI), shows each field on a school-to-doctorate scale, and carries the open question as an invitation to collaborate. Open questions give people a reason to share that isn't bragging: "looking for someone to work on this with me".

**The visuals:** a 9-slide carousel in `share/carousel/` (one PNG per slide for Instagram, `studium-carousel.pdf` for a LinkedIn document post), the tree of fields in `share/img/` (blank, deep, wide, and one branch zoomed in), and `share/img/og.png`, the site's link preview. The front page https://arthur-econ.github.io/studium/ is the one-minute version to link to. Rebuild all of them with `python3 share/build.py` after changing the map or the examples.

**The ask:** never "check out my project". Always something specific: *defend one thing you built in 15 minutes and post your card*, *attack the viva*, *tell me whether a level like this means anything to you*.

---

## 1. Before anything goes public (now to 3 Jan)

Done on 27 Dec 2026: the repository is public at https://github.com/Arthur-econ/studium, and the site is live at https://arthur-econ.github.io/studium/.

| | Step | Who |
|---|---|---|
| ☑ | Create an empty public repository `studium` on GitHub (no README, no licence; the project already has both) | you, or me in the browser pane with your OK |
| ☑ | Push the project (`git push` over SSH already works on this Mac) | me, with your OK |
| ☑ | Turn on GitHub Pages: repository **Settings → Pages → Deploy from a branch → main / (root)**. The explainer then lives at `https://arthur-econ.github.io/studium/` and the example diplomas under `/examples/…/transcript.html`, with link previews already set up | you |
| ☑ | Add a social preview image: **Settings → General → Social preview**, upload `examples/priya/card.png` (or `card-portrait.png` cropped). Repo links then show the card instead of GitHub's default | you |
| ☑ | Add repository topics: `claude-skills`, `agent-skills`, `claude-code-plugin`, `education`, `learning`, `assessment` | you |
| ☐ | Turn on **Discussions** and pin one post: "Break it, calibrate it, or tell me what confused you" | you |
| ☐ | **Run your own viva** and make your own diploma. Your own card is the best first post, far better than a simulated learner's | you, with the skill |
| ☐ | Ask 5 to 10 people you know (a student, a professional, someone with a PhD, a teacher) to run one viva and tell you what confused them. Real users before strangers | you |
| ☐ | Record a 30 to 45 second screen capture of a viva: the planted false claim being caught is the moment (script in posts.md §7) | you |

## 2. The sequence

| When | What | Notes |
|---|---|---|
| **Week 1 (4–10 Jan)**: soft launch where people can install it in a minute | r/ClaudeCode **weekly showcase thread** · the official Claude Discord · Anthropic's "Share your project" form (claude.com/community) · ClaudeFolio · submit to the **Claude plugin directory** (claude.ai/directory/manage → Submit new → Plugin bundle; needs a paid plan; review takes time, so start early) | Ask for feedback, not reach. Fix what breaks. |
| **Week 2 (11–17 Jan)**: the main wave | Ship v0.2.2 with the week-1 fixes · **Show HN** (one try only) · the same or next day, **LinkedIn** with your own card and an **X thread** | January is the "learn something new this year" moment |
| **Week 3 (18–24 Jan)**: lists and writers | awesome-claude-code (issue form, from 10 Jan when the repo is 14 days old) · travisvn/awesome-claude-skills (needs 10 stars) · heilcheng/awesome-agent-skills ("Education and Teaching") · AgenticSkills submit form · personal emails to 3 to 5 AI-in-education writers · r/edtech **Monday thread** · a standalone r/ClaudeAI post if your account has the karma (100+) | Lists want age and stars; writers want proof that people use it |
| **Weeks 4–6** | Product Hunt (with the hosted site, a gallery of cards and the video) · short videos · "what the first N vivas taught us" | A second wave built on real data and changes |
| **Ongoing** | One story post a week (posts.md §5) · a public changelog naming whose feedback each change came from · calibration calls: "Have a master's? Take a placement interview: does it put you near 7?" | Turns feedback into the "toward a standard" story |

## 3. Channel by channel

| Channel | Why it fits | How | Watch out for |
|---|---|---|---|
| **Claude communities** (r/ClaudeCode, r/ClaudeAI, Claude Discord, Anthropic's form) | Everyone there can install it in a minute | "What I built, how Claude helped, what I learned", plus the viva clip | r/ClaudeCode wants quick shares in the weekly thread; r/ClaudeAI feed posts need 100+ karma and must say how Claude helped. Don't post the same text everywhere on the same day |
| **Claude plugin directory** | The strongest legitimacy signal; one-click install from claude.ai | Developer portal, plugin bundle from the public repo. Answer the data questions accurately: Studium writes local files only, isn't for under-18s | Validation blocks `.DS_Store` files (they're now ignored). The zip in `dist/` gets the version held for human review: before submitting, attach it to a GitHub Release and delete it from the repo |
| **Hacker News** | Engineers, founders, academics; loves debates about credentials | Show HN with a plain title, then a first comment on why and how you built it and what you want critiqued (talking points in posts.md §3) | **HN bans AI-generated and AI-edited posts and comments, so write the post and every reply yourself.** One try only. Answer every comment for the first hours, curious rather than defensive. Expect "university" and "AI grading" pushback; lead with the limits |
| **LinkedIn** | Professionals, career-changers, recruiters: exactly who a diploma speaks to | Your own card posted as an image (portrait size) with a short story; link in the text or a comment | Don't tell people to list it under "Licenses & certifications"; it isn't one |
| **X / Threads** | AI builders, Claude power users | The thread in posts.md §2; put the link in a reply, not the first post | Link posts from non-Premium accounts get almost no reach |
| **AI-in-education writers** | Teachers, researchers, learning designers | One short personal email each with the "oral exams are coming back" angle (template in posts.md §8). Good fits: Philippa Hardman, Columbia's aiX Weekly, the Chronicle's teaching newsletter. The NYU Stern team that ran AI oral exams are people to ask for critique, not to promote to | No mass mailing |
| **Skill lists and directories** | Slow, steady discovery | Neutral one-line description, no emojis | awesome-claude-code accepts only its web issue form, filed by a human; travisvn bans AI-written pull requests. Write these yourself |
| **Short video** | Self-learners, students | The feint moment, then the diploma | Position it as the opposite of the "undetectable AI homework" content that dominates there |
| **Bluesky, Mastodon** | Academics, open-source people | Lead with assessment and "plain files, MIT, no server" | Strong anti-AI sentiment on both; low priority |
| **Product Hunt** | Early adopters | Later, with a hosted site and a card gallery | A bare prompt may be read as a "template", which isn't featured |

## 4. Words: what to say and what never to say

- **The name is Studium.** Studium never claims to be a university. "University" appears only in the framing "rethinking university in the age of AI", never as part of a name or a description of what Studium is. Protected in names in New York, the UK and German states. The marketplace is now called `studium`.
- **Never "degree".** Never claim a level *is* a bachelor's or master's: say "about bachelor's level (EQF 6)" and keep "not an accredited degree" visible. It's on every card and diploma.
- **In German:** "lebendiges Portfolio" or "Nachweis", never "Diplom" (an academic degree there) or "Universität".
- **No certificate styling:** no seals, signatures, Latin or "conferred upon". The current clean style is right.
- **Always say the five example learners are simulated.** Real diplomas (yours first) replace them as soon as there are some.
- **Privacy:** prompt trails and viva transcripts stay local unless the learner chooses otherwise. Never put trail text on a card.
- **18+:** Claude consumer accounts are adults only; don't market to school pupils.
- **If it grows** (a hosted version, an institution using it, money changing hands): the EU AI Act treats AI that assesses learning *in educational institutions* as high-risk from December 2027, and Germany's distance-learning law covers paid remote courses with checks. Get legal advice before any of those. Free and MIT-licensed is outside both.

## 5. What to measure

Stars are vanity. What matters: vivas actually run (ask people to post their card), issues filed with "Break it" or "Calibrate me", open questions that find a collaborator, and placement interviews by people with real degrees (the first calibration data).
