## 2.5 Data Structures and Key Variables

At the end of 2.4 I noted that I still needed to think about what happens when things go wrong - invalid URLs, empty form fields, missing questions. But before I could design validation rules, I had to pin down exactly what data the system actually works with while it's running. The database tables from 2.2 are where everything lives permanently, but while the video is playing and the student is answering questions, the algorithms from 2.3 operate on in-memory copies - JavaScript arrays and objects in the browser, Python dictionaries on the server. So this section is about defining those runtime structures, the variables they use, and what validation I need to stop bad data getting in.

### Checkpoint List (Browser - JavaScript)

This is the most important structure in the system because it's what the checkpoint algorithm from 2.3 works through. When the video player page loads, Flask grabs all the questions for that video from the database using Query 1 from 2.2, turns them into JSON, and sends them to the browser. JavaScript picks that up and stores it as an array:

```
checkpoints = [
    {
        "question_id": 1,
        "timestamp_seconds": 45,
        "question_text": "What does the law of supply state?",
        "correct_answer": "As price increases, quantity supplied increases",
        "feedback_text": "Think about it from the producer's perspective...",
        "question_type": "short_answer",
        "options": null
    },
    {
        "question_id": 2,
        "timestamp_seconds": 120,
        "question_text": "Why might a price floor cause a surplus?",
        "correct_answer": "quantity supplied exceeds quantity demanded",
        "feedback_text": "Consider what happens when price is set above equilibrium...",
        "question_type": "short_answer",
        "options": null
    },
    {
        "question_id": 3,
        "timestamp_seconds": 195,
        "question_text": "Which market structure has the most elastic demand curve?",
        "correct_answer": "Perfect competition",
        "feedback_text": "In perfect competition, products are identical...",
        "question_type": "mcq",
        "options": "Perfect competition,Monopoly,Oligopoly,Monopolistic competition"
    }
]
```

I wasn't sure at first whether to use an array or a dictionary keyed by timestamp - like `checkpoints[120]` for the question at 2 minutes. But the algorithm from 2.3 doesn't look things up by timestamp. It goes through them one after another using `checkpoints[nextCheckpointIndex]`, so an ordered array is the natural fit. The `ORDER BY timestamp_seconds ASC` in Query 1 means they arrive in the right order, and the array keeps that order. Each element is an object with named fields rather than just a flat list of values, because different parts of the code need different fields - `timestamp_seconds` for the timing comparison, `question_text` for the pop-up, `correct_answer` for evaluation. Named access like `checkpoint.question_text` is much clearer than trying to remember that position 2 means the question text.

One thing that made this easier than I expected: the field names stay the same all the way through. The database has `timestamp_seconds`, Flask reads `timestamp_seconds`, JSON preserves `timestamp_seconds`, and JavaScript accesses `checkpoint.timestamp_seconds`. I thought I'd have to rename things or convert between formats, but JSON just keeps whatever keys you give it.

### Session State (Server - Python)

This one confused me for a bit. I kept thinking the session data would just exist on the server while the student watches the video - like Flask would hold onto it in memory. But Flask doesn't work that way. Each AJAX request is completely independent, with no memory of what came before. The `session_id` is what ties everything together: it gets created when the session starts (Query 2 from 2.2), sent to the browser, and then included in every AJAX request after that. When an answer comes in, Flask uses the `session_id` to figure out which session it belongs to.

Quick clarification - when I say "session" I mean a row in my sessions table, a single attempt at watching a video. Not Flask's built-in session cookie, which is a different thing entirely.

Within each request handler, the relevant data is held as a Python dictionary while being processed. Python dictionaries are actually hash tables underneath - I remember covering this when we did data structures in class. The key thing is that looking something up by its key is basically instant, no matter how many items are in the dictionary. So accessing `state["session_id"]` or `state["score"]` is always fast, which matters when every AJAX request needs to quickly pull the right data.

### Response Record (Both Sides)

A response record is what gets created when a student submits an answer. It starts in the browser as a small JavaScript object with just three fields - `session_id`, `question_id`, and `student_answer` - gets sent to Flask as JSON, and then Flask enriches it by running `evaluateAnswer()` from 2.3 and adding `is_correct` and `answered_at` before writing the whole thing to the `answers` table. The browser only sends three fields, so there's no way for a student to fake a correct answer from the client side - the evaluation always happens on the server.

### Video Metadata (Server - Python)

This is a dictionary holding display information for a video - title, channel name, YouTube ID, that sort of thing. Flask pulls it from the `videos` table and passes it to Jinja2 templates for rendering. It's a dictionary for the same reasons as the session state - templates need named access like `{{ video.title }}`, and Python just works with dictionaries everywhere. Pretty simple, only six fields.

### Transcript Suggestion Data (Server - Python)

This one only exists during question creation. When a student reaches the create page for a video, Flask fetches the video's transcript from the YouTube API and runs it through an analysis algorithm to suggest good checkpoint timestamps. I didn't design this for Sprint 1, but it came up in later planning because manually scrubbing through a 15-minute video to find the best moments for questions is tedious. The algorithm does that work automatically.

The transcript arrives from YouTube as a list of segments, each with text and timing information. Before the analysis runs, I add extra fields for word counts and unique words - the density calculation needs those, and it's more efficient to compute them once upfront than recalculate them repeatedly during the sliding window loop. Here's what a segment looks like after normalisation:

```python
segments = [
    {
        "text": "so today we're looking at supply and demand",
        "start_seconds": 12,
        "duration": 3.2,
        "word_count": 8,
        "unique_words": {"so", "today", "we're", "looking", "at", "supply", "and", "demand"}
    },
    {
        "text": "the law of demand states that as price increases",
        "start_seconds": 15,
        "duration": 2.8,
        "word_count": 9,
        "unique_words": {"the", "law", "of", "demand", "states", "that", "as", "price", "increases"}
    }
    # ... more segments
]
```

I considered storing this in the database permanently so I wouldn't have to fetch it every time, but decided against it for now - transcripts are large (hundreds of segments for a typical video), and the analysis only happens once per video when questions are first being created. If I find later that the YouTube API is too slow, I can add caching then.

Once the density and topic boundary algorithm finishes (that's in 2.3, I won't repeat it here), it produces a ranked list of suggested checkpoint timestamps. This gets passed to the `create.html` template so JavaScript can show "Use This" buttons next to each suggestion:

```python
suggestions = [
    {"timestamp": 45, "confidence": 0.82, "keywords": ["supply", "demand", "equilibrium"]},
    {"timestamp": 120, "confidence": 0.76, "keywords": ["elasticity", "price", "quantity"]},
    {"timestamp": 195, "confidence": 0.71, "keywords": ["market", "structure", "competition"]}
    # ... typically 5-8 total
]
```

The confidence score comes from the density calculation - higher means more information-dense. Keywords are extracted from the transcript segment at that timestamp using the frequency-counting logic from 2.3. When a student clicks "Use This", JavaScript just fills in the timestamp field automatically. They still have to write the question text, correct answer, hint, and worked example themselves - the algorithm only suggests *where* to put checkpoints, not what to ask.

### Preparation Window State (Browser - JavaScript)

This is for showing a warning indicator when a checkpoint is approaching during playback. The checkpoint synchronisation algorithm from 2.3 already finds the next upcoming checkpoint, but it only triggers the pop-up when `currentTime >= checkpoint.timestamp_seconds`. For the preparation window, I need to check whether the student is within, say, 10 seconds *before* a checkpoint and show a visual cue so they're not caught off-guard.

The key piece of state is `upcomingCheckpoint`, which holds the next checkpoint object if one exists ahead in the video:

```javascript
upcomingCheckpoint = {
    "question_id": 5,
    "timestamp_seconds": 195,
    "keywords": ["market", "structure", "competition"]
}
// OR null if no checkpoints ahead
```

This gets set by the binary search algorithm that looks ahead in the sorted checkpoint list - much faster than a linear search when there are lots of checkpoints. The keywords come from the transcript segment at that timestamp, extracted during the suggestion analysis phase. They're displayed in the warning indicator so students know roughly what topic is coming up.

The other variable is `inWarningWindow`, which is just a boolean. Every 500ms (same polling interval as the checkpoint sync), the code checks whether `upcomingCheckpoint.timestamp_seconds - currentTime <= 10`. If true, the preparation indicator appears. If false, it stays hidden. Once the checkpoint actually triggers and the pop-up shows, `inWarningWindow` gets reset to false until the next checkpoint is found.

I wasn't sure at first whether to hard-code the 10-second threshold or make it configurable, but 10 seconds felt about right from my own experience revising with videos - long enough to finish your current thought, short enough that you don't forget the warning by the time the question appears. I can always adjust it later if stakeholder testing shows otherwise.

### Key Variables

The pseudocode in 2.3 uses variable names like `nextCheckpointIndex` and `sessionId`, but it doesn't pin down where they live or what type they are. Here's the full list, split between client-side and server-side. One quick note on naming: JavaScript uses camelCase (`nextCheckpointIndex`) while Python conventionally uses snake_case (`session_id`). The pseudocode in 2.3 uses camelCase throughout for consistency, but the actual Python implementation will use snake_case. Database field names and JSON both use snake_case.

**Client-Side (JavaScript - Browser)**

| Variable | Type | Purpose | Constraints |
|----------|------|---------|-------------|
| `checkpoints` | Array of Objects | All checkpoint data for the current video, loaded on page start | Non-empty; each object has all required fields |
| `nextCheckpointIndex` | Integer | Tracks which checkpoint to check next in the linear search | >= 0; never exceeds `LEN(checkpoints)` |
| `currentTime` | Float | Current video playback position in seconds | >= 0.0; from YouTube API, not user input |
| `player` | YouTube Player Object | Reference to the embedded YouTube player | Must be initialised before polling starts |
| `sessionId` | Integer | Current session's database ID, included in all AJAX requests | Positive integer; valid session in database |
| `nextCheckpoint` | Object | The checkpoint currently being compared against | Valid object from the `checkpoints` array |
| `upcomingCheckpoint` | Object or null | Next checkpoint ahead in the video, used for preparation window | Valid checkpoint object or null if none ahead |
| `inWarningWindow` | Boolean | Whether current playback is within 10 seconds before a checkpoint | true or false; triggers preparation indicator display |

**Server-Side (Python - Flask)**

| Variable | Type | Purpose | Constraints |
|----------|------|---------|-------------|
| `sessionId` | Integer | Identifies the session across AJAX requests | Must exist in sessions table |
| `studentAnswer` | String | The student's submitted answer text | Non-empty after trimming |
| `correctAnswer` | String | The stored correct answer for the question | Set during question creation |
| `questionType` | String | Whether the question is MCQ or short-answer | "mcq" or "short_answer" only |
| `is_correct` | Integer (0 or 1) | Whether the answer was correct | 0 or 1; matches SQLite convention from 2.2 |
| `totalAnswered` | Integer | Count of answers in the session | >= 0; should be > 0 in normal use |
| `correctCount` | Integer | Count of correct answers | >= 0; <= totalAnswered |
| `percentage` | Integer | Rounded percentage score for display | 0-100; guarded against division by zero |
| `videoProgress` | Dictionary | Per-video aggregated progress, keyed by video_id | Keys are valid video_ids |
| `transcript` | List of Dictionaries | Raw transcript segments from YouTube API before normalisation | Each segment has text, start, duration fields |
| `segments` | List of Dictionaries | Normalised transcript with added word_count and unique_words | Derived from `transcript`; used for density analysis |
| `suggestions` | List of Dictionaries | Ranked checkpoint timestamp suggestions with confidence scores | 5-8 elements typically; passed to create.html template |

### Validation Rules

The other thing I needed to think through is what could actually go wrong with user inputs. What if someone pastes a link that isn't even YouTube? What if they hit Submit with nothing typed? What if they enter a negative number for the timestamp? Every input that comes from the student needs checking.

I'm doing validation in two places: client-side and server-side. Client-side gives instant feedback - if the URL field is empty, the student sees an error straight away without waiting for the page to reload. But anything running in the browser can be bypassed (Mr. Chen was pretty firm on this point - you can't trust the client). So the server checks everything again before it touches the database. Client-side is for a good experience, server-side is the actual safety net.

| Input | Rules | Where | Why |
|-------|-------|-------|-----|
| YouTube URL | Not empty; contains valid 11-char YouTube video ID; matches `youtube.com/watch?v=...` or `youtu.be/...` pattern | Both | Invalid URL breaks the YouTube player silently |
| Student answer (text) | Not empty after trimming; max 500 chars | Both | Nothing to check if empty; don't want an essay pasted in |
| MCQ selection | Exactly one option selected; value matches a stored option | Both | Radio buttons handle single-selection, but the server can't trust that |
| Checkpoint timestamp | Non-negative integer; numeric only | Both | Stored as INTEGER seconds; negative timestamps make no sense. The "Use Current Time" button from 2.4 handles this automatically, but manual entry needs checking |
| Question text | Not empty after trimming; max 1000 chars | Both | A question with no text is useless |
| Correct answer | Not empty after trimming; max 500 chars | Both | Without this, `evaluateAnswer()` has nothing to compare against |
| Feedback text | Not empty after trimming; max 1000 chars | Both | The whole point is constructive feedback on wrong answers - can't be blank |
| MCQ options | At least 2 options; each non-empty; no duplicates; correct answer must be among them | Both | Fewer than 2 isn't a real choice; missing correct answer makes it unanswerable |

### How Data Moves

The checkpoint data starts in the database, gets turned into JSON by Flask, and arrives in the browser as the `checkpoints` array. From that point on, all the checkpoint data is sitting in the browser's memory - JavaScript doesn't need to talk to Flask again until someone submits an answer. That's the pre-loading approach from 2.1 in action, and it's why questions appear instantly when the video hits a checkpoint.

When a student submits an answer, the data goes the other direction. JavaScript packages up the `session_id`, `question_id`, and `student_answer` as JSON and sends it to Flask via AJAX. Flask looks up the correct answer, runs `evaluateAnswer()`, writes the result to the database, and sends back whether it was right or wrong. The key thing is the page never reloads during any of this - if it did, the YouTube player would be destroyed and the whole session would break. That's why the video player page uses AJAX while every other page in the system (home, summary, progress, question creation) just uses normal page loads with Jinja2 templates. Those pages don't have any client-side state worth protecting.

With the structures, variables, and validation rules pinned down, the last design piece is working out how to actually test all of this - turning these rules into specific test cases with normal, boundary, and erroneous data.
