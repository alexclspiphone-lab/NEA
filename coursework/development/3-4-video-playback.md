## 3.4 Video Playback and Checkpoint Synchronisation

### What I Built

This is the core of the whole system -- the video player page that pauses the video at checkpoints and shows questions. It includes the `/watch/<video_id>` route, the `/api/checkpoints/<video_id>` endpoint that serves question data as JSON, and the JavaScript checkpoint algorithm that runs in the browser.

### How It Connects to the Design

The checkpoint synchronisation algorithm comes directly from the pseudocode in Design 2.3. The pre-loading approach (fetching all checkpoint data on page load rather than per-checkpoint) was decided in 2.1, and the AJAX communication pattern was justified there too -- normal page loads would destroy the YouTube player state. The layout follows what I sketched in 2.4.

### Key Implementation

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

This is basically linear search -- going through an ordered list one item at a time, which is one of the standard algorithms we learned about in class. The `nextCheckpointIndex` variable acts as a cursor, and the `>=` comparison catches the checkpoint even if the 500ms timer doesn't land exactly on that second. Each call to `checkForCheckpoint()` only looks at one element (the next one in the sorted array), so it runs in constant time -- O(1) per tick. Over the full session, every checkpoint gets checked and triggered exactly once, making the total work O(n) where n is the number of checkpoints. For 5-10 checkpoints per video this is basically instant, which is why a more complex approach like binary search would have been pointless overhead here. I mentioned this in 2.3 when I considered and rejected binary search, and seeing the real numbers confirmed it.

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

I also added a visual timeline that shows dots for each checkpoint, filling them green as you complete them. The `buildCheckpointTimeline()` function creates a `div` for each checkpoint with a dot element and a timestamp label, all generated dynamically from the checkpoints array. It's a small thing but it gives the student a sense of progress through the video.

[Screenshot: The video player page with a question pop-up appearing over the paused video, showing the checkpoint timeline dots below the player]

[Screenshot: The feedback pop-up after answering correctly, showing the green "Correct!" message and Continue button]

### Iteration / Debugging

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
- **T01**: Created a checkpoint at 10 seconds, played the video, and confirmed it paused and showed the question at approximately 10 seconds (triggered on the first tick after the timestamp). Repeated for checkpoints at 45s, 120s, and 195s -- all triggered correctly within about half a second of their target time. Pass.
- I also manually checked that the checkpoint data from `/api/checkpoints/<video_id>` came back as properly sorted JSON with all fields present. It did.

The video player was working and pausing at the right moments. Next I needed the answer submission to actually do something when the student clicks Submit.
