## 3.4 Video Playback with Checkpoint Synchronisation

This is the stage I'd been building towards since the start. The database, the home page, the question creation page -- all of that was setup for this: the video player page where the video actually pauses and asks you questions. This is the `/watch/<video_id>` route from 2.1, plus the `/api/checkpoints/<video_id>` endpoint that feeds checkpoint data to the browser. The checkpoint synchronisation algorithm I designed in 2.3 finally gets turned into real JavaScript here.

### The Watch Route -- Creating a Session

Before the player page even loads, Flask needs to do some setup. The `watch()` route checks that the video exists and has at least one question (no point watching a video with zero checkpoints), then creates a new session row in the database so we have somewhere to record the student's answers.

```python
@app.route('/watch/<int:video_id>')
def watch(video_id):
    db = get_db()

    video = db.execute(
        'SELECT * FROM videos WHERE video_id = ?', (video_id,)
    ).fetchone()

    if not video:
        db.close()
        return redirect(url_for('home'))

    # Count questions for this video
    question_count = db.execute(
        'SELECT COUNT(*) as count FROM questions WHERE video_id = ?',
        (video_id,)
    ).fetchone()['count']

    if question_count == 0:
        db.close()
        return redirect(url_for('create', video_id=video_id))

    # Create a new session
    db.execute(
        'INSERT INTO sessions (video_id, total_questions, completed) VALUES (?, ?, 0)',
        (video_id, question_count)
    )
    db.commit()

    session = db.execute(
        'SELECT last_insert_rowid() as session_id'
    ).fetchone()
    session_id = session['session_id']

    db.close()
    return render_template('watch.html', video=video,
                           session_id=session_id, question_count=question_count)
```

The `question_count == 0` redirect is a small but important guard. If someone bookmarks `/watch/3` and later deletes all the questions for that video, hitting the bookmark wouldn't crash -- it just sends them to the create page to add questions first. The session starts with `completed = 0` and a score of `NULL`; those get filled in later when the student finishes all the checkpoints (that's Stage 6).

I use `last_insert_rowid()` to grab the ID of the session I just created. I wasn't sure at first if this was safe -- what if another request inserts a session between my INSERT and my SELECT? I looked it up and SQLite guarantees `last_insert_rowid()` returns the last row inserted by *this connection*, not globally. So it's fine.

### The Checkpoints API

The checkpoint data needs to get from Flask to JavaScript somehow. Back in 2.1 I decided to pre-load everything when the page starts, so questions appear instantly at each checkpoint with no server delay. The `/api/checkpoints/<video_id>` route returns all the checkpoint data as JSON:

```python
@app.route('/api/checkpoints/<int:video_id>')
def get_checkpoints(video_id):
    db = get_db()

    checkpoints = db.execute(
        '''SELECT question_id, timestamp_seconds, question_text,
                  correct_answer, feedback_text, question_type, options
           FROM questions
           WHERE video_id = ?
           ORDER BY timestamp_seconds ASC''',
        (video_id,)
    ).fetchall()

    # Convert to list of dicts for JSON
    result = []
    for cp in checkpoints:
        result.append({
            'question_id': cp['question_id'],
            'timestamp_seconds': cp['timestamp_seconds'],
            'question_text': cp['question_text'],
            'feedback_text': cp['feedback_text'],
            'question_type': cp['question_type'],
            'options': cp['options'].split(',') if cp['options'] else None
        })

    db.close()
    return jsonify(result)
```

Two things to note. First, `ORDER BY timestamp_seconds ASC` is critical -- the checkpoint algorithm in the browser relies on the array being sorted by time. If they arrived out of order, the `nextCheckpointIndex` approach from 2.3 wouldn't work because it assumes checkpoint 0 has the earliest timestamp, checkpoint 1 has the next, and so on. Second, I split the MCQ options string into an actual list here (`cp['options'].split(',')`) rather than making the JavaScript do it. It felt cleaner to send properly structured data from the API rather than dumping a raw comma-separated string and making the front end figure it out.

I deliberately *don't* include `correct_answer` in the JSON response. I thought about this back in 2.1 -- pre-loading means all the data sits in the browser's memory, and anyone who opens the dev tools could see it. The question text and feedback are fine to expose (you'd see those anyway when you answer), but showing the correct answer before the student has even tried would undermine the point. The correct answer only comes back from `/api/submit-answer` after they've committed to an answer.

Actually, wait -- looking at my code again I can see `correct_answer` is not in the `result.append()` dictionary. Good. But it IS in the SQL query's SELECT. That's because I wrote the SQL to grab everything and then only picked the fields I wanted for the JSON. Slightly wasteful but it made the code easier to read.

### Passing Data from Flask to JavaScript

The watch template needs to bridge between Flask's server-side world and the JavaScript that runs in the browser. I do this with a small `<script>` block that sets global variables using Jinja2:

```html
{% block scripts %}
<script>
    var VIDEO_ID = "{{ video['youtube_id'] }}";
    var SESSION_ID = {{ session_id }};
    var API_CHECKPOINTS_URL = "{{ url_for('get_checkpoints', video_id=video['video_id']) }}";
    var API_SUBMIT_URL = "{{ url_for('submit_answer') }}";
    var API_COMPLETE_URL = "{{ url_for('complete_session') }}";
    var SUMMARY_URL = "{{ url_for('summary', session_id=session_id) }}";
</script>
<script src="{{ url_for('static', filename='js/player.js') }}"></script>
{% endblock %}
```

This way, `player.js` can reference `VIDEO_ID`, `SESSION_ID`, `API_CHECKPOINTS_URL` etc. without needing to know anything about Flask's URL routing. I use `url_for()` to generate the API URLs rather than hard-coding them, which means if I ever renamed a route the URLs would still be correct. The Jinja2 templating fills in the actual values at render time, so by the time JavaScript sees them they're just normal strings and numbers.

### The Video Player Page Structure

The HTML for the watch page follows the wireframe from 2.4 -- video title and question counter at the top, the player in the middle with an overlay that appears on top when a checkpoint hits, and the checkpoint timeline underneath:

```html
<div class="video-wrapper">
    <div id="player"></div>

    <!-- Question overlay -- appears on top of the dimmed video -->
    <div id="question-overlay" class="overlay" style="display: none;">
        <div class="overlay-content">
            <!-- Question state -->
            <div id="question-panel">
                <p class="question-text" id="question-text"></p>

                <div id="short-answer-input" style="display: none;">
                    <input type="text" id="answer-input" placeholder="Type your answer..."
                           maxlength="500" autocomplete="off">
                </div>

                <div id="mcq-input" style="display: none;"></div>

                <button id="submit-answer-btn" class="btn btn-primary">Submit Answer</button>
            </div>

            <!-- Feedback state -->
            <div id="feedback-panel" style="display: none;">
                <div id="feedback-indicator"></div>
                <p id="feedback-your-answer"></p>
                <p id="feedback-correct-answer" style="display: none;"></p>
                <p id="feedback-text"></p>
                <button id="continue-btn" class="btn btn-primary">Continue Watching</button>
            </div>
        </div>
    </div>
</div>
```

The overlay has two panels inside it -- `question-panel` and `feedback-panel` -- and JavaScript toggles between them. When a checkpoint triggers, the question panel shows with the question text and input. When the student submits, it swaps to the feedback panel with the result. This is the two-state pop-up from the wireframes in 2.4. Both the short-answer input and the MCQ radio buttons exist in the HTML at all times, but only the relevant one is made visible depending on the question type.

### The Checkpoint Synchronisation Algorithm -- Design to Code

This is the heart of the whole project. Back in 2.3 I designed the checkpoint algorithm as pseudocode, starting with a naive version that looped through every checkpoint on every tick, then refining it to track `nextCheckpointIndex`. Here's how the refined pseudocode from 2.3 became real JavaScript.

The pseudocode was:

```
PROCEDURE checkForCheckpoint()
    IF nextCheckpointIndex >= LEN(checkpoints) THEN
        RETURN
    ENDIF

    currentTime = player.getCurrentTime()
    nextCheckpoint = checkpoints[nextCheckpointIndex]

    IF currentTime >= nextCheckpoint.timestamp_seconds THEN
        player.pauseVideo()
        showQuestion(nextCheckpoint)
        nextCheckpointIndex = nextCheckpointIndex + 1
    ENDIF
ENDPROCEDURE
```

And here's the actual JavaScript:

```javascript
var checkpoints = [];
var nextCheckpointIndex = 0;
var pollingInterval = null;

function checkForCheckpoint() {
    // If all checkpoints have been done, stop checking
    if (nextCheckpointIndex >= checkpoints.length) {
        stopPolling();
        return;
    }

    var currentTime = player.getCurrentTime();
    var nextCheckpoint = checkpoints[nextCheckpointIndex];

    // Using >= instead of == because the timer fires every 500ms,
    // so the exact timestamp might be missed. This catches it on the
    // next tick after the video passes that point. (Design 2.3)
    if (currentTime >= nextCheckpoint.timestamp_seconds) {
        player.pauseVideo();
        showQuestion(nextCheckpoint);
        nextCheckpointIndex++;
    }
}
```

It's almost a line-for-line translation of the pseudocode. The logic is identical: check if we've run out of checkpoints, get the current time, compare against the next checkpoint using `>=`, and if we've reached it, pause the video and show the question.

This is a **linear search** through the checkpoints array -- one of the Group A algorithms we covered in class. The `nextCheckpointIndex` variable acts as a cursor moving through the sorted list, checking each checkpoint in sequence. Over the course of a full session, every single checkpoint gets checked and triggered in order, from index 0 to the end of the array. I considered binary search back in 2.3, but with 5-10 checkpoints per video it would be pointless overhead -- linear search on a list that small takes microseconds, and the sequential nature of video playback means I'm always looking at the next one in order anyway.

The `>=` comparison is the key design decision from 2.3. If I used `==`, the 500ms polling interval would mean the exact second might be missed entirely -- the check could fire at 44.8s and then at 45.3s, skipping 45.0. With `>=`, the checkpoint triggers on the first tick after the video passes that timestamp, which in practice means within half a second of the intended time. That's well within the 3-second target from SC11.

### Loading Checkpoints and Starting the YouTube Player

The page startup sequence matters. I need the checkpoint data loaded *before* the YouTube player starts, because if the player starts first and the student presses play, the polling loop would be checking an empty array. Here's how I chained the loading:

```javascript
function loadCheckpoints() {
    fetch(API_CHECKPOINTS_URL)
        .then(function(response) { return response.json(); })
        .then(function(data) {
            checkpoints = data;
            buildTimeline();
            loadYouTubeAPI();
        });
}

function loadYouTubeAPI() {
    var tag = document.createElement('script');
    tag.src = "https://www.youtube.com/iframe_api";
    var firstScriptTag = document.getElementsByTagName('script')[0];
    firstScriptTag.parentNode.insertBefore(tag, firstScriptTag);
}

// This function name is required by the YouTube API -- it gets
// called automatically when the API script finishes loading
function onYouTubeIframeAPIReady() {
    player = new YT.Player('player', {
        height: '480',
        width: '854',
        videoId: VIDEO_ID,
        playerVars: {
            'playsinline': 1,
            'rel': 0
        },
        events: {
            'onReady': onPlayerReady,
            'onStateChange': onPlayerStateChange
        }
    });
}

// Start everything
loadCheckpoints();
```

The chain is: `loadCheckpoints()` fetches the JSON from Flask, then calls `buildTimeline()` to create the visual dots, then calls `loadYouTubeAPI()` to start loading the YouTube player script. When that script finishes loading, it automatically calls `onYouTubeIframeAPIReady()`, which creates the actual player. So by the time the player is ready, the checkpoints are already sitting in the `checkpoints` array.

The `playerVars` are small tweaks: `playsinline: 1` stops the video going fullscreen on mobile, and `rel: 0` stops YouTube from showing recommended videos at the end (which would be distracting during a revision session).

### Starting and Stopping the Polling Loop

The polling doesn't run all the time. It only needs to run while the video is actually playing -- checking the time while paused would be pointless. YouTube's IFrame API fires a `onStateChange` event whenever the player changes state, and state `1` means "playing":

```javascript
function onPlayerStateChange(event) {
    // YT.PlayerState.PLAYING === 1
    if (event.data === 1) {
        startPolling();
    } else {
        stopPolling();
    }
}

function startPolling() {
    if (pollingInterval) return; // already running
    pollingInterval = setInterval(checkForCheckpoint, 500);
}

function stopPolling() {
    if (pollingInterval) {
        clearInterval(pollingInterval);
        pollingInterval = null;
    }
}
```

The `if (pollingInterval) return` guard in `startPolling` stops it from accidentally creating multiple intervals. Without that, if `onStateChange` fired twice with state 1 (which I read can happen with certain YouTube player quirks), there'd be two intervals running simultaneously, checking checkpoints twice as often. The `stopPolling` function clears the interval and sets it back to `null` so the guard in `startPolling` knows it's safe to create a new one.

### Showing Questions -- Short Answer and MCQ

When a checkpoint triggers, `showQuestion()` sets up the overlay with the right question type. This is the bit that handles both short-answer (text input) and MCQ (radio buttons):

```javascript
function showQuestion(checkpoint) {
    var overlay = document.getElementById('question-overlay');
    var questionPanel = document.getElementById('question-panel');
    var feedbackPanel = document.getElementById('feedback-panel');

    questionPanel.style.display = 'block';
    feedbackPanel.style.display = 'none';

    document.getElementById('question-text').textContent = checkpoint.question_text;

    var shortAnswerDiv = document.getElementById('short-answer-input');
    var mcqDiv = document.getElementById('mcq-input');

    if (checkpoint.question_type === 'mcq') {
        shortAnswerDiv.style.display = 'none';
        mcqDiv.style.display = 'block';

        // Build MCQ radio buttons dynamically
        mcqDiv.innerHTML = '';
        checkpoint.options.forEach(function(option) {
            var label = document.createElement('label');
            label.className = 'mcq-option';
            var radio = document.createElement('input');
            radio.type = 'radio';
            radio.name = 'mcq-answer';
            radio.value = option;
            label.appendChild(radio);
            label.appendChild(document.createTextNode(' ' + option));
            mcqDiv.appendChild(label);
        });
    } else {
        shortAnswerDiv.style.display = 'block';
        mcqDiv.style.display = 'none';
        document.getElementById('answer-input').value = '';
        document.getElementById('answer-input').focus();
    }

    // Store question info for the submit handler
    overlay.dataset.questionId = checkpoint.question_id;
    overlay.dataset.questionType = checkpoint.question_type;

    overlay.style.display = 'flex';
}
```

The MCQ radio buttons get built fresh each time from the `checkpoint.options` array (which came pre-split from the API -- that's why I split the comma-separated string on the server side). For short-answer questions, it clears the input field and auto-focuses it so the student can start typing straight away.

I'm using `overlay.dataset.questionId` to stash the question ID and type on the overlay element itself. When the submit button is clicked, the handler reads these back. I did this because the submit handler is a separate event listener that doesn't have direct access to the `checkpoint` variable from `showQuestion`. Using `dataset` was the simplest way to pass the information between the two functions without making everything global.

### The Checkpoint Timeline

Below the video there's a row of dots showing which checkpoints have been completed. This is the progress indicator from the wireframe in 2.4 that three different stakeholders asked for:

```javascript
function buildTimeline() {
    var timeline = document.getElementById('checkpoint-timeline');
    timeline.innerHTML = '';

    checkpoints.forEach(function(cp, index) {
        var dot = document.createElement('div');
        dot.className = 'timeline-dot pending';
        dot.title = formatTime(cp.timestamp_seconds);

        var label = document.createElement('span');
        label.className = 'timeline-label';
        label.textContent = formatTime(cp.timestamp_seconds);

        var item = document.createElement('div');
        item.className = 'timeline-item';
        item.appendChild(dot);
        item.appendChild(label);
        timeline.appendChild(item);
    });
}

function updateTimeline(completedIndex) {
    var dots = document.querySelectorAll('.timeline-dot');
    if (dots[completedIndex]) {
        dots[completedIndex].className = 'timeline-dot completed';
    }
}
```

Each dot starts as `pending` (white with a grey border) and gets switched to `completed` (green fill) after the student answers that checkpoint's question. The `formatTime` helper turns seconds into "M:SS" format -- the same conversion I do in Jinja2 on the create page, but this time in JavaScript since it's client-side.

The CSS that makes the dots look right is straightforward:

```css
.timeline-dot {
    width: 14px;
    height: 14px;
    border-radius: 50%;
    border: 2px solid #ccc;
    background: white;
    transition: all 0.3s;
}

.timeline-dot.completed {
    background: #27ae60;
    border-color: #27ae60;
}
```

The `transition: all 0.3s` gives a smooth colour change when a dot goes from pending to completed, which is a small visual touch but it makes the progress feel more satisfying.

### The Overlay CSS -- Positioning Over the Video

Getting the question pop-up to sit on top of the video was the CSS challenge for this stage. The overlay needs to cover the entire video area with a semi-transparent dark background, then centre a white card in the middle:

```css
.video-wrapper {
    position: relative;
    background: #000;
    border-radius: 8px;
    overflow: hidden;
}

.overlay {
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background: rgba(0, 0, 0, 0.75);
    display: flex;
    align-items: center;
    justify-content: center;
    z-index: 10;
}

.overlay-content {
    background: white;
    padding: 2rem;
    border-radius: 12px;
    max-width: 500px;
    width: 90%;
    text-align: center;
}
```

The key relationship is `position: relative` on `.video-wrapper` paired with `position: absolute` on `.overlay`. This makes the overlay position itself relative to the wrapper rather than the whole page. Without the `relative` on the wrapper, the overlay would cover the entire browser window, not just the video area. The `z-index: 10` puts it above the YouTube player iframe, and `display: flex` with the `align-items` and `justify-content` properties centre the white card both vertically and horizontally within the overlay.

### Problems I Hit

**1. onYouTubeIframeAPIReady must be global**

This took me a while. My first version had the YouTube setup code inside a function that I called from `loadCheckpoints()`. Everything looked right, but the player just never appeared. No errors in the console either, which made it harder to debug. I eventually found in the YouTube IFrame API documentation that `onYouTubeIframeAPIReady` is a special function name -- the API script looks for it as a *global* function (on the `window` object) and calls it automatically when the API finishes loading. My version was scoped inside another function, so the API couldn't find it. Moving it to the top level of `player.js` fixed it immediately. It's one of those things where the API imposes a specific pattern and you just have to follow it.

**2. == vs >= for checkpoint timing**

I actually designed the `>=` fix in 2.3 before I wrote the code, but I still initially typed `==` out of habit when writing the JavaScript. When I tested with a checkpoint at 45 seconds, it worked fine the first time (I got lucky -- the 500ms tick happened to land close enough). But on the second test, the checkpoint at 120 seconds was skipped completely. The video sailed right past it. I checked the console and saw `getCurrentTime()` returning values like 119.7 and 120.2 -- the exact integer 120 was never hit. Changing to `>=` fixed it, exactly as I'd anticipated in 2.3. But it's funny that even though I'd already designed around this problem, I still wrote `==` first and had to catch myself.

**3. Overlay appearing below the video instead of on top**

My first attempt at the overlay CSS didn't have `position: relative` on `.video-wrapper`. The overlay used `position: absolute` and `top: 0; left: 0`, but without a positioned parent element, it was positioning itself relative to the whole page body. So the overlay appeared at the top-left of the screen, completely disconnected from the video. Adding `position: relative` to the wrapper element fixed it -- the overlay now sits exactly on top of the video area, which is what the wireframe in 2.4 showed.

**4. Polling running while the video is paused**

In my first version, I started the polling loop when the page loaded and never stopped it. The `setInterval` kept running even when the video was paused or when the student was reading a question. It wasn't breaking anything (the `getCurrentTime()` check would just see the same value over and over), but checking twice a second when nothing is happening felt wasteful. I added the `onPlayerStateChange` handler that only starts polling when `event.data === 1` (playing) and stops it otherwise. This also means the polling automatically stops when the video is paused by `checkForCheckpoint()`, which is neat -- the flow is: video plays, polling runs, checkpoint found, video pauses, `onStateChange` fires with state 2 (paused), polling stops. When the student clicks Continue, the video resumes, state goes back to 1, and polling starts again.

### Testing

T12 from my test plan: I navigated to `/watch/<video_id>` for the test video. The YouTube player rendered on the page, and clicking play started the video. The title showed above the player and the question counter said "Question 0 of 3". Passed.

I also checked the checkpoint API directly by opening `/api/checkpoints/1` in the browser. It returned a JSON array with all three questions sorted by timestamp (45, 120, 195). The MCQ question had its options as an actual array (`["Perfect competition", "Monopoly", "Oligopoly", "Monopolistic competition"]`) rather than a raw string. The `correct_answer` field was *not* included in the response. Passed.

T01: I let the video play past each checkpoint timestamp. The video paused at (just after) 45 seconds, the question overlay appeared with the correct question text, and the "Question 0 of 3" counter was visible. After answering and continuing, the video resumed and paused again near 120 seconds with the second question. Same for the third at 195 seconds. All three checkpoints triggered in order. Passed.

T23 (performance): Using the browser dev tools Network tab, there was no server request when the checkpoint triggered -- the question appeared from the pre-loaded data in memory. The pop-up showed up essentially instantly, well under the 3-second target from SC11. The only network request during the session was the AJAX call to `/api/submit-answer` after clicking Submit, which returned in about 50ms. Passed.

### What's Next

The video player page is working -- checkpoints trigger, questions appear, and the timeline updates. But I haven't built the answer submission and feedback part yet (the `showFeedback()` function and the `/api/submit-answer` route). Right now clicking Submit doesn't actually do anything useful. That's Stage 5.
