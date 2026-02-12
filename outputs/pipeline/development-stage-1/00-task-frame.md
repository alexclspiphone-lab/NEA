# Task Frame: Development Stage 1 — Database Setup
**Pipeline:** development-stage-1
**Step:** 00
**Agent:** workflow-orchestrator
**Created:** 2026-02-12

---

## TASK

Build the database schema for the video learning tool. Create all four tables (`videos`, `questions`, `sessions`, `answers`) with correct field types, constraints, primary keys, foreign keys, and default values. Test that constraints work as designed. Then document the database setup process for Section 3.1 of the NEA.

---

## SECTION

**3. Development** — Stage 1 of 8

This is the first implementation stage. The database is the foundation for all other features — no routes, no video playback, no question management can work without these tables.

---

## SPEC REQUIREMENTS

**OCR H446/03 Development Section (AO3: 25 marks total)**

Band 3 (19-25 marks) requires:
- "The coded solution is well-organised with good use of techniques from Group A, B, or C of the specification"
- "Iterative development is evident with effective testing at each stage"
- "Code is annotated to explain key decisions and show understanding"

**For this stage specifically:**
- SQL schema creation (Group A technique)
- Constraints enforced at database level (data integrity)
- Normalised to 3NF (as designed in 2.2)
- Evidence of constraint testing (iterative validation)

**Cross-section requirements:**
- Table names, field names, data types must match Design 2.2 exactly
- SQL queries from 2.2 must work with this schema
- No deviations from design unless documented with justification

---

## SUCCESS CRITERIA

This stage is complete when:

1. **Code exists:** `database.py` file created with schema creation function
2. **Database created:** `video_learning.db` file exists with all 4 tables
3. **Schema matches design:** All fields, types, constraints from 2.2 implemented exactly
4. **Constraints tested:** Evidence that `CHECK`, `NOT NULL`, `UNIQUE`, `FOREIGN KEY` constraints work
5. **Documentation written:** Section 3.1 produced by development-documenter agent

**Specific validation checks:**
- `videos` table has `UNIQUE` constraint on `youtube_id` (rejects duplicate video IDs)
- `questions` table has `CHECK(timestamp_seconds >= 0)` (rejects negative timestamps)
- `questions.video_id` foreign key references `videos.video_id`
- `sessions.video_id` foreign key references `videos.video_id`
- `answers.session_id` foreign key references `sessions.session_id`
- `answers.question_id` foreign key references `questions.question_id`
- `NOT NULL` constraints on all required fields reject empty inserts
- Default values work: `questions.question_type` defaults to `'short_answer'`, `sessions.completed` defaults to `0`

---

## SCOPE BOUNDARIES

### IN SCOPE (this stage):
- Database schema creation
- All 4 tables with correct structure
- Constraint implementation
- Constraint testing
- Connection helper functions (if needed)
- Documentation of the setup process

### OUT OF SCOPE (future stages):
- Flask application setup → Stage 2
- Route implementation → Stages 2-7
- HTML templates → Stages 2-7
- JavaScript logic → Stage 4
- Answer normalisation algorithm → Stage 5
- Complex SQL queries (JOINs, aggregation) → Stages 6-7

### BOUNDARY CASES:
- **Database connection handling:** Should `database.py` include a connection helper function, or should each route open its own connection? → Decision: Include a helper function for consistency, but document the trade-off.
- **Foreign key enforcement:** SQLite doesn't enforce foreign keys by default. Should we enable `PRAGMA foreign_keys = ON`? → Decision: Yes, enable for data integrity, document this in the code.
- **Data seeding:** Should we pre-populate with test data? → Decision: Not in this stage. Test data creation happens during testing for later stages.

---

## CONSTRAINTS

**Technical constraints:**
- Use SQLite (as specified in Design 2.1, Analysis 1.5)
- Python `sqlite3` standard library (no external ORM like SQLAlchemy)
- Database file location: `/Users/king/nea-project/app/video_learning.db`
- Schema must be idempotent (running twice doesn't break)

**Student realism constraints:**
- A Year 13 student would likely reference class notes or online SQLite documentation
- Genuine uncertainty about foreign key syntax is realistic
- Discovering that foreign keys need explicit enabling is a learning moment
- Testing constraints one-by-one (not all at once) is realistic workflow

**OCR constraints:**
- Must demonstrate SQL (Group A specification technique)
- Annotations must explain WHY, not just WHAT
- Iterative testing evidence required (not just final perfect schema)

---

## DESIGN CROSS-REFERENCES

This stage implements **Section 2.2 Database Design** in full.

**Table structures to implement:**

### videos
| Field | Type | Constraints |
|-------|------|-------------|
| video_id | INTEGER | PRIMARY KEY AUTOINCREMENT |
| youtube_id | TEXT | NOT NULL, UNIQUE |
| title | TEXT | NOT NULL |
| channel_name | TEXT | NOT NULL |
| url | TEXT | NOT NULL |
| date_added | TEXT | NOT NULL, DEFAULT CURRENT_TIMESTAMP |

### questions
| Field | Type | Constraints |
|-------|------|-------------|
| question_id | INTEGER | PRIMARY KEY AUTOINCREMENT |
| video_id | INTEGER | NOT NULL, FK -> videos |
| timestamp_seconds | INTEGER | NOT NULL, CHECK >= 0 |
| question_text | TEXT | NOT NULL |
| correct_answer | TEXT | NOT NULL |
| feedback_text | TEXT | NOT NULL |
| question_type | TEXT | NOT NULL, DEFAULT 'short_answer' |
| options | TEXT | NULL |

### sessions
| Field | Type | Constraints |
|-------|------|-------------|
| session_id | INTEGER | PRIMARY KEY AUTOINCREMENT |
| video_id | INTEGER | NOT NULL, FK -> videos |
| start_time | TEXT | NOT NULL, DEFAULT CURRENT_TIMESTAMP |
| end_time | TEXT | NULL |
| score | INTEGER | NULL |
| total_questions | INTEGER | NOT NULL |
| completed | INTEGER | NOT NULL, DEFAULT 0 |

### answers
| Field | Type | Constraints |
|-------|------|-------------|
| answer_id | INTEGER | PRIMARY KEY AUTOINCREMENT |
| session_id | INTEGER | NOT NULL, FK -> sessions |
| question_id | INTEGER | NOT NULL, FK -> questions |
| student_answer | TEXT | NOT NULL |
| is_correct | INTEGER | NOT NULL |
| answered_at | TEXT | NOT NULL, DEFAULT CURRENT_TIMESTAMP |

**Normalization:** 3NF (as documented in 2.2). Each table represents one entity, no redundancy except the deliberate `score` field in `sessions` (justified in 2.2 as a performance optimization).

---

## TESTING REQUIREMENTS (from 2.6)

**Stage 1 tests (all manual database tests):**

1. **Constraint: CHECK timestamp_seconds >= 0**
   - Insert a question with `timestamp_seconds = -1`
   - Expected: Insert rejected (constraint violation error)

2. **Constraint: NOT NULL on question_text**
   - Insert a question with `question_text = NULL` or empty string
   - Expected: Insert rejected

3. **Constraint: UNIQUE on youtube_id**
   - Insert a video with `youtube_id = 'abc12345678'`
   - Insert a second video with the same `youtube_id`
   - Expected: Second insert rejected (unique constraint violation)

4. **Foreign key: questions.video_id -> videos.video_id**
   - Try to insert a question with `video_id = 999` (non-existent video)
   - Expected: Insert rejected (foreign key constraint violation) — IF foreign keys enabled

5. **Default values**
   - Insert a question without specifying `question_type`
   - Expected: Field defaults to `'short_answer'`
   - Insert a session without specifying `completed`
   - Expected: Field defaults to `0`

**Test evidence:** Document each test in the development write-up. Show the SQL command, the expected outcome, and the actual result. Include error messages where relevant.

---

## AGENT SEQUENCE

This is a **single-agent pipeline**. No deep-thinker, synthesizer, or gateway needed.

1. **development-documenter** — reads actual `database.py` code, reads Design 2.2, reads test results, produces Section 3.1 documentation

**Input for development-documenter:**
- `/Users/king/nea-project/app/database.py` (actual code file)
- `/Users/king/nea-project/outputs/design/2-2-database-design.md` (for cross-reference)
- Test results (constraint validation outcomes)
- Any debugging notes (e.g., discovering foreign key PRAGMA requirement)

**Expected output:**
- `/outputs/development/3-1-database-setup.md`
- ~300-500 words prose + SQL code blocks
- Student voice throughout
- At least one debugging moment (e.g., foreign keys not working initially)
- Cross-reference to Design 2.2
- Evidence of iterative testing

---

## CONDITIONAL ROUTES

- **IF foreign key constraints don't work initially** → Document the debugging process (discovering `PRAGMA foreign_keys = ON` requirement), include iteration in write-up
- **IF any constraint test fails** → Debug and fix schema, document the fix as iteration
- **IF schema doesn't match 2.2 exactly** → Either fix schema or document justified deviation (deviation requires strong justification)

---

## CODE STRUCTURE

`database.py` should include:

1. **Imports**
   ```python
   import sqlite3
   ```

2. **Database path constant**
   ```python
   DATABASE_PATH = 'video_learning.db'
   ```

3. **Connection helper function** (optional but recommended)
   ```python
   def get_db_connection():
       conn = sqlite3.connect(DATABASE_PATH)
       conn.execute('PRAGMA foreign_keys = ON')  # Enable foreign key enforcement
       conn.row_factory = sqlite3.Row  # Return rows as dictionaries
       return conn
   ```

4. **Schema creation function**
   ```python
   def create_schema():
       conn = get_db_connection()
       cursor = conn.cursor()

       # Create videos table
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

       # Create questions table (with foreign key and CHECK constraint)
       # ... etc for all 4 tables

       conn.commit()
       conn.close()
   ```

5. **Main block for testing**
   ```python
   if __name__ == '__main__':
       create_schema()
       print("Database schema created successfully.")
   ```

**Student voice in comments:**
- "Enable foreign key enforcement -- SQLite doesn't do this by default"
- "Row factory lets me access columns by name instead of index"
- "IF NOT EXISTS means I can run this multiple times without breaking"

---

## EXECUTION WORKFLOW

### Step 1: Write the code
Create `/Users/king/nea-project/app/database.py` with the schema creation logic.

### Step 2: Run the code
```bash
cd /Users/king/nea-project/app
python3 database.py
```

Expected output: `Database schema created successfully.`

Verify database file exists:
```bash
ls -lh video_learning.db
```

### Step 3: Test constraints
Open SQLite shell and run constraint tests:
```bash
sqlite3 video_learning.db
```

Run each test from the TESTING REQUIREMENTS section. Document outcomes.

### Step 4: Document
Create this task frame (already done), then invoke development-documenter agent. It reads `database.py`, Design 2.2, test results, and produces Section 3.1.

### Step 5: Verify output
Check `/outputs/development/3-1-database-setup.md` for:
- Student voice (first person, authentic Year 13 tone)
- Code + explanation interleaved
- At least one debugging moment
- Cross-reference to Design 2.2
- Testing evidence
- OCR spec algorithm flagged (SQL schema creation)

---

## OUTPUT DESTINATION

**Code:** `/Users/king/nea-project/app/database.py`
**Database:** `/Users/king/nea-project/app/video_learning.db`
**Documentation:** `/Users/king/nea-project/outputs/development/3-1-database-setup.md`

---

## DEPENDENCIES

**Upstream:** None (this is Stage 1, the starting point)

**Downstream:** All other stages depend on this. No routes can work without the database schema.

---

## NOTES

- SQLite `AUTOINCREMENT` vs. without: The official SQLite docs recommend NOT using AUTOINCREMENT unless you have a specific reason (it adds overhead). However, for an NEA project where we want guaranteed sequential IDs and the overhead is negligible, using it is fine and makes the code clearer.

- Foreign key enforcement: This is a common gotcha with SQLite. Document the discovery that `PRAGMA foreign_keys = ON` is required — it's a genuine learning moment.

- `IF NOT EXISTS`: Makes the schema creation idempotent. Good practice, but explain WHY (so running the script twice doesn't crash).

- Connection management: For now, just a helper function. Later stages will use it for all database operations. Don't over-engineer with connection pooling — Year 13 student wouldn't do that.

---

**Task frame complete. Ready for Stage 1 execution: write code → test constraints → invoke development-documenter.**
