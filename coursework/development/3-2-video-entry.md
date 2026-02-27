## 3.2 Video Entry and Storage

This stage adds the home page where students paste a YouTube URL and the system extracts the video ID, fetches the title and channel name, saves it to the database, and redirects to the question creation page. It also shows a list of previously added videos with their best scores. This is the home page route I planned in 2.1 -- it handles both GET (show the page) and POST (process a URL), and the page layout follows the wireframe from 2.4.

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

The `{11}` in each pattern enforces that YouTube IDs are exactly 11 characters. I used `re.search` instead of `re.match` because `match` only checks the start of the string, and most URLs have `https://www.` at the beginning which would cause `match` to fail.

Say someone pastes `https://www.youtube.com/watch?v=dQw4w9WgXcQ`. The function tries the first pattern, which looks for `youtube.com/watch?v=` followed by exactly 11 characters from `[a-zA-Z0-9_-]`. It matches, and `match.group(1)` pulls out just the ID: `dQw4w9WgXcQ`. The parentheses in the pattern are what make `group(1)` work -- they create a "capture group" so I can extract just the part I want, not the whole URL.

If someone pastes a short URL like `youtu.be/dQw4w9WgXcQ`, the first pattern won't match (no `youtube.com/watch`), so it falls through to the second one, which catches the short format. And if none of the three patterns match -- say someone pastes a Vimeo link -- the function returns `None` and the route shows an error.

Each pattern scans the URL once, and I try at most three patterns, so the whole thing is basically three linear scans through a short string. Fast enough that there's no reason to think about optimising it.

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

The home page also handles duplicate videos gracefully. Say a student pastes a URL for a video that's already in the database. The INSERT tries to add it, but the UNIQUE constraint on `youtube_id` blocks it and throws an `IntegrityError`. Instead of showing an error, I catch the exception, look up the existing video's ID, and redirect straight to its question creation page. From the student's perspective, they just get taken to the right place -- they don't need to know the video was already there:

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

The `?` placeholder in the SELECT prevents SQL injection -- even in this "safe-looking" case where the value came from our own regex, it's good practice to always use parameterised queries.

[Screenshot: The home page showing the URL input field and a list of previously added videos with scores]

### Iteration

I initially forgot to call `conn.close()` before the `redirect()` calls. The redirect worked fine, but I was leaking database connections. I noticed this later when I was checking my code structure and realised every early return path needs to close the connection first. This was something I had to be careful about throughout the whole project -- if a function has multiple `return` points, each one needs its own `conn.close()`.

I also spent a while figuring out why the video list wasn't showing scores. The `get_video_list()` function uses a LEFT JOIN with sessions so that videos with no completed sessions still appear. My first query used an INNER JOIN, which meant new videos disappeared from the list entirely until you completed a session for them. Switching to LEFT JOIN fixed it -- videos with no sessions just show NULL for the score columns.

### Testing

- **T09**: Pasted a valid `youtube.com/watch?v=...` URL for a public economics video. The regex extracted the 11-character ID correctly, oEmbed fetched the title, and it saved to the database. Redirected to `/create/<video_id>`. I checked the `videos` table in DB Browser to confirm the row was there with the right `youtube_id`, `title`, and `channel_name`. Pass.
- **T11**: Pasted `https://www.vimeo.com/123456789`. None of the three regex patterns matched, so `extract_youtube_id()` returned `None`. The page showed "Invalid YouTube URL" and stayed on the home page. No row added to the database. Pass.
- **Duplicate handling**: Pasted the same YouTube URL as T09 again. The INSERT hit the UNIQUE constraint, the IntegrityError was caught, and I got redirected to the existing video's create page. No duplicate row in the database. Pass.

The video entry was working, so I moved on to question creation.
