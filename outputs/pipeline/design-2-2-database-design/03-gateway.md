# Gateway Brief: Section 2.2 Database Design

**Pipeline inputs:** Deep-thinker (01), Spec-checker (02), Authenticity (02)
**Upstream status:** Spec-checker PASS WITH NOTES, Authenticity VOICE_ISSUE (substance correct, presentation needs transformation)
**Target output:** `/outputs/design/2-2-database-design.md`

---

## SECTION: Design 2.2 — Database Design

## OUTCOME

This section should show that Alejandro understands WHY his data needs to be structured across four related tables, HOW he arrived at that structure through practical reasoning (not textbook procedure), and that he can design SQL queries that serve the specific needs of his application. The reader should come away understanding that this student genuinely worked through the design decisions — trying things, hitting problems, and learning from the process — rather than copying a schema from a reference document.

The examiner should see: an ERD with crow's foot notation, a normalization walkthrough grounded in concrete data, a complete data dictionary for four tables, and 5-6 SQL queries that demonstrate A-level range (SELECT/INSERT/JOIN/aggregates). All of this must trace back to the four data stores (D1-D4) from 2.1's DFD.

---

## MARK OPPORTUNITIES

- **Band 3 "key variables, data structures identified with clear justification"**: The data dictionary IS this requirement. Four tables with field-level type/constraint/purpose justification. Every field should have a reason for existing.
- **Band 3 "thorough decomposition with clear justification for decisions"**: Design decisions woven through the section (not in a separate block). When introducing `timestamp_seconds`, explain INTEGER vs TEXT right there. When introducing `sessions.score`, explain the denormalization right there.
- **Normalization understanding as curriculum knowledge applied**: 1NF/2NF/3NF walkthrough shows the OCR specification content applied to a real project. The key is showing understanding of the PRINCIPLES (not just the labels).
- **Conscious trade-off acknowledgment = Band 3 differentiator**: Three trade-offs exist: (1) score denormalization in sessions, (2) MCQ options as comma-separated text (controlled 1NF violation), (3) channel_name staying in videos rather than a separate channels table. Acknowledging these shows understanding of rules well enough to know when pragmatic exceptions are acceptable.
- **SQL range demonstration**: 6 queries covering SELECT with WHERE/ORDER BY, INSERT, aggregate (COUNT + SUM), and JOIN (appears twice). This is exactly the range OCR expects.
- **DFD-to-tables traceability**: Explicit connection between D1-D4 from 2.1 and the four database tables. Shows design coherence across sections.

---

## STRUCTURE AND WORD BUDGET

**Total target: 600-800 words of prose + tables + SQL code blocks + ERD placeholder**

Tables and SQL code blocks do NOT count toward the word budget. The prose target is tight -- every sentence must earn its place.

### Part 1: Opening Bridge (~60 words)

**What this achieves:** Connects 2.2 to 2.1's DFD. Shows the student questioned whether four tables were necessary before confirming.

**Content to cover:**
- Reference back to 2.1's four data stores (D1: Videos, D2: Questions, D3: Sessions, D4: Answers)
- Brief moment of "I wondered whether I'd actually need four separate tables"
- Quick confirmation: trying to combine them showed why they needed to stay separate

**Voice register:** Casual backward reference. "Back in 2.1..." or "When I was working through the data flow..." NOT "As specified in Section 2.1, the four data stores map directly to..."

**Bridge from 2.1's closing line:** 2.1 ends with "the next step is designing the database tables that the four data stores map to." So 2.2 opens by fulfilling that promise.

---

### Part 2: ERD Description (~80 words + diagram placeholder)

**What this achieves:** Gives the examiner a visual overview of the schema before diving into detail. Shows understanding of entity-relationship modeling with crow's foot notation.

**Content to cover:**
- State that an ERD was drawn (past tense -- Alejandro describes the finished diagram)
- Four entity boxes with fields listed, PK/FK marked
- Crow's foot notation explained casually: "the thing that looks like a chicken foot at the end of a line" or similar
- Walk through the four relationships:
  - One video -> many questions
  - One video -> many sessions
  - One session -> many answers
  - One question -> many answers (across different sessions)
- End with insight: the answers table sits at the intersection of sessions and questions

**Diagram placeholder:** `*[Figure 2.2a: Entity-Relationship Diagram]*` -- Alejandro draws this as an actual diagram, the prose describes what is in it.

**Voice register:** Descriptive, walking the reader through a diagram. NOT assembly instructions ("The ERD should contain...").

---

### Part 3: Normalization Walkthrough (~220 words)

**What this achieves:** Demonstrates understanding of normalization as curriculum knowledge applied to a real problem. This is the section's analytical centrepiece.

**CRITICAL: This must be a DISCOVERY NARRATIVE, not a textbook recitation.**

**The narrative arc:**

1. **Start with the mess** (~60 words): "I started by imagining what would happen if everything was in one table." Show the flat table problem using concrete data. Use "Photosynthesis Explained" by FreeScienceLessons as the example video. If it has 5 questions and gets watched 3 times, the title appears in 15 rows. Show the redundancy problem visually (a small sample table or description).

2. **Feel the pain** (~40 words): What goes wrong? The same title repeated 15 times. Updating a typo means changing 15 rows. Adding a video without a session for it yet is impossible. These are the anomalies -- but describe them as PROBLEMS, not as "insertion/update/deletion anomalies."

3. **Split progressively** (~60 words): "So I pulled the video information into its own table..." Show how the split solves each problem. Videos get their own table. Questions belong to videos but are separate entities. Sessions and answers record what happens during watching.

4. **Name the normal forms AFTER** (~30 words): "I later learned this process has a name -- normalisation -- and my final design is in third normal form (3NF)." Brief confirmation that every non-key field depends on its own primary key and nothing else.

5. **Acknowledge the score exception** (~30 words): The `score` field in sessions is derived data. Weave in the Mr. Chen reference here: "I checked with Mr. Chen whether storing a calculated value breaks normalisation." His response: fine if justified. Justify it (written once, never updated, avoids recalculating on every progress page load).

**AVOID in this section:**
- "Unnormalized Form (UNF)" as a heading
- "First Normal Form (1NF)" / "Second Normal Form (2NF)" / "Third Normal Form (3NF)" as section headers
- "Remove partial dependencies" / "Check for transitive dependencies" as stand-alone textbook phrases
- "Functional dependencies" (too formal for student voice)
- Structuring the walkthrough BY normal form (1NF section, 2NF section, 3NF section)

**USE instead:**
- Normal form labels as inline references after showing the reasoning
- Problem-first language: "the title appeared 15 times" not "repeating groups violate 1NF"
- Student discovery: "I realised" / "that's when it became obvious" / "I later learned this is called..."

---

### Part 4: Data Dictionary (~30 words of connecting prose + 4 tables)

**What this achieves:** Complete field-level specification that a third party could implement from. This is the core evidence for "key variables/data structures identified with clear justification."

**Four tables to include, in this order:**

#### Table: videos
| Field | Type | Constraints | Validation | Purpose |
|-------|------|-------------|------------|---------|
| video_id | INTEGER | PRIMARY KEY AUTOINCREMENT | Auto-generated | Unique identifier for each video |
| youtube_id | TEXT | NOT NULL, UNIQUE | 11-character string | YouTube video identifier for the IFrame player |
| title | TEXT | NOT NULL | Non-empty string | Video title for display on home and progress pages |
| channel_name | TEXT | NOT NULL | Non-empty string | Channel name shown alongside the title |
| url | TEXT | NOT NULL | Valid YouTube URL | Full URL for linking back to YouTube |
| date_added | TEXT | NOT NULL, DEFAULT CURRENT_TIMESTAMP | ISO 8601 format | When the video was added to the system |

#### Table: questions
| Field | Type | Constraints | Validation | Purpose |
|-------|------|-------------|------------|---------|
| question_id | INTEGER | PRIMARY KEY AUTOINCREMENT | Auto-generated | Unique identifier for each question |
| video_id | INTEGER | NOT NULL, FK -> videos | Must reference existing video | Links this question to its video |
| timestamp_seconds | INTEGER | NOT NULL, CHECK >= 0 | Non-negative integer | When in the video this question should trigger |
| question_text | TEXT | NOT NULL | Non-empty string | The question displayed to the student |
| correct_answer | TEXT | NOT NULL | Non-empty string | The answer to check against |
| feedback_text | TEXT | NOT NULL | Non-empty string | Explanation shown after answering |
| question_type | TEXT | NOT NULL, DEFAULT 'short_answer' | 'mcq' or 'short_answer' | Whether this is multiple choice or free text |
| options | TEXT | NULL | Comma-separated, only for MCQ | Multiple choice options (e.g. "Mitosis,Meiosis,Both,Neither") |

#### Table: sessions
| Field | Type | Constraints | Validation | Purpose |
|-------|------|-------------|------------|---------|
| session_id | INTEGER | PRIMARY KEY AUTOINCREMENT | Auto-generated | Unique identifier for each session |
| video_id | INTEGER | NOT NULL, FK -> videos | Must reference existing video | Which video this session is for |
| start_time | TEXT | NOT NULL, DEFAULT CURRENT_TIMESTAMP | ISO 8601 format | When the session began |
| end_time | TEXT | NULL | ISO 8601 format or NULL | When the session completed (NULL if incomplete) |
| score | INTEGER | NULL | Non-negative or NULL | Correct answer count (NULL until session complete) |
| total_questions | INTEGER | NOT NULL | Positive integer | How many checkpoints were in this session |
| completed | INTEGER | NOT NULL, DEFAULT 0 | 0 or 1 | Whether the session is finished (SQLite has no BOOLEAN) |

#### Table: answers
| Field | Type | Constraints | Validation | Purpose |
|-------|------|-------------|------------|---------|
| answer_id | INTEGER | PRIMARY KEY AUTOINCREMENT | Auto-generated | Unique identifier for each answer |
| session_id | INTEGER | NOT NULL, FK -> sessions | Must reference existing session | Which session this answer belongs to |
| question_id | INTEGER | NOT NULL, FK -> questions | Must reference existing question | Which question was answered |
| student_answer | TEXT | NOT NULL | Non-empty string | What the student typed or selected |
| is_correct | INTEGER | NOT NULL | 0 or 1 | Whether the answer was correct (0=wrong, 1=correct) |
| answered_at | TEXT | NOT NULL, DEFAULT CURRENT_TIMESTAMP | ISO 8601 format | When the answer was submitted |

**Connecting prose between tables:**

Between videos and questions: ONE sentence noting that `timestamp_seconds` is stored as INTEGER because the YouTube API returns time in seconds, and comparing numbers is simpler than parsing formatted strings like "2:00". This is a design decision woven in naturally.

Between questions and sessions: ONE sentence noting the `options` field for MCQ and acknowledging the 1NF trade-off: "This isn't perfectly normalised -- technically each option should be its own row in a separate table -- but for 3-4 options per question, a fifth table felt like overkill."

Between sessions and answers: ONE sentence noting that `score` and `total_questions` are intentionally stored even though they could be calculated. Brief justification (avoids recalculating on progress page, written once, never updated). This is where the denormalization acknowledgment lives naturally.

Also note the SQLite boolean situation: "SQLite doesn't have a boolean type, so `completed` and `is_correct` use INTEGER where 0 means false and 1 means true."

**AVOID:**
- Describing every field's purpose in prose AND in the table (the table does the work)
- Separate "Design Decisions" block after the tables (decisions live IN the connecting prose)
- SC traceability table (weave SC references into query explanations instead)

---

### Part 5: Key SQL Queries (~170 words + 6 code blocks)

**What this achieves:** Demonstrates SQL skills at A-level (SELECT/INSERT/JOIN/aggregates) while showing that each query solves a specific application need.

**CRITICAL FRAMING: Each query is introduced as solving a problem, not documenting an endpoint.**

The pattern is: "When [thing happens], I need to [get/save data], so I wrote..." NOT "Query 1: Purpose: Retrieve checkpoint data."

**Six queries, each with 1-3 sentences of explanation:**

**Query 1 -- Loading checkpoint data:**
Frame: "When the video player page loads, I need to grab all the questions for that video so the JavaScript can check them against the current playback time."
```sql
SELECT question_id, timestamp_seconds, question_text,
       correct_answer, feedback_text, question_type, options
FROM questions
WHERE video_id = ?
ORDER BY timestamp_seconds ASC;
```
Explain ONE element deeply: The `ORDER BY timestamp_seconds ASC` ensures questions come in video chronological order, so the first checkpoint appears first. The `?` is a placeholder that Flask fills in -- prevents SQL injection.

**Query 2 -- Starting a session:**
Frame: "When a student clicks 'Start' on a video, I need to create a session record that answers will be linked to."
```sql
INSERT INTO sessions (video_id, start_time, total_questions, completed)
VALUES (?, CURRENT_TIMESTAMP, ?, 0);
```
Explain ONE element: `completed` starts as 0 (false) and gets updated to 1 when the session finishes.

**Query 3 -- Saving an answer:**
Frame: "Every time a student submits an answer, it gets saved immediately -- I decided in 2.1 to use AJAX so partial progress isn't lost if the browser closes."
```sql
INSERT INTO answers (session_id, question_id, student_answer, is_correct, answered_at)
VALUES (?, ?, ?, ?, CURRENT_TIMESTAMP);
```
Explain ONE element: `is_correct` is calculated by Flask's answer-checking logic BEFORE the insert -- the database just stores the result.

**Query 4 -- Calculating the score:**
Frame: "When the session ends, I need to calculate the final score."
```sql
SELECT COUNT(*) AS total_answered,
       SUM(is_correct) AS correct_count
FROM answers
WHERE session_id = ?;
```
Explain ONE element DEEPLY: The `SUM(is_correct)` trick. Since `is_correct` is 0 or 1, summing all the values gives the count of correct answers. "That feels like a bit of a trick, but it works." This is the query worth showing understanding of aggregate functions.

**Query 5 -- Progress history (JOIN):**
Frame: "The progress page needs to show all completed sessions with the video title, so I need to pull from two tables."
```sql
SELECT sessions.session_id, sessions.start_time, sessions.score,
       sessions.total_questions, videos.title
FROM sessions
JOIN videos ON sessions.video_id = videos.video_id
WHERE sessions.completed = 1
ORDER BY sessions.start_time DESC;
```
Explain ONE element: The JOIN connects sessions to videos so the video title appears alongside the score without a separate query. This is the query that demonstrates JOIN as an A-level SQL skill.

**Query 6 -- Session summary detail (second JOIN):**
Frame: "The summary page after finishing a session needs to show each question with what the student answered and whether they got it right."
```sql
SELECT questions.question_text, questions.correct_answer,
       questions.feedback_text, answers.student_answer, answers.is_correct
FROM answers
JOIN questions ON answers.question_id = questions.question_id
WHERE answers.session_id = ?
ORDER BY questions.timestamp_seconds ASC;
```
Explain ONE element: Ordered by `timestamp_seconds` so the breakdown follows the same order as the video. This query powers the detailed session summary.

**AVOID in this section:**
- "Query 1: Purpose:" / "Query 2: Purpose:" labeling
- Explaining every clause of every query (pick ONE interesting element per query)
- Separate "SQL skills demonstrated" audit
- Traceability to success criteria as formal markers (weave naturally: "this powers the progress page" not "enables SC8")

---

### Part 6: Closing Bridge (~50 words)

**What this achieves:** Natural forward transition to 2.3 (Key Algorithms).

**Content:** With the database structure worked out, the next challenge is the algorithms that USE this data -- particularly the checkpoint synchronization algorithm that needs to continuously compare the video's current time against `timestamp_seconds` from the questions table.

**Voice:** Forward-looking but not procedural. NOT "The next section will describe..." but rather "The harder part is figuring out the algorithm that..."

---

## AUTHENTICITY GUIDANCE

### Discovery Moments to Weave In (5 required)

These are the moments that separate Band 2 "here is my schema" from Band 3 "here is how I ARRIVED at my schema." Each one should feel like a genuine learning moment, not a rehearsed beat.

1. **Flat table disaster** (Part 3, normalization): "I started by imagining everything in one table... the video title would appear 15 times." Must use concrete data (Photosynthesis Explained, 5 questions, 3 watches = 15 rows of redundancy).

2. **YouTube API gives seconds** (Part 4, between videos and questions tables): "My first instinct was to store timestamps as '2:00' because that's how they look. Then I realised the YouTube player gives me time in seconds, and my algorithm needs to compare numbers." Show the intuitive-but-wrong thought before the practical conclusion.

3. **SQLite boolean surprise** (Part 4, between sessions and answers tables): "SQLite doesn't actually have a boolean type -- that surprised me when I looked it up." Frame as discovery, not declaration.

4. **Mr. Chen denormalization check** (Part 3 or Part 4, score field): "I checked with Mr. Chen whether storing a calculated value breaks normalisation." Shows authentic learning behaviour -- students ASK teachers when uncertain.

5. **Score trade-off honesty** (Part 4, sessions table): Brief discomfort before justification. "The score field is a bit weird -- I could calculate it from the answers every time. But..." Show the tension before resolving it.

### Voice Rules

**The governing principle:** Design 2.2 is more technical and structured than Analysis, but still needs personality. One "that surprised me" or "this is a bit weird" per major subsection maintains humanity.

**Normalization walkthrough:** Lead with PROBLEMS, label with normal forms AFTER. The walkthrough should feel like solving a puzzle, not reciting a taxonomy.

**SQL queries:** Frame as "I need to [do X], so I wrote..." NOT "Query 1: Purpose: ..."

**Design decisions:** Show "my first instinct was X, then I realised Y" -- even when Y was obvious in hindsight.

**Technical knowledge:** Should sound DISCOVERED, not assumed. "I found out that SQLite..." not "SQLite does not..."

**Mr. Chen reference:** For validation of unconventional choices (score denormalization). One reference is enough -- do not overuse.

### Voice Transformation Table

| Deep-thinker / Spec-checker says | Student-writer should sound like |
|----------------------------------|----------------------------------|
| "The four data stores map directly to four tables" | "Back in 2.1, I split the data into four stores. Those four stores become four tables here" |
| "SQLite does NOT enforce foreign keys by default" | "One thing that surprised me was that SQLite doesn't automatically enforce foreign keys" |
| "This is a deliberate denormalization" | "The score field is a bit weird -- I could calculate it every time, but..." |
| "Eliminates repeating groups (1NF)" | "The same title appeared in 15 rows. So I pulled video info into its own table" |
| "Query demonstrates aggregate functions" | "The SUM trick is interesting -- since is_correct is 0 or 1, summing gives you the count" |
| "Enables SC7 (session summary)" | "This is what powers the summary page after finishing a session" |
| "Controlled 1NF violation for MCQ options" | "It's not perfectly normalised, but a fifth table just for options felt like overkill" |
| "INTEGER PRIMARY KEY AUTOINCREMENT" | "Every table uses an auto-incrementing number as its primary key" |
| "Foreign key references videos(video_id)" | "...and just references it with a video_id" |

### Terms to Use Naturally

These terms are A-level curriculum and should appear without definition:
- normalisation, first/second/third normal form, 3NF
- primary key, foreign key, one-to-many
- entity-relationship diagram, crow's foot notation
- aggregate function, JOIN
- SQL injection (brief mention with parameterized queries)

These terms should NOT appear:
- referential integrity
- ACID compliance
- denormalization strategy (say "trade-off" or "exception")
- functional dependencies
- cardinality (just say "one video can have many questions")
- traceability matrix

---

## AVOID

1. **Separate "Design Decisions" section:** Decisions must be woven INTO the data dictionary prose and normalization walkthrough. A standalone decisions block reads like documentation, not student thinking.

2. **Success criteria traceability table:** Do NOT include a formal SC-to-database mapping table. Weave SC references naturally into query explanations ("this powers the progress page" not "enables SC8").

3. **Textbook normalization structure:** Do NOT use 1NF/2NF/3NF as section headers. The normal forms are labels applied AFTER showing the reasoning, not an organizational framework.

4. **Query-as-documentation format:** "Query 1: Purpose: / Query 2: Purpose:" is instant authenticity death. Each query is introduced by the NEED it solves.

5. **Over-explaining every SQL clause:** Pick ONE interesting element per query and explain it. Do not narrate SELECT, FROM, WHERE, ORDER BY for every query.

6. **"Referential integrity" / "ACID compliance" / "functional dependencies":** These are university-level database terms. A strong A-level student understands the concepts but uses simpler language.

7. **Announcing computational thinking:** "This shows decomposition" / "demonstrates abstraction" -- the schema demonstrates it; the student does not announce it.

8. **CASCADE discussion:** Video deletion is not implemented in v1. One sentence: "Once a video is added, it stays." No need to explain cascading deletes.

9. **Stiff cross-references:** "As specified in Section 2.1" -- instead use "Back in 2.1..." or "When I was working through the data flow..."

10. **Foreign key PRAGMA in Design:** The `PRAGMA foreign_keys = ON;` requirement is Development detail. The student can note that "SQLite needs foreign key enforcement turned on manually" but should not go into connection-setup code.

---

## SPEC REMINDERS

- **OCR H446/03 Band 3:** "Key variables, data structures, and/or classes identified with clear justification for choices." The data dictionary IS this requirement.
- **OCR H446/03 Band 3:** "Thorough decomposition... clear justification for decisions made." Design decisions woven through the section.
- **OCR examiner guidance:** "If using a database, ERD with relationships, normalization discussion, and SQL structure." All three are present.
- **Normalization scope:** 3NF is the ceiling. No BCNF, 4NF, or beyond.
- **SQL scope:** SELECT, INSERT, JOIN, aggregate functions. No subqueries, CTEs, window functions, views, stored procedures, or triggers.
- **SQLite-specific:** Correct types are INTEGER, TEXT, REAL, BLOB. No VARCHAR(n), DATETIME, or BOOLEAN. Use INTEGER 0/1 for booleans, TEXT with ISO 8601 for dates.
- **DFD consistency:** The four tables MUST match D1-D4 from 2.1's DFD. Table name is `answers` (matching D4: Answers from 2.1), not `responses`.
- **Table count:** Exactly 4. No fifth table for MCQ options (use comma-separated text field with acknowledged trade-off). No fewer than 4 (would under-demonstrate normalization).
- **This section is DESIGN only:** No Python code (Development), no test cases (Testing), no wireframes (2.4), no algorithm pseudocode (2.3). SQL schema and queries are appropriate. `sqlite3` Python code is not.
- **Field names must be stable:** 2.3 (Key Algorithms), 2.5 (Data Structures), and 2.6 (Test Strategy) will reference these exact field names. Do not use placeholder names.

---

## CONTENT TIER SYSTEM

### Tier 1: Must Include (non-negotiable)
- Opening bridge from 2.1's DFD (D1-D4 -> four tables)
- ERD with crow's foot notation (diagram placeholder + description)
- Normalization walkthrough with concrete sample data
- All four data dictionary tables with complete field specifications
- All six SQL queries with need-based framing
- Score denormalization acknowledgment and justification
- MCQ options 1NF trade-off acknowledgment
- SQLite boolean explanation (INTEGER 0/1)
- INTEGER timestamp design decision
- Closing bridge to 2.3

### Tier 2: Should Include (strengthens marks)
- Mr. Chen reference for denormalization validation
- "Photosynthesis Explained" as concrete normalization example
- SQLite foreign key enforcement note (brief)
- `total_questions` as snapshot explanation
- Video deletion note ("once added, it stays")
- "First instinct was formatted strings" for timestamp decision

### Tier 3: Exclude (belongs elsewhere)
- CASCADE delete discussion (out of scope for v1)
- PRAGMA foreign_keys implementation code (Development)
- Python sqlite3 code (Development)
- Query optimization / indexing (beyond A-level)
- Formal SC traceability table (weave naturally instead)
- Answer-checking algorithm detail (2.3)
- Wireframe of summary/progress pages (2.4)
- In-memory data structure design for checkpoint list (2.5)

---

## CONTINUITY CHECKS

Before the student-writer finalizes, verify:
- [ ] Table name is `answers` (not `responses`) -- matches D4 from 2.1
- [ ] Field names are consistent with what 2.1 describes (youtube_id, timestamp_seconds, etc.)
- [ ] The score denormalization is explicitly acknowledged
- [ ] The MCQ options trade-off is explicitly acknowledged
- [ ] All six SQL queries use `?` placeholders (not string interpolation)
- [ ] The normalization walkthrough uses concrete data, not abstract descriptions
- [ ] Normal form labels appear AFTER reasoning, not as section structure
- [ ] No Python code appears (SQL only)
- [ ] The opening references 2.1's DFD explicitly
- [ ] The closing references 2.3's algorithms explicitly
- [ ] `completed` and `is_correct` are explained as INTEGER 0/1 (not BOOLEAN)
- [ ] Dates use TEXT with ISO 8601, not DATETIME
- [ ] The `options` field is included in the questions table

---

## REFERENCE: 2.1 Voice Calibration

The completed 2.1 sets the voice standard for Design sections. Key patterns to continue:

- **Opening:** "With [previous work] pinned down, I needed to figure out..." (purposeful, building on prior work)
- **Discovery:** "I initially tried... then realised..." (2.1 has: "I initially tried writing Flask code to pause the video, then realised that's impossible")
- **Technical explanation:** Plain language first, technical term after ("the YouTube player is a JavaScript object that only exists while the page is loaded -- reloading destroys it completely")
- **Trade-off honesty:** "The trade-off is... but..." (2.1 has: "the trade-off is that if someone opens developer tools, they could see correct answers. But this is a revision tool, not an exam")
- **Forward references:** Natural, not procedural ("I'll design that algorithm properly in Section 2.3" not "The next section will cover...")
- **SC references:** Natural inline ("pre-loading means questions appear instantly, which meets my three-second performance target") not checklist ("SC11 is addressed by...")

Match this voice. 2.2 should feel like the natural next chapter of the same student's thinking.
