## 3.8 Cross-Browser Testing and Polish

With all the features built and working individually in Chrome, this final stage was about making sure everything works properly across browsers, tidying up any rough edges, and running the remaining tests from my test plan in 2.6. There's no new functionality here -- it's more about checking that what I already built holds together when someone other than me tries to use it.

### Browser Compatibility -- CSS Foundations

Before I started testing in Firefox, I wanted to make sure the CSS was set up in a way that would behave consistently. Two things in my stylesheet were specifically there for this reason. The first is the universal box-sizing reset at the top:

```css
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}
```

Without `box-sizing: border-box`, padding gets added on top of the width you set, so a 100% width input with padding would overflow its container. Different browsers have slightly different default padding on form elements, so this rule means I don't have to think about it -- padding is always included inside the element's width.

The second is the font stack:

```css
body {
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
}
```

This is the system font approach -- it picks whatever the operating system's default UI font is. `-apple-system` is for Safari on macOS, `BlinkMacSystemFont` is for Chrome on macOS, `Segoe UI` is for Windows, and `Roboto` is for Android/ChromeOS. This means the app looks native on whatever device it's running on, and I don't have to load any external font files. I thought about using Google Fonts, but that would add an extra network request and Jordan's Chromebook doesn't always have the fastest connection.

I also made sure `base.html` had the viewport meta tag:

```html
<meta name="viewport" content="width=device-width, initial-scale=1.0">
```

This is needed so mobile and tablet browsers don't zoom out to show a desktop-sized page. Without it, the layout would render at something like 980px wide and then shrink everything down to fit the screen, making all the text tiny.

### The Overlay Background -- A Firefox Gotcha

The question overlay on the watch page dims the video behind it when a checkpoint fires. My first version used `backdrop-filter: blur(4px)` combined with a semi-transparent background to get a frosted-glass effect:

```css
/* My original version -- looked great in Chrome */
.overlay {
    background: rgba(0, 0, 0, 0.5);
    backdrop-filter: blur(4px);
}
```

In Chrome this looked really nice. But when I tested in Firefox, the blur wasn't showing at all -- it just had the semi-transparent black background without any blur. I looked it up and `backdrop-filter` has inconsistent support across browsers, especially older versions. Rather than adding browser prefixes and hoping for the best, I just bumped the background opacity up so it still dims the video properly without relying on blur:

```css
.overlay {
    background: rgba(0, 0, 0, 0.75);
}
```

It's not as fancy, but it works identically in both browsers. I'd rather have something that looks the same everywhere than something that looks amazing in one browser and broken in another.

### YouTube API Script Loading

One thing I caught during testing was a race condition with the YouTube IFrame API. Back in Stage 4, my initial attempt put the API `<script>` tag in the HTML `<head>`, but `onYouTubeIframeAPIReady` would sometimes fire before the DOM had fully loaded -- meaning the `#player` div didn't exist yet and the player creation would silently fail. The fix was to load the API script dynamically from inside `player.js`, which only runs after the page content has loaded:

```javascript
function loadYouTubeAPI() {
    var tag = document.createElement('script');
    tag.src = "https://www.youtube.com/iframe_api";
    var firstScriptTag = document.getElementsByTagName('script')[0];
    firstScriptTag.parentNode.insertBefore(tag, firstScriptTag);
}
```

Because `player.js` is included at the bottom of the `watch.html` template (inside the `{% block scripts %}` block, which comes after `</main>`), the DOM is already there by the time this runs. The API loads, calls `onYouTubeIframeAPIReady`, and the player div exists -- no race condition.

### Responsive Video Embedding

The player div uses `aspect-ratio: 16/9` to maintain the right proportions as the page width changes:

```css
#player {
    width: 100%;
    aspect-ratio: 16/9;
}
```

This means on a narrow Chromebook screen the video shrinks proportionally instead of getting cropped or squashed. I tested this by resizing the browser window to different widths and checking the video stayed the right shape.

### Usability Test (T27)

For T27, I asked a friend to try the tool without me explaining anything. I gave them six tasks: add a YouTube video, create a question, start a session, answer the question, view the summary, and find the progress page. They managed all six using the on-screen labels -- the "Go" button on the URL form, "Save Question" on the create page, "Watch" to start a session, "Submit Answer" and "Continue Watching" during playback, and the "Progress" link in the nav bar.

The one bit of feedback they gave was that "Add Qs" on the home page video cards wasn't immediately obvious -- they had to think for a second about what "Qs" meant. I considered changing it to "Add Questions" but the button would get quite wide and push the layout. I decided to leave it as is -- it's a minor thing and once you realise what it means it's fine. But it's an honest limitation of the interface.

### SQL Injection Test (T28)

This was the test Mr. Chen was most interested in. I typed `'; DROP TABLE videos; --` into the URL field on the home page and clicked Go. The system treated it as an invalid URL (because `extract_youtube_id()` couldn't find an 11-character video ID in that string) and showed "Please enter a valid YouTube URL." The database was completely unaffected -- all my videos and questions were still there.

This works because every single SQL query in the app uses parameterised queries with `?` placeholders. The input never gets concatenated into the SQL string directly. Even if the URL validation somehow let it through, the parameterised query would treat the entire string as a data value, not as SQL commands. I checked this by looking at every `db.execute()` call in `app.py` and confirming none of them use string formatting or f-strings to build queries.

### Testing

I ran through the final batch of tests from 2.6:

- **T25 (Chrome full session):** Added a video, created two questions, started a session, answered both, viewed the summary, checked the progress page. All pages rendered correctly, the YouTube player loaded, checkpoints triggered, AJAX calls worked, and there were no errors in the console. Passed.
- **T26 (Firefox full session):** Repeated the exact same steps in Firefox. Everything looked and behaved the same as Chrome, apart from the overlay opacity change I mentioned above (which I'd already fixed). Passed.
- **T27 (Usability):** Described above. All six tasks completed without instructions. Passed, with the "Add Qs" note.
- **T28 (SQL injection):** Described above. Parameterised queries blocked it completely. Passed.
- **T24 (10+ checkpoints):** Created a video with 10 questions at 10-second intervals. All 10 loaded via the `/api/checkpoints/` endpoint and the first pop-up appeared within about a second of the video reaching 10s. The pre-loading approach from 2.1 means there's no server round-trip at checkpoint time. Passed.

### Stage Reflection

That wraps up the development. Looking back, the iterative approach from 2.6 genuinely helped -- testing each feature as I built it meant I caught bugs early (like the LEFT JOIN issue in Stage 2 or the substring-vs-list bug in Stage 3) instead of having a massive pile of problems at the end. The biggest lesson was probably that the gap between what a design says and what the code actually needs to do is always bigger than you expect. Things like `getCurrentTime()` returning floats, `sqlite3.Row` being read-only, and `backdrop-filter` not working in Firefox -- none of those were in my design, but they all had to be dealt with. The code works, the tests pass, and someone who's never seen it before can use it. I'm happy with where it ended up.
