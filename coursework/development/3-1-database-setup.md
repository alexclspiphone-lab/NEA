# Sprint 1: MVP

Sprint 1 was the MVP -- building all eight features from the Analysis into a working system for the first time. The goal was to get the full session loop working: add a video, create checkpoint questions, watch the video with forced engagement moments, get immediate feedback, see a session summary, and track progress over time. I split this into eight stages, each building on the last.

I set up a Git repository from the start with separate branches for each sprint -- `sprint-1`, `sprint-2`, `sprint-3`. Each feature gets developed on its own branch off the sprint branch and merged back when it's working. This meant I could always roll back if something went wrong, which saved me a couple of times when I broke things during the database connection refactoring in Stage 8.

I'm using plain functions rather than classes throughout. Flask routes are standalone functions -- each one gets a request and returns a response -- so wrapping everything in classes would add layers without making anything clearer. If I had multiple database backends or needed inheritance, classes would make sense, but for this project procedural code is simpler and easier to follow.

I also tried to comment every decision point in the code -- not just what the line does, but why I wrote it that way. Mr Chen said the comments matter almost as much as the code for showing you understand what you've built.

## 3.1 Database Setup

The first thing I needed was the database. Before any routes, templates, or JavaScript could do anything, there had to be somewhere to store videos, questions, sessions, and answers. I created `database.py` with two functions: `get_db()` to open a connection and `init_db()` to create the four tables from my schema in Design 2.2. The field names, types, and constraints come straight from the data dictionary there, and the four tables map to the four data stores I had in the data flow diagram in 2.1 (D1: Videos, D2: Questions, D3: Sessions, D4: Answers).

I started with the connection helper because every other function in the project needs it:

```python
def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # enables dict-like access
    conn.execute('PRAGMA foreign_keys = ON')  # enforce foreign key constraints
    return conn
```

The `row_factory` line lets me access columns by name like `row['title']` instead of `row[2]`. Without it, you get tuples back from queries and have to remember which position each column is in, which gets confusing fast when you have 6 or 7 columns. Both ways are O(1) lookups, but names are just easier to work with.

The `PRAGMA foreign_keys` line was something I found out the hard way. My first version didn't have it -- I only discovered the problem when I was testing later and accidentally inserted an answer with a made-up `session_id`. I expected SQLite to throw an error because of the foreign key, but it just accepted it silently. After some searching I found that SQLite has foreign key support but it's switched off by default, which felt really strange compared to what we learned about databases in class. Adding the PRAGMA to `get_db()` means every connection has it enabled automatically.

The four tables connect through foreign keys: videos own questions and sessions, and both questions and sessions link to answers. The answers table sits at the intersection -- each row says "this student answered this question during this session."

For the tables themselves, the questions table has the most going on:

```python
cursor.execute('''
    CREATE TABLE IF NOT EXISTS questions (
        question_id INTEGER PRIMARY KEY AUTOINCREMENT,
        video_id INTEGER NOT NULL,
        timestamp_seconds INTEGER NOT NULL CHECK (timestamp_seconds >= 0),
        question_text TEXT NOT NULL,
        correct_answer TEXT NOT NULL,
        feedback_text TEXT NOT NULL,
        question_type TEXT NOT NULL DEFAULT 'short_answer',
        options TEXT,
        FOREIGN KEY (video_id) REFERENCES videos(video_id)
    )
''')
```

The `CHECK (timestamp_seconds >= 0)` constraint stops negative timestamps, which wouldn't make any sense for a video position. The `options` field is deliberately nullable -- it's only used for MCQ questions, so short-answer questions leave it as NULL. I went back and forth on whether to use a separate options table (which would be more normalised), but as I discussed in 2.2, for 3-4 options per question it felt like overkill.

I also added `IF NOT EXISTS` to every `CREATE TABLE` so the function is safe to call multiple times. This matters because I wasn't sure at first whether to call `init_db()` once at startup or every time the app runs -- `IF NOT EXISTS` means it doesn't matter either way.

I initially had `init_db()` called only in the `if __name__ == '__main__'` block, which works fine when you run `python app.py` directly. But when I later tried running the app with `flask run`, the tables didn't exist because `__main__` never executes in that case. I ended up adding a `@app.before_request` hook that calls `init_db()` once on the first request -- that way it works no matter how you start the app. I'll come back to this in 3.8 when I talk about the bugs I found during the final testing pass.

[Screenshot: Running `python database.py` directly and checking the tables exist using DB Browser for SQLite]

### Testing

I tested the constraints directly by trying to insert invalid data through DB Browser:

- **Constraint: CHECK(timestamp_seconds >= 0)** -- Inserted a question with `timestamp_seconds = -1`. SQLite rejected it with a CHECK constraint failure. Then inserted `timestamp_seconds = 0` to check the boundary -- that went through fine.
- **Constraint: UNIQUE on youtube_id** -- Inserted a video with `youtube_id = 'dQw4w9WgXcQ'`, then tried to insert another with the same ID. The second INSERT was rejected by the UNIQUE constraint.
- **Constraint: NOT NULL on question_text** -- Tried inserting a question with `question_text` left out. Rejected. Repeated for `correct_answer` and `feedback_text` -- all rejected as expected.
- **PRAGMA foreign_keys** -- After adding the PRAGMA line, tried inserting an answer with `session_id = 999` (doesn't exist). This time SQLite threw a foreign key constraint error, which is what should have happened from the start.

All constraints worked. With the database in place, I could move on to the first actual route.
