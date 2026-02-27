## 3.4 Video Playback and Checkpoint Synchronisation

This is the core of the whole system -- the video player page that pauses the video at checkpoints and shows questions. It includes the `/watch/<video_id>` route, the `/api/checkpoints/<video_id>` endpoint that serves question data as JSON, and the JavaScript checkpoint algorithm that runs in the browser.

The checkpoint synchronisation algorithm comes directly from the pseudocode in Design 2.3. The pre-loading approach (fetching all checkpoint data on page load rather than per-checkpoint) was decided in 2.1, and the AJAX communication pattern was justified there too -- normal page loads would destroy the YouTube player state.

The Flask side is straightforward -- the `/watch/` route creates a new session and renders the template, and `/api/checkpoints/` returns all questions as JSON. The interesting bit is the JavaScript.

First, the YouTube IFrame API loads and creates the player. Then once the player is ready, I fetch all checkpoint data from Flask:

```javascript
function onPlayerReady(event) {
    fetch(`/api/checkpoints/${VIDEO_ID}`)
        .then(response => response.json())
        .then(data => {
            checkpoints = data;
            buildCheckpointTimeline();
            // Start checking every 500ms
            checkInterval = setInterval(checkForCheckpoint, 500);
        });
}
```

The checkpoint data arrives already sorted by `timestamp_seconds` because of the `ORDER BY` in the SQL query. This is important because the algorithm relies on that ordering.

Now here's the specification algorithm -- the bit that actually makes the video pause. Back in 2.3, I designed this as a linear search through an ordered array, using a cursor (`nextCheckpointIndex`) that moves forward one step at a time. Here's the pseudocode from the design alongside what I actually wrote:

**Design pseudocode (from 2.3):**
```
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
```

**Actual JavaScript:**
```javascript
function checkForCheckpoint() {
    if (nextCheckpointIndex >= checkpoints.length) {
        clearInterval(checkInterval);
        return;
    }

    const currentTime = player.getCurrentTime();
    const nextCheckpoint = checkpoints[nextCheckpointIndex];

    // Using >= not == because the timer might skip the exact second
    if (currentTime >= nextCheckpoint.timestamp_seconds) {
        player.pauseVideo();
        showQuestion(nextCheckpoint);
        // DON'T increment here -- that happens when Continue is clicked
    }
}
```

The real code is almost identical to the pseudocode, with one important difference. In my original design, I incremented `nextCheckpointIndex` right after showing the question. But in the actual implementation, I moved the increment to the Continue button handler instead. The reason is that if I increment immediately, and the student somehow triggers the check again before clicking Continue (maybe the `setInterval` fires one more time), the index would already be past this checkpoint and the question could get skipped. By only incrementing when Continue is clicked, I'm sure each checkpoint gets answered exactly once.

The `clearInterval(checkInterval)` at the top stops the 500ms polling entirely once all checkpoints are done. Without it, the timer would keep firing every half second for the rest of the video, checking a condition that can never be true.

This is basically linear search -- going through an ordered list one item at a time, which is one of the standard algorithms we learned about in class. The `nextCheckpointIndex` variable acts as a cursor that only moves forward.

To see how this works in practice, say the video has three checkpoints at 30s, 90s, and 150s. The `nextCheckpointIndex` starts at 0, pointing at the 30s checkpoint.

The timer fires every 500ms. At 29.5 seconds: `currentTime` (29.5) is less than `checkpoints[0].timestamp_seconds` (30), so nothing happens. At 30.3 seconds: 30.3 >= 30, so the video pauses and the question appears. The student answers, clicks Continue, and `nextCheckpointIndex` increments to 1 -- now pointing at the 90s checkpoint.

The video resumes. For the next 60 seconds, every 500ms check compares the current time against 90. Each check is O(1) -- just one comparison, not a scan through all checkpoints. When the time hits 90.1, the second question triggers. Same process. After the third checkpoint at 150s, `nextCheckpointIndex` hits 3, which equals `checkpoints.length`, so `clearInterval` stops the timer entirely.

Over the whole session, each checkpoint gets checked and triggered exactly once -- O(n) total where n is the number of checkpoints. For 5-10 checkpoints per video, the whole thing takes microseconds. This is why a more complex approach like binary search would have been pointless overhead here. I mentioned this in 2.3 when I considered and rejected binary search, and seeing the real numbers confirmed it.

The Continue button handler is where the cursor advances and, if all checkpoints are done, triggers session completion:

```javascript
document.getElementById('continue-btn').addEventListener('click', () => {
    document.getElementById('feedback-modal').style.display = 'none';
    markCheckpointComplete(nextCheckpointIndex);

    // Linear search cursor moving forward one step
    nextCheckpointIndex++;

    if (nextCheckpointIndex < checkpoints.length) {
        player.playVideo();
    } else {
        // All checkpoints done -- complete the session
        fetch('/api/complete-session', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ session_id: SESSION_ID })
        })
        .then(response => response.json())
        .then(data => {
            window.location.href = `/summary/${data.session_id}`;
        });
    }
});
```

I also added a visual timeline below the player with dots for each checkpoint that fill green as you complete them -- it's just DOM manipulation, nothing algorithmically interesting, but it gives the student a sense of progress.

The `/api/checkpoints/` endpoint also shuffles MCQ options before sending them to the browser and removes the correct answer from the JSON response -- I'll explain both of those when I get to the anti-gaming measures in Sprint 3.

[Screenshot: The video player page with a question pop-up appearing over the paused video, showing the checkpoint timeline dots below the player]

[Screenshot: The feedback pop-up after answering correctly, showing the green "Correct!" message and Continue button]

### Iteration

The `>=` vs `==` issue from the design turned out to be exactly as important as I expected. When I first tested with `==`, the checkpoint at 45 seconds never triggered because the check fired at 44.8 and then 45.3, skipping 45.0. Switching to `>=` fixed it immediately. This was something I'd already planned for in the design, so it wasn't a surprise, but it was good to confirm it actually mattered in practice.

I also had to figure out how to pass data from Flask to JavaScript. The watch template uses a `<script>` block to set global variables that `player.js` reads:

```html
<script>
    const SESSION_ID = {{ session_id }};
    const YOUTUBE_ID = "{{ video.youtube_id }}";
    const VIDEO_ID = {{ video.video_id }};
</script>
```

This felt a bit hacky compared to passing everything through AJAX, but it avoids an extra round trip to the server and keeps things simple. The Jinja2 template inserts the values directly into the JavaScript.

### Testing

- **T12**: Loaded a known public YouTube video -- the IFrame player rendered, video played when I clicked play, title displayed above. Pass.
- **T01**: Created checkpoints at 10s, 30s, and 60s on a test video. Played the video and watched the timer in the browser console. The first checkpoint triggered at 10.4s (first tick after 10), the second at 30.2s, the third at 60.1s. All three questions appeared correctly, and each checkpoint dot turned green after I answered. After the third answer, clicking Continue redirected me to the summary page. Pass.
- **Timing verification**: I also checked the `/api/checkpoints/<video_id>` response directly in the browser by navigating to the URL. The JSON came back with all fields present and sorted by `timestamp_seconds` ascending. The `correct_answer` field was already being stripped out at this point (anti-gaming from Sprint 3), so I verified the checkpoint data was otherwise complete.
- **`>=` confirmation**: To double-check the `>=` logic, I set a checkpoint at exactly 10s and watched the console logs. The check at 9.8s didn't trigger, the check at 10.3s did. If I'd used `==`, the 10.3 would have been missed.

The video player was working and pausing at the right moments. Next I needed the answer submission to actually do something when the student clicks Submit.
