## 3.3 Question Creation

### What I Built

This stage adds the `/create/<video_id>` route where students watch the embedded video, pick timestamps, and create checkpoint questions. It supports both short-answer and MCQ question types, with server-side validation for all fields.

### How It Connects to the Design

I went back to check the wireframe from 2.4 for this one -- embedded player at the top, question form below, and a list of existing questions at the bottom. The validation rules come from the data dictionary in 2.2, things like making sure timestamps aren't negative and questions have the right type. The MCQ options are stored as a comma-separated string as I decided in 2.2.

### Key Implementation

The validation was the most involved part. I couldn't just rely on HTML `required` attributes because anyone can bypass those using browser dev tools. So everything gets checked again on the server:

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

For MCQ questions, I added extra validation that checks there are at least 2 options and that the correct answer actually matches one of them. This prevents the situation where someone sets up options like "A, B, C, D" but the correct answer is "Photosynthesis":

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

On the template side, I added a small JavaScript snippet to show/hide the MCQ options field based on which radio button is selected. This is the only client-side JavaScript on this page -- everything else is standard form submission:

```javascript
function updateMcqVisibility() {
    if (mcqRadio.checked) {
        mcqOptionsContainer.style.display = 'block';
        mcqOptionsInput.required = true;
    } else {
        mcqOptionsContainer.style.display = 'none';
        mcqOptionsInput.required = false;
    }
}
```

When there are validation errors, the form re-renders with the errors displayed and the previous values preserved using `form_data`, so the student doesn't have to type everything again.

[Screenshot: The question creation page showing the embedded video player, the form with a question being created, and the list of existing questions below]

### Iteration / Debugging

I had a connection management bug here. The `create` route opens a connection at the top to fetch the video info, but `get_questions_for_video()` opens its own separate connection internally. My first version didn't close the outer connection before returning in the GET path, because I assumed `get_questions_for_video()` was using the same one. Once I traced through the code I realised they were independent connections and both needed closing.

I also initially forgot to pass `form_data=None` in the GET request template render, which caused a Jinja2 error because the template tried to access `form_data.timestamp_seconds` on a `None` object. Adding the explicit `None` and using `{% if form_data %}` checks in the template fixed it.

### Testing

- **T20**: Created a short-answer question with all fields filled in -- saved correctly, appeared in the questions list with the right timestamp. Pass.
- **T22**: Left the question text blank -- got "Question text is required" error, question not saved. Repeated for empty correct_answer and feedback_text. All rejected correctly. Pass.

With questions being created and stored, the next step was the video player page where those questions actually get used.
