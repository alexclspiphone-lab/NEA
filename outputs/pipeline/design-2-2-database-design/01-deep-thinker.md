# Deep Analysis: Section 2.2 Database Design

## Section Placement

**Primary section: Design 2.2 (Database Design)**

This is squarely a Design subsection. Everything here answers HOW persistent data is structured, stored, and accessed — not WHAT the system needs to do (Analysis) or the actual Python/SQL code that implements it (Development). Specific boundaries to enforce:

- The ERD, normalization walkthrough, data dictionary, and SQL query examples all belong here.
- WHY we need four tables traces back to Analysis (the four data stores D1-D4 identified in 2.1's DFD). The Design section should reference this origin but not re-justify the features themselves.
- The actual `sqlite3` Python code that creates these tables belongs in Development, not here. Design shows the SQL schema and key queries; Development shows them embedded in Flask routes with error handling.
- Validation rules for individual fields belong here in the data dictionary. Input validation logic (how the Flask route checks a YouTube URL before inserting it) straddles Design (2.5 validation rules table) and Development.

**Cross-references to maintain:**
- 2.1's DFD has four data stores (D1: Videos, D2: Questions, D3: Sessions, D4: Answers) — these map 1:1 to our four tables. The student-writer MUST make this connection explicit: "The four data stores from my DFD map directly to four database tables."
- 2.1 already previewed this: "The four stores here will map directly to the database tables I design in Section 2.2." So 2.2 should fulfill that promise.
- 2.3 (Key Algorithms) will reference database fields — field names chosen here must be stable.
- 2.5 (Data Structures) describes the in-memory representations of data read FROM these tables — the checkpoint list, session state dict, etc.
- 2.6 (Test Strategy) will test database operations — tests need to reference actual table/field names.

---

## Problem Decomposition

The database design problem breaks into six sub-problems:

### Sub-problem 1: Entity Identification
What real-world things does the system need to remember? From the DFD and success criteria:
- **Videos** — metadata about YouTube videos the student has added (SC5, SC6)
- **Questions** — checkpoint questions with timestamps, correct answers, and feedback (SC1, SC2, SC3, SC4, SC10)
- **Sessions** — records of each time a student watches a video with checkpoints (SC7, SC8, SC9)
- **Answers** — individual responses to each question within a session (SC3, SC4, SC7, SC8)

This maps cleanly to the four data stores from 2.1. No additional entities are needed; no entities are redundant.

### Sub-problem 2: Relationship Design
How do these entities connect?
- A video can have many questions (one-to-many: videos -> questions)
- A video can be watched many times (one-to-many: videos -> sessions)
- A session contains many individual answers (one-to-many: sessions -> answers)
- A question can be answered across many sessions (one-to-many: questions -> answers)

This creates a pattern where `answers` is a junction-like table with two foreign keys (session_id and question_id), though it is NOT a many-to-many junction table in the traditional sense — it's an entity in its own right because each answer has its own data (student_answer, is_correct, answered_at).

**Key insight for the student-writer:** The answers table sits at the intersection of sessions and questions. Each row represents "this student gave this answer to this question during this session." This is worth explaining because it's the most complex relationship in the schema.

### Sub-problem 3: Field Selection
What specific data does each entity need to store? This requires thinking about:
- What the system needs to DISPLAY (title, channel name, score, feedback text)
- What the system needs to COMPUTE (timestamp comparison, score calculation, progress tracking)
- What the system needs to IDENTIFY (primary keys, YouTube IDs)
- What the system needs to RELATE (foreign keys)

### Sub-problem 4: Normalization
Demonstrating that the schema is in 3NF. This requires:
- Showing what an unnormalized version would look like (everything in one table)
- Walking through 1NF, 2NF, 3NF with the actual data
- Explaining why normalization matters practically (not just theoretically)

### Sub-problem 5: Key SQL Queries
What are the most important database operations? From 2.1's route structure:
- `/watch/<video_id>` needs: get all questions for a video, ordered by timestamp; create a new session record
- `/api/submit-answer` needs: insert an answer record
- `/summary/<session_id>` needs: calculate session score (aggregate); get all answers for a session with question details
- `/progress` needs: get all sessions for a video (or all videos) with scores

### Sub-problem 6: Design Decision Justification
Why these specific design choices over alternatives? The key decisions are:
- INTEGER seconds for timestamps vs. formatted strings
- Separate answers table vs. storing only aggregate score in sessions
- Storing video metadata locally vs. re-fetching from YouTube API
- AUTOINCREMENT integer primary keys vs. composite keys or UUIDs

**Dependencies between sub-problems:**
- Entity identification (1) feeds into relationship design (2)
- Both feed into field selection (3)
- Field selection feeds into normalization (4) and SQL queries (5)
- Design decisions (6) must be justified throughout, not in isolation

---

## Depth Assessment

**Deep analysis warranted.** Reasoning:

1. The master plan explicitly calls database design "one of the highest-value subsections because it demonstrates technical depth clearly and concisely."
2. The OCR Band 3 descriptor requires "key variables, data structures, and/or classes identified with clear justification" — the data dictionary IS this requirement for database-backed projects.
3. Normalization is a core A-level CS topic (it's in the OCR specification). Demonstrating 3NF shows curriculum knowledge applied to a real project.
4. The SQL queries connect directly to the algorithms in 2.3 and the routes in 2.1 — getting them wrong here cascades into inconsistencies.
5. The examiner report guidance says "if using a database, ERD with relationships, normalization discussion, and SQL structure" is expected.

However, depth must be calibrated to A-level:
- Show normalization to 3NF, not BCNF or beyond.
- Show SQL queries with JOINs, aggregates, and WHERE clauses — not subqueries, CTEs, window functions, or optimization hints.
- Show the ERD with crow's foot notation — not UML class diagrams or formal ER notation variants.
- Discuss design decisions practically — not with database theory terminology like "functional dependencies" (unless naturally introduced through the normalization walkthrough).

---

## Solution Pathways

### Pathway 1: The Four Tables

This is the straightforward approach that matches the 2.1 DFD exactly.

**Table: videos**

| Field | Type | Constraints | Rationale |
|-------|------|-------------|-----------|
| video_id | INTEGER | PRIMARY KEY AUTOINCREMENT | Unique internal identifier |
| youtube_id | TEXT | NOT NULL, UNIQUE | The 11-character YouTube video identifier (e.g., "dQw4w9WgXcQ") |
| title | TEXT | NOT NULL | Video title for display on home and progress pages |
| channel_name | TEXT | NOT NULL | Channel name for display context |
| url | TEXT | NOT NULL | Full YouTube URL for linking back |
| date_added | TEXT | NOT NULL, DEFAULT CURRENT_TIMESTAMP | When the video was added to the system (ISO 8601 format) |

**Table: questions**

| Field | Type | Constraints | Rationale |
|-------|------|-------------|-----------|
| question_id | INTEGER | PRIMARY KEY AUTOINCREMENT | Unique internal identifier |
| video_id | INTEGER | NOT NULL, FOREIGN KEY REFERENCES videos(video_id) | Links question to its video |
| timestamp_seconds | INTEGER | NOT NULL, CHECK >= 0 | When in the video this question should trigger (seconds from start) |
| question_text | TEXT | NOT NULL | The question displayed to the student |
| correct_answer | TEXT | NOT NULL | The answer to check against |
| feedback_text | TEXT | NOT NULL | Constructive explanation shown after answering (SC4) |
| question_type | TEXT | NOT NULL, DEFAULT 'short_answer', CHECK IN ('mcq', 'short_answer') | Whether this is multiple choice or free text |

**Table: sessions**

| Field | Type | Constraints | Rationale |
|-------|------|-------------|-----------|
| session_id | INTEGER | PRIMARY KEY AUTOINCREMENT | Unique internal identifier |
| video_id | INTEGER | NOT NULL, FOREIGN KEY REFERENCES videos(video_id) | Which video this session is for |
| start_time | TEXT | NOT NULL, DEFAULT CURRENT_TIMESTAMP | When the session began (ISO 8601) |
| end_time | TEXT | NULL (default) | When the session completed (NULL if incomplete) |
| score | INTEGER | NULL (default) | Number of correct answers (NULL until session complete) |
| total_questions | INTEGER | NOT NULL | How many checkpoints are in this session |
| completed | INTEGER | NOT NULL, DEFAULT 0 | Boolean flag: 0 = in progress, 1 = completed (SQLite has no BOOLEAN type) |

**Table: answers**

| Field | Type | Constraints | Rationale |
|-------|------|-------------|-----------|
| answer_id | INTEGER | PRIMARY KEY AUTOINCREMENT | Unique internal identifier |
| session_id | INTEGER | NOT NULL, FOREIGN KEY REFERENCES sessions(session_id) | Which session this answer belongs to |
| question_id | INTEGER | NOT NULL, FOREIGN KEY REFERENCES questions(question_id) | Which question was answered |
| student_answer | TEXT | NOT NULL | What the student actually typed/selected |
| is_correct | INTEGER | NOT NULL | Boolean: 0 = wrong, 1 = correct (SQLite has no BOOLEAN type) |
| answered_at | TEXT | NOT NULL, DEFAULT CURRENT_TIMESTAMP | When the answer was submitted (ISO 8601) |

**Relationships:**
- videos 1---* questions (one video has many checkpoints)
- videos 1---* sessions (one video can be attempted many times)
- sessions 1---* answers (one session has many answers)
- questions 1---* answers (one question answered across different sessions)

**Pros:**
- Maps exactly to the four DFD data stores — maintains traceability from Analysis through Design
- Clean 3NF: no repeating groups, all non-key attributes depend on their whole key, no transitive dependencies
- Each table has a single clear purpose
- Supports all 13 success criteria
- The answers table enables both session summaries (SC7) and cross-session progress (SC8)
- 4 tables is the right complexity for A-level: enough to demonstrate normalization, not so many it becomes enterprise architecture

**Cons:**
- The `score` field in sessions is technically derivable from the answers table (COUNT WHERE is_correct = 1). This is a deliberate denormalization. Justification: avoids recalculating every time the progress page loads, and the score is written once when the session completes, so there's no update anomaly risk. The student-writer should acknowledge this explicitly as a conscious trade-off.
- The `total_questions` field in sessions is also derivable (count of questions for that video_id at the time the session started). Same justification applies, plus: the number of questions for a video could change between sessions if the student adds more later, so capturing it at session start preserves accuracy.

**Spec fit:** Excellent. 4 normalized tables with foreign keys, data dictionary, and SQL examples is exactly what OCR Band 3 expects.

**A-level appropriateness:** Just right. Not too simple (1-2 tables with no relationships) and not too complex (6+ tables with junction tables, views, or stored procedures).

### Pathway 2: Three Tables (Merge sessions into answers)

Could eliminate the sessions table by adding session-level data (start_time, video_id) directly onto each answer row, grouping by a session identifier.

**Verdict: Reject.** This would violate 2NF — session-level attributes (start_time, video_id, completed) would be repeated on every answer row. It would also make it impossible to represent an empty session (started but no answers yet). The four-table approach is superior in every dimension.

### Pathway 3: Five Tables (Add a separate feedback table)

Could separate feedback_text into its own table, with one row per question linking to different feedback for correct vs. incorrect answers.

**Verdict: Reject for scope.** While this would enable richer feedback (different feedback text for correct vs. incorrect), it adds complexity without clear benefit for the success criteria. SC4 requires constructive feedback on wrong answers; the current design stores one feedback_text per question which serves as the constructive explanation. The system can simply say "Correct!" for right answers without needing a separate feedback record. Five tables risks the complexity warning. Keep it at four.

### Pathway 4: MCQ options storage

If questions can be MCQ type, where do the multiple choice options live? Options:

**4a: Store options as comma-separated text in a field on the questions table.**
- Simple, avoids an extra table.
- Slightly violates 1NF (repeating group within a single field).
- But: pragmatic for A-level scope. The OCR examiner would forgive this, especially if the student acknowledges the trade-off.

**4b: Create a fifth table `options` (option_id, question_id FK, option_text, is_correct).**
- Properly normalized.
- Adds a fifth table, which may push toward over-engineering.
- More complex SQL for retrieving a question with its options.

**4c: Store options as a JSON string in a TEXT field.**
- SQLite supports JSON functions but this feels like a workaround.
- Harder to query individual options.

**Recommendation: 4a (comma-separated or pipe-separated text in a single field) with explicit acknowledgment.** Reasoning:
- The master plan mandates exactly 4 tables.
- The student can note: "For MCQ questions, I store the options as a comma-separated list. This isn't perfectly normalized because it puts multiple values in one field, but adding a fifth table just for options felt like over-engineering when each question only has 3-4 choices and I never need to query individual options separately."
- This is honest, shows understanding of the trade-off, and stays within scope.

**However** — looking more carefully at the task specification and the master plan, I notice that the questions table schema provided in the task already has `question_type` but no explicit `options` field. The task spec lists: `video_id FK, timestamp_seconds, question_text, correct_answer, feedback_text, question_type [mcq/short_answer]`.

For MCQ, the student would need to know the options. Two clean approaches within the 4-table constraint:
- Add an `options` TEXT field to questions (comma-separated, only populated for MCQ type)
- Have the question_text itself contain the options as part of the text (e.g., "What causes inflation? A) Supply shock B) Demand pull C) Both D) Neither")

**I recommend adding an `options` field to the questions table** — it's a single field, keeps to 4 tables, and the student acknowledges the normalization trade-off. This is more practical than embedding options in question_text.

---

## Normalization Walkthrough Design

The normalization section needs to show the journey from unnormalized to 3NF. Here is how to structure it:

### Unnormalized Form (UNF)
Show what happens if you try to put everything in one table:

```
REVISION_DATA(
    video_url, video_title, channel_name, date_added,
    question_1_text, question_1_timestamp, question_1_answer, question_1_feedback,
    question_2_text, question_2_timestamp, question_2_answer, question_2_feedback,
    ...
    session_date, session_score,
    answer_1_response, answer_1_correct,
    answer_2_response, answer_2_correct,
    ...
)
```

Problems to highlight:
- **Repeating groups**: question_1, question_2, etc. — what if a video has 7 questions? 15? The table structure changes.
- **Redundancy**: video_title repeated on every row that references the same video.
- **Update anomalies**: changing a video's title means finding and updating every row.
- **Insertion anomaly**: can't add a video without immediately having a session and answers.
- **Deletion anomaly**: deleting the last session for a video could delete the video's metadata.

### First Normal Form (1NF)
Eliminate repeating groups by putting each question and answer in its own row. But this creates massive redundancy — video metadata repeated on every row.

Show a sample of what this looks like:
```
| video_title | channel | question_text | timestamp | correct_answer | session_date | student_answer | is_correct |
```
The same video_title and channel appear on every row for that video. The same question_text appears every time that question is answered.

### Second Normal Form (2NF)
Remove partial dependencies. If we had a composite key (video_id + question_id + session_id), then video_title depends only on video_id (partial dependency). Split into separate tables where each non-key attribute depends on the WHOLE primary key.

This is where the split into videos, questions, sessions, and answers becomes necessary.

### Third Normal Form (3NF)
Check for transitive dependencies. In our four-table schema:
- In `videos`: all attributes (youtube_id, title, channel_name, url, date_added) depend directly on video_id. No transitive dependencies.
- In `questions`: all attributes depend directly on question_id. video_id is a foreign key, not a transitive dependency source. question_text doesn't determine anything else.
- In `sessions`: all attributes depend directly on session_id. video_id is a foreign key. score depends on session_id directly (it's the score FOR that session).
- In `answers`: all attributes depend directly on answer_id. session_id and question_id are foreign keys. student_answer doesn't determine is_correct transitively — is_correct is independently stored (calculated at insert time, not derived).

**One potential 3NF concern to address:** Does `channel_name` in videos transitively depend on `youtube_id`? Technically, a YouTube channel name is determined by the channel, not the video. But we're storing it as a display attribute of the video record (which channel published it), not maintaining a separate channels entity. Since this is a single-user revision tool with perhaps 10-20 videos, a separate channels table would be over-engineering. The student should note: "I considered whether channel_name should be in a separate channels table, but since I'm just displaying it alongside the video title and never querying by channel, it would add complexity for no benefit."

**Critical note on the score field:** The `score` field in sessions is a calculated value that COULD be derived from `COUNT(*) FROM answers WHERE session_id = X AND is_correct = 1`. Storing it directly is technically denormalization. The student should address this: "I store the score directly in the sessions table even though I could calculate it from the answers each time. This means I don't have to run an aggregate query every time someone views the progress page. Since the score is only written once when the session completes and never updated after that, there's no risk of it going out of sync with the answers."

---

## Key SQL Queries Design

Five queries that demonstrate range of SQL skills at A-level appropriate level:

### Query 1: Get all questions for a video, ordered by timestamp
```sql
SELECT question_id, timestamp_seconds, question_text, correct_answer,
       feedback_text, question_type
FROM questions
WHERE video_id = ?
ORDER BY timestamp_seconds ASC;
```
**Purpose:** Used by `/watch/<video_id>` and `/api/checkpoints/<video_id>` to load checkpoint data. The ORDER BY ensures questions appear in video chronological order.
**SC connection:** Enables SC1 (checkpoint pausing) and SC11 (pre-loading for <3 second display).

### Query 2: Insert a new session record
```sql
INSERT INTO sessions (video_id, start_time, total_questions, completed)
VALUES (?, CURRENT_TIMESTAMP, ?, 0);
```
**Purpose:** Called when a student starts watching a video. Creates the session record that answers will be linked to. `completed` starts as 0 (false) and gets updated when the session finishes.
**SC connection:** Enables SC8 (cross-session tracking) by creating the session entity.

### Query 3: Insert an answer record
```sql
INSERT INTO answers (session_id, question_id, student_answer, is_correct, answered_at)
VALUES (?, ?, ?, ?, CURRENT_TIMESTAMP);
```
**Purpose:** Called by `/api/submit-answer` every time a student submits an answer. Note `is_correct` is calculated by Flask's answer evaluation logic BEFORE insertion — the database just stores the result.
**SC connection:** Enables SC3 (immediate feedback — the is_correct value is returned to the browser), SC7 (session summary — aggregated later), SC8 (cross-session data).

### Query 4: Calculate session score (aggregate query)
```sql
SELECT COUNT(*) AS total_answered,
       SUM(is_correct) AS correct_count
FROM answers
WHERE session_id = ?;
```
**Purpose:** Calculates the score when a session completes. `SUM(is_correct)` works because is_correct is stored as 0 or 1 — summing gives the count of correct answers. This result gets written back to the sessions table.
**SC connection:** Directly enables SC7 (session performance summary).

**Note for the student-writer:** This query demonstrates an aggregate function with SUM and COUNT, which is A-level SQL content. The trick of SUM on a 0/1 integer column is worth explaining because it shows understanding of how boolean-as-integer works in SQLite.

### Query 5: Get progress history (JOIN query)
```sql
SELECT sessions.session_id, sessions.start_time, sessions.score,
       sessions.total_questions, videos.title
FROM sessions
JOIN videos ON sessions.video_id = videos.video_id
WHERE sessions.completed = 1
ORDER BY sessions.start_time DESC;
```
**Purpose:** Used by `/progress` to display all completed sessions with video titles. The JOIN connects sessions to videos so we can show the video title without a separate query. ORDER BY start_time DESC shows most recent sessions first.
**SC connection:** Directly enables SC8 (cross-session progress tracking).

**Note for the student-writer:** This is the most complex query and demonstrates a JOIN, which is a key A-level SQL skill. The examiner needs to see at least one JOIN in the design.

### Optional Query 6: Get detailed results for a session summary
```sql
SELECT questions.question_text, questions.correct_answer, questions.feedback_text,
       answers.student_answer, answers.is_correct
FROM answers
JOIN questions ON answers.question_id = questions.question_id
WHERE answers.session_id = ?
ORDER BY questions.timestamp_seconds ASC;
```
**Purpose:** Used by `/summary/<session_id>` to show per-question breakdown. JOINs answers with questions to get the question text alongside what the student answered. Ordered by timestamp so the breakdown follows the video order.
**SC connection:** Enables the detailed portion of SC7 (session summary showing which questions were right/wrong with feedback).

**Recommendation:** Include all 6 queries. The first 5 are essential; the 6th demonstrates a second JOIN and adds completeness. Six queries is not excessive — each serves a distinct purpose and maps to a specific route.

---

## Design Decisions Analysis

### Decision 1: INTEGER seconds for timestamps

**Options:**
- A) Store as INTEGER (seconds from video start): `timestamp_seconds = 120`
- B) Store as formatted TEXT string: `timestamp = "2:00"` or `"00:02:00"`

**Recommendation: A (INTEGER)**

Reasoning chain:
1. The YouTube IFrame Player API's `getCurrentTime()` method returns a floating-point number in seconds (e.g., 120.45).
2. The checkpoint synchronization algorithm (2.3) needs to compare the current playback time against checkpoint timestamps.
3. Comparing integers is a simple `>=` operation. Comparing formatted strings would require parsing them back into numbers first — extra processing for no benefit.
4. INTEGER comparisons are simpler to write, debug, and understand.
5. Converting seconds to a display format (e.g., "2:00") for the UI is trivial and can be done in JavaScript when needed.

**What the student-writer should say:** "I store timestamps as whole seconds rather than formatted strings like '2:00' because the YouTube API gives me the current time in seconds, and my checkpoint algorithm needs to compare numbers. Storing them as seconds means I can just check `if currentTime >= checkpoint.timestamp` without having to convert anything. If I need to display '2:00' to the student, I can convert it in JavaScript."

### Decision 2: Separate answers and sessions tables

**Options:**
- A) Two tables: sessions (with score) + answers (individual responses)
- B) One table: sessions (with score only, no individual answer records)
- C) One table: answers (with session data repeated on each row)

**Recommendation: A (two tables)**

Reasoning chain:
1. SC7 requires a session summary — this needs an overall score (sessions table) AND per-question breakdown (answers table).
2. If we only stored the final score (option B), we couldn't show "you got question 3 wrong, here's what you should have said" on the summary page. That's most of the value of the summary.
3. If we embedded session data on every answer row (option C), we'd repeat start_time, video_id, completed status on every answer — classic 2NF violation.
4. 2.1 already decided to save each answer immediately via AJAX. Having an answers table is the natural storage destination.
5. The sessions table aggregates what answers detail. They serve different access patterns: "how did I do overall?" vs. "what did I get wrong on question 3?"

**What the student-writer should say:** "I split session data across two tables because I need both the overall picture and the details. The sessions table tells me 'you scored 5 out of 7 on Tuesday' for the progress page. The answers table tells me 'you got question 3 wrong and wrote X instead of Y' for the session summary. If I only kept the score, I couldn't give the specific feedback that Mrs. Patterson and Jordan both said matters."

### Decision 3: Store video metadata locally

**Options:**
- A) Store title, channel_name in the videos table
- B) Only store youtube_id, fetch title/channel from YouTube Data API each time

**Recommendation: A (store locally)**

Reasoning chain:
1. The YouTube Data API requires an API key, has daily quota limits, and adds network latency.
2. 1.5 (Hardware & Software Requirements) explicitly chose YouTube URL input over the Data API to avoid API key complexity.
3. If the student pastes a URL, Flask can extract the youtube_id and the student types the title/channel when adding the video. Or Flask could do a one-time lightweight fetch from the YouTube oEmbed endpoint (which doesn't require an API key) to get the title.
4. Storing locally means the home page and progress page can display video titles instantly from the database without any API calls.
5. If a video's title changes on YouTube, our stored title becomes stale — but for a revision tool, this is irrelevant. The student chose the video by its content, not its title.

**What the student-writer should say:** "I store the video title and channel name in my database rather than fetching them from YouTube every time because it avoids needing a YouTube API key, which would add complexity. The student enters the title when they add a video, or I could grab it once from YouTube's oEmbed endpoint. After that, it's in the database and loads instantly."

### Decision 4: AUTOINCREMENT integer primary keys

**Options:**
- A) INTEGER PRIMARY KEY AUTOINCREMENT for all tables
- B) Use youtube_id as the primary key for videos, composite keys elsewhere
- C) UUID/random string identifiers

**Recommendation: A (AUTOINCREMENT)**

Reasoning chain:
1. AUTOINCREMENT generates sequential, unique integers automatically — the developer never has to think about ID generation.
2. Foreign key references are simple integers (sessions.video_id = 5) rather than text strings (sessions.video_id = "dQw4w9WgXcQ").
3. INTEGER comparisons in JOINs are marginally faster than TEXT comparisons, though at this scale it's negligible.
4. youtube_id could theoretically be the videos primary key, but using a separate video_id keeps the internal system independent of YouTube's ID format. If YouTube ever changed their ID format (unlikely but possible), only the youtube_id field would need updating.
5. AUTOINCREMENT is the standard SQLite pattern and what students learn in A-level CS.
6. UUIDs (option C) are overkill — they're 36-character strings designed for distributed systems. This is a single-user SQLite database.

**What the student-writer should say:** "Every table uses an auto-incrementing integer as its primary key. I considered using the YouTube video ID as the primary key for the videos table since it's already unique, but keeping a separate numeric ID means all my foreign keys are simple integers and the system doesn't depend on YouTube's ID format."

### Decision 5: SQLite datetime storage as TEXT (ISO 8601)

This is a subtle decision the student should address briefly:

SQLite doesn't have a dedicated DATETIME type. Dates can be stored as:
- TEXT in ISO 8601 format ("2026-02-12T14:30:00") — human-readable, sortable as text, works with SQLite date functions
- INTEGER as Unix timestamp (1739367000) — compact, easy to compare, but not human-readable
- REAL as Julian day number — nobody uses this

**Recommendation: TEXT (ISO 8601)**. It's readable in the database, sorts correctly as text, and SQLite's built-in date functions work with it. `DEFAULT CURRENT_TIMESTAMP` automatically generates ISO 8601 format.

### Decision 6: The `completed` and `is_correct` boolean representation

SQLite has no BOOLEAN type. Values are stored as INTEGER 0 or 1. The student should note this: "SQLite doesn't have a boolean type, so I use INTEGER where 0 means false and 1 means true. This works well because I can use SUM(is_correct) to count the number of correct answers — adding up all the 1s gives me the total."

### Decision 7: MCQ options storage

As analyzed above, add an `options` TEXT field to the questions table that stores comma-separated option strings for MCQ questions and is NULL for short_answer questions.

```
options | TEXT | NULL (only used for MCQ) | "Supply shock,Demand pull,Both,Neither" |
```

The student should acknowledge: "For multiple choice questions I store the options as a comma-separated string in one field. This isn't perfectly normalized — technically each option should be in its own row in a separate table — but for 3-4 options per question, a fifth table felt like overcomplicating things for no real benefit."

---

## Entity-Relationship Diagram Specification

The ERD should use crow's foot notation (OCR standard). Here are the relationships to show:

```
videos ||--o{ questions : "has"
videos ||--o{ sessions : "has"
sessions ||--o{ answers : "contains"
questions ||--o{ answers : "is answered in"
```

Notation guide:
- `||` = exactly one (mandatory)
- `o{` = zero or many (optional many)

Reading the relationships:
- One video has zero or many questions (zero because a newly added video might not have questions yet)
- One video has zero or many sessions
- One session contains zero or many answers (zero when session just started)
- One question is answered in zero or many answers (zero if that question hasn't been reached in any session, many across multiple sessions)

**Important note for the student-writer:** The ERD should be drawn as a diagram (not ASCII art). Describe it textually in the pipeline output; Alejandro will draw it using a tool or by hand. The description should specify:
- Four entity boxes with their field names listed
- Primary keys marked (PK)
- Foreign keys marked (FK)
- Relationship lines with crow's foot notation
- Relationship labels

---

## Normalization Presentation Strategy

The normalization walkthrough needs to feel like a student discovering WHY splitting into tables matters, not like a textbook recitation of Codd's rules.

**Recommended narrative arc:**
1. Start with "what if I put everything in one table?" — show the flat table with sample data.
2. Identify the problems: "The video title 'Photosynthesis Explained' appears 15 times — once for every answer to every question in every session. If I wanted to update the title, I'd have to change 15 rows."
3. Show the split: "So I moved the video information into its own table and just reference it with a video_id."
4. Name the normal forms AFTER showing the reasoning: "I later learned that this process has a name — normalization — and my final design is in what's called third normal form."
5. Briefly confirm 2NF and 3NF: show that every non-key field depends on the whole key and nothing else.

**Sample data to use in the walkthrough:**
- A video: "Photosynthesis Explained" by "FreeScienceLessons" — relatable A-level content
- 2-3 questions at different timestamps
- 2 sessions with different scores
- 4-6 answer records across those sessions

Using concrete, relatable data makes the normalization walkthrough vivid rather than abstract.

---

## Flags and Concerns

### [FLAG: Consistency with 2.1 naming]
The 2.1 text uses "responses" in the data stores (D4) conceptually but the master plan section 2.2 uses "responses" as the table name. The task specification says "answers" as the table name. **Decision needed: use "answers" as the table name** since that's what the task specifies and it's clearer ("answer" is what the student gives; "response" could mean server response in a web context). The student-writer should use "answers" consistently and if 2.1 said "responses" anywhere, note the rename naturally: "I called this table 'answers' rather than 'responses' because it's clearer — 'response' could mean the server's response in web development."

Actually, re-reading 2.1 carefully: it says "D4: Answers" in the DFD. Good — no inconsistency. The master plan's section 2.2 description says "Responses" but the DFD says "Answers." The table should be called `answers` to match the DFD.

### [FLAG: Score denormalization needs explicit acknowledgment]
The `score` field in sessions duplicates information derivable from the answers table. This MUST be acknowledged and justified, or a sharp examiner might think the student doesn't understand normalization. The justification (performance on progress page, written once and never updated) is solid.

### [FLAG: total_questions captures snapshot]
The `total_questions` field in sessions records how many questions existed for that video at the time the session started. If the student later adds more questions to the video, old sessions still show the correct total for their time. This is a subtle design decision worth explaining.

### [FLAG: MCQ options field is a controlled 1NF violation]
If the student adds an `options` field with comma-separated values, this should be acknowledged as a 1NF concern and justified. This is good mark-scheme material because it shows the student UNDERSTANDS the rules well enough to know when a pragmatic exception is acceptable.

### [FLAG: No CASCADE DELETE discussion needed]
The task specification says no cascading deletes discussion. However, the student should briefly note what happens if a video is deleted: "If I delete a video, the questions, sessions, and answers for that video would become orphaned. In practice, I won't implement video deletion in the first version — once a video is added, it stays." This is honest, scope-appropriate, and avoids needing to explain CASCADE.

### [FLAG: Word budget]
Master plan says 600-900 words for 2.2. This is TIGHT given:
- ERD description (the diagram itself is visual, but needs textual explanation)
- Normalization walkthrough (~200-250 words)
- Data dictionary (mostly tabular, low word count)
- SQL queries (~150 words of explanation around them)
- Design decisions (~200-250 words)
- Relationship justification (~100-150 words)

Total prose is likely 600-900 words with significant tabular/code content that doesn't count toward word budget. This should be fine.

### [FLAG: No FOREIGN KEY enforcement note]
SQLite does NOT enforce foreign keys by default. You have to run `PRAGMA foreign_keys = ON;` at connection time. This is a Development detail, not a Design detail. But the student-writer might mention: "SQLite requires foreign key enforcement to be turned on manually, which I'll handle when setting up the database connection." This shows technical awareness without going into implementation detail.

---

## Success Criteria Traceability

Every success criterion must have a clear path through the database design:

| SC# | How the database enables it |
|-----|---------------------------|
| SC1 (Checkpoint pause) | questions table stores timestamp_seconds — the sync algorithm reads these to know when to pause |
| SC2 (Application questions) | question_text field stores the question; question_type distinguishes MCQ from short answer. The database stores whatever questions the student creates — quality depends on the student, not the schema |
| SC3 (Immediate feedback) | answers.is_correct stored immediately; questions.correct_answer used for comparison |
| SC4 (Constructive feedback) | questions.feedback_text stores the explanation shown after incorrect answers |
| SC5 (Video selection) | videos table stores selected videos with metadata for the home page |
| SC6 (YouTube works) | videos.youtube_id stores the YouTube identifier used to load the IFrame player |
| SC7 (Session summary) | sessions table stores overall score; answers table stores per-question detail; Query 4 calculates score; Query 6 gets detailed breakdown |
| SC8 (Progress tracking) | sessions table stores historical sessions; Query 5 retrieves progress with JOINed video titles |
| SC9 (Completion indicator) | sessions.completed flag marks when session is done |
| SC10 (Question creation) | questions table accepts INSERT for new questions; the /create route writes to it |
| SC11 (3-second load) | Query 1 retrieves all questions at page load; pre-loaded into browser memory per 2.1 design |
| SC12 (Chrome + Firefox) | No database impact — browser compatibility is a frontend concern |
| SC13 (No-instructions UI) | No direct database impact — UI design concern |

SC12 and SC13 have no database component, which is expected. The database design contributes to 11 of 13 success criteria.

---

## Recommendation

**Use Pathway 1 (four tables) with these specifics:**

1. **Four tables exactly:** videos, questions, sessions, answers — matching D1-D4 from the DFD.

2. **Add an `options` field to questions** for MCQ support. Acknowledge the 1NF trade-off.

3. **Keep the `score` field in sessions** as intentional denormalization. Acknowledge and justify.

4. **Use INTEGER for timestamps, TEXT (ISO 8601) for dates, INTEGER 0/1 for booleans.** Explain the SQLite type constraints.

5. **Include 5-6 SQL queries** demonstrating: SELECT with WHERE and ORDER BY, INSERT, aggregate (COUNT + SUM), JOIN, and a second JOIN for the detailed summary. This covers the full range of A-level SQL.

6. **Normalization walkthrough should be narrative, not textbook.** Start with the bad single-table version, show why it's bad with concrete data, then show how splitting fixes each problem. Name the normal forms AFTER the reasoning.

7. **Design decisions should be woven through the section** rather than in a separate "decisions" block. When introducing timestamp_seconds, explain why it's INTEGER right there. When introducing the score field, explain the denormalization right there. This is more natural and authentic.

8. **ERD should be described for Alejandro to draw** — specify the four entities, their fields, PK/FK markers, and crow's foot relationships.

**Reasoning chain:** The four-table schema is the simplest design that fully supports all 13 success criteria, maintains 3NF (with one justified exception), matches the DFD from 2.1, and demonstrates the exact technical depth the OCR examiner expects. Any fewer tables would under-demonstrate normalization; any more would over-engineer for A-level scope.

---

## Detailed Deliverables for Downstream Agents

### For the Gateway Agent / Student-Writer:

**Structure the 2.2 section as follows:**

1. **Opening paragraph** (~50-80 words): Bridge from 2.1. "The four data stores from my DFD map to four database tables..." Show the student-thinking moment about why not one big table.

2. **ERD description** (~80-100 words + diagram placeholder): Describe the four entities and their relationships. Alejandro draws the actual ERD.

3. **Normalization walkthrough** (~200-250 words): Start with flat table, show problems with sample data, progressively split, name normal forms after showing reasoning.

4. **Data dictionary** (4 tables, mostly tabular): One table per entity with Field | Type | Constraints | Validation | Purpose columns. ~50 words of connecting prose between tables.

5. **Key SQL queries** (~150-200 words + 5-6 code blocks): Show each query with 1-2 sentences explaining purpose and which route/SC it serves.

6. **Design decisions woven throughout** — not a separate section. Each decision explained at the point where it's relevant.

**Total estimated: ~600-800 words of prose + tables + SQL code blocks + ERD placeholder**

### Key Voice Notes:
- Show the journey: "I started with one table, then realised..."
- Reference stakeholders naturally: "The detailed summary that Mrs. Patterson and Jordan both wanted requires storing each individual answer, not just the final score"
- Reference 2.1 explicitly: "The four data stores from my DFD..."
- Acknowledge trade-offs honestly: "This isn't perfectly normalized, but..."
- Keep SQL comments minimal — explain in prose, not in SQL comments

### Status: [STATUS: ready]

The analysis is complete. All sub-problems are decomposed, all design decisions are analyzed with clear recommendations, the schema is fully specified, normalization approach is planned, SQL queries are drafted, and success criteria traceability is verified. The next agent in the pipeline can proceed.
