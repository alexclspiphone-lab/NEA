## 3.7 Progress Tracking

The progress page needs to show how the student is doing across all their sessions, grouped by video, with videos sorted weakest-first so the ones that need the most work appear at the top. I based the grouping logic on the `getProgressData` pseudocode from 2.3, and the page layout follows the wireframe from 2.4.

The `get_progress_data()` function is doing more work than it looks. The SQL query gets all completed sessions ordered by `start_time DESC` (newest first), then I loop through them building up a dictionary keyed by `video_id`.

I use a dictionary -- basically a hash table, which we covered in data structures -- because I need to group sessions by video and update each video's stats as I go. Looking up a video by its ID in a dictionary is O(1), which matters because I'm doing it for every session in the loop. If I'd used a list instead, I'd have to scan through the whole list each time to find the matching video -- O(n) per session, which adds up.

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

Let me trace through an example. Say there are 3 completed sessions in the database, newest first:

- Session A: "Monopoly video" (video_id=2), score 3/5 = 60%
- Session B: "Supply & Demand video" (video_id=1), score 2/3 = 67%
- Session C: "Monopoly video" (video_id=2), score 4/5 = 80%

**Iteration 1** (Session A): video_id=2 isn't in the dictionary yet, so I create an entry. This is the first session for this video (`attempts == 1`), so 60% becomes the latest percentage. Best percentage is 60%.

**Iteration 2** (Session B): video_id=1 is new, so another entry. `attempts == 1`, so 67% is both latest and best.

**Iteration 3** (Session C): video_id=2 already exists -- the dictionary lookup is O(1). `attempts` goes to 2. 80% > 60% (current best), so best updates to 80%. But the latest stays at 60% because the latest is the first session we saw, which is the newest one.

After the loop, the dictionary has two entries. Then `sorted()` with `key=lambda x: x['best_percentage']` sorts them weakest-first: Supply & Demand (67%) appears above Monopoly (80%).

```python
progress_list = sorted(video_progress.values(), key=lambda x: x['best_percentage'])
```

The whole thing runs in O(n) where n is the number of sessions -- one pass through the loop, with O(1) dictionary operations each time. The sort at the end is O(v log v) where v is the number of unique videos, but with a handful of videos that's negligible.

The key data structure decision here is the dictionary vs a list. With a list, finding the right video entry would mean scanning all entries each time -- O(v) per session instead of O(1). With 30 sessions and 5 videos, that's 150 lookups vs 30. Not a huge difference at this scale, but it shows why hash tables are useful for grouping operations.

As I said in 2.3, I wasn't going to hand-code a sorting algorithm for a handful of videos when Python has `sorted()` built in. The specification algorithm is the linear search in the checkpoint system -- using built-in tools for everything else is just common sense.

The template applies colour-coded badges based on the percentage -- below 50% gets one label, 50-80% another, above 80% another. The thresholds are arbitrary but felt reasonable.

[Screenshot: The progress page showing two videos -- one marked "Needs Work" in red (40%) and one marked "Getting There" in orange (67%), with session counts and best/latest scores]

### Iteration

I initially had the sort going in the wrong direction -- `sorted()` defaults to ascending, which is what I wanted (weakest first), but I'd accidentally added `reverse=True` out of habit. The progress page was showing the strongest videos at the top, which defeated the whole purpose. Quick fix once I noticed, but it was a good reminder to actually check the output instead of assuming it works.

I also had to handle the empty state -- when there are no completed sessions at all, the progress page needs to show a helpful message instead of an empty list. The template checks `{% if not progress_data %}` and shows a link back to the home page.

### Testing

- **T16**: Completed the same video 3 times with scores 1/3, 3/3, and 2/3. Progress page showed: Sessions: 3, Best: 3/3 (100%), Latest: 2/3 (67%). The latest percentage was from the most recent session (2/3) and the best was from the second session (3/3). I verified this by checking the `sessions` table ordering. Pass.
- **T17**: Completed sessions for two different videos -- Video A with best score 80%, Video B with best score 40%. Video B (40%) appeared above Video A (80%) on the progress page. Confirmed the weakest-first sorting is working. Pass.
- **Empty state**: Visited `/progress` before completing any sessions. Got a message saying "No completed sessions yet" with a link back to the home page. No crash. Pass.
- **Dictionary grouping**: After completing 5 sessions across 2 videos, I checked the progress page showed exactly 2 cards (not 5). The sessions were correctly grouped by video_id. Pass.

With progress tracking done, all the features from the Design were implemented. The last stage was testing across browsers and fixing any issues that came up.
