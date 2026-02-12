## 3.2 Video Entry and Storage

With the database tables created and the constraints tested in Stage 1, I moved on to building the first thing a student actually interacts with -- the home page. This is the `/` route from my route structure in 2.1, and it handles two jobs: letting someone paste a YouTube URL to add a new video, and showing a list of videos that have already been added. The wireframe for this page was in 2.4, and the `videos` table it writes to was designed in 2.2.

### Base Template

Before touching the home page itself, I needed the base HTML template that every page would extend. Flask uses Jinja2 for templating, and the idea is that you write the shared bits once -- the `<head>`, the navigation bar, the stylesheet link -- and then each page just fills in its own content. I kept this really simple:

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{% block title %}ActiveRevise{% endblock %}</title>
    <link rel="stylesheet" href="{{ url_for('static', filename='css/style.css') }}">
</head>
<body>
    <header>
        <nav>
            <a href="{{ url_for('home') }}" class="logo">ActiveRevise</a>
            <div class="nav-links">
                <a href="{{ url_for('home') }}">Home</a>
                <a href="{{ url_for('progress') }}">Progress</a>
            </div>
        </nav>
    </header>
    <main>
        {% block content %}{% endblock %}
    </main>
    {% block scripts %}{% endblock %}
</body>
</html>
```

The nav only has two links -- Home and Progress -- which matches the navigation flow from 2.4. Every page has a route back to Home, so you're never stuck. The `{% block scripts %}` at the bottom is empty here but the video player page will use it later to load the YouTube IFrame API.

### Extracting the YouTube Video ID

The first real challenge was parsing the YouTube URL. Students could paste any of several formats -- `youtube.com/watch?v=...`, the short `youtu.be/...` link, or even an embed URL. I needed to pull out the 11-character video ID from whatever they gave me. Back in 2.5, I listed the validation rule as "contains valid 11-char YouTube video ID; matches `youtube.com/watch?v=...` or `youtu.be/...` pattern." Here's what I ended up with:

```python
def extract_youtube_id(url):
    # Pattern for youtube.com/watch?v=XXXXXXXXXXX
    match = re.search(r'(?:youtube\.com/watch\?v=)([\w-]{11})', url)
    if match:
        return match.group(1)

    # Pattern for youtu.be/XXXXXXXXXXX
    match = re.search(r'(?:youtu\.be/)([\w-]{11})', url)
    if match:
        return match.group(1)

    # Pattern for youtube.com/embed/XXXXXXXXXXX
    match = re.search(r'(?:youtube\.com/embed/)([\w-]{11})', url)
    if match:
        return match.group(1)

    return None
```

My first version of this only had the first pattern -- `youtube.com/watch?v=`. I figured that was the standard YouTube URL and that would be enough. But when I tested it with a `youtu.be` link (the short format you get when you click "Share" on YouTube), it returned `None` and the user got an error saying the URL was invalid even though it was perfectly fine. So I added the second pattern for `youtu.be/`. Then I thought about it a bit more and added the embed format too, just in case someone copies a URL from an embedded player on another site.

The regex itself works like this: `[\w-]{11}` matches exactly 11 characters that are word characters (letters, digits, underscore) or hyphens -- which is exactly what YouTube video IDs look like. The `(?:...)` bit is a non-capturing group, meaning it matches that text but I don't need to extract it -- I only extract the 11-character ID part using the parentheses around `[\w-]{11}`. If none of the three patterns match, it returns `None`, and the route will show an error.

This is basically string manipulation and pattern matching -- one of the Group A techniques we covered in class -- going through the URL to find and extract the video ID. I could have done it without regex by splitting the URL on `?v=` or `/` and grabbing the right piece, but regex felt cleaner once I got the pattern right.

### Fetching the Video Title with yt-dlp

Once I have the YouTube ID, I want to show the video's actual title and channel name rather than just the raw ID. I used a library called `yt-dlp` for this -- it can pull metadata from YouTube without needing an API key, which saved me having to set up a Google Developer account.

```python
def get_video_title(youtube_id):
    try:
        import yt_dlp
        ydl_opts = {
            'quiet': True,
            'no_warnings': True,
            'skip_download': True,
        }
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(
                f'https://www.youtube.com/watch?v={youtube_id}',
                download=False
            )
            return info.get('title', 'Untitled Video'), info.get('channel', 'Unknown Channel')
    except Exception:
        return None, None
```

The `skip_download: True` and `download=False` are both needed -- without them, yt-dlp actually tries to download the video file, which is obviously not what I want. The `quiet` and `no_warnings` options stop it from printing a load of progress bars to the console.

I should mention -- yt-dlp is just a utility I'm using to grab the video title and channel name. All the actual core logic of the system (checkpoint synchronisation, answer evaluation, session tracking) is my own code. This is purely a convenience thing so the home page shows proper titles instead of raw YouTube IDs.

The important bit here is the `try/except`. My first version didn't have this, and the app crashed completely when I tested with a private video. yt-dlp threw an exception because it couldn't access the video metadata, and since nothing caught it, Flask returned a 500 Internal Server Error. Not great. Wrapping it in `try/except` means if yt-dlp fails for any reason -- network issues, private video, video taken down -- the function just returns `None, None` and the route can fall back to placeholder values. I'll show where that fallback happens in the route code below.

### The Home Route

This is the main route that ties everything together. It handles both GET requests (just showing the page) and POST requests (when someone submits a URL). Here's the POST handling part:

```python
@app.route('/', methods=['GET', 'POST'])
def home():
    db = get_db()
    error = None

    if request.method == 'POST':
        url = request.form.get('url', '').strip()

        if not url:
            error = 'Please enter a YouTube URL.'
        else:
            youtube_id = extract_youtube_id(url)
            if not youtube_id:
                error = 'Please enter a valid YouTube URL.'
            else:
                # Check if this video already exists
                existing = db.execute(
                    'SELECT video_id FROM videos WHERE youtube_id = ?',
                    (youtube_id,)
                ).fetchone()

                if existing:
                    db.close()
                    return redirect(url_for('create', video_id=existing['video_id']))

                # Try to get the video title from YouTube
                title, channel = get_video_title(youtube_id)
                if title is None:
                    title = 'Untitled Video'
                    channel = 'Unknown Channel'

                db.execute(
                    'INSERT INTO videos (youtube_id, title, channel_name, url) VALUES (?, ?, ?, ?)',
                    (youtube_id, title, channel, url)
                )
                db.commit()

                video = db.execute(
                    'SELECT video_id FROM videos WHERE youtube_id = ?',
                    (youtube_id,)
                ).fetchone()
                db.close()
                return redirect(url_for('create', video_id=video['video_id']))
```

There's quite a lot going on here, so I'll walk through the decisions.

There are a few checks before anything actually gets saved. First, check if the URL is empty. Then, try to extract a YouTube ID -- if `extract_youtube_id` returns `None`, it's not a valid YouTube URL. These are the two checks from my validation rules in 2.5. If either fails, the `error` variable gets set and the page re-renders with the error message shown.

The duplicate check was something I hadn't originally thought about. If someone pastes the same YouTube URL twice, the `UNIQUE` constraint on `youtube_id` in the `videos` table (from 2.2) would cause an SQL error. Instead of letting that happen, I check first -- if the video already exists, I just redirect to its question creation page. No error message, no duplicate row, the student just ends up where they need to be.

The `?` placeholders in every SQL query are parameterised queries. Mr. Chen was very particular about this when we covered databases in class -- if you build SQL strings by concatenating user input directly, someone could type `'; DROP TABLE videos; --` and destroy your database. With parameterised queries, the input is always treated as data, never as SQL commands. This is what makes T28 (the SQL injection test) pass.

After inserting the video, I need its `video_id` for the redirect. I could use `cursor.lastrowid`, but I went with a second query instead because I was already using `db.execute()` everywhere and didn't want to switch to cursor-based operations mid-route. It's an extra query but it's simple and consistent.

### The Video List Query

The bottom half of the route handles GET requests -- loading the list of previously added videos to display on the page. This was the trickiest SQL I've written so far:

```python
    videos = db.execute('''
        SELECT v.video_id, v.youtube_id, v.title, v.channel_name,
               COUNT(DISTINCT q.question_id) as question_count,
               MAX(CASE WHEN s.completed = 1 THEN s.score ELSE NULL END) as best_score,
               MAX(CASE WHEN s.completed = 1 THEN s.total_questions ELSE NULL END) as best_total
        FROM videos v
        LEFT JOIN questions q ON v.video_id = q.video_id
        LEFT JOIN sessions s ON v.video_id = s.video_id
        GROUP BY v.video_id
        ORDER BY v.date_added DESC
    ''').fetchall()
```

This pulls three tables together in one query. It gets each video's details from `videos`, counts how many questions exist from `questions`, and finds the best completed session score from `sessions`. The `LEFT JOIN` is important here -- I need `LEFT` rather than a regular `JOIN` because a video might not have any questions yet, and it might not have any sessions yet. A regular `JOIN` would exclude those videos entirely, meaning newly added videos would vanish from the list. That was actually a bug I hit -- my first version used `JOIN` and videos disappeared from the home page the moment I added them, because they had zero questions and zero sessions. Switching to `LEFT JOIN` fixed it.

The `CASE WHEN s.completed = 1` part only looks at finished sessions. Without it, incomplete sessions (where someone closed the browser halfway through) would show up with `NULL` scores and mess up the display.

I'll be honest, this query took me a few tries to get right. My first attempt was three separate queries -- one for videos, one for question counts, one for best scores -- and then combining them in Python. It worked, but it felt clunky and slow. Combining them into one query with JOINs is what we covered in class, and it's much cleaner once you get the syntax right.

### The Home Page Template

The template matches the wireframe from 2.4 pretty closely. The URL input sits at the top as the main call to action, and the video list appears below it:

```html
{% extends "base.html" %}

{% block title %}ActiveRevise - Home{% endblock %}

{% block content %}
<div class="container">
    <section class="hero">
        <h1>Paste a YouTube video URL to start an active revision session</h1>
        <form method="POST" class="url-form">
            <input type="text" name="url"
                   placeholder="https://www.youtube.com/watch?v=..."
                   value="{{ request.form.get('url', '') }}" autofocus>
            <button type="submit">Go</button>
        </form>
        {% if error %}
        <p class="error-message">{{ error }}</p>
        {% endif %}
    </section>
```

One small thing I'm happy with -- `value="{{ request.form.get('url', '') }}"` preserves whatever the student typed if there's a validation error. Without this, if you paste a Vimeo link and get an error, the input field would go blank and you'd have to paste again. It's a tiny detail but it makes the experience less frustrating.

The video list section uses a loop to render each video as a card:

```html
    {% if videos %}
    <section class="video-list">
        <h2>Your Videos</h2>
        {% for video in videos %}
        <div class="video-card">
            <div class="video-info">
                <h3>{{ video['title'] }}</h3>
                <p class="channel">{{ video['channel_name'] }}</p>
                {% if video['question_count'] > 0 %}
                <p class="question-count">{{ video['question_count'] }} question{{ 's' if video['question_count'] != 1 else '' }}</p>
                {% else %}
                <p class="question-count no-questions">No questions yet</p>
                {% endif %}
                {% if video['best_score'] is not none %}
                <p class="score">Best: {{ video['best_score'] }}/{{ video['best_total'] }}
                    ({{ ((video['best_score'] / video['best_total']) * 100) | round | int }}%)</p>
                {% else %}
                <p class="score not-attempted">Not attempted</p>
                {% endif %}
            </div>
            <div class="video-actions">
                {% if video['question_count'] > 0 %}
                <a href="{{ url_for('watch', video_id=video['video_id']) }}" class="btn btn-primary">Watch</a>
                {% endif %}
                <a href="{{ url_for('create', video_id=video['video_id']) }}" class="btn btn-secondary">Add Qs</a>
            </div>
        </div>
        {% endfor %}
    </section>
    {% endif %}
```

The conditional logic handles three different states for each video. If it has questions and a completed session, you see the question count and best score with a "Watch" button. If it has questions but hasn't been attempted, you see "Not attempted" in italics. If it has no questions at all, the "Watch" button disappears entirely -- you can only add questions. This prevents students from starting a session with zero checkpoints, which would be pointless. The `'s' if video['question_count'] != 1 else ''` bit just handles the plural -- "1 question" vs "5 questions". Small thing but it bugs me when software gets plurals wrong.

### Styling

I won't go through all the CSS, but the key decisions were about keeping things minimal. The comment at the top of my stylesheet says it all:

```css
/* Keeping it clean and minimal -- Jordan made it clear that
   anything resembling "educational software" gets abandoned */
```

The video cards use flexbox to put the info on the left and the action buttons on the right, with a white background and subtle shadow to separate them from the page. The colour scheme is mostly grey with a red accent (`#e94560`) for the primary actions and the logo. I deliberately avoided the bright greens and blues that most educational tools use -- it should feel more like a utility than a classroom tool.

### Problems I Hit

**The LEFT JOIN bug.** As I mentioned above, my first version of the video list query used regular `JOIN` instead of `LEFT JOIN`. The result was that newly added videos completely vanished from the home page because they had no matching rows in the `questions` or `sessions` tables. I only caught it because I added a test video and it didn't show up. The fix was simple once I understood why -- `LEFT JOIN` keeps the left table's rows even when there's no match on the right, filling in `NULL` for the missing columns. But it took me a while to figure out why the video was disappearing in the first place, because the INSERT was working fine (I could see it in the database when I checked directly).

**yt-dlp crashing the app.** My original `get_video_title` function didn't have a try/except. It worked fine with normal public videos, but when I tested with a broken YouTube ID (just random characters), yt-dlp threw an exception and Flask returned a 500 error page. The fix was wrapping the whole thing in a try/except and returning `None, None` on failure. Then in the route, I check for `None` and fall back to "Untitled Video" / "Unknown Channel". Not ideal -- the student won't see the real title -- but at least the app doesn't crash.

**The regex only handling one URL format.** I wrote about this above, but to summarise: version one of `extract_youtube_id` only matched `youtube.com/watch?v=`, which failed on `youtu.be/` short links. I discovered this when I tested T10 from my test plan. Adding the second and third regex patterns fixed it. I should have thought about this from the start since I listed both formats in the validation rules in 2.5, but I forgot when I actually started coding.

### Testing

I ran the Phase 1 tests for this stage from Section 2.6:

- **T09** (valid YouTube URL): Pasted a full `youtube.com/watch?v=` URL. The video was saved to the database with the correct `youtube_id`, `title`, and `channel_name`, and I was redirected to the create page. Passed.
- **T11** (non-YouTube URL): Pasted `https://www.vimeo.com/123456789`. The error message "Please enter a valid YouTube URL." appeared and no row was added to the database. Passed.
- **T10** (youtu.be format): Pasted a `youtu.be/` short link. The system extracted the same 11-character ID and redirected correctly. This one failed initially (because of the regex issue above) but passed after I added the second pattern.
- **T28** (SQL injection): Typed `'; DROP TABLE videos; --` into the URL field. It was treated as an invalid URL since it doesn't match any YouTube pattern, so the error message appeared. The `videos` table was completely unaffected. The parameterised queries would have stopped it even if the regex hadn't caught it first, but it's nice that the validation filters it out before it even gets near the database.

I also manually checked the database after each test to make sure the right rows were there (or weren't there, for the error cases). Everything looked correct.

With the home page working and videos being saved properly, the next step is building the question creation page at `/create/<video_id>` -- where students add checkpoint questions to their videos before starting a session.
