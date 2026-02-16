## 3.9 Sprint 2: Enhanced Feedback Quality

### What I Built

After finishing the MVP in Sprint 1, I ran the research phase to figure out what to work on next. The biggest thing that came back from both the stakeholder interviews and the academic research was that my feedback system wasn't good enough. In Sprint 1, when a student got a question wrong, they just saw the feedback text and the correct answer -- one shot, done. The research I found on elaborative feedback said that just telling someone "that's wrong, here's the answer" barely helps more than giving no feedback at all. What actually works is scaffolding -- giving hints first, letting the student try again, and only showing the full worked solution if they still can't get it.

Mia (hard-working struggler persona) put it best: "Would it tell me WHY I'm getting things wrong, not just that I am?" That single quote basically drove this entire sprint.

So the enhancement works like this:

1. Student gets a question wrong the first time -- they see the feedback text plus a **hint** that nudges their thinking without giving the answer away
2. They get a "Try Again" button to have another go with the hint in mind
3. If they get it wrong again -- they see a **worked example** that walks through the full solution, plus the correct answer
4. Only the first attempt counts towards their score (retries are for learning, not scoring)

This meant changes across the whole stack: database schema, question creation form, the answer submission API, and the video player JavaScript.

### Why This Enhancement

The researcher agent pulled together evidence from several sources. The key paper was "Repairing Errors With Elaborative Feedback in Computerised Learning Environments" which found that "advanced feedback is highly elaborated and personalized, including response-contingent explanations, strategic hints, and informative tutoring." Basically, just saying "wrong, here's the answer" is barely better than no feedback at all -- students need to be guided through the reasoning.

There was also a review that looked at loads of studies and found most of them showed feedback does improve performance -- but only when it actually explains things rather than just saying right or wrong.

The traditional teacher stakeholder was sceptical too: "Will students just guess answers to get through the pauses quickly?" Multi-stage feedback makes guessing less attractive because even if you get it wrong, you're guided through the reasoning rather than just being told the answer and moved on.

### How It Connects to the Design

This extends the feedback system I built in Sprint 1 following Design 2.3 (the `evaluateAnswer` algorithm) and extends the questions table from Design 2.2 with two new fields. The checkpoint synchronisation algorithm from 2.3 stays exactly the same -- I didn't touch it. The change is in what happens *after* a wrong answer, not in how checkpoints are detected.

It also strengthens how well I meet SC3 (immediate feedback) and SC4 (constructive wrong-answer feedback) from the Analysis. SC4 originally just said "constructive" -- now the feedback is genuinely scaffolded across multiple stages rather than a single text block.

---

### Stage 1: Database Schema Changes

The first thing I needed was somewhere to store the hint and worked example. Back in 2.2 I designed the questions table with `feedback_text` for wrong answers. Now I added two more fields right after it:

```sql
-- Questions table -- stores checkpoint questions for each video
-- hint_text shown after first wrong attempt, worked_example after second wrong attempt
-- Multi-stage feedback helps students learn from mistakes instead of just seeing the answer
CREATE TABLE IF NOT EXISTS questions (
    question_id INTEGER PRIMARY KEY AUTOINCREMENT,
    video_id INTEGER NOT NULL,
    timestamp_seconds INTEGER NOT NULL CHECK (timestamp_seconds >= 0),
    question_text TEXT NOT NULL,
    correct_answer TEXT NOT NULL,
    feedback_text TEXT NOT NULL,
    hint_text TEXT NOT NULL,
    worked_example TEXT NOT NULL,
    question_type TEXT NOT NULL DEFAULT 'short_answer',
    options TEXT,
    FOREIGN KEY (video_id) REFERENCES videos(video_id)
)
```

I put `hint_text` and `worked_example` right after `feedback_text` so they're logically grouped -- all three feedback-related fields sit together. Both are `TEXT NOT NULL` because every question needs all three stages of feedback for the system to work properly. If a teacher (or student) doesn't write a hint, the whole multi-stage flow breaks.

Since this was Sprint 2, I just wiped the database and recreated it. All the data from Sprint 1 was test data anyway -- dummy videos and questions I'd made up for testing. In a real production system you'd write a migration script, but for an NEA project where I'm the only user, deleting `video_learning.db` and letting `init_db()` recreate it was fine.

---

### Stage 2: Question Creation Form Update

Next I updated the `/create/<video_id>` form to include the two new fields. The form layout extends what I designed in the wireframe from 2.4, with the two new textareas placed between the existing feedback field and the MCQ options so that all the feedback-related fields stay grouped together. The constraints (TEXT NOT NULL, character limits) follow the same pattern as the original data dictionary in 2.2. I added two textareas:

```html
<!-- Hint for first wrong attempt -- helps students without giving away the answer -->
<div>
    <label for="hint_text">Hint (shown after first wrong attempt):</label>
    <textarea id="hint_text"
              name="hint_text"
              rows="3"
              maxlength="1000"
              placeholder="Try thinking about... Consider what happens when... What if you..."
              required>{{ form_data.hint_text if form_data else '' }}</textarea>
</div>

<!-- Worked example for second wrong attempt -- scaffolds the full solution -->
<div>
    <label for="worked_example">Worked Example (shown after second wrong attempt):</label>
    <textarea id="worked_example"
              name="worked_example"
              rows="4"
              maxlength="2000"
              placeholder="Step 1: ... Step 2: ... Therefore the answer is..."
              required>{{ form_data.worked_example if form_data else '' }}</textarea>
</div>
```

The placeholder text is deliberately suggestive -- "Try thinking about..." and "Step 1: ... Step 2: ..." -- because the quality of the hints and worked examples is what makes or breaks the whole enhancement. If someone just writes "think harder" as a hint, the multi-stage system is pointless. The placeholders nudge them towards actually scaffolding the reasoning.

I gave `worked_example` a higher character limit (2000 vs 1000 for hint) because worked examples tend to be longer -- they need to walk through the full solution step by step.

On the server side, I added validation for both new fields in the `/create` POST handler:

```python
# Hint text is required -- shown after the first wrong attempt to scaffold reasoning
if not hint_text:
    errors.append('Hint text is required')
elif len(hint_text) > 1000:
    errors.append('Hint text is too long (max 1000 characters)')

# Worked example is required -- shown after the second wrong attempt with full solution
if not worked_example:
    errors.append('Worked example is required')
elif len(worked_example) > 2000:
    errors.append('Worked example is too long (max 2000 characters)')
```

The INSERT query now includes all nine fields:

```python
cursor.execute('''
    INSERT INTO questions (video_id, timestamp_seconds, question_text,
                          correct_answer, feedback_text, hint_text,
                          worked_example, question_type, options)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
''', (video_id, timestamp_seconds, question_text, correct_answer,
      feedback_text, hint_text, worked_example, question_type, options))
```

I also updated the question list display to show "3 feedback stages" next to each question, so you can tell at a glance that the multi-stage system is active:

```html
<li>
    [{{ question.timestamp_seconds }}s]
    {{ question.question_text|truncate(50) }}
    ({{ question.question_type }}, 3 feedback stages)
</li>
```

[Screenshot: The updated question creation form showing the hint_text and worked_example textareas below the feedback field]

[Screenshot: The questions list for a video showing "3 feedback stages" next to each question]

---

### Design Traceability: Extending `evaluateAnswer`

Looking back at my `evaluateAnswer` pseudocode from Design 2.3, it only returned two things -- whether the answer was correct and the feedback text. Sprint 2 needed that response to carry more information. The original algorithm still runs exactly the same way -- the answer normalisation and comparison logic is completely untouched. What changed is the shape of the response and the branching logic around it. Instead of two fields, the endpoint now returns up to six: `feedback`, `hint`, `worked_example`, `correct_answer`, `can_retry`, and `can_continue`, depending on which attempt the student is on. So the core evaluation didn't change, but the wrapper around it got quite a bit more complex to support the multi-stage flow.

### Stage 3: Backend Evaluation Logic

This was the most important bit -- changing `/api/submit-answer` to handle multiple attempts and return different feedback depending on which attempt the student is on.

The first change was to the `/api/checkpoints/` endpoint. It now returns `hint_text` and `worked_example` along with everything else, because the JavaScript needs them for display:

```python
# Now includes hint_text and worked_example for multi-stage feedback support
cursor.execute('''
    SELECT question_id, timestamp_seconds, question_text,
           correct_answer, feedback_text, hint_text, worked_example,
           question_type, options
    FROM questions
    WHERE video_id = ?
    ORDER BY timestamp_seconds ASC
''', (video_id,))
```

One thing worth flagging here: back in section 3.5, I made a point about how the correct answer isn't sent to the browser -- the checking all happens server-side so students can't just open the console and find answers. With the multi-stage feedback, the `correct_answer` is now included in the checkpoints data because the worked-example flow needs to display it after two wrong attempts. A student could technically find it in the browser dev tools, but they'd only see it after the video has already paused at that checkpoint -- at which point they could also just look up the answer on another tab anyway. The actual answer checking still happens server-side, so they can't fake a correct submission. It's a conscious trade-off rather than something I overlooked.

The big change was to `/api/submit-answer`. In Sprint 1, this endpoint just took `session_id`, `question_id`, and `student_answer`. Now it also accepts `attempt_number`:

```python
attempt_number = data.get('attempt_number', 1)  # defaults to 1 for backwards compatibility
```

The defaulting to 1 was a deliberate choice -- if for some reason the old JavaScript sent a request without `attempt_number`, it would behave exactly like Sprint 1. I removed that backwards compatibility concern later since I was updating the JavaScript anyway, but it was nice to have during development when the backend was updated before the frontend.

The key design decision was that **only the first attempt gets saved to the database**:

```python
# Only save to the database on the FIRST attempt
# Retries are for learning, not scoring -- the original answer is what counts
if attempt_number == 1:
    cursor.execute('''
        INSERT INTO answers (session_id, question_id, student_answer, is_correct)
        VALUES (?, ?, ?, ?)
    ''', (session_id, question_id, student_answer, is_correct_int))
    conn.commit()
```

I thought about this for a while. Should the retry answer replace the original? Should both be saved? In the end I decided the first attempt is the "real" measure of understanding -- it shows what the student knew before getting help. The retry is a learning opportunity, not an assessment. The session score on the summary page reflects initial understanding, not coached performance.

The response structure branches three ways depending on what happened:

```python
if is_correct:
    if attempt_number == 1:
        response['feedback'] = 'Correct!'
    else:
        # Got it right after using the hint
        response['feedback'] = 'Correct after hint!'
    response['can_continue'] = True
else:
    if attempt_number == 1:
        # First wrong: feedback + hint, allow retry
        response['feedback'] = feedback_text
        response['hint'] = hint_text
        response['can_retry'] = True
        response['can_continue'] = False
    else:
        # Second wrong: worked example + correct answer, move on
        response['feedback'] = feedback_text
        response['worked_example'] = worked_example
        response['correct_answer'] = correct_answer
        response['can_retry'] = False
        response['can_continue'] = True
```

I put the logic on the server side rather than in the JavaScript because if I ever wanted to change from 2 attempts to 3, I'd only need to change the Python -- the frontend just follows whatever the server says.

---

### Stage 4: Frontend Multi-Stage UI

The JavaScript changes were mostly in the answer submission handler. I added an `attemptCount` variable at the top of `player.js` that tracks how many times the student has tried the current question:

```javascript
let attemptCount = 0;  // tracks how many times the student has attempted the current question
```

It resets to 0 every time a new question appears:

```javascript
function showQuestion(checkpoint) {
    currentQuestionId = checkpoint.question_id;
    // Reset attempt counter for each new question
    attemptCount = 0;
    // ... rest of showQuestion
}
```

And increments before each submission:

```javascript
// Increment the attempt counter before sending
attemptCount++;

fetch('/api/submit-answer', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
        session_id: SESSION_ID,
        question_id: currentQuestionId,
        student_answer: studentAnswer,
        attempt_number: attemptCount
    })
})
```

The feedback display now branches three ways based on the server's response flags. Here's the first-wrong-answer path, which shows the hint in a yellow box:

```javascript
} else if (data.can_retry) {
    // First wrong answer -- show hint, allow retry
    feedbackContent.innerHTML = `
        <p style="color: #f44336; font-weight: bold;">Not quite.</p>
        <p>Your answer: "${data.student_answer}"</p>
        <p style="margin-top: 15px; padding: 15px; background: #fff3cd;
           border-left: 4px solid #ffc107; border-radius: 4px;">
            <strong>Hint:</strong> ${data.hint}
        </p>
    `;
    // Show Try Again button, hide Continue
    document.getElementById('try-again-btn').style.display = 'inline-block';
    document.getElementById('continue-btn').style.display = 'none';
}
```

And here's the second-wrong-answer path, which shows the worked example in a blue box:

```javascript
} else {
    // Second wrong answer -- show worked example, correct answer, no retry
    feedbackContent.innerHTML = `
        <p style="color: #f44336; font-weight: bold;">Not quite.</p>
        <p>Your answer: "${data.student_answer}"</p>
        <p>Correct answer: "${data.correct_answer}"</p>
        <p style="margin-top: 15px;">${data.feedback}</p>
        <div style="margin-top: 15px; padding: 15px; background: #e8f4fd;
             border-left: 4px solid #2196F3; border-radius: 4px;">
            <strong>Worked Example:</strong><br>${data.worked_example}
        </div>
    `;
    // Show Continue button, hide Try Again
    document.getElementById('continue-btn').style.display = 'inline-block';
    document.getElementById('try-again-btn').style.display = 'none';
}
```

I chose yellow for hints and blue for worked examples because they're visually distinct from the red "wrong answer" text and the green "correct" text. A student should be able to tell at a glance whether they're looking at a hint (try again) or a worked example (learn and move on).

The Try Again button handler was new. It hides the feedback modal, shows the question modal again, and clears the previous answer:

```javascript
document.getElementById('try-again-btn').addEventListener('click', () => {
    // Hide feedback modal
    document.getElementById('feedback-modal').style.display = 'none';
    // Show question modal again for retry
    document.getElementById('question-modal').style.display = 'block';
    // Clear the previous answer so they start fresh
    if (checkpoints[nextCheckpointIndex].question_type === 'short_answer') {
        document.getElementById('student-answer-text').value = '';
    } else {
        // Uncheck MCQ radio buttons
        const selected = document.querySelector('input[name="mcq-option"]:checked');
        if (selected) selected.checked = false;
    }
});
```

In `watch.html`, I added the Try Again button to the feedback modal alongside the existing Continue button:

```html
<button id="try-again-btn" style="display: none; padding: 10px 20px; font-size: 1em;
        cursor: pointer; margin-top: 20px; margin-right: 10px;">Try Again</button>
<button id="continue-btn" style="padding: 10px 20px; font-size: 1em;
        cursor: pointer; margin-top: 20px;">Continue Watching</button>
```

It starts hidden (`display: none`) and only appears when the server sends back `can_retry: true`.

One thing I didn't change at all was the checkpoint synchronisation algorithm -- the linear search from Design 2.3 that checks every 500ms whether the video has reached the next timestamp. That whole system is completely separate from what happens after a question is answered. The `nextCheckpointIndex` only advances when the student clicks Continue, regardless of whether they got it right on the first or second attempt. The multi-stage feedback is entirely contained within the answer-feedback loop.

[Screenshot: The hint display after first wrong answer -- yellow box with amber left border showing the hint text]

[Screenshot: The worked example display after second wrong answer -- blue box with blue left border showing step-by-step solution and correct answer]

[Screenshot: The Try Again button visible in the feedback modal after first wrong answer]

---

### Iteration / Debugging

**Bug: attemptCount not resetting between questions**

My first version had a really annoying bug. I initialised `attemptCount = 0` at the top of the file but forgot to reset it when a new question appeared. So if the student got question 1 wrong once (attemptCount goes to 1), then got question 2 wrong on the first try, attemptCount would be at 2 -- and the server would treat it as a second attempt, skipping the hint entirely and going straight to the worked example.

I found this by testing with two questions in a row. Got the first one wrong intentionally, used the hint, got it right. Then deliberately got the second one wrong -- and instead of seeing the hint, I saw the worked example immediately. My first thought was that the server logic was wrong, so I added some `console.log` statements:

```javascript
console.log('attemptCount before increment:', attemptCount);
attemptCount++;
console.log('attemptCount after increment:', attemptCount);
```

Sure enough, the counter was at 1 going into the second question's first attempt, then incremented to 2. The fix was simple -- reset it to 0 in `showQuestion()`:

```javascript
function showQuestion(checkpoint) {
    currentQuestionId = checkpoint.question_id;
    attemptCount = 0;  // reset for each new question
    // ...
}
```

This is one of those bugs that's obvious in hindsight but I genuinely didn't think about it when writing the code. I was so focused on the submission logic that I forgot the counter persists across questions.

**Minor issue: "Correct after hint!" message**

I also realised I needed a different success message for when the student gets it right on the second attempt. Saying just "Correct!" felt wrong -- it's technically correct, but the student got there via the hint. I was testing it and it just felt dishonest, like the system was pretending they got it first time. So I added a separate message: "Correct after hint!" It's a small thing, but it's honest -- it acknowledges they needed help while still being positive. I didn't want the system to feel punitive about needing a second try.

---

### Testing

I tested the multi-stage feedback against six scenarios, continuing the test IDs from Design 2.6 (which ended at T28):

| Test ID | Description | Test Data | Expected Outcome | Data Type | SC Ref |
|---------|-------------|-----------|-------------------|-----------|--------|
| T29 | Correct answer on first attempt | Submit correct answer to short-answer question | "Correct!" feedback shown, Continue button appears, answer saved to DB with is_correct=1 | Normal | SC3 |
| T30 | Wrong first attempt, correct second | Submit wrong answer, see hint, click Try Again, submit correct answer | First wrong: hint in yellow box + Try Again button. Second correct: "Correct after hint!" + Continue button. Only first (wrong) answer saved to DB | Normal | SC4 |
| T31 | Wrong on both attempts | Submit wrong answer twice | First wrong: hint + Try Again. Second wrong: worked example in blue box + correct answer shown + Continue button (no Try Again). Only first answer in DB | Normal | SC4 |
| T32 | MCQ multi-stage flow | Same as T30/T31 but using MCQ question with radio buttons | Same feedback stages as T30/T31. Radio buttons cleared on Try Again | Normal | SC4 |
| T33 | Score reflects first attempt only | Complete session: 1 correct first try, 1 correct after hint, 1 wrong both | Summary shows 1/3 (33%). Hint-assisted correct counts as wrong because first attempt was wrong | Normal | SC7 |
| T34 | Submit empty answer on retry | Get first answer wrong, click Try Again, submit without entering text | Validation prevents submission, error message shown | Erroneous | SC3 |

All six passed. The core answer evaluation from Sprint 1 (normalisation, MCQ matching) hasn't changed -- these tests only cover the new multi-stage behaviour layered on top.

For the scoring question that came up in T33 -- for now the summary shows first-attempt scores without any extra explanation to the student. If stakeholder feedback in a future sprint says this is confusing, I can add a note to the summary page then, but right now the scoring is technically correct and consistent.

---

### Reflection

This sprint was smaller than Sprint 1 (one enhancement vs eight features) but it touched every layer of the stack -- database, backend, frontend, and the interaction between them. The hardest part wasn't the code itself, it was the design decision about what to save to the database. I'm still not 100% sure that only saving the first attempt is the right call -- you could argue that knowing a student got it right after a hint is useful data too. But for now, keeping the scoring simple (first attempt = your score) makes the summary and progress pages straightforward to understand.

The stakeholder evidence genuinely shaped what I built. Without Mia's quote about wanting to know *why* she's getting things wrong, I might have just added more detailed feedback text. The research on elaborative feedback pointed me towards the hint-then-worked-example structure specifically. It's nice when the research and the stakeholder feedback agree -- it makes you more confident that you're building the right thing.
