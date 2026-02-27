## Sprint 2: Enhanced Feedback Quality

After Sprint 1, I ran a research phase to figure out what to improve. The biggest gap was the feedback system. Mia put it best: "Would it tell me WHY I'm getting things wrong, not just that I am?" The research backed this up -- elaborative feedback (hints, then worked examples) significantly outperforms just telling someone they're wrong. Sprint 2 was a single focused enhancement: multi-stage feedback.

---

## 3.9 Enhanced Feedback

The Sprint 1 feedback was basically: you got it right, or you got it wrong plus a text explanation. One shot, done. The researcher I pulled together from several sources pointed to a key paper -- "Repairing Errors With Elaborative Feedback in Computerised Learning Environments" -- which found that "advanced feedback is highly elaborated and personalized, including response-contingent explanations, strategic hints, and informative tutoring." Just saying "wrong, here's the answer" is barely better than no feedback at all.

The traditional teacher stakeholder was sceptical too: "Will students just guess answers to get through the pauses quickly?" Multi-stage feedback makes guessing less attractive because even if you get it wrong, you're guided through the reasoning rather than just being told the answer and moved on.

So the enhancement works like this: student gets a question wrong the first time, they see the feedback text plus a hint that nudges their thinking. They get a Try Again button. If they get it wrong a second time, they see a worked example that walks through the full solution, plus the correct answer. Only the first attempt counts towards their score -- retries are for learning, not scoring.

This meant changes across the whole stack: database schema, question creation form, the answer submission API, and the video player JavaScript.

### Schema Changes

The first thing I needed was somewhere to store the hint and worked example. Back in 2.2 I designed the questions table with `feedback_text` for wrong answers. Now I added two more fields right after it:

```sql
-- Questions table -- stores checkpoint questions for each video
-- hint_text shown after first wrong attempt, worked_example after second wrong attempt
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

I put `hint_text` and `worked_example` right after `feedback_text` so they're logically grouped -- all three feedback-related fields sit together. Both are `TEXT NOT NULL` because every question needs all three stages of feedback for the system to work properly. If a teacher doesn't write a hint, the whole multi-stage flow breaks.

Since this was Sprint 2, I just wiped the database and recreated it. All the data from Sprint 1 was test data anyway -- dummy videos and questions I'd made up. In a real production system you'd write a migration script, but for an NEA project where I'm the only user, deleting `video_learning.db` and letting `init_db()` recreate it was fine.

### Form Updates

The two new textareas sit between the feedback field and the MCQ options, with placeholder text suggesting how to write good hints ("Try thinking about...") and worked examples ("Step 1: ... Step 2: ..."). The placeholders are deliberate -- the quality of the hints is what makes the whole enhancement work. I gave `worked_example` a higher character limit (2000 vs 1000 for hint) because worked examples tend to be longer.

The validation for `hint_text` and `worked_example` follows the same pattern as the other fields -- required, with character limits. The INSERT query now includes all nine fields:

```python
cursor.execute('''
    INSERT INTO questions (video_id, timestamp_seconds, question_text,
                          correct_answer, feedback_text, hint_text,
                          worked_example, question_type, options)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
''', (video_id, timestamp_seconds, question_text, correct_answer,
      feedback_text, hint_text, worked_example, question_type, options))
```

[Screenshot: The updated question creation form showing the hint_text and worked_example textareas below the feedback field]

[Screenshot: The questions list for a video showing "3 feedback stages" next to each question]

### Design Traceability: Extending evaluateAnswer

Looking back at my `evaluateAnswer` pseudocode from Design 2.3, it only returned two things -- whether the answer was correct and the feedback text. Sprint 2 needed that response to carry more information. The original algorithm still runs exactly the same way -- the answer normalisation and comparison logic is completely untouched. What changed is the shape of the response and the branching logic around it. Instead of two fields, the endpoint now returns up to six: `feedback`, `hint`, `worked_example`, `correct_answer`, `can_retry`, and `can_continue`, depending on which attempt the student is on. So the core evaluation didn't change, but the wrapper around it got quite a bit more complex to support the multi-stage flow.

### Backend Evaluation Logic

This was the most important bit -- changing `/api/submit-answer` to handle multiple attempts and return different feedback depending on which attempt the student is on.

The first change was to the `/api/checkpoints/` endpoint. It now returns `hint_text` and `worked_example` along with everything else, because the JavaScript needs them for display. One thing worth flagging here: back in section 3.5, I made a point about how the correct answer isn't sent to the browser -- the checking all happens server-side so students can't just open the console and find answers. With the multi-stage feedback, the `correct_answer` is now included in the checkpoints data because the worked-example flow needs to display it after two wrong attempts. A student could technically find it in the browser dev tools, but they'd only see it after the video has already paused at that checkpoint -- at which point they could also just look up the answer on another tab anyway. The actual answer checking still happens server-side, so they can't fake a correct submission. It's a conscious trade-off rather than something I overlooked.

The big change was to `/api/submit-answer`. In Sprint 1, this endpoint just took `session_id`, `question_id`, and `student_answer`. Now it also accepts `attempt_number`:

```python
attempt_number = data.get('attempt_number', 1)  # defaults to 1 for backwards compatibility
```

The defaulting to 1 was a deliberate choice -- if for some reason the old JavaScript sent a request without `attempt_number`, it would behave exactly like Sprint 1. I removed that backwards compatibility concern later since I was updating the JavaScript anyway, but it was nice to have during development when the backend was updated before the frontend.

The key design decision was that only the first attempt gets saved to the database:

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

To see how this actually plays out, say a student gets asked "What type of market structure has one dominant seller?" and types "oligopoly" (wrong -- the answer is "monopoly").

**Attempt 1 (wrong):** The server checks the answer, finds it's wrong, and sends back `{feedback: "Think about the number of sellers...", hint: "Mono means one...", can_retry: true}`. The JavaScript shows the hint in a yellow box and a Try Again button.

**Attempt 2 (wrong again):** The student types "duopoly" (still wrong). The server now sends `{feedback: "Think about the number of sellers...", worked_example: "A monopoly is a market with a single dominant seller. 'Mono' = one, 'poly' = seller...", correct_answer: "monopoly", can_continue: true}`. The JavaScript shows the worked example in a blue box, the correct answer, and a Continue button (no more retries).

**If they'd got it right on attempt 2:** The server would send `{feedback: "Correct after hint!", can_continue: true}` -- acknowledging they needed help while still being positive.

The branching logic is just if/elif/else on the server -- three paths based on whether the answer is correct and which attempt it is.

### Frontend Changes

The JavaScript changes were mostly in the answer submission handler. I added an `attemptCount` variable at the top of `player.js` that tracks how many times the student has tried the current question. It resets to 0 every time a new question appears in `showQuestion()` and increments before each submission.

The feedback display branches three ways based on the server's response flags -- the first-wrong-answer path shows the hint in a yellow box, the second-wrong-answer path shows the worked example in a blue box. Visually, hints appear in yellow and worked examples in blue -- distinct from the red wrong-answer text and green correct text, so the student can tell at a glance what they're looking at.

The Try Again button hides the feedback, shows the question again, and clears the previous answer -- text input gets emptied, MCQ radio buttons get unchecked. Simple DOM manipulation.

One thing I noticed while testing the hint display was that the hints and worked examples are inserted using `innerHTML` -- which means if a question creator typed HTML tags into a hint field, they'd be rendered as actual HTML. That's technically an XSS vulnerability. Since only teachers create questions (not students), and this is a local tool, the risk is low. But in a production system I'd want to sanitise the content before rendering it -- either escaping HTML entities on the server or using `textContent` instead of `innerHTML` for plain text fields. It's something I'd fix in a future iteration.

One thing I didn't change at all was the checkpoint synchronisation algorithm -- the linear search from Design 2.3 that checks every 500ms whether the video has reached the next timestamp. That whole system is completely separate from what happens after a question is answered. The `nextCheckpointIndex` only advances when the student clicks Continue, regardless of whether they got it right on the first or second attempt.

[Screenshot: The hint display after first wrong answer - yellow box with amber left border showing the hint text]

[Screenshot: The worked example display after second wrong answer - blue box with blue left border showing step-by-step solution and correct answer]

[Screenshot: The Try Again button visible in the feedback modal after first wrong answer]

### Debugging: attemptCount Not Resetting

My first version had a really annoying bug. I initialised `attemptCount = 0` at the top of the file but forgot to reset it when a new question appeared. So if the student got question 1 wrong once (attemptCount goes to 1), then got question 2 wrong on the first try, attemptCount would be at 2 -- and the server would treat it as a second attempt, skipping the hint entirely and going straight to the worked example.

To spell out what was happening: Question 1 starts with `attemptCount = 0`. Student submits wrong answer, `attemptCount` goes to 1, server returns hint. Student clicks Try Again, submits again, `attemptCount` goes to 2. Now Question 2 appears, but `attemptCount` is still 2 from the previous question. First submission bumps it to 3, and the server sees `attempt_number: 3` -- well past the hint stage.

I found this by testing with two questions in a row. Got the first one wrong intentionally, used the hint, got it right. Then deliberately got the second one wrong -- and instead of seeing the hint, I saw the worked example immediately. My first thought was that the server logic was wrong, so I added some `console.log` statements:

```javascript
console.log('attemptCount before increment:', attemptCount);
attemptCount++;
console.log('attemptCount after increment:', attemptCount);
```

Sure enough, the counter was at 1 going into the second question's first attempt, then incremented to 2. The fix was one line: `attemptCount = 0` in `showQuestion()`.

This is one of those bugs that's obvious in hindsight but I genuinely didn't think about it when writing the code. I was so focused on the submission logic that I forgot the counter persists across questions.

**Minor issue: "Correct after hint!" message**

I also realised I needed a different success message for when the student gets it right on the second attempt. Saying just "Correct!" felt wrong -- it's technically correct, but the student got there via the hint. I was testing it and it just felt dishonest, like the system was pretending they got it first time. So I added a separate message: "Correct after hint!" It's a small thing, but it's honest -- it acknowledges they needed help while still being positive.

### Testing

I tested the multi-stage feedback against six scenarios, continuing the test IDs from Design 2.6 (which ended at T28):

| Test ID | Description | Test Data | Expected Outcome | Actual Outcome | Data Type | SC Ref | Result |
|---------|-------------|-----------|-------------------|----------------|-----------|--------|--------|
| T29 | Correct answer on first attempt | Short-answer question "What is GDP?", typed "Gross Domestic Product" | "Correct!" feedback, Continue button, answer saved with is_correct=1 | Exactly as expected -- green feedback text, Continue appeared, checked DB and row was there | Normal | SC3 | Pass |
| T30 | Wrong first attempt, correct second | Typed "Net Domestic Product" (wrong), saw hint, clicked Try Again, typed "Gross Domestic Product" | First wrong: hint in yellow + Try Again. Second correct: "Correct after hint!" + Continue. Only first (wrong) answer in DB | Hint appeared in yellow box, Try Again worked, "Correct after hint!" on second go. Confirmed only one row in answers table | Normal | SC4 | Pass |
| T31 | Wrong on both attempts | Typed wrong answer twice for same question | First wrong: hint + Try Again. Second wrong: worked example in blue + correct answer + Continue (no Try Again) | Worked example displayed correctly in blue box. Continue button appeared, no Try Again option. One DB row (first attempt only) | Normal | SC4 | Pass |
| T32 | MCQ multi-stage flow | MCQ question with 4 options, selected wrong option twice | Same feedback stages as T30/T31. Radio buttons cleared on Try Again | Radio buttons cleared properly on retry. Feedback stages identical to short-answer flow | Normal | SC4 | Pass |
| T33 | Score reflects first attempt only | Completed session: 1 correct first try, 1 correct after hint, 1 wrong both | Summary shows 1/3 (33%). Hint-assisted correct counts as wrong because first attempt was wrong | Summary showed 33% as expected. The hint-assisted question showed as incorrect in the breakdown, which is technically correct | Normal | SC7 | Pass |
| T34 | Submit empty answer on retry | Got first answer wrong, clicked Try Again, clicked Submit without entering text | Validation prevents submission, error message shown | Alert popped up saying "Please enter an answer" -- the existing validation from Sprint 1 caught it | Erroneous | SC3 | Pass |

All six passed. The core answer evaluation from Sprint 1 (normalisation, MCQ matching) hasn't changed -- these tests only cover the new multi-stage behaviour layered on top.

I showed the completed feedback system to Mia after finishing this sprint. Her reaction was positive -- she said the hint stage felt "like having a teacher lean over and nudge you in the right direction" rather than just being told the answer. She did ask whether the hints could be more dynamic (adapting to what the student typed), which is a good idea but way beyond what I can do with simple string matching. Something for the evaluation section.

### Reflection

This sprint was smaller than Sprint 1 (one enhancement vs eight features) but it touched every layer of the stack -- database, backend, frontend, and the interaction between them. The hardest part wasn't the code itself, it was the design decision about what to save to the database. I'm still not 100% sure that only saving the first attempt is the right call -- you could argue that knowing a student got it right after a hint is useful data too. But for now, keeping the scoring simple (first attempt = your score) makes the summary and progress pages straightforward to understand.

The stakeholder evidence genuinely shaped what I built. Without Mia's quote about wanting to know *why* she's getting things wrong, I might have just added more detailed feedback text. The research on elaborative feedback pointed me towards the hint-then-worked-example structure specifically. It's nice when the research and the stakeholder feedback agree -- it makes you more confident that you're building the right thing.
