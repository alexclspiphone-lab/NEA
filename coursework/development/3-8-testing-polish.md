## 3.8 Testing and Polish

### What I Built

This final stage wasn't about adding new features -- it was about going back through everything, running the full test plan from 2.6, fixing the bugs I found, and making sure the app works properly in both Chrome and Firefox.

### How It Connects to the Design

This covers Stage 8 of the iterative testing order in 2.6, plus the cross-browser tests T25 and T26 that verify SC12 (Chrome and Firefox compatibility).

### Key Issues Found and Fixed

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

As I mentioned in Stage 1, my original `init_db()` call was only inside `if __name__ == '__main__'`, which doesn't execute when using `flask run`. The fix was the `@app.before_request` hook with a flag:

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

This one only showed up during the full end-to-end test. If I clicked the Continue button very quickly twice in a row (before the overlay had fully hidden), the `nextCheckpointIndex` would increment twice, skipping a checkpoint entirely. The second click would fire the event handler again because the overlay was still technically visible for a split second. I fixed this by adding a guard at the top of the Continue handler that checks whether the overlay is already being hidden:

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

Both browsers rendered everything correctly. The YouTube IFrame API worked in both. The AJAX calls for answer submission and session completion went through without issues. I didn't find any layout differences that affected usability. The only visual difference I noticed was that Firefox renders form inputs with a slightly different border style -- thinner and more grey compared to Chrome's default. It didn't affect functionality at all, just looked marginally different.

### CSS and General Polish

I kept the styling minimal and functional. The `style.css` file handles the basic layout -- form styling, video cards on the home page, error message formatting, and the progress page colour indicators. I didn't spend a lot of time on making it look polished because the focus of this project is the checkpoint system and the learning mechanics, not the visual design.

The summary page has its own inline `<style>` block for the answer cards -- green borders for correct, red for incorrect, and a blue left-border on the feedback text. I probably should have put these in the main CSS file for consistency, but since these styles are only used on the summary page, moving them would add complexity without much benefit for the MVP. It's something I'd tidy up in a future sprint if I had time.

[Screenshot: The app running in Chrome showing the home page with two videos added]

[Screenshot: The same page in Firefox for comparison]

### Testing

- **T25** (Chrome full session): All pages rendered, checkpoints triggered, AJAX worked, summary and progress correct. Pass.
- **T26** (Firefox full session): Identical behaviour to Chrome. Pass.

### Stage Reflection

At this point, all eight features from the Analysis are implemented and the full session loop works end to end. The MVP is complete -- a student can add a YouTube video, create checkpoint questions, watch the video with forced engagement moments, get immediate feedback, see their session summary, and track progress over time. The system addresses the passive consumption problem I identified in the Analysis by making it impossible to just watch without engaging.
