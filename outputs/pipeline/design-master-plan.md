# Design Section Master Plan

**Created by:** Workflow Orchestrator
**Date:** 2026-02-12
**Purpose:** Comprehensive plan for producing all Design subsections (Section 2) of the OCR H446/03 NEA
**Status:** PLAN — awaiting approval before execution begins

---

## 1. OCR Spec Requirements for Design

### Mark Allocation

The Design section is marked out of **12 marks** across three bands. It is assessed under **AO3** (Design, program, test, and evaluate a computer system).

### Band Descriptors

**Band 3 (9-12 marks) — What We Are Targeting:**
- Thorough decomposition of the problem into smaller, well-defined parts suitable for computational solutions, with clear justification for decisions made
- A clear and detailed description of the solution structure, explaining and justifying how different parts fit together
- Algorithms described using appropriate methods (pseudocode, flowcharts) that demonstrate how key parts of the solution work, with justification for how they form a complete solution
- Usability features described and justified
- Key variables, data structures, and/or classes identified with clear justification for choices and any necessary validation
- A clear test strategy identifying test data for both iterative development and post-development testing, with justification for the choice of test data

**Band 2 (5-8 marks):**
- Reasonable decomposition with some justification
- Description of solution structure that may lack detail in places
- Some algorithms described but may be incomplete or lack justification
- Some usability features identified
- Key variables/data structures identified but not all justified
- A test strategy with some test data identified but justification may be weak

**Band 1 (1-4 marks):**
- Basic or incomplete decomposition with little justification
- Brief or unclear description of solution structure
- Limited or no algorithmic descriptions
- Few or no usability features discussed
- Key variables/data structures partially identified
- Limited or no test strategy

### What The Examiner Specifically Looks For

Based on OCR guidance and examiner reports:

1. **The design must allow a third party to understand how the solution works** — a moderator reading only the Design section should be able to understand the complete system without seeing any code.

2. **Algorithms must benchmark against A-level CS specification algorithms** — the specification lists: linear search, binary search, hashing, bubble sort, insertion sort, merge sort, quick sort, Dijkstra's, A*, PageRank. A project that does not use at least one algorithm from Groups A/B/C will not attract higher marks.

3. **Justification is the key differentiator** — every design choice must explain WHY, not just WHAT. "I chose a hash table" is Band 1. "I chose a hash table because lookups by video ID need to be O(1) to ensure questions load within the 3-second performance target" is Band 3.

4. **Data structures must be clearly specified** — data dictionary with field names, data types, validation rules. If using a database, ERD with relationships, normalization discussion, and SQL structure.

5. **Design is HOW, not WHAT** — Analysis says "the system must pause videos and ask questions." Design says "when the YouTube player fires an onStateChange event at a checkpoint timestamp, the system calls pauseVideo(), queries the database for the matching question, and renders it in a modal overlay."

6. **Test strategy belongs in Design** — this is often misunderstood. The TEST PLAN (what you will test, what data you will use, expected outcomes) is part of Design. The actual TEST EVIDENCE (screenshots proving tests passed) belongs in Testing.

### Technical Complexity Expectations

For top-band Design marks, the design should demonstrate planned use of:
- At least one complex data structure (dictionary/hash table, linked list, tree, graph, etc.)
- Database operations with SQL (SELECT, INSERT, UPDATE with JOINs)
- An algorithm from the specification (search or sort applied to the domain)
- Validation and error handling strategies
- API integration (YouTube IFrame Player API)
- A web-based user interface

The design should NOT include:
- Enterprise architecture patterns (microservices, message queues)
- Machine learning or neural networks
- Formal Big-O proofs (mentioning complexity informally is fine)
- Cloud deployment architecture
- Authentication beyond basic session management (if included at all)

---

## 2. What The Design Must Build On (From Analysis)

### The 8 Proposed Features (from 1.4)

The Analysis established these features that the Design must show HOW to implement:

1. **Video checkpoint pausing** — pause at predetermined timestamps, display question before continuing
2. **Application-level questions** — questions that test understanding/application, not just recall
3. **Immediate feedback** — tell student whether answer was correct, with explanation
4. **Constructive wrong-answer responses** — help understand the correct answer, not just mark wrong
5. **Student video selection** — students search for and select their own YouTube videos
6. **Session performance summary** — display results after completing a session
7. **Cross-session progress tracking** — store performance data across multiple sessions
8. **Completion indicators** — show when a video session is finished

### The 13 Success Criteria (from 1.6)

Every design decision must enable these criteria. The Design must make it clear HOW each criterion will be met.

**Functional (1-10):**
1. Pause at checkpoint timestamps, display question, require answer before continuing
2. Questions test application/explanation, not just recall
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

### Tech Stack (from 1.5)

- **Backend:** Python with Flask
- **Database:** SQLite (via Python's sqlite3)
- **Frontend:** HTML, CSS, vanilla JavaScript
- **Video API:** YouTube IFrame Player API
- **Development:** VS Code on macOS
- **Target browsers:** Chrome (primary), Firefox

### Scope Boundaries (from 1.7)

The design must NOT include:
- Automatic question generation (requires AI/NLP)
- Adaptive difficulty (algorithm complexity beyond scope)
- Spaced repetition scheduling (algorithm beyond scope)
- User authentication (not in success criteria)
- Offline functionality (YouTube dependency)

---

## 3. Subsection Structure

### Overview

| # | Subsection | Description | Key Deliverables | Words | Pipeline |
|---|---|---|---|---|---|
| 2.1 | System Overview & Decomposition | High-level system architecture, how components connect | System flowchart, decomposition diagram, component descriptions | 500-700 | DESIGN |
| 2.2 | Database Design | Entity-relationship model, table structures, normalization | ERD, data dictionary, normalization discussion, sample SQL | 600-900 | DESIGN (STRICT) |
| 2.3 | Key Algorithms | Pseudocode/flowcharts for core processing logic | 3-4 algorithms in pseudocode, 1-2 flowcharts, justifications | 700-1000 | DESIGN (STRICT) |
| 2.4 | User Interface Design | Wireframes and navigation flow for all key screens | 4-5 annotated wireframes, navigation diagram, usability justification | 500-700 | DESIGN |
| 2.5 | Data Structures & Key Variables | In-memory data structures, key variables, validation rules | Data structure descriptions with justification, validation table | 400-600 | DESIGN |
| 2.6 | Test Strategy | Test plan for iterative and post-development testing | Test plan table (normal/boundary/erroneous data), justification | 400-600 | DESIGN |

**Total estimated: 3,100-4,500 words + diagrams**
**Estimated pages: 12-18 pages (including diagrams, tables, pseudocode)**

---

### 2.1 System Overview & Decomposition

**Purpose:** Show the moderator how the entire system fits together at a high level before diving into details. This is the "map" that makes everything else navigable.

**What to include:**

1. **Decomposition diagram** — Break the system into major subsystems:
   - Video Management (searching, selecting, loading YouTube videos)
   - Question Engine (loading questions at timestamps, presenting them, evaluating answers)
   - Feedback System (immediate correct/incorrect, constructive explanations)
   - Progress Tracking (storing results, calculating performance, displaying history)
   - User Interface (pages, navigation, display logic)

2. **System flowchart** — High-level flow showing how a typical user session works:
   ```
   Student opens tool --> Searches/selects video --> Video loads with checkpoints
   --> Video plays --> Reaches checkpoint --> Video pauses --> Question appears
   --> Student answers --> System evaluates --> Feedback shown --> Video resumes
   --> ... repeats for each checkpoint ... --> Session ends --> Summary shown
   --> Data saved --> Progress updated
   ```

3. **Data flow diagram (Level 0/1)** — Show inputs, processes, outputs, and data stores:
   - External entities: Student, YouTube API
   - Processes: Search videos, Load questions, Evaluate answer, Calculate score, Store progress
   - Data stores: Video/Question database, Session results, Progress history

4. **Component interaction description** — How Flask routes map to functionality, how the frontend communicates with the backend, how the YouTube API is integrated.

**Justification focus:** Why decompose this way? Why these subsystems and not others? How does each subsystem map to the proposed features?

**Key design decisions to make:**
- How many Flask routes are needed and what does each handle?
- Does the frontend communicate with the backend via page loads (server-rendered) or AJAX/fetch calls?
- How does the YouTube IFrame API integrate with the question engine timing?

**Diagrams needed:**
- [ ] Decomposition/hierarchy diagram
- [ ] System flowchart (user journey)
- [ ] Level 0 DFD
- [ ] Level 1 DFD (optional but valuable)

**Mark scheme evidence:** Directly addresses "thorough decomposition" and "clear description of solution structure" from Band 3.

---

### 2.2 Database Design

**Purpose:** Show how persistent data is structured, stored, and accessed. This is typically one of the highest-value subsections because it demonstrates technical depth clearly and concisely.

**What to include:**

1. **Entity-Relationship Diagram** — Show entities and their relationships:
   - **Videos** — stores video metadata (YouTube ID, title, channel, URL)
   - **Questions** — stores questions with timestamps, correct answers, feedback text
   - **Sessions** — stores individual session records (which video, when, overall score)
   - **Responses** — stores individual question responses within a session (question, answer given, correct/incorrect)

2. **Normalization discussion** — Show that the schema is in at least 3NF:
   - 1NF: No repeating groups (questions in their own table, not embedded in videos)
   - 2NF: All non-key attributes depend on the whole key
   - 3NF: No transitive dependencies
   - Explain why normalization matters for this project (data integrity, avoiding update anomalies)

3. **Data dictionary** — For each table, specify:

   | Field | Data Type | Constraints | Validation | Purpose |
   |-------|-----------|-------------|------------|---------|
   | video_id | INTEGER | PRIMARY KEY, AUTOINCREMENT | Not null | Unique identifier |
   | youtube_id | TEXT | NOT NULL, UNIQUE | 11-char string | YouTube video identifier |
   | ... | ... | ... | ... | ... |

4. **Key SQL queries** — Show the most important queries in pseudocode-SQL:
   - Retrieving questions for a video ordered by timestamp
   - Inserting a new session record
   - Calculating session score (aggregate query)
   - Retrieving progress history for a video (JOIN across sessions and responses)

5. **Relationship justification** — Why these entities? Why these relationships? How does this structure support all 13 success criteria?

**Key design decisions to make:**
- How many tables? (Recommend 4: videos, questions, sessions, responses)
- What are the primary/foreign key relationships?
- How to store timestamps (seconds as INTEGER vs formatted string)?
- How to handle the relationship between questions and videos (one-to-many)?
- How to calculate performance metrics from raw response data?

**Diagrams/tables needed:**
- [ ] Entity-Relationship Diagram (ERD) with crow's foot notation
- [ ] Data dictionary (all tables, all fields)
- [ ] Normalization walkthrough (1NF -> 2NF -> 3NF)
- [ ] 3-4 key SQL query examples

**Mark scheme evidence:** Directly addresses "key variables/data structures identified and justified" and demonstrates technical depth through normalization and SQL.

---

### 2.3 Key Algorithms

**Purpose:** Show the core processing logic that makes the system work. This is where the project demonstrates algorithmic thinking and benchmarks against A-level CS specification algorithms.

**What to include:**

1. **Video-Question Synchronization Algorithm** — The core algorithm that monitors video playback and triggers question display at the right timestamps.
   - Input: Current playback time, list of checkpoint timestamps
   - Process: Compare current time against ordered checkpoint list, trigger pause when match found
   - Output: Pause video, display correct question
   - **This involves a search operation** — searching through an ordered list of timestamps to find the next checkpoint. This can be implemented as a **linear search** (checking each timestamp sequentially) or a **binary search** (if checkpoints are sorted, which they are by nature). This is the primary opportunity to demonstrate a specification algorithm.
   - Pseudocode AND flowchart for this algorithm

2. **Answer Evaluation Algorithm** — How the system determines whether a student's answer is correct.
   - For multiple-choice: Direct comparison
   - For short-answer: String matching with normalization (case-insensitive, trim whitespace, handle common variations)
   - Input: Student's answer, correct answer(s)
   - Output: Boolean (correct/incorrect), feedback text
   - Pseudocode for this algorithm

3. **Session Scoring Algorithm** — How the system calculates performance at the end of a session.
   - Input: Array/list of response records (correct/incorrect per question)
   - Process: Count correct, calculate percentage, determine performance category
   - Output: Score summary object/dictionary
   - This naturally uses **array traversal** and **counting** operations
   - Pseudocode for this algorithm

4. **Progress Tracking Algorithm** — How the system aggregates data across sessions to show improvement over time.
   - Input: Historical session records for a given video or subject
   - Process: Query sessions, calculate trends, identify areas of strength/weakness
   - Output: Progress data structure for display
   - Pseudocode for this algorithm

**Specification algorithm justification:**
The checkpoint synchronization algorithm uses **linear search** (or potentially binary search for optimization) through an ordered array of timestamps. This directly maps to the OCR specification's Group A algorithms. The decision between linear and binary search should be justified: linear search is simpler and sufficient for the small number of checkpoints per video (typically 3-10), but binary search could be discussed as an optimization for videos with many checkpoints. This justification shows understanding of algorithm selection — a key Band 3 indicator.

**Key design decisions to make:**
- Linear search vs binary search for checkpoint matching (recommend: justify linear search for simplicity + small N, mention binary search as optimization)
- How to handle the "polling" problem (checking video time continuously vs event-driven)
- How to normalize student answers for comparison (exact match vs fuzzy)
- How to calculate "improvement" across sessions (simple average vs weighted recent)

**Deliverables needed:**
- [ ] Pseudocode: Checkpoint synchronization (with search)
- [ ] Flowchart: Checkpoint synchronization (visual representation)
- [ ] Pseudocode: Answer evaluation
- [ ] Pseudocode: Session scoring
- [ ] Pseudocode: Progress calculation
- [ ] Justification for algorithm choices (especially search algorithm selection)

**Mark scheme evidence:** Directly addresses "algorithms described using appropriate methods" and "justification for how they form a complete solution." The search algorithm connects to OCR specification content.

---

### 2.4 User Interface Design

**Purpose:** Show what the user will see and interact with, demonstrating consideration of usability and user experience. This directly addresses success criterion 13 (navigable without instructions).

**What to include:**

1. **Wireframe: Home/Video Selection Page**
   - Search bar for entering YouTube URL or searching
   - Display of previously used videos (from database)
   - Progress indicators for videos already attempted
   - Clean, simple layout that doesn't feel like a classroom tool (Jordan's feedback)

2. **Wireframe: Video Player Page**
   - Embedded YouTube player (via IFrame API)
   - Question overlay/modal that appears when video pauses
   - Answer input area (text field or multiple choice options)
   - Submit button and feedback display area
   - Progress indicator (e.g., "Question 3 of 7")
   - Checkpoint timeline showing upcoming/completed questions

3. **Wireframe: Question Overlay (Modal)**
   - Question text prominently displayed
   - Answer input field
   - Submit button
   - Post-submission: correct/incorrect indicator + explanation text
   - "Continue watching" button (only appears after answering)

4. **Wireframe: Session Summary Page**
   - Overall score (e.g., "5/7 correct — 71%")
   - Breakdown per question (which were right, which were wrong)
   - For wrong answers: show the question, student's answer, correct answer, and explanation
   - Option to re-watch the video or return to home

5. **Wireframe: Progress Dashboard** (optional but valuable)
   - List of attempted videos with scores
   - Visual progress indicators (improvement over time)
   - Quick access to retry videos where performance was weak

6. **Navigation flow diagram** — How users move between pages:
   ```
   Home --> Video Player --> Session Summary --> Home
                                            --> Video Player (retry)
   Home --> Progress Dashboard --> Video Player (retry specific video)
   ```

7. **Usability justification** — Explain design choices referencing stakeholder feedback:
   - Why the interface is minimal (Jordan: "feels like school" = abandoned)
   - Why question overlay pauses everything (Tyler: "I will always take the easy route")
   - Why feedback is constructive (Mrs. Patterson: learning requires discomfort; Jordan: punitive = abandoned)
   - Why navigation is self-evident (success criterion 13)

**Key design decisions to make:**
- Modal overlay vs separate page for questions?
- How to show checkpoint timeline on the video player?
- How much progress detail on the dashboard?
- Color scheme and visual tone (educational but not school-like)

**Deliverables needed:**
- [ ] Wireframe: Home/Video Selection
- [ ] Wireframe: Video Player with question area
- [ ] Wireframe: Question Overlay (pre and post answer)
- [ ] Wireframe: Session Summary
- [ ] Wireframe: Progress Dashboard (stretch)
- [ ] Navigation flow diagram
- [ ] Usability justification paragraphs

**Mark scheme evidence:** Directly addresses "usability features described and justified." Wireframes with annotations show design thinking.

**NOTE:** Wireframes should be hand-drawn or created with a simple tool (Balsamiq, draw.io, or even PowerPoint). They should look like a student's design sketches, not a professional UI mockup. Annotations explaining design choices are more valuable than visual polish.

---

### 2.5 Data Structures & Key Variables

**Purpose:** Identify the in-memory data structures and important variables the program will use during execution, beyond what's stored in the database. This shows understanding of how data is organized and accessed at runtime.

**What to include:**

1. **Key data structures:**

   - **Checkpoint list** — An ordered array/list of dictionaries, where each dictionary contains a timestamp and question ID. Used by the synchronization algorithm.
     ```
     checkpoints = [
         {"timestamp": 45, "question_id": 1},
         {"timestamp": 120, "question_id": 2},
         {"timestamp": 210, "question_id": 3}
     ]
     ```
     Justify: Why a list of dictionaries? (Ordered for sequential/search access, dictionary for quick field access, natural representation of timestamp-question pairs)

   - **Session state dictionary** — Holds the current session's live data in memory:
     ```
     session_state = {
         "video_id": 5,
         "current_checkpoint": 0,
         "responses": [],
         "start_time": "2025-03-15T14:30:00",
         "completed": False
     }
     ```
     Justify: Why a dictionary? (Key-value access for different session attributes, mutable for real-time updates)

   - **Response record** — Structure for each individual answer:
     ```
     response = {
         "question_id": 2,
         "student_answer": "supply and demand",
         "correct": True,
         "timestamp_answered": 125
     }
     ```

2. **Key variables table:**

   | Variable | Type | Purpose | Scope | Validation |
   |----------|------|---------|-------|------------|
   | current_time | Float | Current video playback position in seconds | Video player (JS) | >= 0 |
   | next_checkpoint_index | Integer | Index of next checkpoint to trigger | Video player (JS) | 0 to len(checkpoints)-1 |
   | is_paused | Boolean | Whether video is currently paused for a question | Video player (JS) | True/False |
   | score | Integer | Running count of correct answers in session | Session (Python) | >= 0 |
   | total_questions | Integer | Total checkpoints in current video | Session (Python) | > 0 |

3. **Validation rules:**

   | Input | Validation | Reason |
   |-------|-----------|--------|
   | YouTube URL/ID | Regex match for valid YouTube ID format (11 chars, alphanumeric + hyphens) | Prevent invalid API calls |
   | Student answer | Not empty, max 500 characters | Prevent blank submissions and overflow |
   | Timestamp | Integer >= 0, less than video duration | Ensure checkpoint is within video bounds |
   | Question text | Not empty, max 1000 characters | Ensure questions are provided |

4. **Distinction between client-side and server-side variables** — Important for this project because the video player runs in JavaScript (client) while data processing happens in Python (server). Show which variables live where and how they communicate.

**Key design decisions to make:**
- Which data lives client-side (JS) vs server-side (Python)?
- How are checkpoints transferred from server to client? (JSON via Flask route)
- What validation happens client-side vs server-side? (Both — client for UX, server for security)

**Deliverables needed:**
- [ ] Data structure descriptions with justification (3-4 structures)
- [ ] Key variables table
- [ ] Validation rules table
- [ ] Client/server variable mapping

**Mark scheme evidence:** Directly addresses "key variables/data structures identified with justification" and "validation" from Band 3.

---

### 2.6 Test Strategy

**Purpose:** Define WHAT will be tested, with WHAT data, and WHY — before any development begins. This is the plan, not the evidence. The actual test execution and screenshots go in the Testing section.

**What to include:**

1. **Testing approach overview** — Explain the two phases:
   - **Iterative testing** — testing during development as each feature is built
   - **Post-development testing** — systematic testing against all success criteria after the system is complete

2. **Test plan table** — For each success criterion, define tests:

   | Test # | Success Criterion | Test Description | Test Type | Test Data | Expected Outcome |
   |--------|------------------|------------------|-----------|-----------|------------------|
   | T1 | SC1 (Pause at checkpoint) | Play video with 3 checkpoints, verify pause at each | Normal | Video with checkpoints at 30s, 60s, 90s | Video pauses at each timestamp, question displays |
   | T2 | SC1 (Pause at checkpoint) | Enter video with no checkpoints | Boundary | Video with 0 checkpoints | Video plays without interruption, message shown |
   | T3 | SC3 (Immediate feedback) | Answer correctly, verify feedback | Normal | Correct answer for Q1 | "Correct" message with green indicator |
   | T4 | SC3 (Immediate feedback) | Answer incorrectly, verify feedback | Normal | Wrong answer for Q1 | "Incorrect" message with explanation shown |
   | T5 | SC5 (Video selection) | Search for valid YouTube video | Normal | "dQw4w9WgXcQ" (valid ID) | Video loads and plays |
   | T6 | SC5 (Video selection) | Enter invalid YouTube URL | Erroneous | "not_a_real_id" | Error message, no crash |
   | T7 | SC11 (3-second load) | Time question display after checkpoint | Performance | Video at checkpoint | Question appears within 3 seconds |
   | T8 | SC12 (Browser compat) | Run full session in Firefox | Compatibility | Same test data as T1 | Same behavior as Chrome |
   | ... | ... | ... | ... | ... | ... |

3. **Test data justification** — For each category of test data, explain WHY:
   - **Normal data**: Typical expected inputs (valid YouTube IDs, reasonable answers, standard checkpoints) — tests that the system works under expected conditions
   - **Boundary data**: Edge cases (0 checkpoints, 1 checkpoint, very long video, empty answer, maximum-length answer) — tests system limits
   - **Erroneous data**: Invalid inputs (malformed URLs, SQL injection attempts, empty submissions, non-existent video IDs) — tests error handling

4. **Iterative testing strategy** — What will be tested during development:
   - Each Flask route tested as it's built
   - Database operations tested with sample data before UI is connected
   - YouTube API integration tested with known videos
   - Question display/timing tested with controlled checkpoint data
   - Each feature tested against its success criteria before moving to the next

**Key design decisions to make:**
- How many tests per success criterion? (Recommend 2-4: normal, boundary, erroneous where applicable)
- What specific test data to use? (Real but reproducible — specific YouTube video IDs, specific question texts)
- How to test the 3-second performance criterion? (Browser dev tools timeline, manual timing)

**Deliverables needed:**
- [ ] Testing approach overview (iterative + post-development)
- [ ] Complete test plan table (20-30 tests covering all 13 success criteria)
- [ ] Test data justification (normal/boundary/erroneous)
- [ ] Iterative testing strategy outline

**Mark scheme evidence:** Directly addresses "test strategy identifying test data for iterative and post-development testing with justification." This is explicitly assessed in the Design mark band descriptors.

---

## 4. Key Design Decisions Summary

These are the major decisions that need to be made and justified across the Design section:

| Decision | Options | Recommended | Justification |
|----------|---------|-------------|---------------|
| Client-server communication | Full page reloads vs AJAX/fetch | AJAX/fetch for video page, page loads for navigation | Video page must stay loaded (YouTube player state); other pages can reload |
| Database structure | Single table vs normalized multi-table | 4 normalized tables (3NF) | Data integrity, avoid redundancy, clear relationships |
| Checkpoint search algorithm | Linear search vs binary search | Linear search (justify simplicity for small N) | Checkpoints per video typically 3-10, linear is O(n) where n is tiny |
| Question type | Multiple choice only vs mixed (MCQ + short answer) | Mixed | MCQ for recall, short answer for application (success criterion 2) |
| Timestamp storage | Formatted string vs integer (seconds) | Integer (seconds) | Easier comparison in algorithm, YouTube API returns seconds |
| Answer matching | Exact match vs normalized comparison | Normalized (case-insensitive, trimmed) | Reduces false negatives from trivial differences |
| Question overlay | Modal over video vs separate page section | Modal overlay | Keeps video visible, maintains context, feels integrated |
| Session data persistence | Cookies vs database | Database (SQLite) | Persistent across sessions, supports progress tracking |
| Progress calculation | Simple average vs weighted recent | Simple average per video | Achievable complexity, clear metric, avoid over-engineering |

---

## 5. Pipeline Plan

### Per-Subsection Agent Sequences

**2.1 System Overview & Decomposition**
```
Classification: DESIGN
Workflow: DESIGN WORKFLOW

00-task-frame (orchestrator)
  |
01-deep-thinker — Decompose system into subsystems, design data flow,
                   determine Flask route structure, plan component interactions
  |
02-synthesizer — Organize decomposition into clear hierarchy,
                  ensure all features are covered by subsystems
  |
03-spec-checker (STRICT) + 03-authenticity (parallel)
    spec-checker: Verify decomposition is A-level appropriate, DFD uses correct notation
    authenticity: Ensure system description sounds like student reasoning, not architect
  |
04-gateway — Create writing guidance for system overview with diagram instructions
  |
05-student-writer — Produce 2.1 content with integrated diagrams

Skipped: researcher (not needed — no external research required)
Special conditions: spec-checker STRICT (risk of over-engineering system architecture)
```

**2.2 Database Design**
```
Classification: DESIGN
Workflow: DESIGN WORKFLOW (STRICT)

00-task-frame (orchestrator)
  |
01-deep-thinker — Design entity-relationship model, determine tables/fields,
                   normalize to 3NF, draft key SQL queries, design data dictionary
  |
02-spec-checker (STRICT) + 02-authenticity (parallel)
    spec-checker: Verify normalization is correct, SQL is A-level appropriate,
                  not over-engineered (no stored procedures, triggers, views)
    authenticity: Ensure database design shows student-level reasoning
  |
03-gateway — Create writing guidance for database section with ERD/table instructions
  |
04-student-writer — Produce 2.2 content with ERD, data dictionary, SQL examples

Skipped: researcher (not needed), synthesizer (single focus area)
Special conditions: spec-checker STRICT + CRITICAL (database design is technically dense)
```

**2.3 Key Algorithms**
```
Classification: DESIGN
Workflow: DESIGN WORKFLOW (STRICT)

00-task-frame (orchestrator)
  |
01-deep-thinker — Design all 4 algorithms, write pseudocode, determine which
                   gets a flowchart, justify search algorithm choice against spec
  |
02-synthesizer — Ensure algorithms cover all system functions, check for gaps,
                  organize presentation order (most important first)
  |
03-spec-checker (STRICT) + 03-authenticity (CRITICAL, parallel)
    spec-checker: Verify algorithms are A-level appropriate, pseudocode follows
                  conventions, at least one spec algorithm is used, complexity noted
    authenticity: CRITICAL — pseudocode must look student-written (common mistakes,
                  iterative refinement shown, not over-polished)
  |
04-gateway — Create writing guidance for algorithm presentation with pseudocode format
  |
05-student-writer — Produce 2.3 content with pseudocode, flowchart, justifications

Skipped: researcher (not needed)
Special conditions: authenticity CRITICAL (algorithms are highly scrutinized for AI)
```

**2.4 User Interface Design**
```
Classification: DESIGN
Workflow: DESIGN WORKFLOW

00-task-frame (orchestrator)
  |
01-deep-thinker — Design page layouts, navigation flow, determine what each
                   screen shows, map usability features to stakeholder feedback
  |
02-spec-checker (STRICT) + 02-authenticity (parallel)
    spec-checker: Verify UI design addresses usability criteria, all success
                  criteria have a visible UI element enabling them
    authenticity: Ensure UI reasoning references real stakeholder quotes naturally
  |
03-gateway — Create writing guidance for UI section with wireframe descriptions
  |
04-student-writer — Produce 2.4 content with wireframe descriptions and annotations

Skipped: researcher (not needed), synthesizer (single focus area)
Special conditions: Wireframes should be DESCRIBED in text (student will draw them separately).
                    Student-writer produces annotated descriptions, not actual drawings.
NOTE: Alejandro will need to create actual wireframe drawings/sketches separately.
      The pipeline produces the textual design + annotations; the visual artifacts
      are created outside the pipeline.
```

**2.5 Data Structures & Key Variables**
```
Classification: DESIGN
Workflow: DESIGN WORKFLOW

00-task-frame (orchestrator)
  |
01-deep-thinker — Identify all key data structures, map client-side vs server-side,
                   determine validation rules, justify structure choices
  |
02-spec-checker (STRICT) + 02-authenticity (parallel)
    spec-checker: Verify data structures are A-level appropriate, validation
                  is comprehensive, client/server distinction is clear
    authenticity: Ensure justifications show student thinking process
  |
03-gateway — Create writing guidance for data structures section
  |
04-student-writer — Produce 2.5 content with structure descriptions and tables

Skipped: researcher (not needed), synthesizer (straightforward)
Special conditions: spec-checker STRICT (data structures are a core assessment target)
```

**2.6 Test Strategy**
```
Classification: TESTING (within Design)
Workflow: TESTING WORKFLOW

00-task-frame (orchestrator)
  |
01-deep-thinker — Design comprehensive test plan covering all 13 success criteria,
                   select appropriate test data (normal/boundary/erroneous),
                   plan iterative testing approach
  |
02-spec-checker (STRICT)
    spec-checker: Verify all success criteria have corresponding tests,
                  normal/boundary/erroneous data types present,
                  test data is specific and justified, iterative testing included
  |
03-gateway — Create writing guidance for test plan with table format
  |
04-student-writer — Produce 2.6 content with test plan table and justifications

Skipped: researcher (not needed), synthesizer (not needed), authenticity (test plans
          are technical and less scrutinized for voice — spec compliance matters more)
Special conditions: spec-checker STRICT (test plan must be comprehensive and specific)
```

---

## 6. Execution Order

### Dependencies

```
2.1 System Overview        (foundation — everything else references this)
 |
 +--> 2.2 Database Design  (needs to know the system structure)
 |
 +--> 2.3 Key Algorithms   (needs to know data flow from 2.1, structures from 2.2)
 |         |
 |         +--> 2.5 Data Structures  (algorithms inform what structures are needed)
 |
 +--> 2.4 UI Design        (needs to know what functions exist from 2.1)
 |
 +--> 2.6 Test Strategy    (needs to know ALL of the above to write comprehensive tests)
```

### Recommended Execution Phases

**Phase 1: Foundation**
- Execute 2.1 System Overview & Decomposition
- This establishes the vocabulary and structure everything else builds on

**Phase 2: Core Technical Design (parallel where possible)**
- Execute 2.2 Database Design (independent once 2.1 exists)
- Execute 2.4 UI Design (independent once 2.1 exists)
- These two can run in parallel as they address different dimensions

**Phase 3: Algorithmic Design**
- Execute 2.3 Key Algorithms (needs 2.1 for system context, benefits from 2.2 for data structures)
- Execute 2.5 Data Structures & Key Variables (closely related to 2.3, benefits from 2.2)
- These should be sequential (2.3 then 2.5) as the algorithms inform the data structures

**Phase 4: Test Strategy**
- Execute 2.6 Test Strategy (needs all previous subsections to write comprehensive tests)
- This MUST be last because it references every other subsection

**Phase 5: Integration Review**
- Review all subsections for consistency
- Verify cross-references (algorithms reference correct database fields, UI shows correct data structures, test plan covers all algorithms)
- Final authenticity pass
- Final spec compliance check

### Estimated Timeline

| Phase | Subsection(s) | Estimated Duration |
|-------|--------------|-------------------|
| Phase 1 | 2.1 System Overview | 1 session |
| Phase 2 | 2.2 Database + 2.4 UI (parallel) | 1-2 sessions |
| Phase 3 | 2.3 Algorithms + 2.5 Data Structures | 1-2 sessions |
| Phase 4 | 2.6 Test Strategy | 1 session |
| Phase 5 | Integration Review | 1 session |
| **Total** | | **5-7 sessions** |

---

## 7. Scope Calibration

### What Is Appropriate for A-Level (Include)

- 4 database tables with clear relationships (normalized to 3NF)
- Pseudocode using standard conventions (indentation, clear variable names, comments)
- At least one flowchart for the most complex algorithm
- ERD with crow's foot notation
- Decomposition showing 4-6 subsystems
- DFD (Level 0 minimum, Level 1 ideal)
- Wireframes for 4-5 key screens
- Test plan with 20-30 specific tests
- Linear search or binary search as the specification algorithm
- Discussion of why certain data structures were chosen
- Validation rules for all user inputs
- Clear distinction between client-side and server-side processing

### What Is Too Simple (Avoid)

- Only 1-2 database tables with no relationships
- Algorithms described in plain English only (no pseudocode)
- No diagrams at all
- "I will test it works" as a test strategy
- No justification for any design choices
- Variables listed without types or purpose
- UI described in text only with no wireframes
- No mention of validation or error handling

### What Is Too Complex (Avoid)

- Microservice architecture with API gateways
- Formal UML sequence diagrams with message passing protocols
- Class hierarchy with abstract classes, interfaces, and design patterns (unless genuinely using OOP, which this project likely won't since Flask is primarily procedural)
- Stored procedures, database triggers, or views in SQLite
- Caching strategies, connection pooling, or query optimization
- Formal Big-O proofs with mathematical notation
- Security audit or threat modelling
- Load testing or performance benchmarking methodology
- RESTful API specification with HTTP methods and status codes (just describe the routes simply)
- Docker/containerization or deployment architecture

### Grey Areas (Handle Carefully)

| Element | Verdict | Reasoning |
|---------|---------|-----------|
| OOP / Classes | Include IF genuinely used | If Flask app uses classes for data models, show them. If not, don't force OOP. |
| Hash tables | Mention naturally | Python dictionaries ARE hash tables. Mention this when justifying dict usage. |
| API error handling | Include briefly | YouTube API can fail. Show awareness, don't over-engineer. |
| Responsive design | Mention briefly | Note that CSS should work on different screen sizes. Don't design full responsive layouts. |
| Session management | Include simply | Flask sessions for tracking current user state. Don't build auth. |
| Question creation interface | Design simply | Success criterion 10 requires it. Keep it basic — a form, not a CMS. |

---

## 8. Cross-Section Traceability

Every design element should trace back to the Analysis and forward to Development:

| Analysis Feature | Design Subsection | What Gets Designed |
|-----------------|-------------------|-------------------|
| F1: Video checkpoint pausing | 2.1 (system flow), 2.3 (sync algorithm), 2.4 (player UI) | Synchronization algorithm, player wireframe |
| F2: Application-level questions | 2.2 (question table), 2.4 (question overlay UI) | Question data structure, overlay wireframe |
| F3: Immediate feedback | 2.3 (evaluation algorithm), 2.4 (feedback UI) | Answer evaluation algorithm, feedback display |
| F4: Constructive wrong-answer responses | 2.2 (feedback field in questions table), 2.4 (feedback UI) | Database field for explanations, feedback wireframe |
| F5: Student video selection | 2.1 (video management subsystem), 2.2 (videos table), 2.4 (home page UI) | Search/select flow, video data structure, home wireframe |
| F6: YouTube integration | 2.1 (API integration), 2.3 (sync algorithm) | API integration design, IFrame setup |
| F7: Session summary | 2.3 (scoring algorithm), 2.4 (summary UI) | Score calculation, summary wireframe |
| F8: Cross-session progress | 2.2 (sessions + responses tables), 2.3 (progress algorithm), 2.4 (dashboard UI) | Database schema, progress calculation, dashboard wireframe |
| SC10: Question creation | 2.2 (data model), 2.4 (creation UI) | Input form design, database insertion |
| SC11: 3-second load | 2.3 (algorithm efficiency), 2.6 (performance test) | Algorithm design choices, performance test data |
| SC12: Chrome + Firefox | 2.4 (cross-browser UI), 2.6 (compatibility tests) | Browser-compatible design, compatibility tests |
| SC13: No-instructions navigation | 2.4 (usability design) | Intuitive layout, clear labels |

---

## 9. Writing Standards for Design Section

### Tone and Voice

The Design section should sound more technical than Analysis but still authentically student-written. Key characteristics:

- **Show the thinking process**: "I considered using a single table for everything, but realised this would mean repeating the video title every time a question is stored. Splitting into separate tables avoids this — which I later learned is called normalization to third normal form."
- **Justify decisions naturally**: "I chose a dictionary for the session state because I need to access different pieces of data by name (like 'score' or 'current_checkpoint') rather than by position in a list."
- **Reference the Analysis**: "Since success criterion 11 requires questions to load within 3 seconds, the checkpoint search needs to be efficient — but with only 3-10 checkpoints per video, even a linear search would be effectively instant."
- **Show iteration**: "My first version of this algorithm checked every timestamp on every time update, but I realised I only need to track the next upcoming checkpoint, which simplifies the logic significantly."
- **Acknowledge limitations of design**: "This approach assumes checkpoints are already sorted by timestamp, which they should be if entered correctly — but I've added a sort step just in case."

### What NOT to Sound Like

- Enterprise architect: "The system employs a three-tier architecture with a clear separation of concerns between the presentation layer, business logic layer, and data access layer."
- Textbook: "According to Codd's twelve rules of relational databases, a relation in third normal form..."
- AI: "The algorithm leverages efficient data retrieval mechanisms to ensure optimal performance across heterogeneous computing environments."

### Diagram Standards

- Diagrams should use correct notation but don't need to be professionally produced
- ERDs: Use crow's foot notation (taught in OCR spec)
- Flowcharts: Use standard symbols (process, decision, I/O, terminator)
- DFDs: Use correct notation (external entities, processes, data stores, data flows)
- Pseudocode: Follow OCR conventions (indented, using WHILE/FOR/IF/FUNCTION keywords)
- All diagrams must have titles and be referenced in the text

---

## 10. Risk Management

### High-Priority Risks

**Risk:** Over-engineering the system architecture
**Impact:** HIGH (loses marks for exceeding A-level scope, appears inauthentic)
**Mitigation:** spec-checker STRICT mode on 2.1, explicit scope boundaries, avoid enterprise patterns
**Monitor:** Phase 1 quality gate

**Risk:** Database design too complex or too simple
**Impact:** HIGH (database is a core technical demonstration)
**Mitigation:** Target exactly 4 tables, normalize to 3NF but no further, include but don't over-elaborate SQL
**Monitor:** Phase 2 quality gate

**Risk:** Algorithms not benchmarked against specification
**Impact:** HIGH (OCR explicitly states projects without specification algorithms don't attract higher marks)
**Mitigation:** Build checkpoint synchronization around linear/binary search, explicitly reference specification
**Monitor:** Phase 3 quality gate

**Risk:** Test plan not comprehensive enough
**Impact:** MEDIUM (weak test plan affects both Design marks and Testing section)
**Mitigation:** Map every success criterion to at least 2 tests, ensure all three data types present
**Monitor:** Phase 4 quality gate

**Risk:** UI design feels generic
**Impact:** MEDIUM (missed opportunity to show stakeholder-informed design)
**Mitigation:** Reference specific stakeholder quotes in UI justification, show how design addresses their concerns
**Monitor:** Phase 2 quality gate

**Risk:** Inconsistency across subsections
**Impact:** MEDIUM (algorithms reference different variable names than data structures section)
**Mitigation:** Integration review in Phase 5, cross-reference check
**Monitor:** Phase 5 integration review

---

## 11. Conditional Routing Rules

**IF deep-thinker over-engineers the system architecture in 2.1:**
--> spec-checker rejects with STRICT feedback
--> deep-thinker revises with scope constraints
--> Re-check before proceeding

**IF database design is missing normalization in 2.2:**
--> spec-checker flags as missing requirement
--> deep-thinker adds normalization discussion
--> Re-check

**IF algorithms don't include a specification algorithm in 2.3:**
--> spec-checker BLOCKS pipeline
--> deep-thinker redesigns checkpoint sync to explicitly use linear/binary search
--> Must pass before proceeding

**IF test plan doesn't cover all 13 success criteria in 2.6:**
--> spec-checker returns to deep-thinker with gap list
--> Deep-thinker fills gaps
--> Re-check

**IF authenticity flags pseudocode as too polished in 2.3:**
--> Gateway adjusts writing guidance to include iteration/refinement narrative
--> Student-writer shows design evolution, not just final version

**IF integration review finds cross-reference inconsistencies in Phase 5:**
--> Gateway produces consistency fix list
--> Student-writer revises affected subsections

---

## 12. Output Destinations

### Pipeline Working Files
```
/Users/king/nea-project/outputs/pipeline/design-2-1-system-overview/
/Users/king/nea-project/outputs/pipeline/design-2-2-database-design/
/Users/king/nea-project/outputs/pipeline/design-2-3-key-algorithms/
/Users/king/nea-project/outputs/pipeline/design-2-4-ui-design/
/Users/king/nea-project/outputs/pipeline/design-2-5-data-structures/
/Users/king/nea-project/outputs/pipeline/design-2-6-test-strategy/
```

### Final Outputs
```
/Users/king/nea-project/outputs/design/2-1-system-overview.md
/Users/king/nea-project/outputs/design/2-2-database-design.md
/Users/king/nea-project/outputs/design/2-3-key-algorithms.md
/Users/king/nea-project/outputs/design/2-4-ui-design.md
/Users/king/nea-project/outputs/design/2-5-data-structures.md
/Users/king/nea-project/outputs/design/2-6-test-strategy.md
```

---

## 13. Quality Gates Summary

### After Phase 1 (System Overview complete):
- [ ] System decomposed into 4-6 clear subsystems
- [ ] DFD uses correct notation
- [ ] System flowchart shows complete user journey
- [ ] All 8 features are covered by subsystems
- [ ] Flask route structure is clear
- [ ] Client-server communication approach is justified
- [ ] Complexity is A-level appropriate

### After Phase 2 (Database + UI complete):
- [ ] ERD has 4 tables with correct relationships
- [ ] Data dictionary covers all fields with types and validation
- [ ] Normalization to 3NF is demonstrated and explained
- [ ] Key SQL queries are shown
- [ ] 4-5 wireframes cover all key screens
- [ ] Navigation flow is clear
- [ ] Usability features reference stakeholder feedback
- [ ] All 13 success criteria have a visible path to implementation

### After Phase 3 (Algorithms + Data Structures complete):
- [ ] 3-4 algorithms presented in pseudocode
- [ ] At least 1 flowchart for the most complex algorithm
- [ ] At least 1 specification algorithm (linear/binary search) is used and justified
- [ ] Algorithm efficiency is discussed informally
- [ ] Key data structures are identified with justification
- [ ] Client/server variable split is clear
- [ ] Validation rules are comprehensive

### After Phase 4 (Test Strategy complete):
- [ ] All 13 success criteria have corresponding tests
- [ ] Normal, boundary, and erroneous data types are all present
- [ ] Test data is specific (actual values, not "some data")
- [ ] Both iterative and post-development testing are planned
- [ ] Test data choices are justified

### After Phase 5 (Integration Review):
- [ ] Variable names are consistent across subsections
- [ ] Database fields referenced in algorithms match the data dictionary
- [ ] UI wireframes show elements for all designed features
- [ ] Test plan covers all algorithms and database operations
- [ ] Cross-section traceability is verifiable (Analysis -> Design)
- [ ] Authentic student voice throughout
- [ ] No enterprise-level complexity
- [ ] Total word count is 3,100-4,500 + diagrams

---

## Appendix: Success Criteria Coverage Matrix

This matrix must be verifiable after all subsections are complete:

| SC# | 2.1 Overview | 2.2 Database | 2.3 Algorithms | 2.4 UI | 2.5 Data Structures | 2.6 Tests |
|-----|:---:|:---:|:---:|:---:|:---:|:---:|
| 1 (Checkpoint pause) | Flow | Questions table | Sync algorithm | Player wireframe | Checkpoint list | T1, T2 |
| 2 (Application questions) | - | Question types | - | Question overlay | - | T9, T10 |
| 3 (Immediate feedback) | Flow | - | Eval algorithm | Feedback display | Response record | T3, T4 |
| 4 (Constructive feedback) | - | Feedback field | - | Feedback display | - | T11 |
| 5 (Video selection) | Subsystem | Videos table | - | Home wireframe | - | T5, T6 |
| 6 (YouTube works) | API integration | - | Sync algorithm | Player embed | - | T12 |
| 7 (Session summary) | Flow | Sessions table | Scoring algorithm | Summary wireframe | Session state | T13 |
| 8 (Progress tracking) | Subsystem | Sessions + Responses | Progress algorithm | Dashboard wireframe | - | T14, T15 |
| 9 (Completion indicator) | Flow | - | - | Player wireframe | Session state | T16 |
| 10 (Question creation) | Subsystem | All tables | - | Creation UI | - | T17, T18 |
| 11 (3-sec load) | - | - | Algorithm efficiency | - | - | T7 |
| 12 (Chrome + Firefox) | - | - | - | Cross-browser | - | T8 |
| 13 (No instructions) | - | - | - | Usability design | - | T19 |

---

*This plan should be treated as the definitive structure document for the Design section. Once approved, subsections will be executed through the pipeline in the order specified. Each subsection's task frame will reference this plan.*
