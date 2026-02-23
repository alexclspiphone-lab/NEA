## 2.2 Database Design

Back in Section 2.1, I split the system's data into four stores: Videos (D1), Questions (D2), Sessions (D3), and Answers (D4). Those four stores become four database tables here. I did briefly wonder whether I could combine some of them - maybe sessions and answers could be one table, or questions could live inside the videos table - but when I actually tried sketching out what a combined table would look like, the problems were immediate. More on that in a moment.

### Entity-Relationship Diagram

*[Figure 2.2a: Entity-Relationship Diagram]*

I drew the ERD using crow's foot notation - the lines between tables end in what looks a bit like a chicken foot to show a "many" relationship. There are four entities, each with their fields listed and primary keys (PK) and foreign keys (FK) marked. The relationships are:

- One video can have many questions (the crow's foot is on the questions side)
- One video can have many sessions (you can watch the same video multiple times)
- One session contains many answers (one per question answered)
- One question can be answered across many sessions (the same question gets answered every time someone watches that video)

What the diagram makes clear is that the `answers` table sits at the intersection of `sessions` and `questions` - each answer row represents "this student answered this question during this session." That intersection is what makes the detailed session summary possible.

### Normalization

I want to explain why four tables rather than one, because the answer isn't obvious until you see what goes wrong without them. I started by imagining everything in a single flat table, using a real example: "Photosynthesis Explained" by FreeScienceLessons. Say that video has 5 checkpoint questions and I watch it 3 times. That's 15 answer records. In a single table, every one of those 15 rows would repeat the title "Photosynthesis Explained", the channel name "FreeScienceLessons", and the full question text for whichever question was being answered. When I wrote it out on paper, the redundancy was immediately obvious - the same video title appearing 15 times.

And it's not just wasted space. If I wanted to fix a typo in the title, I'd have to update all 15 rows and hope I didn't miss one. Worse, I couldn't add a new video to the system without also having a session and an answer for it, because the table wouldn't accept a row with empty answer fields. So the first split was obvious: pull the video information into its own table and just reference it with a `video_id`. The same logic applied to questions - they belong to a video, not to a specific session. And answers belong to a specific session, not directly to a video.

After splitting, I realised this process has a name - normalisation. What I'd arrived at is called third normal form (3NF), which basically means every piece of data depends on its own primary key and nothing else. There is one exception I made deliberately: the `score` field in the sessions table. I could calculate it from the answers table every time - just count how many answers have `is_correct = 1` for that session. But that means running an aggregate query every time someone opens the progress page. I checked with Mr. Chen whether storing a calculated value breaks normalisation, and he said it's fine as long as I can justify it. Since the score only gets written once when the session finishes and never changes after that, there's no risk of it going out of sync with the actual answers.

### Data Dictionary

The four tables below show every field, its type, constraints, and what it's for.

**videos**

| Field | Type | Constraints | Validation | Purpose |
|-------|------|-------------|------------|---------|
| video_id | INTEGER | PRIMARY KEY AUTOINCREMENT | Auto-generated | Unique identifier for each video |
| youtube_id | TEXT | NOT NULL, UNIQUE | 11-character string | YouTube video identifier for the IFrame player |
| title | TEXT | NOT NULL | Non-empty string | Video title for display on home and progress pages |
| channel_name | TEXT | NOT NULL | Non-empty string | Channel name shown alongside the title |
| url | TEXT | NOT NULL | Valid YouTube URL | Full URL for linking back to YouTube |
| date_added | TEXT | NOT NULL, DEFAULT CURRENT_TIMESTAMP | ISO 8601 format | When the video was added |

**questions**

| Field | Type | Constraints | Validation | Purpose |
|-------|------|-------------|------------|---------|
| question_id | INTEGER | PRIMARY KEY AUTOINCREMENT | Auto-generated | Unique identifier for each question |
| video_id | INTEGER | NOT NULL, FK -> videos | Must reference existing video | Links this question to its video |
| timestamp_seconds | INTEGER | NOT NULL, CHECK >= 0 | Non-negative integer | When in the video this question triggers |
| question_text | TEXT | NOT NULL | Non-empty string | The question displayed to the student |
| correct_answer | TEXT | NOT NULL | Non-empty string | The answer to check against |
| feedback_text | TEXT | NOT NULL | Non-empty string | Explanation shown after answering |
| question_type | TEXT | NOT NULL, DEFAULT 'short_answer' | 'mcq' or 'short_answer' | Whether this is multiple choice or free text |
| options | TEXT | NULL | Comma-separated, only for MCQ | Multiple choice options (e.g. "Mitosis,Meiosis,Both,Neither") |

My first instinct was to store `timestamp_seconds` as a formatted string like "2:00" because that's how timestamps look when you're watching a video. But the YouTube player's `getCurrentTime()` function gives me the current time in seconds - like 120 for two minutes - and the checkpoint algorithm needs to compare numbers. Storing them as integers means I can just check `if currentTime >= checkpoint.timestamp` without having to parse anything. I convert to the "2:00" format in JavaScript only when I need to display it.

The `options` field for multiple choice questions is worth mentioning. The proper way to handle this would be a fifth table called `options` with a row for each choice. But for 3 or 4 options per question, a whole extra table and an extra JOIN every time I load a question felt like overkill. So I store them as a comma-separated string. It's not perfectly normalised - technically you're not supposed to put multiple values in one field - but I think this is a reasonable trade-off for what I'm building.

**sessions**

| Field | Type | Constraints | Validation | Purpose |
|-------|------|-------------|------------|---------|
| session_id | INTEGER | PRIMARY KEY AUTOINCREMENT | Auto-generated | Unique identifier for each session |
| video_id | INTEGER | NOT NULL, FK -> videos | Must reference existing video | Which video this session is for |
| start_time | TEXT | NOT NULL, DEFAULT CURRENT_TIMESTAMP | ISO 8601 format | When the session began |
| end_time | TEXT | NULL | ISO 8601 format or NULL | When the session completed (NULL if incomplete) |
| score | INTEGER | NULL | Non-negative or NULL | Correct answer count (NULL until session complete) |
| total_questions | INTEGER | NOT NULL | Positive integer | How many checkpoints were in this session |
| completed | INTEGER | NOT NULL, DEFAULT 0 | 0 or 1 | Whether the session is finished |

The `total_questions` field captures how many questions existed for the video at the time the session started. If I later add more questions to the video, older sessions still show the right total for when they happened. And `completed` uses INTEGER 0 or 1 because SQLite doesn't have an actual boolean type - something that surprised me when I looked it up. The same goes for `is_correct` in the answers table below.

**answers**

| Field | Type | Constraints | Validation | Purpose |
|-------|------|-------------|------------|---------|
| answer_id | INTEGER | PRIMARY KEY AUTOINCREMENT | Auto-generated | Unique identifier for each answer |
| session_id | INTEGER | NOT NULL, FK -> sessions | Must reference existing session | Which session this answer belongs to |
| question_id | INTEGER | NOT NULL, FK -> questions | Must reference existing question | Which question was answered |
| student_answer | TEXT | NOT NULL | Non-empty string | What the student typed or selected |
| is_correct | INTEGER | NOT NULL | 0 or 1 | Whether the answer was correct |
| answered_at | TEXT | NOT NULL, DEFAULT CURRENT_TIMESTAMP | ISO 8601 format | When the answer was submitted |

I considered whether I actually needed to save every individual answer or just the overall score per session. Storing just the score would be simpler. But the summary page after finishing a session needs to show *which* questions the student got wrong and the feedback for each one - and you can't do that without the individual answers.

One more thing: once a video is added to the system, it stays. I haven't built a delete feature, so there's no need to worry about what happens to questions and sessions if a video gets removed.

### Key SQL Queries

These are the main queries the system needs. Each one maps to a specific route from Section 2.1.

When the video player page loads, I need all the questions for that video so the JavaScript can check them against the current playback time:

```sql
SELECT question_id, timestamp_seconds, question_text,
       correct_answer, feedback_text, question_type, options
FROM questions
WHERE video_id = ?
ORDER BY timestamp_seconds ASC;
```

The `ORDER BY timestamp_seconds ASC` sorts the questions by when they appear in the video, so the first checkpoint comes first. The `?` is a placeholder that Flask fills in with the actual video_id - this prevents SQL injection, which Mr. Chen was very particular about when we covered databases in class.

When a student starts watching a video, I create a session record:

```sql
INSERT INTO sessions (video_id, start_time, total_questions, completed)
VALUES (?, CURRENT_TIMESTAMP, ?, 0);
```

Every time a student submits an answer, it gets saved immediately - as I decided in 2.1, using AJAX so partial progress isn't lost if the browser closes:

```sql
INSERT INTO answers (session_id, question_id, student_answer, is_correct, answered_at)
VALUES (?, ?, ?, ?, CURRENT_TIMESTAMP);
```

The `is_correct` value is calculated by Flask's answer-checking logic before the insert happens. The database just stores the result.

When a session finishes, I calculate the final score:

```sql
SELECT COUNT(*) AS total_answered,
       SUM(is_correct) AS correct_count
FROM answers
WHERE session_id = ?;
```

The `SUM(is_correct)` part is interesting. Since `is_correct` is stored as 0 or 1, summing all the values gives you the count of correct answers - all the 1s add up. It feels like a bit of a trick, but it works and avoids needing a separate WHERE clause to filter correct answers first.

The progress page needs to show all completed sessions with the video title, which means pulling from two tables:

```sql
SELECT sessions.session_id, sessions.start_time, sessions.score,
       sessions.total_questions, videos.title
FROM sessions
JOIN videos ON sessions.video_id = videos.video_id
WHERE sessions.completed = 1
ORDER BY sessions.start_time DESC;
```

The JOIN connects sessions to videos so the video title appears alongside each score without a separate query. This is what powers the progress dashboard.

And the summary page after finishing a session needs each question with what the student answered:

```sql
SELECT questions.question_text, questions.correct_answer,
       questions.feedback_text, answers.student_answer, answers.is_correct
FROM answers
JOIN questions ON answers.question_id = questions.question_id
WHERE answers.session_id = ?
ORDER BY questions.timestamp_seconds ASC;
```

Ordering by `timestamp_seconds` means the breakdown follows the same order as the video itself, so the student can see their results question by question in the sequence they experienced them.

### Transcript Data (Design Decision)

One thing I considered while designing the database was whether to add a fifth table to cache transcript data fetched from YouTube. When someone opens the question creation page, the system could fetch the video's transcript once, store it in the database, and then reuse it for future suggestions. The table would look like this:

**youtube_transcripts (NOT IMPLEMENTED)**

| Field | Type | Constraints | Purpose |
|-------|------|-------------|---------|
| youtube_id | TEXT | PRIMARY KEY | The YouTube video identifier |
| transcript_json | TEXT | NOT NULL | Full transcript data as JSON |
| fetched_at | TEXT | NOT NULL | When the transcript was cached |

I decided against implementing this table for the initial version. Here's why:

- YouTube transcripts don't change frequently, so fetching them on-demand each time the create page loads is safe - you're not risking getting stale data
- The fetch time is about 1-2 seconds according to my tests with the YouTube Transcript API, which is acceptable for the use case (the user isn't waiting mid-video; they're on the question creation page)
- Adding a cache table increases the schema complexity without providing a significant benefit yet - I'd need to handle cases where the cached data is outdated, decide when to invalidate it, and add logic to check whether a cached version exists before fetching fresh data
- If transcript fetching becomes a bottleneck during testing - say it's slower than I expect or the API rate-limits me - I can add this table in a future sprint

For now, the question creation form will fetch transcript data fresh every time the page loads. It keeps the database structure simpler and avoids premature optimisation. If I'm wrong about this and the fetch time causes actual problems, it's a straightforward addition later.

With the database structure designed, I know where everything lives and how the tables connect. The harder part now is the algorithms that actually use this data - particularly the checkpoint synchronisation logic that needs to continuously compare the video's current time against the `timestamp_seconds` values in the questions table, and the answer-checking algorithm that decides what counts as a correct text answer.
