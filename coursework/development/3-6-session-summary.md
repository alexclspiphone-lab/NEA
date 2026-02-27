## 3.6 Session Completion and Summary

When the student finishes all checkpoints and clicks Continue on the last one, two things happen: the `/api/complete-session` endpoint calculates the final score, and the `/summary/<session_id>` page shows a per-question breakdown of how they did. The score calculation uses the SUM trick I planned in 2.2, and the summary layout follows the wireframe from 2.4 -- score at the top, question-by-question breakdown below.

The score calculation endpoint is called by JavaScript after the last checkpoint. It counts correct answers, updates the session record, and sends back the score data:

```python
# SUM(is_correct) is a trick -- since is_correct is 0 or 1,
# summing gives you the count of correct answers
cursor.execute('''
    SELECT COUNT(*) AS total_answered, SUM(is_correct) AS correct_count
    FROM answers WHERE session_id = ?
''', (session_id,))

result = cursor.fetchone()
correct_count = result['correct_count'] or 0  # handle NULL if no correct answers

# Mark the session as complete
cursor.execute('''
    UPDATE sessions SET score = ?, completed = 1, end_time = CURRENT_TIMESTAMP
    WHERE session_id = ?
''', (correct_count, session_id))
```

Say a student finishes a session with 3 questions: they got the first and third right but the second wrong. The answers table has `is_correct` values of `[1, 0, 1]`. `COUNT(*)` gives 3 (total questions), `SUM(is_correct)` gives 2 (correct count). The percentage is `round((2/3) * 100)` = 67%. The trick is that since `is_correct` is stored as 0 or 1, SUM just adds them up -- all the 1s count themselves. SQLite scans through all answers for this session to calculate the sum and count -- for 5-10 questions, that's basically instant.

The `if total_answered > 0` check before dividing prevents a crash if somehow a session has no answers -- it shouldn't happen in normal use, but it's better to handle it than to have the summary page blow up with a division-by-zero error.

For the summary page, I used a JOIN query to pull questions and answers together so I can show the full breakdown:

```python
cursor.execute('''
    SELECT q.question_text, q.correct_answer, q.feedback_text, q.timestamp_seconds,
           a.student_answer, a.is_correct
    FROM answers a
    JOIN questions q ON a.question_id = q.question_id
    WHERE a.session_id = ?
    ORDER BY q.timestamp_seconds ASC
''', (session_id,))
```

The `ORDER BY q.timestamp_seconds ASC` means questions appear in the same order as the video, so the student can mentally walk through the session again. In the template, each answer card gets a green or red border based on `is_correct`, with the feedback text shown for wrong answers. Standard template logic, nothing computationally interesting.

I also added a check that prevents viewing the summary for incomplete sessions -- if someone manually types a summary URL for a session that's still in progress, they get a 400 error instead of seeing null scores.

[Screenshot: The summary page showing "2 / 3 correct (67%)" with the per-question breakdown -- first and third questions green, second question red with feedback shown]

### Iteration

The `SUM` returning NULL thing caught me off guard. When I tested with a session where all three answers were wrong, the percentage calculation crashed with a `TypeError` because I was trying to divide `None` by `total_answered`. The `or 0` fix was simple but I wouldn't have thought of it without hitting the actual error. I think `SUM` returns NULL for an empty set or all-zeros because that's how SQL aggregate functions work, but it's not obvious.

I also initially forgot to check `session['completed']` before rendering the summary. During development I'd sometimes manually navigate to `/summary/1` while the session was still in progress, and the page would crash because `session['score']` was NULL. Adding the completion check was a small thing but it made the app more predictable.

### Testing

- **T14**: Completed a session answering 3 questions -- got the first and third right, second wrong. The summary showed "2 / 3 correct (67%)". First question had a green border, second had a red border with the feedback text and correct answer displayed, third had green. Questions appeared in timestamp order (45s, 120s, 195s). Checked the database: `sessions.completed = 1`, `sessions.score = 2`. Pass.
- **T18**: After answering the last question and clicking Continue, the browser made a POST to `/api/complete-session` (I could see it in the Network tab). The response came back with `{score: 2, total: 3, percentage: 67, session_id: 1}`, and I got redirected to the summary page. Pass.
- **All-wrong edge case**: Completed a session getting every answer wrong. Without the `or 0` fix, this would have crashed. With it, the summary showed "0 / 3 correct (0%)" and all three questions had red borders. Pass.
- **Incomplete session guard**: Manually navigated to `/summary/1` for a session I hadn't finished yet. Got a 400 error message "This session is not complete yet" instead of a crash. Pass.

The core loop was now fully working -- add a video, create questions, watch and answer at checkpoints, see your results. The last feature pieces were progress tracking across sessions.
