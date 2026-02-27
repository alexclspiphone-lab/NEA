## 3.8 Testing and Polish

This final stage wasn't about adding new features -- it was about going back through everything, running the full test plan from 2.6, and fixing the bugs I found. I also tested the full session flow in both Chrome and Firefox to cover SC12.

### Bugs Found and Fixed

**Bug 1: Database connection leaks**

Going back through my code, I found several places where database connections weren't being closed in error paths. For example, if a video wasn't found in the `/watch/` route, I'd return a 404 but forget to close the connection first:

```python
# Before fix:
cursor.execute('SELECT * FROM videos WHERE video_id = ?', (video_id,))
video = cursor.fetchone()
if not video:
    return 'Video not found', 404  # connection never closed!

# After fix:
if not video:
    conn.close()
    return 'Video not found', 404
```

I went through every route and made sure every code path -- including error paths and early returns -- closes the connection. SQLite is fairly forgiving about this in development (it'll clean up when the process exits), but it's still bad practice to leave connections dangling.

**Bug 2: Database initialisation with `flask run`**

As I mentioned in 3.1, my original `init_db()` call was only inside `if __name__ == '__main__'`, which doesn't execute when using `flask run`. The fix was the `@app.before_request` hook with a flag:

```python
_db_initialised = False

@app.before_request
def ensure_db():
    global _db_initialised
    if not _db_initialised:
        init_db()
        _db_initialised = True
```

The `_db_initialised` flag makes sure it only runs once, not on every single request. I used a global variable for this because Flask doesn't have a built-in "run once on startup" hook that works with both `python app.py` and `flask run`.

**Bug 3: Overlay not dismissing on fast double-click of Continue**

This one only showed up during the full end-to-end test. If I clicked the Continue button very quickly twice in a row (before the overlay had fully hidden), the `nextCheckpointIndex` would increment twice, skipping a checkpoint entirely. The second click would fire the event handler again because the overlay was still technically visible for a split second. I fixed this by adding a guard:

```javascript
document.getElementById('continue-btn').addEventListener('click', function() {
    var overlay = document.getElementById('question-overlay');
    if (overlay.style.display === 'none') return;  // already dismissed
    overlay.style.display = 'none';
    // ... rest of the handler
});
```

It's a small edge case but it would have been really confusing for a student if a question just got silently skipped. I only caught it because I was clicking through the session quickly during testing rather than actually reading the questions.

### Cross-Browser Testing

I ran through the full session flow in both Chrome and Firefox:

1. Added a video via the home page
2. Created two questions (one short-answer, one MCQ)
3. Started a session and answered both questions
4. Checked the summary page
5. Checked the progress page

Both browsers rendered everything correctly. The YouTube IFrame API worked in both. The AJAX calls for answer submission and session completion went through without issues. The only visual difference I noticed was that Firefox renders form inputs with a slightly different border style -- thinner and more grey compared to Chrome's default. It didn't affect functionality at all.

I kept the CSS minimal and functional for the MVP -- form styling, video cards, error messages, and progress indicators. The visual design wasn't the focus for Sprint 1.

[Screenshot: The app running in Chrome showing the home page with two videos added]

[Screenshot: The same page in Firefox for comparison]

### Testing

- **T25** (Chrome full session): Added a video, created 2 questions, completed a session, checked summary and progress. All pages rendered, checkpoints triggered at the right times, AJAX worked, summary showed the correct score breakdown, progress showed the video with the right stats. No JavaScript errors in the console. Pass.
- **T26** (Firefox full session): Repeated the exact same steps. Identical behaviour to Chrome -- same checkpoints, same feedback, same summary. The form inputs looked slightly different but everything functioned the same. Pass.
- **T28** (SQL injection): On the home page, typed `'; DROP TABLE videos; --` into the URL field. The regex didn't match any YouTube pattern, so it showed "Invalid YouTube URL". Database completely unaffected -- I checked with DB Browser and all tables and data were still there. The parameterised queries would have stopped it anyway, but the regex validation caught it before it even got that far. Pass.

### Sprint 1 Reflection

At this point, all eight features from the Analysis are implemented and the full session loop works end to end. The MVP is complete -- a student can add a YouTube video, create checkpoint questions, watch the video with forced engagement moments, get immediate feedback, see their session summary, and track progress over time. The system addresses the passive consumption problem I identified in the Analysis by making it impossible to just watch without engaging.

The biggest technical challenges were the checkpoint synchronisation algorithm (getting the `>=` timing right and moving the index increment to the Continue handler) and the normalisation function (handling edge cases without over-engineering it). The biggest structural challenge was database connection management -- making sure every code path closes its connection, which isn't something you think about until you've leaked a few.
