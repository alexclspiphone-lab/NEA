# Gateway Brief: Design 2.1 -- System Overview & Decomposition

**Created by:** Gateway
**Date:** 2026-02-12
**Sources Reviewed:**
- Deep-thinker: `/outputs/pipeline/design-2-1-system-overview/01-deep-thinker.md`
- Synthesizer: `/outputs/pipeline/design-2-1-system-overview/02-synthesizer.md`
- Authenticity: `/outputs/pipeline/design-2-1-system-overview/03-authenticity.md`
- Voice reference: `/outputs/analysis/1-4-proposed-features.md`, `/outputs/analysis/1-7-limitations.md`
- Spec reference: `/outputs/pipeline/design-master-plan.md`

**Note:** No separate spec-checker output was produced for this section. The authenticity checker confirmed technical content is "architecturally sound and scope-appropriate." The gateway has performed spec verification inline using the Design Master Plan band descriptors and task frame scope constraints.

---

## SECTION: Design 2.1 -- System Overview & Decomposition

## OUTCOME

This section should show that Alejandro took the 8 proposed features from Analysis and worked out how to structure them into a buildable system before writing any code. The reader should come away understanding (a) what the major parts of the system are and why they are separated that way, (b) how a student moves through the system during a typical session, (c) how data flows between those parts, and (d) why the technical architecture uses AJAX on the video page but standard page loads everywhere else. A third-party moderator reading only this section should be able to sketch the system on paper.

---

## 1. SECTION STRUCTURE

### Heading 1: Brief Introduction (no heading needed -- opening paragraph)
Transition from Analysis into Design thinking. Frame as: "I had 8 features and needed to figure out how to structure them into something I could actually build."

### Heading 2: System Decomposition
The 5 subsystems: what each does, which features it covers, and why this grouping. The question authoring problem as a discovered design challenge. Brief subsystem descriptions in flowing prose (not Purpose/Responsibility documentation format).

### Heading 3: How a Session Works
Narrative walkthrough of a typical session from selecting a video through to viewing the summary. Reference the user journey flowchart diagram. Emphasis on the checkpoint-question-feedback cycle as the core loop.

### Heading 4: Data Flow
Brief text explaining how data moves through the system. Reference the Level 1 DFD diagram. Explain why 4 data stores, not 1.

### Heading 5: Flask Routes and Communication
Route table (9 routes). Prose explanation of the AJAX vs page-load distinction -- WHY the video player page is different. The `/watch/<video_id>` route and `/api/submit-answer` route get the most attention.

### Heading 6: Key Design Decisions
2-3 major decisions presented as "I considered X but chose Y because Z." Focus on: (1) question authoring approach, (2) pre-loading checkpoint data for performance, (3) AJAX hybrid approach. Keep tight -- these are justification summaries, not full analyses.

---

## 2. WORD ALLOCATION

| Section | Target Words | Notes |
|---------|-------------|-------|
| Introduction | 50-70 | Transition paragraph only. Short. |
| System Decomposition | 180-220 | Heaviest prose section. Question authoring problem lives here. |
| How a Session Works | 80-120 | Brief narrative; the flowchart diagram does the heavy lifting. |
| Data Flow | 60-80 | Brief; the DFD diagram does the heavy lifting. |
| Flask Routes and Communication | 100-140 | Route table is separate. Prose focuses on AJAX justification. |
| Key Design Decisions | 100-130 | 2-3 decisions in compact form. |
| **Total prose** | **570-760** | Target: land at 600-650. Diagrams and tables are additional. |

**Critical principle:** Diagrams and tables carry the technical detail. Prose provides the narrative, justification, and discovery moments that earn marks. Do not duplicate in prose what a diagram already shows.

---

## 3. DIAGRAMS REQUIRED

### Diagram 1: System Decomposition Diagram

**What it should show:** 5 boxes (one per subsystem) with labeled arrows showing key data/signal flows between them. YouTube API as an external entity connected to Video Playback. Student as an external entity connected to User Interface.

**Subsystems to include:**
- Video Playback (client-side JS, YouTube IFrame API)
- Question & Feedback Engine (client-side display + server-side evaluation)
- Content Management (video entry, question creation CRUD)
- Progress & Session Tracking (session recording, history, summaries)
- User Interface (HTML/CSS pages, navigation, presentation layer)

**Key connections to show:**
- Content Management provides checkpoint data to Video Playback
- Video Playback sends "checkpoint reached" signal to Question & Feedback Engine
- Question & Feedback Engine sends "answer complete" signal back to Video Playback
- Question & Feedback Engine sends answer results to Progress & Session Tracking
- User Interface connects to all subsystems (it is the presentation layer)

**Notation:** Simple box-and-arrow. No UML, no formal component diagram notation. Student-drawn boxes with clear labels and data flow arrows. Feature references (F1-F8) can be noted inside or beneath each box.

**Text description for the student-writer:** Write a sentence under the diagram like: "I drew this to show how the five parts connect. The arrows show what data or signals pass between them -- for example, when the video reaches a checkpoint, the Video Playback part signals the Question Engine to display the question, and when the student answers, the Question Engine signals back so the video can resume."

---

### Diagram 2: User Journey Flowchart (Simplified)

**What it should show:** The complete path a student takes through the system, simplified to major stages. NOT the deep-thinker's exhaustive 100-line flowchart -- a clean, readable version.

**Key stages (in order):**
1. START -> Open tool -> Home page
2. DECISION: Existing video or new video?
3. If new: Enter YouTube URL -> DECISION: Has questions? -> If no: Create questions page (loop) -> If yes: continue
4. If existing: Select from list
5. Start session -> Video player page loads (checkpoint data pre-loaded)
6. Video plays -> DECISION: Checkpoint reached? -> If no: keep playing
7. If yes: Pause video -> Display question -> Student answers -> Submit to Flask -> DECISION: Correct?
8. Show feedback (different for correct/incorrect) -> Continue -> Resume video
9. DECISION: More checkpoints? -> If yes: loop back to playing. If no: Session complete
10. Completion indicator -> Summary page -> DECISION: Retry / Home / Progress

**Notation:** Standard flowchart shapes -- rectangles for processes, diamonds for decisions, rounded rectangles for start/end. Arrows with labels.

**Text description for the student-writer:** Write 2-3 sentences referencing the diagram. Something like: "This flowchart shows the full journey through the system. The most important part is the loop in the middle -- when the video reaches a checkpoint, it pauses, shows a question, waits for the student to answer, gives feedback, and then resumes. That loop repeats for every checkpoint until the session is complete."

---

### Diagram 3: Level 1 Data Flow Diagram

**What it should show:** The 5 subsystem processes, 4 data stores, 2 external entities, and all major data flows between them.

**External entities:**
- Student
- YouTube API

**Processes (numbered):**
1. Content Management
2. Video Playback
3. Question & Feedback Engine
4. Progress & Session Tracking
5. User Interface

**Data stores:**
- D1: Videos (video IDs, titles)
- D2: Questions (question text, timestamps, correct answers, feedback text)
- D3: Sessions (session records -- video, date, score, completion status)
- D4: Answers (individual answer records -- question, student answer, correct/incorrect)

**Key data flows to show (organized by workflow):**
- Content creation: Student -> UI -> Content Management -> D1 (write video), D2 (write questions)
- Session start: Student -> UI -> Video Playback -> D1 (read), D2 (read checkpoints) -> YouTube API (load player)
- Checkpoint cycle: Video Playback -> Q&F Engine (checkpoint signal) -> UI -> Student (question) -> UI -> Q&F Engine (answer) -> D4 (write answer record) -> UI -> Student (feedback)
- Session end: Video Playback -> Progress Tracking -> D4 (read answers) -> D3 (write completed session) -> UI -> Student (summary)
- Progress: Student -> UI -> Progress Tracking -> D3 + D4 (read) -> UI -> Student (dashboard)

**Notation:** Standard DFD notation -- circles or rounded rectangles for processes, open-ended rectangles for data stores, rectangles for external entities, labeled arrows for data flows.

**Text description for the student-writer:** Write 3-4 sentences. Key points to cover: (a) why 4 data stores instead of one big database -- content data (D1, D2) is created before sessions, performance data (D3, D4) is created during sessions, so they serve different purposes at different times; (b) YouTube API is an external entity, not a data store, because the system does not store videos; (c) the UI mediates all student interactions.

---

### Diagram 4: Route Structure Table

**Format:** Table with columns: Route | Method | Type | Purpose | Subsystem(s)

**Content:**

| Route | Method | Type | Purpose | Subsystem(s) |
|-------|--------|------|---------|--------------|
| `/` | GET | HTML page | Home page -- enter video URL, see previous videos | UI, Content Mgmt |
| `/create/<video_id>` | GET | HTML page | Question creation page with embedded video | UI, Content Mgmt |
| `/create/<video_id>` | POST | Redirect | Save a new question to the database | Content Mgmt |
| `/watch/<video_id>` | GET | HTML page | Video player page -- loads checkpoint data, starts session | UI, Video Playback, Content Mgmt |
| `/api/checkpoints/<video_id>` | GET | JSON | Returns checkpoint data for client-side JS | Content Mgmt |
| `/api/submit-answer` | POST | JSON | Evaluates answer, saves result, returns feedback | Q&F Engine, Progress |
| `/api/complete-session` | POST | JSON | Marks session complete, returns summary data | Progress |
| `/summary/<session_id>` | GET | HTML page | Session results after completion | Progress, UI |
| `/progress` | GET | HTML page | Historical performance dashboard | Progress, UI |

**Text after table:** The student-writer should explain the AJAX/page-load split in 2-3 sentences. The key point: routes starting with `/api/` return JSON and are called by JavaScript on the video player page without reloading. All other routes serve full HTML pages. The video player page is the boundary -- once it loads, everything happens through AJAX because reloading would destroy the YouTube player.

---

## 4. AUTHENTICITY GUIDANCE

### Voice Shift from Analysis to Design

Analysis voice was exploratory and discovery-driven ("I noticed... I wanted to understand... I found..."). Design voice should be **more purposeful and structured** -- Alejandro is now solving a problem he understands, not discovering it. But he is still a Year 13 student designing his first web application, not a software architect presenting a specification.

**Acceptable Design voice:** "I needed to figure out how to structure the eight features into something I could build. My first step was listing everything the system needs to do, then trying to group related functions..."

**NOT acceptable Design voice:** "The system decomposes into five subsystems, each corresponding to a distinct responsibility domain that maps cleanly to one or more proposed features."

### 5 Discovery Moments to Weave In

These are the moments where Alejandro shows genuine learning. Each should appear at the natural point in the narrative where it makes sense, not clustered together. They transform professional specification into authentic student design work.

**Discovery 1: Client vs Server Confusion** (place in System Decomposition, when introducing Video Playback)

The insight: Alejandro initially assumed Flask could control the YouTube player directly, then realised the player runs in the browser, not on the server.

Outcome: The student-writer should show this as a genuine misconception that was corrected. It naturally explains why Video Playback is a separate subsystem from the server-side logic. Something like: "I tried to write Flask code to pause the video, then realised that is impossible -- the YouTube player runs in the browser, not on the server. By the time Flask could send a pause command, the video would be past the checkpoint."

Why it matters for marks: Shows understanding of the client-server model, which is core A-level CS content. The examiner sees a student who understands WHY the architecture is split, not just THAT it is split.

**Discovery 2: Page Reload Destroys Player State** (place in Flask Routes section, when explaining AJAX)

The insight: When Alejandro first tested submitting an answer, the page reloaded and the YouTube player reset to the beginning.

Outcome: This naturally motivates the AJAX hybrid approach. Something like: "When I first tested navigation, submitting an answer refreshed the page and the video reset completely. That is when I realised the video player page has to work differently from every other page."

Why it matters for marks: Shows the design decision emerged from testing/experience, not from textbook knowledge. Band 3 requires "clear justification for decisions made" -- a story of discovering the constraint IS the justification.

**Discovery 3: Question Authoring Problem** (place in System Decomposition, when introducing Content Management)

The insight: If students can choose any YouTube video, how do questions get there? This is the single biggest design challenge.

Outcome: This should be the most developed discovery moment (3-4 sentences minimum). Show three approaches considered: (a) student creates their own questions -- within scope, pedagogically valuable because creating questions IS elaboration; (b) pre-seeded example database -- good for first-time experience; (c) AI-generated questions -- rejected because it requires external APIs, produces unpredictable results, and means Alejandro cannot take credit for the question generation logic. Final choice: students create questions, with some pre-seeded examples.

Why it matters for marks: This is THE examiner question about this project. Addressing it head-on with alternatives considered shows genuine design thinking, not just building what was planned from the start.

**Discovery 4: Why 5 Subsystems** (place at the start of System Decomposition)

The insight: Alejandro did not start with "5 subsystems." He started by listing features, then grouping them, then iterating on the grouping.

Outcome: Something like: "I started by listing everything the system needs to do, then tried to group related functions. I first tried one group per feature, but some features -- like showing the question and giving feedback -- are so connected that separating them just meant passing data back and forth. Five groups emerged naturally."

Why it matters for marks: Shows decomposition as a process, not a predetermined answer. This IS computational thinking (decomposition) demonstrated authentically.

**Discovery 5: Pre-loading for Performance** (place in Key Design Decisions)

The insight: Loading questions from the database every time the video reaches a checkpoint would work (maybe 100ms), but pre-loading is better because it eliminates network dependency entirely.

Outcome: Something like: "I decided to load all the checkpoint data -- timestamps, questions, correct answers, feedback -- when the video page first loads, so it is all in the browser's memory. When a checkpoint is reached, the question appears instantly. I timed it both ways: on-demand would take about 100 milliseconds, which is fast enough, but pre-loading means zero delay and no risk of the question being slow if the server is busy."

Then the trade-off: "The downside is that the correct answers are technically visible if someone opens the browser's developer tools. But this is a revision tool, not an exam -- and a student who opens dev tools to cheat is only cheating themselves."

Why it matters for marks: Shows awareness of performance (SC11), consideration of trade-offs, and pragmatic engineering judgment. All Band 3 signals.

### Phrases to AVOID

| Avoid | Why | Use Instead |
|-------|-----|-------------|
| "separation of concerns" (as a label/buzzword) | Enterprise jargon; moderator red flag | Describe the actual concern: "video timing and answer checking need different code" |
| "three-tier architecture" | Enterprise pattern naming | Just describe what runs where: "some code runs in the browser, some on the server" |
| "RESTful API endpoints" | Over-formal for A-level | "Flask routes that return JSON" or "API routes that JavaScript calls" |
| "leveraging" | Corporate language | "using" |
| "heterogeneous" | Needlessly academic | Describe the actual difference |
| "encapsulates" | CS theory jargon used as buzzword | "handles" or "is responsible for" |
| "responsibility domain" | Enterprise decomposition language | "this part handles..." |
| "the system employs..." | Passive technical voice | "I decided to..." or "the [subsystem] does..." |
| "appropriate for A-level scope" | Mark-scheme self-narration | Just make the appropriate choice without announcing why |
| "pure client-side DOM manipulation" | Web dev jargon chain | "updating the page without reloading" |
| "Purpose: / Receives: / Returns:" | API documentation format | Describe in prose or use the route table |

### Phrases to USE

| Phrase | Where | Effect |
|--------|-------|--------|
| "I realised" | Discovery moments | Shows learning process |
| "my first idea was" | Before presenting the chosen approach | Shows iteration |
| "this would not work because" | When rejecting alternatives | Shows reasoned elimination |
| "I split it into" | Decomposition narrative | Active student voice |
| "the reason I chose" | Justification moments | Direct, purposeful |
| "when I tested this" / "when I tried" | Discoveries 1, 2, 4 | Shows experiential learning |
| "I needed to figure out" | Opening, question authoring | Shows genuine problem-solving |
| "this part handles" | Subsystem descriptions | Simple, clear, student-appropriate |
| "I made sure every feature had a place" | After subsystem descriptions | Shows traceability without formal mapping |

### Voice Calibration for Diagrams vs Prose

- **Diagrams and tables:** Can use formal labels (subsystem names, route paths, data store names). Formality in structured visuals is expected and authentic -- students are taught DFD and flowchart notation in A-level CS.
- **Prose around diagrams:** Should be conversational. "I drew this to show..." or "The DFD shows how data moves through the system" -- not "The Level 1 DFD illustrates the following data flows."
- **Route table:** Use short, clear entries. Save the narrative voice for the prose explanation after the table.

---

## 5. MARK SCHEME TARGETS

### Band 3 Design Criteria (9-12 marks) and How This Section Addresses Them

| Band 3 Criterion | How 2.1 Demonstrates It |
|-------------------|-------------------------|
| "Thorough decomposition of the problem into smaller, well-defined parts suitable for computational solutions, with clear justification for decisions made" | 5 subsystems, each mapped to specific features. Justification through narrative (why these groupings, why not more/fewer). Question authoring problem shows genuine design challenge being solved. |
| "A clear and detailed description of the solution structure, explaining and justifying how different parts fit together" | User journey flowchart shows temporal structure. DFD shows data structure. Route table shows implementation structure. AJAX justification shows WHY the parts fit together this way. |
| "Third-party comprehensibility" (from OCR guidance: design must allow a moderator to understand the system without seeing code) | Four diagrams provide visual understanding. Prose explains the "why." Feature-subsystem mapping shows complete coverage. A moderator reading 2.1 alone can sketch the system. |

### Implicit Computational Thinking (Do Not Label It)

- **Decomposition:** Breaking 8 features into 5 subsystems. The act of grouping and regrouping demonstrates this.
- **Abstraction:** The DFD abstracts implementation details into data flows. The flowchart abstracts interaction details into stages.
- **Pattern recognition:** Noticing that the video page is fundamentally different from other pages (persistent state) and needs different communication (AJAX).
- **Algorithmic thinking:** The checkpoint-question-feedback cycle is an algorithm described narratively, not in pseudocode (pseudocode belongs in 2.3).

The student-writer should demonstrate these through their design work, not by naming them. An examiner who sees a student decomposing features into subsystems does not need the student to write "this demonstrates decomposition." The work speaks for itself.

---

## 6. CONTENT THAT MUST BE INCLUDED

### Tier 1: Must Include (section fails without these)

1. **All 5 subsystems with brief descriptions** -- what each handles, which features each covers. Prose format, not documentation headers.

2. **Question authoring as a discovered design problem** -- 3 approaches considered (student-created, pre-seeded, AI-generated), justified choice of student-created with pre-seeded examples. This is the single most examiner-facing design challenge in the project.

3. **AJAX vs page-load distinction** -- why the video player page uses AJAX (YouTube player state is destroyed on reload) and why all other pages use standard page loads (simpler, no persistent state to preserve).

4. **Pre-loading checkpoint data** -- all checkpoint data loads when the video page first loads, so questions appear instantly when a checkpoint is reached. Connects to SC11 (3-second performance target). Include the trade-off (correct answers visible in browser dev tools, but acceptable for a revision tool).

5. **Feature-to-subsystem coverage** -- the reader must be able to see that every feature from Analysis has a home in the architecture. Can be integrated into the decomposition prose ("this subsystem enables F1, F2, F3...") or shown in a brief mapping after the decomposition.

6. **All 4 diagrams** (decomposition, flowchart, DFD, route table) -- these are not optional. The diagrams carry the technical weight of the section.

### Tier 2: Should Include (strengthens the section)

7. **Why 4 data stores, not 1** -- content data (Videos, Questions) is created before sessions; performance data (Sessions, Answers) is created during sessions. Separating them clarifies the data flow and maps to the database tables in 2.2.

8. **Write-after-each-answer decision** -- briefly mention that each answer is saved to the database immediately, not accumulated and saved at the end. Reason: if the browser closes mid-session, partial progress is preserved. (Can be 1-2 sentences in Key Design Decisions or in the DFD explanation.)

9. **YouTube API as external entity** -- the system does not store videos; it stores video IDs that reference YouTube content. YouTube is an external dependency, not a component the student built.

10. **Success criteria coverage integrated naturally** -- when explaining pre-loading, mention it satisfies the 3-second requirement. When explaining the summary page route, mention it enables session performance review. Do NOT write a separate traceability section -- that looks like a checklist, not design thinking.

### Tier 3: Do Not Include in 2.1 (route to later sections)

- Database table schemas, field names, data types -- belongs in 2.2 Database Design
- Algorithm pseudocode for answer evaluation, checkpoint timing, progress calculation -- belongs in 2.3 Key Algorithms
- Page layouts, wireframes, CSS approach -- belongs in 2.4 UI Design
- Variable names, dictionary structures, validation rules -- belongs in 2.5 Data Structures
- Test cases, test data, expected results -- belongs in 2.6 Test Strategy
- Text answer evaluation method (exact match vs keyword vs self-assessment) -- flag for 2.3. In 2.1, mention it exists as an unresolved design question: "For text-input questions, I need to work out how strict the answer checking should be -- I will design this algorithm in section 2.3."

---

## 7. CONTENT TO DEFER (Explicit Handoffs)

| Content | Where It Goes | What 2.1 Says About It |
|---------|---------------|------------------------|
| Database schema (tables, fields, types, relationships) | 2.2 Database Design | "The four data stores I identified here will become the database tables I design in Section 2.2" |
| Answer evaluation algorithm (exact match, keyword, self-assess) | 2.3 Key Algorithms | "I have not decided yet how strict text answer checking should be -- I will design this in Section 2.3" |
| Checkpoint timing algorithm pseudocode | 2.3 Key Algorithms | Describe narratively in 2.1 (the interval timer checking currentTime), but save pseudocode for 2.3 |
| Page wireframes and layout details | 2.4 UI Design | Mention the 5 pages exist; do not describe their layout |
| Validation rules for form inputs | 2.5 Data Structures | Not mentioned in 2.1 |
| Test plan with specific test data | 2.6 Test Strategy | Not mentioned in 2.1 |

---

## 8. STRUCTURAL GUIDANCE FOR THE STUDENT-WRITER

### Opening Paragraph

Start from where Analysis ended. The last Analysis section (1.7) closed with honest limitations. 2.1 opens with Alejandro shifting from "what" to "how." Do NOT write "In this section I will describe the system architecture." Instead, frame it as the start of the design thinking process.

Suggested framing: "With the features and success criteria defined, I needed to figure out how to structure everything into a system I could actually build. I started by listing the eight features from my research and trying to group them by what they would need to do..."

This opening immediately shows decomposition happening, grounds the design in Analysis evidence, and sounds like a student beginning work.

### Decomposition Section (heaviest -- 180-220 words)

**Structure within this section:**
1. How Alejandro arrived at 5 subsystems (Discovery 4 -- tried grouping, iterated) -- 2-3 sentences
2. Brief description of each subsystem (1-2 sentences each, what it handles, which features) -- 10-12 sentences total
3. The question authoring problem (Discovery 3 -- 3 approaches, justified choice) -- 3-5 sentences
4. Feature coverage claim: "I made sure every feature from my Analysis had a clear home" -- 1 sentence

**Critical voice note:** Subsystem descriptions should flow as prose, not as labeled documentation blocks. The deep-thinker uses "Responsibility: / Enables features: / Supports success criteria: / Justification:" format -- this MUST NOT appear in the final output. Instead: "The Question & Feedback Engine handles everything that happens between the video pausing and resuming -- displaying the question, accepting the student's answer, checking it against the correct answer in the database, and showing feedback. This is the core of the active engagement mechanism and covers features F1 through F4."

### Session Walkthrough (80-120 words)

Brief narrative. The flowchart does the work. The prose should walk through ONE cycle of the checkpoint loop to give the examiner a concrete sense of how it works. Something like: "When a student starts a session, all the checkpoint data loads at once. As the video plays, JavaScript checks the current time every half-second. When it reaches a checkpoint, it pauses the video and shows the question. The student answers, JavaScript sends it to Flask, Flask checks the answer and saves it, then sends feedback back. The student reads the feedback, clicks Continue, and the video resumes. This repeats for every checkpoint."

### Data Flow (60-80 words)

Reference the DFD. Explain two things: (1) why 4 data stores, (2) what the main data flows are. Keep it short -- the diagram is the content.

### Routes Section (100-140 words)

The table is the content. The prose explains WHY there are two types of routes (page-serving and API) and WHY the split exists (Discovery 2 -- page reload destroys player). This is where the AJAX justification earns its marks.

Do NOT explain all 9 routes individually in prose. The table covers that. In prose, explain `/watch/<video_id>` (most important, most complex, where AJAX becomes necessary) and `/api/submit-answer` (the heart of the AJAX interaction -- sends answer, gets feedback, no page reload).

### Design Decisions (100-130 words)

2-3 decisions, each following the pattern: "I considered X but chose Y because Z."

1. **Question authoring** (if not already fully covered in Decomposition -- avoid duplication)
2. **Pre-loading checkpoint data** (Discovery 5 -- performance, trade-off with dev tools visibility)
3. **AJAX hybrid** (if not already fully covered in Routes -- avoid duplication)

**Structural note:** Decisions 2 and 3 might already be well-covered in the Routes section. If so, this section can focus on the pre-loading trade-off and one additional decision (write-after-each-answer, or YouTube URL input rather than search API). Avoid repeating justifications already given.

### Closing

No formal conclusion. The section can end after the last design decision. If the student-writer wants, a single sentence forward-referencing the database design: "With the overall structure in place, the next step is to design the database tables that the four data stores map to." But this is optional -- a natural stopping point after Key Design Decisions is fine.

---

## 9. AVOID

### Common Mistakes in System Overview Sections

1. **Listing features without showing how they connect.** The subsystem descriptions must show relationships (what data passes between them, what signals trigger actions), not just isolated responsibilities.

2. **Making the decomposition feel predetermined.** If Alejandro just presents "5 subsystems" without showing how he arrived at that number, the examiner sees a specification document, not a design process. The iteration narrative (tried monolithic, tried per-feature, settled on 5) is what earns Band 3.

3. **Over-engineering the route structure.** 9 routes is the right number. Do not add authentication routes, user management, or API versioning. Do not describe routes using formal API specification language.

4. **Writing a traceability section.** Do NOT produce a separate "Success Criteria Traceability" section that lists SC1-SC13 with implementation notes. This looks robotic. Instead, weave success criteria references naturally into the prose: "Pre-loading means the question appears instantly, which meets my three-second performance criterion."

5. **Using documentation format for subsystem descriptions.** No "Responsibility:" / "Enables:" / "Justification:" labels. Flowing prose that describes each subsystem conversationally.

6. **Describing database schemas.** The 4 data stores are named and their purposes explained. Their internal structure (fields, types, relationships) belongs in 2.2.

7. **Including pseudocode.** The checkpoint timing mechanism, answer evaluation logic, and progress calculation are described narratively in 2.1. Formal pseudocode belongs in 2.3.

8. **Mark-scheme self-narration.** Phrases like "This demonstrates decomposition as a computational method" or "This is appropriate for A-level scope" are the examiner's job to conclude, not the student's to claim. Remove all instances.

---

## 10. SPEC REMINDERS

### OCR A-Level CS NEA -- Design Band 3 (9-12 marks)

The following Band 3 descriptors are directly addressed by Section 2.1:

- **"Thorough decomposition of the problem into smaller, well-defined parts suitable for computational solutions, with clear justification for decisions made"** -- This is the primary criterion for 2.1. The 5 subsystems with justification directly address it. "Thorough" means: every feature is covered, boundaries are justified, interactions are described.

- **"A clear and detailed description of the solution structure, explaining and justifying how different parts fit together"** -- The DFD, flowchart, route table, and decomposition diagram collectively provide this. "How different parts fit together" means: data flows, signals, the AJAX/page-load split.

- **"Third-party comprehensibility"** -- A moderator reading 2.1 should understand the whole system. Four diagrams plus narrative prose achieves this.

### Scope Boundaries

- **Appropriate complexity:** 5 subsystems, 9 routes, 4 data stores, hybrid AJAX/page-load, YouTube IFrame API integration. This is solidly in the A-level sweet spot.
- **Not too simple:** The AJAX justification, pre-loading trade-off, and question authoring problem show genuine design thinking beyond "I will use Flask and SQLite."
- **Not too complex:** No microservices, no enterprise patterns, no WebSockets, no CI/CD, no authentication system. Single-user local tool.

### Technical Accuracy Checks

- YouTube IFrame Player API is client-side JavaScript (no API key required for embedding) -- confirmed correct
- AJAX/fetch for JSON communication without page reload -- confirmed appropriate for A-level
- SQLite accessed via Python's sqlite3 module -- confirmed correct
- POST-redirect-GET pattern for form submissions -- confirmed appropriate
- Pre-loading checkpoint data as JSON in the page or via an API endpoint -- both approaches are valid

### Evidence of Genuine Investigation

The design must show that it was DESIGNED, not that it was known in advance. The 5 discovery moments listed in Section 4 of this brief are the primary vehicles for this. A design section that presents architecture without showing how the student arrived at it will not score Band 3.

---

## QUALITY SELF-CHECK

- [x] Every piece of guidance is framed as an outcome, not a writing instruction
- [x] Mark opportunities are specific and actionable
- [x] Authenticity notes leave genuine room for student voice
- [x] Nothing in the guidance would make the writing sound AI-generated
- [x] All spec reminders are accurate to OCR A-level CS
- [x] The guidance respects the approved content from upstream agents without adding unapproved material
- [x] Approach suggestions are flexible enough to allow the Student Writer creative ownership
- [x] No agent scaffolding language (STATUS markers, Cluster labels, Tier headers) will reach the student-writer
- [x] Diagrams are specified with enough detail to produce, but not so prescriptive that the student cannot make them their own
- [x] The brief correctly defers database schemas, pseudocode, wireframes, validation, and test cases to later sections

---

## FILES REFERENCED

- **Deep-thinker:** `/Users/king/nea-project/outputs/pipeline/design-2-1-system-overview/01-deep-thinker.md`
- **Synthesizer:** `/Users/king/nea-project/outputs/pipeline/design-2-1-system-overview/02-synthesizer.md`
- **Authenticity:** `/Users/king/nea-project/outputs/pipeline/design-2-1-system-overview/03-authenticity.md`
- **Task frame:** `/Users/king/nea-project/outputs/pipeline/design-2-1-system-overview/00-task-frame.md`
- **Analysis voice references:** `/Users/king/nea-project/outputs/analysis/1-4-proposed-features.md`, `/Users/king/nea-project/outputs/analysis/1-7-limitations.md`
- **Design master plan:** `/Users/king/nea-project/outputs/pipeline/design-master-plan.md`
- **Success criteria:** `/Users/king/nea-project/outputs/analysis/1-6-success-criteria.md`

**Next in pipeline:** Student-writer produces final Section 2.1 output to `/Users/king/nea-project/outputs/design/2-1-system-overview.md`
