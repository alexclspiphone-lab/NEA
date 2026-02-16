## 3.6 Session Completion and Summary

### What I Built

This stage adds two things: the `/api/complete-session` endpoint that calculates the final score when the student finishes all checkpoints, and the `/summary/<session_id>` page that shows a per-question breakdown of how they did.

### How It Connects to the Design

The score calculation uses the SUM trick I planned in 2.2 -- since `is_correct` is stored as 0 or 1, summing it gives the count of correct answers. This builds on the `completeSession` pseudocode from 2.3. The summary page layout follows the wireframe from 2.4, showing the score at the top and a question-by-question breakdown below.

### Key Implementation

The score calculation endpoint is called by JavaScript when the student clicks Continue after the last checkpoint. It counts correct answers, updates the session record, and sends back the score data:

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

The `or 0` after `result['correct_count']` handles the edge case where every answer is wrong -- `SUM` returns NULL if all values are 0, which tripped me up during testing.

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

The `ORDER BY q.timestamp_seconds ASC` means questions appear in the same order as the video, so the student can mentally walk through the session again. In the template, each answer card gets a CSS class based on `is_correct` -- green border for correct, red border for wrong answers with the feedback text displayed:

```html
{% for answer in answers %}
<div class="answer-card {% if answer.is_correct %}correct{% else %}incorrect{% endif %}">
    <p><strong>Your answer:</strong> "{{ answer.student_answer }}"</p>
    {% if not answer.is_correct %}
        <p><strong>Correct answer:</strong> "{{ answer.correct_answer }}"</p>
        <p class="feedback-text">{{ answer.feedback_text }}</p>
    {% endif %}
</div>
{% endfor %}
```

I also added a check that prevents viewing the summary for incomplete sessions -- if someone manually types a summary URL for a session that's still in progress, they get a 400 error instead of seeing null scores.

[Screenshot: The summary page showing "2 / 3 correct (67%)" with the per-question breakdown -- first and third questions green, second question red with feedback shown]

### Iteration / Debugging

The `SUM` returning NULL thing caught me off guard. When I tested with a session where all three answers were wrong, the percentage calculation crashed with a `TypeError` because I was trying to divide `None` by `total_answered`. The `or 0` fix was simple but I wouldn't have thought of it without hitting the actual error. I think `SUM` returns NULL for an empty set or all-zeros because that's how SQL aggregate functions work, but it's not obvious.

I also initially forgot to check `session['completed']` before rendering the summary. During development I'd sometimes manually navigate to `/summary/1` while the session was still in progress, and the page would crash because `session['score']` was NULL. Adding the completion check was a small thing but it made the app more predictable.

### Testing

- **T14**: Completed a session with mixed results (2 correct, 1 wrong) -- summary showed "2 / 3 correct (67%)" with the right colour coding and feedback on the wrong answer. Pass.
- **T18**: After answering the last question and clicking Continue, the session was marked complete in the database (`completed = 1`) and I was redirected to the summary page. Pass.

The core loop was now fully working -- add a video, create questions, watch and answer at checkpoints, see your results. The last feature pieces were progress tracking across sessions.
