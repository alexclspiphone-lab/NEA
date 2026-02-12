# Deep Analysis: Section 2.4 User Interface Design

## Section Placement

**Primary section: Design 2.4**. This is squarely within the Design section. The key discipline here is:

- **What goes IN 2.4**: Page layouts, element positioning, navigation flow, usability feature descriptions, justification of design choices with stakeholder evidence, wireframe descriptions, interactive element specifications.
- **What does NOT go in 2.4**: Implementation details (CSS code, JavaScript event handlers, HTML structure) -- that is Development. How the YouTube IFrame API is initialized -- that is 2.1/2.3. Database queries that populate pages -- that is 2.2. How answers are evaluated -- that is 2.3. Actual test evidence of usability -- that is Testing.

The section should show a moderator exactly what each screen looks like and why, so they could reconstruct the interface without seeing any code. Every usability choice must connect to either a stakeholder quote (from 1.2) or a success criterion (from 1.6).

---

## Problem Decomposition

The UI design problem breaks into five interconnected sub-problems:

### Sub-Problem 1: What pages exist and what does each show?
This is largely answered by 2.1 (9 routes, 5 HTML-serving routes). The five pages are:
1. **Home** (`/`) -- video entry + history
2. **Question Creation** (`/create/<video_id>`) -- authoring interface
3. **Video Player** (`/watch/<video_id>`) -- the core experience
4. **Session Summary** (`/summary/<session_id>`) -- results review
5. **Progress Dashboard** (`/progress`) -- historical performance

### Sub-Problem 2: For each page, what elements are needed and where?
Each page needs: layout structure, key UI elements, interactive controls, data displayed, visual hierarchy. This is the bulk of the wireframe work.

### Sub-Problem 3: How do users navigate between pages?
Navigation flow must be intuitive enough to satisfy SC13 (no written instructions needed). Must cover: primary paths, secondary paths, and error states.

### Sub-Problem 4: How do design choices serve stakeholder needs?
Every significant UI decision must trace to stakeholder evidence. This is what separates Band 2 ("some usability features identified") from Band 3 ("usability features described and justified").

### Sub-Problem 5: How does the question overlay mechanism work?
This is the most complex UI element -- a modal that takes over the video player page at checkpoint moments. It needs careful specification because it is the core mechanism of the entire tool.

### Dependencies
- Sub-problems 1 and 3 depend on 2.1 (routes and system flow already established)
- Sub-problem 2 is the main design work
- Sub-problem 4 depends on 1.2 (stakeholder research) and 1.6 (success criteria)
- Sub-problem 5 is a focused deep-dive within sub-problem 2

---

## Depth Assessment

**Deep analysis** warranted. Reasoning:

1. The UI is the only part of the system the user directly experiences. Every other design decision (database, algorithms, data structures) is invisible to the student -- the UI is where those decisions become tangible.
2. The OCR Band 3 descriptor explicitly requires "usability features described and justified." A shallow treatment here directly costs marks.
3. The stakeholder tensions (Patterson's productive discomfort vs. Jordan's abandonment threshold, Tyler's need for forced engagement vs. Priya's need for efficiency) all manifest as UI design decisions. These tensions can't be resolved superficially.
4. The question overlay mechanism is architecturally significant -- it defines the core user experience and must be specified precisely enough that a third party could understand how it works.
5. SC13 ("navigable without written instructions") is a non-functional criterion that is entirely about UI design. If this section doesn't address it convincingly, no other section can.

---

## Solution Pathways

### Decision 1: Question Display Mechanism

**Option A: Modal overlay on the video player page**
- Question appears as a centered overlay/popup on top of the (paused) video
- Video remains visible but dimmed/blurred in the background
- Student cannot interact with anything except the question until they answer
- Pros: Maintains context (student can see where they are in the video), feels integrated rather than jarring, prevents scrolling past or ignoring the question, single-page experience preserves YouTube player state
- Cons: More complex to implement in vanilla JS (but that's a Development concern, not Design), small screen sizes might feel cramped
- Stakeholder fit: Tyler ("I will always take the easy route if you let me") -- modal prevents avoidance. Jordan (doesn't want it to feel like school) -- overlay feels more modern/app-like than a separate page. SC13 -- modal is a widely understood UI pattern.
- OCR fit: Just right. Shows understanding of UI patterns without requiring framework knowledge.
- Evidence generated: Clear wireframe showing overlay states (pre-answer, post-answer), justification paragraph referencing stakeholder quotes.

**Option B: Inline section below the video**
- Question appears in a dedicated area below the video player
- Student could potentially scroll past it
- Pros: Simpler to implement, no overlay complexity
- Cons: Student can scroll past and ignore it (violates the core "forced engagement" concept), video player might scroll off screen on smaller displays, doesn't create the "stop and engage" moment that stakeholders described
- Stakeholder fit: FAILS Tyler's constraint. Doesn't create the forced pause that 7/9 stakeholders described.
- OCR fit: Too simple. Doesn't demonstrate design thinking.

**Option C: Separate page for each question**
- When checkpoint is reached, redirect to a new page showing the question
- After answering, redirect back to the video player page
- Pros: Clean separation of concerns
- Cons: DESTROYS the YouTube player state (this is the exact problem described in 2.1 -- page reloads reset the player). Would require complex state management to restore video position. Breaks the flow.
- Stakeholder fit: Technically works but the user experience is janky.
- OCR fit: Would create a serious contradiction with the architectural decisions already justified in 2.1.

**RECOMMENDATION: Option A (modal overlay)**. This is already implied by 2.1's architecture (AJAX for the /watch page specifically to avoid page reloads). It's the natural expression of the "forced engagement" concept. The design should specify two modal states: (1) question displayed, awaiting answer; (2) feedback displayed after submission, with "Continue" button.

---

### Decision 2: Home Page Design Philosophy

**Option A: Minimal -- URL input + video list only**
- Just a text input for YouTube URLs and a list of previously used videos
- No branding, no decoration, no feature explanation
- Pros: Fastest to load, least "school-like," respects Jordan's feedback, nothing to distract from the task
- Cons: First-time users have no context for what the tool does, might feel unfinished

**Option B: Guided -- URL input + video list + brief one-line explanation**
- Same as A but with a short heading explaining the tool ("Paste a YouTube video URL to start an active revision session")
- Pros: SC13 compliance (navigable without instructions means the interface itself must explain what to do), first-time users understand immediately what to do
- Cons: Marginally more content, but the text IS the navigation aid

**Option C: Feature-rich -- search, categories, recommendations**
- Rich dashboard with video search, topic categories, suggested content
- Pros: Feels more like a complete product
- Cons: Way beyond scope, no YouTube Data API (per 2.1 decision), would require search functionality not in success criteria, over-engineered

**RECOMMENDATION: Option B**. The one-line explanation IS the SC13 compliance mechanism. Without it, a new user landing on a blank page with just an input field doesn't know what to do. The heading serves as the instruction that eliminates the need for separate instructions. The video history list provides quick access for returning users. Keep the layout clean enough for Jordan, informative enough for SC13.

---

### Decision 3: Progress Visibility on the Video Player Page

**Option A: Progress bar + "Question X of Y" text**
- A thin progress bar at the top or bottom of the player, plus text like "Question 3 of 7"
- Pros: Two complementary indicators (visual + textual), Mia can see she's progressing, Priya can estimate remaining time
- Cons: Minor visual clutter

**Option B: Checkpoint timeline below the video**
- Small markers on a timeline showing where checkpoints are, with completed ones highlighted
- Pros: Students can see upcoming checkpoints, creates anticipation, shows spatial relationship between questions and video content
- Cons: More complex to design and implement, reveals checkpoint positions (students could game by skipping to just before a checkpoint -- though the system pauses anyway so this is moot)

**Option C: Both (progress bar/text + checkpoint timeline)**
- Pros: Maximum information for the student, addresses both Mia's need (am I making progress?) and Priya's need (how much is left?)
- Cons: Risks visual clutter on the most important page

**RECOMMENDATION: Option A as primary, with Option B as a secondary element below the video**. The "Question X of Y" indicator is essential -- it's the most direct way to show progress. A checkpoint timeline adds value because it shows the student the structure of the session, but it should be visually subtle (small dots, not a full timeline). The combination provides the "visible progress" that Mia and Priya both need without overwhelming the interface. If this feels cluttered, the checkpoint timeline can be dropped -- the "Question X of Y" text alone satisfies SC9 (completion indicator) and addresses the progress visibility stakeholder need.

---

### Decision 4: Session Summary Layout

**Option A: Score-first layout**
- Large score displayed prominently at the top ("5/7 correct -- 71%")
- Per-question breakdown below
- Navigation buttons at the bottom
- Pros: Immediate sense of accomplishment, clear outcome, most important information first
- Cons: If score is low, could feel punitive (Jordan concern)

**Option B: Review-first layout**
- Per-question breakdown shown first, with score at the bottom as a summary
- Pros: Emphasizes learning journey over final grade
- Cons: Buries the most-wanted information, students will scroll past everything to find their score

**Option C: Score-first with framing**
- Same as A, but the score display includes encouraging framing regardless of result
- For wrong answers, feedback is constructive (already required by SC4)
- Green/red indicators for correct/incorrect per question, but the overall tone is informational, not punitive
- Pros: Respects both Patterson (shows the reality of what you got right/wrong -- "productive discomfort") and Jordan (doesn't punish or shame)
- Cons: Finding the right tone is a writing/content challenge, not a layout challenge

**RECOMMENDATION: Option C**. Score prominently at the top (that's what students look for first), then per-question review below with green/red visual indicators and constructive feedback for wrong answers. This is the right balance: the score is honest (Patterson: learning requires discomfort) but the per-question feedback is constructive and helpful (SC4: "helps them understand the correct answer, rather than simply marking them wrong"). The layout doesn't need to solve the tone problem -- that's about the feedback TEXT content, which is a content authoring concern, not a UI layout concern.

---

### Decision 5: Question Creation Page Design

**Option A: Simple form + video player side by side**
- YouTube player on the left, question form on the right
- Student plays video, notes timestamp, fills in form, clicks save
- List of already-added questions below
- Pros: Can watch video and create questions simultaneously, natural workflow
- Cons: Side-by-side layout doesn't work well on small screens

**Option B: Stacked layout -- video on top, form below**
- YouTube player at the top, form below it
- Student pauses video at desired moment, scrolls down to enter question, clicks save
- Added questions listed below the form
- Pros: Works on all screen sizes, simpler layout, natural top-to-bottom flow
- Cons: Student may need to scroll between video and form, slight disconnect between watching and writing

**Option C: Two-step wizard -- first watch video and mark timestamps, then add questions**
- Step 1: Watch video, click "Add checkpoint here" to mark timestamps
- Step 2: For each marked timestamp, fill in question/answer/feedback
- Pros: Separates the two tasks (finding moments vs. writing questions)
- Cons: Over-engineered for A-level scope, more complex state management, student has to watch the whole video before writing any questions

**RECOMMENDATION: Option B (stacked layout)**. Reasoning:
1. It works on school Chromebooks (which often have smaller screens) -- side-by-side would be cramped.
2. The natural workflow is: play video, pause at an interesting moment, note the timestamp shown on the player, scroll down and enter it in the form. This is straightforward enough for SC13.
3. A "current timestamp" display near the form (showing where the video is paused) would help the student enter accurate timestamps without scrolling back up.
4. The list of already-added questions below the form gives the student a running view of their work, making it easy to spot gaps or adjust.
5. A "Start Session" button becomes available once at least one question has been added, providing a clear exit from creation into watching.

---

### Decision 6: Colour and Visual Tone

This is a genuine design tension. The tool must feel:
- NOT like school (Jordan: "they all feel like school")
- NOT like entertainment (the whole point is that passive entertainment is the problem)
- Professional enough to be taken seriously
- Warm enough to not feel clinical or punitive

**Option A: Dark theme (dark background, light text)**
- Pros: Feels modern, app-like rather than school-like, easy on the eyes during long study sessions, YouTube itself uses dark mode by default now
- Cons: Some students find dark themes harder to read, could feel too "serious"

**Option B: Light theme with muted colours**
- Neutral background (off-white/light grey), dark text, one accent colour for interactive elements
- Pros: Conventional, readable, doesn't distract from content
- Cons: Potentially bland, could feel "school-like" if the accent colour is wrong (avoid red/blue institutional colours)

**Option C: Light theme with warm accent colour**
- Same as B but the accent colour is something distinctive and non-institutional (e.g., a warm amber, soft teal, or muted purple -- NOT blue/red/green which read as "educational software")
- Pros: Readable, professional but not clinical, the accent colour provides identity without being distracting
- Cons: Colour choice is subjective

**RECOMMENDATION: Option C (light theme with a distinctive warm accent)**. The reasoning chain:
1. Jordan's rejection of "school-like" tools correlates with specific visual signals: bright primary colours, cartoon characters, gamification badges, busy layouts. A clean layout with a non-institutional accent colour avoids these signals.
2. The primary purpose of the UI is displaying video and text questions -- both are most readable on light backgrounds.
3. Green/red for correct/incorrect feedback is conventional and should be reserved specifically for that purpose (don't use green or red as the accent colour).
4. The specific colour choice is not a Design section decision -- it's an implementation detail. What matters for Design is the principle: minimal palette, one accent colour, green/red reserved for feedback.

**IMPORTANT NOTE for downstream agents**: Do NOT over-specify the colour palette. Naming a specific hex code is an implementation detail. The Design section should describe the *principle* (minimal, non-institutional, green/red reserved for feedback) and let Development handle the specifics. A student saying "I'll use a warm accent colour that doesn't look like school software" is authentic. A student specifying "#F5A623 at 60% opacity with a #2C3E50 header" is suspiciously precise for a Year 13 student writing a design document.

---

### Decision 7: Responsive Design Approach

The master plan correctly identifies this as a "grey area: mention briefly."

**RECOMMENDATION**: One brief paragraph acknowledging that the tool should work on different screen sizes (school Chromebooks, home laptops, potentially tablets) but NOT designing full responsive layouts. The stacked layout (video on top, content below) naturally adapts better than side-by-side layouts. Mention that CSS will handle basic responsiveness but detailed responsive design is beyond scope. This is honest, appropriate, and prevents the student from writing 500 words on media queries.

---

## Page-by-Page Design Specification

### PAGE 1: Home Page (`/`)

**Purpose**: Entry point. Two tasks: (1) start a new session by entering a YouTube URL, (2) return to a previous video.

**Layout** (top to bottom):
```
+--------------------------------------------------+
|  [Tool Name]                    [Progress] link   |
|--------------------------------------------------|
|                                                    |
|  Paste a YouTube video URL to start               |
|  an active revision session                        |
|                                                    |
|  +------------------------------------------+     |
|  | https://youtube.com/watch?v=...           |     |
|  +------------------------------------------+     |
|                              [Go] button           |
|                                                    |
|--------------------------------------------------|
|  Your Videos                                       |
|                                                    |
|  +----------------------------------------------+ |
|  | Video Title 1           Last: 5/7 (71%)      | |
|  |                         [Watch] [Add Qs]     | |
|  +----------------------------------------------+ |
|  | Video Title 2           Last: 3/4 (75%)      | |
|  |                         [Watch] [Add Qs]     | |
|  +----------------------------------------------+ |
|  | Video Title 3           Not attempted         | |
|  |                         [Watch] [Add Qs]     | |
|  +----------------------------------------------+ |
|                                                    |
+--------------------------------------------------+
```

**Key elements**:
- **Header**: Tool name on the left, link to Progress Dashboard on the right. Minimal -- no logo, no tagline beyond the tool name.
- **URL input section**: The most prominent element on the page. A single text input field wide enough for a full YouTube URL, with a "Go" button beside it. The instructional text above the input ("Paste a YouTube video URL to start an active revision session") serves as the SC13 compliance mechanism -- it tells the user exactly what to do without being a separate instruction page.
- **Video history list**: Below the input, a list of previously used videos pulled from the database. Each entry shows: video title (fetched from YouTube when first added), the last session score (e.g., "5/7 (71%)"), and two action buttons: "Watch" (starts a session) and "Add Questions" (goes to creation page). Videos without any questions yet show "No questions" instead of a score, with the "Add Questions" button more prominent. Videos with no attempts show "Not attempted."
- **Empty state**: If no videos exist yet, the list area shows a simple message: "No videos yet. Paste a YouTube URL above to get started."

**Interactive elements**:
- URL input field (text input, accepts paste)
- "Go" button: When clicked, Flask extracts the YouTube video ID from the URL, creates a video record in the database if it doesn't exist, and redirects to the question creation page (`/create/<video_id>`) if the video has no questions, or to the video player page (`/watch/<video_id>`) if it already has questions.
- "Watch" button per video: navigates to `/watch/<video_id>`
- "Add Questions" button per video: navigates to `/create/<video_id>`
- "Progress" link: navigates to `/progress`

**Usability justification**:
- The URL input is front and centre because the primary user action is starting a session. Students don't need to search through menus or navigate categories -- they paste a URL and go. This directness maps to SC13 (no instructions needed) and respects Priya's time efficiency ("I can't waste time on something that doesn't directly help me").
- The video history list addresses repeat usage. Most revision involves returning to content, not always finding new content. Quick access to previous videos with visible scores lets students see at a glance where they might need more practice (Mia's need for real-time feedback on whether revision is working, Aisha's need to know when she's "done enough" on a topic).
- The layout is deliberately minimal. No sidebar, no banner images, no feature descriptions. Jordan's feedback was clear: "they all feel like school." The less the interface resembles an educational platform, the lower the abandonment risk. The design achieves this through restraint -- what is NOT on the page matters as much as what is.

**SC coverage**: SC5 (student selects own videos), SC6 (works with YouTube), SC13 (navigable without instructions).

---

### PAGE 2: Question Creation Page (`/create/<video_id>`)

**Purpose**: Author questions for a specific video. The student watches the video, pauses at moments they want to test themselves on, and creates questions associated with those timestamps.

**Layout** (top to bottom):
```
+--------------------------------------------------+
|  [Tool Name]                    [Home] link       |
|--------------------------------------------------|
|  Creating questions for: "Video Title"             |
|                                                    |
|  +------------------------------------------+     |
|  |                                          |     |
|  |          [YouTube Video Player]          |     |
|  |            (embedded, playable)          |     |
|  |                                          |     |
|  +------------------------------------------+     |
|        Current position: 2:34                      |
|                                                    |
|--------------------------------------------------|
|  Add a Question                                    |
|                                                    |
|  Timestamp (seconds): [  154  ]                    |
|  (or click "Use Current Time" to auto-fill)        |
|  [Use Current Time] button                         |
|                                                    |
|  Question type:  (*) Short Answer  ( ) MCQ         |
|                                                    |
|  Question text:                                    |
|  +------------------------------------------+     |
|  | Why might increasing the minimum wage    |     |
|  | NOT lead to unemployment in all cases?    |     |
|  +------------------------------------------+     |
|                                                    |
|  Correct answer:                                   |
|  +------------------------------------------+     |
|  | Monopsony power means firms can absorb   |     |
|  | higher wages without reducing employment  |     |
|  +------------------------------------------+     |
|                                                    |
|  Feedback for wrong answer:                        |
|  +------------------------------------------+     |
|  | Think about market structures where the  |     |
|  | employer has significant power over wages |     |
|  +------------------------------------------+     |
|                                                    |
|  [If MCQ selected: Option fields appear here]      |
|  Option A: [____________]                          |
|  Option B: [____________]                          |
|  Option C: [____________]                          |
|  Option D: [____________]                          |
|  Correct option: dropdown [A/B/C/D]                |
|                                                    |
|  [Save Question] button                            |
|                                                    |
|--------------------------------------------------|
|  Questions added (3):                              |
|                                                    |
|  1. [0:45] "What does supply and demand..."        |
|  2. [2:00] "Why might increasing the..."           |
|  3. [3:30] "How does this apply to..."             |
|                                   [Delete] each    |
|                                                    |
|  +----------------------------------------------+ |
|  | [Start Session] button (prominent, below list)| |
|  +----------------------------------------------+ |
|                                                    |
+--------------------------------------------------+
```

**Key elements**:
- **Header**: Tool name, link back to Home. The video title is displayed below the header so the student knows which video they're working on.
- **Embedded YouTube player**: Full-width, playable. The student uses this to watch the video and find the moments where they want to add checkpoints. Below the player, a "Current position" display shows the current playback time in both minutes:seconds format and raw seconds (since the timestamp field takes seconds).
- **"Use Current Time" button**: Auto-fills the timestamp field with the current video position. This is a critical usability feature -- it means the student doesn't have to manually calculate seconds. They just pause the video where they want a question and click the button.
- **Question type selector**: Radio buttons for "Short Answer" and "Multiple Choice." When MCQ is selected, four option fields and a "correct option" dropdown appear below the question text field.
- **Question text field**: Multi-line text area for the question.
- **Correct answer field**: For short answer, a text field for the expected answer. For MCQ, this is replaced by the option selector.
- **Feedback field**: Text area for the explanation shown when the student gets the answer wrong. This is required (not optional) because SC4 demands constructive wrong-answer feedback. Making this field mandatory at question creation time ensures every question has feedback ready.
- **"Save Question" button**: Submits the form as a POST to `/create/<video_id>`, which saves the question to the database and redirects back to the same page (POST-redirect-GET pattern, as specified in 2.1) so the student can add more.
- **Questions list**: Shows all questions already added for this video, in timestamp order. Each shows the timestamp (in minutes:seconds format) and a truncated version of the question text. A "Delete" button next to each allows removing a question.
- **"Start Session" button**: Only active/visible when at least one question has been added. This navigates to `/watch/<video_id>` to begin the session. It's visually prominent (larger, coloured with the accent colour) to provide a clear exit from creation into watching.

**Interactive elements**:
- YouTube video player (play/pause/seek)
- "Use Current Time" button (fills timestamp field)
- Question type radio buttons (toggles between short answer and MCQ fields)
- Text input fields (timestamp, question, answer, feedback, MCQ options)
- "Save Question" button (form submission)
- "Delete" buttons per question
- "Start Session" button (navigation)

**Usability justification**:
- The "Use Current Time" button is the single most important usability feature on this page. Without it, a student would need to: pause the video, look at the player's time display, mentally convert minutes:seconds to total seconds, and type that number. The button collapses those steps into one click. This directly serves SC13 -- the creation process should be self-explanatory.
- The embedded video player is essential because students need to watch the content to write good questions. A creation page without the video would force students to open YouTube in a separate tab and constantly switch between them. Having both on the same page makes the workflow natural: watch, pause, create, repeat.
- The feedback field being required (not optional) is a deliberate design choice. SC4 says wrong-answer feedback must be constructive. If the field were optional, some questions would have no feedback, and the system would fail SC4 for those questions. Making it required during creation is simpler than trying to validate or generate feedback at display time.
- The questions list at the bottom gives the student a running view of what they've built. This visibility helps them identify gaps (e.g., "I haven't added any questions in the last 3 minutes of video") and avoids duplicate questions at similar timestamps.

**SC coverage**: SC10 (question creation mechanism), SC2 (by encouraging application-level question writing -- though this is a content concern, the UI facilitates it by providing enough space and the right field structure), SC4 (required feedback field).

**Design note on question quality**: The UI cannot enforce that questions are "application-level" (SC2) -- that depends on what the student writes. But the form structure implicitly guides toward better questions: the separate "feedback for wrong answer" field encourages the student to think about WHY an answer might be wrong, which pushes them toward questions that have reasoning behind them rather than simple definitional recall. This is a soft nudge, not a hard constraint.

---

### PAGE 3: Video Player Page (`/watch/<video_id>`)

**Purpose**: The core experience. Play a YouTube video with checkpoint pauses, display questions, collect answers, show feedback. This is the most complex page and the heart of the entire tool.

**Layout -- Normal playback state** (video playing, no question active):
```
+--------------------------------------------------+
|  [Tool Name]                         [Home] link  |
|--------------------------------------------------|
|  "Video Title"                  Question 0 of 7   |
|                                                    |
|  +------------------------------------------+     |
|  |                                          |     |
|  |                                          |     |
|  |          [YouTube Video Player]          |     |
|  |            (~60% of page width)          |     |
|  |                                          |     |
|  |                                          |     |
|  +------------------------------------------+     |
|                                                    |
|  Checkpoints:                                      |
|  o--------*----o---------o------o-----o----o--o    |
|  0:45   1:15  2:00     3:30   4:15  5:00  5:30    |
|  (completed checkpoints filled, upcoming hollow)   |
|                                                    |
+--------------------------------------------------+
```

**Layout -- Question active state** (video paused at checkpoint, modal overlay):
```
+--------------------------------------------------+
|  [Tool Name]                         [Home] link  |
|--------------------------------------------------|
|  "Video Title"                  Question 3 of 7   |
|                                                    |
|  +------------------------------------------+     |
|  |  +------------------------------------+  |     |
|  |  |                                    |  |     |
|  |  |  [QUESTION OVERLAY / MODAL]        |  |     |
|  |  |                                    |  |     |
|  |  |  Why might increasing the minimum  |  |     |
|  |  |  wage NOT always lead to higher    |  |     |
|  |  |  unemployment?                     |  |     |
|  |  |                                    |  |     |
|  |  |  [Answer input field           ]   |  |     |
|  |  |                                    |  |     |
|  |  |           [Submit Answer]          |  |     |
|  |  |                                    |  |     |
|  |  +------------------------------------+  |     |
|  |         (video dimmed behind modal)      |     |
|  +------------------------------------------+     |
|                                                    |
|  Checkpoints:                                      |
|  *--------*----*---------o------o-----o----o--o    |
|  0:45   1:15  2:00     3:30   4:15  5:00  5:30    |
|                 ^                                  |
|           (current checkpoint highlighted)         |
|                                                    |
+--------------------------------------------------+
```

**Layout -- Feedback state** (answer submitted, showing result):
```
+--------------------------------------------------+
|  [Tool Name]                         [Home] link  |
|--------------------------------------------------|
|  "Video Title"                  Question 3 of 7   |
|                                                    |
|  +------------------------------------------+     |
|  |  +------------------------------------+  |     |
|  |  |                                    |  |     |
|  |  |  [FEEDBACK OVERLAY]                |  |     |
|  |  |                                    |  |     |
|  |  |  [RED] Not quite.                  |  |     |
|  |  |                                    |  |     |
|  |  |  Your answer: "Firms will fire     |  |     |
|  |  |  workers"                          |  |     |
|  |  |                                    |  |     |
|  |  |  Think about market structures     |  |     |
|  |  |  where the employer has            |  |     |
|  |  |  significant power over wages --   |  |     |
|  |  |  in a monopsony, the firm can      |  |     |
|  |  |  absorb higher wages without       |  |     |
|  |  |  reducing jobs.                    |  |     |
|  |  |                                    |  |     |
|  |  |        [Continue Watching]         |  |     |
|  |  |                                    |  |     |
|  |  +------------------------------------+  |     |
|  |         (video still paused)             |     |
|  +------------------------------------------+     |
|                                                    |
+--------------------------------------------------+
```

**Key elements**:
- **Header**: Tool name, Home link, and the progress indicator ("Question 3 of 7") in the top-right. The progress indicator updates as the student completes checkpoints.
- **YouTube video player**: The dominant element on the page, approximately 60% of the available width (centered). The standard YouTube player controls (play/pause, scrub bar, volume, fullscreen) are all available via the IFrame API. The player's native controls remain functional -- the system doesn't try to hide or replace them.
- **Checkpoint timeline**: Below the video, a horizontal line with markers at each checkpoint position. Completed checkpoints are filled/solid. The current checkpoint (if active) is highlighted. Upcoming checkpoints are hollow/outlined. Each marker shows the timestamp in minutes:seconds format. This gives the student a visual map of the session structure. The timeline is informational -- clicking a checkpoint does not jump the video to that point (that would allow skipping).
- **Question overlay (modal)**: When a checkpoint is reached, this overlay appears centered over the video player area. The video behind it is dimmed (reduced opacity or blur). The overlay contains:
  - The question text (prominent, top of the modal)
  - An answer input area: a text field for short-answer questions, or radio buttons for MCQ questions
  - A "Submit Answer" button
  - The overlay has NO close button, NO way to dismiss it without answering. This is the core "forced engagement" mechanism. Tyler: "I will always take the easy route if you let me." The modal removes the easy route.
- **Feedback display**: After the student submits their answer, the overlay transitions to show:
  - A correct/incorrect indicator (green "Correct!" or red "Not quite.")
  - For correct answers: the correct answer text and brief affirmation
  - For incorrect answers: the student's answer shown alongside the correct answer and the constructive feedback text
  - A "Continue Watching" button. This is the ONLY way to dismiss the feedback and resume the video. It appears only AFTER feedback is shown -- not before.
- **No other interactive elements while the modal is active**. The student cannot interact with the video player, the checkpoint timeline, or navigation links while a question is displayed. The modal captures all interaction. This is essential for the "forced engagement" concept.

**MCQ variant of the question overlay**:
```
  +------------------------------------+
  |                                    |
  |  What is the primary effect of a   |
  |  monopsony on wage levels?         |
  |                                    |
  |  ( ) A: Wages are set by supply    |
  |       and demand                   |
  |  (*) B: Wages are pushed below     |
  |       the competitive level        |
  |  ( ) C: Wages increase due to      |
  |       reduced competition          |
  |  ( ) D: Wages are unaffected       |
  |                                    |
  |           [Submit Answer]          |
  |                                    |
  +------------------------------------+
```

**Interactive elements**:
- YouTube video player (standard controls)
- Question overlay: answer input (text field or radio buttons), Submit button
- Feedback overlay: "Continue Watching" button
- Home link (always accessible in header, but not during modal -- or accessible but with a confirmation prompt: "You have an unanswered question. Leave anyway?")

**Usability justification**:
- **Modal overlay vs separate page**: The 2.1 system overview established that the video player page cannot reload without destroying the YouTube player state. The modal overlay solves this -- questions appear and disappear without any page navigation, preserving the video position and the session state.
- **No dismiss/close on the modal**: This is the most important design decision on the entire page and arguably in the entire project. If the student could close the question without answering, the tool becomes just another passive video player. Tyler was explicit: "I will always take the easy route if you let me." The modal without a close button removes the easy route. This is the software equivalent of the "forced engagement" concept that 7/9 stakeholders described independently.
- **"Continue Watching" button only after feedback**: The student cannot resume the video until they have (1) answered the question and (2) seen the feedback. This ensures they actually read the explanation, especially for wrong answers. If the video resumed automatically after answering, students would click submit and not read the feedback. The explicit "Continue" click is a micro-commitment to having processed the feedback.
- **Dimmed video behind modal**: Keeping the video visible (but dimmed) behind the question maintains visual context. The student can see a frozen frame of what they were just watching, which anchors the question to the content. A completely opaque overlay would disconnect the question from the video mentally.
- **Checkpoint timeline**: This addresses two stakeholder needs simultaneously. For Mia, it shows progress -- she can see checkpoints being completed and know she's making headway. For Priya, it shows scope -- she can estimate how much of the session remains and plan her time accordingly. For Aisha, it provides the "done enough" signal she was looking for -- when all checkpoints are filled, the session is complete.
- **Progress text ("Question 3 of 7")**: Redundant with the timeline but in a different modality (text vs visual). SC9 requires a completion indicator. The combination of the timeline filling up and the counter incrementing provides unambiguous completion feedback.

**SC coverage**: SC1 (pause at checkpoints, require answer before continuing), SC2 (questions displayed -- though quality depends on authoring), SC3 (immediate feedback), SC4 (constructive wrong-answer feedback), SC6 (YouTube video), SC9 (completion indicator via progress counter and timeline), SC11 (3-second load -- pre-loaded checkpoints ensure instant display), SC13 (self-explanatory interaction: question appears, answer, submit, read feedback, continue).

**Critical note on SC11 compliance**: The 3-second requirement is met by the pre-loading architecture decision from 2.1. All checkpoint data is loaded into browser memory when the page first loads. When a checkpoint is reached, the question is already in memory -- no server request needed. The modal appears essentially instantly. This is an architectural decision, not a UI decision, but the UI must be designed to work WITH that architecture (i.e., the modal reads from local JavaScript data, not from a server call).

---

### PAGE 4: Session Summary Page (`/summary/<session_id>`)

**Purpose**: Review session results. Show what the student got right and wrong, with constructive feedback for missed questions.

**Layout**:
```
+--------------------------------------------------+
|  [Tool Name]                         [Home] link  |
|--------------------------------------------------|
|                                                    |
|  Session Complete                                  |
|                                                    |
|  +------------------------------------------+     |
|  |           5 / 7 correct                  |     |
|  |              71%                          |     |
|  +------------------------------------------+     |
|                                                    |
|  Your Answers:                                     |
|                                                    |
|  +------------------------------------------+     |
|  | [GREEN] Q1 (0:45)                        |     |
|  | "What does supply and demand..."          |     |
|  | Your answer: "The price adjusts to..."    |     |
|  | Correct                                   |     |
|  +------------------------------------------+     |
|  | [GREEN] Q2 (1:15)                        |     |
|  | "How does elasticity affect..."            |     |
|  | Your answer: "Inelastic goods see..."     |     |
|  | Correct                                   |     |
|  +------------------------------------------+     |
|  | [RED] Q3 (2:00)                          |     |
|  | "Why might increasing the minimum..."     |     |
|  | Your answer: "Firms will fire workers"    |     |
|  | Correct answer: "In a monopsony..."       |     |
|  | Feedback: "Think about market structures  |     |
|  | where the employer has significant        |     |
|  | power over wages..."                      |     |
|  +------------------------------------------+     |
|  | [GREEN] Q4 (3:30)  ...                   |     |
|  +------------------------------------------+     |
|  | ...                                       |     |
|                                                    |
|  +-------------+ +-------------+ +-------------+  |
|  | Watch Again | | View Progress| | Return Home |  |
|  +-------------+ +-------------+ +-------------+  |
|                                                    |
+--------------------------------------------------+
```

**Key elements**:
- **Score display**: Prominently at the top. Shows raw score ("5/7 correct") and percentage ("71%"). This is the first thing the student sees when the page loads. The display is large and clear -- no ambiguity about how they did.
- **Per-question breakdown**: A list of all questions from the session, in chronological order (matching the order they appeared during the video). Each entry shows:
  - A colour indicator: green bar/dot for correct, red bar/dot for incorrect
  - The checkpoint timestamp in minutes:seconds format
  - The question text (full text, not truncated)
  - The student's answer
  - For correct answers: just a "Correct" confirmation
  - For incorrect answers: the student's answer, the correct answer, AND the constructive feedback text. This is where SC4 is most visible -- the wrong-answer entries show the full explanation.
- **Navigation buttons at the bottom**: Three clear options:
  - "Watch Again" -- navigates to `/watch/<video_id>` to retry the same video. This is the most important button for students who scored poorly. Placing it first (leftmost) encourages retry.
  - "View Progress" -- navigates to `/progress` to see historical performance. Important for Mia and Aisha who want to track improvement.
  - "Return Home" -- navigates to `/` to select a different video or start a new session.

**Interactive elements**:
- "Watch Again" button (navigation to `/watch/<video_id>`)
- "View Progress" button (navigation to `/progress`)
- "Return Home" button (navigation to `/`)
- Potentially: collapsible per-question entries for long sessions (but probably unnecessary for 3-10 questions)

**Usability justification**:
- **Score first, details second**: Students will always want to know their score first. Burying it below the question breakdown would frustrate users. But showing the score WITHOUT the breakdown would miss the learning opportunity. Score at top, details below, gives both: the immediate satisfaction of knowing the result, plus the detailed review that makes the session genuinely useful for learning.
- **Full feedback for wrong answers**: This is the Patterson-Jordan balance point. The red indicator is honest -- you got it wrong. That's Patterson's "productive discomfort." But immediately below the red indicator is the constructive feedback explaining what the right answer is and why. That's the Jordan-safe version -- the system doesn't just shame you, it helps you understand. The combination is: "You were wrong. Here's why the right answer is right." Not: "You were wrong. Try harder."
- **"Watch Again" as the primary action**: If a student scores 3/7, the most useful next step is to retry. Making "Watch Again" the most prominent button gently nudges toward this. But all three options are equally accessible -- the tool doesn't force a retry (Jordan would abandon a tool that forced him to redo things).
- **Chronological question order**: The questions are shown in the order they appeared in the video, not sorted by correct/incorrect. This preserves the narrative of the video -- the student can mentally replay the session and understand where their understanding broke down in the flow of the content.

**SC coverage**: SC7 (session performance summary), SC3 and SC4 (feedback displayed per question), SC9 (session is clearly complete -- "Session Complete" heading).

---

### PAGE 5: Progress Dashboard (`/progress`)

**Purpose**: Show historical performance across all sessions. Help students identify which videos/topics need more work and which are solid.

**Layout**:
```
+--------------------------------------------------+
|  [Tool Name]                         [Home] link  |
|--------------------------------------------------|
|                                                    |
|  Your Progress                                     |
|                                                    |
|  +------------------------------------------+     |
|  | "Supply and Demand Explained"             |     |
|  | Sessions: 3    Best: 6/7 (86%)            |     |
|  | Latest:  5/7 (71%)                        |     |
|  | [GREEN indicator bar]                     |     |
|  |                    [Watch Again]           |     |
|  +------------------------------------------+     |
|  | "Marxist Theory for A-Level"              |     |
|  | Sessions: 2    Best: 3/7 (43%)            |     |
|  | Latest:  3/7 (43%)                        |     |
|  | [RED indicator bar]                       |     |
|  |                    [Watch Again]           |     |
|  +------------------------------------------+     |
|  | "Monopsony Power in Labour Markets"       |     |
|  | Sessions: 1    Best: 4/5 (80%)            |     |
|  | Latest:  4/5 (80%)                        |     |
|  | [AMBER indicator bar]                     |     |
|  |                    [Watch Again]           |     |
|  +------------------------------------------+     |
|                                                    |
+--------------------------------------------------+
```

**Key elements**:
- **Video list**: All videos the student has attempted, each showing:
  - Video title
  - Number of sessions completed
  - Best score and latest score (both raw and percentage)
  - A colour-coded indicator: green for high performance (e.g., 70%+), amber for moderate (e.g., 50-69%), red for low (e.g., below 50%). The thresholds are informational, not prescriptive -- they give a quick visual read.
  - A "Watch Again" button to retry that video
- **Sort order**: Videos sorted by latest score ascending (weakest first) by default, so the videos needing the most attention are at the top. This subtly guides students toward areas of weakness.
- **Empty state**: If no sessions have been completed, show: "No sessions yet. Go to the home page to start your first revision session." with a link to Home.

**Interactive elements**:
- "Watch Again" button per video (navigation to `/watch/<video_id>`)
- Home link in header

**Usability justification**:
- **Best AND latest scores shown**: Best score shows peak performance (encouraging). Latest score shows current state (diagnostic). Showing both prevents the misleading impression that a single high score means mastery, and also prevents discouragement from a single bad session.
- **Colour-coded indicators**: This is the "visible progress" that three stakeholder groups independently requested. Mia needs to see she's improving -- a green indicator that used to be red is powerful visual feedback. Aisha needs to know when she's "done enough" -- a green indicator signals sufficiency. Tyler needs external evidence that revision is working -- the dashboard provides it.
- **Weakest-first sort order**: This is a soft nudge, not a mandate. A student scanning the page will naturally see their weakest videos first. This addresses the revision efficiency concern without being prescriptive.
- **Simplicity of the page**: The Progress Dashboard is intentionally simple -- a list of videos with scores. No graphs, no trend lines, no analytics. These would add complexity without proportional value for A-level scope. The information shown (best/latest score, attempt count, colour indicator) is sufficient to answer the student's core question: "Where do I need more work?"

**SC coverage**: SC8 (cross-session progress tracking), SC9 (completion visible per video).

---

## Navigation Flow

```
                    +------------+
                    |   HOME     |
                    |    (/)     |
                    +-----+------+
                          |
           +--------------+--------------+
           |              |              |
           v              v              v
    +-------------+ +------------+ +----------+
    | Question    | |   Video    | | Progress |
    | Creation    | |   Player   | | Dashboard|
    | (/create/)  | | (/watch/)  | |(/progress|
    +------+------+ +-----+------+ +----+-----+
           |              |              |
           |              v              |
           |       +-------------+       |
           +------>|  (directly  |       |
                   |  to player  |       |
                   |  via Start  |       |
                   |  Session)   |       |
                   +------+------+       |
                          |              |
                          v              |
                   +-------------+       |
                   |   Session   |       |
                   |   Summary   |       |
                   |(/summary/)  |       |
                   +------+------+       |
                          |              |
           +--------------+---------+    |
           |              |         |    |
           v              v         v    |
      Watch Again    Return Home   View  |
      (back to        (back to   Progress|
       /watch/)         /)      (to /progress)
```

**Primary path** (new video):
Home --> paste URL --> [Go] --> Question Creation --> add questions --> [Start Session] --> Video Player --> complete all checkpoints --> Session Summary --> Home / Watch Again / Progress

**Primary path** (returning video):
Home --> click [Watch] on existing video --> Video Player --> complete all checkpoints --> Session Summary --> Home / Watch Again / Progress

**Secondary path** (progress review):
Home --> [Progress] --> Progress Dashboard --> click [Watch Again] on weak video --> Video Player --> Session Summary

**Key navigation principles**:
1. Every page has a route back to Home (via header link). The student is never trapped.
2. The Question Creation page leads to the Video Player page (via "Start Session"). It does NOT lead back to Home as the primary action -- the design encourages completing the flow (create questions, then test yourself).
3. The Session Summary page offers three clear options. No single option is forced -- the student chooses their next step.
4. The Progress Dashboard links back into the Video Player for retry. This closes the improvement loop (see weakness --> retry --> improve).
5. There is no link from the Video Player page to the Question Creation page mid-session. If a student wants to edit questions, they must go Home and then to Question Creation. This prevents mid-session question editing, which would undermine the integrity of the session.

---

## Design Choices -- Justification Summary

### Why modal overlay for questions (not separate page, not inline)?

Three reasons, in order of importance:

1. **Technical constraint**: The YouTube IFrame Player API creates a JavaScript object that only exists while the page is loaded. Navigating to a separate page destroys this object, losing the video position and session state. This was discovered during the system overview design (2.1) and is the primary reason AJAX is used for the /watch page. The modal overlay keeps everything on one page.

2. **Forced engagement**: An inline section below the video can be scrolled past. A modal overlay cannot be dismissed without answering. This is the UI manifestation of the core concept -- "something that forces you to stop and actively engage." Tyler: "I will always take the easy route if you let me." The modal removes the easy route.

3. **Context preservation**: The dimmed video behind the modal keeps the student visually connected to what they were just watching. The question feels like a natural pause in the video, not a jarring interruption that takes them to a completely different context.

### Why minimal colour palette (educational but not "school-like")?

Jordan's feedback was the clearest data point: "Nobody uses them because they all feel like school." The visual signals of "school software" are specific and avoidable: bright primary colours, excessive branding, gamification elements (badges, stars, leaderboards), busy layouts with sidebars and navigation menus. The design avoids all of these through deliberate restraint:
- One accent colour (non-institutional -- not the blues, reds, and greens of typical educational software)
- Green and red reserved exclusively for correct/incorrect feedback (these are universally understood and don't carry an "educational software" connotation when used for pass/fail feedback)
- Generous whitespace, minimal decoration
- No gamification elements -- progress is shown as honest scores, not stars or badges

### Why progress indicators on the video player page?

Two indicators are present: the "Question X of Y" text in the header and the checkpoint timeline below the video. They serve different purposes:
- The counter serves Mia's need: "am I making progress?" Each increment is tangible evidence of engagement.
- The timeline serves Priya's need: "how much is left?" She can plan her time and know when the session will end.
- Together they serve SC9: the student knows unambiguously when the session is complete (counter reaches Y of Y, all timeline markers are filled).

### Why show checkpoint timeline?

Beyond progress indication, the timeline gives the student a structural overview of the session. Knowing that there are 7 checkpoints spread across a 10-minute video sets expectations. It also creates a form of gentle anticipation -- the student can see a checkpoint approaching, which may actually increase attention ("one's coming up soon, I should pay attention"). This is speculative, but the primary justification is practical: progress visibility and session structure.

### How does the interface work on different screen sizes?

The stacked layout (header, then video, then content below) naturally adapts to different screen widths. On a school Chromebook (typically 11-13 inch screen), the video player scales down proportionally and the modal overlay scales with it. The checkpoint timeline becomes more compact but remains readable. The question creation page uses a stacked layout specifically because side-by-side would break on smaller screens. Full responsive design with breakpoints and media queries is beyond the scope of this project, but the layout choices (stacked, single-column, centered) are inherently more adaptable than multi-column layouts would be.

---

## Flags and Concerns

### [FLAG: SC2 cannot be enforced by UI]
Success criterion 2 states questions must "require the student to apply or explain what they have learned." The UI provides the structure for questions but cannot validate their quality. A student could type "What is the definition of supply?" and the system would accept it. The 1.6 success criteria acknowledged this limitation ("harder to measure precisely"). The UI section should note this honestly: the interface facilitates good question creation through its form structure and the elaboration benefit of authoring questions, but quality depends on the student's effort. This is NOT a design flaw -- it's a deliberate scope boundary.

### [FLAG: Home page "Go" button logic needs clarity]
When a student enters a URL, the Home page needs to handle multiple cases:
1. New video (not in database) --> create record, redirect to `/create/<video_id>` (no questions exist yet)
2. Existing video with questions --> redirect to `/watch/<video_id>` (ready to start)
3. Existing video without questions --> redirect to `/create/<video_id>`
4. Invalid URL --> show error message on Home page

This routing logic is an algorithmic concern (belongs in 2.3 or 2.1 addendum), but the UI must show error states. The wireframe description should note that an error message appears below the URL input if the URL is invalid.

### [FLAG: Question creation "Use Current Time" is a micro-innovation worth highlighting]
This small feature is the kind of detail that demonstrates genuine design thinking. It's not just "I added a form" -- it shows the student thought about the workflow (watching video, finding the right moment, recording the timestamp) and designed a shortcut that reduces friction. The student-writer should present this as a moment of insight ("I realised students would have to pause, look at the time, convert to seconds, and type it -- so I added a button that does it automatically").

### [FLAG: Consistency check needed with 2.2 (when it exists)]
The Progress Dashboard shows "Sessions: 3, Best: 6/7 (86%), Latest: 5/7 (71%)." This implies database queries that JOIN sessions with answers and aggregate. When 2.2 is written, verify that the database schema supports these queries naturally. The 2.1 DFD shows D3 (Sessions) and D4 (Answers) as separate stores, which should work.

### [FLAG: Word budget]
The master plan specifies 500-700 words for 2.4. With 5 pages, a navigation flow, usability justification, and design choices, this is tight. The downstream agents will need to be selective. Recommended approach:
- Video Player page gets the most detail (~150 words) because it's the core experience
- Home and Summary pages get moderate detail (~80-100 words each)
- Question Creation and Progress Dashboard get lighter treatment (~60-80 words each)
- Navigation flow diagram + brief paragraph (~50 words)
- Design choices/usability justification (~100-150 words, woven into page descriptions rather than separate section)

Total: ~550-650 words + ASCII wireframe sketches (which don't count toward word budget as they're diagrams).

HOWEVER: The user's prompt requests substantial detail for each page. The student-writer may need to exceed the 500-700 word budget slightly, or the wireframe annotations can carry detail that the prose doesn't. The wireframes themselves (which Alejandro will draw separately) can be heavily annotated -- annotations on diagrams are standard practice and don't inflate the word count the way prose does.

### [FLAG: Alejandro draws the wireframes separately]
The pipeline master plan explicitly states: "Student-writer produces annotated descriptions, not actual drawings." The student-writer output will describe what each wireframe should show. Alejandro needs to create the actual visual wireframes (hand-drawn or using a simple tool like draw.io/Balsamiq). The deep-thinker analysis and ASCII sketches above provide the structural blueprint for those drawings. The student-writer should write as though describing wireframes that exist ("Figure 2.4a shows the Home page layout...") so Alejandro can create matching visuals.

---

## Recommendation

Produce the 2.4 section with the following structure:

1. **Brief introduction** (~2-3 sentences): Connect UI design to the success criteria and stakeholder research. Set up that every page design is driven by what came out of the Analysis, not arbitrary aesthetic choices.

2. **Five page descriptions** with ASCII wireframe sketches (Alejandro replaces these with hand-drawn/tool-drawn versions later):
   - Home Page
   - Question Creation Page
   - Video Player Page (most detailed -- this is the core experience)
   - Session Summary Page
   - Progress Dashboard

   For each: describe layout, key elements, interactive behaviour. Weave in stakeholder justification WITHIN the description (not as a separate section at the end). This is more natural and demonstrates that the design choices were informed by research at the point of decision, not retrospectively justified.

3. **Navigation flow diagram** (ASCII): Show primary and secondary paths between pages.

4. **Key design decisions** (brief): Modal overlay justification, colour/tone approach, progress indicators, responsive design note. These can be short paragraphs or bullet points -- the detailed justification is already woven into the page descriptions.

The Video Player page description should be the centrepiece. It contains the question overlay mechanism, which is the entire reason this tool exists. Give it the most space and the most detailed justification.

**Voice guidance for student-writer**: This section should feel like a student sketching out their interface and explaining their reasoning. Phrases like "I wanted the question to feel like a natural pause, not an interruption" or "I put the score at the top because that's what I'd look for first" are appropriate. Phrases like "the modal paradigm ensures uninterrupted user engagement with the pedagogical content" are not.

### Status: [STATUS: ready]

The analysis is complete and covers all aspects requested in the prompt. All five pages are specified with sufficient detail for the student-writer to produce the 2.4 section. The wireframe ASCII sketches provide structural blueprints that Alejandro can use to create actual wireframe drawings. Stakeholder quotes and success criteria are mapped to specific design choices throughout. No additional research or information is needed to proceed.

One caveat: when 2.2 (Database Design) is completed, a brief consistency check should verify that the Progress Dashboard's data requirements (best score, latest score, session count per video) are supported by the database schema. This is a post-hoc verification, not a blocker.
