# Gateway Writing Brief -- Analysis 1.4 Proposed Solution Features
## Step: 03 (revised)
## Agent: gateway

---

SECTION: Analysis -- 1.4 Proposed Solution Features

OUTCOME: This section should show that Alejandro has drawn together everything from his problem research, stakeholder interviews, and existing solutions investigation, and arrived at a clear set of features his tool would need. The reader should come away understanding that these features are not a wish list -- they are the logical conclusions of the evidence gathered across 1.1-1.3. By the end, the examiner should see a coherent picture of WHAT the solution does and WHY each part matters, without any detail about HOW it will be built. The solution type itself should feel like it EMERGES mid-paragraph, not arrive fully formed in the first sentence.

---

## 1. Structure Guide

### Movement Breakdown

**Movement 1: Bridge and Synthesis (40-60 words)**
Opens from where 1.3 ended. Alejandro sits down and asks: "So what would this tool actually need to do?" He synthesises the key requirements that emerged across all three previous sections, then names the solution type naturally -- not as a reveal, but as the obvious conclusion.

**Movement 2: Core Mechanism -- The Pause-Question-Feedback Loop (90-120 words)**
Three features woven into one paragraph. This is the heart of the tool: pausing videos to ask questions, making those questions test application not just recall, and giving feedback straight away. Each gets a brief "because" connecting it to evidence the reader has already seen.

**Movement 3: Student Control -- The Edpuzzle Problem Solved (50-70 words)**
Two features in one paragraph. The tool works with existing YouTube videos and students choose what to watch -- no teacher setup required. This is the direct answer to Edpuzzle's limitation and Jordan's rejection of anything that "feels like school."

**Movement 4: Sustained Engagement -- What Keeps People Using It (80-110 words)**
Three features in one paragraph. Progress tracking so students can see whether revision is working, treating wrong answers as learning moments not failures, and encouraging session completion. These address the longer-term question of why a student would keep coming back.

**Movement 5: Closing Transition (20-35 words)**
A single sentence or two that opens the door to the next section. Not a summary. A forward look toward defining what success would actually mean.

**Total target: 300-400 words.** This section should feel tighter and more purposeful than 1.1-1.3. Alejandro has done the exploring; now he is drawing conclusions. Less narrative, more "here is what I think."

---

## 2. Feature Content Pool

### The Core Mechanism (Movement 2)

**Feature: Pausing videos to ask questions**
- What: The video stops at set points and a question appears. You cannot continue without engaging.
- Why: Almost everyone Alejandro spoke to described this idea independently. Tyler's "what if it just stopped" captures it. Edpuzzle proved the concept works. Research showed during-video questions beat after-video questions.
- Suggested phrasing direction: Frame as what seven out of nine stakeholders described without prompting. The concept is already validated by Edpuzzle and research -- what is new is making it student-controlled.

**Feature: Questions that test application, not just recall**
- What: Questions ask you to apply what you watched to a new situation, not just repeat a definition.
- Why: All nine stakeholders defined real understanding as the ability to apply knowledge in new contexts. Mia specifically said it is "the application stuff" she struggles with. Seneca locks these kinds of questions behind a paywall. Edpuzzle is mostly limited to multiple choice.
- Suggested phrasing direction: Brief. One sentence for what, one for why. The evidence on this is overwhelming from 1.2 -- just reference it, do not re-argue.

**Feature: Telling you straight away whether you understood**
- What: After answering, the student immediately learns whether they got it right, with guidance when they did not.
- Why: Mia's quote about wanting feedback "during revision, not after" is the emotional anchor. Currently students only discover their gaps at exam time.
- Suggested phrasing direction: Can reference Mia by name. "This is what Mia was describing" or "exactly what Mia meant when she talked about..." -- but do NOT re-quote the full line (already appeared in 1.2 and 1.3). A fragment or reference is enough.

### Student Control (Movement 3)

**Feature: Students choose their own videos**
- What: The student picks which video to watch and which topic to revise. No teacher has to set anything up.
- Why: This is the direct answer to Edpuzzle's biggest limitation. A student revising at 9pm cannot wait for a teacher. Jordan would never use something that feels teacher-controlled.
- Suggested phrasing direction: Frame as the Edpuzzle lesson learned. Edpuzzle proved the concept but proved it has to be student-controlled.

**Feature: Works with existing videos (YouTube etc.)**
- What: The tool adds value to videos students are already using, rather than needing its own content library.
- Why: Freesciencelessons has 900K subscribers and 203M views. Students already have their preferred channels. A tool that requires creating new video content from scratch would be dead on arrival.
- Suggested phrasing direction: Can pair with the previous feature in one sentence. "Students choose their own videos from the channels they already use" covers both features implicitly.

### Sustained Engagement (Movement 4)

**Feature: Showing you how your understanding builds over time**
- What: The system shows the student where they are strong, where they need work, and how their understanding is developing across sessions.
- Why: Students currently have no way of knowing whether revision is working until the exam. Mia's feedback gap. Also addresses Aisha's specific need -- knowing when she has done enough on a topic and can move on.
- Suggested phrasing direction: The Aisha angle is unexpected and worth including briefly -- a high achiever needing to know when to STOP is a non-obvious finding that signals genuine investigation.
- **WHAT/HOW boundary warning:** Say WHAT the student sees (their performance over time, areas of strength and weakness). Do NOT describe HOW progress is calculated, HOW "sufficiently understood" is determined, or HOW the system decides when a topic is mastered. The mechanism is a Design question.

**Feature: Treating wrong answers as learning, not failure**
- What: Getting a question wrong leads to explanation and guidance, not penalties or negative messages.
- Why: Mrs. Patterson said learning requires discomfort. Jordan said anything punitive would make him stop. Both are right. The challenge has to be real but the response to mistakes has to be supportive.
- Suggested phrasing direction: This is where the Patterson-Jordan tension naturally resolves. Do NOT call it the "Patterson-Jordan tension" -- just show Alejandro remembering what both of them said and finding the balance. One brief sentence.

**Feature: Encouraging you to finish what you started**
- What: The system helps students commit to completing a session rather than abandoning it partway through.
- Why: Tyler explicitly asked for something that stops him taking the easy route. The distraction statistics from 1.1 (smartphones, tab-switching) show why this matters. Forest addresses distraction but does not check learning.
- Suggested phrasing direction: Frame as commitment, not control. Tyler WANTS this -- "I will always take the easy route if you let me" was his way of asking for structure. This is NOT surveillance. Avoid any language that sounds like the tool is monitoring or restricting the student. The word "encourage" or "help you commit" works. "Prevent" or "block" does not.
- **WHAT/HOW boundary warning:** Say the system "encourages completion" or "helps you commit to finishing." Do NOT describe the technical mechanism (no "browser focus detection," "tab-switch prevention," "confirmation dialogs"). The user experience intent is Analysis; the implementation is Design.

### Feature Pairing/Merge Option

If the word count runs tight, Features 7 (wrong answers as learning) and 8 (session commitment) can be combined into a single point about keeping students engaged without being punitive. This reduces to 7 features, still comfortably within spec range.

### Tier Classification

**Tier 1 -- Must Include (all 8 features):** Every feature addresses a traceable need. None are optional.

**Tier 2 -- Must Include If Natural:**
- Aisha reference alongside progress tracking (non-obvious stakeholder need = mark-scoring moment that pushes toward 9/9)
- Mrs. Patterson vs Jordan tension alongside wrong-answer handling (shows features respond to competing needs)
- One moment of grounded conviction: "I genuinely think this addresses what came up in my research" or similar (one sentence ONLY -- earned enthusiasm, not a sales pitch)

**Tier 3 -- Exclude from 1.4 (route elsewhere):**
- Adaptive difficulty -- save for 1.7 Limitations / future work
- Spaced repetition integration -- save for 1.7 Limitations / future work
- Implementation details (HOW anything works technically) -- save for Design
- Question authoring mechanism (WHO writes questions, HOW) -- save for Design
- Specific technologies, APIs, frameworks -- save for Design
- UI layout or interface descriptions -- save for Design

---

## 3. Voice and Tone Guidance

### The Emotional Register for 1.4

1.1 was curious. 1.2 was surprised. 1.3 was evaluative, slightly disappointed then energized. 1.4 should be **purposeful and grounded**. Alejandro has done his homework. He is now ready to say what he thinks. The confidence comes from evidence, not from having known all along.

### Solution Emergence Framing

The features must feel discovered, not predetermined. The key technique: the opening paragraph bridges from the gap at the end of 1.3, synthesises requirements, and lets the solution name itself.

**Opening guidance (near-final):**

The first line must follow naturally from 1.3's closing: *"Nothing currently does that for a student watching videos on their own. That's the space I want to focus on."*

The student-writer should aim for something in this territory:

> So knowing that gap exists, I started thinking about what a tool in that space would actually need to do. Going back through everything -- what I found about passive consumption, what came out of the interviews, what is missing from existing tools -- a few things kept coming back as essential.

Then the solution type emerges naturally in the next sentence or two -- something like:

> All of it points toward a tool that pauses videos to check whether you have actually understood what you just watched, and gives you feedback there and then.

This is NOT a sentence to copy. It is the emotional and logical territory. The student-writer should land in this space using their own words.

**Critical framing rules:**
- The solution TYPE (a video pause-and-question tool) should appear ONCE in the opening, then never be re-stated. After that, it is just "the system" or "it."
- Features should feel like elaboration of an idea already named, not like a feature spec being unpacked.
- The word "need" is the student-writer's friend here. "It would need to..." signals requirement derivation. "It will..." signals predetermined spec.

### Quote Budget

**0-2 brief fragments maximum. Reference rather than re-quote.**

Every stakeholder quote worth using in 1.4 has already appeared in 1.2 or 1.3. The student-writer should reference quotes by context ("what Mia described," "Tyler's point about taking the easy route") rather than re-quoting them. At most ONE brief re-quote is acceptable if it is doing new analytical work here -- i.e., being used to justify a specific feature rather than just restating a theme.

Best candidate for the one allowed re-quote: Mia's "during revision, not after" -- because it maps so directly to the immediate feedback feature. But even this could be a reference instead.

### Enthusiasm Calibration

One moment of genuine conviction is allowed. Alejandro has earned the right to feel good about what he has found. Something like "I genuinely think this combination addresses the actual problem" or "what struck me was that these features are not things I came up with -- they came out of the research." More than one such moment would oversell it.

### Casual Connectors to Use

- "So," "But," "The thing is," "What came back again and again was..."
- "Given that..." / "Because..." / "Which is why..."
- "It would need to..." / "The system would have to..."

### Formal Language to Avoid

| Avoid | Why | Use Instead |
|---|---|---|
| "The investigation necessitates..." | Academic register | "Everything pointed toward..." |
| "The proposed solution features..." | Spec-document header | Just describe the features in prose |
| "Gap analysis" | Consultant language | "What's missing from existing tools" |
| "Requirements" (as a noun) | Formal spec language | "What it would need to do" |
| "Stakeholder needs" | Pipeline language | "What people described" / "what kept coming up" |
| "Non-punitive" | Educational psychology | "Not punishing wrong answers" / "treating mistakes as learning" |
| "Session commitment mechanism" | Engineering label | "Something that helps you actually finish" |
| "Student-directed" | UX terminology | "Lets students choose" / "student-controlled" |
| "Metacognitive" | Psychology jargon | "Knowing whether revision is actually working" |
| "Application-based" (as a label) | Assessment terminology | "Questions that test whether you can actually use what you learned" |
| "Intervention" (used clinically) | Research language | "Something that breaks the passive cycle" |
| "Differentiator" | Product positioning | "What makes this different from Edpuzzle" |

---

## 4. Red Lines (Absolute Prohibitions)

The following MUST NOT appear anywhere in the 1.4 output:

1. **Constraint codes**: C1, C2, C3, C4, C5, C6, C7
2. **Gap codes**: G1, G2, G3, G4, G5, G6, G7
3. **Feature codes**: F1, F2, F3, F4, F5, F6, F7, F8
4. **Problem codes**: P1, P3, P4, P5, P6
5. **Product-manager feature names as headers** (e.g., "Automatic Video Pause with Comprehension Questions")
6. **Traceability matrices or coverage tables** -- no feature-to-constraint mapping, no gap coverage verification
7. **"Metacognitive gap"** or any named framework from pipeline analysis
8. **"Patterson-Jordan tension"** -- describe the tension naturally, do not name it
9. **Implementation details** -- no mention of APIs, databases, algorithms, browser detection, or any HOW
10. **Excluded features** -- adaptive difficulty and spaced repetition belong in 1.7 Limitations, not here
11. **Formal decomposition language** -- "I decomposed the features into three clusters" or "I performed abstraction to identify..."
12. **Self-referential section numbering** -- "As I identified in section 1.2..." (instead: "From the interviews..." or "When I looked at existing tools...")
13. **"Shall" language** -- "The system shall..." belongs in success criteria (1.6), not here
14. **Bullet-point or numbered feature lists** -- features should flow in prose paragraphs, not as a numbered spec
15. **Traceability language** -- "maps to," "addresses constraint," "traces back to"

---

## 5. Mark Opportunities

### What This Section Needs to Demonstrate (OCR Band 3, 7-9 marks for Analysis overall)

**Band 3 descriptor**: "A clear description of the proposed solution's features, with justification for why these features address the identified problem."

### What Pushes from 7-8 to 9/9

1. **Complete traceability (invisible to the reader but felt by the examiner)**: Every feature connects back to something specific from 1.1, 1.2, or 1.3. The examiner should be able to mentally draw lines from features to earlier evidence without being shown a table. This happens through brief "because" clauses -- "because Edpuzzle showed this works but only when a teacher sets it up" is enough.

2. **Solution emergence feels genuine**: The opening paragraph bridges from 1.3's gap identification and the features feel like conclusions drawn from evidence, not a predetermined spec. This is the single biggest mark differentiator. A moderator who reads 1.1-1.4 in sequence should feel that the solution was discovered through the investigation, not that the investigation was staged to justify a pre-existing idea.

3. **Natural decomposition (computational thinking)**: Grouping the 8 features into three functional clusters (core mechanism, student control, sustained engagement) demonstrates decomposition without labelling it. The examiner sees a student who naturally organises complex requirements into logical groups. This is more impressive than a flat list.

4. **Non-obvious stakeholder coverage**: Mentioning Aisha's need to know when to STOP studying a topic (alongside progress tracking) shows the investigation revealed unexpected needs. Moderators reward evidence that the student genuinely listened to stakeholders rather than hearing what they expected.

5. **WHAT/HOW discipline**: Features are described purely in terms of what the system needs to do, never how it will do it technically. This shows understanding of the Analysis/Design boundary and demonstrates analytical maturity.

6. **Scope awareness through omission**: By including exactly 8 achievable features and not mentioning adaptive difficulty or spaced repetition, the section implicitly shows good scope judgment. The explicit acknowledgment of scope limits belongs in 1.7 -- here it is shown through what IS included being realistic.

### Computational Thinking Signals to Embed Naturally

- **Decomposition**: The three-cluster grouping IS decomposition. The student-writer just needs to group features by function in natural paragraphs. The examiner will recognise it.
- **Abstraction**: Moving from specific stakeholder quotes to general requirements IS abstraction. "Almost everyone described this" abstracts from individual voices to a pattern.
- **Pattern recognition**: Noticing that multiple gaps from 1.3 all point to the same solution type IS pattern recognition. The opening synthesis paragraph demonstrates this.

These should NOT be labelled. They should be visible in the structure and reasoning.

---

## 6. Continuity Notes

### How 1.3 Ended (Exact Closing)

> "What struck me when I laid everything out was that no single tool covers all of these. The video platforms have the content but don't check whether you're learning. The active recall tools test you but exist in a completely separate workflow from video. Edpuzzle is the only one that combines video with forced engagement, but it only works in teacher-controlled classrooms -- a student revising independently can't use it. The gap is exactly what Mia described: 'I wish there was something that told me during revision, not after, that I haven't actually understood it yet.' Nothing currently does that for a student watching videos on their own. That's the space I want to focus on."

The final sentence -- "That's the space I want to focus on" -- is the launchpad. 1.4 opens by picking up from this exact point.

### Voice Patterns from 1.1-1.3 That Must Continue

- **First person throughout**: "I," "my," "what I found," "what struck me"
- **Stakeholders by name**: "Mia," "Tyler," "Mrs. Patterson" -- never "Stakeholder A" or "the struggling students"
- **Casual connectors opening sentences**: "So," "But," "What struck me," "The thing is"
- **"Because" justifications mid-sentence**: Not formal citation -- just natural reasoning. "...because that's what students are already using"
- **Occasional self-correction or qualification**: "I think," "most of," "probably," "it felt like"
- **Tying back to personal experience**: Can be lighter in 1.4 but should not vanish entirely

### Stakeholder References Already Used (Avoid Over-Repetition)

The following quotes have already appeared in the final outputs for 1.1-1.3. In 1.4, REFERENCE them by context rather than re-quoting:

| Quote | Used In | 1.4 Treatment |
|---|---|---|
| Tyler: "What if it just... stopped?" | 1.2, 1.3 | Reference: "Tyler's idea" or "what Tyler described" |
| Tyler: "I will always take the easy route if you let me" | 1.2, 1.3 | Reference: "Tyler's point about taking the easy route" |
| Mia: "I wish there was something that told me during revision, not after" | 1.2, 1.3 | Reference or one brief fragment: "Mia's point about feedback during revision, not after" |
| Mia: "It's the application stuff I struggle with" | 1.2 | Reference: "what Mia described about application" |
| Mrs. Patterson: "confuse familiarity with understanding" | 1.2 | Reference: "the familiarity-understanding problem Mrs. Patterson described" |
| Mrs. Patterson: "learning requires discomfort" | 1.2 | Reference: "Mrs. Patterson's point about discomfort" |
| Jordan: "Nobody uses them because they all feel like school" | 1.2 | Reference: "Jordan's concern about things feeling like school" |
| Mr. Chen: "seductive" (about videos) | 1.2 | Unlikely needed in 1.4 |

**Rule of thumb**: If a quote appeared in two previous sections, it should only be referenced in 1.4, never fully re-quoted. One fresh fragment at most across the whole section.

### Section Length Context

| Section | Final Word Count | Character |
|---|---|---|
| 1.1 | ~480 words | Narrative, personal, research-backed |
| 1.2 | ~770 words | Longest, most quote-dense, thematic |
| 1.3 | ~660 words | Investigative, evaluative, table included |
| 1.4 | Target 300-400 words | Tightest, most purposeful, conclusion-drawing |

1.4 being the shortest section is natural and appropriate. Alejandro has done the work; now he is being direct. This contrast in length signals analytical maturity -- knowing when to elaborate and when to be concise.

---

## 7. Spec Reminders

- OCR A-Level CS NEA Band 3 Analysis: "thorough investigation and analysis, clearly identifying the problem and for whom"
- Features must be described as WHAT the system does, never HOW it does it technically
- 6-10 features with justification is the target range (8 proposed, with merge option to 7)
- Each feature should be testable (will become success criteria in 1.6)
- The word budget is 300-500 words -- this is a concise, purposeful section, not a narrative
- Features should demonstrate they emerged from investigation, not from a starting premise
- No implementation details belong in Analysis -- all HOW goes to Design

---

## 8. Quality Checklist (for student-writer self-verification)

Before considering 1.4 complete, verify:
- [ ] Opening sentence bridges naturally from 1.3's closing line
- [ ] Solution type emerges from requirements, not announced up front
- [ ] All 8 features are described in plain language (no formal feature names)
- [ ] Every feature has a brief "because" connecting to 1.1-1.3 evidence
- [ ] Features are grouped in prose paragraphs (3 groups), not a numbered list
- [ ] No implementation details (WHAT only, never HOW)
- [ ] No pipeline scaffolding (no codes, no matrices, no formal feature names)
- [ ] 0-2 quote fragments at most; reference rather than re-quote
- [ ] One moment of grounded conviction, no more
- [ ] Closing sentence opens a door forward, does not summarise
- [ ] Total word count is 300-500
- [ ] Reads as Alejandro drawing conclusions, not as a requirements document

---

## Summary for Student-Writer

Write 1.4 as if explaining to a friend what you have decided your project needs to do and why. You have done all the research. You have talked to people. You have looked at what exists. Now you are saying: "Here is what the tool actually needs to do."

Group the 8 features into three natural paragraphs (the pause-question-feedback core; student control and existing content; progress/wrong-answers/commitment). Each feature gets one or two sentences: what it does and a brief "because" tying it to something from earlier.

The opening is the most important part. Bridge from 1.3's gap. Let the solution emerge from the evidence. Do not announce it like a product launch.

The closing is the least important part. One sentence looking forward to defining success criteria. Then stop.

---

## Status: READY FOR STUDENT-WRITER
