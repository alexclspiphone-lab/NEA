## 3.1 Database Setup

The first thing I needed before any of the routes or pages could work was the database. In Section 2.2, I designed four tables -- `videos`, `questions`, `sessions`, and `answers` -- and worked through the normalisation to make sure data wasn't repeated across tables. This stage is about turning that design into actual SQL and making sure the constraints I planned actually do what I think they do.

### Setting Up the Connection

Before creating any tables, I needed a function to connect to the database. I put everything in a file called `database.py` so the rest of the app can import it whenever it needs to talk to the database.

```python
import sqlite3
import os

DATABASE = os.path.join(os.path.dirname(__file__), 'video_learning.db')


def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn
```

The `os.path.join` bit builds the path to the database file relative to wherever `database.py` is sitting. I did this because I kept getting "file not found" errors when I ran the app from different directories -- using `__file__` means it always looks in the right place.

The `row_factory = sqlite3.Row` line is something I found in the Flask documentation. Without it, when you query the database you get back plain tuples like `(1, 'dQw4w9WgXcQ', 'Economics Explained', ...)` and you have to remember which position is which field. With `Row`, you can access fields by name -- `row['title']` instead of `row[2]`. This makes the rest of the code much easier to read.

The `PRAGMA foreign_keys = ON` line is important and I almost missed it entirely. SQLite has foreign key support, but it's turned off by default. So even though I'd written `FOREIGN KEY (video_id) REFERENCES videos(video_id)` in my table definitions, SQLite was just... ignoring it. You could insert a question with `video_id = 999` even if no video with that ID existed. Mr. Chen pointed this out when I showed him my first version -- he asked me to try inserting an answer with a fake `session_id` and it went through without any error. I was pretty confused until he explained that SQLite needs this pragma turned on every time you open a connection. It's not a one-time setting, which is a bit annoying, but putting it in `get_db()` means it's always on.

### Creating the Four Tables

The `init_db()` function creates all four tables. I used `CREATE TABLE IF NOT EXISTS` so I can run it multiple times without it crashing if the tables already exist -- useful during development when I kept restarting things.

Here's the videos table:

```python
def init_db():
    conn = get_db()
    cursor = conn.cursor()

    # Videos table -- stores YouTube video metadata
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS videos (
            video_id INTEGER PRIMARY KEY AUTOINCREMENT,
            youtube_id TEXT NOT NULL UNIQUE,
            title TEXT NOT NULL,
            channel_name TEXT NOT NULL,
            url TEXT NOT NULL,
            date_added TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        )
    ''')
```

This maps directly to the data dictionary in 2.2. The `UNIQUE` constraint on `youtube_id` is there because the same YouTube video shouldn't be added twice -- if a student pastes the same URL again, the system should recognise it already exists rather than creating a duplicate row. I tested this specifically and it works.

The questions table has the most constraints:

```python
    # Questions table -- each question belongs to a video
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS questions (
            question_id INTEGER PRIMARY KEY AUTOINCREMENT,
            video_id INTEGER NOT NULL,
            timestamp_seconds INTEGER NOT NULL CHECK(timestamp_seconds >= 0),
            question_text TEXT NOT NULL,
            correct_answer TEXT NOT NULL,
            feedback_text TEXT NOT NULL,
            question_type TEXT NOT NULL DEFAULT 'short_answer',
            options TEXT,
            FOREIGN KEY (video_id) REFERENCES videos(video_id)
        )
    ''')
```

The `CHECK(timestamp_seconds >= 0)` constraint stops anyone from creating a question at a negative timestamp, which wouldn't make any sense. I mentioned in 2.2 that I store timestamps as integers (seconds) rather than formatted strings like "2:00" because the YouTube player gives me seconds and the checkpoint algorithm compares numbers. The `options` field is the only one that allows NULL -- it's only used for MCQ questions, and short-answer questions don't need it.

The sessions and answers tables follow the same pattern from the design:

```python
    # Sessions table -- one row per attempt at watching a video
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS sessions (
            session_id INTEGER PRIMARY KEY AUTOINCREMENT,
            video_id INTEGER NOT NULL,
            start_time TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            end_time TEXT,
            score INTEGER,
            total_questions INTEGER NOT NULL,
            completed INTEGER NOT NULL DEFAULT 0,
            FOREIGN KEY (video_id) REFERENCES videos(video_id)
        )
    ''')

    # Answers table -- one row per question answered in a session
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS answers (
            answer_id INTEGER PRIMARY KEY AUTOINCREMENT,
            session_id INTEGER NOT NULL,
            question_id INTEGER NOT NULL,
            student_answer TEXT NOT NULL,
            is_correct INTEGER NOT NULL,
            answered_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (session_id) REFERENCES sessions(session_id),
            FOREIGN KEY (question_id) REFERENCES questions(question_id)
        )
    ''')

    conn.commit()
    conn.close()
    print("Database initialised successfully -- all 4 tables created.")
```

A couple of things I noticed while writing this. The `completed` field defaults to 0, which in SQLite means false (since there's no proper boolean type -- something I mentioned in 2.2 that surprised me when I first looked it up). Same with `is_correct` in the answers table -- it's 0 for wrong and 1 for correct. The `score` and `end_time` fields in sessions allow NULL because they don't get filled in until the session finishes.

At the bottom of the file I added a quick way to run it directly:

```python
if __name__ == '__main__':
    init_db()
```

This means I can just run `python database.py` from the terminal to create the database without needing the whole Flask app running. I used this a lot during testing.

### Problems I Hit

**The `sqlite_sequence` table.** When I first tested that all four tables had been created, I wrote a quick check that queried `sqlite_master` for all table names and compared them against my expected list of four. The assertion failed, and I was really confused because the database seemed to be working fine otherwise. When I printed out the actual table list, there were five tables instead of four -- the extra one was called `sqlite_sequence`. After looking it up, I found out that SQLite automatically creates this internal table when you use `AUTOINCREMENT` on a primary key. It keeps track of the last ID that was assigned so it never reuses one. It's not a table I created and I shouldn't be checking for it, so I had to filter it out of my query by only looking for tables whose names didn't start with `sqlite_`. A small thing, but it took me a while to figure out because the error message just said the assertion failed -- it didn't tell me *why* the lists were different.

**Foreign keys being silently ignored.** I already mentioned this above, but it's worth repeating because it was the bigger issue. My first version of `get_db()` didn't have the `PRAGMA foreign_keys = ON` line. Everything seemed to work fine until Mr. Chen asked me to test inserting invalid foreign key references. When a question with `video_id = 999` went into the database without any error (even though no video with ID 999 existed), I knew something was wrong. The fix was a single line, but the lesson was that SQLite doesn't always behave the way you'd expect coming from learning about relational databases in class, where foreign keys are just... on.

### Testing

I tested the constraints directly in Python, inserting test data and checking the database either accepted or rejected it as expected. This matches Stage 1 in Section 2.6, which says to "create all four tables and test the constraints directly."

Here's what I checked:

- **All 4 tables exist:** After running `init_db()`, I queried `sqlite_master` for table names (filtering out `sqlite_sequence` after the issue above). All four -- `videos`, `questions`, `sessions`, `answers` -- were present. Passed.
- **UNIQUE on youtube_id:** Inserted a video with `youtube_id = 'test123'`, then tried inserting another with the same ID. Got an `IntegrityError`. Passed.
- **CHECK on timestamp_seconds:** Tried inserting a question with `timestamp_seconds = -5`. Got an `IntegrityError`. Passed.
- **NOT NULL on question_text:** Tried inserting a question with `question_text = None`. Got an `IntegrityError`. Passed.
- **FOREIGN KEY enforcement:** With `PRAGMA foreign_keys = ON`, tried inserting a question with `video_id = 999` (no such video). Got an `IntegrityError`. Passed. This is the one that failed before I added the pragma.
- **Session defaults:** Inserted a session without specifying `completed` and checked it defaulted to 0. Passed.
- **Valid inserts work:** Inserted a valid video, then a valid question referencing that video, then a valid session, then a valid answer. All went through without errors. Passed.

All constraint tests passed, which means the database structure matches what I planned in 2.2. The tables are ready for the routes to start reading from and writing to.

### What's Next

With the database working and the constraints tested, the next step is building the home page where students paste a YouTube URL -- that's the `/` route from Section 2.1, and the first point where a user actually interacts with the system.