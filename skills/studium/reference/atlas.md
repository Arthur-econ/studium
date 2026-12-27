# The Atlas: the seed map of fields

The Atlas is the shared starting map. Every learner's own map grows on top of it from their questions and works. It is a **graph, not a curriculum**: nothing here is a prerequisite and nothing is required. It only gives fields consistent names, so that "Finance 5.2" means the same thing across learners and forks.

Structure: **Domain → Field → Branch → (the learner's questions)**

- **Domains** (14, fixed): broad areas, regrouped from UNESCO ISCED-F 2013.
- **Fields** (~85, seeded): the unit that carries a level. When a learner says "my level in Finance", this is it.
- **Branches** (open): concentrations inside a field. The tutor creates them as needed, e.g. `finance/climate-transition-risk`. Branches show *where* in a field someone went deep; they don't carry separate levels.
- **Questions**: the living layer. Every work starts as a question in the learner's own words, and the tutor places it on 1–3 fields.

Slugs are `domain/field` and `field/branch`, lowercase with hyphens. Always reuse an existing slug when one fits. If nothing fits, create a field under the closest domain and mark it `"custom": true` in the record. If you fork Studium and add fields that others would use, send them upstream.

There is also one cross-cutting track, **Learning & AI Craft** (`craft/*`). It isn't studied on its own. Every viva feeds it through the AI-fluency dimension.

---

## 1. Arts & Design (`arts`)
Fields: `visual-art` · `design` (graphic, product, UX) · `architecture` · `music` · `film-and-animation` · `performing-arts` · `games-and-interactive`
Door questions:
- Why does a horror film's soundtrack scare you even with your eyes closed?
- What makes a logo instantly recognisable from three lines?

## 2. Humanities (`humanities`)
Fields: `history` · `philosophy` · `religion-and-myth` · `archaeology` · `ethics` · `history-of-ideas`
Door questions:
- Was the fall of Rome a fall at all, or just a change of management?
- If a perfect copy of you woke up tomorrow, which one would be you?

## 3. Languages & Literature (`letters`)
Fields: `literature` · `creative-writing` · `linguistics` · `translation` · `rhetoric` · `specific-language` (name the language as the branch, e.g. `specific-language/japanese`)
Door questions:
- Why does a sad song or a tragic novel feel *good*?
- How did "literally" end up meaning "figuratively", and who decides?

## 4. Social & Behavioural Sciences (`social`)
Fields: `psychology` · `sociology` · `political-science` · `anthropology` · `geography` · `urban-studies` · `cognitive-science`
Door questions:
- Why do traffic jams appear when nobody crashed?
- Why do smart people believe obviously false things?

## 5. Media & Information (`media`)
Fields: `journalism` · `communication` · `information-science` · `digital-culture` · `marketing-and-attention`
Door questions:
- How does a video with no famous people get 50 million views?
- Why does every news site's homepage look the same?

## 6. Business, Finance & Law (`business`)
Fields: `economics` · `finance` · `accounting` · `entrepreneurship` · `management-and-strategy` · `law` · `public-policy`
Door questions:
- Why does €1,000 saved at 20 beat €3,000 saved at 40?
- Why does the same flight cost a different amount every hour?

## 7. Life Sciences (`life`)
Fields: `biology` · `genetics` · `ecology` · `neuroscience` · `microbiology` · `evolution` · `biochemistry`
Door questions:
- Why do we need to sleep at all?
- How can two siblings with the same parents look nothing alike?

## 8. Earth & Environment (`earth`)
Fields: `climate-science` · `geology` · `oceanography` · `environmental-science` · `energy-systems` · `agriculture-and-food`
Door questions:
- If CO₂ is only 0.04% of the air, how can it heat the whole planet?
- Why is there a desert right next to the wettest places on Earth?

## 9. Physical Sciences (`physical`)
Fields: `physics` · `chemistry` · `astronomy` · `materials-science` · `quantum` · `planetary-science`
Door questions:
- Why is the night sky dark if there are billions of stars?
- Why does ice float when almost every other solid sinks in its own liquid?

## 10. Mathematics & Statistics (`math`)
Fields: `pure-mathematics` · `applied-mathematics` · `statistics` · `probability` · `logic-and-foundations` · `operations-research`
Door questions:
- Why are there exactly as many even numbers as whole numbers?
- How can a poll of 1,000 people predict an election of 50 million?

## 11. Computing & AI (`computing`)
Fields: `software-engineering` · `computer-science` · `artificial-intelligence` · `data-science` · `security` · `systems-and-networks` · `human-computer-interaction`
Door questions:
- How does Spotify know what you'll like before you do?
- How can a message be secret if everyone can see it being sent?

## 12. Engineering & Making (`engineering`)
Fields: `mechanical` · `electrical-and-electronics` · `civil` · `robotics` · `aerospace` · `manufacturing-and-fabrication` · `bioengineering`
Door questions:
- How does a 400-tonne plane stay in the air?
- Why do bridges have to be designed to *move*?

## 13. Health & Medicine (`health`)
Fields: `medicine` · `public-health` · `nutrition` · `pharmacology` · `sports-science` · `mental-health`
Door questions:
- Why does a vaccine given in your arm protect your lungs?
- Why do placebos work even when you *know* they're placebos?

## 14. Education & Learning (`education`)
Fields: `learning-science` · `teaching-and-pedagogy` · `educational-technology` · `curriculum-and-assessment`
Door questions:
- Why do you forget most of what you crammed the night before an exam?
- Can you learn a skill faster by teaching it?

## Cross-cutting: Learning & AI Craft (`craft`)
Fields: `ai-fluency` (directing, questioning and checking AI) · `research-methods` · `metalearning` (how you learn new fields)
These levels aren't earned by dedicated works. They come from the AI-fluency dimension of every viva and from learning velocity across fields.

---

## Placing a question on the map

When a learner brings a question:
1. Pick the **primary field** (where most of the thinking happens) and up to two **secondary fields**.
2. Pick or create a **branch** in the primary field.
3. Tell the learner in one line, e.g. *"That sits in Urban Studies (branch: traffic flow), with a bridge into Computer Science."*
4. Questions that span domains are a feature. Point out the bridge; it's often the most original place to work.
