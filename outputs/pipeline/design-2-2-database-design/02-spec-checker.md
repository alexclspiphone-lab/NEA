# Spec Compliance Report: Design 2.2 Database Design

**Date:** 2026-02-12
**Deep-Thinker Output:** `/Users/king/nea-project/outputs/pipeline/design-2-2-database-design/01-deep-thinker.md`
**Check Mode:** STRICT (Technical Depth + A-Level Appropriateness)

---

## Overall Status

**[STATUS: PASS WITH NOTES]**

This is a **very strong** database design analysis. The deep-thinker has delivered a comprehensive, well-reasoned schema that hits the mark for Band 3 Design. The four-table structure is appropriate, the normalization walkthrough is sound, the SQL queries demonstrate range, and the design decisions are justified with clear reasoning chains. A few minor notes for gateway/student-writer, but no blocking issues.

---

## Mark Scheme Alignment

**Target Band:** Band 3 (9-12 marks)
**Current Assessment:** Band 3 (10-11/12 range)

### Band 3 Criteria Addressed:

✅ **"Key variables, data structures, and/or classes identified with clear justification for choices"**
- Four tables with comprehensive data dictionaries
- Field-level justification for types, constraints, and purposes
- Design decisions section explicitly justifies key choices (INTEGER timestamps, separate answers table, AUTOINCREMENT keys, etc.)

✅ **"Database design must demonstrate normalization understanding"**
- Full 1NF → 2NF → 3NF walkthrough planned
- Explicitly acknowledges controlled denormalization (score field) with justification
- Shows understanding of trade-offs

✅ **"A third party should understand the data model from the design alone"**
- ERD with crow's foot notation specified
- Relationships clearly defined with cardinality
- Data dictionary provides complete field specifications
- SQL queries show how tables are accessed

### Mark Scheme References:

- **OCR H446/03 Band 3 descriptor:** "Thorough decomposition... clear justification for decisions made"
  - **Evidence:** Design decisions section justifies timestamps as INTEGER, separate answers/sessions tables, local video metadata storage, AUTOINCREMENT keys

- **OCR H446/03 Band 3 descriptor:** "Key variables, data structures... identified with clear justification"
  - **Evidence:** 4-table data dictionary with Field | Type | Constraints | Rationale columns; validation rules specified

- **OCR examiner guidance:** "If using a database, ERD with relationships, normalization discussion, and SQL structure"
  - **Evidence:** ERD specified (to be drawn), normalization walkthrough 1NF→2NF→3NF designed, 5-6 SQL queries provided

---

## Technical Depth Assessment

**Level:** **APPROPRIATE** (Goldilocks zone for A-level)

### What's Working Well:

1. **Four-table complexity:** Exactly right. Not so few that it looks trivial (1-2 tables), not so many that it looks over-engineered (6+ with junction tables). The four tables map 1:1 to the DFD data stores from 2.1 — excellent traceability.

2. **Normalization to 3NF:** Appropriate depth. The walkthrough from UNF → 1NF → 2NF → 3NF shows curriculum knowledge applied to the project. Stopping at 3NF (not BCNF/4NF) is correct for A-level scope.

3. **SQL query range:** The 6 queries demonstrate:
   - SELECT with WHERE, ORDER BY (Query 1)
   - INSERT (Queries 2, 3)
   - Aggregate functions COUNT, SUM (Query 4)
   - JOIN (Queries 5, 6)
   - This is exactly the range of SQL expected at A-level.

4. **SQLite-specific awareness:** Correctly uses SQLite data types (INTEGER, TEXT, REAL, BLOB). Notes that SQLite has no BOOLEAN type (uses INTEGER 0/1). Uses `CURRENT_TIMESTAMP` for ISO 8601 dates. Aware of PRAGMA foreign_keys requirement. This is A-level appropriate technical knowledge.

5. **Design decision justifications:** Every major decision has a clear reasoning chain:
   - INTEGER seconds → easier comparison in algorithm + YouTube API returns seconds
   - Separate answers/sessions → need both aggregate score AND per-question breakdown for SC7
   - Store metadata locally → avoid API key complexity (traces back to 1.5)
   - AUTOINCREMENT → SQLite standard, independent of YouTube ID format

6. **Conscious denormalization:** The `score` and `total_questions` fields in sessions are technically derivable but stored directly. The deep-thinker explicitly flags this as denormalization and provides solid justification (performance, written once, no update anomaly risk). This shows UNDERSTANDING of normalization rules well enough to know when pragmatic exceptions are acceptable — a Band 3 marker.

### Concerns / Notes:

**[MINOR] MCQ options storage solution is correct but needs careful student phrasing**

The deep-thinker correctly identifies that MCQ questions need to store multiple-choice options, and recommends adding an `options` TEXT field with comma-separated values. This is flagged as a controlled 1NF violation with the justification that a fifth table would be over-engineering.

**Spec assessment:** This is the RIGHT technical decision for A-level scope. The student-writer should present this as:
- "For multiple choice questions I store the options as a comma-separated string in one field."
- "This isn't perfectly normalized — technically each option should be in its own row in a separate table."
- "But for 3-4 options per question, a fifth table felt like overcomplicating things for no real benefit."

This demonstrates understanding of the rule AND good engineering judgment. OCR examiners will accept this.

**ACTION for gateway/student-writer:** Include the `options` field in the questions table data dictionary. Present the 1NF trade-off transparently using language above.

---

**[MINOR] "answers" vs "responses" table naming consistency**

The deep-thinker correctly identifies that 2.1 uses "Answers" in the DFD (D4), and recommends the table be called `answers` to match. The master plan's section 2.2 description uses "Responses" but the actual 2.1 text says "D4: Answers."

**ACTION for gateway/student-writer:** Use `answers` as the table name (matches the DFD). No need to explain the rename since 2.1 already uses "Answers."

---

**[NOTE] Query 6 inclusion**

The deep-thinker recommends including 6 SQL queries (5 essential + 1 "optional" for session summary detail). Six queries is not excessive and demonstrates a second JOIN.

**Spec assessment:** INCLUDE Query 6. It serves a distinct purpose (`/summary/<session_id>` route), demonstrates JOIN variety, and adds completeness. Six queries fits comfortably within the 600-900 word budget for this section.

---

**[NOTE] Foreign key cascade discussion explicitly ruled out**

The deep-thinker correctly notes that the master plan says "no cascading deletes discussion." The recommended approach is to briefly note what happens if a video is deleted (orphaned records) and state that video deletion won't be implemented in v1.

**Spec assessment:** CORRECT. This is honest, scope-appropriate, and avoids needing to explain CASCADE, which is beyond required A-level knowledge.

---

**[NOTE] Score denormalization MUST be acknowledged**

The deep-thinker flags that `score` and `total_questions` in sessions are derivable from other tables, and provides strong justification for storing them anyway. The student-writer MUST include this acknowledgment or a sharp examiner might think the student doesn't understand normalization.

**ACTION for gateway/student-writer:** When presenting the sessions table, explicitly note:
- "I store the score directly in the sessions table even though I could calculate it from the answers each time."
- "This means I don't have to run an aggregate query every time someone views the progress page."
- "Since the score is only written once when the session completes and never updated after that, there's no risk of it going out of sync with the answers."

---

## STRICT MODE Checks

### 1. Over-Engineering Check: ❌ NO ISSUES

**Checked for:**
- Stored procedures ❌ (not present)
- Triggers ❌ (not present)
- Views ❌ (not present)
- Indexes ❌ (not present — correctly omitted, SQLite auto-indexes primary keys)
- Cascading deletes ❌ (explicitly ruled out)
- Connection pooling ❌ (not present)
- Query optimization discussion ❌ (not present beyond informal efficiency notes)
- MySQL/PostgreSQL features in SQLite context ❌ (not present — all SQLite-appropriate)

**Verdict:** CLEAN. No over-engineering detected.

---

### 2. Under-Engineering Check: ❌ NO ISSUES

**Checked for:**
- Missing ERD ✅ (specified with crow's foot notation)
- No normalization discussion ✅ (full UNF → 1NF → 2NF → 3NF walkthrough planned)
- Incomplete data dictionary ✅ (all fields, types, constraints, validation, purpose)
- No SQL examples ✅ (6 queries provided)
- Missing foreign key relationships ✅ (all FKs specified in data dictionary)

**Verdict:** All required elements present. No under-engineering issues.

---

### 3. Normalization Correctness Check: ✅ CORRECT

**Walkthrough Analysis:**

**UNF → 1NF:** Correctly identifies repeating groups (question_1, question_2, ...) as the problem. Eliminating repeating groups by putting each in its own row is correct.

**1NF → 2NF:** Correctly identifies partial dependencies (video_title depends only on video_id in a composite key). Splitting into separate tables where non-key attributes depend on the WHOLE key is correct.

**2NF → 3NF:** Correctly checks for transitive dependencies. The analysis correctly notes that in the four-table schema, all non-key attributes depend directly on their primary keys.

**Channel name concern:** The deep-thinker asks: "Does `channel_name` in videos transitively depend on `youtube_id`?" and correctly concludes that while technically a YouTube channel is separate from a video, for a single-user revision tool with 10-20 videos, a separate channels table would be over-engineering. This is CORRECT reasoning and demonstrates understanding of when pragmatism overrides theoretical perfection.

**Score denormalization:** Correctly identified and justified. The `score` field COULD be derived from `COUNT(*) FROM answers WHERE session_id = X AND is_correct = 1`, but storing it directly avoids repeated aggregate queries. Since score is written once and never updated, no update anomaly. CORRECT analysis.

**Verdict:** Normalization understanding is sound. The student demonstrates knowledge of the rules AND good engineering judgment about when pragmatic exceptions are acceptable.

---

### 4. SQLite Appropriateness Check: ✅ CORRECT

**Data Types:**
- INTEGER ✅ (used for IDs, timestamps, boolean 0/1)
- TEXT ✅ (used for strings, ISO 8601 dates)
- REAL ❌ (not used, but would be correct for floating-point if needed)
- BLOB ❌ (not used, correct — no binary data)

**Incorrect types NOT used:**
- VARCHAR(n) ✅ (not used — SQLite has no VARCHAR, TEXT is correct)
- DATETIME ✅ (not used — SQLite has no DATETIME, TEXT with ISO 8601 is correct)
- BOOLEAN ✅ (not used — SQLite has no BOOLEAN, INTEGER 0/1 is correct)

**SQLite-specific features correctly used:**
- `CURRENT_TIMESTAMP` for ISO 8601 date generation ✅
- AUTOINCREMENT for primary keys ✅
- Awareness that foreign keys require `PRAGMA foreign_keys = ON;` ✅

**Verdict:** All data types and SQLite features are correctly used. No MySQL/PostgreSQL leakage.

---

### 5. 4-Table Consistency Check: ✅ CONSISTENT

**DFD from 2.1:**
- D1: Videos ✅ → `videos` table
- D2: Questions ✅ → `questions` table
- D3: Sessions ✅ → `sessions` table
- D4: Answers ✅ → `answers` table (note: 2.1 says "Answers" not "Responses")

**Relationships from 2.1 DFD:**
- Videos → Questions (one-to-many) ✅
- Videos → Sessions (one-to-many) ✅
- Sessions → Answers (one-to-many) ✅
- Questions → Answers (one-to-many) ✅

**ERD relationships in deep-thinker output:**
- videos ||--o{ questions ✅
- videos ||--o{ sessions ✅
- sessions ||--o{ answers ✅
- questions ||--o{ answers ✅

**Verdict:** Perfect 1:1 mapping between 2.1 DFD data stores and 2.2 database tables. Traceability is excellent.

---

### 6. SQL Query Correctness Check: ✅ CORRECT

**Query 1: Get questions for a video**
```sql
SELECT question_id, timestamp_seconds, question_text, correct_answer,
       feedback_text, question_type
FROM questions
WHERE video_id = ?
ORDER BY timestamp_seconds ASC;
```
- **Syntax:** Correct
- **Logic:** Correct — retrieves all fields needed for checkpoints, filters by video, orders by time
- **Placeholders:** Correct use of `?` for parameterized query (SQLite convention)

**Query 2: Insert session**
```sql
INSERT INTO sessions (video_id, start_time, total_questions, completed)
VALUES (?, CURRENT_TIMESTAMP, ?, 0);
```
- **Syntax:** Correct
- **Logic:** Correct — CURRENT_TIMESTAMP generates ISO 8601, completed defaults to 0 (false)

**Query 3: Insert answer**
```sql
INSERT INTO answers (session_id, question_id, student_answer, is_correct, answered_at)
VALUES (?, ?, ?, ?, CURRENT_TIMESTAMP);
```
- **Syntax:** Correct
- **Logic:** Correct — is_correct is calculated by Flask before insertion (not by database)

**Query 4: Calculate session score**
```sql
SELECT COUNT(*) AS total_answered,
       SUM(is_correct) AS correct_count
FROM answers
WHERE session_id = ?;
```
- **Syntax:** Correct
- **Logic:** Correct — SUM(is_correct) works because is_correct is 0 or 1, so SUM counts correct answers
- **Clever:** The SUM trick on boolean-as-integer is worth explaining to show understanding

**Query 5: Get progress history (JOIN)**
```sql
SELECT sessions.session_id, sessions.start_time, sessions.score,
       sessions.total_questions, videos.title
FROM sessions
JOIN videos ON sessions.video_id = videos.video_id
WHERE sessions.completed = 1
ORDER BY sessions.start_time DESC;
```
- **Syntax:** Correct
- **Logic:** Correct — JOIN retrieves video title alongside session data, filters for completed sessions, orders by most recent first
- **Demonstrates:** INNER JOIN (required A-level skill)

**Query 6: Session summary detail (second JOIN)**
```sql
SELECT questions.question_text, questions.correct_answer, questions.feedback_text,
       answers.student_answer, answers.is_correct
FROM answers
JOIN questions ON answers.question_id = questions.question_id
WHERE answers.session_id = ?
ORDER BY questions.timestamp_seconds ASC;
```
- **Syntax:** Correct
- **Logic:** Correct — JOIN retrieves question details alongside student answers, filters by session, orders by video chronology
- **Demonstrates:** Second JOIN example, shows variety

**Verdict:** All 6 queries are syntactically correct, logically sound, and demonstrate appropriate SQL range for A-level. No errors detected.

---

### 7. Success Criteria Coverage Check: ✅ COMPLETE

The deep-thinker includes a comprehensive traceability table showing how each of 13 success criteria is supported by the database schema. Analysis:

| SC# | Coverage | Assessment |
|-----|----------|------------|
| SC1 (Checkpoint pause) | ✅ questions.timestamp_seconds | Correct — timestamps enable pause logic |
| SC2 (Application questions) | ✅ question_text, question_type | Correct — stores questions (quality is student responsibility) |
| SC3 (Immediate feedback) | ✅ answers.is_correct, questions.correct_answer | Correct — enables feedback |
| SC4 (Constructive feedback) | ✅ questions.feedback_text | Correct — stores explanations |
| SC5 (Video selection) | ✅ videos table metadata | Correct — stores video list |
| SC6 (YouTube works) | ✅ videos.youtube_id | Correct — IFrame API identifier |
| SC7 (Session summary) | ✅ sessions.score, answers detail, Queries 4 & 6 | Correct — aggregate + detail |
| SC8 (Progress tracking) | ✅ sessions table historical, Query 5 | Correct — cross-session data |
| SC9 (Completion indicator) | ✅ sessions.completed flag | Correct — boolean marker |
| SC10 (Question creation) | ✅ questions table accepts INSERT | Correct — database supports CRUD |
| SC11 (3-second load) | ✅ Query 1 pre-loads questions | Correct — design enables performance |
| SC12 (Browser compat) | ⚪ No database impact | Correct — frontend concern only |
| SC13 (No-instructions UI) | ⚪ No database impact | Correct — UI design concern only |

**Verdict:** All 13 success criteria have clear paths through the database design. 11 have direct database components, 2 are frontend-only (correctly noted). Coverage is complete.

---

### 8. Scope Creep Check: ✅ CLEAN

**Checked for:**

- **Algorithm pseudocode:** ❌ Not present (correctly — algorithms belong in 2.3)
- **Wireframes:** ❌ Not present (correctly — wireframes belong in 2.4)
- **Test cases:** ❌ Not present (correctly — test plan belongs in 2.6)
- **Implementation code:** ❌ Not present (correctly — Python code belongs in Development)
- **API integration details:** ❌ Not present (correctly — YouTube API integration belongs in 2.1/2.3)

The deep-thinker correctly stays within the scope boundaries for database design. All content is about data structure, storage, and SQL access patterns.

**Verdict:** No scope creep. Section boundaries are clean.

---

## Issues Found

**None (Critical or Major).** Only minor notes for gateway/student-writer.

---

## What's Working Well

1. **Four-table schema is optimal:** Not too simple, not too complex. Perfect for Band 3.

2. **Normalization understanding is solid:** The walkthrough design shows clear understanding of 1NF/2NF/3NF with conscious, justified exceptions (score denormalization, channel_name pragmatism, MCQ options trade-off).

3. **SQL queries demonstrate range:** SELECT/INSERT/JOIN/aggregates all present. Query 4's SUM trick on boolean-as-integer is a nice touch that shows understanding.

4. **Design decisions are well-justified:** Every major choice has a clear reasoning chain tying back to requirements, technical constraints, or stakeholder needs.

5. **Traceability is excellent:** 1:1 mapping between DFD data stores (2.1) and database tables (2.2). Success criteria coverage is comprehensive.

6. **SQLite-specific knowledge is appropriate:** Correct data types, awareness of PRAGMA foreign_keys, understanding of boolean-as-integer, ISO 8601 dates. This is A-level technical depth, not over-engineered.

7. **Scope boundaries are respected:** No pseudocode, wireframes, test cases, or implementation details. Stays focused on data structure.

8. **Voice guidance is appropriate:** The narrative arc (start with flat table → show problems → split → name normal forms AFTER reasoning) will produce authentic student voice.

---

## Recommended Adjustments

### For Gateway Agent:

1. **Include MCQ options field in questions table data dictionary:**
   - Field: `options`
   - Type: `TEXT`
   - Constraints: `NULL` (only populated for MCQ type)
   - Example: `"Supply shock,Demand pull,Both,Neither"`
   - Justification note: "This isn't perfectly normalized, but a fifth table felt like over-engineering for 3-4 options per question."

2. **Ensure score denormalization is acknowledged when presenting sessions table:**
   - Note that score COULD be derived from answers table
   - Explain performance benefit (no aggregate query on progress page)
   - Explain safety (written once, never updated, no sync risk)

3. **Present normalization walkthrough as narrative discovery, not textbook:**
   - Start with "what if everything was in one table?"
   - Show concrete problems with sample data
   - Split progressively
   - Name normal forms AFTER showing the reasoning

4. **Include all 6 SQL queries:**
   - Queries 1-5 are essential
   - Query 6 adds completeness and demonstrates a second JOIN
   - Six queries fits within word budget

5. **Brief note on video deletion:**
   - "If I delete a video, questions/sessions/answers would become orphaned."
   - "In practice, I won't implement video deletion in the first version."
   - Avoids needing to explain CASCADE

6. **Use "answers" as table name (matches 2.1 DFD):**
   - No explanation needed — 2.1 already uses "Answers"

### For Student-Writer:

1. **Opening paragraph (~50-80 words):**
   - Bridge from 2.1: "The four data stores from my DFD map to four database tables..."
   - Show student-thinking moment: "I started by trying to put everything in one table, then realised..."

2. **ERD description (~80-100 words + diagram placeholder):**
   - Describe four entities and relationships
   - Note: Alejandro will draw the actual ERD using crow's foot notation

3. **Normalization walkthrough (~200-250 words):**
   - UNF: Show flat table with repeating groups and sample data
   - Problems: Redundancy, update/insert/delete anomalies (use concrete examples)
   - 1NF: Eliminate repeating groups
   - 2NF: Remove partial dependencies
   - 3NF: Check for transitive dependencies
   - Acknowledge score denormalization with justification
   - Name normal forms AFTER showing reasoning, not before

4. **Data dictionary (4 tables, mostly tabular):**
   - Table format: Field | Type | Constraints | Validation | Purpose
   - Include `options` field in questions table with 1NF trade-off note
   - ~50 words of connecting prose between tables

5. **SQL queries (~150-200 words + 6 code blocks):**
   - Show each query with 1-2 sentences explaining purpose
   - Note which route/success criterion each serves
   - Explain SUM(is_correct) trick in Query 4

6. **Design decisions woven throughout (not separate section):**
   - Explain INTEGER timestamps when introducing timestamp_seconds field
   - Explain score denormalization when introducing sessions.score field
   - Explain AUTOINCREMENT when introducing primary keys
   - Explain channel_name pragmatism when introducing videos.channel_name

7. **Voice:**
   - Show journey: "I started with one table, then realised..."
   - Reference stakeholders: "The detailed summary that Mrs. Patterson wanted requires storing each answer, not just the score"
   - Reference 2.1: "The four data stores from my DFD..."
   - Acknowledge trade-offs: "This isn't perfectly normalized, but..."

**Target:** ~600-800 words of prose + tables + SQL code blocks + ERD placeholder

---

## Approval Decision

**✅ APPROVED FOR NEXT STAGE**

The deep-thinker output is Band 3 quality. All technical elements are correct, appropriate for A-level scope, and well-justified. The gateway agent can proceed to create writing guidance, and the student-writer can produce the 2.2 section content.

The schema is solid, the normalization understanding is sound, the SQL queries are correct, and the design decisions are well-reasoned. This will produce a strong 10-11/12 Design subsection.

---

## Band Assessment

**Current Band:** Band 3 (10-11 / 12 marks)

**Rationale:**
- All Band 3 criteria addressed comprehensively
- Database design demonstrates clear understanding of normalization with justified exceptions
- ERD + data dictionary + SQL queries show technical depth appropriate for A-level
- Success criteria coverage is complete
- Design decisions are well-justified with clear reasoning chains
- Traceability to Analysis (2.1 DFD) is excellent

**To push from 10-11 → 11-12:**
- The student-writer's presentation will matter — showing the thinking journey (not just final result) will maximize marks
- Acknowledging the normalization trade-offs (score denormalization, MCQ options, channel_name pragmatism) demonstrates deep understanding and will impress examiners
- The narrative normalization walkthrough (not textbook recitation) will show genuine learning

This is strong work. Proceed with confidence.

---

## Memory Updates

**Patterns to record:**
- Four-table database schema is the sweet spot for A-level NEA (not too simple, not too complex)
- Conscious denormalization with justification is a Band 3 marker (shows understanding of rules AND engineering judgment)
- SQLite-specific knowledge (INTEGER 0/1 for boolean, TEXT for dates, PRAGMA foreign_keys) is appropriate A-level technical depth
- Normalization walkthrough should be narrative discovery (start with flat table → show problems → split) not textbook recitation
- 5-6 SQL queries is appropriate range (SELECT/INSERT/JOIN/aggregates)
- Design decisions should be woven through section (explain at point of relevance) not dumped in separate "decisions" block

**Will update MEMORY.md after this review is delivered.**

---

**Final Recommendation:** Proceed to gateway agent with the notes above. The database design is technically sound, appropriately scoped, and well-justified. This will produce a strong 2.2 subsection.
