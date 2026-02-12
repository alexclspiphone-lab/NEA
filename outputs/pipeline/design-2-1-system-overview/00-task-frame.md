# Task Frame: 2.1 System Overview & Decomposition

**Created by:** Workflow Orchestrator
**Date:** 2026-02-12
**Agent:** deep-thinker
**Classification:** DESIGN
**Workflow:** DESIGN WORKFLOW

---

## Your Mission

You are designing the **high-level system architecture** for Alejandro's video learning tool. This is the foundation document that shows how the entire system fits together **before** diving into database schemas, algorithms, or UI details. A moderator reading only Section 2.1 should understand what the major components are, how they interact, and how data flows through the system.

Your deliverables are the **thinking work** that will inform the student-writer's final output. You are NOT writing the final NEA document — you are producing the technical design and reasoning that the gateway will translate into student-friendly guidance.

---

## What You Must Produce

### 1. System Decomposition

Break the entire system into **4-6 major subsystems**. Each subsystem should represent a distinct area of functionality that maps clearly to the proposed features from Analysis.

**Suggested decomposition (you may refine):**
- **Video Management** — Searching for videos, selecting them, loading YouTube content
- **Question Engine** — Loading questions at checkpoint timestamps, presenting them to the student, managing question state
- **Feedback System** — Evaluating student answers, determining correctness, presenting constructive feedback
- **Progress Tracking** — Storing session results, calculating performance metrics, displaying progress history
- **User Interface** — Page structure, navigation flow, display logic (ties all the above together)

For each subsystem:
- Explain **what it does** (its responsibility)
- Explain **which proposed features it enables** (reference F1-F8 from Analysis 1.4)
- Explain **which success criteria it supports** (reference SC1-SC13 from Analysis 1.6)
- Justify **why this decomposition** (why separate these concerns? what does each subsystem need from the others?)

### 2. System Flowchart (User Journey)

Design a **high-level flowchart** showing the complete flow of a typical student session from start to finish:

```
Start → Student opens tool → Searches/selects video → Video loads with checkpoint data
→ Video plays → Reaches checkpoint → Video pauses → Question appears
→ Student answers → System evaluates answer → Feedback shown → Continue button appears
→ Video resumes → ... (repeat for each checkpoint) ... → Session ends
→ Summary displayed → Data saved to database → Progress updated
→ End (option to return home or retry)
```

Define:
- **Decision points** (what choices does the system make? e.g., "Is there another checkpoint?", "Is the answer correct?")
- **Processes** (what happens at each stage? e.g., "Query database for questions", "Calculate session score")
- **Data inputs/outputs** at key stages (where does data come from? where does it go?)

### 3. Data Flow Diagram (Level 0 and ideally Level 1)

Design a **DFD showing how data moves through the system**. Use correct notation:
- **External entities** (rectangles): Student, YouTube API
- **Processes** (rounded rectangles/circles): Search videos, Load questions, Evaluate answer, Calculate score, Store progress
- **Data stores** (open rectangles): Video/Question database, Session results, Progress history
- **Data flows** (arrows with labels): video selection, checkpoint data, student answer, feedback text, performance metrics

**Level 0 DFD** — Show the system as a single process with external entities and high-level data flows.

**Level 1 DFD** — Expand the single process into the major subsystems you defined, showing how data flows between them.

### 4. Flask Route Structure

Define the **Flask routes** (endpoints) needed to make this system work. For each route:
- **Route path** (e.g., `/`, `/video/<video_id>`, `/submit-answer`)
- **HTTP method** (GET or POST)
- **What it does** (serves the home page, loads a video session, processes an answer submission)
- **What data it receives** (URL parameters, form data, JSON from frontend)
- **What data it returns** (rendered HTML template, JSON response, redirect)

Consider:
- Does the frontend communicate with the backend via **full page reloads** (server-rendered HTML) or **AJAX/fetch calls** (JSON responses)?
- **Recommendation from master plan**: AJAX/fetch for the video player page (must stay loaded to preserve YouTube player state), full page loads for navigation between pages (simpler, A-level appropriate).

Example routes you might need:
- `GET /` → Home page (video selection)
- `GET /video/<video_id>` → Video player page
- `GET /api/checkpoints/<video_id>` → JSON array of checkpoints for a video (for client-side JS)
- `POST /api/submit-answer` → Receive answer, evaluate it, return feedback as JSON
- `GET /summary/<session_id>` → Session summary page
- `GET /progress` → Progress dashboard page

### 5. Component Interaction Description

Explain **how the major components work together** with concrete examples:

**Example interaction to design:**
- When a student clicks "Start Session" on the home page, what happens?
  - Frontend sends request to Flask route `/video/<video_id>`
  - Flask queries database for video metadata and checkpoint list
  - Flask renders HTML template with embedded YouTube player and passes checkpoint data to client-side JavaScript
  - JavaScript initializes YouTube IFrame API
  - JavaScript sets up event listener for video time updates
  - When video reaches a checkpoint timestamp, JavaScript pauses video and displays question modal
  - Student submits answer → JavaScript sends POST to `/api/submit-answer` with answer data
  - Flask evaluates answer against correct answer in database, returns feedback JSON
  - JavaScript displays feedback and enables "Continue" button
  - When student clicks "Continue", JavaScript resumes video playback
  - ... repeat for each checkpoint ...
  - When all checkpoints are complete, JavaScript redirects to `/summary/<session_id>`

Design similar interaction flows for:
- **Searching/selecting a video** (how does video selection work?)
- **Storing session data** (when does data get written to the database? after each answer? at the end?)
- **Calculating and displaying progress** (how does the progress dashboard pull historical data?)

### 6. Justification for Key Decisions

You must justify these design choices:

**a) Why this decomposition?**
- Why 4-6 subsystems instead of monolithic or microservices?
- How does this decomposition align with the 8 proposed features?
- How does it support all 13 success criteria?

**b) Why AJAX/fetch for the video page?**
- Why can't the video page use full page reloads?
- What would happen to the YouTube player state if the page reloaded?
- Why is this approach still A-level appropriate (not over-engineered)?

**c) Why this Flask route structure?**
- Why these specific routes and not others?
- Which routes serve HTML vs JSON?
- How does this structure support the user journey you designed?

**d) How does this design enable the 3-second performance target (SC11)?**
- Where could performance bottlenecks occur?
- Why should checkpoint data be loaded once at page load rather than queried on each pause?

---

## Analysis Content You MUST Reference

### The 8 Proposed Features (from 1.4)

Your design must show **HOW** these features are implemented at a system level:

1. **Video checkpoint pausing** — pause at predetermined timestamps, display question before continuing
2. **Application-level questions** — questions that test understanding/application, not just recall
3. **Immediate feedback** — tell student whether answer was correct, with explanation
4. **Constructive wrong-answer responses** — help understand the correct answer, not just mark wrong
5. **Student video selection** — students search for and select their own YouTube videos
6. **Session performance summary** — display results after completing a session
7. **Cross-session progress tracking** — store performance data across multiple sessions
8. **Completion indicators** — show when a video session is finished

**Your decomposition must explicitly map subsystems to these features.**

### The 13 Success Criteria (from 1.6)

Every design decision must enable these criteria. Show clearly HOW each criterion will be met by your system design.

**Functional (1-10):**
1. Pause at checkpoint timestamps, display question, require answer before continuing
2. Questions test application/explanation, not just recall (type of questions, not system design — but acknowledge in Question Engine)
3. Immediate feedback (correct/incorrect)
4. Constructive feedback on wrong answers
5. Students can search for and select own videos
6. Works with YouTube videos
7. Session performance summary after completion
8. Store performance data across sessions
9. Completion indicator when session finishes
10. Mechanism for creating questions and associating with timestamps

**Non-functional (11-13):**
11. Questions load within 3 seconds of checkpoint
12. Works in Chrome and Firefox
13. Interface navigable without instructions

**Traceability note:** After you complete your design, the gateway will verify that every success criterion has a clear implementation path in your system architecture.

### Tech Stack (from 1.5)

You are constrained by these technology choices:

- **Backend:** Python with Flask
- **Database:** SQLite (via Python's sqlite3)
- **Frontend:** HTML, CSS, vanilla JavaScript
- **Video API:** YouTube IFrame Player API
- **Development:** VS Code on macOS
- **Target browsers:** Chrome (primary), Firefox

**DO NOT design around:**
- Frontend frameworks (React, Vue, Angular)
- Other backend frameworks (Django, FastAPI)
- NoSQL databases (MongoDB, etc.)
- Cloud services (AWS, Firebase)
- Advanced caching or session management (Redis, Memcached)

---

## Scope Constraints: What NOT to Design

### Too Complex (Avoid — A-level scope exceeded)

- **Microservices architecture** with separate services for video, questions, progress
- **RESTful API specification** with formal HTTP status codes, versioning, documentation
- **WebSocket connections** for real-time synchronization
- **Load balancing or horizontal scaling**
- **Caching layers** (Redis, CDN)
- **Message queues** (RabbitMQ, Celery)
- **Docker containers or deployment architecture**
- **CI/CD pipelines**
- **API rate limiting or throttling**
- **OAuth or advanced authentication** (this project has no user accounts)

### Too Simple (Avoid — insufficient depth)

- **Single-file Flask app** with all logic in one route handler
- **No separation of concerns** (all logic in HTML templates)
- **Global variables** instead of structured data management
- **No defined routes** (just vague "the backend handles it")
- **Plain English descriptions** with no technical specificity

### The Sweet Spot (Target this)

- **4-6 Flask routes** with clear responsibilities
- **Separation of concerns** via subsystems (video, questions, feedback, progress, UI)
- **AJAX/fetch for interactive elements** (video page), **page loads for navigation**
- **Client-side JavaScript** managing YouTube player state
- **Server-side Python** managing database and business logic
- **Clear data flow** from user action → frontend → backend → database → response
- **DFD with correct notation** but not over-complex (Level 0 + Level 1 is sufficient)
- **Justification for every design choice** (why this structure? why these routes? why this data flow?)

---

## Key Design Decisions from Master Plan

The Design Master Plan identified these critical decisions for Section 2.1. You must make and justify each one:

| Decision | Options | Recommended | Your Job |
|----------|---------|-------------|----------|
| **Client-server communication** | Full page reloads vs AJAX/fetch | Hybrid: AJAX for video page, page loads for navigation | Design the hybrid approach, justify why each page uses its method |
| **Decomposition granularity** | Monolithic vs subsystems vs microservices | 4-6 subsystems | Define the subsystems, justify the boundaries |
| **Flask route structure** | How many routes? What does each do? | 6-8 routes | Define each route, map to user journey |
| **Data flow architecture** | When does data move between client/server? | Checkpoint data loaded once, answers submitted individually | Show this in DFD, justify performance benefit |

---

## Boundaries: What Belongs Here vs Later Subsections

### IN SCOPE for 2.1 (System Overview):
- ✅ What the major subsystems are and what each does
- ✅ How subsystems interact at a high level
- ✅ What Flask routes exist and what each handles
- ✅ How data flows through the system (DFD)
- ✅ The complete user journey from start to finish (flowchart)
- ✅ How the YouTube IFrame API integrates (at a high level)
- ✅ Client-side vs server-side responsibility split
- ✅ Justification for decomposition and architecture choices

### OUT OF SCOPE for 2.1 (belongs in later subsections):
- ❌ **Database table schemas** (that's 2.2 Database Design)
- ❌ **Detailed pseudocode for algorithms** (that's 2.3 Key Algorithms)
- ❌ **Specific wireframes or UI layouts** (that's 2.4 UI Design)
- ❌ **Data structure details** (dictionary/list structures — that's 2.5)
- ❌ **Validation rules** (that's 2.5 Data Structures & Key Variables)
- ❌ **Test data or test cases** (that's 2.6 Test Strategy)

**When in doubt:** System Overview shows WHAT and HOW things connect. Later subsections show the DETAILS of each part.

---

## Constraints: A-Level Realism Check

Remember that Alejandro is a **Year 13 student**, not a professional software architect. The design must be:

- **Achievable** — Could a student with 2 years of Python experience actually build this?
- **Understandable** — Could a CS teacher moderating this project follow the design?
- **Justified** — Does every design choice have a clear reason tied to the problem/features/criteria?

**Red flags that indicate over-engineering:**
- "The system employs a three-tier architecture with separation of concerns between presentation, business logic, and data access layers" — too enterprise
- "A RESTful API provides endpoints following HATEOAS principles" — too formal
- "Event-driven architecture with asynchronous message passing" — too complex

**Green flags that indicate appropriate depth:**
- "I split the system into five parts because each handles a different feature from my research"
- "The video page uses AJAX instead of reloading because the YouTube player loses its state if the page refreshes"
- "I chose to load all checkpoint data when the page loads rather than querying the database every time the video pauses, because success criterion 11 requires questions to appear within 3 seconds"

---

## Success Criteria for Your Deliverables

Your work will be evaluated on:

1. **Completeness** — Have you designed all required elements (decomposition, flowchart, DFD, Flask routes, component interactions)?
2. **Traceability** — Does your design clearly show HOW each of the 8 features and 13 success criteria will be implemented?
3. **Justification** — Have you explained WHY for every major design decision?
4. **Appropriate scope** — Is the design complex enough to demonstrate A-level understanding but not so complex that it exceeds student capability?
5. **Technical correctness** — Are your DFDs using correct notation? Are your Flask routes RESTful-enough without being over-engineered?
6. **Clarity** — Could the synthesizer organize your design into a clear structure? Could the spec-checker verify it against OCR criteria?

**Quality gate:** The spec-checker will run in **STRICT mode**. If your design is over-engineered (microservices, enterprise patterns) or under-designed (vague descriptions, no subsystems), it will be rejected for revision.

---

## Output Format

Structure your deliverables as follows:

```markdown
# Deep-Thinker Output: System Overview & Decomposition

## 1. System Decomposition

### Subsystem 1: [Name]
**Responsibility:** [What it does]
**Enables features:** [F1, F3, F7]
**Supports success criteria:** [SC1, SC3, SC7, SC9]
**Justification:** [Why this subsystem exists as a separate concern]

[... repeat for each subsystem ...]

**Decomposition justification:** [Why this overall structure?]

## 2. System Flowchart

[Describe the user journey with decision points, processes, and data flows]

## 3. Data Flow Diagram

### Level 0 DFD
[Describe external entities, the system as a single process, data flows in/out]

### Level 1 DFD
[Expand the system into subsystems, show data flows between them]

## 4. Flask Route Structure

### Route 1: `GET /`
**Purpose:** [What this route does]
**Receives:** [URL params, query strings, etc.]
**Returns:** [HTML template, JSON, redirect]
**Justification:** [Why this route is needed]

[... repeat for each route ...]

**Route structure justification:** [Why these routes and not others? How do they map to the user journey?]

## 5. Component Interaction Examples

### Interaction 1: Starting a video session
[Step-by-step description of what happens when a student clicks "Start Session"]

### Interaction 2: Answering a question at a checkpoint
[Step-by-step description of the question-answer-feedback cycle]

### Interaction 3: Viewing session summary and progress
[Step-by-step description of data retrieval and display]

## 6. Key Design Decisions & Justifications

### Decision 1: Client-server communication approach
**Choice:** [AJAX for video page, page loads for navigation]
**Why:** [YouTube player state preservation, simplicity, A-level appropriateness]

### Decision 2: Data loading strategy
**Choice:** [Load checkpoints once vs query on each pause]
**Why:** [Performance — SC11 requires <3 seconds, database queries add latency]

[... include all major decisions ...]

## 7. Success Criteria Traceability

[For each SC1-SC13, briefly explain how your system architecture enables it]

SC1 (Pause at checkpoint): Video Management loads checkpoints, Question Engine monitors playback time via YouTube API, triggers pause when timestamp matches
SC2 (Application questions): Question Engine presents questions from database (question content type is not system design, acknowledged)
[... continue for all 13 ...]

## 8. Feature Implementation Map

[For each F1-F8, show which subsystems and routes implement it]

F1 (Video checkpoint pausing): Video Management subsystem, Question Engine subsystem, routes `/video/<id>` and `/api/checkpoints/<id>`, client-side JS checkpoint monitor
[... continue for all 8 ...]
```

---

## Next Steps After You Complete This

Your output goes to:
1. **synthesizer** — Organizes your decomposition and design into a clear hierarchy, ensures all features are covered
2. **spec-checker (STRICT) + authenticity (parallel)** — Verifies your design is A-level appropriate and sounds like student reasoning
3. **gateway** — Translates your technical design into writing guidance for student-writer
4. **student-writer** — Produces the final Section 2.1 content with integrated diagrams

---

**Ready? Design the system architecture that shows how Alejandro's video learning tool fits together at the highest level. Think like a Year 13 student who understands systems design from the A-level course, not like a professional architect. Justify everything. Map everything back to the features and success criteria from Analysis.**
