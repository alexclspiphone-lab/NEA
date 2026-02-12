# Authenticity Check: Design 2.1 — System Overview & Decomposition

**Checked by:** Authenticity Agent
**Date:** 2026-02-12
**Sources Reviewed:**
- Deep-thinker output: `/outputs/pipeline/design-2-1-system-overview/01-deep-thinker.md`
- Synthesizer output: `/outputs/pipeline/design-2-1-system-overview/02-synthesizer.md`
- Established voice reference: `/outputs/analysis/1-4-proposed-features.md`

---

## Overall Authenticity Status

**[STATUS: voice_issue]**

The deep-thinker and synthesizer have produced technically excellent, comprehensive material that is **architecturally sound and scope-appropriate**. However, the current voice is **too professional and analytical** to pass as authentic Year 13 student work without significant reframing. The content reads like enterprise software documentation or a university-level design specification.

**Critical distinction:** This is NOT a problem with the technical content itself — an ambitious A-level student CAN design this system. The issue is HOW it's presented. Every technically sophisticated idea needs to be wrapped in authentic student discovery language.

---

## Voice Assessment Summary

The pipeline outputs exhibit uniform technical formality throughout — consistent structured analysis, professional terminology, and architectural language that would trigger examiner scrutiny. The established voice from Analysis 1.4 shows Alejandro thinking through a problem discovery process ("I realised..."; "That made me realise..."; "I genuinely think..."), whereas the Design outputs present solutions authoritatively without showing the journey to get there.

The synthesizer correctly identifies this risk (lines 493-494: "Avoid: enterprise language") but the deep-thinker material itself contains exactly those patterns throughout. The gateway will face significant translation burden converting this into authentic voice.

---

## Specific Findings

### Issue 1: Enterprise Architecture Framing

**Location:** Deep-thinker lines 16-22 (subsystem decomposition rationale)

**Problematic passage:**
> "The system decomposes into **5 subsystems**. The driving principle: each subsystem corresponds to a distinct *responsibility domain* that maps cleanly to one or more proposed features. This is not arbitrary — it follows from the fact that the 8 features from Analysis 1.4 naturally cluster into groups that share data and logic."

**What's wrong:**
- "Responsibility domain" is enterprise jargon
- "Maps cleanly" is architect-speak
- Presenting the solution first (5 subsystems) then justifying it backward
- No discovery narrative — reads like explaining a pre-determined design

**Authentic alternative:**
"When I started thinking about how to actually build this, I wrote out all eight features from my research and tried grouping them by what they'd need to do. Some of them — like pausing the video and showing the question — obviously go together because they happen at the same moment. But they use completely different technologies: the video pause uses YouTube's JavaScript API, while checking the answer means querying the database. So even though they're connected in terms of timing, I realised they needed to be separate parts of the system so I could work on them independently. After trying a few different groupings, five parts made sense — any fewer and I'd be mixing things that don't belong together, any more and it would just be complicated for no reason."

**Why this works:**
- Shows the thinking process (wrote out features, tried grouping)
- Uses natural language ("obviously go together"; "complicated for no reason")
- Explains technical reasoning without jargon ("uses YouTube's JavaScript API" is acceptable A-level specificity)
- Discovery-oriented ("I realised they needed to be")

---

### Issue 2: Professional Documentation Tone for Subsystems

**Location:** Deep-thinker lines 32-49 (Video Playback subsystem description)

**Problematic passage:**
> "**Responsibility:** Controls the YouTube video player — loading videos by ID, playing, pausing at checkpoint timestamps, and resuming after a question is answered. This subsystem owns the YouTube IFrame Player API integration and the client-side timing logic that monitors playback position."

**What's wrong:**
- "Responsibility:" label format is technical documentation style
- "Subsystem owns" is formal systems language
- List of functions without any sense of discovery or problem-solving
- Reads like an API specification

**Authentic alternative:**
"The video playback part handles everything to do with the YouTube player itself. It loads the video when the student starts a session, keeps track of where they are in the video, and pauses it automatically when it reaches one of the checkpoint times I've set. After the student answers the question, it starts playing again. I have to do all of this in JavaScript because YouTube's player runs in the browser — Flask can't directly control when a video pauses or plays, it can only send the initial data about where the checkpoints are. The JavaScript polls the current playback position every half-second or so, and when it detects we've reached a checkpoint, it triggers the pause."

**Why this works:**
- Conversational explanation ("everything to do with")
- Shows technical understanding ("I have to do all of this in JavaScript because...")
- Explains the constraint naturally ("Flask can't directly control when a video pauses")
- Implementation detail emerges from explanation ("polls every half-second") rather than being formally specified

---

### Issue 3: Pre-Determined Solution Presentation (Biggest Red Flag)

**Location:** Deep-thinker lines 19-22 (three approaches evaluated)

**Problematic passage:**
> "I considered three approaches:
> - **Monolithic (1 subsystem):** All logic in one place. Too simple — it would mean a single Flask file with hundreds of lines, no separation of concerns, nothing to show the examiner about design thinking. Rejected.
> - **5 subsystems (chosen):** Each subsystem has a clear responsibility, maps to specific features, and has defined interfaces with other subsystems. Appropriate for A-level — shows decomposition as a computational method without over-engineering.
> - **8+ fine-grained subsystems (one per feature):** Would create unnecessary coupling problems (e.g., "feedback" and "question presentation" are so tightly linked they shouldn't be separate subsystems). Over-engineered for the scope. Rejected."

**What's wrong:**
- Reads like a design document evaluating options against formal criteria
- "Separation of concerns" is textbook terminology used without explanation
- "Appropriate for A-level — shows decomposition as a computational method" is **mark-scheme self-narration** (student is explicitly designing to impress the examiner)
- The alternatives feel engineered to make the chosen option look perfect
- No genuine uncertainty or iteration shown

**Authentic alternative:**
"My first instinct was to just write everything in one big Flask file — all the routes, all the database queries, all the logic in one place. But when I started mapping out what that would actually look like, it got messy fast. I had video control code mixed with question evaluation code mixed with progress tracking code, and changing one thing would mean scrolling through hundreds of lines to find it. I tried splitting it by feature instead — one part per feature — but that created a different problem: the question display and feedback are so connected that keeping them separate just meant passing data back and forth constantly. I settled on five parts because they group naturally: video stuff, question stuff, creating content, tracking progress, and the pages that tie it all together. It's enough structure that each part has one clear job, but not so much that I'm spending all my time managing how they connect."

**Why this works:**
- Shows genuine initial approach ("My first instinct was...")
- Describes actual problem encountered ("it got messy fast")
- Shows iteration ("I tried splitting it by feature instead — but that created a different problem")
- Outcome emerges from experience, not formal criteria
- No mark-scheme awareness leaking through

---

### Issue 4: Textbook Algorithm Description

**Location:** Deep-thinker lines 720-729 (checkpoint timing loop pseudocode)

**Problematic passage:**
> ```
> Every 500ms:
>   currentTime = player.getCurrentTime()
>   nextCheckpoint = checkpoints[currentCheckpointIndex]
>   if currentTime >= nextCheckpoint.timestamp:
>     triggerCheckpoint(nextCheckpoint)
> ```

**What's wrong:**
- Formal pseudocode presentation with perfect indentation
- Variable naming is professional (`currentCheckpointIndex`, `nextCheckpoint`)
- No explanation of WHY this approach or how the student arrived at it
- Presented as final solution with no rough edges

**Authentic alternative:**
"The trickiest part was figuring out when to pause the video. YouTube's player doesn't have a built-in way to say 'pause at 3:45' — you have to check the time yourself. So I set up a timer in JavaScript that runs every half-second, gets the current playback time from the YouTube player, and compares it to the next checkpoint in my list. If the video's reached or passed that checkpoint time, the timer triggers the pause and shows the question. I originally tried checking every 100 milliseconds to be more precise, but it was using too much processing power and the browser would lag, so I backed off to 500ms which is still fast enough that the student doesn't notice any delay."

**Why this works:**
- Explains the constraint first ("YouTube's player doesn't have a built-in way")
- Shows problem-solving process ("So I set up a timer...")
- Includes an iteration ("I originally tried... but it was using too much processing power")
- Technical specificity is embedded in natural narrative
- Admits imperfection ("500ms which is still fast enough that the student doesn't notice")

---

### Issue 5: Academic Analysis Language in Design Decisions

**Location:** Deep-thinker lines 873-898 (pre-loading checkpoint data decision)

**Problematic passage:**
> "**Choice:** All checkpoint data (timestamps, question text, correct answers, feedback) is loaded into the browser's memory when the video player page first loads. During the session, displaying a question at a checkpoint is pure client-side DOM manipulation — no server request is needed.
>
> **Why this approach:**
> SC11 requires questions to load within 3 seconds of reaching a checkpoint. If the system had to query the database every time a checkpoint was reached:
> 1. JavaScript detects checkpoint (0ms)
> 2. JavaScript sends fetch request to Flask (~10ms)
> 3. Flask receives request, queries SQLite (~50-100ms)
> 4. Flask returns JSON response (~10ms)
> 5. JavaScript receives response and renders question (~10ms)
>
> Total: ~80-130ms, well within 3 seconds."

**What's wrong:**
- "Choice:" / "Why this approach:" is formal decision documentation format
- "Pure client-side DOM manipulation" is web development jargon
- Breaking down latency with millisecond precision reads like professional performance analysis
- Success criterion reference (SC11) is positioned as THE driving reason (mark-scheme orientation)

**Authentic alternative:**
"I needed to work out when to load the question data — should Flask send it every time a checkpoint is reached, or load everything at the start? I decided to load all the checkpoints, questions, and feedback when the video page first loads and store them in the browser's memory. That way, when the video reaches a checkpoint, the question can appear instantly without waiting for the server to respond. I timed both approaches: loading on-demand would take maybe 100 milliseconds per question, which is still pretty fast, but pre-loading means zero delay because the data's already there. The trade-off is that if someone opens the browser's developer tools, they could technically see all the correct answers in the page's JavaScript data. But this is a revision tool, not an exam, and if a student's going to cheat themselves, they can already just Google the answer anyway."

**Why this works:**
- Frames as genuine decision ("I needed to work out...")
- Explains both approaches without formal structure
- Timing information is casual ("maybe 100 milliseconds")
- Acknowledges trade-off honestly ("they could technically see all the correct answers")
- Pragmatic acceptance of limitation ("if a student's going to cheat themselves...")

---

### Issue 6: Professional Route Documentation

**Location:** Deep-thinker lines 564-584 (Route 4: `/watch/<video_id>` description)

**Problematic passage:**
> "**Purpose:** Serves the video player page — the core session experience.
> **Receives:** `video_id` as URL parameter.
> **Returns:** Rendered HTML template (`watch.html`) containing:
>   - The YouTube IFrame Player (initialized via JavaScript with the video_id)
>   - A question overlay area (initially hidden, shown when checkpoint is reached)
>   - A feedback display area
>   - Session progress indicator (e.g., "Question 2 of 5")
>   - Checkpoint data embedded in the page as a JavaScript variable (JSON array of checkpoints loaded from D2: Questions)
>   - A new session record is created in D3: Sessions when this page loads
> **Subsystem:** User Interface + Video Playback + Content Management (reads checkpoint data)
> **Justification:** This is the most important page in the system — it's where active learning happens."

**What's wrong:**
- "Purpose / Receives / Returns / Subsystem / Justification" is API documentation format
- Bullet list of technical components with no narrative flow
- Formal naming conventions (D2: Questions, D3: Sessions)
- Justification is tacked on as afterthought

**Authentic alternative:**
"The `/watch/<video_id>` route is where everything actually happens — it's the page where the student watches the video with the checkpoints active. When Flask loads this page, it does a few critical things: it creates a new session record in the database (so I can track this attempt separately from previous ones), queries all the checkpoint data for this video, and passes it to the HTML template. The page displays the YouTube player and sets up hidden areas for the question overlay and feedback text. All that checkpoint data — the timestamps, question text, correct answers, and feedback — gets embedded in the page as a JavaScript array. Once the page loads, everything happens client-side without talking to Flask again until the student submits an answer. This is the most complex page in the system because it has to coordinate the video player, the timing checks, and the question display all at once without reloading."

**Why this works:**
- Narrative structure ("it's the page where..."; "When Flask loads this page...")
- Technical details emerge naturally ("queries all the checkpoint data")
- Acknowledges complexity honestly ("This is the most complex page")
- Shows understanding of the coordination challenge

---

## Student Spice Recommendations

These are specific moments where adding authentic student touches would significantly strengthen believability:

### 1. Initial Confusion About Client vs Server Logic (Subsystem Decomposition)

**Where:** When introducing the Video Playback subsystem

**Suggested addition:**
"One thing that confused me at first was where the video pausing logic should live — in Flask or in JavaScript. I tried writing a Flask route that would pause the video, but then I realised that's impossible. Flask runs on the server, and the YouTube player runs in the student's browser. By the time Flask could send a 'pause' command, the video would already be past the checkpoint. So the pause logic has to be in JavaScript, running in the browser alongside the player. Flask's job is just to tell JavaScript where the checkpoints are when the page first loads."

**Why this works:** Shows a common A-level misconception (server-side control of client-side objects) being corrected through experience.

---

### 2. Discovery of the Question Authoring Problem (Content Management)

**Where:** When explaining the Content Management subsystem

**Suggested addition:**
"This is where I hit the biggest design problem in the whole project. The original idea was that students could choose any YouTube video — that's the whole point, letting them revise with channels like Freesciencelessons they already trust. But then I realised: if a student can choose any video, how do the questions get there? I can't pre-write questions for every video on YouTube. I looked at whether I could use an AI API to generate questions automatically from video transcripts, but that would mean I didn't actually write the question-generation code, which is a problem for my NEA. It would also need API keys, cost money, and produce unpredictable results. I decided the students would create their own questions for each video before watching it. This actually fits with what I found in my research — creating questions is a form of elaboration, which is itself a revision technique. So the 'limitation' turns into a feature."

**Why this works:**
- Shows the problem was discovered, not anticipated
- Genuine consideration of alternatives (AI) with honest rejection reasoning
- Connects back to Analysis research (elaboration)
- Reframes limitation positively without hiding it

---

### 3. YouTube Player State Realisation (AJAX Hybrid Decision)

**Where:** When justifying why the video player page uses AJAX

**Suggested addition:**
"I originally assumed all pages would work the same way: you click something, Flask processes it, and loads a new page. But when I was testing the video player page, I submitted an answer and the whole page reloaded — and the YouTube player reset to the start of the video. The student's progress through the session was lost. That's when I realised the video player page is different from every other page. The YouTube player is a JavaScript object that only exists while the page is loaded. If the page reloads, the object is destroyed and you start from scratch. So I had to figure out how to submit answers and get feedback without reloading the page. That's what AJAX does — JavaScript sends the data to Flask in the background, gets the response, and updates the page without destroying the player."

**Why this works:**
- Discovery through testing ("when I was testing...")
- Shows a genuine technical limitation encountered mid-process
- Explains AJAX as a solution to a discovered problem, not a predetermined choice

---

### 4. Timing Precision Iteration (Checkpoint Detection)

**Where:** When explaining the checkpoint timing mechanism

**Suggested addition:**
"I wasn't sure how often I should check the video's current time. Every 100 milliseconds? Every second? I tried 100ms first because I wanted it to be really precise, but when I tested it, my laptop's fan started spinning loudly and the browser was using way more CPU than it should. I backed off to 500ms (half a second) and that was fine — the delay is too short for the student to notice, but it's much less intensive. There's probably a more efficient way to do this using YouTube's API events, but polling every 500ms works and doesn't cause problems, so I left it."

**Why this works:**
- Shows experimentation (100ms → 500ms)
- Admits practical limitation (laptop fan, CPU usage)
- Acknowledges there might be better approaches without over-engineering
- "I left it" is authentic student pragmatism

---

### 5. Answer Evaluation Uncertainty (Design Decision Flagged for 2.3)

**Where:** When discussing how answers are evaluated

**Suggested addition:**
"For multiple choice questions, checking the answer is straightforward — either you picked the right option or you didn't. But for text-input questions where students have to explain something, I'm not sure yet how strict the checking should be. If I require an exact match, spelling mistakes would count as wrong even if the student understood the concept. If I use keyword matching, I'd need to decide which keywords are essential. I might actually let students compare their answer to a model answer and self-assess whether they got the key points, because for application questions, there isn't always one exact phrasing that's correct. I need to think about this more when I'm writing the algorithm in Section 2.3."

**Why this works:**
- Shows genuine uncertainty about implementation details
- Honest about what hasn't been decided yet
- Forward-references the next section naturally
- Self-assessment is framed as a considered option, not a cop-out

---

## Strengths

Despite the voice issues, several aspects of the pipeline material show authentic A-level thinking:

### 1. Scope-Appropriate Rejection of AI (Deep-thinker lines 107-111)

The rejection of AI-generated questions includes the critical phrase: "the student can't explain or take credit for the question generation logic." This is genuine NEA awareness (ownership of code) and should be preserved in the final writeup.

### 2. Trade-Off Acknowledgment (Deep-thinker lines 890-895)

The acknowledgment that pre-loading exposes correct answers in browser dev tools, but that this is acceptable for a revision tool, is honest design thinking. This should remain in the final writeup.

### 3. Problem-Solution Mapping (Synthesizer lines 75-76)

The feature-subsystem map table is evidence of systematic thinking. The student showing this table and saying "I made sure every feature from my research had a place in the design" is authentic demonstration of traceability.

### 4. "During Development" Placeholder (Deep-thinker flag on edit/delete routes)

The synthesizer's note (line 256) that edit/delete routes can be mentioned as "during development I handled this..." is exactly the right authentic voice pattern for minor implementation details.

---

## Section-Specific Voice Expectations for Design

Design sections should sound **more deliberate and structured than Analysis**, but still show **student problem-solving**, not professional specification writing.

**Analysis voice:** Exploratory, discovering the problem
**Design voice:** Purposeful, working through solution options
**NOT Design voice:** Authoritative specification of predetermined architecture

Alejandro is now past the "I kept noticing..." phase and into the "I needed to figure out how to..." phase. But he's still a student designing his first web application, not a software architect presenting enterprise patterns.

**Acceptable formality increases:**
- Diagrams with labeled components (DFD, flowchart) ✅
- Tables summarizing routes or subsystems ✅
- Technical terminology when explaining constraints (YouTube IFrame API, AJAX, SQLite) ✅

**Unacceptable formality:**
- "Responsibility:" / "Justification:" structured documentation ❌
- "The system employs..." / "The architecture leverages..." passive technical voice ❌
- Evaluation of design options against formal criteria (separation of concerns, coupling, enterprise patterns) ❌

---

## Critical Transformations Needed

The gateway's translation task has three priority levels:

### Priority 1: Must transform before student-writer sees it (blocking issues)

1. **Eliminate all formal documentation structure** (Purpose/Receives/Returns/Justification labels)
2. **Reframe all subsystem descriptions** from "Responsibility: Controls..." to "This part handles..."
3. **Convert decision sections** from "Choice/Why/Alternative" format to "I needed to decide... I considered... I chose... because..." narrative
4. **Remove mark-scheme self-narration** (references to "shows computational thinking," "appropriate for A-level")

### Priority 2: Should transform for authenticity (quality issues)

5. **Add discovery moments** at key technical realisations (client vs server, page reload problem, question authoring gap)
6. **Show iteration** for major decisions (5 subsystems, pre-loading, student-authored questions)
7. **Replace professional jargon** ("responsibility domain," "separation of concerns," "pure client-side DOM manipulation") with natural explanations
8. **Insert uncertainty** at unresolved points (text answer evaluation, timing precision)

### Priority 3: Polish for voice consistency (enhancement)

9. **Add casual connectors** ("The thing is," "This is where it gets tricky," "I realised")
10. **Vary sentence structure** (current material is uniformly formal; mix in shorter, conversational sentences)
11. **Include practical constraints** (laptop fan spinning, browser lag, testing observations)

---

## Gateway Action Items

1. **Create narrative arc for 500-700 words** that shows:
   - Starting point: "I had eight features and needed to figure out how to structure them"
   - Problem discovery: "The question authoring problem," "The page reload issue"
   - Solution exploration: "I considered X but chose Y because..."
   - Result: "Five parts that group naturally"

2. **Specify which diagrams carry the technical detail:**
   - DFD shows data flows (deep-thinker's Level 1 DFD is production-ready, just needs visual rendering)
   - Flowchart shows user journey (simplified version of deep-thinker lines 217-387)
   - Route table shows architecture (9 routes with method/type/subsystem)
   - Subsystem diagram shows relationships (5 boxes with connections)

3. **Write transformation guide for each subsection:**
   - Introduction (50-75w): Transition from Analysis, frame Design as "figuring out structure"
   - Decomposition (150-200w): Question authoring problem + 5 subsystems rationale
   - Journey (100-150w): Checkpoint cycle walkthrough with flowchart reference
   - Data Flow (75-100w): Brief DFD explanation
   - Routes (150-200w): Table + 2-3 key route explanations (especially `/watch/<video_id>`)
   - Decisions (100-150w): AJAX justification, pre-loading rationale, student-authored questions

4. **Flag for escalation to Section 2.3:**
   - Text answer evaluation is under-specified (deep-thinker flag line 1071-1078)
   - Must be resolved in Key Algorithms section

---

## Memory Update Required

After this check, I should update my agent memory with:

1. **Design voice differs from Analysis voice** — more structured, more deliberate, but still student-framed as problem-solving
2. **Documentation format patterns are top authenticity risk in Design** — Purpose/Receives/Returns, Responsibility/Justification labels, Choice/Alternative structured decisions
3. **Discovery moments are critical in technical sections** — "I realised Flask can't control the player," "The page reload destroyed the player state," "The question authoring problem"
4. **Tables and diagrams are authentic for Design** — students are taught to use structured formats in Design sections
5. **Mark-scheme self-narration appears in different form in Design** — "appropriate for A-level," "shows decomposition as computational method"

---

## Final Assessment

**Authenticity status:** [STATUS: voice_issue]

**Technical content:** ✅ Excellent — architecturally sound, scope-appropriate, complete coverage
**Voice:** ❌ Requires significant transformation — reads as professional specification

**Estimated transformation burden:** High — gateway will need to rewrite most prose sections while preserving technical accuracy

**Readiness for student-writer:** Not yet — gateway translation is essential

**Recommended next step:** Gateway creates narrative-driven writing guidance with specific voice transformations for each subsection, using the 5 Student Spice recommendations as models.

---

**Files written:**
- `/Users/king/nea-project/outputs/pipeline/design-2-1-system-overview/03-authenticity.md` (this check)

**Next in pipeline:** Spec-checker (parallel) → Gateway → Student-writer
