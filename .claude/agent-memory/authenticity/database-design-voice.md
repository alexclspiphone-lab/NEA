# Database Design Voice Patterns (Section 2.2)

## Core Risk: Documentation Syndrome

Database design sections naturally invite **reference documentation voice**:
- Schemas presented as specifications
- SQL queries formatted like API documentation
- Design decisions documented as completed choices rather than deliberated trade-offs
- Normalization taught as textbook theory rather than discovered through problems

**Counter-strategy:** Ground every technical element in a student need, discovery, or problem.

---

## Normalization Walkthrough Voice

### The Narrative Arc (REQUIRED SEQUENCE)

1. **Show the mess first** — Concrete example of everything-in-one-table
2. **Feel the pain** — Specific redundancy or anomaly visible in the data
3. **Make the split** — Student decides to separate concerns
4. **Name the concept after** — "I learned later this is called third normal form"

### Bad (Textbook Structure):

```
First Normal Form (1NF)
- Remove repeating groups
- Each field contains atomic values

Second Normal Form (2NF)
- Remove partial dependencies
- Non-key attributes depend on whole key

Third Normal Form (3NF)
- Remove transitive dependencies
```

### Good (Discovery Narrative):

```
"I started by imagining everything in one giant table. Every time a student
answered a question, I'd store the video title, channel name, question text,
correct answer, feedback, and their response — all in one row. If 'Photosynthesis
Explained' has 5 questions and gets watched 3 times, the title appears in 15
different rows.

The redundancy was immediately obvious when I wrote it out on paper. Changing
the title would mean updating 15 rows. And I couldn't add a video without having
a session for it yet — which makes no sense.

So the first split was obvious: pull video metadata into its own table. Questions
belong to the video, not to sessions, so they get their own table too. Sessions
and answers both track what happened during a specific watch, so they stayed
separate.

I realised later that this process has a name — normalisation — and my final
design is in what's called third normal form (3NF). Basically, every piece of
data depends on its own primary key and nothing else."
```

### Key Differences:
- Starts with "I imagined..." not "Unnormalized form is..."
- Uses concrete example data (Photosynthesis video, 5 questions, 3 sessions)
- Shows specific problems ("can't add a video without a session")
- Names the normal forms AFTER showing the reasoning
- Uses casual summary ("basically, every piece of data...") not formal definition

---

## SQL Query Presentation Voice

### The Pattern (5-Part Structure):

1. **Frame the need:** "When the page loads, I need to..."
2. **Show the query** as solution to that need
3. **Explain ONE element in depth** (not every clause)
4. **Ground in practical context** (API constraints, route usage)
5. **Acknowledge security/best practices** via teacher reference

### Bad (Documentation Format):

```
Query 1: Get all questions for a video, ordered by timestamp

SELECT question_id, timestamp_seconds, question_text, correct_answer,
       feedback_text, question_type
FROM questions
WHERE video_id = ?
ORDER BY timestamp_seconds ASC;

Purpose: Used by /watch/<video_id> and /api/checkpoints/<video_id> to load
checkpoint data. Returns questions in chronological order.
```

### Good (Student Problem-Solving):

```
"When the video player page loads, I need to grab all the questions for that
video so I can check them against the current playback time. The query looks
like this:

SELECT question_id, timestamp_seconds, question_text,
       correct_answer, feedback_text, question_type
FROM questions
WHERE video_id = ?
ORDER BY timestamp_seconds ASC;

The ORDER BY timestamp_seconds ASC is important — it sorts the questions by when
they should appear in the video, so the first checkpoint comes first in the list.
I use ? as a placeholder that Flask fills in with the actual video_id, which
prevents SQL injection (something Mr. Chen was very insistent about when we
covered databases)."
```

### Key Differences:
- Opens with student need ("I need to grab...")
- Query is a solution, not a specification
- Explains ONE thing deeply (ORDER BY) rather than narrating every clause
- Grounds in technical context (Flask placeholder, SQL injection)
- Teacher reference naturalizes security awareness

---

## Trade-Off Discussion Voice Formula

### The Pattern (Authenticity Sequence):

1. **Show visible uncertainty:** "I wasn't sure whether..."
2. **Present the dilemma:** Competing concerns
3. **Explore alternatives:** What you could do instead
4. **Explain the choice:** Why one path wins
5. **Validate if unconventional:** "I checked with Mr. Chen..."

### Example 1: Score Denormalization

**Bad (Professional Documentation):**
```
The score field in sessions is technically derivable from the answers table
(COUNT WHERE is_correct = 1). This is a deliberate denormalization.
Justification: avoids recalculating every time the progress page loads.
```

**Good (Student Wrestling With Trade-Off):**
```
"The score field in the sessions table is a bit weird. I could calculate it
from the answers table every time — just count how many answers have
is_correct = 1 for that session. But that means running an aggregate query
every time someone opens the progress page, which could get slow if there
are lots of sessions.

So I store the score directly when the session completes, even though
technically that breaks normalisation (you're not supposed to store data
you can calculate from other data).

I checked with Mr. Chen whether this was allowed, and he said it's fine as
long as I can justify it. The key is that the score only gets written once,
when the session finishes, and never gets updated after that. So there's
no risk of the score in the sessions table being different from the actual
count in the answers table — they're always in sync."
```

### Example 2: MCQ Options Storage (1NF Violation)

**Bad (Confident Decision Statement):**
```
For MCQ questions, I store the options as a comma-separated list. This isn't
perfectly normalized but adding a fifth table for options would be
over-engineering when each question only has 3-4 choices and I never need
to query individual options separately.
```

**Good (Visible Deliberation):**
```
"For multiple choice questions, I needed to decide where to store the options
(like A) Mitochondria, B) Nucleus, etc.). The 'proper' way would be to create
a fifth table called options with a row for each choice, linked back to the
question.

But that felt like overkill — each question only has 3 or 4 options, and I
can't think of any situation where I'd need to query individual options on
their own. So I went with storing them as a comma-separated string in a
single options field on the questions table.

It's not perfectly normalised (technically you're not supposed to put multiple
values in one field), but adding a whole extra table and having to JOIN it
every time just to get the options for one question seemed like over-engineering.
I think this is a reasonable trade-off for an A-level NEA."
```

### Key Markers of Authentic Trade-Off Voice:
- "I wasn't sure..." / "I needed to decide..." (active present-tense deliberation)
- Shows the 'proper' alternative explicitly
- Hedges appropriately ("I can't think of..." not "there is no...")
- Frames in project context ("for an A-level NEA")
- Teacher validation for unconventional choices

---

## Technical Discovery Voice Pattern

### Rule: Advanced Knowledge Must Sound Discovered, Not Assumed

**Bad (Declaration of Known Fact):**
```
SQLite does NOT enforce foreign keys by default. You have to run
PRAGMA foreign_keys = ON; at connection time.
```

**Good (Surprised Discovery):**
```
One thing that surprised me when researching SQLite was that it doesn't
automatically enforce foreign keys. If you try to insert an answer with
a session_id that doesn't exist, SQLite won't stop you unless you turn
on foreign key enforcement by running PRAGMA foreign_keys = ON; when
the database connection opens.
```

### Applies To:
- SQLite lacks BOOLEAN type → "I found out SQLite doesn't have a boolean type..."
- TEXT datetime storage → "I had to look up how SQLite handles dates..."
- INTEGER 0/1 for booleans → "So I use INTEGER where 0 means false and 1 means true"
- PRAGMA foreign_keys → "One thing that surprised me..."
- SUM(is_correct) trick → "That feels like a bit of a trick, but it works"

### Pattern Structure:
1. Discovery framing: "I found out..." / "One thing that surprised me..."
2. Show the constraint or problem
3. Show the workaround or adaptation
4. Frame for future work: "I'll make sure to do that in Development"

---

## Design Decision Voice Formula

### The Pattern (SHOW THE ALTERNATIVES):

1. **Intuitive-but-wrong first thought**
2. **The realisation moment** ("then I realised...")
3. **Practical grounding** (API constraints, code simplicity)
4. **Acknowledge trade-off** if applicable

### Example: INTEGER Seconds for Timestamps

**Bad (Logical Chain, Fully Formed):**
```
The YouTube IFrame Player API's getCurrentTime() method returns a floating-point
number in seconds. The checkpoint synchronization algorithm needs to compare the
current playback time against checkpoint timestamps. Comparing integers is simpler
than parsing formatted strings. Therefore, store as INTEGER.
```

**Good (Visible Deliberation):**
```
"I needed to decide how to store the timestamps for checkpoints. My first instinct
was to store them as formatted strings like '2:00' or '00:02:00' because that's
how timestamps look when you're watching a video.

But then I realised the YouTube player's getCurrentTime() function gives me the
time in seconds — like 120 for two minutes — and my checkpoint algorithm needs
to check if currentTime >= checkpoint.timestamp. Comparing numbers is
straightforward. Comparing formatted strings would mean parsing '2:00' back
into 120 every single time, which is extra work for no benefit.

So I went with INTEGER seconds in the database and just convert to '2:00' format
in JavaScript if I need to display it."
```

### Key Authenticity Markers:
- Shows the wrong first instinct
- "Then I realised..." discovery moment
- Grounds in actual API behavior (getCurrentTime returns seconds)
- Simple comparison of alternatives
- Acknowledges display conversion as trade-off handled elsewhere

---

## ERD Description Voice

### Rule: Describe the Finished Diagram, Don't Write Assembly Instructions

**Bad (Instructions TO Alejandro):**
```
The ERD should include:
- Four entity boxes with field names listed
- Primary keys marked (PK)
- Foreign keys marked (FK)
- Relationship lines with crow's foot notation
```

**Good (Alejandro Describing What He Drew):**
```
"I drew an entity-relationship diagram to show how the four tables connect.
Each table is shown as a box with its fields listed inside — primary keys
are marked with 'PK' and foreign keys with 'FK'. The lines between the tables
use crow's foot notation (the thing that looks like a chicken foot at the end
of a line) to show the relationships:

- One video can have many questions (the crow's foot is on the questions side)
- One video can have many sessions
- One session contains many answers
- One question can be answered across many sessions

The diagram makes it easier to see that answers sits at the intersection of
sessions and questions — each answer row represents 'this student answered
this question in this session'."
```

### Key Patterns:
- "I drew..." (student action, present perfect)
- Explains notation in plain language ("the thing that looks like a chicken foot")
- Reads relationships naturally, not as formal specification
- Ends with insight about the structure (answers at intersection)

---

## Success Criteria Traceability Voice

### Rule: Weave Into Explanations Naturally, Not As Audit Table

**Bad (Formal Traceability Matrix):**
```
| SC# | Database Support |
|-----|------------------|
| SC1 | questions.timestamp_seconds enables checkpoint pausing |
| SC3 | answers.is_correct enables immediate feedback |
| SC7 | sessions.score + answers table enable summary |
```

**Good (Inline Natural References):**
```
"The questions table is what makes SC1 (checkpoint pausing) possible — the
timestamp_seconds field tells the video when to pause. The feedback_text field
is there for SC4 (constructive feedback on wrong answers). And the split between
the sessions table and the answers table is what lets me do both SC7 (session
summary with score) and give the detailed breakdown of which questions were
right and wrong."
```

### Key Differences:
- Woven into prose, not tabulated
- Natural connective language ("is what makes... possible", "is there for")
- Grouped by related functionality, not listed exhaustively
- Appears when explaining the relevant design element, not in separate audit

---

## Mr. Chen as Database Authority Figure

### Use Cases for Teacher References (Database Context):

1. **Validation of unconventional choices:**
   > "I checked with Mr. Chen whether this was allowed, and he said it's fine as long as I can justify it."

2. **Security emphasis:**
   > "Mr. Chen was very insistent about SQL injection when we covered databases"

3. **Normalization trade-offs:**
   > "He said storing derived data is acceptable if there's a clear performance reason and no update anomaly risk."

4. **Technical discoveries:**
   > "Mr. Chen mentioned that SQLite handles foreign keys differently from MySQL"

### Pattern: Use SPARINGLY (Once or Twice Per Section)
- Not every decision needs teacher validation
- Best used for unconventional but justified choices
- Natural student-teacher dynamic for technical validation
- Shows independent thinking ("I checked") not dependency ("Mr. Chen told me to...")

---

## Common Database Design Red Flags

### Avoid These Phrasings:

❌ "The database schema employs..."
✅ "The database has four tables..."

❌ "Query 1: Purpose / Returns / Parameters"
✅ "When the page loads, I need to... so I wrote..."

❌ "This design decision optimizes for..."
✅ "I went with this approach because..."

❌ "Referential integrity is maintained via..."
✅ "Foreign keys link the tables together..."

❌ "The normalization process eliminates redundancy"
✅ "Splitting the tables means the video title only appears once"

❌ "ACID compliance ensures..."
✅ (Don't mention ACID at all — too advanced for A-level)

### Vocabulary Calibration:

**A-level appropriate:**
- Primary key, foreign key, table, field, row
- SELECT, INSERT, WHERE, JOIN, ORDER BY
- One-to-many relationship
- Normalization, third normal form (3NF)
- Redundancy, data integrity

**Too advanced / professional:**
- Referential integrity (say "foreign keys ensure...")
- ACID compliance
- Denormalization strategy (say "storing derived data")
- Functional dependencies (unless explaining 3NF specifically)
- Query optimization, indexing strategy
- BCNF, 4NF, 5NF

---

## Section Structure Recommendation

### Authentic Flow for 2.2:

1. **Opening (50-80 words):** Bridge from 2.1's four data stores
   - "Back in 2.1, I split the system's data into four stores..."
   - Show moment of consideration: "At first I wondered if I could combine some..."

2. **ERD Description (80-100 words + diagram):** Describe relationships
   - "I drew an entity-relationship diagram..."
   - Explain crow's foot in plain language
   - Highlight key insight (answers at intersection)

3. **Normalization Walkthrough (200-250 words):** Discovery narrative
   - Start with flat table disaster
   - Show problems with concrete data
   - Split progressively
   - Name normal forms AFTER showing reasoning

4. **Data Dictionary (4 tables, mostly tabular):** With connecting prose
   - Brief intro to each table (1-2 sentences)
   - Table format: Field | Type | Constraints | Purpose
   - Weave design decisions into explanations

5. **Key SQL Queries (150-200 words + 5-6 code blocks):** Problem-solution pairs
   - Each query: need → solution → one element explained deeply
   - Mix of SELECT, INSERT, aggregate, JOIN
   - Security awareness (SQL injection mention)

6. **Closing (50-80 words):** Bridge to 2.3
   - "With the database structure worked out..."
   - Reference specific upcoming algorithm (checkpoint synchronization)

### Total: ~600-800 words of prose + tables + code blocks

---

## Voice Transformation Checklist for Gateway

When transforming deep-thinker database output:

**MUST DO:**
- [ ] Reframe normalization as discovery, not textbook walkthrough
- [ ] Add "first instinct" to at least one design decision
- [ ] Include at least one "I checked with Mr. Chen..." validation
- [ ] Frame SQL queries as solving specific needs, not documenting APIs
- [ ] Show visible uncertainty before trade-off justifications

**SHOULD DO:**
- [ ] Add concrete example data to normalization (Photosynthesis video)
- [ ] Explain ONE element of each query in depth (not every clause)
- [ ] Reference security concern via teacher (SQL injection)
- [ ] Use "I drew..." for ERD description
- [ ] Weave SC references inline, not in audit table

**NICE TO HAVE:**
- [ ] One "that surprised me" technical discovery
- [ ] Casual connector phrase ("basically," "the key is")
- [ ] Physical working reference ("when I wrote it out on paper")
- [ ] Practical grounding (API constraints, browser behavior)

---

## Authenticity Self-Check Questions

Before finalizing 2.2 output, ask:

1. **Discovery arc:** Does normalization show the journey from mess to structure, or just present 3NF as given?
2. **SQL voice:** Do queries read like documentation or like "here's what I need to do and how I wrote it"?
3. **Trade-offs:** Are justified choices presented with visible deliberation, or as conclusions already reached?
4. **Technical knowledge:** Does advanced knowledge (PRAGMA, TEXT datetime) sound discovered or assumed?
5. **Teacher presence:** Is there at least one natural Mr. Chen reference for validation?
6. **Student uncertainty:** Does at least one moment show "I wasn't sure..." before resolution?

If ANY answer is wrong, the section risks documentation syndrome.
