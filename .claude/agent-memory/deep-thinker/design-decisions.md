# Design Phase Decisions (Detailed)

## Design 2.1 (System Overview)
- 5 subsystems: Video Playback, Question & Feedback Engine, Content Management, Progress & Session Tracking, UI
- 9 Flask routes: 5 HTML, 1 POST-redirect-GET, 3 JSON API
- AJAX for /watch page (YouTube player state preservation), page loads elsewhere
- Pre-loaded checkpoints at page load for SC11 (3-second requirement)
- Write-after-each-answer (immediate DB save, not accumulated)
- Student-authored questions via /create page; AI generation excluded as scope violation
- YouTube URL input (paste), not search API
- 4 DFD data stores: D1 Videos, D2 Questions, D3 Sessions, D4 Answers

## Design 2.2 (Database Design)
- 4 tables: videos, questions, sessions, answers (1:1 with DFD stores)
- Deliberate denormalization: `score` stored in sessions for performance
- MCQ options: comma-separated TEXT (controlled 1NF violation)
- Timestamps: INTEGER seconds; Booleans: INTEGER 0/1; Dates: TEXT ISO 8601
- 6 SQL queries designed (SELECT+ORDER BY, INSERT session, INSERT answer, COUNT+SUM, JOIN progress, JOIN detail)
- No CASCADE DELETE in v1

## Design 2.3 (Key Algorithms)
- 4 algorithms: Checkpoint Sync, Answer Evaluation, Session Scoring, Progress Tracking
- Spec algorithm: Linear search (Group A) in Algorithm 1
- 500ms polling + nextCheckpointIndex pointer; >= comparison (not ==)
- Answer eval: MCQ direct compare; short-answer normalize (lowercase+trim+strip punctuation)
- Session scoring: wraps Query 4 (COUNT/SUM); stores count not percentage
- Progress: groups by video_id; sorts weakest-first; uses built-in sort
- Client/server: Algorithm 1 = browser JS; Algorithms 2-4 = Flask Python
- Pseudocode: OCR standard conventions; dot notation for API calls acknowledged

## Design 2.4 (UI Design)
- 5 pages: Home, Create, Watch, Summary, Progress
- Modal overlay for questions (undismissable); two states: question+submit, feedback+continue
- "Use Current Time" button on creation page
- Stacked layouts for Chromebook compatibility
- Progress indicators: "Question X of Y" + checkpoint timeline markers
- Videos sorted weakest-first on progress dashboard
- SC2 cannot be enforced by UI (acknowledged honestly)

## Design 2.5 (Data Structures & Key Variables)
- 4 in-memory structures: Checkpoint List (JS array of objects), Session State (Python dict), Response Record (cross-boundary), Video Metadata (Python dict for templates)
- Hash table mention: Python dicts = hash tables for constant-time key lookup (OCR spec connection, placed naturally in Session State justification)
- Key JS variables: checkpoints, nextCheckpointIndex, currentTime, player, sessionId, nextCheckpoint
- Key Python variables: sessionId, studentAnswer, correctAnswer, questionType, feedbackText, is_correct, totalAnswered, correctCount, percentage, videoProgress, progressList
- 8 validation inputs: YouTube URL, student answer, MCQ selection, timestamp, question text, correct answer, feedback text, MCQ options
- Dual validation: client for UX (instant feedback), server for integrity (cannot trust client)
- Data flows: DB->JSON->JS array (checkpoints); JS->AJAX->Python->DB (answers); Jinja2 templates for non-AJAX pages
- Flask's `session` object NOT used; session_id anchors cross-request state via database
- No OOP/classes; procedural Flask architecture
- Word budget: 400-600 words + tables + sample data

## Design Section Boundary Notes
- 2.1: WHAT subsystems + HOW they connect (architecture, routes, DFD, flowchart)
- 2.2: Database table schemas and relationships
- 2.3: Key algorithms in pseudocode + flowchart
- 2.4: UI wireframes and layout decisions
- 2.5: In-memory data structures, variables, validation, client/server mapping
- 2.6: Test strategy
