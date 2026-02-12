# Development Section Master Plan

**Created:** 2026-02-12
**Section:** 3. Development
**Total Stages:** 8 (as defined in 2.6 Test Strategy)

---

## CORE PRINCIPLE: CODE FIRST, DOCUMENT AFTER

The Development section pipeline is fundamentally different from Analysis/Design. Instead of:
1. Frame task → 2. Research/Think → 3. Validate → 4. Write

Development follows:
1. Write actual working code → 2. Test it works → 3. Document the process

**No deep-thinker, no synthesizer, no gateway.** Code exists. The development-documenter reads it and produces NEA-appropriate annotated documentation.

---

## APPLICATION STRUCTURE

All application code lives in `/Users/king/nea-project/app/`:

```
app/
  app.py              ← Main Flask application (routes, logic)
  database.py         ← Database setup, connection helpers, schema creation
  static/
    css/
      style.css       ← All styling
    js/
      player.js       ← YouTube IFrame API, checkpoint synchronisation, AJAX
  templates/
    base.html         ← Jinja2 base template (header, nav, footer)
    home.html         ← `/` — video URL entry, previous videos list
    create.html       ← `/create/<video_id>` — question creation form
    watch.html        ← `/watch/<video_id>` — video player, checkpoint system
    summary.html      ← `/summary/<session_id>` — session results breakdown
    progress.html     ← `/progress` — historical performance dashboard
```

Database: `/Users/king/nea-project/app/video_learning.db` (SQLite)

---

## THE 8 STAGES

Each stage produces:
1. **Working code** (tested and confirmed functional)
2. **Test results** (from 2.6 test plan)
3. **Development documentation** (via development-documenter agent)

### Stage 1: Database Setup

**Code to write:**
- `database.py`: Schema creation, all 4 tables, constraints, connection helpers

**Database tables (from 2.2):**
- `videos` (video_id PK, youtube_id UNIQUE, title, channel_name, url, date_added)
- `questions` (question_id PK, video_id FK, timestamp_seconds CHECK >= 0, question_text, correct_answer, feedback_text, question_type DEFAULT 'short_answer', options NULL)
- `sessions` (session_id PK, video_id FK, start_time, end_time NULL, score NULL, total_questions, completed DEFAULT 0)
- `answers` (answer_id PK, session_id FK, question_id FK, student_answer, is_correct, answered_at)

**Tests to run:**
- Constraint checks: `CHECK(timestamp_seconds >= 0)` rejects -1
- `NOT NULL` on `question_text` rejects empty insert
- `UNIQUE` on `youtube_id` rejects duplicate
- Foreign key enforcement (if enabled)

**Documenter input:**
- Actual `database.py` file
- Design 2.2 (for SQL query cross-reference)
- Test results

**Output:** `/outputs/development/3-1-database-setup.md`

**Dependencies:** None (starting point)

---

### Stage 2: Video Entry & Storage

**Code to write:**
- `app.py`: Flask app setup, `/` route (GET), YouTube URL parsing logic
- `templates/base.html`: Base template structure
- `templates/home.html`: URL input form, video list display
- `static/css/style.css`: Initial styling

**Key logic:**
- YouTube URL regex to extract 11-character video ID
- Validation: reject non-YouTube URLs
- INSERT into `videos` table (with `youtube_id`, `title`, `channel_name`, `url`)
- Fetch video metadata (title, channel) from YouTube (either via `yt-dlp` library or manual entry)
- Query existing videos for display

**Routes implemented:**
- `GET /` — home page

**Tests to run (from 2.6):**
- **T09** (Normal): Paste `https://www.youtube.com/watch?v=[TEST_VIDEO_ID]`, verify navigation to `/create/<video_id>`, check `videos` table
- **T11** (Erroneous): Paste Vimeo URL, verify error message, no DB insert
- **T10** (Boundary, deferred to Stage 8): Short `youtu.be` format

**Documenter input:**
- `app.py`, `home.html`, `base.html`, `style.css`, `database.py`
- Design 2.1 (route structure), 2.2 (SQL queries), 2.4 (UI wireframes)
- T09, T11 test results

**Output:** `/outputs/development/3-2-video-entry.md`

**Dependencies:** Stage 1 (database must exist)

**Notes:**
- Decide whether to use `yt-dlp` library for metadata or allow manual entry
- Redirect logic: after saving video, redirect to `/create/<video_id>`

---

### Stage 3: Question Creation

**Code to write:**
- `app.py`: `/create/<video_id>` route (GET + POST)
- `templates/create.html`: Question form, embedded video preview, question list
- Question form validation logic (non-empty fields)

**Key logic:**
- Load video from DB by `video_id`
- Embed YouTube player (simple `<iframe>` for preview)
- Form fields: timestamp (integer seconds), question_text, correct_answer, feedback_text, question_type (radio: short_answer/mcq), options (conditional on mcq)
- POST handler: validate, INSERT into `questions` table
- Display list of existing questions for this video

**Routes implemented:**
- `GET /create/<video_id>` — question creation page
- `POST /create/<video_id>` — save new question

**Tests to run (from 2.6):**
- **T20** (Normal): Create short-answer question, verify it appears in list, check `questions` table
- **T22** (Erroneous): Submit form with blank `question_text`, verify validation error
- **T21** (Boundary, deferred to Stage 4): Timestamp 0

**Documenter input:**
- `app.py` (create routes), `create.html`, updated `style.css`
- Design 2.1 (route structure), 2.2 (questions table), 2.4 (wireframes)
- T20, T22 test results

**Output:** `/outputs/development/3-3-question-creation.md`

**Dependencies:** Stage 2 (video must exist before questions can be added)

**Notes:**
- MCQ `options` stored as comma-separated string (design trade-off documented in 2.2)
- Validation must prevent SQL injection (use parameterised queries)

---

### Stage 4: Video Playback & Checkpoint Synchronisation

**Code to write:**
- `app.py`: `/watch/<video_id>` route (GET), `/api/checkpoints/<video_id>` route (GET JSON)
- `templates/watch.html`: YouTube IFrame player, question pop-up overlay, checkpoint progress counter
- `static/js/player.js`: YouTube IFrame API integration, polling loop (every 500ms), checkpoint detection, pop-up display

**Key logic (from Design 2.3):**
- **Server-side:** On page load, create new session record, pre-load all checkpoint data (JSON), pass to JavaScript
- **Client-side:** YouTube `onReady` callback starts video, `setInterval` polling loop checks `player.getCurrentTime()` against `checkpoints[nextCheckpointIndex].timestamp_seconds`, use `>=` comparison (not `==`), pause video on match, display question pop-up, increment `nextCheckpointIndex`

**Routes implemented:**
- `GET /watch/<video_id>` — video player page
- `GET /api/checkpoints/<video_id>` — JSON array of all questions for this video

**Tests to run (from 2.6):**
- **T12** (Normal): Load `/watch/<video_id>`, verify YouTube player renders and plays
- **T01** (Normal): Load video with 3 checkpoints (45s, 120s, 195s), verify pauses at each, question pop-up shows correct `question_text`, counter updates ("Question 1 of 3" → "2 of 3" → "3 of 3")
- **T02** (Boundary): Video with exactly 1 checkpoint still pauses and completes
- **T03** (Boundary): Rewind past answered checkpoint, verify it doesn't re-trigger (because `nextCheckpointIndex` has already advanced)
- **T21** (Boundary): Checkpoint at timestamp 0 triggers immediately on video start
- **T23** (Performance): Pop-up appears within 3 seconds (should be near-instant due to pre-loading)
- **T13** (Erroneous): Non-existent YouTube ID doesn't crash the app

**Answer normalisation testing (detailed in 2.6):**
- "Monopoly" (capital M) matches "monopoly" ✓
- " monopoly " (leading/trailing spaces) matches "monopoly" ✓
- "monopoly." (trailing period) matches "monopoly" ✓
- "the process of photosynthesis" does NOT match "photosynthesis" ✗ (partial match rejected)

**Documenter input:**
- `app.py` (watch route, checkpoints API), `watch.html`, `player.js`, updated `style.css`
- Design 2.1 (AJAX decision, pre-loading), 2.3 (pseudocode), 2.4 (wireframes)
- All test results (T01, T02, T03, T12, T13, T21, T23, normalisation tests)

**Output:** `/outputs/development/3-4-video-playback.md`

**Dependencies:** Stage 3 (questions must exist to create checkpoints)

**Notes:**
- This is the most complex stage — JavaScript polling, YouTube API, timing logic
- Design 2.3 pseudocode must translate directly to `player.js`
- AJAX decision from 2.1: no page reloads during session (YouTube player would reset)
- Answer normalisation algorithm testing happens here (implementation in Stage 5, but testing belongs here contextually)

---

### Stage 5: Answer Submission & Feedback

**Code to write:**
- `app.py`: `/api/submit-answer` route (POST JSON)
- `player.js`: AJAX call to submit answer, display feedback in pop-up

**Key logic (from Design 2.3, 2.5):**
- **Client-side:** When student clicks [Submit Answer], send JSON `{session_id, question_id, student_answer}` via AJAX to `/api/submit-answer`
- **Server-side:** Look up correct answer from `questions` table, normalise both answers (lowercase, trim, strip punctuation — Design 2.5), compare, calculate `is_correct`, INSERT into `answers` table, return JSON `{is_correct, correct_answer, feedback_text}`
- **Client-side:** Update pop-up to show feedback (green "Correct!" or red "Not quite."), display constructive feedback, show [Continue Watching] button

**Answer normalisation algorithm (Design 2.5):**
```python
def normalise(text):
    return text.strip().lower().translate(str.maketrans('', '', string.punctuation))
```

**Routes implemented:**
- `POST /api/submit-answer` — check answer, save to DB, return feedback JSON

**Tests to run (from 2.6):**
- **T05** (Normal): Type correct short-answer, verify "Correct!" appears immediately, AJAX (no page reload)
- **T06** (Normal): Select wrong MCQ option, verify "Not quite." appears within 3 seconds
- **T07** (Normal): Type wrong short-answer for Q2, verify `feedback_text` from database appears
- **T08** (Normal): Select wrong MCQ for Q3, verify feedback identifies correct answer
- Verify all answers saved to `answers` table with correct `is_correct` value

**Documenter input:**
- `app.py` (submit-answer route), updated `player.js`, Design 2.3 (algorithm), 2.5 (normalisation)
- T05, T06, T07, T08 test results

**Output:** `/outputs/development/3-5-answer-submission.md`

**Dependencies:** Stage 4 (checkpoint system must work before answers can be submitted)

**Notes:**
- OCR spec algorithm: string normalisation (Group B)
- Security: correct answer NOT sent to browser (prevents inspect-element cheating)
- AJAX error handling: what if server doesn't respond?

---

### Stage 6: Session Completion & Summary

**Code to write:**
- `app.py`: `/api/complete-session` route (POST JSON), `/summary/<session_id>` route (GET)
- `templates/summary.html`: Session results, per-question breakdown, score, buttons (retry/home/progress)
- `player.js`: Detect when last checkpoint answered, call `/api/complete-session`, redirect to summary

**Key logic:**
- **Client-side:** After last checkpoint answered (check `nextCheckpointIndex >= checkpoints.length`), call `/api/complete-session` with `{session_id}`
- **Server-side:** Query `answers` table for all answers in this session, calculate `score = SUM(is_correct)`, calculate `total_questions`, UPDATE `sessions` SET `completed = 1, end_time = CURRENT_TIMESTAMP, score = ?`, return `{session_id}`
- **Summary page:** Query all answers for session (JOIN with questions), display per-question breakdown ordered by `timestamp_seconds`, show overall score

**SQL queries (Design 2.2):**
```sql
-- Calculate score
SELECT COUNT(*) AS total_answered, SUM(is_correct) AS correct_count
FROM answers WHERE session_id = ?;

-- Per-question breakdown
SELECT questions.question_text, questions.correct_answer, questions.feedback_text,
       answers.student_answer, answers.is_correct
FROM answers
JOIN questions ON answers.question_id = questions.question_id
WHERE answers.session_id = ?
ORDER BY questions.timestamp_seconds ASC;
```

**Routes implemented:**
- `POST /api/complete-session` — mark session complete, calculate score
- `GET /summary/<session_id>` — session results page

**Tests to run (from 2.6):**
- **T18** (Normal): Answer last question, verify session completes, redirects to `/summary/<session_id>`
- **T19** (Boundary): Session with only 1 question completes immediately after answering
- **T14** (Normal): Complete session with mixed results (2 correct, 1 wrong), verify summary shows "2 / 3 correct (67%)", per-question breakdown shows Q1 green, Q2 red with feedback, Q3 green, ordered by timestamp
- **T15** (Boundary): All answers correct, verify "3 / 3 correct (100%)", no wrong-answer feedback sections displayed

**Documenter input:**
- `app.py` (complete-session route, summary route), `summary.html`, updated `player.js`
- Design 2.1 (route structure), 2.2 (SQL queries), 2.4 (wireframes)
- T14, T15, T18, T19 test results

**Output:** `/outputs/development/3-6-session-summary.md`

**Dependencies:** Stage 5 (answers must be saved before session can be completed)

**Notes:**
- OCR spec algorithm: SQL aggregation (SUM, COUNT)
- Session completion is idempotent (calling twice doesn't double-save)

---

### Stage 7: Progress Tracking

**Code to write:**
- `app.py`: `/progress` route (GET)
- `templates/progress.html`: Historical performance dashboard, per-video cards, session stats

**Key logic:**
- Query all completed sessions (JOIN with videos), group by `video_id`, calculate per-video stats:
  - Total sessions
  - Best score (MAX)
  - Latest score (most recent `start_time`)
- Sort videos by best score ASC (weakest-first, as per Design 2.3)
- Display cards with video title, session count, best score, latest score

**SQL query (Design 2.2):**
```sql
SELECT sessions.video_id, videos.title,
       COUNT(sessions.session_id) AS session_count,
       MAX(sessions.score) AS best_score,
       (SELECT score FROM sessions s2 WHERE s2.video_id = sessions.video_id ORDER BY start_time DESC LIMIT 1) AS latest_score
FROM sessions
JOIN videos ON sessions.video_id = videos.video_id
WHERE sessions.completed = 1
GROUP BY sessions.video_id
ORDER BY best_score ASC;
```

**Routes implemented:**
- `GET /progress` — progress dashboard

**Tests to run (from 2.6):**
- **T16** (Normal): Complete same video 3 times with scores 1/3, 3/3, 2/3, verify progress page shows Sessions: 3, Best: 3/3 (100%), Latest: 2/3 (67%)
- **T17** (Normal): Complete sessions for two videos (Video A best 80%, Video B best 40%), verify Video B appears above Video A (weakest-first sorting)

**Documenter input:**
- `app.py` (progress route), `progress.html`, updated `style.css`
- Design 2.1 (route structure), 2.2 (SQL queries), 2.3 (weakest-first sort), 2.4 (wireframes)
- T16, T17 test results

**Output:** `/outputs/development/3-7-progress-tracking.md`

**Dependencies:** Stage 6 (completed sessions must exist)

**Notes:**
- OCR spec algorithm: hash table (implied via Python dictionaries for session grouping)
- Weakest-first sorting rationale: from stakeholder feedback (focus on struggling areas)

---

### Stage 8: Cross-Browser Testing & Polish

**Code to write:**
- Bug fixes discovered during cross-browser testing
- CSS refinements for Firefox compatibility
- Edge case handling (e.g., `youtu.be` short URL format)
- SQL injection test (T28)

**Key activities:**
- Run full test suite in Chrome (T25)
- Run full test suite in Firefox (T26)
- Usability test (T27): unfamiliar user completes full flow without instructions
- Security test (T28): SQL injection string in URL field
- Address any browser-specific issues (CSS rendering, JavaScript differences)
- Polish: improve error messages, add loading states, refine styling

**Tests to run (from 2.6):**
- **T25** (Compatibility): Full session in Chrome — all pages render, YouTube player loads, checkpoints trigger, AJAX works, summary/progress correct, no console errors
- **T26** (Compatibility): Repeat T25 in Firefox, verify identical behaviour
- **T27** (Usability): Unfamiliar user completes full flow (add video → create question → start session → answer → view summary → find progress), note any confusion
- **T28** (Erroneous): Type `'; DROP TABLE videos; --` in URL field, verify error message, DB unaffected
- **T10** (Boundary, deferred from Stage 2): Short `youtu.be/[VIDEO_ID]` format works
- **T24** (Performance, deferred from Stage 4): 10+ checkpoints still load quickly

**Documenter input:**
- Any bug fix commits
- Browser-specific code changes
- Test results (T25, T26, T27, T28, T10, T24)
- Usability test observations

**Output:** `/outputs/development/3-8-testing-polish.md`

**Dependencies:** Stages 1-7 (entire application must be functional)

**Notes:**
- This stage is more narrative than code-heavy — focus on testing evidence, bug fixes, iteration
- T27 usability test is subjective — document honestly what worked vs. what didn't
- SQL injection test (T28) validates parameterised queries from Stage 2 onwards

---

## CROSS-SECTION CONSISTENCY CHECKPOINTS

After certain stages, verify consistency with Design section:

| After Stage | Check Against | What to Verify |
|------------|---------------|----------------|
| 1 | 2.2 Database Design | Table names, field names, constraints, data types match exactly |
| 2 | 2.1 Route Structure, 2.4 UI | `/` route behaviour matches Figure 2.1d, home page matches wireframe |
| 3 | 2.2 Questions table, 2.4 UI | Question form fields match data dictionary, create page matches wireframe |
| 4 | 2.3 Key Algorithms | Checkpoint pseudocode → JavaScript translation exact, `>=` comparison used |
| 5 | 2.5 Data Structures | Normalisation algorithm matches Design exactly |
| 6 | 2.2 SQL Queries | Session completion queries match Design 2.2 verbatim |
| 7 | 2.3 Weakest-first sort | Progress page sorting matches Design 2.3 specification |
| 8 | 2.6 Test Strategy | All 28 tests addressed, success criteria SC1-SC13 validated |

---

## FLASK INSTALLATION

Before Stage 1, install Flask:

```bash
cd /Users/king/nea-project/app
python3 -m pip install Flask
```

Verify installation:
```bash
python3 -c "import flask; print(flask.__version__)"
```

Optional additional libraries (decide during Stage 2):
- `yt-dlp` — for fetching YouTube video metadata (title, channel)
  ```bash
  pip install yt-dlp
  ```

If using virtual environment (recommended):
```bash
cd /Users/king/nea-project
python3 -m venv venv
source venv/bin/activate
pip install Flask yt-dlp
```

---

## DEVELOPMENT DOCUMENTATION STANDARDS

Every stage must include (via development-documenter agent):

1. **Context bridge** — connect to what came before, reference Design section
2. **Design-to-code walkthrough** — show key code with explanations (not full file dumps)
3. **Problems & debugging** — at least ONE genuine bug/issue per stage, with resolution
4. **Testing during development** — reference specific tests from 2.6, state pass/fail
5. **Stage reflection** — brief note on what works now and what's next

**Voice rules:**
- First person ("I wrote...", "I tested...")
- Show journey, not just result ("My first version... but then I realised...")
- Reference Design naturally ("This is the query from 2.2")
- Include genuine debugging ("Took me ages to find this bug")
- UK English (normalisation, behaviour, realised)
- NO professional jargon ("leverages", "utilizes", "robust", "comprehensive")

**Code presentation:**
- Language-tagged fenced code blocks
- Inline comments that sound like student notes
- Show core logic only (exclude boilerplate)
- Explain WHY, not WHAT (the code shows what)

---

## STAGE EXECUTION WORKFLOW

For each stage:

### Step 1: Code Development
Alejandro (or assistant helping with code) writes the actual working code files. No documentation yet — just functional implementation.

### Step 2: Testing
Run the tests specified for this stage from 2.6 test plan. Record results (pass/fail). If tests fail, debug and fix code. Document any bugs found.

### Step 3: Documentation
Create task frame at `/outputs/pipeline/development-stage-{N}/00-task-frame.md` specifying:
- Which stage (1-8)
- What code files to read
- Which Design sections to reference
- Which tests were run
- Any bugs/iterations to document

Then invoke the development-documenter agent. It reads the actual code files and produces the NEA documentation.

### Step 4: Output
The development-documenter writes to `/outputs/development/3-{N}-{stage-name}.md`.

### Step 5: Continuity Check
Before moving to next stage, verify:
- [ ] Code works as expected (all relevant tests pass)
- [ ] Documentation references Design sections correctly
- [ ] At least one debugging moment documented
- [ ] OCR spec algorithms flagged where applicable
- [ ] Cross-section consistency maintained (table names, route names, etc.)

---

## OCR SPEC ALGORITHMS TO EVIDENCE

Must appear naturally across stages (documented by development-documenter):

- **Linear search** (Group A) — Stage 4 checkpoint polling loop
- **String manipulation** (Group B) — Stage 5 answer normalisation
- **SQL queries** (Groups A/B) — Stages 1-7 (SELECT, JOIN, aggregation)
- **Hash tables** (implied) — Stage 7 Python dictionaries for progress grouping

Flag these naturally in documentation: "This is basically the linear search from my design — going through the checkpoints one by one."

---

## ESTIMATED TIMELINE

| Stage | Code Complexity | Testing Load | Documentation | Estimated Time |
|-------|----------------|--------------|---------------|----------------|
| 1 | Low (SQL schema) | Low (constraint checks) | Low | 1-2 hours |
| 2 | Medium (URL parsing, DB insert) | Medium (T09, T11) | Medium | 2-3 hours |
| 3 | Medium (form validation, DB insert) | Medium (T20, T22) | Medium | 2-3 hours |
| 4 | **HIGH** (YouTube API, polling, timing) | **HIGH** (T01-T03, T12, T13, T21, T23) | **HIGH** | 4-6 hours |
| 5 | Medium (normalisation, AJAX) | Medium (T05-T08) | Medium | 2-3 hours |
| 6 | Medium (SQL aggregation, summary page) | Medium (T14, T15, T18, T19) | Medium | 2-3 hours |
| 7 | Medium (grouped SQL, sorting) | Low (T16, T17) | Low | 1-2 hours |
| 8 | Low (polish, fixes) | **HIGH** (T25-T28, full suite) | Medium | 2-4 hours |

**Total:** 16-28 hours coding + testing + documentation

Stage 4 is the bottleneck — YouTube IFrame API integration and checkpoint timing logic require careful implementation and extensive testing.

---

## QUALITY GATES

Before considering Development section complete, verify:

- [ ] All 8 stages documented in `/outputs/development/`
- [ ] All code files exist in `/app/` and are functional
- [ ] All 28 tests from 2.6 have documented results
- [ ] All 13 success criteria (SC1-SC13) validated
- [ ] Cross-section consistency with Design verified
- [ ] OCR spec algorithms evidenced and flagged
- [ ] Every stage includes debugging narrative
- [ ] Voice passes authenticity check (sounds like Year 13 student)
- [ ] No code dumps without explanation
- [ ] Iteration shown (not just perfect final versions)

---

## NEXT STEPS

**Immediate:** Create task frame for Stage 1 (Database Setup) at `/outputs/pipeline/development-stage-1/00-task-frame.md`

**Then:** Execute Stage 1 workflow (write `database.py` → test constraints → invoke development-documenter)

**After Stage 1:** Create task frame for Stage 2, repeat workflow

**After Stage 8:** Consolidate all 8 stage documents, check total word count (~3,000-5,000 words prose + code blocks), verify mark scheme criteria met

---

## PIPELINE DIRECTORY STRUCTURE

```
/outputs/pipeline/
  development-master-plan.md           ← This file
  development-stage-1/
    00-task-frame.md                   ← Stage 1 task definition
    pipeline-status.md                 ← (optional) tracking
  development-stage-2/
    00-task-frame.md
  ...
  development-stage-8/
    00-task-frame.md
```

Each stage is its own pipeline run with its own task frame. The development-documenter is the only agent in the sequence (no multi-agent pipeline needed).

---

**Master plan complete. Ready to execute Stage 1.**
