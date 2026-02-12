# Deep-Thinker Output: System Overview & Decomposition

## Deep Analysis: System Architecture for Video Learning Tool

### Section Placement
This is squarely **Design 2.1** -- the system overview that shows WHAT the major parts are and HOW they connect, before later sections dive into the details of each part. This section must not include database schemas (2.2), algorithm pseudocode (2.3), wireframes (2.4), or data structure specifics (2.5). It shows architecture, data flow, route structure, and justifications at a high level.

### Depth Assessment
**Deep analysis required.** This is the foundational design document. Every subsequent Design subsection depends on the decomposition and data flow decisions made here. Getting this wrong cascades into structural problems throughout Design, Development, and Testing. The task frame is comprehensive and well-specified -- I need to deliver all 8 deliverables with full traceability.

---

## 1. System Decomposition

### Rationale for 5 Subsystems

The system decomposes into **5 subsystems**. The driving principle: each subsystem corresponds to a distinct *responsibility domain* that maps cleanly to one or more proposed features. This is not arbitrary -- it follows from the fact that the 8 features from Analysis 1.4 naturally cluster into groups that share data and logic.

I considered three approaches:
- **Monolithic (1 subsystem):** All logic in one place. Too simple -- it would mean a single Flask file with hundreds of lines, no separation of concerns, nothing to show the examiner about design thinking. Rejected.
- **5 subsystems (chosen):** Each subsystem has a clear responsibility, maps to specific features, and has defined interfaces with other subsystems. Appropriate for A-level -- shows decomposition as a computational method without over-engineering.
- **8+ fine-grained subsystems (one per feature):** Would create unnecessary coupling problems (e.g., "feedback" and "question presentation" are so tightly linked they shouldn't be separate subsystems). Over-engineered for the scope. Rejected.

Why 5 specifically? Because the 8 features group naturally:
- F1 (checkpoint pausing) + F2 (application questions) + F3 (immediate feedback) + F4 (constructive wrong-answer feedback) are all part of the checkpoint-question-feedback cycle -- but the video control logic and the question/feedback logic have different technical concerns (YouTube API vs database queries), so they split into **Video Playback** and **Question & Feedback Engine**.
- F5 (student video selection) and SC10 (question creation at timestamps) involve setting up content before a session starts -- that's **Content Management**.
- F6 (session summary) + F7 (progress tracking) + F8 (completion indicators) all involve recording and displaying performance data -- that's **Progress & Session Tracking**.
- Everything has a visual presentation layer -- that's the **User Interface** subsystem.

---

### Subsystem 1: Video Playback

**Responsibility:** Controls the YouTube video player -- loading videos by ID, playing, pausing at checkpoint timestamps, and resuming after a question is answered. This subsystem owns the YouTube IFrame Player API integration and the client-side timing logic that monitors playback position.

**Enables features:** F1 (video checkpoint pausing), F8 (completion indicators -- detecting when all checkpoints are done)

**Supports success criteria:** SC1 (pause at checkpoint, require answer before continuing), SC6 (works with YouTube videos), SC9 (completion indicator when session finishes), SC11 (3-second question load -- achieved by pre-loading checkpoint data so the pause is instant)

**Key technical concern:** This subsystem runs almost entirely in the **browser** (client-side JavaScript). The YouTube IFrame API is a JavaScript library -- Flask cannot directly control when the video pauses. Flask's role here is limited to serving the page and providing the checkpoint timestamp data. The actual pause/resume logic must be in JavaScript that:
1. Loads the checkpoint timestamps when the page loads (received from Flask via template data or an API call)
2. Sets up a polling interval or `onStateChange` event listener that checks the current playback position
3. When `currentTime >= nextCheckpointTimestamp`, calls `player.pauseVideo()` and triggers the Question & Feedback Engine to display the question

**What it needs from other subsystems:**
- From Content Management: the list of checkpoint timestamps for this video (loaded once at page load)
- From Question & Feedback Engine: a signal that the student has answered and the video can resume

**Justification for separation:** Video playback logic is fundamentally different from question/feedback logic. Video playback is client-side JavaScript interacting with the YouTube API. Question evaluation is server-side Python querying a database. They communicate through well-defined signals (pause trigger, resume trigger) but their internal logic is independent. Separating them means I can work on video timing without touching question logic and vice versa.

---

### Subsystem 2: Question & Feedback Engine

**Responsibility:** Presents questions when the video pauses at a checkpoint, accepts the student's answer, evaluates it against the stored correct answer, and displays feedback. This is the core active-engagement mechanism -- it's what turns passive watching into active learning.

**Enables features:** F1 (the "ask question" part of checkpoint pausing), F2 (application-level questions -- the engine presents whatever questions are stored; question *quality* is a content concern, but the engine must be able to handle open-ended question types, not just multiple choice), F3 (immediate feedback after each answer), F4 (constructive wrong-answer responses -- the engine retrieves and displays explanation text stored alongside each question)

**Supports success criteria:** SC1 (display question, require answer before continuing), SC2 (application questions -- acknowledged: this is a content quality criterion, not a system design one, but the engine must support question formats that allow application-type questions), SC3 (immediate feedback), SC4 (constructive feedback on wrong answers), SC11 (3-second load -- checkpoint data including question text is pre-loaded, so displaying a question is instant DOM manipulation, no server round-trip needed at pause time)

**Key technical concern:** The question-answer-feedback cycle is the most interactive part of the system. It involves both client and server:

1. **Client-side (JS):** When Video Playback triggers a pause, the Question Engine displays the question (already loaded into client memory). Student types/selects answer. JavaScript sends the answer to the server via fetch/AJAX.
2. **Server-side (Python/Flask):** Receives the answer, compares it to the correct answer in the database, determines correctness, retrieves the feedback/explanation text, and returns a JSON response.
3. **Client-side (JS):** Receives the feedback JSON, displays it to the student, and shows a "Continue" button that signals Video Playback to resume.

**Critical design decision -- answer evaluation:** For this A-level project, answer evaluation will be **exact match or keyword-based** for text answers, or **selection-based** for multiple choice. I am NOT implementing fuzzy matching or NLP-based evaluation -- that would exceed A-level scope and introduce unreliable behavior. The question creator (see Content Management) will need to account for this by writing questions with clear, unambiguous correct answers.

This is a deliberate scope limitation. Analysis 1.4 identified "application-level questions" as a feature, and SC2 requires questions that "require the student to apply or explain." The system's contribution here is enabling question formats that *can* test application (e.g., "Explain why X happens" with a model answer that students compare their response against, or multiple-choice options that require application to choose correctly). The system cannot automatically verify whether a free-text explanation demonstrates genuine understanding -- that's an AI/NLP problem beyond A-level scope.

**What it needs from other subsystems:**
- From Video Playback: a trigger signal saying "checkpoint reached, display question for checkpoint N"
- From Content Management: the question text, answer options (if MCQ), correct answer, and feedback text (loaded at page load)
- From Progress & Session Tracking: nothing directly -- but it *provides* data to that subsystem (answer correctness, which checkpoint, timestamp)

**What it provides to other subsystems:**
- To Video Playback: a signal saying "student has answered, you can resume"
- To Progress & Session Tracking: the student's answer, whether it was correct, and when it happened

**Justification for separation:** The question/feedback logic is the business logic core of the application. It needs to be clearly identifiable as a distinct component because it's where most of the success criteria concentrate (SC1-SC4 all live here). Separating it from Video Playback means I can change how questions are evaluated without touching the video timing code.

---

### Subsystem 3: Content Management

**Responsibility:** Handles everything about getting content INTO the system -- searching for YouTube videos, selecting a video for a session, and creating/managing questions associated with specific timestamps in a video. This is the subsystem that answers the examiner's key question: "How do questions get into the system?"

**Enables features:** F5 (student video selection -- students search for and choose their own videos), and implicitly supports F1/F2 by providing the content that those features operate on

**Supports success criteria:** SC5 (students can search for and select own videos), SC6 (works with YouTube videos), SC10 (mechanism for creating questions and associating with timestamps)

**Key technical concern -- the question authoring problem:** This is the single most important design challenge identified in the Analysis phase transition. The tool lets students choose their own videos, which means questions can't be pre-authored by a teacher for every possible video. There are three approaches:

**Approach A: Student creates their own questions before watching.**
- The student finds a video, watches it once (or skims it), then creates questions at specific timestamps.
- Then they watch the video again with the questions active.
- **Pros:** Student has full control; creating questions is itself an active learning exercise (elaboration technique from Analysis 1.1); no external dependency.
- **Cons:** Requires the student to do setup work before each session; the quality of questions depends entirely on the student; first-time experience is not zero-friction.
- **Scope fit:** Perfectly A-level appropriate. No AI, no external API, just CRUD operations on a database.

**Approach B: Pre-seeded question database that grows over time.**
- Some videos come with questions already created (I create them during development/testing). Students can also create new questions for any video.
- **Pros:** Better first-time experience; demonstrates database design with pre-populated data; students still have the option to create their own.
- **Cons:** Only covers a limited number of videos initially; doesn't scale to the infinite YouTube library.
- **Scope fit:** A-level appropriate. Pre-seeded data is standard practice for coursework projects.

**Approach C: AI-generated questions.**
- Use an LLM API to generate questions from video transcripts.
- **Pros:** Instant questions for any video.
- **Cons:** Requires external API (cost, availability, complexity); introduces non-deterministic behavior that's hard to test; the student can't explain or take credit for the question generation logic; major scope escalation.
- **Scope fit:** EXCEEDS A-level scope. Flagged and excluded.

**Recommendation: Approach A as primary, with elements of Approach B.** The student creates questions for their chosen videos. The system ships with a few pre-seeded example videos with questions already created (for demonstration and testing purposes). This solves the authoring problem within A-level scope, gives the student full ownership of the code, and actually adds a pedagogical benefit -- creating questions is itself a form of active learning.

The Content Management subsystem therefore includes:
- **Video search/selection:** Student enters a YouTube URL or video ID. The system validates it (checks the video is accessible via the YouTube IFrame API). No YouTube Data API search needed -- students find videos through YouTube normally and paste the URL/ID into the tool.
- **Question creation interface:** A form where the student enters a timestamp, question text, answer type (MCQ or text), correct answer, and feedback/explanation text. This gets stored in the database.
- **Question editing/deletion:** Basic CRUD so the student can fix mistakes.

**Simplification note -- video search:** The task frame mentions "searching for videos." In the interest of A-level scope, I recommend NOT implementing YouTube Data API search (which would require API keys, OAuth, quota management). Instead, the student finds videos on YouTube normally and pastes the URL/ID into the tool. This is simpler to implement, avoids external API complexity, and is actually how students already find videos -- they don't need the tool to search YouTube for them. The tool's value is in the checkpoint/question mechanism, not in being a YouTube search engine.

**What it needs from other subsystems:** Nothing directly -- it's a content *provider*, not consumer.

**What it provides to other subsystems:**
- To Video Playback: video ID, list of checkpoint timestamps
- To Question & Feedback Engine: question text, answer options, correct answer, feedback text for each checkpoint

**Justification for separation:** Content creation is a fundamentally different workflow from content consumption. The student creates questions BEFORE a session, then watches the video WITH questions DURING a session. These are different pages, different routes, different user intentions. Separating Content Management makes this workflow distinction explicit.

---

### Subsystem 4: Progress & Session Tracking

**Responsibility:** Records what happens during each session (which questions were answered, whether correctly), calculates session scores, stores results persistently across sessions, and provides historical data for the progress dashboard. Also manages the completion indicator that shows when all checkpoints in a video session have been answered.

**Enables features:** F6 (session performance summary), F7 (cross-session progress tracking), F8 (completion indicators)

**Supports success criteria:** SC7 (session summary after completion), SC8 (store performance data across sessions), SC9 (completion indicator)

**Key technical concern:** Data must persist in SQLite across sessions. The subsystem needs to:
1. **During a session:** Record each answer as it happens (write to database after each question, not just at the end -- if the browser crashes mid-session, partial data is preserved).
2. **At session end:** Calculate and store the session summary (total questions, correct count, percentage, completion status).
3. **On progress page:** Query historical session data, aggregate it, display trends.

**Important decision -- when to write to the database:**
- **Option A: Write after each answer.** Each `/api/submit-answer` call saves the response to the database as well as returning feedback. Session summary is calculated from the individual answer records.
  - **Pro:** Data is never lost mid-session. If the student closes the browser, their partial progress is saved.
  - **Pro:** The summary page can be generated by querying saved answers rather than relying on client-side state.
  - **Con:** More database writes during a session.
  - **Scope fit:** Appropriate. SQLite handles this fine for a single user.

- **Option B: Write at session end.** Client-side JS accumulates all answers in memory, then sends the complete session data when all checkpoints are done.
  - **Pro:** Fewer database writes.
  - **Con:** If the browser crashes, ALL data for that session is lost.
  - **Con:** The client must hold all state, increasing JavaScript complexity.
  - **Scope fit:** Appropriate, but riskier.

**Recommendation: Option A (write after each answer).** The reliability benefit outweighs the minor performance cost. SQLite can handle a write every few minutes without any issues. This also simplifies the summary page -- it just queries the answers for a given session ID.

**What it needs from other subsystems:**
- From Question & Feedback Engine: the result of each answer (question ID, student's answer, correct/incorrect, timestamp)

**What it provides to other subsystems:**
- To User Interface: session summary data, historical progress data, completion status

**Justification for separation:** Tracking and analytics is a cross-cutting concern that touches multiple user interactions (during session, after session, on progress dashboard). It has its own data persistence requirements that are distinct from the content data. Separating it means the progress logic can evolve independently -- e.g., adding a "score over time" chart later without touching the question engine.

---

### Subsystem 5: User Interface

**Responsibility:** The presentation layer -- HTML templates, CSS styling, page structure, navigation flow, and the display logic that ties all other subsystems together visually. This subsystem defines WHAT the user sees and HOW they navigate between pages.

**Enables features:** All features have a UI component, but the UI subsystem specifically owns F8 (completion indicators -- the visual display of "session complete") and the overall navigability that SC13 requires.

**Supports success criteria:** SC9 (completion indicator -- visual element), SC12 (Chrome and Firefox compatibility -- CSS/HTML that works cross-browser), SC13 (navigable without instructions -- intuitive layout, clear labels, obvious next actions)

**Key technical concern:** The UI has two distinct modes:
1. **Page-load pages:** Home page (video selection/creation), progress dashboard, session summary. These are standard Flask-rendered HTML templates. Navigation between them uses normal links/form submissions that trigger full page loads.
2. **AJAX-driven page:** The video player page. This page MUST stay loaded while the student is watching a video, because reloading the page would destroy the YouTube player state (lose playback position, lose loaded checkpoint data, force the student to start over). All interactions on this page (question display, answer submission, feedback display, resume) happen via JavaScript DOM manipulation and fetch calls to Flask API endpoints.

**Pages the system needs:**
1. **Home page (`/`):** Entry point. Shows a form to enter a YouTube video URL/ID. Lists previously-used videos with their checkpoint counts. Links to progress dashboard and question creation.
2. **Question creation page (`/create/<video_id>`):** Form to add questions at timestamps for a specific video. Shows the video (embedded) so the student can find the right timestamps. Lists existing questions for this video with edit/delete options.
3. **Video player page (`/watch/<video_id>`):** The core experience. YouTube video player with checkpoint-triggered question overlay. AJAX-driven -- no page reloads during a session.
4. **Session summary page (`/summary/<session_id>`):** Shows results after completing a session. Score, per-question breakdown, option to retry or go home.
5. **Progress dashboard (`/progress`):** Historical view of all sessions. Shows scores over time, completion status per video.

**What it needs from other subsystems:** Everything -- it's the presentation layer that displays data from all other subsystems.

**What it provides to other subsystems:** User input -- clicks, form submissions, typed answers. The UI captures user intent and routes it to the appropriate subsystem.

**Justification for separation:** The UI is the glue that presents all other subsystems to the user, but its concerns (HTML structure, CSS styling, page navigation, DOM manipulation) are distinct from the backend logic. Separating it means I can redesign a page's layout without changing the Flask route logic, and vice versa.

---

### Decomposition Summary & Feature-Subsystem Map

| Feature | Primary Subsystem(s) | Supporting Subsystem(s) |
|---------|----------------------|------------------------|
| F1: Video checkpoint pausing | Video Playback, Question & Feedback Engine | Content Management (provides data) |
| F2: Application-level questions | Question & Feedback Engine | Content Management (question creation) |
| F3: Immediate feedback | Question & Feedback Engine | - |
| F4: Constructive wrong-answer feedback | Question & Feedback Engine | Content Management (stores explanation text) |
| F5: Student video selection | Content Management | User Interface (home page) |
| F6: Session performance summary | Progress & Session Tracking | User Interface (summary page) |
| F7: Cross-session progress tracking | Progress & Session Tracking | User Interface (progress dashboard) |
| F8: Completion indicators | Video Playback (detects completion), Progress & Session Tracking (records it) | User Interface (displays it) |

Every feature is covered. No feature is orphaned. No subsystem is purposeless.

---

## 2. System Flowchart

### Complete User Journey

The flowchart below describes the entire user journey through the system. I'm presenting it in structured text with clear node types: [PROCESS] for actions, <DECISION> for choices, (DATA) for data inputs/outputs, and {START}/{END} for terminators.

```
{START}
    |
    v
[Student opens tool in browser]
    |
    v
[Flask serves Home Page (/)]
    |
    v
<Does the student want to use an existing video or add a new one?>
    |                                        |
    |--- Existing video ---                  |--- New video ---
    |                                        |
    v                                        v
[Student selects video               [Student pastes YouTube URL/ID]
 from previously-used list]                  |
    |                                        v
    |                                <Does the video have questions?>
    |                                    |              |
    |                                   Yes             No
    |                                    |              |
    |                                    |              v
    |                                    |     [Redirect to Question Creation
    |                                    |      Page (/create/<video_id>)]
    |                                    |              |
    |                                    |              v
    |                                    |     [Student creates questions:
    |                                    |      - Sets timestamp
    |                                    |      - Writes question text
    |                                    |      - Sets answer type (MCQ/text)
    |                                    |      - Enters correct answer
    |                                    |      - Writes feedback/explanation]
    |                                    |              |
    |                                    |              v
    |                                    |     (Question data saved to SQLite)
    |                                    |              |
    |                                    |              v
    |                                    |     <More questions to add?>
    |                                    |       |            |
    |                                    |      Yes           No
    |                                    |       |            |
    |                                    |       +--[Loop]    |
    |                                    |                    |
    v                                    v                    v
[Student clicks "Start Session"]<---------+----<-------------+
    |
    v
[Flask serves Video Player Page (/watch/<video_id>)]
    |
    v
[Flask queries database for video's checkpoint data:
 timestamps, questions, answers, feedback text]
    |
    v
(Checkpoint data embedded in page / loaded via /api/checkpoints/<video_id>)
    |
    v
[JavaScript initializes YouTube IFrame Player]
[JavaScript loads checkpoint array into memory]
[JavaScript sets currentCheckpointIndex = 0]
    |
    v
[Video begins playing]
    |
    v
[JavaScript polls currentTime at regular interval (~500ms)]
    |
    v
<Has currentTime reached the next checkpoint timestamp?>
    |                    |
    No                   Yes
    |                    |
    v                    v
[Continue polling] [JavaScript calls player.pauseVideo()]
                         |
                         v
                   [Question overlay appears on screen]
                   [Question text displayed from pre-loaded data]
                         |
                         v
                   [Student reads question and enters answer]
                         |
                         v
                   [Student clicks "Submit Answer"]
                         |
                         v
                   [JavaScript sends POST to /api/submit-answer
                    with: session_id, checkpoint_id, student_answer]
                         |
                         v
                   [Flask receives answer]
                   [Flask compares student_answer to correct_answer in database]
                         |
                         v
                   <Is the answer correct?>
                       |           |
                      Yes          No
                       |           |
                       v           v
                   [Return JSON: [Return JSON:
                    correct=true,  correct=false,
                    feedback=      feedback=
                    "Correct!      constructive
                    [explanation]"] explanation text]
                       |           |
                       v           v
                   [JavaScript displays feedback on screen]
                   [Flask saves answer record to database:
                    session_id, checkpoint_id, student_answer,
                    is_correct, timestamp]
                         |
                         v
                   [Student reads feedback]
                   ["Continue" button appears]
                         |
                         v
                   [Student clicks "Continue"]
                         |
                         v
                   [JavaScript increments currentCheckpointIndex]
                         |
                         v
                   <Are there more checkpoints remaining?>
                       |           |
                      Yes          No
                       |           |
                       v           v
                   [player.      [Session complete]
                    playVideo()  [JavaScript shows completion indicator]
                    resumes]     [JavaScript sends session completion
                       |          to Flask or redirects to summary]
                       |           |
                       v           v
                   [Return to  [Flask calculates session score
                    polling     from saved answer records]
                    loop]            |
                                     v
                              [Flask serves Summary Page
                               (/summary/<session_id>)]
                                     |
                                     v
                              [Summary displays:
                               - Total questions
                               - Correct answers
                               - Score percentage
                               - Per-question breakdown
                               - Completion status]
                                     |
                                     v
                              <What does the student do next?>
                                |        |         |
                             Retry    Go Home   View Progress
                                |        |         |
                                v        v         v
                             [Redirect [Redirect [Redirect
                              to /watch to /]     to /progress]
                              /<id>]     |         |
                                |        |         v
                                |        |   [Flask queries all
                                |        |    session records]
                                |        |         |
                                |        |         v
                                |        |   [Progress dashboard
                                |        |    displays history]
                                |        |         |
                                v        v         v
                              {END — student continues using tool or closes browser}
```

### Key Decision Points Identified

1. **"Does the video have questions?"** -- This is the critical gatekeeping decision. A video without questions cannot be used in a session. The system must check the database for question records associated with this video ID and redirect to the creation page if none exist.

2. **"Has currentTime reached the next checkpoint?"** -- This is the timing loop that drives the entire checkpoint mechanism. It runs continuously while the video plays. The decision is made client-side in JavaScript by comparing `player.getCurrentTime()` to the next timestamp in the sorted checkpoint array.

3. **"Is the answer correct?"** -- Made server-side by comparing the student's submitted answer to the stored correct answer. For MCQ, this is exact match on the option identifier. For text, this could be exact match or keyword matching (detail for 2.3 Algorithms).

4. **"Are there more checkpoints remaining?"** -- Client-side check: is `currentCheckpointIndex < checkpoints.length`? If yes, resume video. If no, session is complete.

5. **"What does the student do next?"** -- Post-summary navigation. The student chooses their path. This is a UI concern -- the summary page needs clear navigation options.

### Data Flows at Key Stages

- **Page load:** Flask reads checkpoint data from SQLite, passes it to the template/API response. This is the ONLY database read during the video session (all subsequent question displays use data already in client memory).
- **Answer submission:** Client sends answer to Flask, Flask reads correct answer from database (or from the data already loaded at the start of the request), writes answer record to database, returns feedback JSON.
- **Session end:** Flask reads all answer records for this session from database, calculates summary statistics, renders summary page.
- **Progress view:** Flask reads all session records from database, renders progress page.

---

## 3. Data Flow Diagram

### Level 0 DFD (Context Diagram)

The Level 0 DFD shows the system as a single process with its external entities.

```
External Entities:
  [Student]       -- The human user of the system
  [YouTube API]   -- External service that provides video playback

Data Flows:

  [Student] ---video URL/ID---> [0: Video Learning Tool]
  [Student] ---questions & timestamps---> [0: Video Learning Tool]
  [Student] ---answers---> [0: Video Learning Tool]

  [0: Video Learning Tool] ---video player page---> [Student]
  [0: Video Learning Tool] ---questions---> [Student]
  [0: Video Learning Tool] ---feedback---> [Student]
  [0: Video Learning Tool] ---session summary---> [Student]
  [0: Video Learning Tool] ---progress history---> [Student]

  [YouTube API] ---video stream & playback control---> [0: Video Learning Tool]
  [0: Video Learning Tool] ---video ID & player commands---> [YouTube API]
```

**Narrative:** The Student provides three types of input: video URLs to use, questions/timestamps during content creation, and answers during sessions. The system returns five types of output: the video player page, questions at checkpoints, feedback on answers, session summaries, and progress history. The YouTube API is a separate external entity that the system communicates with bidirectionally -- the system sends video IDs and playback commands (pause/play), and YouTube provides the video stream and player state information.

### Level 1 DFD

The Level 1 DFD expands Process 0 into the five subsystems and introduces the data stores.

```
External Entities:
  [Student]
  [YouTube API]

Processes:
  (1) Content Management
  (2) Video Playback
  (3) Question & Feedback Engine
  (4) Progress & Session Tracking
  (5) User Interface (presentation layer -- mediates between Student and all processes)

Data Stores:
  D1: Videos         -- stores video IDs, titles, metadata
  D2: Questions      -- stores questions, timestamps, correct answers, feedback text
  D3: Sessions       -- stores session records (which video, when, completion status)
  D4: Answers        -- stores individual answer records (which question, what answer, correct/incorrect)

Data Flows:

  --- Content Creation Flow ---
  [Student] --video URL--> (5) UI --video URL--> (1) Content Management
  (1) Content Management --video ID--> D1: Videos [write]
  (1) Content Management --video ID--> [YouTube API] [validate/embed]
  [YouTube API] --video metadata--> (1) Content Management
  (5) UI --question creation form data--> (1) Content Management
  (1) Content Management --question record--> D2: Questions [write]
  (1) Content Management --confirmation--> (5) UI --creation confirmation--> [Student]

  --- Session Initialization Flow ---
  [Student] --"start session" request--> (5) UI --video_id--> (2) Video Playback
  (2) Video Playback --video_id--> D1: Videos [read]
  (2) Video Playback --video_id--> D2: Questions [read checkpoint data]
  D2: Questions --checkpoint list (timestamps, questions, answers, feedback)--> (2) Video Playback
  (2) Video Playback --video ID--> [YouTube API] [load player]
  [YouTube API] --video stream--> (2) Video Playback
  (2) Video Playback --new session record--> D3: Sessions [write]
  (2) Video Playback --page with embedded data--> (5) UI --video player page--> [Student]

  --- Checkpoint Question-Answer Flow ---
  (2) Video Playback --"checkpoint reached" signal + question data--> (3) Question & Feedback Engine
  (3) Question & Feedback Engine --question display--> (5) UI --question--> [Student]
  [Student] --answer--> (5) UI --answer--> (3) Question & Feedback Engine
  (3) Question & Feedback Engine --student answer + correct answer--> [comparison logic]
  (3) Question & Feedback Engine --answer record--> D4: Answers [write]
  (3) Question & Feedback Engine --feedback JSON--> (5) UI --feedback--> [Student]
  (3) Question & Feedback Engine --"answer complete" signal--> (2) Video Playback [resume]

  --- Session Completion & Summary Flow ---
  (2) Video Playback --"all checkpoints done" signal--> (4) Progress & Session Tracking
  (4) Progress & Session Tracking --session_id--> D4: Answers [read all answers for session]
  D4: Answers --answer records--> (4) Progress & Session Tracking
  (4) Progress & Session Tracking --update session: completed, score--> D3: Sessions [write]
  (4) Progress & Session Tracking --summary data--> (5) UI --session summary--> [Student]

  --- Progress Dashboard Flow ---
  [Student] --"view progress" request--> (5) UI
  (5) UI --request--> (4) Progress & Session Tracking
  (4) Progress & Session Tracking --query--> D3: Sessions [read all]
  (4) Progress & Session Tracking --query--> D4: Answers [read all]
  D3: Sessions --session history--> (4) Progress & Session Tracking
  D4: Answers --answer history--> (4) Progress & Session Tracking
  (4) Progress & Session Tracking --aggregated progress data--> (5) UI --progress dashboard--> [Student]
```

### DFD Design Notes

**Four data stores, not one.** I considered a single "Database" store, but DFD convention and good design practice says to separate data stores by the type of entity they hold. D1 (Videos) and D2 (Questions) are content data created during the content creation workflow. D3 (Sessions) and D4 (Answers) are performance data created during the session workflow. This separation makes the data flow clearer and maps directly to the database tables that will be designed in Section 2.2.

**The UI subsystem as mediator.** In the DFD, Process 5 (UI) sits between the Student and all other processes. This is accurate -- the student never directly communicates with the backend logic. Every interaction goes through the HTML/JS presentation layer. However, this could make the DFD overly complex. For the final student-written version, it may be cleaner to show the Student connecting directly to the numbered processes and note that the UI mediates these interactions. The gateway/student-writer should decide on the most readable representation.

**YouTube API as external entity, not data store.** YouTube is an external service, not a data store that the system controls. The system sends video IDs to it and receives video streams. It's correctly modeled as an external entity. The system does NOT store videos -- it only stores video IDs that reference YouTube content.

---

## 4. Flask Route Structure

### Route Design Principles

Before listing routes, the design logic:
- **Page-serving routes** return rendered HTML templates (using Flask's `render_template()`). These handle navigation between distinct pages.
- **API routes** return JSON data. These handle AJAX interactions on the video player page where the page must not reload.
- **The `/watch/<video_id>` page is the boundary.** Everything on that page after initial load uses AJAX. Everything else uses standard page loads.

This hybrid approach exists because:
1. The YouTube IFrame Player is initialized in JavaScript when the page loads. If the page reloads, the player is destroyed and must reinitialize -- losing playback position, loaded checkpoint data, and session state.
2. Standard page loads are simpler to implement and debug. For pages that don't have persistent client-side state (home, create, summary, progress), there's no reason to add AJAX complexity.

### Route Definitions

#### Route 1: `GET /`

**Purpose:** Serves the home page -- the entry point to the tool.
**Receives:** Nothing (no parameters).
**Returns:** Rendered HTML template (`home.html`) containing:
  - A form to enter a YouTube video URL/ID
  - A list of previously-used videos (queried from D1: Videos table) with their question counts
  - Navigation links to `/progress`
**Subsystem:** User Interface + Content Management (reads from D1 to show video list)
**Justification:** Every web application needs a root route. This is the student's landing page and the starting point of the user journey shown in the flowchart.

#### Route 2: `GET /create/<video_id>`

**Purpose:** Serves the question creation/editing page for a specific video.
**Receives:** `video_id` as URL parameter.
**Returns:** Rendered HTML template (`create.html`) containing:
  - An embedded YouTube player showing the video (so the student can find timestamps)
  - A form to add new questions (fields: timestamp, question text, answer type, correct answer, feedback text)
  - A list of existing questions for this video (queried from D2: Questions) with edit/delete options
**Subsystem:** User Interface + Content Management
**Justification:** SC10 requires "a mechanism for creating questions and associating with timestamps." This route is that mechanism. It's a separate page from the video player because the student is in a different mode -- creating content rather than consuming it.

#### Route 3: `POST /create/<video_id>`

**Purpose:** Handles form submission to create a new question for a video.
**Receives:** Form data: `timestamp` (seconds), `question_text`, `answer_type` (MCQ/text), `correct_answer`, `feedback_text`, and optionally `options` (for MCQ answer choices).
**Returns:** Redirect back to `GET /create/<video_id>` (standard POST-redirect-GET pattern to prevent duplicate submissions on refresh).
**Subsystem:** Content Management
**Justification:** The POST complement to Route 2. Writes the new question record to D2: Questions and redirects back to the creation page so the student sees their new question in the list. Using POST-redirect-GET is standard practice and avoids the "resubmit form?" warning on browser refresh.

#### Route 4: `GET /watch/<video_id>`

**Purpose:** Serves the video player page -- the core session experience.
**Receives:** `video_id` as URL parameter.
**Returns:** Rendered HTML template (`watch.html`) containing:
  - The YouTube IFrame Player (initialized via JavaScript with the video_id)
  - A question overlay area (initially hidden, shown when checkpoint is reached)
  - A feedback display area
  - Session progress indicator (e.g., "Question 2 of 5")
  - Checkpoint data embedded in the page as a JavaScript variable (JSON array of checkpoints loaded from D2: Questions)
  - A new session record is created in D3: Sessions when this page loads
**Subsystem:** User Interface + Video Playback + Content Management (reads checkpoint data)
**Justification:** This is the most important page in the system -- it's where active learning happens. The checkpoint data is loaded ONCE when this page renders, not queried again during the session. This is critical for SC11 (3-second question load) -- since the data is already in client memory, displaying a question when a checkpoint is reached requires zero server communication. The session_id is generated server-side and embedded in the page for use in subsequent AJAX calls.

**Why this page specifically needs AJAX:** Once the YouTube player is loaded and playing, reloading the page would:
1. Destroy the player instance
2. Lose the current playback position
3. Lose the checkpoint tracking state (which checkpoint are we on?)
4. Force re-initialization, creating a jarring experience
5. Potentially trigger re-creation of a session record

Therefore, all interactions on this page (submitting answers, receiving feedback, tracking progress) must happen via JavaScript fetch calls that communicate with the server WITHOUT reloading the page.

#### Route 5: `GET /api/checkpoints/<video_id>`

**Purpose:** Returns the checkpoint data for a video as JSON.
**Receives:** `video_id` as URL parameter.
**Returns:** JSON array of checkpoint objects, each containing: `checkpoint_id`, `timestamp`, `question_text`, `answer_type`, `options` (if MCQ), `correct_answer`, `feedback_text`. Sorted by timestamp ascending.
**Subsystem:** Content Management (reads from D2: Questions)
**Justification:** This provides an alternative to embedding checkpoint data directly in the HTML template. The video player page's JavaScript can call this endpoint on page load to get the checkpoint data. Using a dedicated API endpoint is cleaner than embedding large JSON in the HTML and makes it possible to reload checkpoint data without a full page refresh. However, this is a design choice -- the checkpoint data could equally be embedded in the template via Jinja2. Both approaches achieve the same result for SC11. The API approach is slightly more elegant and demonstrates understanding of client-server communication.

**Note:** This route could be eliminated by embedding checkpoint data in Route 4's template. I'm including it because: (a) it demonstrates API design, which is valuable for the NEA, (b) it separates concerns more cleanly, (c) it could be useful if the student wants to refresh checkpoint data without reloading the page (e.g., after adding a question mid-session in a future enhancement). The gateway/student-writer can decide whether to include it or simplify by embedding in the template.

#### Route 6: `POST /api/submit-answer`

**Purpose:** Receives a student's answer to a checkpoint question, evaluates it, saves the result, and returns feedback.
**Receives:** JSON body: `{ "session_id": int, "checkpoint_id": int, "student_answer": string }`
**Returns:** JSON response: `{ "correct": boolean, "feedback": string, "correct_answer": string }`
**Subsystem:** Question & Feedback Engine + Progress & Session Tracking
**Justification:** This is the heart of the AJAX interaction on the video player page. When the student submits an answer, JavaScript sends a POST request to this endpoint. Flask:
  1. Looks up the correct answer for this checkpoint_id in D2: Questions
  2. Compares the student's answer to the correct answer
  3. Writes an answer record to D4: Answers (session_id, checkpoint_id, student_answer, is_correct, timestamp)
  4. Returns the feedback JSON so JavaScript can display it without a page reload

This endpoint does double duty -- it both evaluates the answer AND records it. This is a pragmatic design choice: since the server already has all the information needed to record the answer at evaluation time, doing both in one request reduces complexity and network round-trips.

#### Route 7: `POST /api/complete-session`

**Purpose:** Marks a session as complete and returns the summary data.
**Receives:** JSON body: `{ "session_id": int }`
**Returns:** JSON response: `{ "total_questions": int, "correct_count": int, "score_percentage": float, "redirect_url": "/summary/<session_id>" }`
**Subsystem:** Progress & Session Tracking
**Justification:** When JavaScript detects that all checkpoints have been answered, it calls this endpoint to finalize the session. Flask:
  1. Updates the session record in D3: Sessions to mark it as complete
  2. Calculates the summary statistics from D4: Answers
  3. Returns summary data AND a redirect URL so the JavaScript can navigate to the full summary page

Why not just redirect from JavaScript directly to `/summary/<session_id>`? Because the session needs to be marked complete in the database BEFORE the summary page tries to render it. This endpoint ensures the database update happens first.

#### Route 8: `GET /summary/<session_id>`

**Purpose:** Serves the session summary page after a completed session.
**Receives:** `session_id` as URL parameter.
**Returns:** Rendered HTML template (`summary.html`) containing:
  - Overall score (correct/total, percentage)
  - Per-question breakdown (question text, student's answer, correct answer, whether correct)
  - Completion status
  - Navigation: "Try Again" (link to `/watch/<video_id>`), "Home" (link to `/`), "Progress" (link to `/progress`)
**Subsystem:** Progress & Session Tracking + User Interface
**Justification:** SC7 requires "a summary of the student's performance for that session." This page fulfills that criterion. It's a standard page load (not AJAX) because the student has finished the session -- there's no persistent state to preserve.

#### Route 9: `GET /progress`

**Purpose:** Serves the progress dashboard showing historical performance across all sessions.
**Receives:** Nothing (no parameters).
**Returns:** Rendered HTML template (`progress.html`) containing:
  - List of all past sessions (video name, date, score, completion status)
  - Overall statistics (total sessions, average score, most-practiced videos)
**Subsystem:** Progress & Session Tracking + User Interface
**Justification:** SC8 requires "store performance data across multiple sessions so students can track their progress over time." This page displays that stored data. It's a standard page load -- historical data doesn't change while the student is viewing it.

### Route Summary Table

| Route | Method | Type | Page Reload? | Subsystem(s) |
|-------|--------|------|-------------|---------------|
| `/` | GET | HTML | Yes | UI, Content Mgmt |
| `/create/<video_id>` | GET | HTML | Yes | UI, Content Mgmt |
| `/create/<video_id>` | POST | Redirect | Yes (PRG) | Content Mgmt |
| `/watch/<video_id>` | GET | HTML | Yes (initial load only) | UI, Video Playback, Content Mgmt |
| `/api/checkpoints/<video_id>` | GET | JSON | No (AJAX) | Content Mgmt |
| `/api/submit-answer` | POST | JSON | No (AJAX) | Q&F Engine, Progress |
| `/api/complete-session` | POST | JSON | No (AJAX) | Progress |
| `/summary/<session_id>` | GET | HTML | Yes | Progress, UI |
| `/progress` | GET | HTML | Yes | Progress, UI |

**9 routes total.** 5 serve HTML pages (standard page loads). 1 handles form submission (POST-redirect-GET). 3 are JSON API endpoints (AJAX on the video player page). This is at the upper end of the 6-8 range suggested in the task frame, but each route has a clear, distinct purpose. If simplification is needed, Route 5 (`/api/checkpoints`) could be eliminated by embedding data in Route 4's template, bringing the count to 8.

### Route Structure Justification

Why these routes and not others?

1. **Separation of creation and consumption.** `/create` and `/watch` are separate pages because the student is in fundamentally different modes. Combining them would create a cluttered, confusing interface (violating SC13).

2. **API routes only where needed.** The three `/api/` routes exist because the video player page cannot reload. All other pages use standard HTML rendering because it's simpler and there's no technical reason to use AJAX.

3. **No user authentication routes.** The tool has no login/registration. It's a single-user tool running locally. This keeps the route structure focused on the core functionality.

4. **No video search API route.** Students find videos on YouTube and paste the URL. This avoids YouTube Data API complexity (API keys, quotas, OAuth) that would exceed A-level scope without adding pedagogical value.

---

## 5. Component Interaction Examples

### Interaction 1: Adding a New Video and Creating Questions

**Scenario:** The student has found a YouTube video on photosynthesis and wants to set up questions for it.

1. Student is on the Home page (`/`).
2. Student pastes the YouTube URL (e.g., `https://www.youtube.com/watch?v=ABC123`) into the input field.
3. Student clicks "Add Video" button.
4. **Browser** sends a standard form POST to the server (or a GET redirect to `/create/ABC123` -- design choice for the student-writer to make in Development).
5. **Flask** receives the video ID (`ABC123`), creates a record in D1: Videos (if it doesn't already exist), and serves the creation page (`/create/ABC123`).
6. **Browser** renders the creation page. The page includes an embedded YouTube player showing the video and an empty question form.
7. Student watches/skims the video, identifies a good checkpoint moment (e.g., 3 minutes 45 seconds in, after an explanation of the light-dependent reactions).
8. Student fills in the question form:
   - Timestamp: `225` (3:45 in seconds)
   - Question: "Why do the light-dependent reactions only occur in the thylakoid membrane?"
   - Type: Text (free response)
   - Correct answer: "Because that's where the photosynthetic pigments and electron transport chain are located"
   - Feedback: "The thylakoid membrane contains chlorophyll and the proteins needed for the electron transport chain. Without these, light energy can't be captured or converted."
9. Student clicks "Save Question."
10. **Browser** sends POST to `/create/ABC123` with the form data.
11. **Flask** validates the data (timestamp is a positive number, all required fields present), writes a new record to D2: Questions, and redirects back to `GET /create/ABC123`.
12. **Browser** follows the redirect. The creation page now shows the new question in the "Existing Questions" list below the form.
13. Student repeats steps 7-12 to add more questions at different timestamps.
14. When done, student clicks "Start Session" which links to `/watch/ABC123`.

**Key data flow:** Student input -> Browser form -> Flask POST handler -> SQLite write -> Redirect -> Flask GET handler -> SQLite read -> Rendered HTML with updated question list.

### Interaction 2: Playing a Video Session and Answering a Checkpoint Question

**Scenario:** The student starts a session on the photosynthesis video with 4 checkpoints.

1. Student clicks "Start Session" from the home page or creation page.
2. **Browser** navigates to `/watch/ABC123` (standard page load).
3. **Flask** receives the GET request:
   a. Queries D1: Videos for video metadata (title, ID).
   b. Queries D2: Questions for all checkpoints associated with `ABC123`, ordered by timestamp ascending.
   c. Creates a new session record in D3: Sessions (video_id, start_time, status="in_progress").
   d. Renders `watch.html`, passing: video_id, session_id, checkpoint data as a JSON-serializable list.
4. **Browser** receives the HTML page and begins rendering.
5. **JavaScript** on the page:
   a. Parses the checkpoint data (either from a `<script>` tag variable or by calling `GET /api/checkpoints/ABC123`).
   b. Initializes the YouTube IFrame Player with video ID `ABC123`.
   c. Sets `currentCheckpointIndex = 0`.
   d. Starts a `setInterval` timer that runs every 500ms.
6. **YouTube Player** loads the video. Student clicks play (or it autoplays, depending on design).
7. Video plays. The interval timer runs every 500ms:
   ```
   Every 500ms:
     currentTime = player.getCurrentTime()
     nextCheckpoint = checkpoints[currentCheckpointIndex]
     if currentTime >= nextCheckpoint.timestamp:
       triggerCheckpoint(nextCheckpoint)
   ```
8. At 3:45 (225 seconds), `currentTime >= 225`. The timer triggers the checkpoint.
9. **JavaScript** calls `player.pauseVideo()`. The video stops.
10. **JavaScript** displays the question overlay:
    - Shows question text: "Why do the light-dependent reactions only occur in the thylakoid membrane?"
    - Shows a text input field.
    - Shows a "Submit Answer" button.
    - The "Continue" button is NOT shown yet.
11. Student types their answer: "Because chlorophyll is in the thylakoid"
12. Student clicks "Submit Answer."
13. **JavaScript** sends a fetch POST request:
    ```javascript
    fetch('/api/submit-answer', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        session_id: 42,
        checkpoint_id: 7,
        student_answer: "Because chlorophyll is in the thylakoid"
      })
    })
    ```
14. **Flask** receives the POST at `/api/submit-answer`:
    a. Reads `checkpoint_id: 7` and queries D2: Questions for the correct answer.
    b. Compares student's answer to correct answer. (For text: could be keyword match -- does the answer contain key terms? Detail for 2.3 Algorithms.)
    c. Determines: partially correct but incomplete (or incorrect, depending on evaluation strictness -- design decision for 2.3).
    d. Writes to D4: Answers: `{ session_id: 42, checkpoint_id: 7, student_answer: "Because chlorophyll is in the thylakoid", is_correct: false, answered_at: <timestamp> }`
    e. Returns JSON:
       ```json
       {
         "correct": false,
         "feedback": "The thylakoid membrane contains chlorophyll and the proteins needed for the electron transport chain. Without these, light energy can't be captured or converted.",
         "correct_answer": "Because that's where the photosynthetic pigments and electron transport chain are located"
       }
       ```
15. **JavaScript** receives the response and updates the DOM:
    - Hides the answer input and submit button.
    - Shows feedback: "Not quite. [feedback text]"
    - Shows the correct answer for comparison.
    - Shows the "Continue" button.
16. Student reads the feedback, understands the gap in their answer.
17. Student clicks "Continue."
18. **JavaScript**:
    a. Hides the question overlay.
    b. Increments `currentCheckpointIndex` to 1.
    c. Calls `player.playVideo()` to resume.
19. Video resumes. The interval timer continues polling. The process repeats for checkpoints at indices 1, 2, and 3.

**Key data flow during the session:** All question DATA is already in the client's memory (loaded at step 5a). The only server communication during the session is the answer submission/feedback cycle (steps 13-15). This means question display is INSTANT (pure DOM manipulation, no network latency), satisfying SC11's 3-second requirement. Only the answer evaluation hits the server.

### Interaction 3: Session Completion and Summary

**Scenario:** The student has answered all 4 checkpoints. The video reaches the end (or the last checkpoint is answered).

1. After the student clicks "Continue" on the 4th (final) checkpoint, JavaScript increments `currentCheckpointIndex` to 4.
2. JavaScript checks: `currentCheckpointIndex >= checkpoints.length` (4 >= 4 = true). Session is complete.
3. **JavaScript** shows a completion indicator on the page (e.g., "Session Complete!" banner -- satisfying SC9).
4. **JavaScript** sends a fetch POST to `/api/complete-session`:
   ```javascript
   fetch('/api/complete-session', {
     method: 'POST',
     headers: { 'Content-Type': 'application/json' },
     body: JSON.stringify({ session_id: 42 })
   })
   ```
5. **Flask** receives the POST:
   a. Queries D4: Answers for all records where `session_id = 42`.
   b. Calculates: total = 4, correct = 2, percentage = 50%.
   c. Updates D3: Sessions record for session 42: `status = "completed"`, `score = 50`, `completed_at = <timestamp>`.
   d. Returns JSON:
      ```json
      {
        "total_questions": 4,
        "correct_count": 2,
        "score_percentage": 50.0,
        "redirect_url": "/summary/42"
      }
      ```
6. **JavaScript** receives the response and either:
   a. Displays a brief summary on the video page with a "View Full Summary" link, OR
   b. Automatically redirects to `/summary/42` after a short delay.
7. **Browser** navigates to `/summary/42` (standard page load -- we're leaving the video page now, so AJAX is no longer needed).
8. **Flask** serves `GET /summary/42`:
   a. Queries D3: Sessions for session 42 metadata (video_id, score, completion time).
   b. Queries D4: Answers for all answer records in session 42, joining with D2: Questions to get question text and correct answers.
   c. Renders `summary.html` with:
      - Video title
      - Overall score: "2 out of 4 (50%)"
      - Per-question breakdown table: question text, student's answer, correct answer, correct/incorrect indicator
      - Navigation buttons: "Try Again" -> `/watch/ABC123`, "Home" -> `/`, "View Progress" -> `/progress`
9. Student reviews their performance. SC7 is satisfied.

### Interaction 4: Viewing Progress Dashboard

**Scenario:** The student wants to see their performance across all sessions.

1. Student clicks "Progress" from the home page or summary page.
2. **Browser** navigates to `/progress` (standard page load).
3. **Flask** serves `GET /progress`:
   a. Queries D3: Sessions for all session records, joined with D1: Videos for video titles.
   b. Queries D4: Answers for aggregate statistics (could be done with SQL GROUP BY).
   c. Calculates: total sessions, average score, per-video statistics.
   d. Renders `progress.html` with:
      - A table or list of all sessions: video title, date, score, completion status
      - Overall statistics: "12 sessions completed, average score 67%"
      - Per-video breakdown: "Photosynthesis: 3 sessions, average 58%, improving"
4. Student can see their progress over time. SC8 is satisfied.

**Key note:** The progress page is entirely server-rendered. There's no need for AJAX here -- the data is static (it only changes when a new session is completed). A standard page load is simpler and appropriate.

---

## 6. Key Design Decisions & Justifications

### Decision 1: Hybrid Client-Server Communication (AJAX for Video Page, Page Loads Elsewhere)

**Choice:** The video player page (`/watch/<video_id>`) uses AJAX/fetch for all interactions. All other pages use standard page loads with server-rendered HTML.

**Why this approach:**
The YouTube IFrame Player is a JavaScript object that exists in the browser's memory. When the page reloads:
- The player instance is destroyed
- The current playback position is lost
- Any JavaScript variables (checkpoint index, session state) are wiped
- The player must be re-initialized, causing a visible loading delay

This means any interaction during a video session (submitting an answer, getting feedback, moving to the next checkpoint) MUST happen without a page reload. AJAX/fetch achieves this -- JavaScript can send data to Flask and receive responses while the page stays loaded.

**Why not AJAX everywhere?** For pages without persistent client-side state (home, create, summary, progress), AJAX adds complexity without benefit. Server-rendered HTML with standard navigation is:
- Simpler to implement (no need to build client-side rendering logic)
- Simpler to debug (view page source shows the complete page)
- Standard practice for Flask applications
- Appropriate for A-level (demonstrates server-side rendering AND client-server AJAX -- showing both approaches is actually better for marks than using only one)

**Alternative considered:** Single Page Application (SPA) with all AJAX. Rejected because:
- Requires building a client-side router (effectively reimplementing React without React)
- All rendering logic moves to JavaScript, making the Flask backend just a JSON API
- Far too complex for A-level scope
- The examiner wants to see Flask template rendering, not a JavaScript-only frontend

**Alternative considered:** Full page reloads everywhere. Rejected because:
- YouTube player state is destroyed on reload (as explained above)
- The checkpoint question-answer cycle would require the student to re-watch from the beginning after every answer
- This would make the tool unusable

### Decision 2: Pre-Loading Checkpoint Data at Page Load

**Choice:** All checkpoint data (timestamps, question text, correct answers, feedback) is loaded into the browser's memory when the video player page first loads. During the session, displaying a question at a checkpoint is pure client-side DOM manipulation -- no server request is needed.

**Why this approach:**
SC11 requires questions to load within 3 seconds of reaching a checkpoint. If the system had to query the database every time a checkpoint was reached:
1. JavaScript detects checkpoint (0ms)
2. JavaScript sends fetch request to Flask (~10ms)
3. Flask receives request, queries SQLite (~50-100ms)
4. Flask returns JSON response (~10ms)
5. JavaScript receives response and renders question (~10ms)

Total: ~80-130ms, well within 3 seconds. So technically, per-checkpoint querying WOULD meet SC11. However, pre-loading is still better because:
- **Reliability:** Network hiccups or server delays can't affect question display. If Flask is momentarily slow (e.g., SQLite is locked), the question still appears instantly.
- **Simplicity:** The JavaScript checkpoint handler is simpler -- it just reads from an array in memory instead of making an async request and handling loading states/errors.
- **Fewer server requests:** A video with 5 checkpoints means 5 fewer HTTP requests during the session.

**The trade-off:** Pre-loading means the correct answers are in the browser's memory (inspectable via browser developer tools). A student could cheat by looking at the JavaScript data. This is an acceptable limitation because:
- The tool is for self-directed revision, not exam conditions
- Cheating only hurts the student themselves
- Preventing this would require per-checkpoint server queries, adding complexity for a marginal benefit
- A student who inspects developer tools to find answers is already engaging with the content more than someone passively watching

**Alternative considered:** Load questions one at a time when each checkpoint is reached. Rejected for the reliability and simplicity reasons above.

**Alternative considered:** Load only question text and answer options at page load, but keep correct answers server-side (fetched on answer submission). This is a middle ground that prevents casual cheating while maintaining fast question display. **This is actually a viable alternative.** The correct answer is only needed when the student submits -- and that submission already goes to the server. The trade-off is that the feedback text would also need to come from the server response (which it already does in the current design). This approach is worth considering and the student-writer could mention it as a refinement. However, for the initial design, keeping all data client-side is simpler.

### Decision 3: Write Answer Records After Each Question, Not At Session End

**Choice:** Each time the student submits an answer, the response is written to D4: Answers immediately (in the same `/api/submit-answer` request that evaluates the answer).

**Why this approach:**
- **Data preservation:** If the student closes the browser mid-session (battery dies, connection drops, accidentally closes tab), all answers up to that point are saved. The student can see their partial progress.
- **Simplicity:** The `/api/submit-answer` endpoint already has all the information needed to write the record. Adding a database write to an existing request is simpler than building a separate "save session" mechanism.
- **Summary calculation:** The summary page doesn't need the client to send a summary of all answers. It just queries D4: Answers for the session_id and calculates from the stored records.

**Alternative considered:** Accumulate all answers in JavaScript, send them all at session end. Rejected because:
- Data loss risk if browser closes early
- Requires JavaScript to maintain a growing array of answer data
- The summary endpoint would need to receive and validate a potentially large JSON payload
- More complex error handling (what if the end-of-session request fails?)

### Decision 4: Student-Authored Questions (Not AI-Generated)

**Choice:** Students create questions manually through a dedicated creation page. The system ships with pre-seeded example data for demonstration/testing.

**Why this approach:**
This was flagged in the Analysis phase transition as THE bridge problem between Analysis and Design. Students choose their own videos (F5), but videos don't come with questions. Someone has to create them.

- **Student-created questions are pedagogically valuable.** Elaboration (explaining content as if teaching someone) was identified in Analysis 1.1 as an effective revision technique. Writing questions IS elaboration -- the student must understand the content well enough to formulate a meaningful question about it.
- **It's within A-level scope.** The creation page is standard CRUD (Create, Read, Update, Delete) operations on a database -- exactly the kind of thing the A-level course teaches.
- **It gives the student full ownership.** Every line of code in the question creation system is the student's. No external API, no AI black box, no dependency on third-party services.

**Alternative considered:** AI-generated questions using an LLM API. Rejected because:
- Requires API key management and network requests to an external service
- Introduces non-deterministic behavior (same video could produce different questions each time)
- The student cannot explain or take credit for the question generation logic
- Cost and availability concerns
- Exceeds A-level scope significantly
- Should be acknowledged as a potential future enhancement in Evaluation (not ignored)

**Alternative considered:** Community-shared question database. Rejected because:
- Requires user accounts and authentication (excluded from scope)
- Requires a hosted server (not just local Flask)
- Content moderation concerns
- Exceeds A-level scope

### Decision 5: YouTube URL/ID Input Rather Than YouTube Data API Search

**Choice:** Students find videos on YouTube (using YouTube's own search) and paste the URL or video ID into the tool. The tool does NOT implement its own video search.

**Why this approach:**
- **Avoids YouTube Data API complexity.** The YouTube Data API (for searching) requires: API key registration, OAuth 2.0 for some endpoints, quota management (10,000 units/day limit), and handling paginated results. This is a significant implementation burden for a feature that adds little value.
- **Students already know how to find videos on YouTube.** They search YouTube daily. The tool's value is in the checkpoint/question mechanism, not in being a YouTube search engine.
- **Fewer external dependencies.** The only YouTube API the system uses is the IFrame Player API, which is client-side JavaScript with no API key required. Keeping it this way simplifies the tech stack.

**What the tool DOES validate:** When a student enters a YouTube URL/ID, the system can validate it by attempting to load the IFrame Player. If the video doesn't exist or is private, the player will return an error that JavaScript can catch and display to the user.

**Alternative considered:** Implement YouTube Data API search with a search bar. Rejected for the complexity reasons above. Could be mentioned as a future enhancement in Evaluation.

### Decision 6: Subsystem Decomposition Granularity

**Choice:** 5 subsystems (Video Playback, Question & Feedback Engine, Content Management, Progress & Session Tracking, User Interface).

**Why 5 and not fewer?**
- Fewer than 4 would mean combining concerns that have different technical domains (e.g., combining Video Playback with Question Engine would mix YouTube API client-side code with database query server-side code).
- The 8 features from Analysis 1.4 naturally cluster into these 5 groups. Fewer subsystems would require one subsystem to handle unrelated features.

**Why 5 and not more?**
- More than 6 would create subsystems with very narrow responsibilities (e.g., separating "Feedback" from "Question Presentation" when they're part of the same user interaction and share the same Flask endpoint).
- Over-decomposition creates interface complexity -- more subsystems means more defined interfaces between them, which means more code just for communication.
- A-level scope is best served by a decomposition that's detailed enough to demonstrate understanding but not so detailed that it becomes bureaucratic.

---

## 7. Success Criteria Traceability

For each of the 13 success criteria from Analysis 1.6, here is how the system architecture enables it:

**SC1: Pause at checkpoint timestamps, display question, require answer before continuing.**
- Video Playback subsystem monitors playback time via YouTube IFrame API's `getCurrentTime()` and calls `pauseVideo()` when a checkpoint timestamp is reached.
- Question & Feedback Engine displays the question overlay and hides the "Continue" button until an answer is submitted and feedback is shown.
- Route `/watch/<video_id>` loads checkpoint data; route `/api/submit-answer` handles the answer cycle.
- The "require answer before continuing" constraint is enforced client-side: the "Continue" button (which triggers `playVideo()`) only appears after feedback is displayed.

**SC2: Questions test application/explanation, not just recall.**
- This is primarily a content quality criterion, not a system design one. The system SUPPORTS it by:
  - Content Management's question creation form accepts free-text questions (not just MCQ), enabling application-type questions.
  - The question type field allows the creator to choose formats appropriate for testing application.
  - The system does not constrain question content -- it presents whatever questions are stored.
- **Acknowledged limitation:** The system cannot automatically verify that a question tests application vs. recall. This is a human judgment that happens at question creation time.

**SC3: Immediate feedback after each answer.**
- Question & Feedback Engine returns feedback in the `/api/submit-answer` JSON response.
- JavaScript displays the feedback immediately upon receiving the response.
- "Immediate" is achieved because the fetch request is fast (~100ms typical) and the UI updates without page reload.

**SC4: Constructive feedback on wrong answers.**
- The feedback_text field in D2: Questions stores explanation text for each question.
- When a student answers incorrectly, `/api/submit-answer` returns the stored feedback text, the correct answer, and `correct: false`.
- JavaScript displays this constructively (not just "Wrong") -- the UI design (Section 2.4) will determine the exact presentation.

**SC5: Students can search for and select own videos.**
- Content Management subsystem handles video input on the home page (`/`).
- Students paste YouTube URLs/IDs into an input field.
- Previously-used videos are listed for easy re-selection.
- The creation page (`/create/<video_id>`) allows setting up questions for any video.

**SC6: Works with YouTube videos.**
- Video Playback subsystem uses the YouTube IFrame Player API exclusively.
- Video IDs are passed to the YouTube player on initialization.
- The system is designed around YouTube as the video source (embedded in the tech stack decision from Analysis 1.5).

**SC7: Session performance summary after completion.**
- Progress & Session Tracking calculates summary statistics when `/api/complete-session` is called.
- Route `/summary/<session_id>` renders a dedicated summary page with score, per-question breakdown, and navigation options.

**SC8: Store performance data across sessions.**
- D3: Sessions stores all session records persistently in SQLite.
- D4: Answers stores all individual answer records.
- Route `/progress` queries this historical data and displays it.
- Data persists because SQLite writes to a file on disk -- closing the browser doesn't lose data.

**SC9: Completion indicator when session finishes.**
- Video Playback detects when `currentCheckpointIndex >= checkpoints.length`.
- JavaScript displays a "Session Complete" visual indicator.
- The `/api/complete-session` endpoint marks the session as complete in the database.

**SC10: Mechanism for creating questions and associating with timestamps.**
- Content Management subsystem provides the question creation page (`/create/<video_id>`).
- Route `POST /create/<video_id>` writes question records (with timestamp, question text, correct answer, feedback) to D2: Questions.
- The creation page includes an embedded video player so students can identify timestamps.

**SC11: Questions load within 3 seconds of checkpoint.**
- Checkpoint data is pre-loaded when the video player page loads (Route 4 or Route 5).
- When a checkpoint is reached, the question is displayed from client-side memory -- no server request needed.
- Display latency is effectively 0ms (DOM manipulation only), far below the 3-second threshold.
- The only server communication during a session is answer submission, which is not time-critical for question display.

**SC12: Works in Chrome and Firefox.**
- The YouTube IFrame Player API is officially supported in both Chrome and Firefox.
- Vanilla HTML/CSS/JavaScript is cross-browser by default (no browser-specific APIs used).
- Flask serves standard HTTP responses -- the browser doesn't matter on the server side.
- Testing in both browsers will be planned in Section 2.6.

**SC13: Interface navigable without written instructions.**
- User Interface subsystem owns this criterion.
- The page structure (5 distinct pages with clear purposes) provides natural navigation.
- Each page has clear calls-to-action: "Add Video," "Start Session," "Submit Answer," "Continue," "View Progress."
- Wireframes in Section 2.4 will design the specific layout and labeling.
- The user journey flowchart (Section 2) shows that navigation follows a logical path that students would expect.

---

## 8. Feature Implementation Map

| Feature | Primary Subsystem(s) | Flask Routes | Client-Side Components | Data Stores |
|---------|----------------------|-------------|----------------------|-------------|
| **F1: Video checkpoint pausing** | Video Playback, Q&F Engine | `/watch/<video_id>`, `/api/checkpoints/<video_id>`, `/api/submit-answer` | YouTube player, interval timer, question overlay | D2 (checkpoint timestamps) |
| **F2: Application-level questions** | Q&F Engine, Content Management | `/create/<video_id>` (creation), `/watch/<video_id>` (presentation) | Question display, answer input | D2 (question text, type) |
| **F3: Immediate feedback** | Q&F Engine | `/api/submit-answer` | Feedback display area | D2 (feedback text) |
| **F4: Constructive wrong-answer feedback** | Q&F Engine | `/api/submit-answer` | Feedback display (differentiated for wrong vs right) | D2 (feedback text) |
| **F5: Student video selection** | Content Management | `/`, `/create/<video_id>` | Video URL input, video list | D1 (video records) |
| **F6: Session performance summary** | Progress & Session Tracking | `/api/complete-session`, `/summary/<session_id>` | Summary display | D3 (session records), D4 (answer records) |
| **F7: Cross-session progress tracking** | Progress & Session Tracking | `/progress` | Progress dashboard display | D3, D4 |
| **F8: Completion indicators** | Video Playback (detection), Progress (recording), UI (display) | `/api/complete-session` | "Session Complete" banner/element | D3 (completion status) |

---

## 9. Flags & Concerns

### [FLAG: Question Authoring UX Friction]
The decision to have students create their own questions means there's a setup cost before each new video session. A student must: (1) find a video, (2) create questions for it, (3) then watch with those questions. Steps 1-2 happen before any active-learning benefit kicks in. This is a legitimate UX concern. The mitigation is:
- Pre-seeded example videos reduce friction for first-time use
- Previously-used videos with existing questions require no setup to re-watch
- The creation process itself is pedagogically valuable (elaboration)
- The gateway/student-writer should frame this honestly in the writeup, not hide it

### [FLAG: Text Answer Evaluation is Under-Specified]
For MCQ questions, evaluation is straightforward (exact match on the selected option). For free-text answers, evaluation is harder. The current design says "compare student answer to correct answer" but doesn't specify HOW. This must be resolved in Section 2.3 (Key Algorithms). Options include:
- Exact string match (too strict -- spelling mistakes fail)
- Case-insensitive match (slightly better)
- Keyword matching (check if key terms appear in the answer)
- Show the model answer and let the student self-assess ("Compare your answer to the model answer. Did you get the key points?")

The last option (self-assessment) is actually the most appropriate for application-level questions where there's no single correct phrasing. It also aligns with the pedagogical goal -- the student reflects on their own understanding. This is a significant design decision that should be explored in 2.3.

### [FLAG: Session ID Generation]
The design mentions session_id but doesn't specify how it's generated. This is a 2.2/2.3 detail (database auto-increment ID is the obvious answer for SQLite), but the architecture should note that session_id is created when `/watch/<video_id>` is first loaded and passed to all subsequent AJAX calls on that page.

### [FLAG: Video Player Page as Single Point of Complexity]
The `/watch/<video_id>` page is by far the most complex page in the system. It handles: YouTube player initialization, checkpoint timing, question display, answer submission, feedback display, session state management, and completion detection. The student-writer should acknowledge this complexity and explain that it's necessary because all these features must work together without page reloads. This is a good opportunity to demonstrate awareness of complexity management.

### [FLAG: No Delete/Edit Routes for Questions in Route List]
The route structure includes creation (`POST /create/<video_id>`) but not explicit edit/delete routes for existing questions. The creation page lists existing questions with edit/delete options, but the routes to handle those actions aren't listed. Options:
- Add `POST /edit-question/<question_id>` and `POST /delete-question/<question_id>` routes (adds 2 more routes, total 11)
- Handle edit/delete as additional form actions within `POST /create/<video_id>` (using a hidden field to distinguish create/edit/delete)
- Leave CRUD details for Development phase

Recommendation: Note the need in the design but keep the route list focused on the core 9 routes. Edit/delete can be handled as variations of the create POST or added as needed during Development. The student-writer should mention this as a "during development I added..." moment.

---

## 10. Design Decision Summary for Student-Writer

The following decisions have been made and justified in this analysis. The student-writer should present each one with reasoning in an authentic student voice:

1. **5-subsystem decomposition** -- because the 8 features naturally cluster into 5 areas of responsibility
2. **AJAX for video page, page loads elsewhere** -- because YouTube player state is destroyed on reload
3. **Pre-loaded checkpoint data** -- because SC11 requires fast question display, and pre-loading eliminates network latency
4. **Write answers after each question** -- because mid-session data loss is unacceptable
5. **Student-authored questions with pre-seeded examples** -- because it's within scope, pedagogically valuable, and avoids AI/API complexity
6. **YouTube URL input instead of search API** -- because students already find videos on YouTube, and the Data API adds complexity without value
7. **9 Flask routes (5 HTML, 1 redirect, 3 JSON API)** -- because each route maps to a distinct user action in the journey
8. **4 data stores** -- because separating content data from performance data clarifies the data flow

Each of these should be framed as "I considered X but chose Y because Z" in the final writeup.

---

### Status: [STATUS: ready]

This analysis is complete and covers all 8 deliverables requested in the task frame. All 8 features are mapped to subsystems and routes. All 13 success criteria have clear implementation paths. The design is A-level appropriate -- no microservices, no enterprise patterns, no external APIs beyond the YouTube IFrame Player. The question authoring problem (flagged as the examiner's top question) is directly addressed with a justified, scope-appropriate solution.

The output is ready for the synthesizer to organize, the spec-checker to verify, and the gateway to translate into student-writer guidance.
