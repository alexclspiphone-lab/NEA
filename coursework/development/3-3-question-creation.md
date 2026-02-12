## 3.3 Question Creation

With the home page working and videos being saved to the database, I moved on to the question creation page. This is the `/create/<video_id>` route from my route structure in 2.1 -- the page where you watch a video and add checkpoint questions at specific timestamps. It handles both GET (displaying the form and existing questions) and POST (saving a new question).

### The Route -- GET and POST

The first thing the route does is look up the video from the database. If someone types in a `video_id` that doesn't exist, it just redirects them back to home rather than crashing. When it's a GET request, it grabs all the existing questions for that video and passes them to the template. When it's a POST, it runs through all the validation before saving anything.

Here's the route function -- I'll break down the validation separately because that ended up being the most involved part:

```python
@app.route('/create/<int:video_id>', methods=['GET', 'POST'])
def create(video_id):
    db = get_db()
    error = None
    success = None

    video = db.execute(
        'SELECT * FROM videos WHERE video_id = ?', (video_id,)
    ).fetchone()

    if not video:
        db.close()
        return redirect(url_for('home'))
```

The `<int:video_id>` bit in the route is a Flask thing that automatically converts the URL parameter to an integer. So if someone navigates to `/create/abc`, Flask rejects it before my code even runs. I only need to handle the case where the number is valid but doesn't match any video.

I'm using `error` and `success` as simple strings that get passed to the template. If there's a validation problem, `error` gets set and the question doesn't save. If everything goes through, `success` gets set to "Question saved!" so the student knows it worked.

### Server-Side Validation

This is where most of the thinking went. Back in 2.5, I listed out all the validation rules for question inputs -- non-empty fields, max lengths, MCQ-specific checks. Here's how that translated into actual Python:

```python
    if request.method == 'POST':
        timestamp = request.form.get('timestamp', '').strip()
        question_text = request.form.get('question_text', '').strip()
        correct_answer = request.form.get('correct_answer', '').strip()
        feedback_text = request.form.get('feedback_text', '').strip()
        question_type = request.form.get('question_type', 'short_answer')
        options = request.form.get('options', '').strip()

        # Validation
        if not timestamp:
            error = 'Please enter a timestamp.'
        elif not timestamp.isdigit():
            error = 'Timestamp must be a number (in seconds).'
        elif int(timestamp) < 0:
            error = 'Timestamp cannot be negative.'
        elif not question_text:
            error = 'Question cannot be empty.'
        elif len(question_text) > 1000:
            error = 'Question is too long (max 1000 characters).'
        elif not correct_answer:
            error = 'Correct answer cannot be empty.'
        elif len(correct_answer) > 500:
            error = 'Correct answer is too long (max 500 characters).'
        elif not feedback_text:
            error = 'Feedback cannot be empty.'
        elif len(feedback_text) > 1000:
            error = 'Feedback is too long (max 1000 characters).'
        elif question_type == 'mcq':
            option_list = [o.strip() for o in options.split(',') if o.strip()]
            if len(option_list) < 2:
                error = 'MCQ needs at least 2 options (comma-separated).'
            elif correct_answer not in option_list:
                error = 'The correct answer must be one of the MCQ options.'
            elif len(option_list) != len(set(option_list)):
                error = 'MCQ options must be unique.'
```

I used a chain of `elif` statements rather than checking everything at once. This means the student only sees one error at a time, which I think is less overwhelming than dumping five error messages on the screen. The `.strip()` on every field is important -- it catches the case where someone types a space and nothing else, which would technically be "not empty" without the strip.

The max lengths (1000 for question and feedback, 500 for answers) come straight from my validation rules in 2.5. I also put `maxlength` attributes on the HTML inputs as client-side backup, but the server checks are the ones that actually matter -- Mr. Chen drilled into us that you can't trust client-side validation because anyone can just edit the HTML.

The MCQ validation block only runs if `question_type == 'mcq'`, which makes sense -- short-answer questions don't have options to check. I'll come back to the MCQ options check in the debugging section because there's a story there.

### Saving the Question

If validation passes (meaning `error` is still `None`), the question gets inserted into the database:

```python
        if not error:
            db.execute(
                '''INSERT INTO questions
                   (video_id, timestamp_seconds, question_text, correct_answer,
                    feedback_text, question_type, options)
                   VALUES (?, ?, ?, ?, ?, ?, ?)''',
                (video_id, int(timestamp), question_text, correct_answer,
                 feedback_text, question_type,
                 options if question_type == 'mcq' else None)
            )
            db.commit()
            success = 'Question saved!'
```

The `?` placeholders are parameterised queries -- this is the SQL injection protection that came up in 2.2. The `options if question_type == 'mcq' else None` part means short-answer questions get `NULL` stored in the options column, which is what I wanted since that field is only meaningful for MCQs.

After saving (or failing validation), the route fetches all existing questions to display them below the form:

```python
    # Get existing questions for this video
    questions = db.execute(
        'SELECT * FROM questions WHERE video_id = ? ORDER BY timestamp_seconds ASC',
        (video_id,)
    ).fetchall()

    db.close()
    return render_template('create.html', video=video, questions=questions,
                           error=error, success=success)
```

The `ORDER BY timestamp_seconds ASC` means questions show up in the order they appear in the video, not the order they were created. This matches what I said in 2.2 about the checkpoint data always being sorted by timestamp.

### The Template -- Form and Existing Questions

The create page has three main parts: an embedded YouTube player at the top (so you can watch the video while writing questions), the form in the middle, and the list of existing questions at the bottom. This matches the wireframe from 2.4 where I stacked everything vertically for Chromebook screens.

The form preserves field values after a validation error using `request.form.get()` in the Jinja2 template:

```html
<div class="form-group">
    <label for="question_text">Question:</label>
    <textarea name="question_text" id="question_text" required maxlength="1000"
              placeholder="What does the law of supply state?">{{ request.form.get('question_text', '') }}</textarea>
</div>

<div class="form-group">
    <label for="correct_answer">Correct answer:</label>
    <input type="text" name="correct_answer" id="correct_answer" required maxlength="500"
           value="{{ request.form.get('correct_answer', '') }}">
</div>
```

Without the `request.form.get()` stuff, if you got a validation error (say you forgot the feedback), the whole form would reset and you'd lose everything you'd typed. That would be really annoying, so I made sure all the fields keep their values.

The MCQ options field is hidden by default and only shows when you select the "Multiple Choice" radio button:

```html
<div class="form-group mcq-options" id="mcq-options-group" style="display: none;">
    <label for="options">MCQ Options (comma-separated):</label>
    <input type="text" name="options" id="options"
           placeholder="Option A, Option B, Option C, Option D"
           value="{{ request.form.get('options', '') }}">
</div>
```

For the existing questions list, I needed to display the timestamp in a human-readable format. The database stores timestamps as seconds (like 154), but you want to see "2:34" on screen. I did this conversion directly in Jinja2:

```html
{% for q in questions %}
<div class="question-item">
    <span class="question-time">{{ '%d:%02d' % (q['timestamp_seconds'] // 60, q['timestamp_seconds'] % 60) }}</span>
    <span class="question-preview">"{{ q['question_text'][:80] }}{{ '...' if q['question_text'] | length > 80 else '' }}"</span>
    <span class="question-type-badge {{ q['question_type'] }}">{{ q['question_type'] | upper }}</span>
</div>
{% endfor %}
```

The `//` is integer division (gives the minutes) and `%` is modulo (gives the remaining seconds). The `%02d` formatting pads single-digit seconds with a zero, so 2 minutes and 5 seconds shows as "2:05" not "2:5". It took me a moment to remember this syntax -- I knew Python could do it but I had to look up whether Jinja2 supported the same `%` formatting. It does, which was a relief.

I also truncate long question text to 80 characters with `[:80]` and add "..." if it was longer. This keeps the list tidy without questions wrapping across multiple lines.

### Client-Side JavaScript -- YouTube Player and MCQ Toggle

There are two bits of JavaScript on the create page. The first one toggles the MCQ options field when you switch between the radio buttons:

```javascript
// Toggle MCQ options field visibility
document.querySelectorAll('input[name="question_type"]').forEach(function(radio) {
    radio.addEventListener('change', function() {
        document.getElementById('mcq-options-group').style.display =
            this.value === 'mcq' ? 'block' : 'none';
    });
});

// Show MCQ options if already selected (e.g. after form error)
if (document.querySelector('input[name="question_type"][value="mcq"]').checked) {
    document.getElementById('mcq-options-group').style.display = 'block';
}
```

That second `if` block is easy to miss but it matters. If someone selects MCQ, fills in the options, but gets a validation error, the page reloads with "mcq" still selected (because of the `request.form.get()` stuff). Without that check, the options field would be hidden again even though the MCQ radio button is checked. I only noticed this after I hit a validation error during testing and the options field disappeared.

The second bit of JavaScript is the "Use Current Time" button, which grabs the current playback position from the YouTube embed:

```javascript
var tag = document.createElement('script');
tag.src = "https://www.youtube.com/iframe_api";
var firstScriptTag = document.getElementsByTagName('script')[0];
firstScriptTag.parentNode.insertBefore(tag, firstScriptTag);

var createPlayer;
function onYouTubeIframeAPIReady() {
    createPlayer = new YT.Player('create-player', {
        events: {
            'onReady': function() {
                // Update the time display every second
                setInterval(function() {
                    if (createPlayer && createPlayer.getCurrentTime) {
                        var time = Math.floor(createPlayer.getCurrentTime());
                        var mins = Math.floor(time / 60);
                        var secs = time % 60;
                        document.getElementById('current-time-display').textContent =
                            mins + ':' + (secs < 10 ? '0' : '') + secs;
                    }
                }, 1000);
            }
        }
    });
}

document.getElementById('use-current-time').addEventListener('click', function() {
    if (createPlayer && createPlayer.getCurrentTime) {
        var seconds = Math.floor(createPlayer.getCurrentTime());
        document.getElementById('timestamp').value = seconds;
    }
});
```

The YouTube IFrame API needs to be loaded by dynamically creating a `<script>` tag -- you can't just include it normally because it calls `onYouTubeIframeAPIReady()` when it's ready, and that function has to exist globally. Once the player is ready, I set up a `setInterval` that updates the "Current position: 0:00" display every second so the student can see where they are in the video. The "Use Current Time" button then reads `getCurrentTime()` and puts the floored value into the timestamp input.

### Problems I Hit

**1. Decimal timestamps from getCurrentTime()**

My first version of the "Use Current Time" button was putting values like "154.782" into the timestamp field. The YouTube API's `getCurrentTime()` returns a float (the exact playback position down to milliseconds), but my database stores timestamps as integers and the validation checks `timestamp.isdigit()`. A decimal number fails `isdigit()`, so clicking the button and then submitting would always give a validation error.

The fix was adding `Math.floor()` to convert the float to a whole number before putting it in the field. I also use `Math.floor()` in the time display updater for the same reason -- "2:34" makes more sense than "2:34.782". This is one of those things where the design in 2.2 (storing timestamps as integers) and the reality of the YouTube API (returning floats) don't quite line up, and the code has to bridge the gap.

**2. MCQ correct_answer validation -- substring vs list membership**

This one caught me out properly. My MCQ validation checks that the correct answer is one of the provided options. My first version was:

```python
elif correct_answer not in options:
    error = 'The correct answer must be one of the MCQ options.'
```

The problem is that `options` at that point was still a string like `"Perfect competition,Monopoly,Oligopoly,Monopolistic competition"`. Python's `in` operator on strings checks for substrings, not list membership. So `"Perfect" in "Perfect competition,Monopoly"` would return `True` -- it would accept "Perfect" as a valid answer because the word appears somewhere in the string.

The fix was splitting the string into a list first:

```python
option_list = [o.strip() for o in options.split(',') if o.strip()]
if len(option_list) < 2:
    error = 'MCQ needs at least 2 options (comma-separated).'
elif correct_answer not in option_list:
    error = 'The correct answer must be one of the MCQ options.'
```

Now `correct_answer not in option_list` checks whether the answer exactly matches one of the items in the list, not whether it appears as a substring. The list comprehension also strips whitespace from each option and filters out empty strings, so `"Option A, Option B, , Option C"` doesn't create a blank option in the middle. This is basically the string-splitting stuff we covered in class -- breaking a string apart on a delimiter and doing something with each piece, one of the Group A techniques from the spec.

**3. Timestamp formatting in Jinja2**

I originally tried to do the minutes:seconds conversion in the Python route, adding a `formatted_time` field to each question dictionary before passing it to the template. But `sqlite3.Row` objects are read-only -- you can't just tack on extra fields. I could have converted each row to a regular dictionary first, but that felt like a lot of extra code for something simple.

Instead I did the conversion directly in the Jinja2 template with `'%d:%02d' % (q['timestamp_seconds'] // 60, q['timestamp_seconds'] % 60)`. It took me a minute to remember that `//` is integer division in Python (and Jinja2 inherits that), and that `%02d` pads with a leading zero. But once I got the syntax right it worked perfectly and kept the route function cleaner.

### Testing

I ran T20 from my test plan -- creating a short-answer question with all fields filled in. I set the timestamp to 45, typed in a question about supply, entered a correct answer, wrote some feedback, and clicked Save Question. The success message appeared, and the question showed up in the "Questions added" list with the right timestamp ("0:45") and a preview of the question text. I checked the database directly and the row was there with all the right values. Passed.

For T22, I tried submitting with each required field left blank in turn. Leaving the question text empty showed "Question cannot be empty." Leaving the correct answer empty showed "Correct answer cannot be empty." Each time, the other fields I'd filled in were preserved in the form, which is what I wanted. Passed.

I also tested the MCQ-specific validation: entering only one option showed "MCQ needs at least 2 options", entering a correct answer that wasn't in the options list showed the right error, and entering duplicate options ("A, B, A") showed "MCQ options must be unique." All passed.

### Stage Reflection

The question creation page is working -- I can add both short-answer and MCQ questions, all validation catches bad input, and existing questions display properly sorted by timestamp. The "Use Current Time" button makes setting timestamps much easier than typing seconds manually. Next I need to build the video player page that actually uses these questions as checkpoints.
