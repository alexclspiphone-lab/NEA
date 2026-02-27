## 3.3 Question Creation

This stage adds the `/create/<video_id>` route where students watch the embedded video, pick timestamps, and create checkpoint questions. It supports both short-answer and MCQ question types, with server-side validation for all fields. I went back to check the wireframe from 2.4 for the layout -- embedded player at the top, question form below, and a list of existing questions at the bottom. The validation rules come from the data dictionary in 2.2.

The validation was the most involved part. I couldn't just rely on HTML `required` attributes because anyone can bypass those using browser dev tools -- you can just delete the attribute in the inspector and submit whatever you want. So everything gets checked again on the server:

```python
# Server-side validation -- can't trust the client
errors = []

# Timestamp must be a non-negative integer
if not timestamp_seconds:
    errors.append('Timestamp is required')
else:
    try:
        timestamp_seconds = int(timestamp_seconds)
        if timestamp_seconds < 0:
            errors.append('Timestamp cannot be negative')
    except ValueError:
        errors.append('Timestamp must be a whole number')

# Question text is required and shouldn't be too long
if not question_text:
    errors.append('Question text is required')
elif len(question_text) > 1000:
    errors.append('Question text is too long (max 1000 characters)')
```

The `?` placeholders in the INSERT prevent SQL injection -- the values are passed as a separate tuple, so even if someone typed SQL into the question text field, it would just be stored as a string, not executed. Mr Chen drilled this into us whenever we did database work.

For MCQ questions, I added extra validation that checks there are at least 2 options and that the correct answer actually matches one of them:

```python
if question_type == 'mcq':
    if not options:
        errors.append('MCQ options are required (comma-separated)')
    else:
        option_list = [opt.strip() for opt in options.split(',')]
        option_list = [opt for opt in option_list if opt]  # remove empty strings

        if len(option_list) < 2:
            errors.append('MCQ needs at least 2 options')
        elif correct_answer not in option_list:
            errors.append('Correct answer must be one of the MCQ options')
```

Say someone creates an MCQ question with options typed as `"Mitosis, Meiosis , Both, "` -- note the extra spaces and trailing comma. The validation pipeline handles this: `options.split(',')` gives `["Mitosis", " Meiosis ", " Both", " "]`, then the list comprehension strips whitespace from each one to get `["Mitosis", "Meiosis", "Both", ""]`. The second filter removes that empty string (from the trailing comma) to get `["Mitosis", "Meiosis", "Both"]`. Finally, `correct_answer not in option_list` checks that the stored correct answer actually appears in the cleaned options -- if someone sets the correct answer to "Photosynthesis" but the options are A, B, C, D, the validation catches it.

On the template side, a small JavaScript snippet shows or hides the MCQ options field based on which radio button is selected -- it's just toggling CSS `display` and the `required` attribute, so there's nothing computationally interesting there.

When there are validation errors, the form re-renders with the errors displayed and the previous values preserved using `form_data`, so the student doesn't have to type everything again.

[Screenshot: The question creation page showing the embedded video player, the form with a question being created, and the list of existing questions below]

### Iteration

I had a connection management bug here. The `create` route opens a connection at the top to fetch the video info, but `get_questions_for_video()` opens its own separate connection internally. My first version didn't close the outer connection before returning in the GET path, because I assumed `get_questions_for_video()` was using the same one. Once I traced through the code I realised they were independent connections and both needed closing.

I also initially forgot to pass `form_data=None` in the GET request template render, which caused a Jinja2 error because the template tried to access `form_data.timestamp_seconds` on a `None` object. Adding the explicit `None` and using `{% if form_data %}` checks in the template fixed it.

### Testing

- **T20**: Created a short-answer question with all fields filled in -- timestamp 45, question text "What does the law of supply state?", correct answer, and feedback. It saved correctly and appeared in the questions list with the right timestamp. I checked the `questions` table to confirm the row had all the right values. Pass.
- **T22**: Left the question text blank and submitted. Got "Question text is required" error, question not saved. Repeated for empty `correct_answer` -- got "Correct answer is required". Repeated for empty `feedback_text` -- got "Feedback text is required". All rejected correctly, and the fields I HAD filled in were preserved in the form. Pass.
- **MCQ validation**: Created an MCQ with options "A, B, C" but set the correct answer to "D". Got "Correct answer must be one of the MCQ options". Then tried with only one option "A" -- got "MCQ needs at least 2 options". Both caught correctly. Pass.

With questions being created and stored, the next step was the video player page where those questions actually get used.
