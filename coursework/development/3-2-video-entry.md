## 3.2 Video Entry

### What I Built

This stage adds the home page where students paste a YouTube URL and the system extracts the video ID, fetches the title and channel name, saves it to the database, and redirects to the question creation page. It also shows a list of previously added videos with their best scores.

### How It Connects to the Design

This is the home page route I planned in 2.1 -- it handles both GET (show the page) and POST (process a URL). The URL validation uses the three regex patterns I planned, and the page layout follows the wireframe from 2.4 with the URL input at the top and video list below.

### Key Implementation

The trickiest part was the YouTube ID extraction. YouTube URLs come in at least three different formats, so I needed regex patterns for each:

```python
def extract_youtube_id(url):
    patterns = [
        r'youtube\.com/watch\?v=([a-zA-Z0-9_-]{11})',  # standard watch URL
        r'youtu\.be/([a-zA-Z0-9_-]{11})',              # short URL
        r'youtube\.com/embed/([a-zA-Z0-9_-]{11})'      # embed URL
    ]

    for pattern in patterns:
        match = re.search(pattern, url)
        if match:
            return match.group(1)  # group(1) is the ID from the parentheses

    return None
```

The `{11}` in each pattern enforces that YouTube IDs are exactly 11 characters. I used `re.search` instead of `re.match` because `match` only checks the start of the string, and most URLs have `https://www.` at the beginning which would cause `match` to fail. This loops through the patterns one by one -- if the first one doesn't match, try the next. If none match, return `None` so the route can show an error.

For getting the video title without needing an API key, I used YouTube's oEmbed endpoint:

```python
def get_video_metadata(youtube_id):
    oembed_url = f'https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v={youtube_id}&format=json'
    try:
        with urllib.request.urlopen(oembed_url) as response:
            data = json.loads(response.read().decode())
            title = data.get('title', 'Unknown Title')
            channel_name = data.get('author_name', 'Unknown Channel')
            return title, channel_name
    except Exception as e:
        print(f"Failed to fetch metadata: {e}")
        return 'Unknown Title', 'Unknown Channel'
```

I wrapped it in a try-except because the request could fail for all sorts of reasons -- no internet, the video got deleted, YouTube is down. The fallback values mean the app keeps working even if metadata can't be fetched.

The home page also handles duplicate videos gracefully. Instead of showing an error when you paste a URL that's already in the database, it catches the `IntegrityError` from the UNIQUE constraint and just redirects to the existing video's question creation page:

```python
try:
    cursor.execute('INSERT INTO videos ...', (youtube_id, title, channel_name, video_url))
    conn.commit()
    video_id = cursor.lastrowid
except sqlite3.IntegrityError:
    # Video already exists -- just redirect to it
    cursor.execute('SELECT video_id FROM videos WHERE youtube_id = ?', (youtube_id,))
    video_id = cursor.fetchone()['video_id']
```

[Screenshot: The home page showing the URL input field and a list of previously added videos with scores]

### Iteration / Debugging

I initially forgot to call `conn.close()` before the `redirect()` calls. The redirect worked fine, but I was leaking database connections. I noticed this later when I was checking my code structure and realised every early return path needs to close the connection first. This is something I had to be careful about throughout the whole project -- if a function has multiple `return` points, each one needs its own `conn.close()`.

I also spent a while figuring out why the video list wasn't showing scores. The `get_video_list()` function uses a LEFT JOIN with sessions so that videos with no completed sessions still appear. My first query used an INNER JOIN, which meant new videos disappeared from the list entirely until you completed a session for them.

### Testing

- **T09**: Pasted a valid `youtube.com/watch?v=...` URL -- extracted the ID correctly, saved to database, redirected to `/create/<video_id>`. Pass.
- **T11**: Pasted `https://www.vimeo.com/123456789` -- showed "Invalid YouTube URL" error, stayed on home page. Pass.

The video entry was working, so I moved on to question creation.
