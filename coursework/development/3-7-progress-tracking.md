## 3.7 Progress Tracking

With sessions completing properly and the summary page showing per-question breakdowns, the last major feature was the progress dashboard. This is the `/progress` route from my route structure in 2.1 -- the page where you can see all your completed sessions grouped by video, sorted so the ones you're weakest on show up first. The whole point, as I described in the wireframe in 2.4, is to close the improvement loop: you see a weak score, you hit "Watch Again", you retry and get better.

### The SQL Query -- Pulling Completed Sessions

The first thing the route does is grab every completed session along with its video title. This is the JOIN query I designed back in 2.2 -- connecting the `sessions` table to `videos` so I can display titles instead of just video IDs:

```python
@app.route('/progress')
def progress():
    db = get_db()

    # Get all completed sessions grouped by video
    sessions = db.execute(
        '''SELECT s.score, s.total_questions, s.start_time,
                  v.title, v.video_id, v.youtube_id
           FROM sessions s
           JOIN videos v ON s.video_id = v.video_id
           WHERE s.completed = 1
           ORDER BY s.start_time DESC'''
    ).fetchall()
```

The `WHERE s.completed = 1` filters out any sessions that were started but never finished (like if someone closed the browser halfway through). The `ORDER BY s.start_time DESC` is important -- it means the most recent session for each video comes first in the results. I use that ordering later to figure out which score is the "latest" one.

### Building the Progress Dictionary

This is the bit I'm most pleased with, because it's a direct translation of the pseudocode I wrote in 2.3. The idea is to loop through all the sessions and group them by `video_id` using a Python dictionary. In class we covered how Python dictionaries are actually hash tables underneath -- looking up a key like `video_progress[vid]` is O(1), meaning it's basically instant regardless of how many videos are in there. For my project that probably doesn't matter much (a student might have 10-20 videos at most), but it's the right data structure for key-based lookups.

Here's the aggregation loop:

```python
    # Build progress data using a dictionary -- keyed by video_id
    # Python dicts are hash tables underneath, so looking up by
    # video_id is O(1) -- covered this in class with Mr. Chen
    video_progress = {}

    for session in sessions:
        vid = session['video_id']
        if vid not in video_progress:
            video_progress[vid] = {
                'title': session['title'],
                'video_id': vid,
                'youtube_id': session['youtube_id'],
                'attempts': 0,
                'best_percentage': 0,
                'latest_percentage': 0
            }

        total = session['total_questions']
        score = session['score'] if session['score'] else 0
        percentage = round((score / total) * 100) if total > 0 else 0

        video_progress[vid]['attempts'] += 1

        # First one we see is the latest (query ordered by start_time DESC)
        if video_progress[vid]['attempts'] == 1:
            video_progress[vid]['latest_percentage'] = percentage

        if percentage > video_progress[vid]['best_percentage']:
            video_progress[vid]['best_percentage'] = percentage
```

Comparing this to the pseudocode in 2.3, it's almost line-for-line the same. The `if vid not in video_progress` check creates a new entry in the dictionary the first time we encounter a video. After that, every session for the same video just updates the existing entry -- incrementing `attempts`, checking if this score is the new best, and so on.

The "latest percentage" logic relies on the query being ordered by `start_time DESC`. Because the most recent session comes first, when `attempts` hits 1 (meaning we've just seen the first session for this video), that's the latest one. I store its percentage and then never overwrite it -- all subsequent sessions for the same video are older.

The `if total > 0 else 0` guard on the percentage calculation is there because, in theory, a session could have `total_questions = 0` if all questions were deleted from the video after the session had already started. That would cause a division by zero. It's unlikely, but I'd rather have a 0% than a crash.

### Sorting Weakest-First

After building the dictionary, I need to turn it into a sorted list for the template. Back in 2.3, I said I wasn't going to hand-code a sorting algorithm for a handful of videos when Python has `sorted()` built in -- here's that decision in practice:

```python
    # Sort weakest-first so videos that need work show up at the top
    progress_list = sorted(video_progress.values(),
                           key=lambda x: x['best_percentage'])

    db.close()
    return render_template('progress.html', progress=progress_list)
```

The `key=lambda x: x['best_percentage']` tells Python to sort by the `best_percentage` field of each dictionary entry. `sorted()` returns a new list in ascending order by default, which is exactly what I want -- the lowest (weakest) scores appear first. I had to double-check this because most examples I've seen of sorting scores use descending order for leaderboards and things like that. But here ascending makes sense because the videos you need to work on most should be at the top.

### The Template -- Progress Cards with Colour-Coded Bars

The template follows the wireframe from 2.4 pretty closely. Each video gets a card showing the title, number of sessions, best and latest percentages, a progress bar, and a "Watch Again" button:

```html
{% if progress %}
<div class="progress-list">
    {% for video in progress %}
    <div class="progress-card">
        <div class="progress-info">
            <h3>{{ video['title'] }}</h3>
            <div class="progress-stats">
                <span>Sessions: {{ video['attempts'] }}</span>
                <span>Best: {{ video['best_percentage'] }}%</span>
                <span>Latest: {{ video['latest_percentage'] }}%</span>
            </div>
            <div class="progress-bar">
                <div class="progress-fill {% if video['best_percentage'] >= 70 %}good{% elif video['best_percentage'] >= 40 %}ok{% else %}poor{% endif %}"
                     style="width: {{ video['best_percentage'] }}%"></div>
            </div>
        </div>
        <div class="progress-actions">
            <a href="{{ url_for('watch', video_id=video['video_id']) }}"
               class="btn btn-primary">Watch Again</a>
        </div>
    </div>
    {% endfor %}
</div>
{% else %}
<div class="empty-state">
    <p>No completed sessions yet. <a href="{{ url_for('home') }}">Start watching</a> to track your progress.</p>
</div>
{% endif %}
```

The colour coding uses the same thresholds as the summary page: green for 70%+, amber for 40-69%, red for under 40%. I did this with a Jinja2 `if/elif/else` that picks a CSS class -- `.good`, `.ok`, or `.poor` -- which then maps to the green, amber, or red colours in my stylesheet. The progress bar width is set inline with `style="width: {{ video['best_percentage'] }}%"` so it fills proportionally.

The empty state at the bottom handles the case where someone visits `/progress` before completing any sessions. Rather than showing a blank page, it says "No completed sessions yet" with a link back to the home page. Small thing, but it stops the page from looking broken.

The "Watch Again" button on each card links to `/watch/<video_id>`, which starts a brand new session for that video. This is the improvement loop I talked about in 2.4 -- you see your weakest score, click Watch Again, answer the questions again, and hopefully do better.

### Problems I Hit

**1. The "latest percentage" logic was off by one**

My first version of the latest percentage check was:

```python
if video_progress[vid]['attempts'] == 0:
    video_progress[vid]['latest_percentage'] = percentage
```

I was checking `== 0` (before incrementing) instead of `== 1` (after incrementing). But the increment `video_progress[vid]['attempts'] += 1` happens before the check in my code. So by the time I checked `attempts`, it was already 1, not 0. The first session's percentage was never being captured as "latest" because the condition was never true. Every video just showed 0% for the latest score.

It took me a little while to spot because the `best_percentage` was still updating correctly (since that check uses `>` comparison, not equality). Once I moved the check to after the increment and changed the condition to `== 1`, it worked.

**2. Division by zero guard**

I didn't have the `if total > 0 else 0` guard initially. It worked fine during normal testing because every session I'd completed had questions. But then I thought about what would happen if someone somehow ended up with a session where `total_questions` was 0 -- maybe through a weird database state. Python would crash with a `ZeroDivisionError`. The fix was a one-line guard, same pattern I used in the summary route.

**3. Sorting direction confusion**

When I first wrote the `sorted()` call, I almost added `reverse=True` out of habit because I've seen scores sorted highest-first in most examples. Then I re-read my design in 2.3 where I specifically said "sort by weakest first so the videos that need work show up at the top." Ascending order (the default) was actually correct. I tested with two videos -- one at 40% and one at 80% -- and the 40% one showed up first, which is what I wanted.

### Testing

I ran T16 from my test plan -- completing the same test video three times with different scores to check the progress page shows the right stats. After three sessions with scores of 1/3, 3/3, and 2/3, the progress page showed: Sessions: 3, Best: 100%, Latest: 67%. That matched exactly what I expected -- the best score was from the second attempt (3/3 = 100%) and the latest was the third attempt (2/3 = 67%). Passed.

For T17, I completed sessions for two different videos -- one with a best score of around 80% and another with around 40%. The progress page showed the 40% video above the 80% one, confirming the weakest-first sort was working. Passed.

I also tested the empty state by navigating to `/progress` before completing any sessions. The "No completed sessions yet" message appeared with a link to the home page, rather than a blank list. Passed.

### Stage Reflection

The progress dashboard is working and completes the main feature loop -- students can now add videos, create questions, watch and answer, see their summary, and track their progress across multiple sessions with the weakest topics highlighted at the top. The dictionary-based aggregation from my design translated into Python almost exactly as planned. Next is Stage 8: cross-browser testing and polish to make sure everything holds together in Firefox as well as Chrome.
