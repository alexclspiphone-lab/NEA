## 3.1 Database Setup

### What I Built

The first thing I needed was the database. Before any routes, templates, or JavaScript could do anything, there had to be somewhere to store videos, questions, sessions, and answers. I created `database.py` with two functions: one to get a connection and one to create the four tables from my schema in Design 2.2.

### How It Connects to the Design

These are the same four stores I had in my data flow diagram in 2.1 (D1: Videos, D2: Questions, D3: Sessions, D4: Answers), and the field names, types, and constraints come straight from the data dictionary in 2.2.

### Key Implementation

I started with the connection helper because every other function in the project needs it. Two things I had to get right here that aren't obvious:

```python
def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # enables dict-like access
    conn.execute('PRAGMA foreign_keys = ON')  # enforce foreign key constraints
    return conn
```

The `row_factory` line lets me access columns by name like `row['title']` instead of `row[2]`. Without it, you get tuples back from queries and have to remember which position each column is in, which gets confusing fast when you have 6 or 7 columns. The `PRAGMA foreign_keys` line was something I found out the hard way -- SQLite has foreign key support but it's switched off by default. If you don't turn it on, you can insert an answer referencing a session that doesn't exist and SQLite won't complain. That would have broken the whole referential integrity point of having foreign keys in the first place.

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

[Screenshot: Running `python database.py` directly and checking the tables exist using DB Browser for SQLite]

### Iteration / Debugging

My first version didn't have the `PRAGMA foreign_keys = ON` line. I only discovered this when I was testing later on and accidentally inserted an answer with a made-up session_id. I expected SQLite to throw an error because of the foreign key, but it just accepted it silently. After some searching I found that SQLite foreign keys are opt-in, which felt really strange compared to what we learned about databases in class. Adding the PRAGMA to `get_db()` means every connection has it enabled automatically.

I also initially had `init_db()` called only in the `if __name__ == '__main__'` block, which works fine when you run `python app.py` directly. But when I later tried running the app with `flask run`, the tables didn't exist because `__main__` never executes in that case. I ended up adding a `@app.before_request` hook in `app.py` that calls `init_db()` once on the first request -- that way it works no matter how you start the app.

### Testing

I tested the constraints directly by trying to insert invalid data:
- Inserting a question with `timestamp_seconds = -1` was rejected by the CHECK constraint.
- Inserting a video with a duplicate `youtube_id` was rejected by the UNIQUE constraint.
- Inserting a question with no `question_text` was rejected by NOT NULL.

All constraints worked as expected. With the database in place, I could move on to the first actual route.
