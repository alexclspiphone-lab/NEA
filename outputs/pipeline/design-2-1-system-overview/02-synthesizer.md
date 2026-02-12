# Synthesis: Design 2.1 — System Overview & Decomposition

**Created by:** Synthesizer
**Date:** 2026-02-12
**Source:** Deep-thinker output at `/outputs/pipeline/design-2-1-system-overview/01-deep-thinker.md`
**Section Alignment:** Design 2.1 (System Overview & Decomposition)

---

## Synthesis Assessment

The deep-thinker has produced comprehensive, rigorous technical analysis covering all 8 deliverables specified in the task frame. The material is **ready for student-writer translation** — no contradictions, no gaps in logic, and all 13 success criteria have clear implementation paths.

This synthesis organizes the deep-thinker's 1,100+ lines of analysis into a logical narrative arc that a Year 13 student would naturally present when designing a system from the ground up.

---

## Cluster Organization: Proposed Section Structure

### Recommended Final Section Structure (500-700 words + diagrams)

The deep-thinker has produced far more analytical depth than can fit in 500-700 words. The synthesis below identifies **what must be written**, **what should be illustrated visually**, and **what can be condensed**.

**Proposed headings for final 2.1:**

1. **Introduction** — Brief transition from Analysis (50-75 words)
2. **System Decomposition** — The 5 subsystems and their relationships (150-200 words)
3. **User Journey** — Narrative walkthrough of a typical session (100-150 words)
4. **Data Flow** — How information moves through the system (75-100 words of text + DFD diagram)
5. **Technical Architecture** — Flask routes and client-server communication (150-200 words)
6. **Design Decisions** — Justification for key choices (100-150 words)

**Total: ~625-875 words** (target is 500-700, so condensation will be needed — gateway will guide this)

**Diagrams to include:**
- **System decomposition diagram** (5 subsystems with connections)
- **User journey flowchart** (simplified from deep-thinker's detailed version)
- **Level 1 DFD** (the deep-thinker's Level 1 is production-ready)
- **Route structure table** (9 routes with method, type, subsystem)

---

## Cluster 1: System Decomposition

**Section Alignment:** Design 2.1 > System Decomposition (core content)

**Central Theme:** The system breaks into 5 major subsystems, each mapping to specific features from Analysis and each with a distinct technical responsibility.

### Logical Flow

1. **Decomposition rationale** → The deep-thinker establishes WHY 5 subsystems (not monolithic, not microservices)
   - Considered 3 approaches: monolithic (too simple), 5 subsystems (chosen), 8+ subsystems (over-engineered)
   - 5 subsystems chosen because the 8 features from Analysis naturally cluster into 5 responsibility domains
   - Each subsystem has different technical concerns (YouTube API vs database queries vs UI rendering)

2. **The 5 subsystems defined** → Each subsystem gets clear boundaries
   - **Video Playback:** Client-side JavaScript controlling YouTube IFrame Player, monitoring timestamps, triggering pauses
   - **Question & Feedback Engine:** Server-side answer evaluation + client-side display, handles the question-answer-feedback cycle
   - **Content Management:** CRUD operations for videos and questions, solves the "how do questions get into the system?" problem
   - **Progress & Session Tracking:** Persistent storage of session data, summary calculation, historical progress display
   - **User Interface:** Presentation layer that ties all subsystems together, 5 distinct pages with clear navigation

3. **Feature-to-subsystem mapping** → Every feature from Analysis 1.4 maps to at least one subsystem
   - Table format works best here (deep-thinker provides this at lines 199-208)
   - Shows complete coverage — no orphaned features, no purposeless subsystems

4. **Justification for separation** → Each subsystem has different technical concerns and can evolve independently
   - Video timing logic doesn't depend on answer evaluation logic
   - Content creation workflow is separate from content consumption
   - Progress analytics can be enhanced without touching the question engine

### Anchor Points (Strongest Material)

1. **The decomposition rationale** (lines 15-28) — Shows computational thinking by evaluating 3 approaches and justifying the choice
2. **Feature-subsystem map table** (lines 199-208) — Direct traceability to Analysis, shows nothing was forgotten
3. **Content Management subsystem's question authoring problem** (lines 92-128) — This is THE examiner question. The deep-thinker provides 3 approaches (student-created, pre-seeded, AI-generated), evaluates each against A-level scope, and recommends student-created with pre-seeded examples. This is mark-maximizing material.

### What to Emphasize in Final Writeup

- **The question authoring problem** — This must be front and center. It's the bridge between Analysis (F5: student video selection) and Design (how do questions exist for arbitrary videos?). The student-writer should frame this as: "I realized that letting students choose any video meant I couldn't pre-write all questions, so I had to solve the authoring problem."
- **The 3 approaches comparison** — Show the thinking process. "I considered AI generation, but that would need external APIs and wouldn't be my code. I considered a shared database, but that needs user accounts. I chose student-authored questions because it's within my technical ability, gives me full ownership, and is actually pedagogically beneficial."
- **The justification for 5 subsystems** — Don't just list them. Explain why this granularity is right for A-level scope.

### Gaps

None. The decomposition is complete, justified, and traced to features and success criteria.

### Cluster Status: **[STATUS: ready]**

---

## Cluster 2: User Journey & System Flow

**Section Alignment:** Design 2.1 > User Journey Flowchart + Component Interactions

**Central Theme:** How a student moves through the system from finding a video to viewing their progress, with emphasis on the checkpoint-question-answer cycle.

### Logical Flow

1. **The complete flowchart** (lines 217-387) → Deep-thinker provides a detailed, node-by-node flowchart covering:
   - Entry point (home page)
   - Decision: existing video or new video?
   - If new: video entry → check for questions → if none, redirect to creation page → question creation loop
   - Session start: video player page loads with pre-loaded checkpoint data
   - Main session loop: video plays → checkpoint reached → pause → question displays → answer submitted → feedback shown → continue → resume (repeat for all checkpoints)
   - Session end: completion indicator → summary page → progress dashboard option

2. **Key decision points identified** (lines 390-400) → 5 critical decision nodes:
   - "Does the video have questions?" (gatekeeping — can't start session without questions)
   - "Has currentTime reached checkpoint?" (timing loop, runs continuously)
   - "Is answer correct?" (server-side evaluation)
   - "Are there more checkpoints?" (session completion detection)
   - "What next?" (post-summary navigation)

3. **Data flows at key stages** (lines 402-407) → When does data move between client, server, and database?
   - Page load: Server reads checkpoint data once, passes to client
   - Answer submission: Client sends answer, server evaluates and writes to DB, returns feedback
   - Session end: Server reads all answers, calculates summary
   - Progress view: Server reads all historical data

4. **Component interaction examples** (lines 676-837) → Deep-thinker provides 4 detailed walkthroughs:
   - Adding a video and creating questions (lines 678-701)
   - Playing a session and answering a checkpoint (lines 703-778) — **This is the most important interaction**
   - Session completion and summary (lines 780-819)
   - Viewing progress dashboard (lines 821-837)

### Anchor Points

1. **The main session loop walkthrough** (lines 703-778) — This is production-quality system documentation. It shows:
   - What happens client-side (JavaScript polling, pause trigger, DOM updates)
   - What happens server-side (answer evaluation, database write)
   - How AJAX preserves YouTube player state
   - The student-writer should use this as the basis for the "typical session" narrative

2. **Pre-loading insight** (lines 777) — The deep-thinker explicitly states: "All question DATA is already in the client's memory... The only server communication during the session is the answer submission/feedback cycle." This is the key to SC11 (3-second load) and should be highlighted.

3. **Decision points** (lines 390-400) — These are the computational thinking elements. Each decision shows algorithmic logic (IF checkpoint reached THEN pause, IF all answered THEN complete).

### What to Emphasize in Final Writeup

- **The main checkpoint-question-feedback cycle** — This is the heart of the system. Student-writer should walk through it step-by-step as a narrative: "When the video reaches a checkpoint timestamp, JavaScript pauses the player and displays the question. The student answers, and JavaScript sends it to Flask via AJAX..."
- **Why pre-loading matters** — "I load all checkpoint data when the page first loads, so when the video pauses, the question appears instantly. If I queried the database at each checkpoint, there would be network delay."
- **The flowchart should be simplified** — The deep-thinker's flowchart is comprehensive but too detailed for a 500-700 word section. The student-writer should create a visual flowchart that shows the key stages (home → create → watch → checkpoint loop → summary → progress) without every substep.

### Gaps

None. The user journey is fully mapped.

### Cluster Status: **[STATUS: ready]**

---

## Cluster 3: Data Flow Diagram

**Section Alignment:** Design 2.1 > Data Flow

**Central Theme:** How data moves between the student, the system's subsystems, and the database stores.

### Logical Flow

1. **Level 0 DFD** (lines 413-438) → Context diagram showing:
   - 2 external entities: Student, YouTube API
   - System as single process (Process 0)
   - Data flows in: video URLs, questions, answers
   - Data flows out: player page, questions, feedback, summary, progress

2. **Level 1 DFD** (lines 440-507) → Expanded view showing:
   - 5 processes (the 5 subsystems)
   - 4 data stores: D1 Videos, D2 Questions, D3 Sessions, D4 Answers
   - Data flows for each major interaction (creation, session init, Q&A cycle, completion, progress view)

3. **DFD design notes** (lines 509-516) → Key design decisions:
   - 4 data stores not 1 — separates content data (D1, D2) from performance data (D3, D4)
   - YouTube API as external entity, not data store — the system doesn't store videos, only IDs
   - UI as mediator — all Student interactions go through the UI layer

### Anchor Points

1. **The Level 1 DFD** (lines 440-507) — This is exam-ready. It shows:
   - Correct DFD notation (processes, data stores, data flows, external entities)
   - All major system interactions
   - Clear separation of concerns (creation flow, session flow, completion flow)
   - The student-writer can convert this directly into a visual diagram

2. **4 data stores justification** (line 511) — "I considered a single 'Database' store, but DFD convention and good design practice says to separate data stores by the type of entity they hold." This shows understanding of normalization and data modeling.

### What to Emphasize in Final Writeup

- **The DFD should be primarily visual** — In a 500-700 word section, the DFD should be a diagram with minimal text explanation. The student-writer should create the visual DFD and write 75-100 words explaining: "This DFD shows how data flows through the system. The Student provides video URLs and questions during content creation, and answers during sessions. The system stores this in four separate databases..."
- **Explain the 4 data stores** — Why separate Videos, Questions, Sessions, and Answers? "I separated content data from performance data because they're created at different times and used for different purposes."

### Gaps

None. The DFD is complete and uses correct notation.

### Cluster Status: **[STATUS: ready]**

---

## Cluster 4: Flask Routes & Technical Architecture

**Section Alignment:** Design 2.1 > Technical Architecture

**Central Theme:** The 9 Flask routes that implement the user journey, and the hybrid client-server communication strategy.

### Logical Flow

1. **Route design principles** (lines 521-530) → Why hybrid approach (AJAX + page loads)?
   - Page-serving routes return HTML (navigation between pages)
   - API routes return JSON (AJAX interactions on video page)
   - Boundary is the `/watch/<video_id>` page — everything on that page uses AJAX, everything else uses page loads

2. **The 9 routes defined** (lines 533-661) → Each route gets:
   - Path and method
   - Purpose and what it does
   - What it receives and returns
   - Which subsystem owns it
   - Justification for why it exists

3. **Route summary table** (lines 647-659) → Shows:
   - 5 HTML routes (GET for pages)
   - 1 POST-redirect (question creation)
   - 3 JSON API routes (AJAX on video page)
   - Clear mapping to subsystems

4. **Route structure justification** (lines 663-672) → Why these routes?
   - Separation of creation and consumption workflows
   - API routes only where page state must be preserved
   - No authentication routes (single-user local tool)
   - No YouTube search route (students find videos on YouTube, paste URL)

### Anchor Points

1. **Route 4: `/watch/<video_id>`** (lines 564-584) — This is the most important route in the system. The deep-thinker explains:
   - What it loads (checkpoint data, session creation)
   - Why checkpoint data is loaded once (for SC11 performance)
   - Why AJAX is necessary (YouTube player state preservation)
   - This should be the most detailed route explanation in the final writeup

2. **Route 6: `/api/submit-answer`** (lines 598-609) — The heart of the AJAX interaction. Shows:
   - What data is sent (session_id, checkpoint_id, answer)
   - What happens server-side (evaluation, database write)
   - What is returned (feedback JSON)
   - That this route does double duty (evaluate AND record)

3. **The route summary table** (lines 647-659) — Visual clarity. Shows the architecture at a glance.

### What to Emphasize in Final Writeup

- **The hybrid approach justification** — "Most pages use standard page loads because it's simpler. But the video player page uses AJAX because reloading the page would destroy the YouTube player and lose the student's position."
- **The 9 routes as implementation of the user journey** — "Each route corresponds to a step in the flowchart. The home page (`/`) is where students start, `/create` is where they add questions, `/watch` is the session page..."
- **Table format for route structure** — Don't write paragraphs about each route. Use a table with columns: Route, Method, Purpose, Returns. Then explain the 2-3 most important ones in detail.

### Gaps

**Minor gap noted by deep-thinker:** Edit/delete routes for questions are mentioned on the creation page but not explicitly listed in the route structure (flag at lines 1086-1092). The deep-thinker recommends noting this as "during development I handled edit/delete as variations of the create POST" or adding dedicated routes. This is a Development-phase detail, not critical for 2.1 overview.

### Cluster Status: **[STATUS: ready]**

---

## Cluster 5: Key Design Decisions & Justifications

**Section Alignment:** Design 2.1 > Design Decisions (conclusion of section)

**Central Theme:** The 6 major design decisions and why each was made.

### Logical Flow

1. **Decision 1: Hybrid AJAX/page-load approach** (lines 843-871) → Why AJAX for video page, page loads elsewhere?
   - YouTube player is destroyed on page reload
   - Playback position and checkpoint state would be lost
   - AJAX everywhere would be over-complex (SPA pattern, exceeds scope)
   - Page loads everywhere would make the tool unusable

2. **Decision 2: Pre-loading checkpoint data** (lines 873-898) → Why load all data at page start, not per-checkpoint?
   - SC11 requires 3-second load (per-checkpoint queries would add 80-130ms, but pre-loading is instant)
   - Reliability (no network dependency during session)
   - Simplicity (JavaScript just reads from memory)
   - Trade-off: Correct answers visible in browser dev tools, but this is acceptable for self-directed revision

3. **Decision 3: Write after each answer** (lines 900-913) → Why save to DB immediately, not at session end?
   - Data preservation if browser closes mid-session
   - Simpler implementation (submit-answer endpoint already has all data)
   - Summary calculation is easier (query saved records, not receive payload)

4. **Decision 4: Student-authored questions** (lines 915-933) → Why students create questions, not AI generation?
   - Pedagogically valuable (elaboration technique)
   - Within A-level scope (CRUD operations)
   - Full student ownership (no external API dependency)
   - AI approach would exceed scope (API keys, non-deterministic, can't explain logic)

5. **Decision 5: YouTube URL input, not search API** (lines 935-950) → Why paste URL instead of implementing search?
   - Students already know how to find videos on YouTube
   - YouTube Data API is complex (API keys, OAuth, quotas)
   - Tool's value is in checkpoints, not search
   - Fewer external dependencies

6. **Decision 6: 5-subsystem decomposition** (lines 952-964) → Why 5, not fewer or more?
   - Fewer would combine unrelated technical concerns
   - More would over-fragment and create interface complexity
   - 5 maps naturally to the 8 features from Analysis

### Anchor Points

1. **Student-authored questions decision** (lines 915-933) — This is the most pedagogically significant decision. It shows:
   - Consideration of alternatives (AI, community database)
   - Scope-appropriate rejection of over-complex approaches
   - Recognition of pedagogical value (creating questions IS learning)
   - This should be a full paragraph in the final writeup

2. **AJAX hybrid approach** (lines 843-871) — Shows technical understanding. The student-writer should explain:
   - What happens when a page reloads (player state lost)
   - Why this makes AJAX necessary for the video page
   - Why AJAX isn't used everywhere (unnecessary complexity)

3. **Pre-loading trade-off** (lines 890-895) — Shows awareness of design implications. The deep-thinker acknowledges that correct answers are inspectable in browser dev tools but argues this is acceptable. The student-writer should include this: "I considered keeping correct answers server-side, but that would mean an AJAX call at every checkpoint. Since the tool is for self-directed revision, not exams, students can already cheat by looking up answers online anyway."

### What to Emphasize in Final Writeup

- **Frame as "I considered... but chose... because..."** — Each decision should show the thinking process, not just the outcome.
- **Focus on the 3 most important decisions** in the 500-700 word target:
  1. Student-authored questions (biggest design challenge)
  2. AJAX hybrid approach (most technically significant)
  3. Pre-loading checkpoint data (most relevant to performance SC11)
- **The other 3 decisions can be mentioned briefly** or moved to a table: "I also decided to save answers immediately (for data safety), use URL input (simpler than search API), and decompose into 5 subsystems (natural grouping of features)."

### Gaps

None. Each decision is justified with reference to scope, features, and success criteria.

### Cluster Status: **[STATUS: ready]**

---

## Cluster 6: Success Criteria & Feature Traceability

**Section Alignment:** Design 2.1 > Traceability (could be appendix or integrated throughout)

**Central Theme:** Every feature and success criterion has a clear implementation path in this architecture.

### Logical Flow

1. **Success criteria traceability** (lines 967-1043) → For each SC1-SC13, how the architecture enables it
   - Each SC gets a brief explanation tying it to specific subsystems, routes, or design decisions
   - Example: "SC1 (pause at checkpoint) is enabled by Video Playback monitoring currentTime via YouTube API, calling pauseVideo() at checkpoint timestamps, and Question Engine requiring answer before Continue button appears"

2. **Feature implementation map** (lines 1048-1058) → Table showing for each F1-F8:
   - Primary subsystem(s)
   - Flask routes involved
   - Client-side components
   - Data stores used

### Anchor Points

1. **The feature implementation map table** (lines 1048-1058) — Shows complete coverage. Every feature from Analysis is implemented.

2. **SC2 acknowledgment** (line 982-985) — The deep-thinker correctly notes that "questions test application" is primarily a content quality criterion, not a system design one. The system SUPPORTS it by allowing free-text questions and not constraining question types. This nuance should be preserved in the student writeup: "The system can't automatically verify that a question tests application — that's a human judgment when creating questions. But the system supports application questions by allowing text-input answers and explanation-type questions."

### What to Include in Final Writeup

**Recommendation:** Do NOT write a full traceability section in the 500-700 word main text. Instead:
- **Integrate traceability into the decomposition and route descriptions** — When describing the Question & Feedback Engine subsystem, mention "This subsystem enables features F1, F2, F3, F4 and supports success criteria SC1, SC3, SC4."
- **OR: Create a traceability table as a visual appendix** after the main text — A 2-column table showing SC1-SC13 in one column and "How this architecture implements it" in the other. This would be ~1 page but wouldn't count toward word count if formatted as a diagram/table.

The deep-thinker's traceability material is comprehensive but too detailed for inclusion in the main narrative. It's verification material for the spec-checker, not student-facing prose.

### Cluster Status: **[STATUS: ready]**

---

## Cluster 7: Flags & Edge Cases

**Section Alignment:** Design 2.1 > Not directly included in final writeup, but informs Development planning and Evaluation

**Central Theme:** The deep-thinker has identified 5 implementation concerns that are out-of-scope for 2.1 but need to be addressed in later sections.

### Flags Identified

1. **Question authoring UX friction** (lines 1064-1069) — Students must create questions before each new video, which is setup cost before benefit. Mitigation: pre-seeded examples, pedagogical value of creation. The student-writer should acknowledge this honestly in Evaluation.

2. **Text answer evaluation under-specified** (lines 1071-1078) — For free-text answers, HOW is correctness determined? Options: exact match (too strict), keyword match, self-assessment. This MUST be resolved in Section 2.3 (Algorithms). Deep-thinker recommends self-assessment for application questions.

3. **Session ID generation** (line 1080-1081) — Not specified in 2.1. This is a 2.2 (database auto-increment) or 2.3 detail.

4. **Video player page complexity** (lines 1083-1084) — The `/watch` page is the most complex page. Student-writer should acknowledge this as necessary complexity.

5. **Edit/delete routes not listed** (lines 1086-1092) — Question editing/deletion is mentioned but routes aren't specified. Can be added during Development or handled as variations of create POST.

### How to Handle These Flags

- **Flags 1, 2, 4:** Should be mentioned in the final 2.1 writeup as design awareness. "I recognized that the video player page is complex because it handles multiple responsibilities without page reloads. This is necessary to preserve YouTube player state."
- **Flags 3, 5:** Are implementation details for later sections. Don't mention in 2.1.
- **Flag 2 (text answer evaluation) is critical:** Gateway should ensure this is escalated to Section 2.3 task framing.

---

## Cross-Cluster Connections

### Within Section 2.1

1. **Decomposition → Routes** — The 5 subsystems map directly to the 9 routes. Each route is owned by one primary subsystem. This connection should be made explicit in the final writeup: "Each subsystem is implemented through specific Flask routes..."

2. **User Journey → Data Flow** — The flowchart and DFD are two views of the same interactions. The flowchart shows the temporal sequence (what happens when), the DFD shows the data movement (what data goes where). Student-writer should note: "The flowchart shows the user's journey through the system, while the DFD shows how data flows during that journey."

3. **Design Decisions → All Clusters** — The 6 key decisions cut across decomposition (why 5 subsystems?), routes (why AJAX for video page?), and data flow (why pre-load checkpoint data?). These decisions should be presented AFTER the technical details, as justifications for the architecture presented.

### No Forced Connections

The deep-thinker's material naturally clusters into the 7 groups above. There are no orphaned ideas requiring additional clusters.

---

## Depth Questions

None. The deep-thinker has provided comprehensive analysis covering all required deliverables. The material is complete and ready for spec-checker validation and gateway translation.

If anything, the challenge is **condensation, not expansion** — the deep-thinker produced ~4,000 words of analysis for a 500-700 word final section. The gateway's role will be to guide the student-writer on what to emphasize, what to illustrate visually, and what to summarize concisely.

---

## Overall Synthesis Status: **[STATUS: ready]**

### Readiness Assessment

**What's complete:**
- All 8 deliverables from the task frame are addressed
- System decomposition: 5 subsystems with clear responsibilities, mapped to features
- User journey: Complete flowchart from home to progress dashboard
- Data flow: Level 0 and Level 1 DFDs with correct notation
- Flask routes: 9 routes defined with purpose, data flows, and justifications
- Component interactions: 4 detailed walkthroughs showing how subsystems communicate
- Design decisions: 6 major choices with alternatives considered and scope-appropriate justifications
- Traceability: All 8 features and 13 success criteria mapped to architecture components

**What's pending:**
- Nothing at the deep-thinker/synthesizer level
- Next stage: Spec-checker validates A-level appropriateness and technical correctness
- Gateway translates into writing guidance (word count allocation, diagram specifications, emphasis points)
- Student-writer produces final section with authentic voice

**What the next agent should focus on:**

**For spec-checker:**
- Verify the 5-subsystem decomposition is A-level appropriate (not too simple, not over-engineered)
- Verify the student-authored questions solution is within scope (no AI, no external APIs)
- Verify the AJAX hybrid approach is technically sound and scope-appropriate
- Check DFD notation correctness
- Confirm no enterprise patterns (microservices, message queues, etc.)

**For gateway:**
- Allocate 500-700 words across the 6 proposed subsections (intro, decomposition, journey, data flow, routes, decisions)
- Specify which diagrams to include (recommendation: 4 diagrams)
- Guide emphasis: question authoring problem, AJAX justification, checkpoint pre-loading
- Provide diagram specifications (what each visual should show)
- Create success criteria checklist for student-writer
- Flag that text answer evaluation (Flag 2) needs escalation to Section 2.3 task framing

---

## Recommended Writing Guidance Structure for Gateway

The gateway should structure its output as:

1. **Section breakdown with word counts:**
   - Introduction: 50-75 words
   - Decomposition: 150-200 words (focus on 5 subsystems + question authoring problem)
   - User journey: 100-150 words (narrative walkthrough, reference flowchart diagram)
   - Data flow: 75-100 words (brief explanation, reference DFD diagram)
   - Routes: 150-200 words (table + explanation of 2-3 key routes)
   - Decisions: 100-150 words (focus on 3 main decisions: question authoring, AJAX, pre-loading)

2. **Diagram specifications:**
   - Diagram 1: System decomposition (5 boxes with labeled arrows showing data flow between subsystems)
   - Diagram 2: User journey flowchart (simplified to key stages: home → create → watch → checkpoint loop → summary → progress)
   - Diagram 3: Level 1 DFD (convert deep-thinker's text description to standard DFD notation)
   - Diagram 4: Route structure table (9 routes with columns: Route, Method, Returns, Subsystem)

3. **Emphasis points:**
   - Question authoring problem and 3-approach comparison
   - AJAX justification (YouTube player state preservation)
   - Pre-loading checkpoint data for SC11 performance
   - Feature-to-subsystem mapping (shows complete coverage)

4. **Avoidance points:**
   - Don't write a full traceability section (integrate into descriptions or use appendix table)
   - Don't explain all 9 routes in detail (table + 2-3 detailed explanations is sufficient)
   - Don't reproduce the entire flowchart text (visual diagram + brief walkthrough)

5. **Tone guidance:**
   - "I realized..." (discovery moments: question authoring problem, player state issue)
   - "I considered... but chose... because..." (decision framing)
   - "This subsystem handles... which enables features..." (functional, clear, student-appropriate)
   - Avoid: enterprise language (three-tier architecture, RESTful API design, separation of concerns as buzzword)

6. **Success criteria for student-writer:**
   - [ ] All 5 subsystems clearly defined with responsibilities
   - [ ] Question authoring problem addressed with justified solution
   - [ ] User journey flowchart shows complete path through system
   - [ ] DFD uses correct notation and shows all major data flows
   - [ ] AJAX hybrid approach explained with technical justification
   - [ ] At least 3 key design decisions presented with alternatives considered
   - [ ] Every feature F1-F8 can be traced to at least one subsystem/route
   - [ ] Word count: 500-700 words (excluding diagrams/tables)
   - [ ] Authentic student voice (discovery-oriented, not authoritative expert)

---

## Files Referenced

- **Task frame:** `/Users/king/nea-project/outputs/pipeline/design-2-1-system-overview/00-task-frame.md`
- **Deep-thinker output:** `/Users/king/nea-project/outputs/pipeline/design-2-1-system-overview/01-deep-thinker.md`
- **This synthesis:** `/Users/king/nea-project/outputs/pipeline/design-2-1-system-overview/02-synthesizer.md`

**Next in pipeline:** Spec-checker (STRICT mode) + Authenticity (parallel) → Gateway → Student-writer
