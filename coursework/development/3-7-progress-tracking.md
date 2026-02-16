## 3.7 Progress Tracking

### What I Built

This stage adds the `/progress` page that shows how the student is doing across all their sessions, grouped by video. Videos are sorted weakest-first so the ones that need the most work appear at the top.

### How It Connects to the Design

I based the grouping logic on the `getProgressData` pseudocode from 2.3. The weakest-first sorting was a deliberate UX decision from the design -- students should immediately see where they need to improve rather than having to scroll past things they're already good at. The progress page layout follows the wireframe from 2.4, with colour-coded indicators for each video.

### Key Implementation

The progress data is built using a Python dictionary -- basically a hash table, which we covered in data structures. I use `video_id` as the key to group sessions by video, so looking up and updating a video's stats is O(1) per session:

```python
video_progress = {}

for session in sessions:
    video_id = session['video_id']

    if video_id not in video_progress:
        video_progress[video_id] = {
            'title': session['title'],
            'video_id': video_id,
            'attempts': 0,
            'best_score': 0,
            'best_percentage': 0,
            'latest_score': 0,
            'latest_percentage': 0
        }

    video_progress[video_id]['attempts'] += 1
    percentage = round((session['score'] / session['total_questions']) * 100)

    # First one we see is the latest (query ordered by start_time DESC)
    if video_progress[video_id]['attempts'] == 1:
        video_progress[video_id]['latest_percentage'] = percentage

    # Track the best score
    if percentage > video_progress[video_id]['best_percentage']:
        video_progress[video_id]['best_percentage'] = percentage
```

The SQL query is ordered by `start_time DESC`, which means the first session I see for each video is the most recent one. That's how I identify the "latest" score -- it's the first one where `attempts == 1` for that video. This trick avoids needing a separate query for the latest session.

The final sort puts weakest videos first:

```python
progress_list = sorted(video_progress.values(), key=lambda x: x['best_percentage'])
```

As I said in 2.3, I wasn't going to hand-code a sorting algorithm for a handful of videos when Python has `sorted()` built in. The specification algorithm is the linear search in the checkpoint system -- using built-in tools for everything else is just common sense.

In the template, each video gets a colour-coded indicator based on the best percentage:

```html
{% if video.best_percentage < 50 %}
    <p class="progress-indicator needs-work">Needs Work</p>
{% elif video.best_percentage < 80 %}
    <p class="progress-indicator getting-there">Getting There</p>
{% else %}
    <p class="progress-indicator strong">Strong</p>
{% endif %}
```

The thresholds (50% and 80%) are arbitrary but felt reasonable -- below 50% clearly needs revision, above 80% is solid.

[Screenshot: The progress page showing two videos -- one marked "Needs Work" in red (40%) and one marked "Getting There" in orange (67%), with session counts and best/latest scores]

### Iteration / Debugging

I initially had the sort going in the wrong direction -- `sorted()` defaults to ascending, which is what I wanted (weakest first), but I'd accidentally added `reverse=True` out of habit. The progress page was showing the strongest videos at the top, which defeated the whole purpose. Quick fix once I noticed, but it was a good reminder to actually check the output instead of assuming it works.

I also had to handle the empty state -- when there are no completed sessions at all, the progress page needs to show a helpful message instead of an empty list. The template checks `{% if not progress_data %}` and shows a link back to the home page.

### Testing

- **T16**: Completed the same video 3 times with scores 1/3, 3/3, and 2/3. Progress page showed: Sessions: 3, Best: 3/3 (100%), Latest: 2/3 (67%). Pass.
- **T17**: Completed sessions for two different videos with different scores. The weaker one appeared above the stronger one. Pass.

With progress tracking done, all the features from the Design were implemented. The last stage was testing across browsers and fixing any issues that came up.
