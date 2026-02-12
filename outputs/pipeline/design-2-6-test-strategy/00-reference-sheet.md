# Reference Sheet: Section 2.6 Test Strategy

**Created by:** Workflow Orchestrator (pre-validation review)
**Date:** 2026-02-12
**Purpose:** Provides the deep-thinker with EXACT references from all finalized Design sections (2.1-2.5) so that test plan entries use correct names, labels, edge cases, and validation rules.

---

## Task Frame Status

**Task frame confirmed accurate with minor updates needed.** The structure, scope, agent sequence, and success criteria coverage table are all correct. The only issues are:

1. **Stale dependency statuses** (lines 233-238): 2.2, 2.3, 2.4, 2.5 are all now COMPLETE or have deep-thinker output available. The task frame was written when they were in progress/incomplete.
2. **Phantom test IDs** (lines 149-151): References "Tests T1-T3" and "Tests T3-T4" which do not exist in the actual 2.3 output. These were placeholders.
3. **SC1 test for 0 checkpoints** (line 60): Needs nuance — a video with 0 questions has no session to start. The user stays on the create page. This is a UI flow test, not a playback test.

**Decision:** These are cosmetic issues that the reference sheet supersedes. The task frame does NOT need overwriting — the deep-thinker should use THIS reference sheet as the authoritative source for exact names and edge cases, with the task frame providing overall structure and scope.

---

## Section A: Exact Route Names from 2.1

All 9 routes. Tests MUST reference these exact paths.

| # | Route | Method | Type | What It Does |
|---|-------|--------|------|--------------|
| R1 | `/` | GET | HTML page | Home page — enter video URL, see previous videos |
| R2 | `/create/<video_id>` | GET | HTML page | Question creation page with embedded video |
| R3 | `/create/<video_id>` | POST | Redirect | Save a new question to the database |
| R4 | `/watch/<video_id>` | GET | HTML page | Video player page — loads checkpoint data, starts session |
| R5 | `/api/checkpoints/<video_id>` | GET | JSON | Returns all checkpoint data for client-side JS |
| R6 | `/api/submit-answer` | POST | JSON | Checks answer, saves result, returns feedback |
| R7 | `/api/complete-session` | POST | JSON | Marks session complete, calculates summary |
| R8 | `/summary/<session_id>` | GET | HTML page | Session results after completing all checkpoints |
| R9 | `/progress` | GET | HTML page | Historical performance across all sessions |

**Key architectural note from 2.1:** Routes R1-R4, R8, R9 serve full HTML pages (normal page loads). Routes R5-R7 return JSON and are called by JavaScript via AJAX on the video player page — the page NEVER reloads during a session because reloading destroys the YouTube player object. Tests for R5-R7 must account for this (they are API endpoints, not page navigations).

---

## Section B: Exact Button/Element Labels from 2.4 Wireframes

Tests MUST reference these exact UI labels where applicable.

### Home Page (Figure 2.4a)
- **URL input field** — text input for pasting YouTube URL
- **[Go]** button — submits the URL
- **[Watch]** button — per-video, starts a session for an existing video
- **[Add Qs]** button — per-video, navigates to question creation page
- **[Progress]** link — in header, navigates to progress dashboard
- **"Paste a YouTube video URL to start an active revision session"** — instructional text

### Question Creation Page (Figure 2.4b)
- **[Use Current Time]** button — auto-fills timestamp field with current video position in seconds
- **Timestamp input field** — numeric, in seconds
- **Type radio buttons:** "Short Answer" / "MCQ"
- **Question text field**
- **Correct answer field**
- **Feedback for wrong answer field**
- **[Save Question]** button — saves question to database
- **[Start Session]** button — navigates to video player page
- **"Current position: X:XX"** — displays current video time

### Video Player Page — Normal Playback (Figure 2.4c)
- **"Question 0 of 7"** counter — in header, updates as checkpoints are answered
- **Checkpoint timeline** — row of circles below video (filled = completed, empty = upcoming)
- **Video title** displayed above player

### Video Player Page — Question Pop-up (Figure 2.4d)
- **Question text** displayed in modal overlay
- **Answer input field** (text for short-answer, radio buttons for MCQ)
- **[Submit Answer]** button
- **Video dimmed behind modal** — no close button, no way to dismiss without answering

### Video Player Page — Feedback Pop-up (Figure 2.4e)
- **[GREEN] "Correct!"** or **[RED] "Not quite."** indicator
- **"Your answer: ..."** — shows what the student typed
- **Constructive feedback text** — from database (only on wrong answers)
- **Correct answer** shown (only on wrong answers)
- **[Continue Watching]** button — resumes video playback

### Session Summary Page (Figure 2.4f)
- **Score display:** "X / Y correct (Z%)"
- **Per-question breakdown** — ordered by video timestamp, green/red indicators
- **[Watch Again]** button — restarts session for same video
- **[View Progress]** button — navigates to progress dashboard
- **[Home]** button — navigates to home page

### Progress Dashboard (Figure 2.4g)
- **Per-video cards** showing: title, session count, best score, latest score, colour indicator
- **[Watch Again]** button — per-video, restarts session
- **Sorted weakest-first** — videos needing most work appear at top

### Navigation (Figure 2.4h)
- Every page has a **[Home]** link in the header
- No way to edit questions mid-session (by design)

---

## Section C: Algorithm Edge Cases from 2.3 That Need Testing

These are specific algorithmic behaviours documented in 2.3 that the test plan must verify.

### C1: Checkpoint Synchronisation (Algorithm 1)

| Edge Case | Source | What to Test | Test Data |
|-----------|--------|-------------|-----------|
| `>=` timing (not `==`) | 2.3 para 4: "I used `==`... the check might happen at 59.8 and then again at 60.3, skipping 60.0 completely" | Verify that a checkpoint at timestamp 60 triggers even if polled at 60.3 | Checkpoint at `timestamp_seconds: 60`, video plays past it |
| Already-triggered checkpoints | 2.3 refined algorithm: `nextCheckpointIndex` increments after each trigger | Verify that rewinding the video past an already-answered checkpoint does NOT re-trigger it | Play through checkpoint 1, rewind to before checkpoint 1, confirm no re-trigger |
| All checkpoints done | 2.3 line: `IF nextCheckpointIndex >= LEN(checkpoints) THEN RETURN` | Verify session completes cleanly after last checkpoint | Video with 3 checkpoints, answer all 3, confirm redirect to summary |
| Single checkpoint | Boundary case | Video with exactly 1 checkpoint — triggers, answered, session completes | 1 question at timestamp_seconds: 30 |
| 500ms polling interval | 2.3 para 1: "Every 500ms... a timer fires" | Not directly testable in manual testing, but verify questions appear promptly (SC11) | N/A — covered by SC11 performance test |

### C2: Answer Evaluation (Algorithm 2)

| Edge Case | Source | What to Test | Test Data |
|-----------|--------|-------------|-----------|
| Case insensitivity | 2.3: `text = text.toLower()` | "Photosynthesis" matches "photosynthesis" | Student types "Photosynthesis", correct answer stored as "photosynthesis" |
| Trailing whitespace | 2.3: `text = text.trim()` | " mitosis " matches "mitosis" | Student types " mitosis ", correct answer is "mitosis" |
| Trailing punctuation | 2.3: `WHILE LEN(text) > 0 AND text[LEN(text)-1] IN punctuation` | "photosynthesis." matches "photosynthesis" | Student types "photosynthesis.", correct answer is "photosynthesis" |
| Normalisation does NOT fix partial matches | 2.3: "If someone types 'the process of photosynthesis' when the correct answer is just 'photosynthesis', the system marks it wrong" | Verify partial/extended answers are marked incorrect | Student types "the process of photosynthesis", correct answer is "photosynthesis" — should be marked WRONG |
| MCQ exact match | 2.3: `IF studentAnswer == correctAnswer THEN` (no normalisation for MCQ) | MCQ answer matches exactly when selected from options | Select "Perfect competition" from radio buttons, correct answer is "Perfect competition" |
| Empty normalisation result | Implied edge case: what if student types only punctuation? | normaliseAnswer("...") should produce empty string, which won't match any correct answer | Student types "...", should be caught by validation (2.5 says non-empty after trim) — but if it passes, marked wrong |

### C3: Session Scoring (Algorithm 3)

| Edge Case | Source | What to Test | Test Data |
|-----------|--------|-------------|-----------|
| Division-by-zero guard | 2.3: `IF totalAnswered > 0 THEN percentage = ROUND(...)  ELSE percentage = 0` | Verify no crash if somehow totalAnswered = 0 | This SHOULD never happen in normal operation (session requires at least 1 answered question). Could be tested by calling `/api/complete-session` before answering anything. |
| Score storage as raw count | 2.3: "stores the raw count (like 5 out of 7) rather than the percentage" | Summary shows both "5/7" and "71%" | Complete session with 5 correct out of 7 |
| SUM(is_correct) trick | 2.2/2.3: summing 0s and 1s | Verify score calculation is correct after mixed correct/incorrect answers | 3 correct + 4 incorrect = score of 3, total of 7 |

### C4: Progress Tracking (Algorithm 4)

| Edge Case | Source | What to Test | Test Data |
|-----------|--------|-------------|-----------|
| Weakest-first sorting | 2.3/2.4: "sorted weakest-first so the videos that need the most work show up at the top" | Progress page shows videos with lowest best_percentage at top | 2 videos: one with 80% best, one with 40% best — 40% appears first |
| Multiple sessions same video | 2.3: dictionary keyed by `video_id`, tracks attempts, best, latest | Progress shows correct attempt count, best score, latest score | Watch same video 3 times with scores 3/7, 5/7, 4/7 — best: 5/7, latest: 4/7, attempts: 3 |
| Division by zero in progress | 2.3: `percentage = ROUND((session.score / session.total_questions) * 100)` — no guard here unlike Algorithm 3 | Unlikely but: what if total_questions is 0? | Should not happen (session requires questions), but good to note as a boundary case |

---

## Section D: Validation Rules from 2.5 That Need Erroneous Test Data

Every validation rule from the 2.5 deep-thinker's validation table must have at least one corresponding erroneous or boundary test. Below is each rule with recommended test data.

| # | Input | Validation Rule | Erroneous Test Data | Expected Behaviour |
|---|-------|----------------|--------------------|--------------------|
| V1 | YouTube URL | Not empty | Submit empty URL field | Error message: "Please enter a valid YouTube URL" |
| V2 | YouTube URL | Contains valid YouTube video ID (11 chars, alphanumeric + hyphens + underscores) | Enter `https://www.youtube.com/watch?v=TOOSHORT` (8 chars) | Error message, video not added |
| V3 | YouTube URL | Regex matches `youtube.com/watch?v=...` or `youtu.be/...` | Enter `https://www.vimeo.com/12345` (non-YouTube URL) | Error message, video not added |
| V4 | YouTube URL | Valid format variations | Enter `https://youtu.be/dQw4w9WgXcQ` (short URL format) | Should be ACCEPTED (boundary, not erroneous) |
| V5 | Student answer | Not empty after trimming | Submit answer with only whitespace " " | Submit button greyed out (client) or rejected (server) |
| V6 | Student answer | Maximum 500 characters | Submit 501+ character answer | Truncated or rejected |
| V7 | Checkpoint timestamp | Non-negative integer (>= 0) | Enter `-5` as timestamp | Error: "Timestamp must be a positive number" |
| V8 | Checkpoint timestamp | Numeric only | Enter `2:30` (colon format) instead of `150` | Error: field rejects non-numeric input |
| V9 | Checkpoint timestamp | Boundary: timestamp 0 | Enter `0` as timestamp (very start of video) | Should be ACCEPTED (boundary) |
| V10 | Question text | Not empty after trimming | Submit question form with blank question field | Error: "Question cannot be empty" |
| V11 | Question text | Maximum 1000 characters | Submit 1001+ character question | Truncated or rejected |
| V12 | Correct answer | Not empty after trimming | Submit question with blank correct answer | Error: "Correct answer cannot be empty" |
| V13 | Feedback text | Not empty after trimming | Submit question with blank feedback text | Error: feedback field required |
| V14 | MCQ options | At least 2 options provided | Create MCQ with only 1 option | Error: minimum 2 options required |
| V15 | MCQ options | No duplicate options | Create MCQ with "Mitosis, Mitosis, Meiosis, Both" | Error: duplicate options detected |
| V16 | MCQ options | Correct answer must be present in options | Create MCQ where correct answer doesn't match any option text | Error: correct answer must match an option |
| V17 | MCQ selection | Exactly one option selected | (Client enforced by radio buttons — hard to test erroneous) | Submit button disabled until selection made |

**SQL injection test (from task frame, line 190):**
| V18 | YouTube URL | Parameterized queries prevent injection | Enter `'; DROP TABLE videos; --` as YouTube URL | Treated as invalid URL text, database unaffected |

---

## Section E: Exact Database References for Test Data

### Table Names: `videos`, `questions`, `sessions`, `answers`

### Key Field Names for Test Data Specification:

**videos table:**
- `video_id` (INTEGER, PK, auto)
- `youtube_id` (TEXT, NOT NULL, UNIQUE) — 11-character string
- `title` (TEXT, NOT NULL)
- `channel_name` (TEXT, NOT NULL)
- `url` (TEXT, NOT NULL)
- `date_added` (TEXT, DEFAULT CURRENT_TIMESTAMP)

**questions table:**
- `question_id` (INTEGER, PK, auto)
- `video_id` (INTEGER, FK -> videos)
- `timestamp_seconds` (INTEGER, NOT NULL, CHECK >= 0)
- `question_text` (TEXT, NOT NULL)
- `correct_answer` (TEXT, NOT NULL)
- `feedback_text` (TEXT, NOT NULL)
- `question_type` (TEXT, NOT NULL, DEFAULT 'short_answer') — 'mcq' or 'short_answer'
- `options` (TEXT, NULL) — comma-separated, only for MCQ

**sessions table:**
- `session_id` (INTEGER, PK, auto)
- `video_id` (INTEGER, FK -> videos)
- `start_time` (TEXT, DEFAULT CURRENT_TIMESTAMP)
- `end_time` (TEXT, NULL)
- `score` (INTEGER, NULL)
- `total_questions` (INTEGER, NOT NULL)
- `completed` (INTEGER, NOT NULL, DEFAULT 0) — 0 or 1 (SQLite has no BOOLEAN)

**answers table:**
- `answer_id` (INTEGER, PK, auto)
- `session_id` (INTEGER, FK -> sessions)
- `question_id` (INTEGER, FK -> questions)
- `student_answer` (TEXT, NOT NULL)
- `is_correct` (INTEGER, NOT NULL) — 0 or 1
- `answered_at` (TEXT, DEFAULT CURRENT_TIMESTAMP)

### Key SQL Queries from 2.2 (that iterative tests should verify):

| Query | Description | Route | What to Verify |
|-------|-------------|-------|---------------|
| Q1 | SELECT checkpoints ordered by timestamp | `/api/checkpoints/<video_id>` | Returns correct questions in timestamp order |
| Q2 | INSERT new session | `/watch/<video_id>` | Creates session row with completed=0 |
| Q3 | INSERT answer | `/api/submit-answer` | Saves answer with correct is_correct value |
| Q4 | COUNT/SUM score calculation | `/api/complete-session` | Returns accurate score |
| Q5 | JOIN sessions+videos for progress | `/progress` | Shows video titles alongside scores |
| Q6 | JOIN answers+questions for summary | `/summary/<session_id>` | Shows per-question breakdown in timestamp order |

---

## Section F: Specific Test Data Recommendations

### Recommended Test Video

Use a **real, stable, public YouTube video** for reproducible tests. Recommendation:

- **Video:** "Supply and Demand in 8 Minutes" or similar economics explainer (consistent with the economics examples used throughout 2.2, 2.3, 2.4, and 2.5)
- **YouTube ID:** `dQw4w9WgXcQ` is used as a placeholder in 2.5's sample data. For the test plan, use a real educational video ID. The deep-thinker should pick one that is likely to remain public and stable. If unsure, use a placeholder format like `[real YouTube ID of an economics video]` and note that the actual ID will be confirmed during development.
- **Backup approach:** Note in the test plan that if the chosen video becomes unavailable, any public YouTube video can be substituted — the system is video-agnostic.

### Recommended Test Questions (for use in test plan entries)

These should be specific, reproducible questions. Use the economics theme from the wireframes:

**Short-answer question (normal):**
- Timestamp: 45 seconds
- Question: "What does the law of supply state?"
- Correct answer: "As price increases, quantity supplied increases"
- Feedback: "Think about it from the producer's perspective -- when the price of a good rises, producers have more incentive to supply it because they can earn more revenue."

**MCQ question (normal):**
- Timestamp: 120 seconds
- Question: "Which market structure has the most elastic demand curve?"
- Options: "Perfect competition, Monopoly, Oligopoly, Monopolistic competition"
- Correct answer: "Perfect competition"
- Feedback: "In perfect competition, products are identical so consumers will switch to a cheaper seller instantly, making demand very elastic."

**Short-answer question (for normalisation testing):**
- Timestamp: 195 seconds
- Question: "What is the term for a market with only one seller?"
- Correct answer: "monopoly"
- Feedback: "A monopoly is a market structure where a single firm is the sole provider of a good or service."

### Concrete Erroneous Test Inputs:

| Input | Erroneous Value | Why It Tests Something Specific |
|-------|----------------|-------------------------------|
| YouTube URL | `https://www.youtube.com/watch?v=INVALID` | 7-char ID instead of 11 — tests regex validation |
| YouTube URL | `https://www.vimeo.com/123456789` | Non-YouTube domain — tests URL format validation |
| YouTube URL | `'; DROP TABLE videos; --` | SQL injection attempt — tests parameterized queries |
| YouTube URL | (empty string) | Empty input — tests not-empty validation |
| Student answer | `   ` (whitespace only) | Tests trim-then-check-empty validation |
| Student answer | `the process of photosynthesis` | Tests that extended answers are marked wrong (normalisation limitation) |
| Checkpoint timestamp | `-5` | Negative number — tests CHECK >= 0 constraint |
| Checkpoint timestamp | `2:30` | Colon format instead of seconds — tests numeric-only validation |
| Question text | (empty string) | Tests required field validation |
| Feedback text | (empty string) | Tests required field validation |
| MCQ options | `Mitosis` (only 1 option) | Tests minimum-2-options rule |
| Video ID for playback | `xxxxxxxxxxx` (deleted/private video) | Tests graceful error when YouTube player cannot load |

---

## Section G: Success Criteria Coverage Checklist

All 13 SCs must be covered. Below is the mapping with recommended test types:

| SC# | Description | Test Types Needed | Recommended Count | Notes |
|-----|-------------|-------------------|-------------------|-------|
| SC1 | Checkpoint pause | Normal, Boundary | 3 | Normal: multi-checkpoint video. Boundary: exactly 1 checkpoint. Boundary: checkpoint at timestamp 0. |
| SC2 | Application questions | Normal (qualitative) | 1 | Content quality — check that question wording requires application. Hard to automate. |
| SC3 | Immediate feedback | Normal | 2 | Correct answer -> "Correct!" shown. Wrong answer -> "Not quite." shown. |
| SC4 | Constructive feedback | Normal | 2 | Wrong answer on short-answer shows feedback_text. Wrong answer on MCQ shows feedback_text + correct answer. |
| SC5 | Video selection | Normal, Boundary, Erroneous | 3 | Normal: valid full YouTube URL. Boundary: youtu.be short URL. Erroneous: non-YouTube URL. |
| SC6 | YouTube works | Normal, Erroneous | 2 | Normal: known public video loads. Erroneous: deleted/private video ID -> graceful error. |
| SC7 | Session summary | Normal, Boundary | 2 | Normal: mixed correct/incorrect shows breakdown. Boundary: all correct -> no wrong-answer feedback section. |
| SC8 | Progress tracking | Normal | 2 | Multiple sessions same video. Multiple sessions different videos. |
| SC9 | Completion indicator | Normal, Boundary | 2 | Normal: final checkpoint answered -> completion. Boundary: session with 1 question -> completion after that question. |
| SC10 | Question creation | Normal, Boundary, Erroneous | 3 | Normal: create question -> appears during playback. Boundary: timestamp 0. Erroneous: empty fields. |
| SC11 | 3-second load | Performance | 1-2 | Browser dev tools Network tab timing. Also test with 10+ checkpoints (pre-loading handles this). |
| SC12 | Chrome + Firefox | Compatibility | 2 | Same session in Chrome. Same session in Firefox. |
| SC13 | No-instructions navigation | Usability | 1-2 | New user navigates without instructions. All buttons have clear labels. |

**Total recommended: 25-28 tests** (matches task frame guidance)

---

## Section H: Spec-Checker Requirements Summary

The spec-checker (STRICT mode) for 2.6 must verify ALL of the following:

1. **All 13 SCs covered** — every SC has at least 1 test, most have 2-3.
2. **Normal, boundary, erroneous data types all present** across the full test plan (not necessarily all three for every SC — some SCs only warrant normal testing).
3. **Both iterative AND post-development testing phases** described. Iterative = testing each component during development. Post-development = systematic end-to-end testing against all SCs.
4. **Specific, reproducible test data** — actual YouTube URLs (or realistic placeholders), actual question text, actual answer strings. NO vague "some data" or "valid input."
5. **Test data justified** — brief explanation of WHY normal/boundary/erroneous data categories are used and what each category reveals.
6. **Route names match 2.1 exactly** (see Section A above).
7. **Field names match 2.2 exactly** (see Section E above).
8. **Algorithm edge cases from 2.3 covered** — at minimum: the >= timing issue, normalisation behaviour, division-by-zero guard, score calculation (see Section C above).
9. **Validation rules from 2.5 reflected in erroneous tests** — at minimum: empty URL, invalid URL format, empty question fields, empty answer submission, negative timestamp (see Section D above).
10. **No over-engineering** — manual testing only. No automated testing frameworks, no CI/CD, no formal test coverage metrics, no load testing methodology.
11. **Word count within range** — 400-600 words prose + test plan table (20-30 rows).

---

## Section I: Inconsistencies and Gaps Found

### Confirmed Gaps in the Task Frame (non-blocking):

1. **Stale dependency statuses.** The task frame lists 2.2-2.5 as incomplete. They are now all complete or have deep-thinker output. This reference sheet supersedes those status labels.

2. **Phantom test IDs (T1-T4).** The task frame references "Tests T1-T3" and "Tests T3-T4" in the 2.3 references section. These don't exist in the actual 2.3 content. The deep-thinker should use the edge case catalogue in Section C above instead.

3. **SC1 "0 checkpoints" test needs clarification.** The task frame suggests "Video with 0 checkpoints -- video plays through." In practice, a video with 0 questions would not have a session started for it (the user would be on the create page, not the watch page). The test should be reframed as: "Navigate to a video with no questions -- verify the system prompts user to add questions before watching" (this connects to the UI flow in 2.4, where the create page has a [Start Session] button).

4. **MCQ-specific tests missing from task frame.** The task frame's SC3/SC4 tests only mention short-answer feedback. 2.3 has separate MCQ and short-answer evaluation branches. Both should be tested.

5. **`total_questions` snapshot test missing.** The consistency report (Issue D) recommends a boundary test: "Add a question to a video after a session, verify old session totals are unchanged." This is not in the task frame's test suggestions. The deep-thinker should include it.

6. **Rewind past checkpoint test not explicitly in task frame.** 2.3's `nextCheckpointIndex` mechanism means rewinding past an already-triggered checkpoint should NOT re-trigger it. This is an important boundary test missing from the task frame.

### No Inconsistencies Found Between Sections

Cross-referencing 2.1 through 2.5:
- Route names: consistent across all sections.
- Field names: consistent across all sections.
- Algorithm variable names: consistent between 2.3 and 2.5.
- UI element labels: consistent between 2.4 wireframes and 2.5 data flow descriptions.
- Success criteria numbering: SC1-SC13 used consistently.

---

## Summary for Deep-Thinker

**Use this reference sheet as the authoritative source for:**
- Exact route names (Section A)
- Exact UI labels (Section B)
- Algorithm edge cases to test (Section C)
- Validation rules that erroneous tests must violate (Section D)
- Database field names for test data (Section E)
- Concrete test data examples (Section F)
- SC coverage checklist (Section G)

**The task frame (00-task-frame.md) remains valid for:**
- Overall structure and scope
- Agent sequence and workflow
- Word count and format guidance
- Success criteria distribution table
- Scope boundaries (in/out)

**Key instruction:** Every test in the plan must reference specific data from this sheet. No vague descriptions. The test plan should be reproducible — someone should be able to sit down with the finished system and run every test exactly as described.
