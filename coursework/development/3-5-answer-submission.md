## 3.5 Answer Submission and Feedback

With the video player pausing at checkpoints and showing the question overlay (Stage 4), the next piece was making the Submit button actually do something. This is the answer evaluation flow from Design 2.3 -- the student types or selects an answer, it gets sent to Flask, Flask checks it against the correct answer in the database, and the feedback comes back without the page reloading. The no-reload part is important because a page reload would destroy the YouTube player and lose the whole session.

### Why the Evaluation Happens Server-Side

Back in 2.5 I talked about how the response record starts as just three fields in the browser -- `session_id`, `question_id`, and `student_answer` -- and Flask enriches it by looking up the correct answer and running the evaluation. The reason the correct answer isn't in the browser's JavaScript is pretty obvious: if it was, a student could just open the browser's developer tools and read the answer before typing it. The `/api/checkpoints/` endpoint deliberately leaves `correct_answer` out of the JSON it sends to the browser (you can see in Stage 4 that the checkpoint objects only include the question text, type, and options -- not the answer). So the only way to find out if you're right is to actually submit your answer and let the server tell you.

### The normalise_answer() Function

Before I show the route itself, I need to explain the normalisation function because it's at the heart of the short-answer evaluation. Back in 2.3, I designed this pseudocode:

```
FUNCTION normaliseAnswer(text)
    text = text.toLower()
    text = text.trim()
    punctuation = ".!?,"
    WHILE LEN(text) > 0 AND text[LEN(text) - 1] IN punctuation
        text = text.substring(0, LEN(text) - 1)
    ENDWHILE
    RETURN text
ENDFUNCTION
```

The idea was that "Monopoly", " monopoly ", and "monopoly." should all count as the same answer. A student who knows the answer shouldn't get marked wrong because they capitalised it or left a trailing full stop. Here's what the actual Python looks like:

```python
def normalise_answer(text):
    # clean up an answer string for comparison
    text = text.lower().strip()
    punctuation = '.!?,'
    # keep stripping punctuation from the end until there's none left
    while len(text) > 0 and text[-1] in punctuation:
        text = text[:-1]
    return text
```

It's almost line-for-line the pseudocode from 2.3. The `.lower()` converts everything to lowercase, `.strip()` removes whitespace from both ends, and then the `while` loop strips punctuation characters off the end one at a time. Python's `text[-1]` is the same as `text[LEN(text) - 1]` from the pseudocode -- it grabs the last character. And `text[:-1]` chops off that last character, which is the Python way of doing `text.substring(0, LEN(text) - 1)`.

This is the string manipulation stuff we covered in class -- I'm using `.lower()`, `.strip()`, string slicing, and a membership check with `in`. The `while` loop rather than a single strip is deliberate: if someone types "monopoly...", the loop strips the first full stop, then the second, then the third, until it hits the "y". A single call to `.rstrip('.')` would also work, but the loop handles all four punctuation characters in one go and matches the pseudocode more closely.

One thing I noted in 2.3 is that this normalisation is deliberately limited. It catches capitalisation, whitespace, and trailing punctuation, but it won't match "the process of photosynthesis" against "photosynthesis". That's by design -- question creators need to write prompts that expect specific, concise answers. Trying to do fuzzy matching would be way beyond what I need and would probably introduce more problems than it solves.

### The /api/submit-answer Route

This is the Flask route that the JavaScript calls when the student clicks Submit. It receives JSON, not a form submission, because the whole point is to avoid a page reload. Here's the core of it:

```python
@app.route('/api/submit-answer', methods=['POST'])
def submit_answer():
    data = request.get_json()

    session_id = data.get('session_id')
    question_id = data.get('question_id')
    student_answer = data.get('student_answer', '').strip()

    # don't accept empty answers
    if not student_answer:
        return jsonify({'error': 'Answer cannot be empty.'}), 400

    if len(student_answer) > 500:
        return jsonify({'error': 'Answer is too long.'}), 400

    db = get_db()

    # look up the correct answer from the database --
    # this is why the correct answer isn't in the browser JS,
    # students could just inspect it otherwise
    question = db.execute(
        'SELECT correct_answer, feedback_text, question_type FROM questions WHERE question_id = ?',
        (question_id,)
    ).fetchone()
```

The validation at the top mirrors what I specified in 2.5 -- empty answers get rejected, and anything over 500 characters gets rejected. These are the same limits as the question creation form. The `data.get('student_answer', '').strip()` part grabs the answer from the JSON and strips whitespace in one go, so even if someone submits " " (just a space), it becomes "" and gets caught by the empty check.

Then comes the actual evaluation -- this is the `evaluateAnswer` function from my pseudocode in 2.3, but inline in the route rather than as a separate function:

```python
    # evaluate the answer
    correct_answer = question['correct_answer']
    question_type = question['question_type']
    feedback_text = question['feedback_text']

    if question_type == 'mcq':
        # MCQ is straightforward -- they picked from fixed options
        is_correct = 1 if student_answer == correct_answer else 0
    else:
        # short answer -- normalise both strings before comparing
        cleaned_student = normalise_answer(student_answer)
        cleaned_correct = normalise_answer(correct_answer)
        is_correct = 1 if cleaned_student == cleaned_correct else 0
```

For MCQ questions, it's a simple exact match -- the student clicked one of the radio buttons, so the value is already one of the fixed options. No normalisation needed. For short-answer questions, both the student's answer and the stored correct answer go through `normalise_answer()` before being compared. This is important: I normalise both sides, not just the student's input. If the teacher typed "Monopoly" with a capital M when creating the question, and the student types "monopoly", both get lowercased to "monopoly" and match.

After evaluating, the answer gets saved to the database immediately:

```python
    # save the answer to the database straight away
    db.execute(
        '''INSERT INTO answers (session_id, question_id, student_answer, is_correct)
           VALUES (?, ?, ?, ?)''',
        (session_id, question_id, student_answer, is_correct)
    )
    db.commit()
```

This is the INSERT query from 2.2. Each answer is written to the `answers` table the moment it's submitted, so even if the student closes the browser halfway through, the answers they've already given are saved. The `is_correct` field stores 0 or 1 (SQLite's way of doing booleans, as I noted in 2.2), and it's calculated by Flask before the insert happens -- the database just stores the result.

The response back to the browser depends on whether they got it right:

```python
    if is_correct:
        response = {
            'is_correct': True,
            'feedback': 'Correct!'
        }
    else:
        response = {
            'is_correct': False,
            'correct_answer': correct_answer,
            'feedback': feedback_text
        }

    db.close()
    return jsonify(response)
```

When the answer is wrong, the response includes both the correct answer and the feedback text from the database. This is the constructive feedback that was a key requirement from the stakeholder interviews -- Jordan specifically said he'd want to know why he got something wrong, not just that he did. The correct answer only gets sent to the browser after the student has already submitted, so there's no way to cheat by reading it in advance.

### The JavaScript AJAX Call

On the browser side, the Submit button's click handler collects the answer and sends it to Flask. Here's the bit that actually makes the request:

```javascript
// send to Flask via AJAX -- no page reload!
// this is critical because reloading would destroy the YouTube player
fetch(API_SUBMIT_URL, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
        session_id: SESSION_ID,
        question_id: questionId,
        student_answer: studentAnswer
    })
})
.then(function(response) { return response.json(); })
.then(function(data) {
    showFeedback(data, studentAnswer);
});
```

The `API_SUBMIT_URL` variable gets set in the HTML template by Jinja2 -- it resolves to `/api/submit-answer`. The `SESSION_ID` is also set from the template so the JavaScript knows which session this answer belongs to. The three fields sent in the JSON body are exactly the three fields I described in the response record structure in 2.5.

Before this `fetch` call runs, there's validation to make sure the student actually entered something:

```javascript
if (questionType === 'mcq') {
    var selected = document.querySelector('input[name="mcq-answer"]:checked');
    if (!selected) {
        alert('Please select an answer.');
        return;
    }
    studentAnswer = selected.value;
} else {
    studentAnswer = document.getElementById('answer-input').value.trim();
    if (!studentAnswer) {
        alert('Please type an answer.');
        return;
    }
}
```

I also added client-side validation (the `alert` messages) as a quick check, but the server does its own empty check too. Like Mr. Chen says, client-side validation is for a good user experience, server-side is the actual safety net.

There's also a keyboard shortcut -- pressing Enter in the text input triggers the submit button:

```javascript
document.getElementById('answer-input').addEventListener('keypress', function(e) {
    if (e.key === 'Enter') {
        document.getElementById('submit-answer-btn').click();
    }
});
```

This was a small thing but it makes the flow feel much smoother. You type your answer and hit Enter, rather than having to reach for the mouse.

### The Feedback Display

Once Flask sends back the result, `showFeedback()` switches the overlay from the question panel to the feedback panel:

```javascript
function showFeedback(data, studentAnswer) {
    var questionPanel = document.getElementById('question-panel');
    var feedbackPanel = document.getElementById('feedback-panel');

    // hide the question, show the feedback
    questionPanel.style.display = 'none';
    feedbackPanel.style.display = 'block';

    var indicator = document.getElementById('feedback-indicator');
    var yourAnswer = document.getElementById('feedback-your-answer');
    var correctAnswer = document.getElementById('feedback-correct-answer');
    var feedbackText = document.getElementById('feedback-text');

    if (data.is_correct) {
        indicator.textContent = 'Correct!';
        indicator.className = 'feedback-correct';
        yourAnswer.textContent = 'Your answer: "' + studentAnswer + '"';
        correctAnswer.style.display = 'none';
        feedbackText.textContent = '';
    } else {
        indicator.textContent = 'Not quite.';
        indicator.className = 'feedback-incorrect';
        yourAnswer.textContent = 'Your answer: "' + studentAnswer + '"';
        correctAnswer.textContent = 'Correct answer: "' + data.correct_answer + '"';
        correctAnswer.style.display = 'block';
        feedbackText.textContent = data.feedback;
    }

    // update the counter
    questionsAnswered++;
    document.getElementById('questions-answered').textContent = questionsAnswered;
}
```

When the answer is correct, the student sees a green "Correct!" message and their answer echoed back. When it's wrong, they see a red "Not quite." message, their answer, the correct answer, and the constructive feedback from the database. The CSS classes `feedback-correct` and `feedback-incorrect` set the colours -- green for correct, red for wrong. This matches the wireframe from 2.4 where I sketched out the two feedback states.

The `questionsAnswered++` counter updates the "Question X of Y" display in the header, so the student can track how far through the session they are.

### Problems I Hit

**1. Content-Type header and get_json() returning None**

This was the worst one because it failed silently. My first version of the `fetch` call didn't include the `Content-Type` header:

```javascript
// broken version -- missing the Content-Type header
fetch(API_SUBMIT_URL, {
    method: 'POST',
    body: JSON.stringify({
        session_id: SESSION_ID,
        question_id: questionId,
        student_answer: studentAnswer
    })
})
```

Without `'Content-Type': 'application/json'`, Flask's `request.get_json()` returns `None` because it doesn't know the body is JSON. The route then crashed when trying to call `.get()` on `None`. The really frustrating part was that the JavaScript console showed no error -- the `fetch` call completed fine from the browser's perspective, and the 500 error from Flask only showed up in the terminal running the server. I spent ages looking at the JavaScript thinking the problem was there, when actually the fix was adding one line to the headers. Once I added `headers: { 'Content-Type': 'application/json' }`, everything worked.

**2. Feedback panel showing behind the question panel**

When the AJAX response came back, I was setting `feedbackPanel.style.display = 'block'` to show the feedback, but I'd forgotten to hide the question panel first. Both panels are children of the same overlay `div`, so they were both visible at the same time -- the feedback appeared underneath the question form, which looked completely wrong. You could see the "Submit Answer" button and the "Correct!" message at the same time.

The fix was adding `questionPanel.style.display = 'none'` before showing the feedback panel. It seems obvious in hindsight, but the HTML has both panels inside the overlay and I was only thinking about showing things, not hiding the previous state. This is the kind of thing where looking at the wireframe from 2.4 helped -- the design clearly shows the question and feedback as two separate states of the same overlay, not two things visible at once.

**3. Normalisation stripping everything from a punctuation-only answer**

I found this one while testing edge cases. If a student types just "..." (maybe by accident, or testing the system), my `while` loop strips every character because they're all punctuation. That leaves an empty string. If the correct answer also happened to be empty after normalisation (which shouldn't happen, but I was being paranoid), they'd get marked correct for typing nothing meaningful.

The `len(text) > 0` check in the `while` loop stops it from crashing on an empty string, but the real safety net is the validation at the top of the route -- `if not student_answer` catches empty strings, and the `.strip()` before that catches whitespace-only inputs. So "..." would pass the initial check (it's not empty after stripping), get normalised to "", and then get compared against the normalised correct answer. Since no valid correct answer would normalise to empty, it would just be marked wrong. I decided this was fine -- marking "..." as incorrect is the right behaviour. But I did double-check that the empty check at the top of the route catches the case where someone sends a genuinely empty string.

### Testing

I ran the answer submission tests from my test plan in 2.6.

**T05** -- I typed "As price increases, quantity supplied increases" as the answer to Q1, which is the exact correct answer. The feedback panel switched to green "Correct!" with my answer echoed back. No page reload. I checked the `answers` table and the row was there with `is_correct = 1`. Passed.

**T06** -- For the MCQ question Q3, I selected "Monopoly" instead of the correct answer "Perfect competition". The feedback showed red "Not quite." with the correct answer and the feedback text about elastic demand. Response was near-instant. Passed.

**T07** -- I typed "oligopoly" for Q2 where the correct answer is "monopoly". The feedback showed my answer, the correct answer "monopoly", and the feedback text from the database explaining what a monopoly is. Passed.

**T08** -- Selected "Oligopoly" for Q3 (MCQ). Red indicator, showed the correct answer "Perfect competition" and the feedback. Passed.

I also ran the normalisation cases that I'd planned for in 2.6 (Stage 4/5 overlap). Typing "Monopoly" with a capital M matched "monopoly" -- the `.lower()` caught it. Typing " monopoly " with leading and trailing spaces matched -- `.strip()` caught it. Typing "monopoly." with a trailing full stop matched -- the `while` loop caught it. And typing "the process of monopoly" did NOT match "monopoly", which is the correct behaviour -- normalisation doesn't do partial matching. All passed.

The answer submission and feedback flow is working. The normalisation handles the common cases I designed for, AJAX keeps the session alive, and each answer gets saved to the database the moment it's submitted. Next I need to wire up the session completion -- what happens when the student answers the last checkpoint and clicks Continue.
