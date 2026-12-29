# AI University: Research Brief

*27 Dec 2026, for the design team. Each precedent has a link. **(unverified)** means I could not confirm the claim from a primary or reliable source. Sources are summarized in my own words.*

## TL;DR: 10 things to steal

1. **The viva is the centre.** Each milestone ends in an oral defense (Oxbridge). AI-run versions are now cheap: NYU Stern graded them for under $1 each. Building something no longer proves understanding; explaining it under questioning does.
2. **Scores link to evidence, and there are no grades.** Each credit carries its artifact and the assessor's notes (Mastery Transcript).
3. **Show levels with an uncertainty band.** Glicko-style: wide after a placement interview, narrower with more evidence, wider again after inactivity.
4. **Two lanes** (University of Sydney). Learners use AI freely to learn and build; the viva checks what they understand without it.
5. **Assess AI use as a skill.** Use Anthropic's 4D AI Fluency framework (Delegation, Description, Discernment, Diligence).
6. **Tutor with guardrails on.** Unrestricted GPT *lowered* later exam scores by 17%. A learning-protective prompt mostly removed the harm (Bastani, PNAS 2025).
7. **Use an examiner council.** Several models grade independently, then deliberate. Randomness is drawn in code, and humans audit flagged cases (NYU lessons).
8. **Grade explanations with SOLO and autonomy with Dreyfus; map both to EQF** so outsiders can read the levels.
9. **The map is a graph with a centre and freedom outward** (42's "holy graph"), seeded from ISCED-F. Keep learners at the edge of their abilities (Recurse Center).
10. **Make the portfolio portable.** Use a JSON shape that can later become Open Badges 3.0 / CLR 2.0 verifiable credentials.

---

## 1. Grade-free and mastery-based credentials

- **Mastery Transcript Consortium.** A gradeless high-school transcript accepted by colleges including MIT and Duke. Credits follow school standards and carry work samples and teacher comments. *Steal:* credit = claim + evidence + comment; foundational vs. advanced credits. *Avoid:* making readers dig; give them a one-glance summary. https://mastery.org/what-we-do/ · https://en.wikipedia.org/wiki/Mastery_Transcript_Consortium
- **WGU.** Students move on when they pass a competency assessment (exam, paper or project). A flat fee per six-month term rewards speed. *Steal:* progress by demonstration. *Avoid:* minimum-unit rules that bring back seat time. https://www.wgu.edu/about/competency-based-education.html
- **SNHU College for America.** No courses or credit hours. It used 120 "can-do" competencies, each judged by a rubric on workplace projects, with evidence kept in a portfolio. It was the first program approved for federal aid through direct assessment. *Steal:* can-do statements with public rubrics. https://campustechnology.com/articles/2013/12/18/competency-based-education-at-snhu.aspx · https://www.newamerica.org/insights/its-official-us-department-of-education-approves-first-college-to-ditch-the-credit-hour/
- **Credit for prior learning (CLEP, CAEL portfolios).** Credit by exam, or a reflective narrative plus documentation. Institutions cap the credit and charge fees. *Steal:* the placement path for experienced people. *Avoid:* repeating the "graduation rates 2.5× higher" claim, which is correlational and self-selected. https://www.acenet.edu/Programs-Services/Pages/Credit-Transcripts/Student-Guide-to-Credit-for-Prior-Learning.aspx · https://www.wiche.edu/key-initiatives/recognition-of-learning/credit-by-exam/
- **Open Badges 3.0, CLR 2.0 and Learning & Employment Records.** OB3 (2024) is built on W3C Verifiable Credentials. A CLR bundles many achievements into one record that can be verified as a whole. The T3 Innovation Network promotes LERs for skills-based hiring. *Steal:* the data model (achievement, evidence, alignment, result). https://www.imsglobal.org/spec/ob/v3p0/impl · https://www.imsglobal.org/spec/clr/v2p0/impl/ · https://uschamberfoundation.org/t3-innovation
- **European Qualifications Framework.** Eight levels described by knowledge, skills, and responsibility/autonomy. Level 6 ≈ bachelor's, 7 ≈ master's, 8 ≈ doctorate. *Steal:* autonomy as an explicit axis. https://europass.europa.eu/en/description-eight-eqf-levels
- **MIT Maker Portfolio.** An optional admissions supplement since 2013, explicitly neither necessary nor sufficient. *Steal:* the portfolio adds signal; it is not a gate. https://makezine.com/article/maker-news/mit-welcomes-makers/

## 2. Self-directed and unconventional schools

- **42.** No teachers. Students work through projects on a "holy graph" that radiates from a centre, with unlimited retries. Peers evaluate each other using staff-written scales, and projects earn XP toward levels. A "blackhole" timer removes inactive students **(mechanics partly unverified)**. *Steal:* the radiating map, peer review as learning. *Avoid:* deadline pressure for people who are just exploring. https://42lehavre.fr/en/the-42-method/ · https://haglobah.github.io/Mastering-42/holy_graph/index.html
- **Recurse Center.** A free retreat with no curriculum. Its main self-directive is to work at the edge of your abilities, an idea borrowed from rate-of-perceived-exertion training. *Steal:* ask learners to self-rate difficulty at every check-in. https://www.recurse.com/blog/167-developing-the-self-directives
- **Minerva.** About 80 cross-cutting "Habits of Mind and Foundational Concepts" are assessed across every course. *Steal:* score transferable skills across fields. https://www.amacad.org/publication/daedalus/minerva-intentional-university
- **Alpha School ("2-hour learning").** AI apps teach the academics and human "guides" supervise; tuition runs up to $75k. Fortune reported in Nov 2026 that only 42% of students met the 2× growth goal in both math and reading, and that students worked late to hit targets. *Avoid:* headline speed claims and metric pressure. https://fortune.com/2026/11/14/alpha-school-ai-students-tuition-learning-goals
- **Synthesis (from Ad Astra).** Mixed-age teams play complex strategy games. *Steal:* open-ended problems as milestones. https://thehustle.co/news/meet-synthesis-the-edtech-startup-scaling-elon-musks-ad-astra-school
- **Unschooling.** Peter Gray's survey of 75 grown unschoolers was positive, but the sample is self-selected. https://www.kqed.org/mindshift/37091/how-do-unschoolers-turn-out
- **Ultralearning (Scott Young).** Its first principle is metalearning: map the field before starting. *Steal:* make that the first step in any new field. https://www.shortform.com/blog/ultralearning-principles/
- **Oxbridge tutorial and viva voce.** Students defend their work weekly in groups of one to three; the doctorate ends in an oral defense. The tutorial's reputation rests more on belief than data, and examiners disagree about the viva's reliability. *Steal:* the format, but check its reliability. https://en.wikipedia.org/wiki/Tutorial_system · https://doaj.org/article/76117350ee7d42e8af5be77c789e7fc5
- **OSSU and roadmap.sh.** Free curricula and skill maps on GitHub that anyone can fork. *Steal:* the distribution model (open files, permissive licence, pull requests). https://github.com/ossu/computer-science · https://roadmap.sh

## 3. Progression systems that work as continuous scales

- **Duolingo English Test.** An adaptive score from 10 to 160, mapped to CEFR levels through published concordance studies (e.g., B2 = 100–125), and valid for two years. *Steal:* one number, an external anchor, published calibration, an expiry date. https://blog.englishtest.duolingo.com/duolingo-test-aligned-with-cefr/
- **Kaggle tiers (Novice → Grandmaster).** Medals for results in four separate tracks. There are about 530 Grandmasters among millions of users **(counts indicative)**. *Steal:* tiers earned from a portfolio of results. *Avoid:* tracks driven by upvotes. https://en.wikipedia.org/wiki/Kaggle
- **Elo and Glicko.** Glicko's rating deviation shrinks with evidence and grows with inactivity. Pelánek treats each answer as a student-vs-item match; a 2025 simulation found such Elo estimates can be biased. https://en.wikipedia.org/wiki/Glicko_rating_system · https://www.fi.muni.cz/~xpelanek/publications/CAE-elo.pdf · https://pmc.ncbi.nlm.nih.gov/articles/PMC12784335
- **IRT and knowledge tracing.** IRT models ability against item difficulty; Bayesian knowledge tracing keeps a mastery probability for each sub-skill. *Steal:* the per-sub-skill mastery idea. Full IRT is overkill for v1. https://arxiv.org/pdf/2201.06953
- **Exercism.** Free mentors discuss your code with you instead of marking it. https://en.wikipedia.org/wiki/Exercism
- **Gamification.** Small gains for learning (g≈0.26), weaker for motivation. https://link.springer.com/article/10.1007/s11423-023-10337-7
- **What causes grind and gaming.**
  - Giving XP for volume.
  - Campbell's law: the more weight an indicator carries, the more it gets corrupted.
  - Hint abuse in intelligent tutors, which predicts lower learning (Baker).
  - *Rule:* levels rise only on evidence of understanding, never on hours or project count.
  - https://en.wikipedia.org/wiki/Campbell%27s_law · https://learninganalytics.upenn.edu/ryanbaker/PSCS-gaming-v6.pdf

## 4. Learning science to design around

- **Dreyfus.** Novice → expert, moving from following rules to intuition. https://apps.dtic.mil/sti/pdfs/ADA084551.pdf
- **SOLO.** Prestructural → extended abstract. Best for grading *explanations*: connectedness and transfer show up in conversation. https://www.cuhk.edu.hk/policy/assessment/SOLO-description.pdf
- **Bloom's revised taxonomy.** Use it as a template for viva questions. https://cft.vanderbilt.edu/guides-sub-pages/blooms-taxonomy/
- **Bloom's 2-sigma.** Bloom's 2 SD figure was never fitted to data. VanLehn's median for human tutoring is about 0.79 SD, and meta-analyses find about 0.3–0.4 SD. Don't promise 2 sigma. https://www.educationnext.org/two-sigma-tutoring-separating-science-fiction-from-science-fact/
- **Retrieval practice.** Testing beats restudying at a delay, even though restudying *feels* more effective. The viva is itself a learning event. https://psychology.ecu.edu/wp-content/pv-uploads/sites/216/2019/03/Roediger-Karpicke-2006.pdf
- **Self-explanation and the protégé effect.** Prompting learners to explain improves understanding (Chi 1994). Students also work harder when they teach an agent (Chase 2009). The "Feynman technique" is folk advice built on these effects **(no primary source)**. *Steal:* the learner teaches an AI that plays a confused student. https://education.asu.edu/lcl/publications/chi-m-t-h-de-leeuw-n-chiu-m-h-lavancher-c-1994-eliciting-self-explanations · https://link.springer.com/doi/10.1007/s10956-009-9180-4
- **Zone of proximal development.** What a learner can do with help but not yet alone. Pitch project difficulty there. https://en.wikipedia.org/wiki/Zone_of_proximal_development
- **Desirable difficulties.** Spacing and variation feel harder but help long-term retention. *Steal:* a delayed re-viva weeks after a milestone. https://bjorklab.psych.ucla.edu/wp-content/uploads/sites/13/2016/04/EBjork_RBjork_2011.pdf
- **Transfer.** Far transfer is rare and depends on context. Test it directly with a "now apply it to this new case" question. https://pubmed.ncbi.nlm.nih.gov/12081085/

## 5. Evidence on AI tutoring and AI assessment (2024–2026)

**Tutoring trials**
- **Harvard physics RCT** (Kestin et al., 2025; N=194, crossover). A carefully designed AI tutor beat in-class active learning by about 0.63 SD, in less time. Time on task did **not** correlate with learning. Caveats: pre-written solutions, only two lessons. https://pmc.ncbi.nlm.nih.gov/articles/PMC12179260/
- **World Bank, Nigeria.** A six-week after-school program with supervised GPT-4 use gained about 0.3 SD, and more attendance meant larger gains. https://blogs.worldbank.org/en/education/From-chalkboards-to-chatbots-Transforming-learning-in-Nigeria
- **LearnLM × Eedi (UK).** In an exploratory RCT (N=165), human-supervised AI tutoring matched human tutors, and tutors approved about 95% of AI drafts unchanged. A larger follow-up reportedly moved standardized test scores for neither the AI nor the humans **(per press)**. https://arxiv.org/abs/2512.23633
- **Bastani et al.** (PNAS 2025, about 1,000 students). Once AI access was removed, students who had used unrestricted GPT scored 17% lower; the guardrailed tutor mostly avoided that. https://knowledge.wharton.upenn.edu/article/without-guardrails-generative-ai-can-harm-education
- **A meta-analysis of 133 studies** concludes that the AI's role and the duration of use matter. "Using an LLM" is not a single treatment. https://arxiv.org/abs/2509.22725

**Offloading**
- **MIT, "Your Brain on ChatGPT"** (n=54, with only 18 in the final session). LLM users showed the weakest neural connectivity and struggled to quote their own essays. The sample is small, and the authors warn against hype. https://arxiv.org/abs/2506.08872
- **Microsoft/CMU** (n=319). Trusting AI more went with less critical thinking (correlational). https://www.theregister.com/2025/02/11/microsoft_study_ai_critical_thinking/
- **Anthropic's education report.** Students mostly gave Claude the "create" and "analyze" tasks, which are the ones we want learners to do themselves. https://www.anthropic.com/news/anthropic-education-report-how-university-students-use-claude

**Learning modes.** Claude learning mode (Apr 2025; everyone from Aug 2025), with a Claude Code "Learning" style that leaves TODOs for the learner; ChatGPT Study Mode (Jul 2025); Gemini Guided Learning on LearnLM (Aug 2025). *Implication:* build these behaviours into the skill itself. https://www.engadget.com/ai/anthropic-brings-claudes-learning-mode-to-regular-users-and-devs-170018471.html · https://techcrunch.com/2025/08/06/google-takes-on-chatgpts-study-mode-with-new-guided-learning-tool-in-gemini/

**AI oral exams**
- **NYU Stern** (Ipeirotis & Rizakos, 2026; two cohorts of ~36). A voice agent examined; Claude, Gemini and GPT-5 graded as a council.
  - Gemini was the lenient grader. Deliberation raised perfect agreement from 29% to 74% (α 0.83–0.95).
  - ~70% said it tested real understanding; 63–83% found it more stressful than written exams.
  - The agent asked several questions at once and failed to randomize cases.
  - https://arxiv.org/html/2603.18221
- **Maastricht ACA-Bot.** A speech-based LLM examiner for statistics. https://aclanthology.org/2026.inlg-long.73.pdf
- **Sydney's two-lane model.** Secure assessment validates learning; open assessment allows AI. https://educational-innovation.sydney.edu.au/teaching@sydney/the-sydney-assessment-framework/
- **US colleges are bringing back oral exams.** https://fortune.com/2026/03/25/oral-exams-colleges-anti-ai-teaching-method-gen-z-stare/

**LLM graders**
- **Known judge biases.** Position, verbosity and self-preference biases are documented. https://arxiv.org/abs/2306.05685
- **Essay grading.** Agreement with humans ranges from good to poor, and one higher-ed study found weak consistency even across repeated runs of the same model. Graders also tend to cluster scores in the middle. https://arxiv.org/pdf/2508.02442
- **Prompt injection.** Hidden text inside a submission reliably sways LLM reviewers. https://arxiv.org/abs/2509.10248

**What this means for our examiner**
1. A separate, fresh-context, skeptical examiner. It never inherits the tutor's warmth.
2. Rubrics built on observable behaviour: the SOLO level of the explanation, a new-case transfer question, and finding a flaw planted in the learner's own work.
3. A council, or several independent passes, with a deliberation round.
4. Randomness and caps handled in code.
5. Artifacts treated as untrusted data.
6. No credit for time spent.
7. A right to appeal.

## 6. Who is already doing something similar (2025–2026)

- **London School of Innovation.** Granted UK degree-awarding powers in March 2026. More than 150 AI agents run the school and every student has an AI tutor, but **summative assessment stays human**. https://www.timeshighereducation.com/news/virtual-lecturers-be-overseen-academics-ai-university
- **WGU × Anthropic** (July 2026). Planning an "AI-native" model for learning and credentialing, plus a roughly $8.5M Lilly Endowment grant for AI-assisted assessment of durable skills. https://www.wgu.edu/blog/creating-a-new-blueprint-for-learning-in-an-ai-economy2607.html · https://www.wgu.edu/blog/indiana-lilly-endowment-ai-skills-grant2611.html
- **Keio, UOC, FEU Tech.** Use the "AI-native" label, mostly for branding and partnerships. https://www.keio.ac.jp/en/ai_campus/
- **Credentials and hiring.** OpenAI Certifications (inside Study Mode), LinkedIn verified AI skills (Jan 2026), Provn portfolio hiring. All self-reported claims. https://openai.com/index/expanding-economic-opportunity-with-ai/ · https://fortune.com/2026/01/28/linkedin-ai-skills-verification-profile-skills-mismatch/ · https://www.geekwire.com/2025/seattle-tech-vet-nikesh-parekh-unveils-provn-to-disrupt-how-companies-recruit-ai-talent/
- **Open-source Claude tutor skills.** "Sigma Tutor" is a mastery tutor with about 3.8k stars **(third-party count)**; "teach-me" adds spaced repetition. Neither assesses learners or keeps a portfolio. https://claudeskills.info/skills/sanyuan0704/sanyuan-skills/sigma/ · https://www.skills.sh/citypaul/dotfiles/teach-me

**Added 28 Dec 2026, from a second search:**
- **Viva by NYU Stern.** The NYU oral-exam study is now a free tool (alpha) for any instructor. Students talk through their projects or cases with an AI examiner; three models grade against the instructor's rubric and quote the student for every score; the instructor reviews the grades. It reports 2,500+ students, 50+ instructors and 20+ universities, and a paper in *Communications of the ACM* (Nov 2026). **The closest thing to our viva**, but it is run by a teacher, for one course's exam, and keeps no record across fields. https://viva.stern.nyu.edu/
- **Other AI vivas.** TU Eindhoven's EXAMAI project, and a viva voce simulator for higher education. https://drive.tue.nl/projects/ai-assisted-examination-examai/ · https://arxiv.org/html/2511.05530v1
- **AI University (aiuniversity.ac).** A paid "AI-taught" continuing-education school: an AI professor per subject, one membership across 8 departments without declaring a major, mastery checks at 80%, and assignments graded by two independent AI evaluators. It is built around the company's own industry tools, with courses and departments. **The name "AI University" is taken**, one more reason for Studium. https://aiuniversity.ac/
- **Current University.** A free, AI-run learning site with short courses, AI tutors and a checkable certificate of completion. It says plainly that it is not accredited and gives no degrees or credit, much like our disclaimer. https://currentuniversity.com/
- **Skill-tree and tutor skills.** "Human Skill Tree" packages 33 agent skills as a phased tree of subjects; BloomTutor and skill-tutor keep a learner profile and quizzes. None runs a defended assessment or keeps an evidence record **(features from third-party directories, unverified)**. https://raw.githubusercontent.com/24kchengYe/human-skill-tree/master/README.md · https://skillsllm.com/skill/bloomtutor
- **Hiring agents (the white-paper vision).** Workable's recruiting agent scores every applicant against a role profile, and Workera's Hiring Agent says it verifies what a candidate can do. Neither reads a learner-owned record of defended work. https://resources.workable.com/backstage-at-workable/workable-360-agent/ · https://workera.ai/solutions/talent-acquisition

**How ours differs.** The others offer AI teaching with human assessment (LSI, Alpha), single-skill hiring credentials (LinkedIn, Provn), tutoring with no record (open-source skills), or AI orals that a teacher runs for one course (NYU Viva). None combines an open map of every field, project milestones, an AI viva, per-field scores with uncertainty, and a forkable living portfolio.

## 7. Taxonomies for seeding the map

| Taxonomy | Shape | Fit |
|---|---|---|
| **UNESCO ISCED-F 2013** | 11 broad / 29 narrow / ~80 detailed fields | **Best trunk.** Covers everything people study, including business, law and health. https://ec.europa.eu/eurostat/statistics-explained/index.php/International_Standard_Classification_of_Education_(ISCED) |
| **OECD FORD (Frascati 2015)** | 6 major fields, ~40 sub-fields **(count unverified)** | Research-oriented and thin on applied fields. Good for deep research leaves. https://unstats.un.org/unsd/classifications/Family/Detail/1039 |
| **arXiv** | 8 groups, ~150 categories | Quantitative fields only. Ideal leaves for specialists (e.g., q-fin). https://arxiv.org/category_taxonomy |

**Proposed 14 domains**, regrouped from ISCED-F:
1. Arts & Design
2. Humanities
3. Languages & Literature
4. Social & Behavioural Sciences
5. Media & Information
6. Business, Finance & Law
7. Life Sciences
8. Earth & Environment
9. Physical Sciences
10. Mathematics & Statistics
11. Computing & AI
12. Engineering & Making
13. Health & Medicine
14. Education & Learning

On top of these sits a cross-cutting **Learning to Learn & AI Fluency** track, which replaces ISCED's "00 Generic". Sub-fields come from ISCED's narrow fields, and the deepest research leaves come from FORD or arXiv.

---

## Risks and pitfalls

- **Gaming and Goodhart's law.** Tiny projects, scripted viva answers, AI-written artifacts, injected prompts. *Mitigations:* evidence-only level rises, diminishing returns, new-case questions, delayed re-vivas.
- **Grader bias and drift.** Models differ in leniency, cluster scores in the middle, and reward polish. They plausibly favour fluent English speakers **(unverified here)**, and upgrading the model shifts scores. *Mitigations:* record the model and rubric version, use councils, recalibrate on anchor transcripts (like DET's concordance studies).
- **Sycophancy.** RLHF pushes models to agree with users, and OpenAI rolled back an overly agreeable GPT-4o in April 2025. A friendly tutor will inflate scores, so the examiner must be separate and skeptical. https://arxiv.org/abs/2310.13548 · https://openai.com/index/expanding-on-sycophancy/
- **Offloading.** Without guardrails, AI can make learning worse. The viva only works as a counterweight if learners know it is coming.
- **Credential trust.** A self-run skill is self-reported, and anyone can edit the JSON. Label v1 "AI-assessed, self-administered"; add a verified tier (proctored viva, signed OB3 badge) later.
- **Stress and equity.** Most NYU students found AI orals more stressful. Offer a text viva, retries, no timers.
- **Privacy and regulation.** Keep transcripts local and let learners choose what to publish. The EU AI Act treats AI that evaluates learning outcomes or assigns education levels as **high-risk**. The 2026 Digital Omnibus deal pushes those obligations to Dec 2027 **(final adoption unverified; not legal advice)**. This becomes relevant once the project is run as an institution. https://www.gibsondunn.com/eu-ai-act-omnibus-agreement

## Positioning: what's genuinely new

**Not new**, and we should credit the precedents: AI tutoring, competency-based progression, gradeless transcripts, portfolios, AI oral exams, skill maps.

**Genuinely new, as far as I found:**
1. **The AI viva as the single assessment unit across every field.** Existing AI oral exams each cover one course.
2. **AI collaboration graded as a skill** (4D), rather than banned. Anthropic's 2026 AI Fluency Index found that discernment (critically checking output) drops when Claude produces finished artifacts. That behaviour is exactly what the viva should probe. https://www.anthropic.com/ai-fluency · https://www.anthropic.com/research/AI-fluency-index
3. **Breadth as a credential.** Kaggle, 42 and competency-based schools measure depth in one domain. A *learning-velocity* score (levels gained per month in a newly entered field) would certify the fast-learning generalist. I found nothing like it.
4. **One continuous scale with honest uncertainty**, so a school-leaver and a PhD sit on the same map.
5. **The university as forkable files.** Prompt, rubric and JSON portfolio, improving as the underlying models improve.

## Suggested level anchors (0–10, continuous, per field)

| Level | Looks like | EQF | Degree ref. | Dreyfus | SOLO (in viva) |
|---|---|---|---|---|---|
| 0 | No exposure | — | — | — | Prestructural |
| 1 | Knows what the field asks and its branches | 1–2 | Early secondary | Novice | Unistructural |
| 2 | Core vocabulary; finishes guided mini-projects | 3 | Upper secondary | Novice | Uni → multi |
| 3 | Small projects with help | 4 | School-leaving | Adv. beginner | Multistructural |
| 4 | Independent projects on standard problems | 5 | First year / short-cycle | Adv. beginner → competent | Multi → relational |
| 5 | Plans and justifies own approach; catches errors | 6 | Mid bachelor's | Competent | Relational |
| 6 | Integrates the field; non-routine problems | 6 | Bachelor's | Competent → proficient | Relational |
| 7 | Critical command of literature; original analysis | 7 | Master's | Proficient | Relational → ext. abstract |
| 8 | New results with light supervision | 7–8 | PhD candidate | Proficient → expert | Extended abstract |
| 9 | Peer-recognized original contributions | 8 | Doctorate | Expert | Extended abstract |
| 10 | Creates frameworks others adopt | beyond 8 | Field leader | Mastery (Dreyfus' later 6th stage) | Extended abstract, generative |

**Reasoning**
- **Why 10 levels instead of EQF's 8:** finer resolution between levels 3 and 7, where most learners will spend their time.
- **Three anchors, three jobs:**
  - SOLO grades the *explanation*, the thing the examiner can observe directly.
  - Dreyfus grades the *autonomy* the project shows, including how much AI scaffolding it needed.
  - EQF and degree labels exist only so outsiders can read the levels.
- **Levels 9–10 need outside evidence** (publications, peer recognition). An AI viva alone should not award them.
- **Every level carries an uncertainty band**, e.g. "6.2 ± 0.7". Placement interviews start wide.
- **The overall "education score" should be a profile, not a sum.** A sum rewards grinding through many shallow fields. The profile has four parts:
  - depth: highest level reached in any field
  - breadth: number of fields at level 3 or above
  - velocity: how fast the learner climbs in new fields
  - AI fluency: the 4D score
