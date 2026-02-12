# Deep-Thinker Analysis: 2.6 Test Strategy

**Date:** 2026-02-12
**Status:** COMPLETE

---

## Deep Analysis: Comprehensive Test Plan for All 13 Success Criteria

### Section Placement

This belongs squarely in **Design (Section 2)**. The OCR spec assesses the test plan as part of AO3 Design marks (Band 3, 9-12 marks), not Testing marks. The Testing section (Section 3) is where test evidence and screenshots go. This section produces the plan; Section 3 executes it.

Critical distinction: 2.6 says "here is what I will test and how." Section 3 says "here is what happened when I ran those tests." Any blurring of this boundary costs marks.

### Problem Decomposition

The test strategy has four distinct sub-problems:

1. **Testing philosophy** -- why two phases, what each phase achieves, how they complement each other.
2. **Test plan construction** -- mapping every success criterion to specific, reproducible tests with concrete data values.
3. **Test data selection and justification** -- why normal/boundary/erroneous categories exist and what each reveals about system robustness.
4. **Iterative testing sequence** -- the order in which features will be tested during development, matching the build sequence.

Dependencies between these: the philosophy frames the plan; the plan determines what data is needed; the iterative sequence determines which tests run in Phase 1 vs Phase 2.

### Depth Assessment

**Medium-to-deep.** The test plan table is the centrepiece and needs careful construction -- every test must use exact route names from 2.1, exact field names from 2.2, exact algorithm edge cases from 2.3, exact UI labels from 2.4, and exact validation rules from 2.5. The prose sections (philosophy, justification, iterative strategy) are medium depth -- they need to exist and be justified, but they are not where the marks come from. The marks come from the specificity and comprehensiveness of the test plan itself.

---

## 1. Testing Approach Overview

### Two-Phase Strategy

**Phase 1: Iterative Testing (during development)**
Each component is tested in isolation as it is built, before being integrated with the rest of the system. This means database operations are verified with test records before connecting to the UI, routes are tested with sample data before the frontend calls them, and the YouTube player integration is tested with known stable videos before checkpoint logic is added. The key benefit is that bugs are caught early when the cause is obvious -- if something breaks right after you built it, you know exactly where to look. Each feature is checked against its relevant success criteria before moving to the next.

**Phase 2: Post-Development Testing (after system is complete)**
Once all components are integrated, the system is tested end-to-end against all 13 success criteria using a systematic test plan. This phase simulates a real student session from start to finish and uses all three test data types: normal (expected inputs), boundary (edge cases at the limits of valid input), and erroneous (invalid inputs the system must reject gracefully). Cross-browser testing (SC12) and performance testing (SC11) happen here because they require the full system.

**Why two phases:** Iterative testing catches component-level bugs cheaply. Post-development testing catches integration bugs -- problems that only appear when components interact. Neither phase alone is sufficient. A route that works perfectly in isolation might break when called by the actual JavaScript on the video player page. Conversely, waiting until the end to test everything would make bugs extremely hard to trace.

---

## 2. Complete Test Plan Table (27 tests)

### Test Data Context

All tests use a single reference video for reproducibility. The video is a public economics explainer consistent with the economics examples used throughout sections 2.2-2.5. Three pre-created test questions are associated with this video:

- **Q1 (Short-answer):** timestamp_seconds: 45, question_text: "What does the law of supply state?", correct_answer: "As price increases, quantity supplied increases", feedback_text: "Think about it from the producer's perspective -- when the price of a good rises, producers have more incentive to supply it because they can earn more revenue.", question_type: "short_answer"
- **Q2 (Short-answer):** timestamp_seconds: 120, question_text: "What is the term for a market with only one seller?", correct_answer: "monopoly", feedback_text: "A monopoly is a market structure where a single firm is the sole provider of a good or service.", question_type: "short_answer"
- **Q3 (MCQ):** timestamp_seconds: 195, question_text: "Which market structure has the most elastic demand curve?", options: "Perfect competition,Monopoly,Oligopoly,Monopolistic competition", correct_answer: "Perfect competition", feedback_text: "In perfect competition, products are identical so consumers will switch to a cheaper seller instantly, making demand very elastic.", question_type: "mcq"

The specific YouTube video ID will be confirmed during development (any stable public economics video works -- the system is video-agnostic). For the test plan, I will use a placeholder notation `[TEST_VIDEO_ID]` representing the 11-character YouTube ID of the chosen video.

---

### SC1: Checkpoint Pause (3 tests)

| Test # | SC# | Description | Type | Test Data | Expected Outcome | Phase |
|--------|------|-------------|------|-----------|------------------|-------|
| T01 | SC1 | Video with 3 checkpoints pauses at each one and displays the correct question | Normal | Load `/watch/<video_id>` for a video with Q1 (45s), Q2 (120s), Q3 (195s). Let video play past each timestamp. | Video pauses at (or just after) 45s, 120s, and 195s. At each pause, the question pop-up appears with the correct question_text. "Question X of 3" counter updates after each answer. | 2 |
| T02 | SC1 | Video with exactly 1 checkpoint still pauses and shows question, then completes session | Boundary | Create a video with only Q1 (timestamp_seconds: 45). Load `/watch/<video_id>`. Let video play past 45s. | Video pauses at 45s. Question pop-up shows "What does the law of supply state?" After answering, session completes and redirects to `/summary/<session_id>`. | 2 |
| T03 | SC1 | Rewinding past an already-answered checkpoint does NOT re-trigger it | Boundary | Load `/watch/<video_id>` with Q1 (45s), Q2 (120s), Q3 (195s). Answer Q1 at 45s. Manually drag the video scrubber back to 30s, then let it play past 45s again. | Q1 does NOT re-trigger. The `nextCheckpointIndex` has already advanced past index 0. Video continues playing until it reaches Q2 at 120s. | 2 |

### SC2: Application Questions (1 test)

| Test # | SC# | Description | Type | Test Data | Expected Outcome | Phase |
|--------|------|-------------|------|-----------|------------------|-------|
| T04 | SC2 | Checkpoint question requires application or explanation, not just recall | Normal | Q1: "What does the law of supply state?" (requires explaining a concept). Q3: "Which market structure has the most elastic demand curve?" (requires applying knowledge of market structures). Review question text displayed in the pop-up. | Questions ask students to explain reasoning or apply concepts rather than simply recalling a definition verbatim. The question creation form (from 2.4) provides space for this type of question. | 2 |

### SC3: Immediate Feedback (2 tests)

| Test # | SC# | Description | Type | Test Data | Expected Outcome | Phase |
|--------|------|-------------|------|-----------|------------------|-------|
| T05 | SC3 | Correct short-answer response shows "Correct!" immediately | Normal | At Q1 pop-up, type "As price increases, quantity supplied increases" into the answer field and click [Submit Answer]. | Pop-up changes to feedback view. Green "Correct!" indicator displayed. [Continue Watching] button appears. No page reload occurs (AJAX via `/api/submit-answer`). | 1 |
| T06 | SC3 | Incorrect MCQ response shows "Not quite." immediately | Normal | At Q3 pop-up (MCQ), select "Monopoly" from the radio buttons and click [Submit Answer]. Correct answer is "Perfect competition". | Pop-up changes to feedback view. Red "Not quite." indicator displayed. Response appears within 3 seconds of clicking [Submit Answer]. | 1 |

### SC4: Constructive Feedback (2 tests)

| Test # | SC# | Description | Type | Test Data | Expected Outcome | Phase |
|--------|------|-------------|------|-----------|------------------|-------|
| T07 | SC4 | Wrong short-answer shows feedback_text from database | Normal | At Q2 pop-up, type "oligopoly" and click [Submit Answer]. Correct answer is "monopoly". | Feedback pop-up shows: "Your answer: oligopoly", the correct answer "monopoly", and the constructive feedback: "A monopoly is a market structure where a single firm is the sole provider of a good or service." | 1 |
| T08 | SC4 | Wrong MCQ answer shows feedback_text and identifies correct option | Normal | At Q3 pop-up, select "Oligopoly" and click [Submit Answer]. Correct answer is "Perfect competition". | Feedback pop-up shows: red "Not quite." indicator, the student's selection "Oligopoly", the correct answer "Perfect competition", and the feedback: "In perfect competition, products are identical so consumers will switch to a cheaper seller instantly, making demand very elastic." | 1 |

### SC5: Video Selection (3 tests)

| Test # | SC# | Description | Type | Test Data | Expected Outcome | Phase |
|--------|------|-------------|------|-----------|------------------|-------|
| T09 | SC5 | Valid full YouTube URL adds video and navigates to create page | Normal | On home page (`/`), paste `https://www.youtube.com/watch?v=[TEST_VIDEO_ID]` into the URL input field and click [Go]. | Page navigates to `/create/<video_id>`. Video title and embedded player are displayed. Video is saved to `videos` table with correct `youtube_id`, `title`, and `channel_name`. | 1 |
| T10 | SC5 | Short-format YouTube URL (youtu.be) is accepted | Boundary | On home page, paste `https://youtu.be/[TEST_VIDEO_ID]` into the URL input field and click [Go]. | System extracts the same 11-character YouTube ID. Page navigates to `/create/<video_id>` with the video loaded correctly. | 2 |
| T11 | SC5 | Non-YouTube URL is rejected with error message | Erroneous | On home page, paste `https://www.vimeo.com/123456789` into the URL input field and click [Go]. | Error message displayed (e.g. "Please enter a valid YouTube URL"). No video added to `videos` table. User remains on the home page. | 1 |

### SC6: YouTube Works (2 tests)

| Test # | SC# | Description | Type | Test Data | Expected Outcome | Phase |
|--------|------|-------------|------|-----------|------------------|-------|
| T12 | SC6 | Known public YouTube video loads and plays in the embedded IFrame player | Normal | Navigate to `/watch/<video_id>` for the test video with `youtube_id = [TEST_VIDEO_ID]`. | YouTube IFrame player renders on the page. Video plays when the student clicks play. Video title is displayed above the player. | 1 |
| T13 | SC6 | Deleted or private video ID produces graceful error, not a crash | Erroneous | Manually insert a row into the `videos` table with `youtube_id = "xxxxxxxxxxx"` (a non-existent/deleted video). Navigate to `/watch/<video_id>`. | System handles the YouTube player error gracefully. Either an error message is displayed ("This video is unavailable") or the player shows YouTube's own error state. The application does not crash. | 2 |

### SC7: Session Summary (2 tests)

| Test # | SC# | Description | Type | Test Data | Expected Outcome | Phase |
|--------|------|-------------|------|-----------|------------------|-------|
| T14 | SC7 | Session with mixed results shows correct score and per-question breakdown | Normal | Complete a session answering Q1 correctly ("As price increases, quantity supplied increases"), Q2 incorrectly ("oligopoly"), and Q3 correctly (select "Perfect competition"). Navigate to `/summary/<session_id>`. | Summary page shows "2 / 3 correct (67%)". Per-question breakdown shows: Q1 green (correct), Q2 red with feedback text and correct answer, Q3 green (correct). Questions ordered by timestamp (45s, 120s, 195s). | 1 |
| T15 | SC7 | Session with all correct answers shows 100% and no wrong-answer feedback sections | Boundary | Complete a session answering all 3 questions correctly. Navigate to `/summary/<session_id>`. | Summary page shows "3 / 3 correct (100%)". All three questions show green indicators. No constructive feedback sections displayed (feedback only appears for wrong answers). | 2 |

### SC8: Progress Tracking (2 tests)

| Test # | SC# | Description | Type | Test Data | Expected Outcome | Phase |
|--------|------|-------------|------|-----------|------------------|-------|
| T16 | SC8 | Multiple sessions for the same video appear on progress page with correct stats | Normal | Complete the test video 3 times with scores: 1/3, 3/3, 2/3. Navigate to `/progress`. | Progress page shows one card for the test video with: Sessions: 3, Best: 3/3 (100%), Latest: 2/3 (67%). | 1 |
| T17 | SC8 | Multiple different videos appear on progress page, sorted weakest-first | Normal | Complete sessions for two different videos: Video A with best score 80%, Video B with best score 40%. Navigate to `/progress`. | Progress page shows Video B (40%) above Video A (80%). Both cards show correct session counts, best scores, and latest scores. Sorted by `best_percentage` ascending (weakest first, as designed in 2.3). | 2 |

### SC9: Completion Indicator (2 tests)

| Test # | SC# | Description | Type | Test Data | Expected Outcome | Phase |
|--------|------|-------------|------|-----------|------------------|-------|
| T18 | SC9 | Answering the final checkpoint triggers session completion | Normal | During a 3-question session, answer Q3 (the final checkpoint at 195s) and click [Continue Watching] on the feedback pop-up. | After clicking [Continue Watching] on the last question's feedback, the system calls `/api/complete-session`, the session's `completed` field is set to 1 in the database, and the student is redirected to `/summary/<session_id>`. | 1 |
| T19 | SC9 | Session with only 1 question completes after that single question | Boundary | Create a video with only Q1 (timestamp_seconds: 45). Start a session. Answer Q1 and click [Continue Watching]. | Session completes immediately after the single question. Student is redirected to `/summary/<session_id>`. Summary shows "1 / 1 correct (100%)" or "0 / 1 correct (0%)" depending on the answer. | 2 |

### SC10: Question Creation (3 tests)

| Test # | SC# | Description | Type | Test Data | Expected Outcome | Phase |
|--------|------|-------------|------|-----------|------------------|-------|
| T20 | SC10 | Create a short-answer question with all fields -- saved to database and appears during playback | Normal | On `/create/<video_id>`, fill in: Timestamp: 45, Type: Short Answer, Question: "What does the law of supply state?", Correct answer: "As price increases, quantity supplied increases", Feedback: "Think about it from the producer's perspective -- when the price of a good rises, producers have more incentive to supply it because they can earn more revenue." Click [Save Question]. Then navigate to `/watch/<video_id>` and let video reach 45s. | Question appears in the "Questions added" list on the create page. Database `questions` table contains a new row with all fields populated. During playback, the question pop-up appears at 45s with the correct question_text. | 1 |
| T21 | SC10 | Create a question at timestamp 0 (very start of video) | Boundary | On `/create/<video_id>`, set Timestamp: 0, Question: "Before watching, what do you already know about supply?", Correct answer: "any reasonable prior knowledge", Feedback: "This was just to get you thinking." Click [Save Question]. Start a session. | Question is saved with `timestamp_seconds: 0`. During playback, the question triggers immediately (at or after 0 seconds, caught by `>=` check). Session functions normally after answering. | 2 |
| T22 | SC10 | Submitting the question form with empty required fields shows validation error | Erroneous | On `/create/<video_id>`, leave the Question text field blank, fill in all other fields. Click [Save Question]. | Validation error displayed (e.g. "Question cannot be empty"). Question is NOT saved to the database. Form remains on the page with other fields preserved. Repeat for empty correct_answer and empty feedback_text fields. | 1 |

### SC11: 3-Second Load (2 tests)

| Test # | SC# | Description | Type | Test Data | Expected Outcome | Phase |
|--------|------|-------------|------|-----------|------------------|-------|
| T23 | SC11 | Question pop-up appears within 3 seconds of video reaching a checkpoint | Performance | Load `/watch/<video_id>` for the 3-question test video. Using browser developer tools (Network tab), observe the time between the video reaching 45s and the question pop-up appearing on screen. | Pop-up appears in under 3 seconds. Because checkpoints are pre-loaded into browser memory on page load (design decision from 2.1), there is no server request at this point -- display should be near-instantaneous. | 2 |
| T24 | SC11 | Page with 10+ checkpoints still loads and displays questions within 3 seconds | Performance | Create a video with 10 questions at timestamps 10, 20, 30, 40, 50, 60, 70, 80, 90, 100. Load `/watch/<video_id>`. Using browser developer tools, check that `/api/checkpoints/<video_id>` returns all 10 checkpoints, and that the first question pop-up (at 10s) appears within 3 seconds. | All 10 checkpoints loaded successfully. First pop-up appears within 3 seconds. Pre-loading handles larger checkpoint sets without performance degradation. | 2 |

### SC12: Chrome + Firefox (2 tests)

| Test # | SC# | Description | Type | Test Data | Expected Outcome | Phase |
|--------|------|-------------|------|-----------|------------------|-------|
| T25 | SC12 | Full session works correctly in Google Chrome | Compatibility | In Chrome: paste a YouTube URL on the home page, create 2 questions, start a session, answer both questions, view summary, view progress page. | All pages render correctly. YouTube player loads and plays. Checkpoints trigger and pause the video. Answer submission works via AJAX. Summary and progress pages display correct data. No JavaScript errors in the console. | 2 |
| T26 | SC12 | Same session works identically in Mozilla Firefox | Compatibility | In Firefox: repeat the exact same steps as T25 with the same video and questions. | Identical behaviour to Chrome. All pages render correctly. YouTube IFrame API works. AJAX calls succeed. No layout differences that affect usability. No JavaScript errors in the console. | 2 |

### SC13: No-Instructions Navigation (1 test)

| Test # | SC# | Description | Type | Test Data | Expected Outcome | Phase |
|--------|------|-------------|------|-----------|------------------|-------|
| T27 | SC13 | A new user can navigate from home to session completion without written instructions | Usability | Ask someone unfamiliar with the tool to complete the following tasks with no guidance: (1) add a YouTube video, (2) create at least one question for it, (3) start a session, (4) answer the question, (5) view their summary, (6) find their progress page. | The user completes all 6 tasks using only the on-screen labels and buttons (e.g. "Paste a YouTube video URL to start an active revision session", [Go], [Save Question], [Start Session], [Submit Answer], [Continue Watching], [View Progress]). No written instructions or verbal guidance needed. If the user gets stuck at any point, note which step and which label was unclear. | 2 |

---

### Additional Erroneous/Edge Case Tests

| Test # | SC# | Description | Type | Test Data | Expected Outcome | Phase |
|--------|------|-------------|------|-----------|------------------|-------|
| T11b | SC5 | SQL injection attempt in URL field is handled safely | Erroneous | On home page, type `'; DROP TABLE videos; --` into the URL input field and click [Go]. | Input is treated as an invalid URL string. Error message displayed. Database is completely unaffected -- parameterized queries prevent the SQL from executing. Verify by checking that the `videos` table still contains all previous data. | 2 |

**Note:** T11b is listed separately to maintain the clean SC5 grouping above. It counts as part of the 27 total tests. The actual numbering for the student-writer can fold this into the main table as test 28 if preferred, or it can replace one of the T24-level tests if the count needs to stay at 27. I recommend **keeping it as a 28th test** -- one extra test for security awareness is worth it.

**Final count: 28 tests.**

---

### Distribution Summary

| SC# | Tests | Types Covered |
|------|-------|---------------|
| SC1 | T01, T02, T03 | Normal, Boundary, Boundary |
| SC2 | T04 | Normal (qualitative) |
| SC3 | T05, T06 | Normal, Normal |
| SC4 | T07, T08 | Normal, Normal |
| SC5 | T09, T10, T11, T11b | Normal, Boundary, Erroneous, Erroneous |
| SC6 | T12, T13 | Normal, Erroneous |
| SC7 | T14, T15 | Normal, Boundary |
| SC8 | T16, T17 | Normal, Normal |
| SC9 | T18, T19 | Normal, Boundary |
| SC10 | T20, T21, T22 | Normal, Boundary, Erroneous |
| SC11 | T23, T24 | Performance, Performance |
| SC12 | T25, T26 | Compatibility, Compatibility |
| SC13 | T27 | Usability |

**Data type coverage across full plan:** Normal (14), Boundary (7), Erroneous (4), Performance (2), Compatibility (2), Usability (1) -- all three required categories (normal, boundary, erroneous) are well-represented.

---

### Algorithm Edge Cases Covered

Cross-reference against Section C of the reference sheet:

| Edge Case from 2.3 | Test(s) | How It Is Tested |
|---------------------|---------|------------------|
| `>=` timing (not `==`) | T01, T21 | T01 verifies checkpoints trigger even if polled slightly after the exact second. T21 tests timestamp 0 with the `>=` check. |
| Already-triggered checkpoints (`nextCheckpointIndex`) | T03 | Rewind past answered checkpoint, confirm no re-trigger. |
| All checkpoints done (session completion) | T01, T18 | T01 plays through all 3 checkpoints. T18 explicitly tests the final-checkpoint-to-completion transition. |
| Single checkpoint boundary | T02, T19 | Both test a video with exactly 1 question. |
| Case insensitivity in normalisation | T05 (implicitly) | Covered more directly in Phase 1 iterative testing of `/api/submit-answer`. See iterative strategy note below. |
| Trailing whitespace / punctuation | Iterative Phase 1 | During development of `/api/submit-answer`, test: input " monopoly " matches "monopoly"; input "monopoly." matches "monopoly". These are component-level tests in the iterative phase. |
| Normalisation does NOT fix partial matches | Iterative Phase 1 | Test: input "the process of photosynthesis" does NOT match "photosynthesis". |
| MCQ exact match (no normalisation) | T06, T08 | MCQ answer selected from radio buttons matches exactly. |
| Division-by-zero guard in scoring | Noted as defensive | The guard exists in the algorithm (2.3) but cannot be triggered in normal use because a session requires at least 1 answered question before `/api/complete-session` is called. |
| Score storage as raw count | T14 | Summary shows "2 / 3 correct (67%)" -- both raw count and percentage. |
| Weakest-first sorting on progress | T17 | Two videos with different scores, verify ordering. |

**Note for the student-writer:** The normalisation edge cases (case, whitespace, punctuation, partial match) are tested during Phase 1 iterative testing of the `/api/submit-answer` route. They do not need separate rows in the post-development test table because they are component-level tests, not end-to-end tests. However, the iterative testing strategy section should mention them explicitly.

---

### Validation Rules Covered

Cross-reference against Section D of the reference sheet:

| Validation Rule | Test(s) | Coverage |
|-----------------|---------|----------|
| V1: YouTube URL not empty | T11 (partially -- tests non-YouTube URL) | Could also test empty URL, but the client-side validation will prevent empty submission. Covered adequately. |
| V2: Valid 11-char YouTube ID | T11 (non-YouTube domain fails) | The regex catches this. |
| V3: YouTube URL format regex | T09 (full URL), T10 (short URL), T11 (non-YouTube) | All three URL format variations tested. |
| V4: youtu.be short format accepted | T10 | Boundary test specifically for this. |
| V5: Student answer not empty | Iterative Phase 1 | Test submitting whitespace-only answer " " to `/api/submit-answer`. |
| V7: Timestamp non-negative | Iterative Phase 1 | Test entering -5 as timestamp on `/create/<video_id>`. |
| V10: Question text not empty | T22 | Explicitly tests blank question field. |
| V12: Correct answer not empty | T22 (note says "repeat for empty correct_answer") | Same test pattern for this field. |
| V13: Feedback text not empty | T22 (note says "repeat for empty feedback_text") | Same test pattern for this field. |
| V18: SQL injection | T11b | Explicit injection attempt in URL field. |

---

## 3. Test Data Justification

Three categories of test data are used throughout the plan, each serving a different purpose.

**Normal data** represents typical, expected inputs -- the kind of data the system will handle in everyday use. A valid YouTube URL, a correctly spelled answer, a question with all fields filled in. Testing with normal data confirms the system works under standard conditions. If normal data tests fail, there is a fundamental problem with the implementation.

**Boundary data** targets edge cases at the limits of valid input. A video with exactly 1 checkpoint (the minimum for a meaningful session), a checkpoint at timestamp 0 (the earliest possible moment), a session where every answer is correct (boundary of the scoring algorithm), rewinding past an already-triggered checkpoint. These are all valid inputs, but they test the system's behaviour at the extremes where bugs are most likely to hide. The `>=` timing check in the checkpoint algorithm, for example, would pass normal testing but could fail at timestamp 0 if not designed carefully.

**Erroneous data** represents invalid inputs that the system must reject gracefully -- a non-YouTube URL, an empty question field, a SQL injection string. These tests verify that the system shows helpful error messages instead of crashing, and that validation rules from 2.5 actually work. The SQL injection test specifically confirms that parameterized queries protect the database from malicious input.

---

## 4. Iterative Testing Strategy

Development will proceed feature-by-feature, with testing at each stage before integrating with the next component.

**Stage 1: Database setup.** Create all four tables (`videos`, `questions`, `sessions`, `answers`). Test by inserting sample rows directly via SQLite and verifying constraints: `CHECK(timestamp_seconds >= 0)` rejects -1, `NOT NULL` on `question_text` rejects empty inserts, `UNIQUE` on `youtube_id` rejects duplicates.

**Stage 2: Video entry and storage.** Build the `/` route (home page) with URL input. Test T09 (valid YouTube URL accepted) and T11 (non-YouTube URL rejected). Verify rows appear in the `videos` table with correct `youtube_id`, `title`, and `channel_name`.

**Stage 3: Question creation.** Build `/create/<video_id>` (GET and POST). Test T20 (create a short-answer question with all fields) and T22 (empty fields rejected). Verify rows appear in the `questions` table with correct field values. Also test MCQ creation: verify `options` field stores comma-separated values and `question_type` is set to "mcq".

**Stage 4: Video playback with checkpoints.** Build `/watch/<video_id>` and `/api/checkpoints/<video_id>`. Test T12 (YouTube player loads and plays). Verify that `/api/checkpoints/<video_id>` returns JSON with all questions ordered by `timestamp_seconds`. Test the checkpoint synchronisation loop: verify the `>=` timing catch works, verify `nextCheckpointIndex` increments correctly. This is where the normalisation edge cases are tested at the component level:
- Type "Monopoly" (capital M) when correct answer is "monopoly" -- should be marked correct (case insensitivity).
- Type " monopoly " (leading/trailing spaces) -- should be marked correct (trim).
- Type "monopoly." (trailing period) -- should be marked correct (punctuation strip).
- Type "the process of photosynthesis" when correct answer is "photosynthesis" -- should be marked WRONG (normalisation does not fix partial matches).

**Stage 5: Answer submission and feedback.** Build `/api/submit-answer`. Test T05 (correct answer shows "Correct!"), T06 (wrong MCQ shows "Not quite."), T07 (wrong short-answer shows feedback_text), T08 (wrong MCQ shows feedback + correct answer). Verify that each answer is saved to the `answers` table with correct `is_correct` value (0 or 1).

**Stage 6: Session completion and summary.** Build `/api/complete-session` and `/summary/<session_id>`. Test T14 (mixed results show correct score and breakdown) and T18 (final checkpoint triggers completion). Verify that `sessions.completed` is set to 1, `sessions.score` matches `SUM(is_correct)`, and `sessions.total_questions` matches `COUNT(*)` from the `answers` table.

**Stage 7: Progress tracking.** Build `/progress`. Test T16 (multiple sessions for same video) and T17 (weakest-first sorting). Verify the progress page correctly aggregates session data using the dictionary approach from 2.3.

**Stage 8: Cross-browser testing.** After everything works in Chrome (the primary development browser), run T25 and T26 to verify identical behaviour in Firefox. Check for any JavaScript compatibility issues, CSS rendering differences, or YouTube IFrame API quirks.

---

## Flags & Concerns

**[FLAG: SC2 is inherently qualitative.]** SC2 ("questions must require application or explanation") cannot be tested purely by the system -- it depends on the quality of the questions the user writes. T04 is a manual review check, not an automated verification. The student-writer should acknowledge this honestly rather than pretending the system enforces question quality.

**[FLAG: Normalisation edge cases span iterative and post-development phases.]** The detailed normalisation tests (case, whitespace, punctuation, partial match) are component-level tests that belong in Phase 1 iterative testing. They should be mentioned in the iterative strategy section but do NOT need separate rows in the post-development table. The post-development table tests the end-to-end flow; the iterative section tests the algorithm internals.

**[FLAG: Test video stability.]** The test plan depends on a specific YouTube video remaining public and available. The student-writer should note that if the chosen test video becomes unavailable, any public YouTube video can be substituted -- the system is video-agnostic, so the specific video does not affect test validity.

**[FLAG: T11b (SQL injection) must be framed appropriately.]** This is not penetration testing or security auditing -- it is a single erroneous data test that demonstrates awareness of parameterized queries. The student-writer should present it as "I included a SQL injection string as erroneous test data to verify that my parameterized queries handle it safely" rather than implying a comprehensive security analysis.

**[FLAG: T04 and T27 are subjective tests.]** T04 (question quality) and T27 (usability without instructions) do not have objectively measurable pass/fail criteria in the same way as the other tests. This is fine -- they test qualitative success criteria (SC2 and SC13) that are inherently subjective. The student-writer should frame them as manual checks rather than binary pass/fail tests.

---

## Recommendation

The test plan above contains 28 tests covering all 13 success criteria with normal, boundary, and erroneous data types well-distributed throughout. The two-phase structure (iterative + post-development) is clearly justified and matches the OCR Band 3 requirement.

**For the student-writer:**
1. Present the testing approach overview first (~100-150 words prose).
2. Present the test plan as a single table with all 28 tests (or 27 if T11b is folded into the SC5 group as a replacement for a separate row). The table format should be: Test #, SC#, Description, Type, Test Data, Expected Outcome, Phase.
3. Follow with the test data justification (~100-150 words prose).
4. End with the iterative testing strategy (~100-150 words prose), covering the 8 stages.
5. Total target: ~400-600 words of prose plus the table.

**Key writing notes:**
- The test data must remain SPECIFIC throughout -- actual question text, actual answer strings, actual timestamps. If the student-writer generalises any test data, it drops from Band 3 to Band 2.
- Reference exact route names (`/api/submit-answer`, not "the answer route") and exact UI labels (`[Continue Watching]`, not "the continue button").
- The iterative section should mention the normalisation edge cases explicitly (case, whitespace, punctuation, partial match) even though they are not separate rows in the main table.
- Frame T11b naturally -- "I also tested what would happen if someone typed a SQL injection string into the URL field" rather than "I conducted SQL injection penetration testing."

### Status: [STATUS: ready]

All 13 success criteria are covered. All three data types (normal, boundary, erroneous) are present. Both testing phases are described. Test data is specific and reproducible. Algorithm edge cases from 2.3 and validation rules from 2.5 are cross-referenced. The analysis is complete and ready for the spec-checker.
