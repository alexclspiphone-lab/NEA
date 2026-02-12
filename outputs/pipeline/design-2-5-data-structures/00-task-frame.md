# Task Frame: 2.5 Data Structures & Key Variables

**Created by:** Workflow Orchestrator
**Date:** 2026-02-12
**Status:** READY FOR DEEP-THINKER (blocked until 2.3 completes)

---

## Task Definition

**TASK:** Identify and justify all key in-memory data structures and variables the system uses at runtime (beyond what is stored in the database), including the client/server split, validation rules, and how data moves between JavaScript and Python.

**SECTION:** Design 2.5 — Data Structures & Key Variables

**CLASSIFICATION:** DESIGN (STRICT)

---

## Spec Requirements

- **AO3 (Band 3, 9-12 marks):** "Key variables, data structures, and/or classes identified with clear justification for choices and any necessary validation."
- Variables must have: name, type, purpose, scope, validation constraints.
- Data structures must be justified — WHY this structure over alternatives (e.g., "a list of dictionaries because the data is ordered and each item has named fields").
- Validation rules must cover all user inputs with reasons for each rule.
- The distinction between client-side (JavaScript) and server-side (Python) variables is essential for this project because the architecture spans both.

---

## What the Deep-Thinker Must Produce

### 1. Key Data Structures (3-4 structures with justification):

**Checkpoint List (client-side JavaScript)**
- An ordered array of objects, where each object contains a timestamp and question data.
- Loaded from Flask via `/api/checkpoints/<video_id>` as JSON, parsed into JavaScript.
- Used by the synchronization algorithm (2.3) to determine when to pause.
- Justify: why an ordered array of objects? (Sequential access for the linear search algorithm, object structure for named field access, ordered by timestamp for chronological processing.)

**Session State (server-side Python / Flask session or module variable)**
- A dictionary holding the current session's live data: video_id, session_id, current checkpoint index, list of responses so far.
- Updated as answers come in via `/api/submit-answer`.
- Justify: why a dictionary? (Key-value access for different attributes, mutable for real-time updates, natural representation of named session properties.)

**Response Record (used in both client and server)**
- Structure for each individual answer: question_id, student_answer, is_correct, timestamp_answered.
- Created when an answer is submitted, stored in the answers database table.
- Justify: why this structure? (Maps directly to the answers table schema from 2.2, contains exactly the data needed for both immediate feedback and session summary.)

**Video Metadata (server-side, passed to templates)**
- Dictionary containing video information for display: video_id, youtube_id, title, channel_name.
- Retrieved from the videos table, passed to Jinja2 templates or returned as JSON.
- Justify: why separate from the database row? (Flask templates need a Python dictionary, not a raw database cursor row.)

### 2. Key Variables Table:
For each important variable across the system, document:
- Variable name
- Data type
- Purpose
- Scope (client JS / server Python / both)
- Validation rules

Critical variables to include:
- `currentTime` (Float, JS) — current video playback position
- `nextCheckpointIndex` (Integer, JS) — index tracking which checkpoint to trigger next
- `isPaused` (Boolean, JS) — whether video is paused for a question
- `checkpoints` (Array of Objects, JS) — the pre-loaded checkpoint data
- `sessionId` (Integer, Python) — current session's database ID
- `score` (Integer, Python) — running count of correct answers
- `totalQuestions` (Integer, Python) — total checkpoints in session

### 3. Validation Rules Table:
For each user input, document:
- What is being validated
- Validation rule(s)
- Why this validation matters
- Where validation occurs (client, server, or both)

Inputs to validate:
- YouTube URL/ID (regex match for valid format, 11-char alphanumeric)
- Student answer text (not empty, max length, no empty whitespace-only submissions)
- Checkpoint timestamp (integer >= 0, less than video duration)
- Question text (not empty, max length)
- Correct answer (not empty)
- Feedback text (not empty)

### 4. Client/Server Variable Mapping:
- Show which variables live in JavaScript (browser) vs Python (Flask server)
- Explain HOW data moves between them: JSON via AJAX for the video player page, Jinja2 template rendering for other pages
- Highlight that checkpoint data flows: Database (Python) -> JSON API -> JavaScript array
- Highlight that answer data flows: JavaScript form data -> AJAX POST -> Python -> Database

---

## Analysis Content to Reference

### From 2.1 (System Overview — COMPLETE):
- **Pre-loading decision:** "I load all checkpoint data — timestamps, questions, correct answers, feedback text — when the video player page first loads, so it all sits in the browser's memory." This directly defines the checkpoint list structure.
- **AJAX communication:** Answer submission via AJAX means session state must be maintained server-side (the page doesn't reload, so Flask needs to track the session_id).
- **Immediate save:** "I also decided to save each answer to the database immediately when it's submitted." This means the response record flows: JS -> AJAX -> Python -> SQLite on every answer.
- **Client/server insight:** "the YouTube player runs in the browser as a JavaScript object, not on the server" — timing and playback variables MUST be client-side.

### From 2.2 (Database Design — in validation):
- **Table schemas define the persistent versions of these structures:**
  - The checkpoint list is the in-memory JavaScript representation of rows from the `questions` table (Query 1).
  - The response record maps to the `answers` table row.
  - Session state maps to data in the `sessions` table.
- **Field names to match:** timestamp_seconds, question_text, correct_answer, feedback_text, question_type, options, is_correct, student_answer, youtube_id, title, channel_name.
- **Data types to match:** timestamp_seconds is INTEGER, is_correct is INTEGER (0/1), question_type is TEXT.

### From 2.3 (Key Algorithms — NOT YET COMPLETE, will be available):
- **Checkpoint synchronization algorithm** defines exactly how the checkpoint list is traversed (linear search) and what variables are needed (nextCheckpointIndex, currentTime, isPaused).
- **Answer evaluation algorithm** defines how student_answer is compared to correct_answer and what normalization occurs.
- **Session scoring algorithm** defines how score is calculated from the answers array.
- **The algorithms in 2.3 USE the data structures defined here.** There must be perfect consistency between the variable names in 2.3's pseudocode and the structures in 2.5.

### From Analysis:
- **SC11 (3-second load):** Pre-loading the checkpoint list into browser memory is why questions appear instantly.
- **SC12 (Chrome + Firefox):** JavaScript data structures must use standard APIs (no browser-specific features).
- **SC13 (No-instructions UI):** Validation should produce clear error messages, not cryptic failures.

---

## Scope Constraints (A-Level Appropriate)

### IN SCOPE:
- 3-4 key data structures with justification for why each structure type was chosen
- Key variables table with type, purpose, scope, validation
- Validation rules table for all user inputs
- Client/server variable mapping showing data flow between JS and Python
- Python dictionaries described as hash tables (showing OCR specification knowledge)
- Simple examples of what the data looks like (sample checkpoint list, sample session state)

### OUT OF SCOPE:
- Class definitions or OOP (Flask app is primarily procedural — 2.1 established this)
- Abstract data types (stacks, queues, linked lists, trees) — none are genuinely used
- Memory management or garbage collection discussion
- Performance optimization of data structures
- Caching strategies
- Type annotations or TypeScript-style typing for JavaScript
- Implementation code — describe structures, don't write Python/JS code (that's Development)

### BOUNDARY (Grey Areas):
- **Hash table mention:** Python dictionaries ARE hash tables. Mention this fact when justifying dictionary usage — it connects to OCR specification content without forcing an unnatural structure. "Python dictionaries are implemented as hash tables, which means looking up a value by its key is effectively instant."
- **Flask session object:** Flask has a built-in `session` object for per-user state. Briefly mention if relevant, but don't build a full session management system. The master plan excludes authentication.
- **JSON serialization:** Briefly note that data moves between Python dicts and JavaScript objects via JSON, which preserves structure. Don't elaborate on JSON parsing mechanics.

---

## Key Design Decisions (from Master Plan)

| Decision | Recommendation | Why |
|----------|---------------|-----|
| Checkpoint storage | Array of objects (JS) / list of dicts (Python) | Ordered for sequential access, objects for named fields |
| Session tracking | Server-side dictionary + database | Server is authoritative; DB for persistence; dict for fast access |
| Validation location | Both client and server | Client for UX (instant feedback), server for security (can't trust client) |
| Data transfer format | JSON via AJAX for video page | Page must stay loaded (YouTube player state); JSON is native to both JS and Python |

---

## Success Criteria Coverage Requirements

| SC# | What 2.5 must show |
|-----|-------------------|
| SC1 | Checkpoint list structure — the data that enables pause-at-timestamp |
| SC3 | Response record structure — captures whether answer was correct |
| SC7 | Session state dictionary — tracks score and progress during session |
| SC8 | How session data persists (session state -> database via answers/sessions tables) |
| SC11 | Pre-loaded checkpoint list in browser memory ensures <3 second question display |
| SC13 | Validation rules produce clear, user-friendly error messages |

---

## Dependencies

### Depends on (upstream):
- **2.1 System Overview (COMPLETE):** Provides the architecture: client/server split, AJAX communication model, pre-loading approach, which subsystem handles what.
- **2.2 Database Design (in validation):** Provides the persistent data schema. In-memory structures must match database field names and types exactly.
- **2.3 Key Algorithms (NOT YET COMPLETE — BLOCKING DEPENDENCY):** The algorithms define which data structures are needed and how they are accessed. The checkpoint list structure is designed to support the linear search algorithm. Variable names in 2.3's pseudocode must match 2.5's variable definitions. **2.5 cannot be finalized until 2.3's pseudocode is complete.**

### Feeds into (downstream):
- **2.6 Test Strategy:** Validation rules defined here inform what erroneous/boundary data to test with.
- **Development:** Data structure definitions here become the blueprint for actual Python dicts and JavaScript objects.

### Critical Consistency Requirement:
- **Variable names must match across 2.3 and 2.5.** If 2.3's pseudocode uses `next_checkpoint_index`, 2.5 must define a variable called `next_checkpoint_index` (or document the camelCase JS equivalent `nextCheckpointIndex` and note the naming convention difference between Python and JavaScript).
- **Field names must match 2.2.** If 2.2 calls it `timestamp_seconds`, the checkpoint list object must have a field called `timestamp_seconds` (or `timestampSeconds` in JS with the convention noted).
- **Validation rules must cover all inputs that 2.6 will test.** If 2.6 tests "invalid YouTube URL," 2.5 must define the YouTube URL validation rule.

---

## Agent Sequence

```
01-deep-thinker — Identify all key data structures, map client-side vs server-side,
                   determine validation rules, justify structure choices, ensure
                   consistency with 2.2 field names and 2.3 pseudocode variables
  |
02-spec-checker (STRICT) + 02-authenticity (parallel)
    spec-checker: Verify data structures are A-level appropriate, validation
                  is comprehensive, client/server distinction is clear,
                  hash table connection made naturally
    authenticity: Ensure justifications show student thinking process
                  ("I chose a dictionary because..." not "the optimal data structure is...")
  |
03-gateway — Create writing guidance for data structures section
  |
04-student-writer — Produce 2.5 content with structure descriptions, variables table,
                     validation table, client/server mapping
```

**Skipped:** researcher (not needed), synthesizer (single focus area — straightforward enumeration)
**Special conditions:** spec-checker STRICT (data structures are a core assessment target in Band 3)

---

## Output

**Pipeline working files:** `/Users/king/nea-project/outputs/pipeline/design-2-5-data-structures/`
**Final output:** `/Users/king/nea-project/outputs/design/2-5-data-structures.md`
**Target word count:** 400-600 words + tables + code structure examples
