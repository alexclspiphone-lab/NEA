## 2.1 System Overview and Decomposition

With the features and success criteria pinned down, I needed to figure out how to structure everything into something I could actually build. I started by writing out the eight features from my research and trying to group them by what they'd need to do — which parts of the system would share data, which ones would run at the same time, and which ones could be worked on independently.

### System Decomposition

My first attempt was grouping by feature — one part of the system per feature. But some features are so tightly connected that splitting them just created problems. Showing a question and giving feedback, for instance, happen in the same moment during the same interaction, so keeping them separate would mean constantly passing data back and forth for no real benefit. I also tried putting everything together in one big group, but when I imagined writing that as a single Flask file it got overwhelming fast — video control code tangled up with database queries tangled up with progress calculations. Five groups emerged after a few attempts, and each one has a clear job.

**Video Playback** handles everything to do with the YouTube player: loading a video, tracking where the student is in it, pausing at checkpoints, and resuming after they answer. One thing that confused me early on was where this logic should live. I initially tried writing Flask code to pause the video, then realised that's impossible — the YouTube player runs in the browser as a JavaScript object, not on the server. By the time Flask could send any kind of pause command, the video would already be past the checkpoint. So the pause and resume logic has to be client-side JavaScript, and Flask's job is just to provide the checkpoint data when the page first loads. This covers features F1 and F8.

**Question and Feedback Engine** handles the cycle between the video pausing and resuming — displaying the question, accepting the student's answer, sending it to Flask to check against the stored correct answer, and showing feedback. This is the core of the active engagement mechanism and covers F1 through F4. For text-input questions, I haven't fully decided how strict the answer checking should be — exact matching seems too harsh, but keyword matching needs careful thought. I'll design that algorithm properly in Section 2.3.

**Content Management** is where I hit the biggest design challenge in the whole project. If students can choose any YouTube video, how do questions get there? I can't pre-write questions for every video on YouTube. I considered three approaches: having students create their own questions, pre-seeding a database with examples, or using an AI API to generate questions from transcripts. The AI route would mean I didn't actually write the question-generation code myself, it would need API keys and cost money, and the results would be unpredictable. I decided students would create their own questions before watching, with a few pre-seeded examples for demonstration. This actually connects back to my Analysis — creating questions is itself a form of elaboration, which my stakeholders identified as one of the most effective revision techniques. So the "limitation" is arguably a feature. This subsystem covers F5 and SC10.

**Progress and Session Tracking** records what happens during each session, stores results across sessions, and provides the data for the progress dashboard. It covers F6, F7, and F8. Each answer gets saved to the database immediately after submission rather than accumulated and saved at the end — that way, if the browser closes mid-session, partial progress isn't lost.

**User Interface** is the presentation layer that ties everything together — the HTML pages, the CSS, and the navigation flow. Every other subsystem feeds into it. I made sure every feature from my Analysis had a clear home across these five parts.

*[Figure 2.1a: System Decomposition Diagram]*

```
                          +---------------------+
                          |      Student        |
                          +----------+----------+
                                     |
                                     v
                          +---------------------+
                          |   User Interface    |
                          | (HTML/CSS pages,    |
                          |  navigation, forms) |
                          +--+-----+-----+---+-+
                             |     |     |   |
              +--------------+  +--+--+  |   +---------------+
              v                 v     v  v                    v
   +-------------------+ +----------+----------+ +---------------------+
   | Content           | | Video    | Question | | Progress & Session  |
   | Management        | | Playback | & Feed-  | | Tracking            |
   | (video entry,     | | (YouTube | back     | | (session recording, |
   |  question CRUD)   | |  IFrame  | Engine   | |  history, summary)  |
   |                   | |  API,    | (display,| |                     |
   | F5, SC10          | |  timing) | evaluate,| | F6, F7, F8          |
   +--------+----------+ +----+-----+ feedback)| +----------+----------+
            |                  |     | F1-F4   |            |
            |  checkpoint data |     +----+----+            |
            +-------->---------+          |                 |
                               |  "checkpoint    answer     |
                               |   reached"      results    |
                               +----->----+---->---->-------+
                                          |
                               "answer complete"
                               (resume video)

   +---------------------+
   |    YouTube API      |  <--- External entity (video stream)
   | (external service)  |        connected to Video Playback
   +---------------------+
```

The arrows show what passes between subsystems. When the video reaches a checkpoint, Video Playback signals the Question Engine to display the question. When the student answers, the Question Engine signals back so the video can resume, and sends the answer result to Progress Tracking.

### How a Session Works

*[Figure 2.1b: User Journey Flowchart]*

```
  (Start)
     |
     v
 [Home page]
     |
     v
 < Existing video
   or new? >----- New -----> [Paste YouTube URL]
     |                              |
  Existing                          v
     |                    < Has questions? >
     v                     |              |
 [Select from list]       Yes             No
     |                     |              |
     |                     |              v
     |                     |    [Question creation page]
     |                     |      (set timestamps,
     |                     |       write questions,
     |                     |       enter correct answers,
     |                     |       write feedback)
     |                     |              |
     |                     |         < More to add? >
     |                     |          |          |
     |                     |         Yes         No
     |                     |          |          |
     |                     |         [Loop]      |
     v                     v                     v
 [Start session -- Flask loads video player page]
 [All checkpoint data pre-loaded into browser memory]
     |
     v
 [Video plays]
     |
     v
 [JS checks current time every 500ms] <---------+
     |                                            |
     v                                            |
 < Checkpoint reached? >                          |
     |              |                             |
     No            Yes                            |
     |              |                             |
  [Continue]   [Pause video]                      |
                    |                             |
                    v                             |
              [Show question from memory]         |
                    |                             |
                    v                             |
              [Student answers]                   |
                    |                             |
                    v                             |
              [JS sends answer to Flask via AJAX] |
                    |                             |
                    v                             |
              [Flask checks answer, saves to DB,  |
               returns feedback as JSON]          |
                    |                             |
                    v                             |
              < Correct? >                        |
               |        |                         |
              Yes       No                        |
               |        |                         |
              [Show    [Show constructive          |
             correct    feedback + correct         |
             feedback]  answer]                    |
               |        |                         |
               v        v                         |
              [Student clicks Continue]           |
                    |                             |
                    v                             |
              < More checkpoints? >               |
                |            |                    |
               Yes           No                   |
                |            |                    |
                +---------->-+   [Session complete]
                                      |
                                      v
                               [Summary page]
                               (score, per-question
                                breakdown, retry/
                                home/progress)
                                      |
                                      v
                                   (End)
```

The most important part of this flowchart is the loop in the middle. When the video reaches a checkpoint, it pauses, shows a question, waits for the student to answer, sends the answer to Flask for checking, gives feedback, and then resumes. That loop repeats for every checkpoint until the session is complete.

### Data Flow

*[Figure 2.1c: Level 1 Data Flow Diagram]*

```
 External Entities          Processes                    Data Stores
 ==================    ===================          ====================

                        +------------------+
  +---------+  video   |                  |  write   +-----------------+
  |         |  URL     | (1) Content      |--------->| D1: Videos      |
  | Student |--------->|     Management   |          | (IDs, titles)   |
  |         | question |                  |  write   +-----------------+
  |         | data     |                  |--------->+-----------------+
  +---------+--------->|                  |          | D2: Questions   |
       |               +------------------+          | (text, times,   |
       |                                             |  answers,       |
       |  "start                                     |  feedback)      |
       |  session"     +------------------+  read    +-----------------+
       +-------------->|                  |<---------+     |
                       | (2) Video        |  read         |
     +----------+      |     Playback     |<---------D1   |
     | YouTube  |<---->|                  |               |
     |   API    |      +--------+---------+               |
     +----------+               |                         |
    (external)         "checkpoint        +------------------+
                        reached"  +------>|                  |  write
                                         | (3) Question &   |-------->+----------------+
       +---------+     question  +------>|     Feedback     |         | D4: Answers    |
       |         |<---feedback---|       |     Engine       |         | (student answer,|
       | Student |               |       +------------------+         |  correct/wrong, |
       |         |               |               |                    |  timestamp)     |
       +---------+               |        answer results              +----------------+
            |                    |               |                          |
            |                    |               v                          |
            |  "view            +------------------+  read                  |
            |  progress"        |                  |<-----------------------+
            +------------------>| (4) Progress &   |  write  +----------------+
            |                   |     Session      |-------->| D3: Sessions   |
            |<--summary---------|     Tracking     |         | (video, date,  |
            |<--history---------|                  |  read   |  score, status)|
                                +------------------+<--------+----------------+

                       +------------------+
                       | (5) User         |  (mediates all interactions
                       |     Interface    |   between Student and
                       |                  |   processes 1-4)
                       +------------------+
```

I split the data into four stores rather than one big database because they serve different purposes at different times. D1 (Videos) and D2 (Questions) hold content data that gets created *before* a session starts. D3 (Sessions) and D4 (Answers) hold performance data that gets created *during* a session. The four stores here will map directly to the database tables I design in Section 2.2. YouTube is shown as an external entity rather than a data store because the system doesn't store videos — it only stores video IDs that point to content on YouTube's servers.

### Flask Routes and Communication

*[Figure 2.1d: Route Structure Table]*

| Route | Method | Type | What it does | Subsystem(s) |
|-------|--------|------|--------------|--------------|
| `/` | GET | HTML page | Home page — enter video URL, see previous videos | UI, Content Mgmt |
| `/create/<video_id>` | GET | HTML page | Question creation page with embedded video | UI, Content Mgmt |
| `/create/<video_id>` | POST | Redirect | Save a new question to the database | Content Mgmt |
| `/watch/<video_id>` | GET | HTML page | Video player page — loads checkpoint data, starts session | UI, Video Playback, Content Mgmt |
| `/api/checkpoints/<video_id>` | GET | JSON | Returns all checkpoint data for client-side JS | Content Mgmt |
| `/api/submit-answer` | POST | JSON | Checks answer against correct answer, saves result, returns feedback | Q&F Engine, Progress |
| `/api/complete-session` | POST | JSON | Marks session complete, calculates summary | Progress |
| `/summary/<session_id>` | GET | HTML page | Session results after completing all checkpoints | Progress, UI |
| `/progress` | GET | HTML page | Historical performance across all sessions | Progress, UI |

There are nine routes, and they split into two types. The routes that serve full HTML pages work like normal web navigation — you click a link, Flask processes the request, and a new page loads. But the three `/api/` routes are different. They return JSON data and get called by JavaScript running on the video player page, without reloading anything.

The reason for this split comes from something I discovered when testing. I originally had answer submission working as a normal form — the student clicks submit, Flask processes it, and loads a new page with the feedback. But when the page reloaded, the YouTube player reset to the beginning of the video. The student's position, the checkpoint they were on, all of it was gone. That's when I realised the video player page has to work differently from every other page. The YouTube player is a JavaScript object that only exists while the page is loaded — reloading destroys it completely. So on that page, JavaScript sends answers to Flask in the background using AJAX, gets the feedback back as JSON, and updates what the student sees without the page ever reloading. Every other page has no persistent state to protect, so normal page loads are simpler and work fine.

### Key Design Decisions

The pre-loading approach was one of the more important decisions. I load all checkpoint data — timestamps, questions, correct answers, feedback text — when the video player page first loads, so it all sits in the browser's memory. When the video reaches a checkpoint, the question appears instantly because it's already there. I timed it both ways: loading on-demand from the server would take roughly 100 milliseconds per question, which technically meets my three-second performance target (SC11), but pre-loading means zero delay and no risk of the question being slow if the server is busy for some reason. The trade-off is that if someone opens the browser's developer tools, they could technically see all the correct answers in the page's JavaScript data. But this is a revision tool, not an exam — a student who goes digging through dev tools to find answers is only cheating themselves.

I also decided to save each answer to the database immediately when it's submitted, rather than accumulating everything and saving at the end of a session. If the student accidentally closes their browser halfway through, all the answers they've given so far are already saved. It makes the summary page simpler too — Flask just queries all the answer records for that session instead of relying on data sent from the browser.

With the overall structure worked out, the next step is designing the database tables that the four data stores map to.
