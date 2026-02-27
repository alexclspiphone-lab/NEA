## 3.5 Answer Submission and Evaluation

This stage adds the `/api/submit-answer` endpoint that receives the student's answer via AJAX, evaluates it against the correct answer in the database, saves the result, and sends back feedback. The answer is checked server-side rather than in the browser, as I decided in 2.1 -- if the correct answer was in the JavaScript, students could just open the console and find it.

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

The translation was pretty direct. Python's `text[-1]` is the same as `text[LEN(text) - 1]` from the pseudocode, and `text[:-1]` removes the last character. This is the string manipulation stuff we covered in class -- lowercasing, stripping, and slicing strings to catch common variations.

Say a student types `"  Monopoly.. "` -- with leading spaces and trailing dots. Here's what the normalisation does step by step:

`text.lower()` gives `"  monopoly.. "`. Then `text.strip()` removes the spaces: `"monopoly.."`. Now the while loop kicks in: `text[-1]` is `"."`, which is in the punctuation string `".!?,"`, so it chops off the last character with `text[:-1]` to get `"monopoly."`. Loop again: `text[-1]` is still `"."`, so it chops again: `"monopoly"`. Loop again: `text[-1]` is `"y"`, which isn't punctuation, so the loop stops.

The result is `"monopoly"`, which matches the stored correct answer regardless of how the student capitalised it or what punctuation they added. The whole function runs in O(n) where n is the answer length -- one pass for lowercase, one for strip, and a couple of iterations of the while loop for trailing punctuation. For typical short answers under 50 characters, it's instant.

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
    question_type = question['question_type']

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

The `?` placeholders prevent SQL injection -- Mr Chen was very particular about this. The answer gets saved immediately to the database, as I decided in 2.1, so partial progress isn't lost if the browser closes.

The response includes different fields depending on whether the answer was correct or wrong:

```python
if is_correct:
    response['feedback'] = 'Correct!'
else:
    response['feedback'] = feedback_text
    response['correct_answer'] = correct_answer
```

On the JavaScript side, the submit button sends the answer via AJAX and updates the modal based on the response -- green for correct, feedback text for wrong.

The normalisation won't catch everything -- "the process of photosynthesis" won't match "photosynthesis" because I'm only handling case, whitespace, and trailing punctuation, not synonyms or extra words. As I noted in 2.3, that's a conscious limitation -- question creators need to write prompts that expect specific, concise answers.

[Screenshot: The feedback pop-up after a wrong answer, showing "Not quite.", the student's answer, the correct answer, and the constructive feedback text]

### Iteration

I initially had a subtle bug where I was normalising the MCQ answer as well as the short-answer one. This caused problems because MCQ options sometimes have capital letters that matter for display -- if someone selects "Perfect competition" and I normalise it to "perfect competition", the exact match against the stored "Perfect competition" would fail. I added the `if question_type == 'mcq'` check to skip normalisation for MCQs.

I also tested the normalisation with several edge cases by hand:

- `"MONOPOLY"` matched `"monopoly"` -- case handling works
- `"monopoly."` matched `"monopoly"` -- trailing punctuation stripped
- `" monopoly "` matched `"monopoly"` -- whitespace stripped
- `"monopoly!!"` matched `"monopoly"` -- multiple trailing punctuation stripped
- `"the monopoly"` did NOT match `"monopoly"` -- correct, because normalisation only handles the stuff I described, not extra words

### Testing

- **T05**: Question was "What is the term for a market with only one seller?", correct answer stored as "monopoly". Typed `"monopoly"` exactly. Got "Correct!" immediately, no page reload. Checked the `answers` table -- `is_correct` was 1. Pass.
- **T06**: MCQ question "Which market structure has the most elastic demand curve?", correct answer "Perfect competition". Selected "Monopoly" from the radio buttons. Got "Not quite." immediately with the feedback text. Pass.
- **T07**: Same question as T05. Typed `"oligopoly"` (wrong answer). The feedback pop-up showed my answer, the correct answer "monopoly", and the constructive feedback text from the database. Checked the `answers` table -- `is_correct` was 0 and `student_answer` was "oligopoly". Pass.
- **T08**: MCQ question, selected "Oligopoly" (wrong). Showed feedback identifying "Perfect competition" as the correct option. Pass.
- **Normalisation edge cases**: Typed `"Monopoly"` (capital M) for the short-answer question -- matched correctly. Typed `" monopoly. "` (spaces and trailing dot) -- matched correctly. These aren't separate test IDs from 2.6 but I wanted to confirm the normalisation was working before moving on.

All four answer submission tests passed. Next was tying everything together when the session finishes.
