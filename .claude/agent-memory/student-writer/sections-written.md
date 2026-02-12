# Detailed Section Records

## Analysis Sections

### 1.1 Problem Identification
- **File**: `/Users/king/nea-project/outputs/analysis/1-1-problem-identification.md`
- ~400 words. Personal story opening (Maths mock, Freesciencelessons, differentiation). Both retention stat pairs used. "Closing doors" metaphor. Transitions to stakeholder research.

### 1.2 Stakeholder Research
- **File**: `/Users/king/nea-project/outputs/analysis/1-2-stakeholder-research.md`
- ~750 words. 6 prose paragraphs, thematic organisation. All 9 stakeholders introduced. Key quotes: Patterson "confuse familiarity with understanding", Mia "during revision, not after", Tyler "I will always take the easy route", Jordan "feels like school", Mr. Chen "seductive".

### 1.3 Investigation of Existing Solutions
- **File**: `/Users/king/nea-project/outputs/analysis/1-3-existing-solutions.md`
- ~620 words + comparison table. Edpuzzle as centrepiece. Khan Academy during-vs-after research. Gap: no tool combines video + forced engagement + student-directed.

### 1.4 Proposed Features
- **File**: `/Users/king/nea-project/outputs/analysis/1-4-proposed-features.md`
- ~390 words. 8 features in 3 functional paragraphs. Every feature traced to evidence. Patterson-Jordan tension resolved. Zero direct quotes.

### 1.5 Hardware and Software Requirements
- **File**: `/Users/king/nea-project/outputs/analysis/1-5-hw-sw-requirements.md`
- ~340 words. Tech stack: Python/Flask + SQLite + YouTube IFrame API + vanilla HTML/CSS/JS + VS Code.

### 1.6 Success Criteria
- **File**: `/Users/king/nea-project/outputs/analysis/1-6-success-criteria.md`
- ~330 words. 13 criteria (10 functional + 3 non-functional). All use "must".

## Design Sections

### 2.1 System Overview and Decomposition
- **File**: `/Users/king/nea-project/outputs/design/2-1-system-overview.md`
- ~640 prose + 4 diagrams/tables. 5 subsystems. AJAX justified by YouTube player state destruction. Pre-loading for performance. Write-after-each-answer. 4 data stores (D1-D4). 9 Flask routes. Answer evaluation deferred to 2.3.

### 2.3 Key Algorithms
- **File**: `/Users/king/nea-project/outputs/design/2-3-key-algorithms.md`
- ~850 words prose + 5 pseudocode blocks + 1 flowchart placeholder
- **Structure**: Opening bridge -> Algorithm 1 (checkpoint sync, iterated) -> Algorithm 2 (answer eval, normalisation) -> Algorithm 3 (session scoring) -> Algorithm 4 (progress tracking) -> Closing bridge
- **Key decisions**:
  - Specification algorithm: linear search (Group A), recognised AFTER pseudocode design, not pre-labelled
  - Iteration shown for Algorithm 1 only: first attempt (FOR EACH + ==) -> refined (nextCheckpointIndex + >=)
  - >= vs == discovery: trickiest gotcha, the timer skips exact timestamps at 500ms intervals
  - Normalisation: lowercase + trim + strip punctuation on BOTH student and stored answer
  - Limitation acknowledged: won't catch synonyms, verbose answers, or spelling errors
  - MCQ needs no normalisation (fixed options)
  - Session scoring uses SUM(is_correct) trick from 2.2
  - Stores raw count not percentage; percentage calculated for display
  - Division-by-zero guard in scoring
  - Progress tracking groups by video_id using dictionary, sorts weakest-first
  - Built-in sort used, NOT hand-coded spec algorithm -- "common sense" justification
  - Algorithm 1 runs in browser (JS), Algorithms 2-4 run on server (Flask)
- **Discovery moments**: (1) >= vs == timing gotcha, (2) all-checkpoints vs next-only optimisation, (3) recognising linear search from class, (4) "Photosynthesis" capitalisation breaking exact match, (5) SUM trick reuse from 2.2
- **Flowchart**: [Figure 2.3a] described narratively as walking through completed drawing
- **Cross-references**: 2.1 (500ms polling, pre-loading, AJAX), 2.2 (field names, Query 4 SUM trick, Photosynthesis example)
- **Field name consistency**: all pseudocode uses exact 2.2 data dictionary names
- **No stakeholder quotes used** -- consistent with 2.1/2.2 Design voice
- **Dot notation acknowledged**: "OCR pseudocode doesn't have built-in syntax for API calls"
- **Closing**: bridges to data structures section (2.5)

### 2.5 Data Structures and Key Variables
- **File**: `/Users/king/nea-project/outputs/design/2-5-data-structures.md`
- ~570 words prose + 1 sample data block + 2 variable tables + 1 validation table
- **Structure**: Opening bridge from 2.4 -> Structure 1 (Checkpoint List, with sample data) -> Structure 2 (Session State, hash table moment + Flask stateless discovery) -> Structure 3 (Response Record, brief lifecycle) -> Structure 4 (Video Metadata, brief, refers back to Structure 2) -> Variables table intro + 2 sub-tables (client/server) -> Validation rules intro + table (8 inputs) -> Data flow prose -> Closing bridge to 2.6
- **Key decisions**:
  - 4 in-memory structures: Checkpoint List (JS array of objects), Session State (Python dict), Response Record (both sides), Video Metadata (Python dict)
  - Hash table recognised from class -- ONE mention in Structure 2, Structure 4 says "same reasons"
  - Flask stateless realisation: "I kept thinking the server would just hold onto it... but Flask doesn't work that way"
  - Flask session vs our session disambiguated in one sentence
  - Array chosen over dictionary for checkpoints because access pattern is sequential (index-based), not key-based
  - Field names staying the same through JSON noted as pleasant surprise
  - 8 validation rules, all specific and testable
  - Dual-location validation: client for UX, server for security (Mr. Chen referenced)
  - Data flow explained as prose narrative, not numbered steps
  - Variables table split client/server with 4 columns: Variable, Type, Purpose, Constraints
  - Naming convention note: camelCase (JS) vs snake_case (Python/DB/JSON)
- **Discovery moments**: (1) array vs dictionary choice for checkpoints, (2) Flask stateless confusion, (3) hash table recognition from class, (4) field names through JSON surprise
- **Mr. Chen references**: 1 -- client-side validation can be bypassed ("pretty firm on this point")
- **No stakeholder quotes used** -- consistent with Design voice
- **Cross-references**: 2.1 (pre-loading, AJAX, player destruction), 2.2 (Query 1, Query 2, field names, is_correct as INTEGER), 2.3 (variable names, algorithms, linear search), 2.4 (Use Current Time button, closing line about validation)
- **Closing**: bridges to 2.6 with "turning these rules into specific test cases with normal, boundary, and erroneous data"

### 2.2 Database Design
- **File**: `/Users/king/nea-project/outputs/design/2-2-database-design.md`
- ~750 prose + 4 data dictionary tables + 6 SQL code blocks + ERD placeholder
- **Structure**: Opening bridge -> ERD description -> Normalisation walkthrough -> Data Dictionary (4 tables with woven design decisions) -> Key SQL Queries (6) -> Closing bridge to 2.3
- **Key decisions**:
  - 4 tables: videos, questions, sessions, answers (maps 1:1 to D1-D4)
  - Normalisation walkthrough uses "Photosynthesis Explained" by FreeScienceLessons (5 questions, 3 watches = 15 rows of redundancy)
  - Normal forms named AFTER showing reasoning, not as section structure
  - 3 trade-offs acknowledged: (1) score denormalization in sessions -- Mr. Chen consulted, justified by write-once/never-update, (2) MCQ options as comma-separated TEXT -- controlled 1NF violation, fifth table = overkill, (3) channel_name stays in videos rather than separate channels table (implicit)
  - timestamp_seconds as INTEGER justified by YouTube getCurrentTime() returning seconds
  - SQLite boolean (INTEGER 0/1) explained as discovery: "surprised me when I looked it up"
  - total_questions as snapshot: captures count at session start time
  - Video deletion not implemented: "once added, it stays"
  - SQL injection prevention mentioned via parameterized queries (Mr. Chen reference)
- **6 SQL queries**: (1) SELECT questions by video with ORDER BY, (2) INSERT session, (3) INSERT answer, (4) aggregate SUM(is_correct) score calculation, (5) JOIN sessions+videos for progress, (6) JOIN answers+questions for session summary
- **Mr. Chen references**: 2 -- (1) denormalization validation, (2) SQL injection emphasis in class
- **No stakeholder quotes used** -- Design voice continues technical/purposeful
- **Closing**: bridges to 2.3 with checkpoint synchronisation + answer-checking algorithm

### 2.6 Test Strategy (FINAL Design subsection)
- **File**: `/Users/king/nea-project/outputs/design/2-6-test-strategy.md`
- ~560 words prose + 28-row test plan table (not counted toward word budget)
- **Structure**: Opening bridge from 2.5 -> Testing Approach (two phases) -> Test Data Context (3 questions + placeholder video) -> Test Plan Table (28 tests, single continuous table) -> Test Data Justification (normal/boundary/erroneous) -> Iterative Testing Order (8 stages) -> Closing reflection
- **Key decisions**:
  - Two-phase approach: Phase 1 (iterative, test each feature as built) + Phase 2 (post-development, systematic end-to-end)
  - 28 tests covering all 13 SCs: Normal (14), Boundary (7), Erroneous (4), Performance (2), Compatibility (2), Usability (1)
  - Single continuous table, NOT grouped by SC (SC column provides implicit grouping)
  - Test data context block with 3 economics questions (Q1 law of supply 45s, Q2 monopoly 120s, Q3 market structures MCQ 195s)
  - `[TEST_VIDEO_ID]` placeholder justified ("any stable public economics video works")
  - T28 (SQL injection) framed naturally as curiosity, not security audit
  - Normalisation edge cases (case, whitespace, punctuation, partial match) in Stage 4 iterative testing, not separate table rows
  - SC2 (T04) and SC13 (T27) acknowledged as qualitative in closing
  - 8 iterative development stages matching logical build order
  - All exact route names from 2.1, UI labels from 2.4, field names from 2.2, algorithm edge cases from 2.3, validation rules from 2.5
- **Cross-references**: 2.1 (routes, AJAX, pre-loading), 2.2 (field names, table names, constraints), 2.3 (nextCheckpointIndex, >= timing, normalisation), 2.4 (UI labels in square brackets), 2.5 (validation rules, closing bridge)
- **No stakeholder quotes used** -- consistent with Design voice
- **No testing jargon** -- no "unit testing", "integration testing", etc.
- **Closing**: reflective (SC2/SC13 qualitative honesty), NOT transitional ("This concludes..."). Final Design section.
