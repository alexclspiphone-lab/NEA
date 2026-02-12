# Researcher Output
**Pipeline:** analysis-1-3-existing-solutions
**Step:** 01
**Agent:** researcher

---

## Stakeholder Constraints Being Evaluated Against (from 1.2)

1. **Time-efficient** — students are time-poor
2. **Forced engagement** — not optional (Tyler: "I will always take the easy route if you let me")
3. **Verify understanding through application**, not just recall (Mia: "Not just 'what is the definition of...' because I can do definitions. It's the application stuff I struggle with.")
4. **Real-time feedback during revision** (Mia: "I wish there was something that told me during revision, not after, that I haven't actually understood it yet.")
5. **Works with existing video content** — students won't abandon YouTube
6. **Simple to use** (Jordan: "Nobody uses them because they all feel like school.")

---

## TOOL 1: Edpuzzle (CRITICAL — Closest Competitor)

**Category:** Interactive video platform

### What It Does
Edpuzzle allows teachers to take any video (from YouTube, Khan Academy, or uploaded) and embed interactive questions directly into the timeline. When a student watches the video, it pauses at set points and forces them to answer a question before continuing. Teachers can also add audio notes, crop videos, and track student progress through analytics dashboards.

### Key Features (Specific)
- **Embedded questions at timestamps:** Multiple-choice (auto-graded), open-ended (teacher-graded manually), and short-answer questions can be placed at any point in a video timeline
- **Prevent Skipping:** A toggle that stops students from fast-forwarding past content — they must watch linearly and answer questions in sequence
- **AI Question Generator:** Can auto-generate questions from video content, reducing teacher workload
- **Progress analytics:** Teachers see completion rates, individual answers, time spent, and which questions students got wrong
- **LMS integration:** Works with Google Classroom, Canvas, Schoology, Moodle, Blackboard
- **Free plan:** Limited to 20 video activities per teacher account; Pro plan costs approximately $13.50/month

### How It Handles Engagement
Edpuzzle is the only tool in this list that directly embeds questions within video playback. The Prevent Skipping feature forces linear consumption. Questions pause the video — students cannot continue without answering. Multiple-choice questions get instant feedback; open-ended questions require the teacher to grade them later.

### Critical Limitations for This Project

1. **Teacher-dependent model:** Students cannot use Edpuzzle independently. They must receive a class code from a teacher to access any content. A student cannot sign up and start embedding their own questions in their own revision videos. The entire workflow assumes a teacher creates the lesson, assigns it to a class, and monitors responses. This is a fundamental architectural limitation — it is built for classrooms, not self-directed revision.

2. **Open-ended question grading delay:** The most valuable question type (open-ended, which could test application) is not auto-graded. Students get no feedback until the teacher manually reviews their responses. This directly contradicts stakeholder constraint #4 (real-time feedback during revision).

3. **Question quality depends entirely on the teacher:** The questions are only as good as whoever created them. If a teacher uses only basic recall multiple-choice questions ("What year was...?"), the tool does not verify understanding or application. The AI question generator primarily produces recall-level questions from video transcripts.

4. **Cheating is widespread and easy:** There are multiple publicly available browser extensions and bookmarklets (e.g., edpuzzle-answers on GitHub with significant usage) that auto-extract answers for multiple-choice questions, skip videos entirely, and auto-complete assignments. The tool's accountability mechanisms are easily bypassed by technically literate students.

5. **Not designed for student-chosen content:** Students cannot take a random YouTube video they want to revise from and generate questions for it on the fly. The content must be pre-prepared by a teacher.

6. **Question types are limited to recall-level for auto-grading:** Multiple-choice and short-answer questions (the only auto-graded types) inherently lean toward recall rather than application. True application questions require open-ended responses, which require teacher grading.

### Evaluation Against Stakeholder Constraints

| Constraint | Rating | Notes |
|---|---|---|
| Time-efficient | Partial | Students just watch and answer, but teacher setup is heavy |
| Forced engagement | Yes | Prevent Skipping + mandatory questions before continuing |
| Verifies application | Weak | Auto-graded questions limited to recall; application questions need teacher grading |
| Real-time feedback | Partial | Instant for MCQ only; open-ended has no real-time feedback |
| Works with existing video | Yes (teacher-side) | Teachers can import YouTube videos; students cannot do this themselves |
| Simple to use | Partial | Simple for students; complex setup for teachers |

---

## TOOL 2: YouTube

**Category:** Video platform (baseline)

### What It Does
YouTube is the default platform for video-based revision among UK students. Channels like Freesciencelessons (900,000+ subscribers, 203 million views), TLMaths, Cognito, and others provide free, curriculum-aligned content for GCSE and A-level. Students search for topics, watch videos, and move on.

### Key Features (Specific)
- **Vast free content library:** Thousands of curriculum-specific revision videos exist for all UK exam boards
- **Accessibility:** Works on any device, free, no account required to watch
- **Playback controls:** Speed adjustment (0.25x to 2x), timestamps, chapters, subtitles
- **Algorithm recommendations:** Suggests related videos based on viewing history
- **Community posts and comments:** Some creators post practice questions in descriptions or community tabs
- **No built-in assessment:** Zero interactive or engagement-verification features

### How It Handles Engagement
It does not. YouTube is a passive content delivery platform. There is no mechanism to verify whether a student has understood what they watched. Some creators (like Freesciencelessons) encourage students to "pause and try the question" before revealing the answer, but this is entirely voluntary. There is no enforcement, no tracking, and no feedback.

### Critical Limitations for This Project

1. **Entirely passive by design:** YouTube was built for entertainment consumption. The same interface serves revision videos and music videos. There is no structural difference in how a student interacts with educational vs entertainment content.

2. **No engagement verification:** A student can watch an entire playlist and retain nothing. YouTube provides zero signal about whether learning occurred. Research shows videos under 6 minutes maintain full engagement, but most revision videos are 10-15 minutes — engagement drops to about 50% midway through.

3. **Distraction architecture:** Recommended videos, autoplay, notifications, and comments all compete for attention. The platform is optimised for watch time, not learning outcomes. Research shows 42% of teenagers say smartphones distract them enough to affect grades.

4. **False sense of productivity:** Students report "I watched a video on it" as evidence of revision (Mrs. Patterson: "'Miss, I watched a video on it' has become the new 'the dog ate my homework'"). The platform provides no correction to this misconception.

5. **No structure or curriculum alignment:** Content is not organised by exam board, specification, or difficulty level. Students must navigate and curate their own learning paths.

### Evaluation Against Stakeholder Constraints

| Constraint | Rating | Notes |
|---|---|---|
| Time-efficient | No | High distraction risk; no structure; can waste hours |
| Forced engagement | No | Entirely voluntary; no accountability |
| Verifies application | No | No assessment of any kind |
| Real-time feedback | No | No feedback mechanism exists |
| Works with existing video | Yes | IS the existing video content |
| Simple to use | Yes | Extremely familiar; no learning curve |

---

## TOOL 3: Khan Academy

**Category:** Structured learning platform with video + exercises

### What It Does
Khan Academy provides free educational videos alongside practice exercises, organised by subject and topic. Videos average 6-9 minutes. After watching a video, students can complete related practice exercises on the same topic. The platform tracks mastery — students must demonstrate proficiency before the system considers a topic "learned." In 2025, Khan Academy introduced Khanmigo, an AI tutor that allows students to interact, debate, and get step-level feedback on problems.

### Key Features (Specific)
- **Mastery-based progression:** Students must demonstrate proficiency (typically 5 correct answers in a row) before moving to next topic
- **Practice exercises after videos:** Exercises are separate from the video — presented on a different page after the video ends
- **Khanmigo AI tutor (2025):** Step-level feedback, Socratic questioning, simulated historical figure conversations
- **Progress dashboard:** Students and teachers can track mastery levels across topics
- **Personalised learning paths:** Adaptive system adjusts difficulty based on performance
- **Free:** Entirely free and non-profit

### How It Handles Engagement
Khan Academy separates video watching from practice. You watch a video, then navigate to a separate exercise page. The exercises are well-designed and often test application (not just recall), especially in maths and science. However, the video-watching itself remains passive — there is nothing preventing a student from watching without engaging. The practice is optional and structurally disconnected from the video content.

### Critical Limitations for This Project

1. **Video and practice are structurally separate:** The video is passive. The exercises are active. But they exist on different pages. A student can watch all the videos without ever touching the exercises. There is no forced connection between watching and practising. This is a crucial gap — the moment of learning (during the video) is disconnected from the moment of testing (on a separate exercise page).

2. **Limited to Khan Academy's own content:** Students cannot use Khan Academy's exercise system with external videos (e.g., Freesciencelessons or TLMaths). The platform is a walled garden — you must use their videos with their exercises.

3. **UK curriculum alignment is limited:** Khan Academy's content is primarily aligned with US standards. While maths and science content overlaps significantly, subjects like English Literature, History, and other specification-heavy UK subjects are not well-covered.

4. **Khanmigo is paywalled (for schools/districts):** The AI tutor features that provide the most interactive engagement are available to individual learners for free in limited capacity but require institutional subscriptions for full classroom integration.

### Evaluation Against Stakeholder Constraints

| Constraint | Rating | Notes |
|---|---|---|
| Time-efficient | Partial | Good structure, but exercises add time on top of videos |
| Forced engagement | No | Video is passive; exercises are separate and optional |
| Verifies application | Yes (exercises) | Exercises are well-designed for application, especially maths |
| Real-time feedback | Yes (exercises) | Instant feedback on practice problems |
| Works with existing video | No | Only works with Khan Academy's own content |
| Simple to use | Yes | Clean interface; well-organised |

---

## TOOL 4: Seneca Learning

**Category:** Active recall revision platform (UK-focused)

### What It Does
Seneca Learning is a UK-specific revision platform used by 90% of secondary schools in England and over 350,000 teachers. It delivers content through a combination of text (typed on screen at adjustable speed), diagrams, mind maps, and some videos, followed by varied quiz questions. Content is organised by exam board and specification. The platform uses spaced repetition and active recall — after presenting content, it immediately tests you, then revisits topics at increasing intervals.

### Key Features (Specific)
- **600+ free courses** aligned to GCSE and A-level specifications (AQA, Edexcel, OCR, etc.)
- **Content delivery + immediate testing:** Topics are presented in short chunks, then immediately quizzed
- **Spaced repetition algorithm:** Resurfaces topics based on when you're predicted to forget them
- **Dual coding:** Uses images, diagrams, and mind maps alongside text
- **Memory Palace (premium):** Gamified visual memory technique for retention
- **Teacher assignment and tracking:** Teachers can set assignments and view student progress
- **Premium pricing:** Free for core content; Premium at approximately £646/year for schools; individual premium exists for advanced features and 800+ additional courses
- **AI-marked exam questions (premium):** Extended response questions graded by AI

### How It Handles Engagement
Seneca forces engagement through its structure — you cannot passively scroll through content. The platform presents a short chunk of information, then immediately asks you to recall it through varied question types. This is closer to forced engagement than most tools. However, it does not work with video content in a meaningful way — its videos are supplementary, and the core experience is text-based content followed by quizzes.

### Critical Limitations for This Project

1. **Not a video tool:** Seneca's core modality is text + images + quizzes. While it includes some videos, it does not address the specific problem of passive video consumption. Students who revise using YouTube videos are operating in a completely different modality. Seneca is an alternative to video revision, not a solution for it.

2. **Content can be gamed:** Student Room feedback reveals that students can skip the reading sections and guess answers. The system sometimes gives full marks if the first letter matches, rewarding guessing over understanding. This undermines the forced engagement proposition.

3. **Depth limitations at A-level:** Multiple Student Room threads note that Seneca "misses out quite a bit of A-level content" and "doesn't go into enough depth" for top grades (7-9 at GCSE, A-A* at A-level). Students report needing to supplement with other resources.

4. **Recall-focused, not application-focused:** The quiz questions are predominantly recall-based (fill in the blank, match terms, select the correct answer). True application and elaboration — the kind where Mia said "It's the application stuff I struggle with" — are not well-served. AI-marked exam questions that could test application are locked behind the premium paywall.

5. **Limited feedback on wrong answers:** When students get a maths question wrong, workings are not provided — just the correct answer. Students don't learn why they were wrong.

6. **No audio:** The text is typed in silently. For students who prefer audio-visual learning (i.e., those who gravitate toward video), this can feel less engaging.

### Evaluation Against Stakeholder Constraints

| Constraint | Rating | Notes |
|---|---|---|
| Time-efficient | Yes | Short chunks, quick quizzes, good pacing |
| Forced engagement | Partial | Structure forces interaction, but can be gamed |
| Verifies application | Weak | Mostly recall; application questions are premium |
| Real-time feedback | Partial | Tells you right/wrong but doesn't explain why |
| Works with existing video | No | Text-based platform; not designed for video content |
| Simple to use | Yes | Clean, familiar to UK students, widely used in schools |

---

## TOOL 5: Quizlet

**Category:** Flashcard and quiz platform

### What It Does
Quizlet is a digital flashcard platform where students (or teachers) create study sets of term-definition pairs. It then provides multiple study modes: flashcards, Learn mode (adaptive questioning), Test mode (self-marking quizzes), and Match mode (speed-matching game). 90% of students who use Quizlet report grade improvement. It has extensive pre-made content for GCSE and A-level specifications.

### Key Features (Specific)
- **Flashcard creation:** Students or teachers create term/definition pairs; millions of pre-made sets exist
- **Learn mode:** Adaptive algorithm presents flashcards, then progresses to multiple-choice, then written answers as confidence increases
- **Test mode:** Generates practice tests with customisable question types; self-marking
- **Match mode:** Gamified speed-matching exercise
- **Spaced repetition:** Built into Learn mode scheduling
- **Cross-platform:** Works on phone, tablet, and desktop
- **Pricing shift (2025):** Many previously free features (Spell, Write, Gravity modes) moved behind paywall. Quizlet Plus costs approximately $7.99/month or $35.99/year. Trustpilot rating dropped to 1.4/5 stars due to paywall complaints. Free version limited to basic flashcards and Match mode.

### How It Handles Engagement
Quizlet forces active recall through its flashcard format — you see a prompt and must produce the answer. Learn mode adapts difficulty based on performance. However, the engagement is entirely definition-to-term recall. The platform does not test application, context, or understanding — it tests whether you can match a term to its definition.

### Critical Limitations for This Project

1. **Definition-based recall only:** Quizlet's entire model is built around term-definition pairs. This is the exact type of surface-level memorisation that the stakeholder research identified as insufficient. Mia said she "can do definitions" — it's application she struggles with. Quizlet reinforces the precise learning mode that doesn't work for deeper understanding.

2. **No video integration whatsoever:** Quizlet exists in a completely different modality from video. It does not interact with, reference, or connect to video content in any way.

3. **Research shows limitations of flashcard-only approach:** Academic research (Frontiers in Psychology meta-analysis) found that "overly focusing on key terms, as fostered by traditional flashcard use, may hurt student grades." The evidence for Quizlet's effectiveness is "mixed."

4. **Aggressive paywall (2025):** The shift of core features behind the paywall has significantly impacted usability for students who relied on the free version. Many UK students now find the tool less accessible.

5. **No forced engagement:** Students choose when and whether to study. There is no mechanism to ensure they actually complete study sessions or engage with the material rather than just flipping through cards.

### Evaluation Against Stakeholder Constraints

| Constraint | Rating | Notes |
|---|---|---|
| Time-efficient | Yes | Quick sessions; good for bus/commute revision |
| Forced engagement | No | Entirely voluntary; no accountability |
| Verifies application | No | Only tests term-definition recall |
| Real-time feedback | Yes | Instant feedback on Learn and Test modes |
| Works with existing video | No | Completely separate modality |
| Simple to use | Yes | Intuitive; widely used by UK students |

---

## TOOL 6: Anki

**Category:** Spaced repetition flashcard system

### What It Does
Anki is an open-source flashcard application that uses a sophisticated spaced repetition algorithm (SM-2 or the newer FSRS algorithm) to schedule card reviews at optimal intervals — showing cards just before you're predicted to forget them. It is highly customisable and extremely popular among medical students and language learners. Cards are created manually or imported from shared decks.

### Key Features (Specific)
- **Advanced spaced repetition:** FSRS algorithm (as of Anki 23.10) learns individual memory patterns and schedules reviews more efficiently than SM-2
- **Full customisation:** Users control new cards per day, review intervals, card formatting (HTML/CSS), media embedding
- **Shared decks:** Community-created decks available for many subjects
- **Cross-platform:** Desktop (free), Android (free), iOS ($24.99 one-time)
- **Plugin ecosystem:** Extensive add-ons for additional functionality
- **Media support:** Cards can include images, audio, and video clips

### How It Handles Engagement
Anki's spaced repetition algorithm is arguably the most scientifically-backed approach to long-term retention. Each card you review, you rate your confidence (Again, Hard, Good, Easy), and the algorithm adjusts future review timing. The system forces daily review by accumulating a "review queue" — if you skip days, the backlog grows. However, this is self-imposed pressure, not enforced.

### Critical Limitations for This Project

1. **Extreme barrier to entry:** Anki has a notoriously steep learning curve. The interface is utilitarian, settings are complex (interval multipliers, ease factors, learning steps), and creating effective cards requires understanding card design principles. Jordan would never use this — it doesn't just "feel like school," it feels like configuring school.

2. **Manual card creation is time-intensive:** Creating good Anki cards takes significant effort. Students who are already time-poor (constraint #1) are unlikely to invest hours building decks when they could be revising. Pre-made decks exist but vary wildly in quality and specification alignment.

3. **Same recall limitation as Quizlet:** Despite the superior algorithm, Anki cards still fundamentally test recall (front of card > back of card). Application, elaboration, and contextual understanding are not inherently tested by the flashcard format.

4. **No video integration:** While Anki cards can technically contain video clips, the platform is not designed for video-based learning. You cannot embed a YouTube video and generate contextual questions from it.

5. **iOS cost barrier:** The official iOS app costs $24.99 — a significant barrier for students who primarily use iPhones. AnkiWeb (free, browser-based) exists but is limited.

6. **Review backlog creates anxiety:** If a student misses a few days, the growing review queue can feel overwhelming, leading to abandonment rather than catch-up.

### Evaluation Against Stakeholder Constraints

| Constraint | Rating | Notes |
|---|---|---|
| Time-efficient | No | Card creation is slow; daily reviews add up |
| Forced engagement | No | Self-directed; no external accountability |
| Verifies application | No | Tests recall; not application |
| Real-time feedback | Partial | Self-assessed (you decide if you got it right) |
| Works with existing video | No | Flashcard-based; not a video tool |
| Simple to use | No | Steep learning curve; complex configuration |

---

## TOOL 7: Forest App

**Category:** Focus/distraction management tool

### What It Does
Forest is a gamified focus timer. When you want to concentrate, you plant a virtual tree and set a timer. If you stay off your phone (or don't visit blacklisted websites) for the duration, your tree grows. If you leave the app, your tree dies. Over time, you build a forest that visually represents your productive hours. It supports Pomodoro technique timing and group study sessions.

### Key Features (Specific)
- **Virtual tree growth:** Visual reward for staying focused; tree dies if you leave the app
- **Deep Focus mode:** Strict mode where leaving the app kills the tree; allow-list for essential apps
- **Pomodoro timer:** Built-in support for timed focus sessions with breaks
- **Group planting:** Invite friends to shared focus sessions (social accountability)
- **Real tree planting:** Earned coins can be spent to plant actual trees through partner organisations
- **Pricing:** Approximately $3.99 one-time per platform (iOS/Android); browser extension available

### How It Handles Engagement
Forest addresses distraction (one of the 11 problem causes listed in the project context) but not learning engagement. It keeps you on task but has no knowledge of what task you're doing. You could plant a tree and stare at a wall for 25 minutes — Forest would count that as productive. It does not verify engagement, comprehension, or retention in any way.

### Critical Limitations for This Project

1. **Addresses symptoms, not the core problem:** Forest tackles distraction and phone addiction, which are real problems. But the core problem this project addresses is passive consumption — students who ARE watching the video but not learning from it. Forest cannot distinguish between productive and unproductive study behaviours. Mia watched the same video five times; Forest would have counted all five as productive sessions.

2. **No learning verification:** Zero assessment, feedback, or comprehension checking. Forest is completely agnostic to learning outcomes.

3. **No video integration:** Does not interact with video content in any way.

4. **Gamification fades:** The novelty of growing trees wears off. Long-term engagement data is limited, and the reward loop (virtual trees) is less compelling over time compared to actual learning outcomes.

5. **Only addresses one dimension:** Even as a focus tool, it only addresses phone distraction. It does not help with the underlying issues of comprehension, engagement, or active learning that the stakeholder research identified as central.

### Evaluation Against Stakeholder Constraints

| Constraint | Rating | Notes |
|---|---|---|
| Time-efficient | Partial | Good for structuring time; doesn't make study itself more efficient |
| Forced engagement | No | Forces focus, not engagement with content |
| Verifies application | No | No learning assessment at all |
| Real-time feedback | No | No feedback on learning; only on focus duration |
| Works with existing video | No | Unrelated to video content |
| Simple to use | Yes | Very simple; minimal setup |

---

## Summary: Key Gaps Identified Across All Tools

### The Central Gap
No tool in this analysis combines: (a) working with student-chosen video content, (b) forcing engagement during the video itself, and (c) verifying understanding through application rather than just recall, with (d) real-time automated feedback.

### Specific Gap Breakdown

| Feature Needed | Edpuzzle | YouTube | Khan Academy | Seneca | Quizlet | Anki | Forest |
|---|---|---|---|---|---|---|---|
| Works with any video | Teacher only | IS the video | Own content only | No | No | No | No |
| Questions during video | Yes | No | No (separate) | No (text-based) | No | No | No |
| Forces engagement | Yes | No | No | Partial | No | No | Focus only |
| Tests application | Weak | No | Yes (separate) | Weak | No | No | No |
| Real-time feedback | MCQ only | No | Yes (separate) | Partial | Yes | Self-assessed | No |
| Student-directed | No (teacher) | Yes | Yes | Yes | Yes | Yes | Yes |
| Simple to use | Student: Yes | Yes | Yes | Yes | Yes | No | Yes |

### The Edpuzzle Gap (Most Significant)
Edpuzzle comes closest to solving the passive video consumption problem. It embeds questions in videos and prevents skipping. However, its teacher-dependent model makes it fundamentally a classroom tool, not a self-directed revision tool. A student revising independently at home cannot use Edpuzzle to generate questions on whatever YouTube video they choose. This is the most significant gap in the current market — the bridge between Edpuzzle's approach (questions in videos) and the student's reality (independent revision from YouTube content) does not exist.

### What Each Tool Does Well (Worth Learning From)
- **Edpuzzle:** Proved that embedding questions in video timelines works as a concept
- **Khan Academy:** Demonstrated that exercises testing application (not just recall) produce real learning gains
- **Seneca:** Showed that immediate testing after content delivery is effective and UK students will use it
- **Quizlet:** Proved that spaced repetition and quick-fire engagement work for time-poor students
- **Anki:** Validated that scientifically-optimised review scheduling produces superior retention
- **Forest:** Demonstrated that gamification and visual progress can motivate sustained engagement
