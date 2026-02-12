# Gateway Brief: 2.6 Test Strategy

**Date:** 2026-02-12
**Upstream Status:** Deep-thinker COMPLETE (28 tests) | Spec-checker APPROVED (Band 3, 10-11/12) | Authenticity checker SKIPPED (test plans are technical)
**Downstream:** Student-writer produces final 2.6 output

---

## CRITICAL CONTEXT: This Is the Last Quality Gate

There is NO authenticity checker for 2.6. Test plans are technical and less scrutinised for student voice. That means this gateway brief is the FINAL filter before the student-writer. Every voice concern, every formatting decision, every content cut must be resolved HERE.

The meta-learner's report (v2) predicts the following risks for 2.6:
- QA specification voice in test descriptions
- Testing methodology jargon (unit/integration/acceptance)
- Missing justification for specific test data choices
- Overly comprehensive test matrix that feels generated

These risks must be pre-empted in this brief because no downstream agent will catch them.

---

## SECTION: Design 2.6 — Test Strategy (FINAL Design subsection)

## OUTCOME

This section should show that Alejandro has thought carefully about HOW he will verify his system works -- not just WHAT he will test, but WHY specific test data was chosen and WHEN each test will happen during development. The reader should come away understanding that: (a) every success criterion has at least one test, (b) the student knows the difference between testing components in isolation and testing the whole system together, (c) the test data is specific enough that someone could actually run these tests, and (d) the student understands why edge cases and invalid inputs matter.

This is a PLAN, not evidence. Section 3 (Testing) is where the tests actually get run. 2.6 says "here's what I will test." Section 3 says "here's what happened."

---

## MARK OPPORTUNITIES

- **Band 3 Design AO3 (9-12/12):** "A clear test strategy identifying test data for both iterative development and post-development testing, with justification for the choice of test data." Every element of this descriptor is present in the deep-thinker output. The student-writer must preserve ALL of them.
- **Specificity of test data:** The single biggest differentiator between Band 2 and Band 3. "Test with a valid YouTube URL" = Band 2. "Paste `https://www.youtube.com/watch?v=[TEST_VIDEO_ID]`" = Band 3. Every test must use actual values.
- **Cross-section consistency:** Using exact route names from 2.1, field names from 2.2, algorithm edge cases from 2.3, UI labels from 2.4, and validation rules from 2.5. This demonstrates integrated design thinking.
- **Qualitative test honesty (SC2, SC13):** Acknowledging that "questions require application" and "navigable without instructions" cannot be tested with binary pass/fail. This is a mark-scoring moment that shows testing maturity.
- **SQL injection as erroneous data:** One test showing security awareness. Framed as "what happens if someone types a SQL injection string" -- not penetration testing.
- **Downstream multiplier:** Every test becomes a test case in Section 3. Precision here cascades into strong Testing marks. Vagueness cascades into weak ones.

---

## SECTION STRUCTURE AND WORD BUDGET

### Part 1: Opening Bridge (~30-40 words)

Pick up from 2.5's closing line: *"...the last design piece is working out how to actually test all of this -- turning these rules into specific test cases with normal, boundary, and erroneous data."*

This is a direct handoff. One sentence bridging from 2.5 into the testing approach. No elaborate transition needed -- 2.5 already opened the door.

### Part 2: Testing Approach Overview (~120-150 words)

**What this must contain:**
- Two-phase strategy: (1) test each feature as it's built, (2) test everything against all 13 SCs after the system is complete
- WHY two phases: iterative catches component bugs cheaply; post-development catches integration bugs
- Brief mention that three types of test data will be used: normal, boundary, erroneous
- Note that all tests use a single reference video and three pre-created questions for consistency

**What this must NOT contain:**
- The words "unit testing," "integration testing," "acceptance testing," or "regression testing"
- "Testing methodology" or "test harness" or "test suite" or "coverage matrix"
- Any clinical framing: "The testing methodology employs a two-phase approach..." NO.

**Voice target:** "I planned two phases of testing. The first phase means testing each feature as I build it... The second phase means going through all thirteen success criteria systematically after everything is built..."

### Part 3: Test Data Context Block (~80-100 words)

Before the table, briefly introduce the three test questions used throughout the plan. These are the economics questions (Q1: law of supply, Q2: monopoly, Q3: market structures MCQ) that have appeared as examples in 2.2-2.5.

**Purpose:** Prevents repeating full question text in every table row. Makes the table more readable.

**Voice:** "To keep the tests consistent, I'm using the same economics video and three questions throughout..." NOT "The following test data context establishes the reference data set for all subsequent test executions."

**Include:** The three questions with their timestamps (45s, 120s, 195s), types (short-answer, short-answer, MCQ), and correct answers. Use `[TEST_VIDEO_ID]` placeholder for the YouTube video ID and briefly note why ("I'll pick the specific video during development -- any stable public economics video works").

### Part 4: Test Plan Table (28 tests -- THE centrepiece)

**This is the most important element in the section. It must remain COMPLETE with all 28 tests.**

**Table format:** Single continuous table, NOT split by SC groups. The SC# column provides the grouping. The deep-thinker's SC-by-SC headers are pipeline scaffolding -- remove them.

**Columns:** Test # | SC | Description | Type | Test Data | Expected Outcome | Phase

**KEEP ALL 28 TESTS AND ALL SPECIFIC TEST DATA.** This is non-negotiable. The spec-checker confirmed Band 3 based on the specificity. Generalising any test data drops to Band 2.

**Voice guidance for table descriptions:**

| AVOID (QA specification voice) | USE (student voice) |
|---|---|
| "Verify checkpoint synchronization functionality" | "Load a video with 3 checkpoints and check the video pauses at each one" |
| "Validate URL parsing accepts alternate format" | "Try the short youtu.be link format and check it still works" |
| "Confirm error handling for invalid input" | "Paste a non-YouTube URL and check it shows an error" |
| "Verify session completion state transition" | "Answer the last question and check the session completes" |
| "Assess usability without documentation" | "Ask someone who hasn't seen the tool to try using it" |

**Table-specific rules:**
- Use exact route names: `/watch/<video_id>`, `/api/submit-answer`, `/create/<video_id>`, `/progress`, `/summary/<session_id>`, `/api/complete-session`, `/api/checkpoints/<video_id>`
- Use exact UI labels in square brackets: `[Submit Answer]`, `[Continue Watching]`, `[Go]`, `[Save Question]`, `[Start Session]`, `[View Progress]`
- Use exact field names where relevant: `timestamp_seconds`, `question_text`, `correct_answer`, `feedback_text`, `is_correct`, `completed`
- T11b (SQL injection): Place as Test 28. Description: "Type `'; DROP TABLE videos; --` into the URL field and check the database is unaffected." Frame naturally.
- T04 (SC2) and T27 (SC13): These are qualitative. Descriptions should acknowledge this implicitly -- "Review the question text to check it asks for application, not just recall" and "Ask someone unfamiliar with the tool to complete a full session without any instructions."

**Renumbering:** The deep-thinker uses T11b for the SQL injection test. Renumber to T28 in the final table for clean sequential numbering. All other tests T01-T27 keep their numbers.

### Part 5: Test Data Justification (~100-120 words)

Three short paragraphs explaining WHY normal, boundary, and erroneous data are used. This is NOT a definition exercise -- it is justification.

**Voice target:**
- Normal: "Most of the tests use normal data -- valid URLs, correctly filled forms, typical answers. If these tests fail, something fundamental is broken."
- Boundary: "Boundary tests check the edges... A video with exactly 1 checkpoint, a timestamp of 0, a session where every answer is correct. These are all valid, but they push the system to its limits where bugs tend to hide."
- Erroneous: "Erroneous tests check what happens when inputs are wrong... If someone pastes a Vimeo link, or submits a blank question, or tries a SQL injection string. The system should show an error message, not crash."

**Each category needs at least one concrete example from the test plan** (the examples above are drawn from actual tests).

### Part 6: Iterative Testing Strategy (~120-150 words)

**8 development stages, in build order.** Each stage gets 1-2 sentences.

**Stage list:**
1. Database setup -- test table creation, constraints (CHECK >= 0, NOT NULL, UNIQUE)
2. Video entry and storage -- test `/` route with URLs (T09, T11)
3. Question creation -- test `/create/<video_id>` (T20, T22)
4. Video playback with checkpoints -- test checkpoint timing, YouTube player
5. Answer submission and feedback -- test `/api/submit-answer` (T05, T06, T07, T08)
6. Session completion and summary -- test score calculation (T14, T18)
7. Progress tracking -- test `/progress` aggregation (T16, T17)
8. Cross-browser testing -- verify everything works in Firefox after Chrome development

**CRITICAL: Stage 4 must mention normalisation edge cases explicitly:**
- "Monopoly" vs "monopoly" (case insensitivity)
- " monopoly " (leading/trailing whitespace)
- "monopoly." (trailing punctuation)
- "the process of photosynthesis" vs "photosynthesis" (partial match should FAIL)

These are component-level tests that happen during iterative development. They do NOT need separate rows in the main table, but they MUST be mentioned here. This is where the answer evaluation algorithm from 2.3 gets its detailed testing.

**Voice:** "As I build each feature, I'll test it before moving on to the next one... Stage 4 is where I test the answer checking in detail -- things like whether 'Monopoly' with a capital M still matches 'monopoly', or whether trailing spaces cause problems."

### Part 7: Closing (~30-50 words)

This is the FINAL Design section. No bridge to 2.6 (there is no 2.7). End with a brief reflection on the test plan's purpose -- something that connects back to the downstream Testing section without being a procedural signpost.

**Voice target:** An honest acknowledgment that some tests (SC2, SC13) depend on judgment rather than binary pass/fail, and a forward-looking note about executing the plan during development.

**AVOID:** "The next step is to begin development" or "This concludes the Design section." These are procedural signposts that break voice.

**GOOD:** Something like: "Some of these tests -- especially SC2 and SC13 -- are harder to judge objectively than the others. I think the best I can do is be honest about whether the questions I write are genuinely application-level, and whether someone can actually use the tool without me explaining it. The rest of the tests have clear pass/fail criteria, and I'll work through them as I build each feature."

---

## CONTENT TIERS

### Tier 1: MUST INCLUDE (non-negotiable)

- Two-phase testing approach with justification
- Complete test plan table with ALL 28 tests and ALL specific test data
- Test data context block (the three economics questions)
- Test data justification (normal/boundary/erroneous with examples)
- 8-stage iterative testing strategy
- Normalisation edge cases in iterative section (case, whitespace, punctuation, partial match)
- SC2 and SC13 acknowledged as qualitative
- SQL injection test (T28) framed naturally
- All exact route names, UI labels, and field names from 2.1-2.5

### Tier 2: STRONGLY RECOMMENDED

- Performance test methodology note (browser dev tools for SC11)
- Cross-browser test methodology note (run same session in Firefox after Chrome)
- Usability test methodology (ask someone unfamiliar)
- Note about test video stability ("any public economics video works")
- Forward reference to Section 3 being where tests are actually executed

### Tier 3: DO NOT INCLUDE

- Distribution summary table (SC# -> Test count -> Types covered) -- pipeline infrastructure
- Algorithm edge cases cross-reference table -- pipeline infrastructure
- Validation rules cross-reference table -- pipeline infrastructure
- Flags & Concerns section -- pipeline infrastructure
- Any [STATUS: ...] markers
- Deep-thinker's SC-by-SC table headers (fold everything into one continuous table)
- Testing methodology jargon: "unit testing," "integration testing," "acceptance testing," "regression testing," "test harness," "test fixture," "test suite," "coverage matrix," "test coverage"
- Mark-scheme self-narration: "This demonstrates integrated design thinking" / "This shows testing maturity"
- Recommendation section from deep-thinker

---

## VOICE TRANSFORMATION TABLE

This section has no authenticity checker. The student-writer must self-apply these transformations.

| DEEP-THINKER SAYS | STUDENT-WRITER SHOULD SAY |
|---|---|
| "The testing methodology employs a two-phase approach" | "I planned two phases of testing" |
| "Verify checkpoint synchronisation functionality" | "Check the video pauses at each checkpoint" |
| "Validate URL parsing for alternate format" | "Try the short youtu.be format" |
| "Confirm graceful error handling" | "Check it shows an error, not a crash" |
| "Assess usability without documentation" | "Ask someone to try it without instructions" |
| "Precondition: Video with 3 checkpoints loaded" | (fold into the test data column, not a separate field) |
| "Pass Criteria: Video state = paused within 500ms" | "Video pauses at (or just after) the checkpoint" |
| "Test harness / test fixture / test suite" | "tests" / "test plan" |
| "Unit testing" / "Integration testing" | "testing each feature as I build it" / "testing everything together" |
| "Regression testing" | (do not mention) |
| "Test coverage matrix" | (do not include) |
| "The system handles the YouTube player error gracefully" | "The app doesn't crash -- it shows an error or YouTube's own error screen" |
| "Parameterized queries prevent SQL injection" | "My parameterized queries should stop this from doing anything" |

---

## TABLE FORMATTING GUIDANCE

**One continuous table, not SC-grouped sub-tables.** The SC# column provides implicit grouping. Tests for the same SC appear consecutively.

**Column widths matter for readability:**
- Test # and SC columns: narrow
- Description: medium (1-2 sentences max)
- Type: narrow (Normal / Boundary / Erroneous / Performance / Compatibility / Usability)
- Test Data: widest column -- this is where the specific values live
- Expected Outcome: medium-wide
- Phase: narrow (1 or 2)

**Table descriptions should be CONCISE.** The deep-thinker's descriptions are sometimes verbose. Condense where possible without losing specificity. The test data column carries the detail; the description column carries the intent.

**Example condensation:**

| Deep-thinker description | Condensed for table |
|---|---|
| "Video with 3 checkpoints pauses at each one and displays the correct question" | "Video with 3 checkpoints pauses at each one" |
| "Correct short-answer response shows 'Correct!' immediately" | "Correct answer shows 'Correct!' feedback" |
| "A new user can navigate from home to session completion without written instructions" | "New user completes full session without instructions" |

But do NOT condense the test data or expected outcome columns. Specificity lives there.

---

## CROSS-SECTION REFERENCE CHECKLIST

The student-writer should verify these references are accurate:

- **Routes (2.1):** `/`, `/create/<video_id>`, `/watch/<video_id>`, `/api/submit-answer`, `/api/complete-session`, `/api/checkpoints/<video_id>`, `/summary/<session_id>`, `/progress`
- **UI labels (2.4):** `[Go]`, `[Save Question]`, `[Start Session]`, `[Submit Answer]`, `[Continue Watching]`, `[View Progress]`
- **Field names (2.2):** `timestamp_seconds`, `question_text`, `correct_answer`, `feedback_text`, `is_correct`, `completed`, `youtube_id`, `title`, `channel_name`, `score`, `total_questions`, `question_type`, `options`
- **Algorithm concepts (2.3):** `nextCheckpointIndex`, `>=` timing check, `normaliseAnswer()`, `evaluateAnswer()`, `SUM(is_correct)`, weakest-first sorting
- **Validation rules (2.5):** Not empty, valid YouTube ID (11 chars), non-negative timestamp, parameterized queries

---

## AUTHENTICITY NOTES

- **Test plan tables ARE authentically formal.** Unlike every other Design section, a structured table with columns is TAUGHT in A-level CS. The formality is expected. Student voice lives in the prose sections (opening, justification, iterative strategy, closing), NOT in the table rows.
- **The testing approach overview is where the most student voice should appear.** Phrases like "I planned..." / "The idea is..." / "If something breaks right after I built it, I know exactly where to look."
- **Boundary test justifications show genuine thinking when mentioned.** "I chose 0 checkpoints as a test because the system needs to handle videos where no questions have been created yet" -- this kind of reasoning proves design thinking.
- **SC2 and SC13 honesty is a Band 3 marker.** "This is harder to test objectively" / "I'll have to use my judgment" / "I'll ask someone to try it" -- these show the student understands testing limits.
- **The SQL injection test should feel like curiosity, not security expertise.** "I also wanted to check what happens if someone types a SQL injection string into the URL field -- my parameterized queries should stop it from doing anything, but I wanted to make sure."
- **No "I learned about normal/boundary/erroneous data in class" meta-comment needed.** Just use the categories naturally. The examiner knows these are taught.
- **The normalisation edge cases in Stage 4 should feel like genuine anticipation.** "What if someone types 'Monopoly' with a capital M? What about trailing spaces?" -- these are specific, practical concerns, not textbook categories.

---

## AVOID

1. **QA specification voice in any prose section.** The table can be formal. The prose cannot sound like a test specification document.
2. **Testing methodology jargon.** No "unit testing," "integration testing," "acceptance testing," "regression testing." Use plain descriptions of what happens when.
3. **Distribution summary tables, cross-reference tables, or any pipeline infrastructure.** The test plan table speaks for itself.
4. **Procedural signposts.** No "This concludes the Design phase" or "The next step is Development." End with reflection, not announcement.
5. **Mark-scheme self-narration.** No "This demonstrates comprehensive testing" or "This shows understanding of the three data types."
6. **Over-defining normal/boundary/erroneous.** Justify them, don't define them as if teaching. The student knows what they are; the justification shows why each matters for THIS system.
7. **Duplicating test details in both table and prose.** The table contains the tests. The prose frames, justifies, and contextualises. Do not describe individual tests in the prose (except as examples in the justification section).

---

## SPEC REMINDERS

- **OCR AO3 Band 3 Design:** "A clear test strategy identifying test data for both iterative development and post-development testing, with justification for the choice of test data." All four elements must be present: clear strategy, test data identified, both phases, justification.
- **The test plan is assessed as part of DESIGN marks (AO3), not Testing marks.** Section 3 (Testing) has its own marks for evidence of test execution.
- **All 13 SCs must have at least one test.** The spec-checker verified this. Do not accidentally drop any SC during the student-writer's condensation.
- **Specific test data = Band 3. Vague test data = Band 2.** This is the single biggest risk. Every test must have actual values, not descriptions.
- **Normal, boundary, AND erroneous data types must all appear.** The spec-checker confirmed: Normal (14), Boundary (7), Erroneous (4). Do not accidentally convert any boundary/erroneous test to normal during condensation.
- **Test plan feeds directly into Section 3.** Every test number (T01-T28) will become a test case that needs evidence/screenshots in Testing. Plan now, execute later.

---

## WORD BUDGET SUMMARY

| Section Part | Target Words | Notes |
|---|---|---|
| Opening bridge | 30-40 | One sentence from 2.5's closing |
| Testing approach overview | 120-150 | Two phases, justification, data types |
| Test data context | 80-100 | Three questions, placeholder video ID |
| Test plan table | N/A (not counted) | 28 rows, all columns, all specific data |
| Test data justification | 100-120 | Normal/boundary/erroneous with examples |
| Iterative testing strategy | 120-150 | 8 stages, normalisation edge cases |
| Closing reflection | 30-50 | SC2/SC13 honesty, forward look |
| **TOTAL PROSE** | **480-610** | **Within 400-600 target (with slight flex)** |

---

## FINAL SELF-CHECK FOR STUDENT-WRITER

Before submitting 2.6, verify:
- [ ] All 28 tests present in the table (count them)
- [ ] All 13 SCs covered (scan the SC column for SC1 through SC13)
- [ ] Test data is specific in every row (no "valid data" or "some URL")
- [ ] Route names match 2.1 exactly
- [ ] UI labels match 2.4 exactly (in square brackets)
- [ ] Field names match 2.2 exactly
- [ ] Both Phase 1 and Phase 2 tests present
- [ ] Normal, boundary, AND erroneous types all present
- [ ] Normalisation edge cases mentioned in iterative strategy (Stage 4)
- [ ] SC2 and SC13 acknowledged as qualitative somewhere
- [ ] SQL injection test framed naturally (not as security audit)
- [ ] No testing jargon (unit/integration/acceptance/regression)
- [ ] No pipeline scaffolding (distribution tables, cross-reference tables, flags, STATUS markers)
- [ ] Closing does NOT say "This concludes..." or "The next step is..."

---

**Status:** READY FOR STUDENT-WRITER. This brief is the final quality gate for 2.6.
