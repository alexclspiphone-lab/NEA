# Task Frame: 2.6 Test Strategy

**Created by:** Workflow Orchestrator
**Date:** 2026-02-12
**Status:** READY FOR DEEP-THINKER (blocked until 2.1-2.5 all complete)

---

## Task Definition

**TASK:** Design a comprehensive test strategy with two phases (iterative development testing and post-development testing), covering all 13 success criteria with specific test data (normal, boundary, erroneous) and clear justification for test data choices.

**SECTION:** Design 2.6 — Test Strategy

**CLASSIFICATION:** TESTING (within Design section)

---

## Spec Requirements

- **AO3 (Band 3, 9-12 marks):** "A clear test strategy identifying test data for both iterative development and post-development testing, with justification for the choice of test data."
- The test plan is assessed as part of DESIGN marks, not Testing marks. (Testing section = test evidence/screenshots.)
- Band 3 requires: both iterative AND post-development testing phases, specific test data (actual values not "some data"), normal/boundary/erroneous data types all present, justification for WHY each piece of test data was chosen.
- Every success criterion must have at least one corresponding test (ideally 2-4 per criterion).
- Test data must be reproducible — specific YouTube video IDs, specific question texts, specific answer strings.

---

## What the Deep-Thinker Must Produce

### 1. Testing Approach Overview (~100-150 words):
Two-phase testing strategy:

**Phase 1: Iterative Testing (during development)**
- Test each component as it is built, before integrating with others.
- Each Flask route tested individually with sample data.
- Database operations tested with test records before connecting to the UI.
- YouTube API integration tested with known, stable videos.
- Question display and timing tested with controlled checkpoint data.
- Each feature verified against its success criteria before moving to the next.
- The iterative approach means bugs are caught early when they are cheap to fix.

**Phase 2: Post-Development Testing (after system is complete)**
- Systematic end-to-end testing against all 13 success criteria.
- Tests run in sequence simulating a real student session.
- All three data types tested: normal (expected inputs), boundary (edge cases), erroneous (invalid inputs).
- Cross-browser testing in Chrome and Firefox.
- Performance testing for the 3-second criterion.

### 2. Complete Test Plan Table (20-30 tests):

Format:
| Test # | SC# | Test Description | Test Type | Test Data (specific) | Expected Outcome | Phase |

Tests must cover ALL 13 success criteria. Recommended test distribution:

**SC1 (Checkpoint pause) — 3 tests:**
- Normal: Video with 3 checkpoints at known timestamps — video pauses at each, question displays
- Boundary: Video with exactly 1 checkpoint — still pauses and shows question
- Boundary: Video with 0 checkpoints — video plays through, no interruption, message or smooth completion

**SC2 (Application questions) — 1-2 tests:**
- Normal: Question asking student to apply a concept (qualitative check — harder to automate)
- Note: This is partially a content quality criterion, not purely testable by the system

**SC3 (Immediate feedback) — 2 tests:**
- Normal: Submit correct answer — "Correct" indicator displayed immediately
- Normal: Submit incorrect answer — "Incorrect" indicator displayed immediately with explanation

**SC4 (Constructive feedback) — 2 tests:**
- Normal: Wrong answer on short-answer question — feedback_text from database shown
- Normal: Wrong answer on MCQ — feedback_text shown plus correct answer identified

**SC5 (Video selection) — 3 tests:**
- Normal: Enter valid YouTube URL — video loads and title displays
- Boundary: Enter YouTube URL in alternative format (youtu.be short link, with/without www) — still works
- Erroneous: Enter invalid URL or non-YouTube URL — error message, no crash

**SC6 (YouTube works) — 2 tests:**
- Normal: Load known public YouTube video — IFrame player renders and plays
- Erroneous: Load deleted/private video ID — graceful error handling

**SC7 (Session summary) — 2 tests:**
- Normal: Complete session with mix of correct/incorrect — summary shows score and per-question breakdown
- Boundary: Complete session with all correct answers — summary shows 100%, no wrong-answer feedback section

**SC8 (Progress tracking) — 2 tests:**
- Normal: Complete 2 sessions for same video — progress page shows both with dates and scores
- Normal: Complete sessions for different videos — progress page shows all

**SC9 (Completion indicator) — 2 tests:**
- Normal: Answer final checkpoint question — completion indicator appears
- Boundary: Session with only 1 question — completion appears after that single question

**SC10 (Question creation) — 3 tests:**
- Normal: Create a question with timestamp, text, correct answer, feedback — saved to database and appears during playback
- Boundary: Create question at timestamp 0 (very start of video) — works correctly
- Erroneous: Submit question form with empty fields — validation error, not saved

**SC11 (3-second load) — 1-2 tests:**
- Performance: Time from checkpoint reached to question displayed — under 3 seconds
- Performance: Time with 10+ checkpoints loaded — still under 3 seconds (pre-loading handles this)

**SC12 (Chrome + Firefox) — 2 tests:**
- Compatibility: Run a complete session in Chrome — all features work
- Compatibility: Run same session in Firefox — identical behaviour

**SC13 (No-instructions navigation) — 1-2 tests:**
- Usability: New user can navigate from home to video selection to session to summary without any written instructions
- Usability: All buttons and links have clear labels

Total: approximately 25-28 tests.

### 3. Test Data Justification (~100-150 words):

**Normal data:** Explain that these represent typical, expected inputs — the kind of data the system will encounter most often. Testing with normal data confirms the system works under standard conditions.

**Boundary data:** Explain edge cases — minimum values (0 checkpoints, 1 question, timestamp at 0), maximum values (very long answer text, many checkpoints), and format variations (different URL formats). These find bugs at the limits of valid input.

**Erroneous data:** Explain invalid inputs — malformed URLs, empty text fields, non-existent video IDs. These verify the system handles mistakes gracefully (error messages, not crashes). Briefly mention SQL injection as an erroneous test if appropriate (parameterized queries should prevent it).

### 4. Iterative Testing Strategy Outline (~100-150 words):

Explain how development will proceed feature-by-feature with testing at each stage:
1. Database setup — test table creation and basic CRUD with sample data
2. Video entry and storage — test `/` route with YouTube URLs
3. Question creation — test `/create/<video_id>` with sample questions
4. Video playback with checkpoints — test checkpoint detection timing
5. Answer submission and feedback — test `/api/submit-answer` with correct and incorrect answers
6. Session completion and summary — test `/api/complete-session` and `/summary/<session_id>`
7. Progress tracking — test `/progress` with multiple completed sessions
8. Cross-browser testing — verify in Firefox after Chrome development

---

## Analysis Content to Reference

### From 2.1 (System Overview — COMPLETE):
- **Route table:** All 9 routes defined — tests should reference these exact routes.
- **User journey flowchart:** The end-to-end session flow that post-development testing should simulate.
- **Communication model:** AJAX for video page, page loads for others — affects how testing is conducted.

### From 2.2 (Database Design — in validation):
- **Table structures and field names:** Tests that check database operations must reference correct table/field names.
- **SQL queries:** Query 1 (load checkpoints), Query 3 (insert answer), Query 4 (calculate score), Query 5 (progress JOIN) — iterative tests should verify each query.
- **Data types and constraints:** Tests should verify constraints (NOT NULL, UNIQUE, CHECK >= 0) are enforced.

### From 2.3 (Key Algorithms — NOT YET COMPLETE):
- **Checkpoint synchronization algorithm:** Tests T1-T3 test this algorithm specifically. Test data must match what the algorithm expects (ordered timestamps, integer seconds).
- **Answer evaluation algorithm:** Tests T3-T4 test this. Need to test both MCQ matching and short-answer normalization.
- **Session scoring algorithm:** Tests for SC7 verify this works correctly.

### From 2.4 (UI Design — in progress):
- **Wireframes define what the user sees:** Tests should verify that UI elements shown in wireframes actually appear and function (buttons, displays, navigation).
- **Usability design:** SC13 tests should reference the usability decisions made in 2.4.

### From 2.5 (Data Structures — NOT YET COMPLETE):
- **Validation rules:** The validation rules defined in 2.5 directly inform erroneous test data. Every validation rule should have a corresponding test that tries to violate it.
- **Client/server split:** Some tests verify client-side behaviour (JS checkpoint detection), others verify server-side behaviour (Flask route responses). The split matters for how tests are conducted.

### From Analysis:
- **All 13 success criteria (1.6):** Every criterion must map to at least one test.
- **SC11 (3-second load):** Needs a specific performance test methodology — browser dev tools or manual timing.
- **SC12 (Chrome + Firefox):** Needs cross-browser test protocol.

---

## Scope Constraints (A-Level Appropriate)

### IN SCOPE:
- Test plan table with 20-30 specific tests across all 13 success criteria
- Normal, boundary, and erroneous data for each testable criterion
- Specific, reproducible test data (actual YouTube video IDs, actual question texts, actual answer strings)
- Both iterative and post-development testing phases
- Justification for test data choices
- Brief description of how performance (SC11) and compatibility (SC12) will be tested

### OUT OF SCOPE:
- Automated testing frameworks (unittest, pytest, Selenium) — the student will test manually
- Load testing or stress testing methodology
- Unit test code or test scripts
- Formal test coverage metrics
- Regression testing strategies
- CI/CD pipeline integration
- Security testing beyond basic erroneous input (no penetration testing)
- Accessibility testing (not in success criteria)
- Test environment setup documentation

### BOUNDARY (Grey Areas):
- **SQL injection test:** Mention one test where erroneous data includes `'; DROP TABLE videos; --` as a YouTube URL to verify parameterized queries prevent injection. This shows security awareness without a full security audit.
- **Performance measurement method:** "I will use the browser's developer tools Network tab to measure load times" is sufficient. No formal benchmarking methodology.
- **Usability testing:** SC13 tests are inherently subjective. "I will ask someone unfamiliar with the tool to try using it without any instructions" is appropriate and authentic.

---

## Key Design Decisions (from Master Plan)

| Decision | Recommendation | Why |
|----------|---------------|-----|
| Tests per criterion | 2-4 (normal + boundary/erroneous where applicable) | Comprehensive without being excessive |
| Test data specificity | Actual values (real YouTube ID, real question text) | Reproducible tests, not vague descriptions |
| Performance test method | Browser dev tools timing | Accessible to a student, no special tools needed |
| Usability test method | Informal user testing (ask someone to try it) | Authentic, achievable, addresses SC13 |
| Total test count | 25-28 | Covers all criteria with data type variety without being overwhelming |

---

## Success Criteria Coverage Requirements

Every single success criterion MUST have at least one test:

| SC# | Min Tests | Data Types Required |
|-----|-----------|-------------------|
| SC1 (Checkpoint pause) | 3 | Normal, Boundary |
| SC2 (Application questions) | 1 | Normal (qualitative) |
| SC3 (Immediate feedback) | 2 | Normal (correct + incorrect) |
| SC4 (Constructive feedback) | 2 | Normal |
| SC5 (Video selection) | 3 | Normal, Boundary, Erroneous |
| SC6 (YouTube works) | 2 | Normal, Erroneous |
| SC7 (Session summary) | 2 | Normal, Boundary |
| SC8 (Progress tracking) | 2 | Normal |
| SC9 (Completion indicator) | 2 | Normal, Boundary |
| SC10 (Question creation) | 3 | Normal, Boundary, Erroneous |
| SC11 (3-second load) | 1-2 | Performance |
| SC12 (Chrome + Firefox) | 2 | Compatibility |
| SC13 (No-instructions UI) | 1-2 | Usability |

---

## Dependencies

### Depends on (upstream — ALL previous subsections):
- **2.1 System Overview (COMPLETE):** Route names, user journey flow, communication model.
- **2.2 Database Design (in validation):** Table/field names for database tests, SQL queries to verify.
- **2.3 Key Algorithms (NOT YET COMPLETE):** Algorithm logic informs what to test and what edge cases exist (e.g., checkpoint at time 0, answer normalization edge cases).
- **2.4 UI Design (in progress):** Wireframe elements that should be present and functional during testing.
- **2.5 Data Structures (NOT YET COMPLETE):** Validation rules directly define erroneous test data.

**2.6 MUST be the LAST subsection written.** It references every other Design subsection.

### Feeds into (downstream):
- **Testing section (Section 3):** The test plan table from 2.6 becomes the framework for test evidence in Section 3. Section 3 runs each test from the plan and provides screenshots/evidence.
- **Development:** Developers use the test plan to verify each feature as it is built (iterative phase).

### Critical Consistency Requirement:
- **Test references must use exact route names from 2.1:** `/`, `/create/<video_id>`, `/watch/<video_id>`, `/api/submit-answer`, etc.
- **Test data must reference exact field names from 2.2:** `timestamp_seconds`, `question_text`, `correct_answer`, etc.
- **Erroneous data tests must match validation rules from 2.5:** If 2.5 says "YouTube ID must be 11 characters," there must be a test with a 12-character ID.
- **Algorithm edge cases from 2.3 must have tests:** If 2.3 mentions "handles already-triggered checkpoints," there should be a test for rewinding past a checkpoint.

---

## Agent Sequence

```
01-deep-thinker — Design comprehensive test plan covering all 13 success criteria,
                   select specific test data (normal/boundary/erroneous),
                   plan iterative testing approach, ensure every criterion has tests
  |
02-spec-checker (STRICT)
    spec-checker: Verify all 13 success criteria have corresponding tests,
                  normal/boundary/erroneous data types all present,
                  test data is specific (actual values not "some data"),
                  iterative testing included, both phases described,
                  test data justified
  |
03-gateway — Create writing guidance for test plan with table format
  |
04-student-writer — Produce 2.6 content with test plan table, justifications,
                     iterative strategy
```

**Skipped:** researcher (not needed), synthesizer (not needed — single deliverable focus), authenticity (test plans are technical and less scrutinized for student voice — spec compliance matters more here)
**Special conditions:** spec-checker STRICT (test plan must be comprehensive; gaps here affect both Design marks and the entire Testing section later)

---

## Output

**Pipeline working files:** `/Users/king/nea-project/outputs/pipeline/design-2-6-test-strategy/`
**Final output:** `/Users/king/nea-project/outputs/design/2-6-test-strategy.md`
**Target word count:** 400-600 words + test plan table (20-30 rows)
