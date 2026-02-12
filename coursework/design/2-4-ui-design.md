## 2.4 User Interface Design

Before writing any code, I sketched out what each page would look like and how students would move between them. The five pages from my route structure in 2.1 each have a specific job, and I wanted every layout decision to connect back to something from my stakeholder research or success criteria rather than just looking nice for the sake of it. I started with the video player page — since that's the whole point of the tool — then worked backwards to everything else.

### Home Page

*[Figure 2.4a: Home Page Wireframe]*

```
+------------------------------------------+
|  [Tool Name]              [Progress]      |
|------------------------------------------|
|  Paste a YouTube video URL to start       |
|  an active revision session               |
|                                           |
|  [ URL input field              ] [Go]    |
|                                           |
|  Your Videos                              |
|  +--------------------------------------+ |
|  | Video Title 1        5/7 (71%)       | |
|  |                   [Watch] [Add Qs]   | |
|  +--------------------------------------+ |
|  | Video Title 2        Not attempted   | |
|  |                   [Watch] [Add Qs]   | |
|  +--------------------------------------+ |
+------------------------------------------+
```

The URL input is the first thing you see because that's the first thing you need to do. The sentence above it — "Paste a YouTube video URL to start an active revision session" — is doing double duty: it tells you what the tool is and how to use it, without needing a separate instructions page. Below that, a list of videos you've used before with their last scores, so you can quickly jump back into something. I kept everything else off the page. No sidebars, no feature tour, no branding. Jordan made it clear that anything resembling educational software gets abandoned, so the less clutter the better.

### Question Creation Page

*[Figure 2.4b: Question Creation Page Wireframe]*

```
+------------------------------------------+
|  [Tool Name]                    [Home]    |
|------------------------------------------|
|  Creating questions for: "Video Title"    |
|                                           |
|  +--------------------------------------+ |
|  |       [YouTube Video Player]         | |
|  |         (embedded, playable)         | |
|  +--------------------------------------+ |
|       Current position: 2:34              |
|                                           |
|  Add a Question                           |
|  Timestamp: [ 154 ]  [Use Current Time]   |
|  Type: (*) Short Answer  ( ) MCQ          |
|  Question: [________________________]     |
|  Correct answer: [___________________]    |
|  Feedback for wrong answer:               |
|           [________________________]      |
|                          [Save Question]  |
|                                           |
|  Questions added (2):                     |
|  1. [0:45] "What does supply and..."      |
|  2. [2:34] "Why might increasing..."      |
|                         [Start Session]   |
+------------------------------------------+
```

I originally sketched the video player and the form side by side, but when I thought about school Chromebooks — which have pretty small screens — it would have been too cramped. Stacking them vertically works better: the video sits at the top so you can watch and pause, and the form sits below it so you can scroll down and create a question at that moment.

One thing I realised while drawing this out was the timestamp problem. Students would have to pause the video, look at the current time, mentally convert minutes and seconds into total seconds, and type it into the field. That's annoying enough that people would probably just round to the nearest easy number, which would make the checkpoints slightly off. So I added a "Use Current Time" button that auto-fills the timestamp with wherever the video is paused. It's a small thing but it makes the whole workflow much smoother.

The feedback field is required, not optional. SC4 says wrong-answer feedback must be constructive, so every question needs feedback written at the time of creation. If I made it optional, some questions would have nothing to show when the student gets them wrong.

I should be honest here — nothing in the form can actually enforce that students write good questions. SC2 says questions should require application, not just definitions. The form gives space for that, and the separate feedback field kind of nudges you to think about why an answer matters. But if someone writes "What is the definition of supply?" the system will accept it. I flagged this in my success criteria as something that's hard to measure precisely.

### Video Player Page

This is the core of the whole tool — the page where the video plays, pauses at checkpoints, asks questions, and gives feedback. It has three different states.

*[Figure 2.4c: Video Player Page — Normal Playback]*

```
+------------------------------------------+
|  [Tool Name]            Question 0 of 7   |
|------------------------------------------|
|  "Video Title"                            |
|  +--------------------------------------+ |
|  |                                      | |
|  |       [YouTube Video Player]         | |
|  |                                      | |
|  +--------------------------------------+ |
|                                           |
|  Checkpoints:                             |
|  o-------o-----o------o----o---o--o       |
|  0:45   1:15  2:00   3:30 4:15 5:00      |
+------------------------------------------+
```

During normal playback, the video takes up most of the page with a "Question 0 of 7" counter in the corner that updates as you go. Below the video there's a row of checkpoint markers — filled circles for ones you've completed, empty circles for ones still coming. I went back and forth on whether to include this timeline. It shows progress, which Mia said she needed, and it shows how much is left, which helps with time planning. But I worried that seeing seven dots when you're only on the second one might feel discouraging. I kept it because three different stakeholders independently asked for some kind of progress tracking — I can always make it less prominent if testing shows it's a problem.

*[Figure 2.4d: Video Player Page — Question Pop-up]*

```
+------------------------------------------+
|  [Tool Name]            Question 3 of 7   |
|------------------------------------------|
|  +--------------------------------------+ |
|  |  +----------------------------------+| |
|  |  | Why might increasing the minimum || |
|  |  | wage NOT lead to unemployment?   || |
|  |  |                                  || |
|  |  | [Answer field               ]    || |
|  |  |                                  || |
|  |  |          [Submit Answer]         || |
|  |  +----------------------------------+| |
|  |      (video dimmed behind)           | |
|  +--------------------------------------+ |
+------------------------------------------+
```

When the video hits a checkpoint, it pauses and a pop-up appears over the dimmed video. This was the most important design decision in the whole project. I went with a pop-up rather than a separate page because — as I discovered when working on the system overview in 2.1 — reloading the page destroys the YouTube player completely. The video resets to the start, the session state is gone, everything breaks. The pop-up keeps everything on one page so none of that happens.

I also considered putting the question in a section below the video instead. Simpler to build, but students could just scroll past it and keep watching, which defeats the entire purpose. The pop-up has no close button and no way to dismiss it without answering. Tyler was pretty explicit about needing the tool to remove the easy route — and a pop-up you can't skip is exactly that.

The video stays visible but dimmed behind the question, which keeps you visually connected to what you were just watching. The question feels like a natural pause rather than being yanked out of the video to somewhere completely different.

*[Figure 2.4e: Video Player Page — Feedback Pop-up]*

```
+------------------------------------------+
|  +--------------------------------------+ |
|  |  +----------------------------------+| |
|  |  | [RED] Not quite.                 || |
|  |  |                                  || |
|  |  | Your answer: "Firms will fire    || |
|  |  | workers"                         || |
|  |  |                                  || |
|  |  | Think about market structures    || |
|  |  | where the employer has power...  || |
|  |  |                                  || |
|  |  |       [Continue Watching]        || |
|  |  +----------------------------------+| |
|  +--------------------------------------+ |
+------------------------------------------+
```

After submitting, the pop-up changes to show whether you were right or wrong, with a green or red indicator. If you got it wrong, it shows the constructive feedback alongside the correct answer — Mrs. Patterson was right that learning needs to be a bit uncomfortable, but a red marker paired with a helpful explanation feels very different from just being told you failed. The "Continue Watching" button only appears after the feedback is shown, so students actually have to read the explanation before the video resumes.

### Session Summary Page

*[Figure 2.4f: Session Summary Page Wireframe]*

```
+------------------------------------------+
|  Session Complete                         |
|                                           |
|  +--------------------------------------+ |
|  |         5 / 7 correct (71%)          | |
|  +--------------------------------------+ |
|                                           |
|  [GREEN] Q1 (0:45) "What does..."        |
|          Your answer: "..." - Correct     |
|                                           |
|  [RED]   Q3 (2:00) "Why might..."        |
|          Your answer: "..."               |
|          Correct: "..."                   |
|          Feedback: "Think about..."       |
|                                           |
|  [Watch Again] [View Progress] [Home]     |
+------------------------------------------+
```

The score goes right at the top because that's what you look for first. Below it, every question is shown in the order it appeared — green for correct, red for incorrect with the feedback text included. Three buttons at the bottom: Watch Again is first because if you scored poorly, retrying is probably the most useful next step, but it doesn't force you. View Progress and Home are right there too.

### Progress Dashboard

*[Figure 2.4g: Progress Dashboard Wireframe]*

```
+------------------------------------------+
|  Your Progress                            |
|                                           |
|  +--------------------------------------+ |
|  | "Supply and Demand"                  | |
|  | Sessions: 3  Best: 6/7  Latest: 5/7 | |
|  | [GREEN]              [Watch Again]   | |
|  +--------------------------------------+ |
|  | "Marxist Theory"                     | |
|  | Sessions: 2  Best: 3/7  Latest: 3/7 | |
|  | [RED]                [Watch Again]   | |
|  +--------------------------------------+ |
+------------------------------------------+
```

I kept this deliberately simple — I'm not a designer, and adding graphs or trend lines would be complexity that doesn't actually help. Each video shows its title, how many sessions you've done, your best and latest scores, and a colour indicator. I sorted it weakest-first so the videos that need the most work show up at the top. A Watch Again button next to each one closes the loop — you see a weak score, you retry, you improve.

### Navigation Flow

*[Figure 2.4h: Navigation Flow Diagram]*

```
                    [Home]
                   /  |  \
                  /   |   \
         [Create]  [Watch]  [Progress]
             \       |        /
              \      v       /
               -> [Watch] <-
                    |
                    v
                [Summary]
               /    |    \
        Watch Again Home  Progress
```

Every page has a link back to Home in the header, so you're never stuck. The primary path for a new video is Home, paste URL, create questions, start session, watch, summary. For a returning video you skip straight from Home to watching. The Progress Dashboard feeds back into the player through Watch Again buttons, which creates the improvement loop — see where you're weak, retry, get better. There's no way to edit questions mid-session, because that would undermine the point of testing yourself.

Now that I've sketched out what each page looks like and how they connect, I need to think about what happens when things go wrong — invalid URLs, empty form fields, missing questions. That's the next piece to work through.
