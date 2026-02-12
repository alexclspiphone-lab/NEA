# Task Frame: 2.3 Key Algorithms

**Created by:** Workflow Orchestrator
**Date:** 2026-02-12
**Status:** READY FOR DEEP-THINKER

---

## Task Definition

**TASK:** Design the core processing algorithms for the video learning tool — checkpoint synchronization, answer evaluation, session scoring, and progress tracking — presented in OCR-convention pseudocode with at least one flowchart and one specification algorithm (linear or binary search).

**SECTION:** Design 2.3 — Key Algorithms

**CLASSIFICATION:** DESIGN (STRICT)

---

## Spec Requirements

- **AO3 (Band 3, 9-12 marks):** "Algorithms described using appropriate methods (pseudocode, flowcharts) that demonstrate how key parts of the solution work, with justification for how they form a complete solution."
- OCR examiner guidance: "Projects that do not use at least one algorithm from Groups A/B/C will not attract higher marks." Groups include: linear search, binary search, bubble/insertion/merge/quick sort, Dijkstra's, A*, PageRank.
- Pseudocode must follow OCR conventions: WHILE, FOR, IF/THEN/ELSE/ENDIF, FUNCTION/ENDFUNCTION, proper indentation.
- At least one algorithm must be presented as a flowchart (standard symbols: process, decision, I/O, terminator).
- Justification is the key differentiator — every algorithm choice must explain WHY this approach over alternatives.

---

## What the Deep-Thinker Must Produce

### Four Algorithms:

**1. Video-Question Synchronization Algorithm (PRIMARY — specification algorithm)**
- The core loop: JavaScript polls video playback time every 500ms, compares against an ordered list of checkpoint timestamps, triggers pause when a checkpoint is reached.
- This is the natural home for a **linear search** (or binary search) through the checkpoint list — the specification algorithm.
- Must decide: linear search vs binary search. The master plan recommends justifying linear search for simplicity given small N (3-10 checkpoints per video), while mentioning binary search as an optimization for larger datasets.
- Must handle: already-triggered checkpoints (don't re-trigger), edge case of rewinding past a checkpoint, tolerance window for timing comparison (exact match vs >= with a threshold).
- Deliver: pseudocode AND flowchart for this algorithm.

**2. Answer Evaluation Algorithm**
- How the system determines correctness for both MCQ and short-answer questions.
- MCQ: direct comparison of selected option against correct_answer.
- Short answer: normalized string comparison (case-insensitive, trim whitespace, strip punctuation).
- Must justify why exact matching is insufficient and what normalization steps are appropriate.
- Deliver: pseudocode.

**3. Session Scoring Algorithm**
- How the system calculates performance at session end.
- Input: the answers records for the session (from the database).
- Process: count correct, calculate percentage, determine performance band.
- Naturally uses array traversal and counting — connect to the SQL aggregate query (SUM/COUNT) from 2.2.
- Deliver: pseudocode.

**4. Progress Tracking Algorithm**
- How the system aggregates cross-session data to show improvement.
- Input: historical session records for all videos (or a specific video).
- Process: query completed sessions, calculate per-video averages, identify trends.
- Output: structured data for the progress dashboard.
- Deliver: pseudocode.

### Specification Algorithm Justification:
- Explicitly compare linear search vs binary search for the checkpoint synchronization use case.
- Show understanding of time complexity informally (not formal Big-O proofs, but "linear search checks each one in order which is fine for 5 checkpoints but would be slower for hundreds").
- Connect to OCR specification content — name the algorithm and note it is from the specification.

### Flowchart:
- One flowchart for the checkpoint synchronization algorithm (the most complex and most central).
- Use standard flowchart symbols: rounded rectangles for start/end, rectangles for processes, diamonds for decisions, parallelograms for I/O.
- The student-writer will describe it textually; Alejandro draws the actual diagram.

---

## Analysis Content to Reference

### From 2.1 (System Overview — COMPLETE):
- **Subsystem mapping:** Video Playback handles YouTube player, timing, pause/resume (client-side JS). Question & Feedback Engine handles display, evaluation, feedback (mix of client JS and server Flask).
- **Communication model:** Video player page uses AJAX/fetch for answer submission (page never reloads). Checkpoint data is pre-loaded into browser memory when `/watch/<video_id>` loads.
- **Polling approach:** "JS checks current time every 500ms" (from the user journey flowchart, line 100 of 2.1).
- **Pre-loading decision:** All checkpoint data loaded upfront to avoid per-question server requests (key design decision from 2.1).
- **Route `/api/submit-answer`:** POSTs student answer, Flask checks it, saves to DB, returns JSON feedback.
- **Route `/api/complete-session`:** POSTs session completion, Flask calculates summary.

### From 2.2 (Database Design — deep-thinker DONE, in validation):
- **Questions table fields:** question_id, video_id (FK), timestamp_seconds (INTEGER), question_text, correct_answer, feedback_text, question_type ('mcq'/'short_answer'), options (TEXT, comma-separated for MCQ).
- **Sessions table fields:** session_id, video_id (FK), start_time, end_time, score, total_questions, completed (0/1).
- **Answers table fields:** answer_id, session_id (FK), question_id (FK), student_answer, is_correct (0/1), answered_at.
- **Key SQL queries to reference:**
  - Query 1: `SELECT ... FROM questions WHERE video_id = ? ORDER BY timestamp_seconds ASC` (loads checkpoints)
  - Query 4: `SELECT COUNT(*), SUM(is_correct) FROM answers WHERE session_id = ?` (calculates score)
  - Query 5: `SELECT ... FROM sessions JOIN videos ON ... WHERE completed = 1 ORDER BY start_time DESC` (progress history)

### From Analysis:
- **SC1:** Pause at checkpoint timestamps, display question, require answer before continuing.
- **SC2:** Questions test application/explanation, not just recall.
- **SC3:** Immediate feedback (correct/incorrect).
- **SC4:** Constructive feedback on wrong answers.
- **SC7:** Session performance summary after completion.
- **SC8:** Store performance data across sessions.
- **SC11:** Questions load within 3 seconds of checkpoint.

---

## Scope Constraints (A-Level Appropriate)

### IN SCOPE:
- Pseudocode for 4 algorithms using OCR conventions
- One flowchart (checkpoint synchronization)
- Linear search as the specification algorithm with justification
- Informal discussion of efficiency ("this is fast enough because...")
- Justification for each algorithm choice
- How algorithms connect to database tables and Flask routes from 2.1/2.2

### OUT OF SCOPE:
- Formal Big-O notation or mathematical complexity proofs
- Sorting algorithms (no sort is genuinely needed — checkpoints are stored ordered by timestamp_seconds via ORDER BY in Query 1)
- Machine learning or NLP for question generation or answer evaluation
- Fuzzy string matching beyond basic normalization (Levenshtein distance, etc.)
- Weighted scoring or adaptive difficulty
- Actual Python/JavaScript code — pseudocode only (implementation is Development)
- Binary search implementation (mention it as an alternative, justify why linear is sufficient)

### BOUNDARY (Grey Areas):
- **Polling vs event-driven:** 2.1 already decided polling (500ms interval). The algorithm should implement this, not re-debate it. Brief acknowledgment is fine.
- **Answer normalization depth:** Include case-insensitive + trim whitespace + strip leading/trailing punctuation. Do NOT include synonym matching, spell-checking, or NLP.
- **Performance discussion:** Mention informally that linear search on 3-10 items is effectively instant. Do NOT benchmark or profile.
- **Client/server split:** Note which parts run in JavaScript vs Python, but detailed implementation is for Development.

---

## Key Design Decisions (from Master Plan)

| Decision | Recommendation | Why |
|----------|---------------|-----|
| Checkpoint search algorithm | Linear search | Simplicity for small N (3-10); mention binary search as optimization |
| Polling interval | 500ms (already decided in 2.1) | Balance between responsiveness and CPU usage |
| Answer matching | Normalized comparison (case-insensitive, trimmed) | Reduces false negatives from trivial differences |
| Progress calculation | Simple average per video | Achievable complexity, clear metric |
| Timestamp comparison | `currentTime >= checkpoint.timestamp` with already-triggered tracking | Prevents double-triggering; handles imprecise timing |

---

## Success Criteria Coverage Requirements

This section must demonstrate HOW the following criteria are met algorithmically:

| SC# | What 2.3 must show |
|-----|-------------------|
| SC1 | Checkpoint synchronization algorithm — the exact mechanism for pause-at-timestamp |
| SC3 | Answer evaluation algorithm — how correct/incorrect is determined |
| SC4 | Answer evaluation must select and return the feedback_text for wrong answers |
| SC6 | Synchronization algorithm integrates with YouTube IFrame API (player.getCurrentTime(), player.pauseVideo()) |
| SC7 | Session scoring algorithm — how score and breakdown are calculated |
| SC8 | Progress tracking algorithm — how cross-session data is aggregated |
| SC11 | Algorithm efficiency discussion — pre-loaded data + linear search ensures <3 second response |

---

## Dependencies

### Depends on (upstream):
- **2.1 System Overview (COMPLETE):** Provides the system architecture, communication model (AJAX vs page loads), polling approach, pre-loading decision, and route structure that algorithms must implement.
- **2.2 Database Design (in validation):** Provides the exact field names, table structures, and SQL queries that algorithms will read from and write to. Field names in pseudocode MUST match 2.2's data dictionary.

### Feeds into (downstream):
- **2.5 Data Structures:** The algorithms here define what in-memory data structures are needed (checkpoint list, session state dict, response records). 2.5 will formalize these.
- **2.6 Test Strategy:** Test plan will need to test each algorithm with normal, boundary, and erroneous data. Algorithm design directly informs test case design.
- **Development:** Pseudocode here becomes the blueprint for actual Python/JavaScript code.

### Critical Consistency Requirement:
- Variable/field names in pseudocode must match:
  - 2.2 database fields: `timestamp_seconds`, `question_text`, `correct_answer`, `feedback_text`, `question_type`, `is_correct`, `student_answer`
  - 2.1 route names: `/api/submit-answer`, `/api/complete-session`, `/api/checkpoints/<video_id>`
  - 2.5 data structures (will be written after): checkpoint list, session state dictionary

---

## Agent Sequence

```
01-deep-thinker — Design all 4 algorithms, write pseudocode, determine flowchart structure,
                   justify search algorithm choice against OCR specification
  |
02-synthesizer — Ensure algorithms cover all system functions, check for gaps,
                  organize presentation order (most important first), verify
                  algorithms form a "complete solution" as Band 3 requires
  |
03-spec-checker (STRICT) + 03-authenticity (CRITICAL, parallel)
    spec-checker: Verify algorithms are A-level appropriate, pseudocode follows
                  OCR conventions, at least one spec algorithm is used, complexity noted
    authenticity: CRITICAL — pseudocode must look student-written (show iteration,
                  not over-polished, include natural refinement narrative)
  |
04-gateway — Create writing guidance for algorithm presentation with pseudocode format
  |
05-student-writer — Produce 2.3 content with pseudocode, flowchart description, justifications
```

**Skipped:** researcher (not needed — no external research)
**Special conditions:** authenticity CRITICAL (algorithms are highly scrutinized for AI generation)

---

## Output

**Pipeline working files:** `/Users/king/nea-project/outputs/pipeline/design-2-3-key-algorithms/`
**Final output:** `/Users/king/nea-project/outputs/design/2-3-key-algorithms.md`
**Target word count:** 700-1000 words + pseudocode blocks + flowchart description
