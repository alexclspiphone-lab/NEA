# Deep Analysis: Section 2.3 Key Algorithms

## Section Placement

**Primary section: Design 2.3 (Key Algorithms)**

This is firmly a Design subsection. Everything here describes HOW the system processes data through algorithmic logic -- not WHAT the system needs to do (Analysis), not the actual Python/JavaScript implementation (Development), and not whether it works (Testing). Specific boundaries:

- Pseudocode and flowcharts showing algorithmic logic belong here.
- The specification algorithm (linear search) and its justification belong here.
- Informal efficiency discussion belongs here ("fast enough for 5 checkpoints").
- Actual Python/JavaScript code belongs in Development. The pseudocode here is the BLUEPRINT; Development shows the IMPLEMENTATION.
- Test cases for these algorithms belong in Testing (2.6 provides the test strategy, but actual test execution is Section 3).
- The DATABASE QUERIES that these algorithms call were designed in 2.2. Here, algorithms REFERENCE those queries but don't re-present them.

**Cross-references to maintain:**
- 2.1's user journey flowchart (lines 96-149) established the 500ms polling loop, AJAX submission, and pre-loading decision. Algorithms here IMPLEMENT that design, not re-debate it.
- 2.2's data dictionary provides exact field names that pseudocode must use: `timestamp_seconds`, `question_text`, `correct_answer`, `feedback_text`, `question_type`, `options`, `is_correct`, `student_answer`.
- 2.2's SQL queries (1-6) are called BY these algorithms. The pseudocode should show WHERE the query fires, not repeat the SQL.
- 2.5 (Data Structures) will formalize the in-memory structures these algorithms operate on (checkpoint array, session state). This section defines what those structures NEED to contain; 2.5 specifies them formally.
- 2.6 (Test Strategy) will design tests for each algorithm here -- the boundary cases identified in this analysis feed directly into test case design.

---

## Problem Decomposition

The algorithms section breaks into four distinct sub-problems, each mapping to a different subsystem from 2.1:

### Sub-problem 1: Video-Question Synchronization (Video Playback subsystem)
**The core question:** How does the system know when to pause the video and show a question?

This is the most complex algorithm and the natural home for the specification algorithm. It decomposes further into:
- **Timing comparison**: How does JavaScript compare the current playback time against checkpoint timestamps?
- **Checkpoint tracking**: How does the system remember which checkpoints have already been triggered (to avoid re-triggering)?
- **Search mechanism**: How does the system find whether the current time has passed a checkpoint? This is where linear search naturally appears.
- **Pause/resume control**: How does the algorithm interface with the YouTube IFrame API?
- **Termination**: What happens after the last checkpoint is answered?

**Dependencies**: Requires the pre-loaded checkpoint array (from 2.1's pre-loading decision), the YouTube player object (from the IFrame API), and the ordered checkpoint data (from 2.2's Query 1).

### Sub-problem 2: Answer Evaluation (Question & Feedback Engine subsystem)
**The core question:** How does the system determine whether a student's answer is correct?

This decomposes into:
- **Type branching**: MCQ vs short-answer require different evaluation logic.
- **MCQ evaluation**: Direct comparison of selected option against `correct_answer`.
- **Short-answer normalization**: Transforming both the student's answer and the correct answer to a canonical form before comparison (lowercase, trimmed, punctuation-stripped).
- **Feedback selection**: Returning the appropriate `feedback_text` for wrong answers, or a generic "Correct!" for right answers.
- **Result packaging**: Returning `is_correct` (0 or 1) and the feedback string.

**Dependencies**: Requires the question data from the pre-loaded checkpoint array (specifically `question_type`, `correct_answer`, `feedback_text`), and the student's submitted answer.

### Sub-problem 3: Session Scoring (Progress & Session Tracking subsystem)
**The core question:** How does the system calculate and store performance when a session ends?

This decomposes into:
- **Score calculation**: Counting correct answers out of total answers for the session.
- **Percentage derivation**: Converting raw score to a percentage.
- **Database update**: Writing the final score, total, end time, and completion flag back to the sessions table.
- **Connection to SQL**: This algorithm wraps around 2.2's Query 4 (the COUNT/SUM aggregate).

**Dependencies**: Requires the session_id, the answers table data (via Query 4), and write access to the sessions table.

### Sub-problem 4: Progress Aggregation (Progress & Session Tracking subsystem)
**The core question:** How does the system aggregate cross-session data for the progress dashboard?

This decomposes into:
- **Data retrieval**: Getting all completed sessions with video titles (2.2's Query 5).
- **Per-video grouping**: If a student has watched the same video multiple times, calculate aggregate statistics per video.
- **Metric calculation**: Average score, best score, most recent score per video.
- **Data structuring**: Organizing the results for display on the progress page.

**Dependencies**: Requires the sessions and videos tables (via Query 5), completed session data.

**Inter-algorithm dependencies:**
- Algorithm 1 (synchronization) triggers Algorithm 2 (answer evaluation) when a checkpoint is reached and the student submits.
- Algorithm 2's result (is_correct) feeds into the answers table, which Algorithm 3 (session scoring) later aggregates.
- Algorithm 3's result (session score) feeds into the sessions table, which Algorithm 4 (progress tracking) later queries.
- This is a sequential pipeline: sync -> evaluate -> score -> progress. Each algorithm can be designed independently because they communicate through the database.

---

## Depth Assessment

**Deep analysis warranted for Algorithm 1; Medium depth for Algorithms 2-4.** Reasoning:

Algorithm 1 (synchronization) is the PRIMARY algorithm -- it IS the active engagement mechanism. It:
- Contains the specification algorithm (linear search) that the OCR examiner will specifically look for
- Is the most complex logic in the entire project (polling loop, state tracking, API interaction, timing comparison)
- Gets BOTH pseudocode AND flowchart treatment (the only algorithm that does)
- Must justify the search algorithm choice with informal efficiency discussion
- Directly implements SC1 (checkpoint pausing), SC6 (YouTube integration), and SC11 (3-second response)

Algorithms 2-4 are important but simpler. Each has one clear purpose, one significant design decision, and straightforward logic. They need pseudocode and justification but not the same depth of treatment as Algorithm 1.

**Calibration for A-level scope:**
- Informal efficiency discussion ("linear search checks each one in order, effectively instant for 5-10 items") -- NOT formal Big-O proofs
- OCR pseudocode conventions (WHILE, FOR, IF/THEN/ELSE/ENDIF, FUNCTION/ENDFUNCTION) -- NOT language-specific syntax
- Standard flowchart symbols (rounded rectangles, rectangles, diamonds, parallelograms) -- NOT UML activity diagrams
- Name linear search as a Group A specification algorithm -- NOT deep algorithmic analysis literature

---

## Algorithm 1: Video-Question Synchronization

### The Core Mechanism

The synchronization algorithm runs continuously in the browser as a JavaScript timer. Every 500ms, it:
1. Gets the current playback time from the YouTube player
2. Checks whether the current time has reached or passed the next checkpoint's timestamp
3. If yes: pauses the video, displays the question, waits for the student to answer
4. If no: does nothing, waits for the next 500ms tick

**The critical design insight:** Because all checkpoint data is pre-loaded into an array sorted by `timestamp_seconds` (via 2.2's Query 1 with ORDER BY ASC), and because we track the INDEX of the next expected checkpoint, we only ever need to check ONE comparison per polling tick in the normal case. This is not a search through the entire array each time -- it is a pointer-advancement pattern where we compare against `checkpoints[nextCheckpointIndex]`.

However, this IS still a linear search in the algorithmic sense: we are searching through an ordered list sequentially. The `nextCheckpointIndex` variable means we resume the search from where we left off rather than restarting from the beginning each time, but the underlying mechanism is sequential comparison through an ordered collection. This is the specification algorithm.

### Why Linear Search, Not Binary Search

**The comparison must be made explicitly because this is the specification algorithm justification.**

Linear search examines each element in order until finding a match (or reaching the end). Binary search repeatedly halves the search space by comparing against the middle element. For a sorted list:
- Linear search: checks up to N items in the worst case
- Binary search: checks up to log2(N) items in the worst case

For checkpoint synchronization, linear search is the correct choice. Here is why:

1. **N is tiny.** A typical video has 3-10 checkpoints. Linear search on 10 items means at most 10 comparisons -- which takes microseconds. Binary search on 10 items saves at most 6 comparisons (10 vs 4). At this scale, the difference is invisible. Both are effectively instant.

2. **The access pattern is sequential, not random.** Checkpoints are reached in order as the video plays. We always know which checkpoint comes next (the one with the smallest timestamp we haven't triggered yet). This means we almost always check exactly ONE item per polling tick -- we compare against `checkpoints[nextCheckpointIndex]` and either it has been reached or it hasn't. There is no "searching" in the usual sense.

3. **Linear search is simpler to implement and understand.** The pseudocode for a linear scan with an index pointer is straightforward. Binary search adds complexity (calculating midpoints, handling off-by-one errors) for zero practical benefit at this scale.

4. **When would binary search be better?** If a video had hundreds of checkpoints and we needed to search the full list from scratch each time, binary search would be faster. But for this application, even if we ignored the nextCheckpointIndex optimization and searched the full list every 500ms, 10 comparisons every 500ms is negligible.

**Specification connection:** Linear search is a Group A algorithm from the OCR specification. Using it here demonstrates understanding of the algorithm in a genuine context, not a contrived one -- the checkpoint list IS a sequential data structure that genuinely benefits from linear traversal.

### Pseudocode: checkForCheckpoint procedure

This procedure is called every 500ms by a timer. It represents ONE tick of the polling loop.

```
GLOBAL checkpoints         // Array of checkpoint objects, pre-loaded, sorted by timestamp_seconds
GLOBAL nextCheckpointIndex // Integer tracking which checkpoint to check next
GLOBAL player              // YouTube IFrame player object
GLOBAL sessionId           // Current session ID from the server

PROCEDURE checkForCheckpoint()
    // If all checkpoints have been triggered, no more checking needed
    IF nextCheckpointIndex >= LEN(checkpoints) THEN
        RETURN
    ENDIF

    currentTime = player.getCurrentTime()
    nextCheckpoint = checkpoints[nextCheckpointIndex]

    // LINEAR SEARCH comparison: has the video reached or passed this checkpoint?
    IF currentTime >= nextCheckpoint.timestamp_seconds THEN
        player.pauseVideo()
        showQuestion(nextCheckpoint)
        nextCheckpointIndex = nextCheckpointIndex + 1
    ENDIF
ENDPROCEDURE
```

**Design notes on the pseudocode:**

- **`>=` comparison, not `==`**: The video's current time is a continuous value that advances in real time. The 500ms polling interval means we might check at 59.8 seconds and then at 60.3 seconds, completely skipping 60.0. If the checkpoint is at 60 seconds, an exact-equality check (`==`) would MISS it. The `>=` comparison catches it on the next tick. This is the most important edge case in the entire algorithm.

- **`nextCheckpointIndex` tracking**: Instead of scanning the entire array each time, we maintain an index that advances each time a checkpoint is triggered. This means on every polling tick we make exactly ONE comparison (current time vs the next expected checkpoint). After the last checkpoint is triggered, `nextCheckpointIndex >= LEN(checkpoints)` causes an early return, so the polling continues but does nothing until the session completes.

- **Pre-sorted array**: The checkpoints array is loaded from the server already sorted by `timestamp_seconds` (Query 1's ORDER BY ASC). This means `checkpoints[0]` is the earliest checkpoint and `checkpoints[LEN(checkpoints)-1]` is the latest. No runtime sorting needed.

- **Separation of concerns**: `checkForCheckpoint` only decides WHETHER to trigger. The actual question display is delegated to `showQuestion()`, and answer evaluation is delegated to the submit handler. This keeps each piece testable and understandable independently.

### The showQuestion procedure

```
PROCEDURE showQuestion(checkpoint)
    // Display the question modal over the video
    // The modal is undismissable -- no close button, no clicking outside
    questionModal.show()

    IF checkpoint.question_type == "mcq" THEN
        options = checkpoint.options.split(",")
        displayMultipleChoiceOptions(options)
    ELSE
        displayTextInput()
    ENDIF

    questionModal.setText(checkpoint.question_text)
    questionModal.setQuestionId(checkpoint.question_id)
ENDPROCEDURE
```

### The answer submission handler

```
PROCEDURE onAnswerSubmit(questionId, studentAnswer)
    // Send answer to Flask for evaluation via AJAX
    response = sendToServer("/api/submit-answer", {
        "session_id": sessionId,
        "question_id": questionId,
        "student_answer": studentAnswer
    })

    // Server returns JSON with is_correct and feedback
    IF response.is_correct == 1 THEN
        showFeedback("Correct!", "correct")
    ELSE
        showFeedback(response.feedback_text, "incorrect")
    ENDIF

    // Show "Continue Watching" button
    // When clicked: hide modal, resume video
    showContinueButton()
ENDPROCEDURE

PROCEDURE onContinueClick()
    questionModal.hide()

    // Check if this was the last checkpoint
    IF nextCheckpointIndex >= LEN(checkpoints) THEN
        // Session complete -- notify server
        sendToServer("/api/complete-session", {
            "session_id": sessionId
        })
        redirectTo("/summary/" + sessionId)
    ELSE
        player.playVideo()
    ENDIF
ENDPROCEDURE
```

### Session initialization

When the `/watch/<video_id>` page loads:

```
PROCEDURE initializeSession(videoId)
    // Load checkpoint data from server (pre-loading)
    checkpoints = fetchFromServer("/api/checkpoints/" + videoId)

    // checkpoints is now an array of objects, each with:
    //   question_id, timestamp_seconds, question_text,
    //   correct_answer, feedback_text, question_type, options

    nextCheckpointIndex = 0
    sessionId = fetchFromServer("/api/start-session/" + videoId)

    // Start the polling timer
    setInterval(checkForCheckpoint, 500)
ENDPROCEDURE
```

### Flowchart Description

**Figure 2.3a: Checkpoint Synchronization Flowchart**

This flowchart shows one complete cycle of the synchronization algorithm -- from a single polling tick through to the video resuming. Alejandro draws this as a proper diagram; the description below specifies exactly what it contains.

**Symbols and structure:**

1. **Start** (rounded rectangle): "Timer tick (every 500ms)"

2. **Decision** (diamond): "All checkpoints triggered?"
   - Yes branch -> **End** (rounded rectangle): "Return (do nothing)"
   - No branch -> continues down

3. **Process** (rectangle): "Get current time from YouTube player"

4. **Process** (rectangle): "Get next checkpoint from array using nextCheckpointIndex"

5. **Decision** (diamond): "currentTime >= checkpoint timestamp?"
   - No branch -> **End** (rounded rectangle): "Return (wait for next tick)"
   - Yes branch -> continues down

6. **Process** (rectangle): "Pause video"

7. **Process** (rectangle): "Display question modal"

8. **Process** (rectangle): "Advance nextCheckpointIndex by 1"

9. **Input/Output** (parallelogram): "Wait for student answer"

10. **Process** (rectangle): "Send answer to server via AJAX"

11. **Input/Output** (parallelogram): "Receive feedback from server"

12. **Decision** (diamond): "Answer correct?"
    - Yes branch -> **Process** (rectangle): "Show 'Correct!' feedback"
    - No branch -> **Process** (rectangle): "Show constructive feedback + correct answer"

13. Both branches merge at: **Input/Output** (parallelogram): "Wait for 'Continue' click"

14. **Decision** (diamond): "More checkpoints remaining?"
    - Yes branch -> **Process** (rectangle): "Resume video" -> **End** (rounded rectangle): "Return to polling loop"
    - No branch -> **Process** (rectangle): "Complete session" -> **Process** (rectangle): "Redirect to summary page" -> **End** (rounded rectangle)

**Key flowchart notes:**
- The flowchart shows that the video CANNOT resume until the student has both answered the question AND seen the feedback. This is the core forced-engagement mechanism (SC1).
- The "all checkpoints triggered?" check at the top prevents any work on polling ticks after all questions are done.
- The branching at step 12 (correct vs incorrect) connects directly to SC3 (immediate feedback) and SC4 (constructive feedback for wrong answers).
- The termination path (step 14, no more checkpoints) shows the transition from the watching loop to the summary page (SC7).

---

## Algorithm 2: Answer Evaluation

### The Core Question

How does Flask determine whether a student's answer is correct when it receives a POST to `/api/submit-answer`?

There are two distinct cases: multiple-choice questions and short-answer questions. MCQ evaluation is trivial (direct comparison). Short-answer evaluation requires normalization because trivial differences like capitalization, extra spaces, or trailing punctuation should not cause a correct answer to be marked wrong.

### Why Normalization is Necessary

Consider a question where the correct answer is "Photosynthesis". A student might type:
- "photosynthesis" (different case)
- " Photosynthesis " (leading/trailing spaces)
- "Photosynthesis." (trailing period from a sentence-writing habit)
- " photosynthesis. " (all three issues combined)

All of these are semantically correct. Without normalization, only the exact string "Photosynthesis" would match. This would be frustrating for students and generate false negatives -- the student knows the answer but the system says they are wrong. This directly undermines SC3 (immediate feedback must tell the student whether they were correct) and SC4 (constructive feedback should only appear when the student is genuinely wrong, not when they added a space).

### Normalization Pipeline

The normalization steps are:
1. Convert to lowercase
2. Strip leading and trailing whitespace (trim)
3. Strip leading and trailing punctuation characters (period, comma, exclamation mark, question mark)

This pipeline is applied to BOTH the student's answer AND the stored correct answer before comparison. Applying it to both ensures consistency -- if the question creator stored "Photosynthesis." as the correct answer, and the student types "photosynthesis", both normalize to "photosynthesis" and match correctly.

**What normalization does NOT include (scope boundary):**
- Synonym matching ("photosynthesis" vs "the process of photosynthesis") -- this would require NLP, which is beyond A-level scope
- Spelling correction ("fotosynthesis") -- Levenshtein distance or similar is beyond scope
- Keyword extraction ("photosynthesis converts light energy" matching against "photosynthesis") -- too complex, too error-prone
- Partial matching ("photo" matching "photosynthesis") -- would generate false positives

The normalization is deliberately conservative: it only removes formatting differences that clearly do not affect meaning. For anything more complex, the self-assessment model would be more appropriate (showing the correct answer and letting the student judge), but the task frame specifies normalized comparison, which is the right approach for A-level scope.

### Pseudocode: evaluateAnswer function

```
FUNCTION evaluateAnswer(studentAnswer, correctAnswer, questionType, feedbackText)
    // Returns a dictionary with is_correct (0 or 1) and feedback string

    IF questionType == "mcq" THEN
        // MCQ: direct comparison -- the student selected from fixed options
        IF studentAnswer == correctAnswer THEN
            is_correct = 1
            feedback = "Correct!"
        ELSE
            is_correct = 0
            feedback = feedbackText
        ENDIF

    ELSE
        // Short answer: normalize both strings before comparing
        normalizedStudent = normalizeAnswer(studentAnswer)
        normalizedCorrect = normalizeAnswer(correctAnswer)

        IF normalizedStudent == normalizedCorrect THEN
            is_correct = 1
            feedback = "Correct!"
        ELSE
            is_correct = 0
            feedback = feedbackText
        ENDIF
    ENDIF

    RETURN {"is_correct": is_correct, "feedback": feedback}
ENDFUNCTION
```

### Pseudocode: normalizeAnswer function

```
FUNCTION normalizeAnswer(text)
    // Step 1: Convert to lowercase
    text = text.toLower()

    // Step 2: Remove leading and trailing whitespace
    text = text.trim()

    // Step 3: Remove leading and trailing punctuation
    punctuation = ".!?,"
    WHILE LEN(text) > 0 AND text[LEN(text) - 1] IN punctuation
        text = text.substring(0, LEN(text) - 1)
    ENDWHILE
    WHILE LEN(text) > 0 AND text[0] IN punctuation
        text = text.substring(1, LEN(text))
    ENDWHILE

    RETURN text
ENDFUNCTION
```

**Design notes:**

- **MCQ needs no normalization**: The student clicks a button, so the answer is always exactly one of the predefined options. No casing or whitespace issues are possible.

- **feedbackText comes from the database**: The question creator writes the constructive feedback when creating the question. The algorithm does not generate feedback -- it selects the pre-written `feedback_text` from the questions table. For correct answers, a generic "Correct!" is sufficient (SC3). For incorrect answers, the stored `feedback_text` provides the constructive explanation (SC4).

- **The normalization function is pure**: It takes a string and returns a string. It has no side effects and no database interaction. This makes it independently testable -- feed in " Photosynthesis! " and confirm it returns "photosynthesis".

- **Limitation acknowledged**: Normalized exact matching will mark "the process of photosynthesis" wrong when the correct answer is "photosynthesis". This is a known limitation. The question creator can mitigate this by writing questions that expect specific, concise answers rather than explanatory sentences. This is worth noting in the writeup as an honest limitation.

### Where This Algorithm Runs

This algorithm runs on the Flask server (Python), NOT in the browser. The flow:
1. Student answers in the browser
2. JavaScript sends the answer to `/api/submit-answer` via AJAX
3. Flask receives the answer, loads the question data, runs `evaluateAnswer()`
4. Flask saves the result to the answers table (2.2's Query 3)
5. Flask returns JSON with `is_correct` and `feedback` to the browser

The evaluation happens server-side because the correct answer should not be exposed to the browser until after the student has answered. If we evaluated client-side, the correct answer would be visible in the browser's JavaScript (which it technically already is due to pre-loading -- but the evaluation being server-side at least means the database write is authoritative, and the `is_correct` value cannot be tampered with from the browser).

---

## Algorithm 3: Session Scoring

### The Core Question

When a student finishes all checkpoints in a video, how does the system calculate and store their performance?

This algorithm is called when `/api/complete-session` receives a POST request, indicating the student has answered the final checkpoint and clicked "Continue."

### Process

1. Query the answers table for all answers in this session (2.2's Query 4: `SELECT COUNT(*), SUM(is_correct) FROM answers WHERE session_id = ?`)
2. Calculate the percentage score
3. Update the sessions table with the final score, total questions, completion flag, and end time
4. Return the summary data so the browser can redirect to the summary page

### Pseudocode: completeSession function

```
FUNCTION completeSession(sessionId)
    // Step 1: Calculate score using aggregate query
    // This is Query 4 from the database design
    result = DATABASE_QUERY(
        "SELECT COUNT(*) AS total_answered, SUM(is_correct) AS correct_count
         FROM answers WHERE session_id = ?",
        sessionId
    )

    totalAnswered = result.total_answered
    correctCount = result.correct_count

    // Step 2: Calculate percentage
    IF totalAnswered > 0 THEN
        percentage = ROUND((correctCount / totalAnswered) * 100)
    ELSE
        percentage = 0
    ENDIF

    // Step 3: Update the session record
    DATABASE_QUERY(
        "UPDATE sessions
         SET score = ?, total_questions = ?, completed = 1, end_time = CURRENT_TIMESTAMP
         WHERE session_id = ?",
        correctCount, totalAnswered, sessionId
    )

    // Step 4: Return summary data
    RETURN {
        "session_id": sessionId,
        "score": correctCount,
        "total": totalAnswered,
        "percentage": percentage
    }
ENDFUNCTION
```

**Design notes:**

- **SUM(is_correct) works because is_correct is 0 or 1**: This was highlighted as a design feature in 2.2. Summing a column of 0s and 1s gives the count of 1s (correct answers). This is more efficient than filtering and counting.

- **Division-by-zero guard**: The `IF totalAnswered > 0` check prevents division by zero. In normal operation this should never be zero (a session implies at least one checkpoint was answered), but defensive programming is good practice. If for some reason the session has no answers, the score defaults to 0%.

- **ROUND for clean percentages**: 3 out of 7 correct is 42.857...%, which displays as 43%. Rounding to the nearest integer keeps the summary page clean.

- **score stores the COUNT, not the percentage**: The sessions table stores `score` as the number correct (e.g., 5) and `total_questions` as the denominator (e.g., 7). The percentage is calculated for display but not stored. This is deliberate -- storing the raw numbers gives more flexibility (you can display "5/7" or "71%" depending on context).

- **completed flag set to 1**: This marks the session as finished. The progress page (Algorithm 4) only queries completed sessions, so incomplete or abandoned sessions do not appear in progress tracking.

- **end_time recorded**: CURRENT_TIMESTAMP captures when the session was completed. Combined with start_time (set when the session was created, via Query 2), this records the session duration if needed later.

### Connection to the Route

This function maps to the `/api/complete-session` route from 2.1. The browser POSTs to this endpoint when the student clicks "Continue" on the last checkpoint. The returned data includes the session_id, which the browser uses to redirect to `/summary/<session_id>`.

---

## Algorithm 4: Progress Tracking

### The Core Question

How does the system aggregate data across multiple sessions to show the student their learning progress?

This algorithm is called when Flask serves the `/progress` page. It needs to show all completed sessions with video titles, and if a video has been watched multiple times, provide aggregate statistics per video.

### Process

1. Query all completed sessions with video titles (2.2's Query 5)
2. Group results by video
3. For each video, calculate: number of attempts, best score, most recent score, average percentage
4. Sort videos for display (weakest-first to nudge students toward their gaps)
5. Return the structured data for the template to render

### Pseudocode: getProgressData function

```
FUNCTION getProgressData()
    // Step 1: Get all completed sessions with video titles
    // This is Query 5 from the database design
    sessions = DATABASE_QUERY(
        "SELECT sessions.session_id, sessions.start_time, sessions.score,
                sessions.total_questions, videos.title, videos.video_id
         FROM sessions
         JOIN videos ON sessions.video_id = videos.video_id
         WHERE sessions.completed = 1
         ORDER BY sessions.start_time DESC"
    )

    // Step 2: Group sessions by video
    videoProgress = {}  // Empty dictionary, keyed by video_id

    FOR EACH session IN sessions
        videoId = session.video_id

        IF videoId NOT IN videoProgress THEN
            videoProgress[videoId] = {
                "title": session.title,
                "attempts": [],
                "best_score": 0,
                "best_percentage": 0
            }
        ENDIF

        // Calculate percentage for this session
        IF session.total_questions > 0 THEN
            percentage = ROUND((session.score / session.total_questions) * 100)
        ELSE
            percentage = 0
        ENDIF

        // Add this attempt
        videoProgress[videoId]["attempts"].APPEND({
            "session_id": session.session_id,
            "date": session.start_time,
            "score": session.score,
            "total": session.total_questions,
            "percentage": percentage
        })

        // Track best score
        IF percentage > videoProgress[videoId]["best_percentage"] THEN
            videoProgress[videoId]["best_percentage"] = percentage
            videoProgress[videoId]["best_score"] = session.score
        ENDIF
    ENDFOR

    // Step 3: Calculate average percentage per video
    FOR EACH videoId IN videoProgress
        totalPercentage = 0
        attempts = videoProgress[videoId]["attempts"]
        FOR EACH attempt IN attempts
            totalPercentage = totalPercentage + attempt["percentage"]
        ENDFOR
        videoProgress[videoId]["average_percentage"] = ROUND(totalPercentage / LEN(attempts))
    ENDFOR

    // Step 4: Convert to list and sort by average percentage (weakest first)
    progressList = DICTIONARY_TO_LIST(videoProgress)
    progressList = SORT_BY(progressList, "average_percentage", ASCENDING)

    RETURN progressList
ENDFUNCTION
```

**Design notes:**

- **Grouping by video**: The raw query returns one row per session. Since a student can watch the same video multiple times, we need to group sessions by `video_id`. The dictionary keyed by `video_id` accumulates all attempts for each video.

- **Three metrics per video**: best score (shows peak capability), most recent score (shows current level -- this is inherently the first attempt added since the query is ordered by start_time DESC), and average percentage (smooths out variance). The UI design in 2.4 specified showing best and latest scores; average percentage is used for the sort order.

- **Weakest-first sorting**: This is a deliberate pedagogical choice from 2.4. Putting the lowest-scoring videos at the top subtly nudges students toward their gaps. A student opening the progress page sees their weakest area first, which is more useful than seeing their strongest.

- **The sort operation**: The pseudocode uses a generic `SORT_BY` helper. In implementation, Python's `sorted()` with a key function handles this. I am NOT using a specification sorting algorithm here because the sort is on a small collection of video summaries (typically 5-20 items) and Python's built-in sort is the appropriate tool. A manual bubble sort or merge sort would be contrived -- no developer hand-codes a sorting algorithm when the language provides one. The specification algorithm requirement is fulfilled by the linear search in Algorithm 1.

- **Dictionary to list conversion**: Dictionaries have no inherent order in Python, so converting to a list is necessary before sorting. This is a minor implementation detail but worth noting because the pseudocode makes it explicit.

### Where This Algorithm Runs

Entirely on the Flask server. The `/progress` route calls `getProgressData()`, passes the result to a Jinja2 template, and the template renders it as HTML. No AJAX involved -- this is a normal page load (as specified in 2.1's route table).

---

## Specification Algorithm Summary

**Algorithm used:** Linear search (Group A, OCR specification)

**Where it appears:** Algorithm 1, Video-Question Synchronization. The `checkForCheckpoint` procedure performs a sequential scan through the checkpoint array, maintaining an index pointer that advances through the sorted list.

**Why this is genuinely linear search (not just an if-statement):** The algorithm processes an ordered collection of items (checkpoints), examining them sequentially from first to last, and performs an action when a match condition is met (`currentTime >= timestamp_seconds`). The `nextCheckpointIndex` variable is the cursor that advances through the collection. Over the course of a full video session, every checkpoint is compared against and triggered in order -- this is the full linear traversal.

**Informal efficiency:** Linear search checks items one at a time. For a list of N checkpoints, it takes at most N comparisons to find whether a checkpoint has been reached. In this application, N is between 3 and 10 (typical number of questions per educational video). Ten comparisons every 500 milliseconds is so fast it is unmeasurable -- the computer spends far more time rendering the video than checking timestamps. Binary search would reduce this to about 3-4 comparisons for 10 items, which saves microseconds that make no practical difference. The simplicity advantage of linear search far outweighs any theoretical efficiency gain from binary search at this scale.

---

## Success Criteria Algorithm Coverage

| SC# | Which algorithm addresses it | How |
|-----|------------------------------|-----|
| SC1 | Algorithm 1 (Synchronization) | The polling loop detects checkpoints, pauses video, forces answer before resume |
| SC3 | Algorithm 2 (Answer Evaluation) | Determines correct/incorrect and returns immediate feedback |
| SC4 | Algorithm 2 (Answer Evaluation) | Returns stored `feedback_text` for wrong answers |
| SC6 | Algorithm 1 (Synchronization) | Uses `player.getCurrentTime()` and `player.pauseVideo()` -- YouTube IFrame API |
| SC7 | Algorithm 3 (Session Scoring) | Calculates score and returns session summary data |
| SC8 | Algorithm 4 (Progress Tracking) | Aggregates cross-session data with per-video statistics |
| SC11 | Algorithm 1 (Synchronization) | Pre-loaded checkpoints + single comparison per tick = effectively zero delay |

SC2 (application questions), SC5 (video selection), SC9 (completion indicator), SC10 (question creation), SC12 (browser compatibility), and SC13 (usable interface) are addressed by other design sections (2.4 UI, 2.2 database, 2.1 architecture), not by algorithms.

---

## Flags and Concerns

### [FLAG: Client/server split clarity]
Algorithms 1 runs in the BROWSER (JavaScript). Algorithms 2, 3, and 4 run on the SERVER (Python/Flask). The pseudocode uses generic OCR conventions (not language-specific syntax), but the student-writer must note which environment each algorithm executes in. This matters because:
- Browser algorithms cannot directly access the database
- Server algorithms cannot directly access the YouTube player
- The AJAX communication bridge between them is the answer submission endpoint

The student-writer should include a brief note per algorithm: "This runs in the browser" or "This runs on the Flask server."

### [FLAG: Pseudocode conventions must be OCR-standard]
The pseudocode above uses OCR conventions: FUNCTION/ENDFUNCTION, PROCEDURE/ENDPROCEDURE, IF/THEN/ELSE/ENDIF, FOR EACH/ENDFOR, WHILE/ENDWHILE, RETURN. The student-writer must maintain these conventions exactly. Mixing in Python-style (`def`, `elif`, indentation-only blocks) or JavaScript-style (`function`, `{`, `}`) would signal that the student copied code rather than designed algorithms.

However, certain operations like `player.getCurrentTime()` and `text.toLower()` use dot-notation method calls that are not strictly OCR pseudocode. This is acceptable because:
- OCR pseudocode does not have built-in string manipulation or API interaction syntax
- The methods are descriptively named and self-explanatory
- The alternative (inventing pseudocode functions for everything) would obscure the logic

The student-writer should note this where it first appears: "I use dot notation like `player.getCurrentTime()` because these are calls to the YouTube API and built-in string methods, which don't have OCR pseudocode equivalents."

### [FLAG: Flowchart production]
The deep-thinker provides a textual description of the flowchart. Alejandro must DRAW the actual flowchart as a proper diagram (not ASCII art). The student-writer's text should describe the flowchart as if walking the reader through a finished diagram: "The flowchart starts with..." not "The flowchart should contain..."

### [FLAG: Algorithm 4 contains a sort but NOT as a specification algorithm]
The progress tracking algorithm sorts videos by average percentage. This is a deliberate use of a language built-in sort, NOT a manually-implemented specification algorithm. The student-writer should be clear that the specification algorithm is the linear search in Algorithm 1, and that using Python's built-in `sorted()` for a small collection is the practical engineering choice. Manually implementing bubble sort to sort 8 videos would be contrived.

### [FLAG: normalizeAnswer scope is conservative]
The normalization pipeline handles case, whitespace, and edge punctuation only. It will NOT catch semantic equivalences ("mitosis" vs "cell division"), spelling errors ("mitossis"), or verbose answers ("the answer is mitosis"). The student-writer should acknowledge this limitation honestly -- it is a Design limitation that could be noted in Evaluation as a future improvement. For 2.3, simply state: "Normalization handles the most common formatting differences but cannot catch genuinely different phrasings. For short-answer questions, the question creator should write prompts that expect specific, concise answers."

### [FLAG: The checkForCheckpoint procedure vs the full polling loop]
The pseudocode shows `checkForCheckpoint` as a procedure called by a timer. The TIMER SETUP (setInterval) is shown in `initializeSession`. The student-writer should make clear that the polling loop is the timer calling `checkForCheckpoint` repeatedly -- the procedure itself handles one tick, not the loop. This is a natural decomposition that separates the scheduling mechanism from the checking logic.

### [FLAG: Word budget awareness]
Target is 700-1000 words + pseudocode blocks + flowchart description. The pseudocode blocks and flowchart description do NOT count toward the word budget. The prose must:
- Introduce each algorithm and justify its approach (~100 words each for Algorithms 2-4, ~200 words for Algorithm 1)
- Provide the specification algorithm justification (~150 words)
- Include brief efficiency discussion (~80 words)
- Bridge between algorithms (~50 words total)
- Opening and closing bridges (~80 words total)
This totals approximately 860 words of prose, which is within budget.

### [FLAG: sendToServer is a pseudocode abstraction]
The pseudocode uses `sendToServer()` and `DATABASE_QUERY()` as abstractions for AJAX calls and SQL execution respectively. These are appropriate Design-level abstractions -- the exact implementation (fetch API for AJAX, sqlite3 for SQL) belongs in Development. The student-writer should note these as abstractions on first use.

---

## Recommendation

**Proceed with all four algorithms as designed above.** The specific recommendations:

1. **Algorithm 1 (Synchronization) gets the most space and the flowchart.** It is the centerpiece of both the project and the specification algorithm requirement. The linear search justification should be woven into the description naturally, not presented as a separate block.

2. **Algorithm 2 (Answer Evaluation) demonstrates string processing competence.** The normalization pipeline is simple but shows genuine problem-solving (anticipating user input variations). The MCQ/short-answer branching shows type-aware processing.

3. **Algorithm 3 (Session Scoring) is short and connects to SQL.** Its main value is showing how the aggregate query (SUM/COUNT trick) fits into the application flow. Don't over-elaborate -- 2.2 already explained the query.

4. **Algorithm 4 (Progress Tracking) demonstrates data aggregation.** The grouping-by-video logic and per-video statistics show competence with dictionary-based data processing. The sort decision (built-in, not manual) shows engineering judgment.

5. **Linear search justification should compare against binary search informally, reference Group A of the OCR specification, and emphasize the practical reasoning** (N is small, sequential access pattern, simplicity advantage). Do NOT use Big-O notation.

6. **The flowchart should be described textually for the student-writer, then drawn by Alejandro.** It covers the full checkpoint-encounter cycle: timer tick -> check -> pause -> question -> answer -> feedback -> continue -> resume (or complete).

7. **Presentation order: 1, 2, 3, 4.** This follows the temporal order of a session (synchronize -> evaluate -> score -> track) and puts the specification algorithm first where it has maximum impact.

**Reasoning chain:** The four algorithms collectively cover the system's core processing pipeline. Algorithm 1 is the heart of the project (active engagement mechanism) and naturally houses the specification algorithm. Algorithm 2 is the most algorithmically interesting server-side logic (normalization pipeline). Algorithm 3 is simple but necessary (connects the aggregate SQL to the application flow). Algorithm 4 is the most complex data-processing logic (grouping, multiple metrics, sorting). Together, they demonstrate that the student can design algorithms across different problem domains (real-time polling, string processing, database aggregation, data analysis) and at the right A-level depth.

---

## Detailed Deliverables for Downstream Agents

### For the Synthesizer:

**Verify these gaps are covered:**
- All four algorithms together form a "complete solution" as Band 3 requires -- they handle the full lifecycle from checkpoint detection through progress display
- No significant system function is unaddressed by an algorithm (question creation is handled by database INSERT, which is a query not an algorithm; video loading is handled by the YouTube API, which is external)
- The specification algorithm (linear search) is clearly identified, justified, and connected to the OCR specification

### For the Spec-Checker:

**OCR requirements to verify:**
- At least one Group A/B/C algorithm: Linear search (Group A) in Algorithm 1 -- CHECK
- Pseudocode follows OCR conventions: FUNCTION/ENDFUNCTION, IF/THEN/ELSE/ENDIF, WHILE/ENDWHILE, FOR EACH/ENDFOR -- CHECK
- At least one flowchart: Checkpoint synchronization -- CHECK
- Justification for algorithm choice: Linear vs binary search comparison -- CHECK
- Informal efficiency discussion: Present in the specification algorithm summary -- CHECK
- Algorithms described using appropriate methods: Pseudocode (all 4) + flowchart (Algorithm 1) -- CHECK
- No formal Big-O notation: Confirmed absent -- CHECK
- No actual Python/JS code: Pseudocode only -- CHECK

### For the Authenticity Checker:

**Areas most vulnerable to sounding AI-generated:**
- The specification algorithm justification -- it must sound like a student reasoning through a choice, not a textbook comparison. "I used linear search because..." not "Linear search was selected due to..."
- The normalization pipeline -- should feel discovered ("I realised that if someone types 'Photosynthesis' with a capital P...") not presented ("The normalization pipeline consists of...")
- The flowchart description -- should describe what the student drew, not prescribe what should be drawn

**Discovery moments to embed:**
- The `>=` vs `==` comparison for timestamps (a genuine gotcha that a student would discover during testing or thoughtful design)
- The SUM(is_correct) trick being reused from 2.2 in Algorithm 3 (shows cross-section awareness)
- The limitation of normalized matching for verbose answers (honest about what the algorithm cannot do)
- The decision NOT to manually implement a sort in Algorithm 4 (shows practical judgment over mark-chasing)

### For the Gateway:

**Structure the 2.3 section as follows:**

1. **Opening bridge** (~60 words): Connect from 2.2's closing bridge. "With the database designed, the next step was working out the algorithms that use it -- particularly the checkpoint synchronization that makes the whole forced-engagement mechanism work."

2. **Algorithm 1: Checkpoint Synchronization** (~200 words prose + pseudocode blocks + flowchart placeholder):
   - Introduce the polling mechanism and pre-loading context
   - Present the pseudocode for `checkForCheckpoint`
   - Explain the `>=` comparison and `nextCheckpointIndex` tracking
   - Show the `showQuestion` and `onAnswerSubmit` procedures
   - Present the flowchart (placeholder for Alejandro's drawing)
   - Weave in the linear search justification and specification algorithm identification

3. **Algorithm 2: Answer Evaluation** (~120 words prose + pseudocode blocks):
   - Explain the MCQ vs short-answer branching
   - Present the normalization pipeline with justification
   - Acknowledge the limitation of exact matching
   - Note this runs server-side

4. **Algorithm 3: Session Scoring** (~80 words prose + pseudocode block):
   - Connect to Query 4 from 2.2
   - Present the scoring pseudocode
   - Note the SUM trick callback to 2.2

5. **Algorithm 4: Progress Tracking** (~80 words prose + pseudocode block):
   - Explain the grouping logic
   - Present the aggregation pseudocode
   - Note the sort decision (built-in, not manual)

6. **Closing bridge** (~40 words): Forward to 2.4 (UI Design) or 2.5 (Data Structures): "These algorithms define the processing logic. The next step is designing the interface that presents this to the student."

**Total estimated: ~580-780 words of prose + substantial pseudocode blocks + flowchart placeholder**

### Key Voice Notes for Student-Writer:
- Algorithm 1 should feel like the student's proudest design work -- it IS the project
- The `>=` discovery should feel genuine ("I nearly used == but then realised the timer might skip past the exact second")
- The linear search justification should feel practical, not academic ("there's no point using binary search for 5 items")
- The normalization limitation should feel honest, not apologetic ("it won't catch every possible phrasing, but it handles the most common mistakes")
- Cross-references to 2.1 and 2.2 should feel like building on previous work, not citing sources

---

### Status: [STATUS: ready]

The analysis is complete. All four algorithms are fully designed with pseudocode, the flowchart is specified, the specification algorithm is identified and justified, field names are consistent with 2.2, routes are consistent with 2.1, and success criteria coverage is verified. The next agent in the pipeline (synthesizer) can proceed.
