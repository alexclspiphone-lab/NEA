## 3.6 Session Completion and Summary

With answer submission working from the previous stage — every answer saved to the database the moment it's submitted — I needed to handle what happens when the student finishes the last question. Back in the user journey flowchart from 2.1, the session ends when there are no more checkpoints left: the system calculates a score, marks the session as complete, and redirects to a summary page. That's two separate pieces: a JavaScript-to-Flask API call to finalise the session, and a whole new page route to display the results.

### Detecting When the Session Is Over

The first thing I had to figure out was: how does the browser know the session is done? The answer was already sitting in the checkpoint polling logic from Stage 4. Every time the student clicks "Continue Watching" after seeing feedback, the continue button handler checks whether there are more checkpoints left. If there aren't, instead of resuming the video, it calls `completeSession()`.

```javascript
// ---- Continue Button ----

document.getElementById('continue-btn').addEventListener('click', function() {
    var overlay = document.getElementById('question-overlay');
    overlay.style.display = 'none';

    // Check if there are more checkpoints
    if (nextCheckpointIndex >= checkpoints.length) {
        // Session complete -- tell Flask and redirect to summary
        completeSession();
    } else {
        // Resume the video
        player.playVideo();
    }
});
```

This felt clean because it reuses the same `nextCheckpointIndex` variable that the checkpoint algorithm already tracks. Once that index equals or exceeds the number of checkpoints, every question has been answered and it's time to wrap up.

### The `/api/complete-session` Route

When `completeSession()` fires, it sends the session ID to Flask. Flask then needs to count up how many answers were correct using the `SUM(is_correct)` trick I designed back in 2.2. Since `is_correct` is stored as 0 or 1, summing the column gives you the count of correct answers — all the 1s add up and the 0s contribute nothing.

```python
@app.route('/api/complete-session', methods=['POST'])
def complete_session():
    data = request.get_json()
    session_id = data.get('session_id')

    db = get_db()

    # Calculate the final score using the SUM trick from Design 2.2
    # SUM(is_correct) works because is_correct is 0 or 1 --
    # adding up a column of 0s and 1s gives the count of 1s
    result = db.execute(
        '''SELECT COUNT(*) AS total_answered,
                  SUM(is_correct) AS correct_count
           FROM answers WHERE session_id = ?''',
        (session_id,)
    ).fetchone()

    total_answered = result['total_answered']
    correct_count = result['correct_count'] if result['correct_count'] else 0

    percentage = round((correct_count / total_answered) * 100) if total_answered > 0 else 0

    # Update the session record
    db.execute(
        '''UPDATE sessions SET score = ?, completed = 1,
           end_time = CURRENT_TIMESTAMP WHERE session_id = ?''',
        (correct_count, session_id)
    )
    db.commit()

    db.close()
    return jsonify({
        'score': correct_count,
        'total': total_answered,
        'percentage': percentage,
        'session_id': session_id
    })
```

This is a parameterised query with `?` placeholders, same pattern Mr. Chen drilled into us for every database interaction. The `COUNT(*)` gives me the total number of answers and `SUM(is_correct)` gives the correct count — both in a single query, so I don't have to hit the database twice. The session row then gets updated with the raw score, `completed` set to 1, and `end_time` stamped with `CURRENT_TIMESTAMP`. I store the raw count (like 5) rather than the percentage so I can display it as either "5/7" or "71%" depending on what the page needs.

The JavaScript side is short — it sends the session ID and then redirects to the summary page:

```javascript
function completeSession() {
    fetch(API_COMPLETE_URL, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
            session_id: SESSION_ID
        })
    })
    .then(function(response) { return response.json(); })
    .then(function(data) {
        // Redirect to the summary page
        window.location.href = SUMMARY_URL;
    });
}
```

The `SUMMARY_URL` variable is set in the watch.html template by Flask before the page loads — `var SUMMARY_URL = "{{ url_for('summary', session_id=session_id) }}"`. I'll come back to why that matters in the debugging section.

### The Summary Page Route

Once the browser redirects, the `/summary/<session_id>` route loads. This is where the JOIN query from 2.2 comes in — I need each answer paired with its question details so I can show what was asked, what the student typed, whether it was right, and the feedback if it was wrong.

```python
@app.route('/summary/<int:session_id>')
def summary(session_id):
    db = get_db()

    session = db.execute(
        '''SELECT s.*, v.title, v.youtube_id
           FROM sessions s
           JOIN videos v ON s.video_id = v.video_id
           WHERE s.session_id = ?''',
        (session_id,)
    ).fetchone()

    if not session:
        db.close()
        return redirect(url_for('home'))

    # Get all answers with question details -- ordered by timestamp
    answers = db.execute(
        '''SELECT q.question_text, q.correct_answer, q.feedback_text,
                  q.timestamp_seconds, a.student_answer, a.is_correct
           FROM answers a
           JOIN questions q ON a.question_id = q.question_id
           WHERE a.session_id = ?
           ORDER BY q.timestamp_seconds ASC''',
        (session_id,)
    ).fetchall()

    # Calculate percentage
    total = session['total_questions']
    score = session['score'] if session['score'] is not None else 0
    percentage = round((score / total) * 100) if total > 0 else 0

    db.close()
    return render_template('summary.html', session=session, answers=answers,
                           percentage=percentage)
```

The first query JOINs sessions to videos so I can get the video title for the page heading. The second query is the interesting one — it JOINs answers to questions so each answer row comes back with the question text, correct answer, feedback, and timestamp alongside what the student actually typed. The `ORDER BY q.timestamp_seconds ASC` makes sure the breakdown follows the same order as the video itself. I'll explain in the debugging section why I added that ordering explicitly rather than relying on the default.

The division-by-zero guard (`if total > 0 else 0`) is there because I was paranoid about edge cases. In practice `total_questions` should never be zero — you can't start a session without questions — but after the `SUM` bug I hit (more on that below), I started being more careful.

### The Summary Template

The wireframe from 2.4 had three sections: a score card at the top, a per-question breakdown in the middle, and action buttons at the bottom. Here's how I built the score card:

```html
<div class="score-card">
    <div class="score-number">{{ session['score'] }} / {{ session['total_questions'] }} correct</div>
    <div class="score-percentage">({{ percentage }}%)</div>
    <div class="score-bar">
        <div class="score-fill {% if percentage >= 70 %}good{% elif percentage >= 40 %}ok{% else %}poor{% endif %}"
             style="width: {{ percentage }}%"></div>
    </div>
</div>
```

The colour-coded bar uses Jinja2 conditionals to pick a CSS class — green for 70%+, amber for 40-69%, red for below 40%. The bar width is set inline with `style="width: {{ percentage }}%"` so it visually fills up proportionally. I picked 70% and 40% as the boundaries because they roughly match A-level grade boundaries, though honestly they're somewhat arbitrary.

For the per-question breakdown, each answer gets its own card with a coloured left border:

```html
{% for answer in answers %}
<div class="answer-card {% if answer['is_correct'] %}correct{% else %}incorrect{% endif %}">
    <div class="answer-indicator">
        {% if answer['is_correct'] %}
        <span class="indicator-correct">Correct</span>
        {% else %}
        <span class="indicator-incorrect">Not quite</span>
        {% endif %}
    </div>
    <div class="answer-details">
        <p class="answer-question">
            <span class="answer-time">{{ '%d:%02d' % (answer['timestamp_seconds'] // 60, answer['timestamp_seconds'] % 60) }}</span>
            "{{ answer['question_text'] }}"
        </p>
        <p class="your-answer">Your answer: "{{ answer['student_answer'] }}"</p>
        {% if not answer['is_correct'] %}
        <p class="correct-answer-text">Correct answer: "{{ answer['correct_answer'] }}"</p>
        <p class="feedback-detail">{{ answer['feedback_text'] }}</p>
        {% endif %}
    </div>
</div>
{% endfor %}
```

The key design choice here — which came straight from the wireframe in 2.4 — is that feedback text only appears for wrong answers. If you got it right, there's nothing extra to show. If you got it wrong, you see the correct answer and the constructive feedback. This connects back to SC4 about feedback being constructive: the student sees exactly where they went wrong and why.

The timestamp formatting uses the same `%d:%02d` Jinja2 trick from Stage 3 — integer division and modulo to convert raw seconds into a `minutes:seconds` display.

At the bottom, three action buttons give the student clear next steps:

```html
<div class="summary-actions">
    <a href="{{ url_for('watch', video_id=session['video_id']) }}" class="btn btn-primary">Watch Again</a>
    <a href="{{ url_for('progress') }}" class="btn btn-secondary">View Progress</a>
    <a href="{{ url_for('home') }}" class="btn btn-secondary">Home</a>
</div>
```

"Watch Again" is the primary button (styled red) because if you scored poorly, retrying is probably the most useful thing to do next. The other two are secondary options. This matches the navigation flow from 2.4 where the summary page feeds back into the player through the Watch Again loop.

### Problems I Hit

**SUM returning None instead of zero.** When I was testing the complete-session route early on, I tried triggering it on a session that had no answers yet (I was just testing the route manually with Postman-style requests). `SUM(is_correct)` returned `None` rather than `0` when there were no rows matching the `WHERE` clause. This crashed the percentage calculation because you can't do arithmetic on `None` in Python. The fix was the fallback: `correct_count = result['correct_count'] if result['correct_count'] else 0`. In normal use this shouldn't happen — you can't complete a session without answering questions — but it's the kind of edge case that would be embarrassing to miss.

**Redirect URL construction.** My first version of `completeSession()` in JavaScript built the redirect URL manually: `window.location.href = '/summary/' + data.session_id`. This actually worked most of the time, but I realised it was fragile — if I ever changed the route path in Flask, the JavaScript would break silently. The `SUMMARY_URL` variable is already being set in the watch.html template by Flask's `url_for()`, which always generates the correct path. So I switched to just using that pre-built variable instead of constructing it from the response data. Cleaner and less likely to break.

**Answer ordering.** When I first loaded the summary page, the answers appeared to be in the right order — but only because answer_id happened to increment in the same order as the timestamps (since you can't skip questions). I realised that relying on insertion order is fragile. If the database ever reorganised internally, or if I changed something about how answers are stored, the ordering could silently break. So I added `ORDER BY q.timestamp_seconds ASC` to the query explicitly. It doesn't change anything right now, but it means the ordering is guaranteed rather than coincidental.

### Testing

**T14** — I ran a session with three questions, got two right and one wrong. The summary showed "2 / 3 correct (67%)" with the correct per-question breakdown. The wrong answer showed the correct answer and feedback text; the right answers just showed "Correct" with no extra detail. Passed.

**T18** — After answering the last question and clicking Continue, the session completed and the browser redirected to the summary page with the right session ID. The `completed` field in the database was set to 1 and `end_time` was filled in. Passed.

**T15** — Boundary test: scored 100% on a three-question session. All three cards showed green indicators and none of them had feedback sections visible. The score bar filled the full width in green. Passed.

The session flow is now complete end-to-end — from starting a video through answering questions to seeing the summary. The next stage is the progress page, which pulls together data from across multiple sessions to show how the student is doing over time.
