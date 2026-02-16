## 3.5 Answer Submission and Feedback

### What I Built

This stage adds the `/api/submit-answer` endpoint that receives the student's answer via AJAX, evaluates it against the correct answer in the database, saves the result, and sends back feedback. It handles both MCQ (exact match) and short-answer (normalised comparison) question types.

### How It Connects to the Design

The evaluation logic follows the `evaluateAnswer` and `normaliseAnswer` pseudocode from Design 2.3. The answer is checked server-side rather than in the browser, as I decided in 2.1 -- if the correct answer was in the JavaScript, students could just open the console and find it. The AJAX pattern means the page doesn't reload, so the YouTube player keeps its state.

### Key Implementation

The answer evaluation has two paths. MCQ is straightforward -- the student clicked a radio button, so their answer either matches the stored correct answer or it doesn't. Short-answer is where the normalisation matters.

Here's the normalisation function. In 2.3 I wrote it as pseudocode -- here's what it looks like in actual Python:

**Design pseudocode (from 2.3):**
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

**Actual Python:**
```python
def normalise_answer(text):
    # Step 1: lowercase everything
    text = text.lower()

    # Step 2: strip leading/trailing whitespace
    text = text.strip()

    # Step 3: strip trailing punctuation
    # The pseudocode uses a while loop -- I'll do the same
    punctuation = '.!?,'
    while len(text) > 0 and text[-1] in punctuation:
        text = text[:-1]  # remove the last character

    return text
```

The translation was pretty direct. Python's `text[-1]` is the same as `text[LEN(text) - 1]` from the pseudocode, and `text[:-1]` removes the last character. The while loop handles cases like `"monopoly.."` where there are multiple trailing punctuation characters -- it keeps stripping until there aren't any left. This is basically the string manipulation stuff we covered in class -- lowercasing, stripping, and slicing strings to catch common variations like "Photosynthesis" vs "photosynthesis.", " monopoly " vs "monopoly".

The main route function ties it all together:

```python
@app.route('/api/submit-answer', methods=['POST'])
def api_submit_answer():
    data = request.get_json()
    session_id = data.get('session_id')
    question_id = data.get('question_id')
    student_answer = data.get('student_answer', '').strip()

    # Fetch the correct answer from the database
    # (this is why the correct answer isn't in the browser)
    question = cursor.fetchone()
    correct_answer = question['correct_answer']
    question_type = question['question_type']  # extracted from the database result

    if question_type == 'mcq':
        is_correct = (student_answer == correct_answer)
    else:
        # Short answer -- normalise both before comparing
        cleaned_student = normalise_answer(student_answer)
        cleaned_correct = normalise_answer(correct_answer)
        is_correct = (cleaned_student == cleaned_correct)

    # Save to database using parameterised query
    cursor.execute('''
        INSERT INTO answers (session_id, question_id, student_answer, is_correct)
        VALUES (?, ?, ?, ?)
    ''', (session_id, question_id, student_answer, 1 if is_correct else 0))
```

The `?` placeholders prevent SQL injection -- Mr. Chen was very particular about this. The answer gets saved immediately to the database, as I decided in 2.1, so partial progress isn't lost if the browser closes.

The response includes different fields depending on whether the answer was correct or wrong. For wrong answers, it sends back the feedback text and the correct answer so the student can learn from their mistake:

```python
if is_correct:
    response['feedback'] = 'Correct!'
else:
    response['feedback'] = feedback_text
    response['correct_answer'] = correct_answer
```

On the JavaScript side, the submit button handler sends the AJAX request and updates the modal based on the response -- green for correct, red with the feedback text for wrong answers.

[Screenshot: The feedback pop-up after a wrong answer, showing "Not quite.", the student's answer, the correct answer, and the constructive feedback text]

### Iteration / Debugging

I initially had a subtle bug where I was normalising the MCQ answer as well as the short-answer one. This caused problems because MCQ options sometimes have capital letters that matter for display -- if someone selects "Perfect competition" and I normalise it to "perfect competition", the exact match against the stored "Perfect competition" would fail. I added the `if question_type == 'mcq'` check to skip normalisation for MCQs.

I also tested the normalisation with several edge cases by hand: "MONOPOLY" matched "monopoly", "monopoly." matched "monopoly", and " monopoly " matched "monopoly". But "the monopoly" did NOT match "monopoly", which is correct -- the normalisation only handles case, whitespace, and trailing punctuation, not extra words. As I noted in 2.3, question creators need to write prompts that expect specific, concise answers.

### Testing

- **T05**: Typed the correct answer for Q1 -- "Correct!" appeared immediately, no page reload. Pass.
- **T06**: Selected the wrong MCQ option -- "Not quite." appeared immediately. Pass.
- **T07**: Typed "oligopoly" for Q2 (correct answer: "monopoly") -- showed the feedback text and correct answer. Pass.
- **T08**: Selected "Oligopoly" for Q3 MCQ (correct: "Perfect competition") -- showed feedback and correct option. Pass.

All four answer submission tests passed. The feedback loop was working -- correct answers get a quick confirmation, wrong answers get constructive feedback. Next was tying everything together when the session finishes.
