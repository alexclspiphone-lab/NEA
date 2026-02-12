## 2.6 Test Strategy

With the structures, variables, and validation rules all defined, I need to plan how I'm actually going to test everything -- what data I'll use, what I expect to happen, and in what order.

### Testing Approach

I planned two phases of testing. The first phase means testing each feature as I build it -- so when I finish the video entry route, I test it with real URLs before I move on to question creation. If something breaks right after I built it, I know exactly where the problem is. The second phase means going through all thirteen success criteria systematically after everything is built and working together. This catches problems that only show up when the different parts interact -- a route that works fine on its own might behave differently when the JavaScript on the video player page is actually calling it.

I'm using three types of test data throughout: normal (typical valid inputs), boundary (edge cases that are still valid but push the system to its limits), and erroneous (invalid inputs the system should reject). All tests use a single reference video and three pre-created questions so the results stay consistent and comparable.

### Test Data Context

To keep the tests consistent, I'm using the same economics video and three questions throughout. The specific YouTube video will be chosen during development -- any stable public economics video works, since the system doesn't care about content. I'll use `[TEST_VIDEO_ID]` as a placeholder for the 11-character YouTube ID.

- **Q1 (Short-answer, 45s):** "What does the law of supply state?" -- correct answer: "As price increases, quantity supplied increases"
- **Q2 (Short-answer, 120s):** "What is the term for a market with only one seller?" -- correct answer: "monopoly"
- **Q3 (MCQ, 195s):** "Which market structure has the most elastic demand curve?" -- options: Perfect competition, Monopoly, Oligopoly, Monopolistic competition -- correct answer: "Perfect competition"

### Test Plan

| Test | SC | Description | Type | Test Data | Expected Outcome | Phase |
|------|-----|-------------|------|-----------|------------------|-------|
| T01 | SC1 | Load video with 3 checkpoints and check the video pauses at each one | Normal | Load `/watch/<video_id>` with Q1 (45s), Q2 (120s), Q3 (195s). Let video play past each timestamp. | Video pauses at (or just after) 45s, 120s, and 195s. Question pop-up appears with the correct `question_text` each time. "Question X of 3" counter updates after each answer. | 2 |
| T02 | SC1 | Video with exactly 1 checkpoint still pauses and completes the session | Boundary | Create a video with only Q1 (`timestamp_seconds`: 45). Load `/watch/<video_id>`. Let video play past 45s. | Video pauses at 45s. Pop-up shows "What does the law of supply state?" After answering, session completes and redirects to `/summary/<session_id>`. | 2 |
| T03 | SC1 | Rewind past an already-answered checkpoint and check it doesn't re-trigger | Boundary | Load `/watch/<video_id>` with all 3 questions. Answer Q1 at 45s. Drag the scrubber back to 30s, let it play past 45s again. | Q1 does not re-trigger. `nextCheckpointIndex` has already advanced past index 0. Video continues to Q2 at 120s. | 2 |
| T04 | SC2 | Review the question text to check it asks for application, not just recall | Normal | Q1: "What does the law of supply state?" (requires explaining a concept). Q3: "Which market structure has the most elastic demand curve?" (requires applying knowledge). Review the text displayed in the pop-up. | Questions ask students to explain reasoning or apply concepts rather than simply recalling a definition. | 2 |
| T05 | SC3 | Type the correct answer and check "Correct!" appears immediately | Normal | At Q1 pop-up, type "As price increases, quantity supplied increases" and click [Submit Answer]. | Pop-up changes to feedback view. Green "Correct!" indicator. [Continue Watching] button appears. No page reload (AJAX via `/api/submit-answer`). | 1 |
| T06 | SC3 | Select a wrong MCQ option and check "Not quite." appears immediately | Normal | At Q3 pop-up, select "Monopoly" from the radio buttons and click [Submit Answer]. Correct answer is "Perfect competition". | Pop-up changes to feedback view. Red "Not quite." indicator. Response appears within 3 seconds. | 1 |
| T07 | SC4 | Type the wrong short-answer and check `feedback_text` from the database is shown | Normal | At Q2 pop-up, type "oligopoly" and click [Submit Answer]. Correct answer is "monopoly". | Feedback pop-up shows "Your answer: oligopoly", the correct answer "monopoly", and the feedback: "A monopoly is a market structure where a single firm is the sole provider of a good or service." | 1 |
| T08 | SC4 | Select the wrong MCQ option and check feedback identifies the correct one | Normal | At Q3 pop-up, select "Oligopoly" and click [Submit Answer]. Correct answer is "Perfect competition". | Red "Not quite." indicator. Shows the student's selection "Oligopoly", the correct answer "Perfect competition", and the feedback about elastic demand in perfect competition. | 1 |
| T09 | SC5 | Paste a valid full YouTube URL and check it navigates to the create page | Normal | On `/`, paste `https://www.youtube.com/watch?v=[TEST_VIDEO_ID]` and click [Go]. | Page navigates to `/create/<video_id>`. Video title and embedded player displayed. Video saved to `videos` table with correct `youtube_id`, `title`, and `channel_name`. | 1 |
| T10 | SC5 | Try the short `youtu.be` link format and check it still works | Boundary | On `/`, paste `https://youtu.be/[TEST_VIDEO_ID]` and click [Go]. | System extracts the same 11-character YouTube ID. Page navigates to `/create/<video_id>` with the video loaded. | 2 |
| T11 | SC5 | Paste a non-YouTube URL and check it shows an error | Erroneous | On `/`, paste `https://www.vimeo.com/123456789` and click [Go]. | Error message displayed (e.g. "Please enter a valid YouTube URL"). No video added to `videos` table. User stays on the home page. | 1 |
| T12 | SC6 | Check a known public YouTube video loads and plays in the embedded player | Normal | Navigate to `/watch/<video_id>` for the test video with `youtube_id = [TEST_VIDEO_ID]`. | YouTube IFrame player renders on the page. Video plays when the student clicks play. Video title displayed above the player. | 1 |
| T13 | SC6 | Try loading a deleted or private video and check it doesn't crash | Erroneous | Insert a row into `videos` with `youtube_id = "xxxxxxxxxxx"` (non-existent video). Navigate to `/watch/<video_id>`. | The app doesn't crash -- it shows an error message or YouTube's own error screen. | 2 |
| T14 | SC7 | Complete a session with mixed results and check the summary shows the right score | Normal | Answer Q1 correctly ("As price increases, quantity supplied increases"), Q2 incorrectly ("oligopoly"), Q3 correctly (select "Perfect competition"). Navigate to `/summary/<session_id>`. | Summary shows "2 / 3 correct (67%)". Per-question breakdown: Q1 green, Q2 red with feedback and correct answer, Q3 green. Ordered by timestamp (45s, 120s, 195s). | 1 |
| T15 | SC7 | Get every answer right and check the summary shows 100% with no wrong-answer feedback | Boundary | Answer all 3 questions correctly. Navigate to `/summary/<session_id>`. | Summary shows "3 / 3 correct (100%)". All three questions show green indicators. No constructive feedback sections displayed. | 2 |
| T16 | SC8 | Complete the same video multiple times and check the progress page shows correct stats | Normal | Complete the test video 3 times with scores: 1/3, 3/3, 2/3. Navigate to `/progress`. | Progress page shows one card for the test video: Sessions: 3, Best: 3/3 (100%), Latest: 2/3 (67%). | 1 |
| T17 | SC8 | Complete sessions for different videos and check they're sorted weakest-first | Normal | Complete sessions for two videos: Video A best score 80%, Video B best score 40%. Navigate to `/progress`. | Video B (40%) appears above Video A (80%). Both cards show correct session counts, best scores, and latest scores. | 2 |
| T18 | SC9 | Answer the last question and check the session completes | Normal | During a 3-question session, answer Q3 (195s) and click [Continue Watching] on the feedback pop-up. | System calls `/api/complete-session`. `completed` field set to 1 in the database. Student redirected to `/summary/<session_id>`. | 1 |
| T19 | SC9 | Start a session with only 1 question and check it completes after that single question | Boundary | Create a video with only Q1 (45s). Start a session. Answer Q1 and click [Continue Watching]. | Session completes immediately. Redirects to `/summary/<session_id>`. Summary shows "1 / 1 correct (100%)" or "0 / 1 correct (0%)" depending on the answer. | 2 |
| T20 | SC10 | Create a short-answer question with all fields and check it appears during playback | Normal | On `/create/<video_id>`, fill in: Timestamp: 45, Type: Short Answer, Question: "What does the law of supply state?", Correct answer: "As price increases, quantity supplied increases", Feedback: "Think about it from the producer's perspective..." Click [Save Question]. Then navigate to `/watch/<video_id>` and let video reach 45s. | Question appears in the "Questions added" list on the create page. Row saved to `questions` table with all fields. During playback, pop-up appears at 45s with the correct `question_text`. | 1 |
| T21 | SC10 | Create a question at timestamp 0 (very start of the video) | Boundary | On `/create/<video_id>`, set Timestamp: 0, Question: "Before watching, what do you already know about supply?", Correct answer: "any reasonable prior knowledge", Feedback: "This was just to get you thinking." Click [Save Question]. Start a session. | Question saved with `timestamp_seconds: 0`. During playback, question triggers immediately (caught by the `>=` check). Session works normally after answering. | 2 |
| T22 | SC10 | Leave required fields blank and check validation errors appear | Erroneous | On `/create/<video_id>`, leave the Question text field blank, fill in all other fields. Click [Save Question]. Repeat for empty `correct_answer` and empty `feedback_text`. | Validation error displayed (e.g. "Question cannot be empty"). Question not saved to database. Form stays on the page with other fields preserved. | 1 |
| T23 | SC11 | Check the question pop-up appears within 3 seconds of a checkpoint | Performance | Load `/watch/<video_id>` for the 3-question test video. Using browser dev tools (Network tab), time between video reaching 45s and the pop-up appearing. | Pop-up appears in under 3 seconds. Because checkpoints are pre-loaded into browser memory on page load, there's no server request at this point -- should be near-instantaneous. | 2 |
| T24 | SC11 | Create a video with 10+ checkpoints and check it still loads quickly | Performance | Create a video with 10 questions at timestamps 10, 20, 30, 40, 50, 60, 70, 80, 90, 100. Load `/watch/<video_id>`. Check `/api/checkpoints/<video_id>` returns all 10 and the first pop-up (at 10s) appears within 3 seconds. | All 10 checkpoints loaded. First pop-up within 3 seconds. Pre-loading handles larger sets without slowing down. | 2 |
| T25 | SC12 | Run a full session in Google Chrome | Compatibility | In Chrome: paste a YouTube URL on `/`, create 2 questions, start a session, answer both, view summary, view progress. | All pages render correctly. YouTube player loads. Checkpoints trigger. AJAX calls work. Summary and progress show correct data. No JavaScript errors in the console. | 2 |
| T26 | SC12 | Repeat the same session in Mozilla Firefox | Compatibility | In Firefox: repeat the exact same steps as T25 with the same video and questions. | Identical behaviour to Chrome. All pages render. YouTube IFrame API works. AJAX calls succeed. No layout differences that affect usability. | 2 |
| T27 | SC13 | Ask someone who hasn't seen the tool to complete a full session without instructions | Usability | Ask an unfamiliar user to: (1) add a YouTube video, (2) create at least one question, (3) start a session, (4) answer the question, (5) view their summary, (6) find their progress page. No guidance given. | The user completes all 6 tasks using only on-screen labels ([Go], [Save Question], [Start Session], [Submit Answer], [Continue Watching], [View Progress]). If they get stuck, note which step and which label was unclear. | 2 |
| T28 | SC5 | Type a SQL injection string into the URL field and check the database is unaffected | Erroneous | On `/`, type `'; DROP TABLE videos; --` and click [Go]. | Input treated as an invalid URL. Error message displayed. Database completely unaffected -- my parameterised queries should stop this from doing anything. Verify `videos` table still contains all previous data. | 2 |

### Why These Data Types

Most of the tests use normal data -- valid URLs, correctly filled forms, typical answers. If these tests fail, something fundamental is broken and I need to fix it before anything else.

Boundary tests check the edges. A video with exactly 1 checkpoint, a timestamp of 0, a session where every answer is correct, rewinding past an already-answered checkpoint. These are all valid inputs, but they push the system to its limits where bugs tend to hide. The `>=` timing check in the checkpoint algorithm, for example, might pass every normal test but could fail at timestamp 0 if I didn't think it through.

Erroneous tests check what happens when inputs are wrong. A Vimeo link, a blank question field, a SQL injection string. The system should show an error message, not crash. These map directly back to the validation rules from 2.5.

### Iterative Testing Order

As I build each feature, I'll test it before moving on to the next one.

**Stage 1 -- Database setup.** Create all four tables and test the constraints directly: `CHECK(timestamp_seconds >= 0)` rejects -1, `NOT NULL` on `question_text` rejects empty inserts, `UNIQUE` on `youtube_id` rejects duplicates.

**Stage 2 -- Video entry and storage.** Build the `/` route. Run T09 (valid URL) and T11 (non-YouTube URL). Check rows appear in the `videos` table.

**Stage 3 -- Question creation.** Build `/create/<video_id>`. Run T20 (create question) and T22 (empty fields rejected). Check the `questions` table.

**Stage 4 -- Video playback with checkpoints.** Build `/watch/<video_id>` and `/api/checkpoints/<video_id>`. Run T12 (video loads and plays). This is where I test the answer checking in detail -- things like whether "Monopoly" with a capital M still matches "monopoly", whether " monopoly " with leading spaces gets trimmed correctly, whether "monopoly." with a trailing period still counts, and crucially whether "the process of photosynthesis" does NOT match "photosynthesis" (because normalisation strips punctuation and whitespace, but it can't fix partial matches).

**Stage 5 -- Answer submission and feedback.** Build `/api/submit-answer`. Run T05, T06, T07, T08. Check each answer is saved to the `answers` table with the right `is_correct` value.

**Stage 6 -- Session completion and summary.** Build `/api/complete-session` and `/summary/<session_id>`. Run T14 and T18. Check `sessions.completed` is set to 1 and `sessions.score` matches the actual count.

**Stage 7 -- Progress tracking.** Build `/progress`. Run T16 and T17. Check the weakest-first sorting works.

**Stage 8 -- Cross-browser.** After everything works in Chrome, run T25 and T26 in Firefox to check for any JavaScript or layout differences.

Some of these tests -- especially T04 and T27 -- are harder to judge than the others. Whether a question genuinely requires application rather than recall, and whether someone can use the tool without me explaining it, aren't things I can check with a simple pass or fail. I think the best I can do is be honest about it when I get to those tests. The rest have clear expected outcomes, and I'll work through them as I build each feature.
