## 2.0 Computational Thinking and Suitability

Before jumping into the detailed design, I wanted to step back and think about how I'd actually approach building this. When I started breaking down what the system needed to do -- pausing videos at precise moments, checking answers, tracking progress across sessions -- I kept finding myself naturally applying concepts from class without always realising it at first. This section maps out those thinking tools and explains why this problem genuinely needs a computational solution.

### Abstraction

The biggest abstraction in my system is the **checkpoint**. A checkpoint is really just a timestamp paired with a question, a correct answer, and some feedback stages -- but to the student using the tool, none of that detail is visible. They see the video pause, a question appear, and feedback after they answer. They never see the YouTube IFrame API call that pauses playback, the AJAX request that sends their answer to Flask, the string normalisation that cleans up their response before comparison, or the database write that records whether they got it right. All of that complexity is hidden behind a simple interaction: *video stops, question appears, you answer, you get feedback, video continues*.

I also realised that a **session** is an abstraction. In the database it's a row in the sessions table linking to multiple answer records, but conceptually it represents one continuous attempt at actively engaging with a video. The student doesn't think about session IDs or foreign keys -- they just think "I watched that video and got 5 out of 7."

The separation between client and server is another layer of abstraction that took me a while to appreciate. The browser handles everything the student sees and interacts with -- the YouTube player, the question pop-up, the feedback display. Flask handles everything behind the scenes -- answer evaluation, score calculation, database storage. Neither side needs to know how the other works internally; they just exchange JSON through a few API endpoints. This is something I initially struggled with (I tried writing server-side code to pause the video before realising that's impossible -- the player only exists in the browser), but once the boundary clicked, designing each side became much more manageable.

Looking ahead, I'm planning to add transcript analysis as well -- the idea being that the tool would take the video's captions and work out which parts are the most information-heavy, then suggest where to place checkpoints. The student would just see "here are some good moments for questions" without needing to know how the tool figured that out. I haven't fully designed the algorithm yet, but the abstraction is the same principle: hide the complexity, show only what's useful.

### Decomposition

My first attempt at structuring the project was grouping by feature -- one chunk per feature from Section 1.4. That created too many tightly coupled pieces, so I kept regrouping until five subsystems emerged, each with a clear responsibility. I remember sketching this out on paper during a free period and crossing out about three different groupings before landing on these five:

- **Video Playback** -- loading the YouTube player, tracking playback time, pausing at checkpoints, resuming after answers
- **Question and Feedback Engine** -- displaying questions, accepting answers, evaluating responses, showing multi-stage feedback
- **Content Management** -- adding videos, creating questions, editing and deleting content (CRUD operations)
- **Progress and Session Tracking** -- recording answers as they happen, calculating scores, aggregating performance across sessions
- **User Interface** -- HTML pages, navigation, forms, visual presentation

What made this decomposition work is that each subsystem can be developed and tested independently. I built video playback before progress tracking existed, tested question creation before the feedback engine was finished, and added the UI polish last. This maps directly to how I structured my sprints -- each sprint could focus on one or two subsystems without breaking the others.

The project has grown since the initial design too. Multi-stage feedback (immediate answer, then hint, then worked example) decomposed into its own sub-pipeline within the Question and Feedback Engine. The transcript analysis feature I'm planning will need its own decomposition as well -- I'd need to fetch the captions from YouTube, clean them up, figure out which parts are dense with information, find where topics change, and then rank the best spots for questions. I can already see that each of those steps would be a separate function that feeds into the next one, which is the same decomposition principle as the main subsystems, just at a smaller scale.

### Algorithmic Thinking

This is where the project has the most depth, and honestly where I spent the most design time. The core challenge -- pausing a video at the right moment -- sounds simple until you try to implement it. The **checkpoint synchronisation algorithm** polls the YouTube player every 500ms and uses a linear search through the sorted checkpoint list. My first version compared timestamps with `==`, which silently failed because the timer rarely lands on the exact millisecond of a checkpoint. Switching to `>=` and tracking the next checkpoint index fixed both problems. I only recognised this as a linear search after designing it -- one of those moments where you realise you've been applying something from class without thinking about it.

Beyond that core algorithm, there are a few others that needed proper algorithmic thinking:

- **Answer evaluation** -- I normalise both the student's answer and the stored correct answer (lowercase, trim whitespace, strip punctuation) before comparing. Without this, "Photosynthesis" wouldn't match "photosynthesis" even though they're the same answer.
- **Session scoring** -- aggregating correct/incorrect counts using `SUM(is_correct)` across answer records, with a division-by-zero guard for edge cases.
- **Progress tracking** -- grouping sessions by video, calculating best and latest scores, sorting weakest-first so the topics that need work appear at the top.
- **Fisher-Yates shuffle** -- randomising question order to prevent students memorising the sequence rather than learning the content (anti-gaming).

The transcript analysis I'm planning will add the most algorithmically interesting part of the project. I'll need to scan through potentially hundreds of transcript segments to find the best spots for questions, and I also want to use binary search to efficiently find the next upcoming checkpoint during playback so I can show a "question approaching" indicator. That would give me a Group B specification algorithm alongside the linear search. I'll need to design the binary search properly in Section 2.3 though, and make sure I'm not overcomplicating something a simple loop could handle.

When I listed everything out like this, I was honestly surprised at how much algorithmic thinking this involves. It started as "pause a video and ask a question" and turned into something much more technical than I expected. Without these algorithms, the tool would basically just be a video player with a form next to it -- the algorithms are what actually make it a learning tool.

### Pattern Recognition

I didn't actually think of these as "patterns" at first -- I just kept noticing the same structure appearing in different places. It was only when I tried to write this section that I realised I was describing pattern recognition from class.

The most important was that every effective tool I looked at -- Edpuzzle, Khan Academy, even the way good teachers work in class -- follows the same basic structure: break up the content, check understanding, give feedback. My tool applies that same idea, but during video playback with forced pauses, rather than after (like separate quizzes) or optionally (like suggested practice).

I also noticed that **student revision follows a consume-forget-re-consume cycle**. Students watch a video, feel like they've learned something, forget most of it, then re-watch the same video. My stakeholder interviews confirmed this -- it's what Mrs. Patterson meant by students confusing familiarity with understanding. The checkpoint system breaks this cycle by catching gaps during the first watch rather than letting them compound.

On the technical side, the **sorted-by-timestamp pattern** in checkpoint data enables the linear search for triggering checkpoints, and could also enable efficient lookahead for future features like a preparation window. The multi-stage feedback system follows a scaffolding approach -- immediate response, then a hint if wrong, then a worked example -- which mirrors how teachers naturally adjust their support when a student struggles.

When designing the answer normalisation algorithm, I noticed that common wrong answers follow predictable patterns: capitalisation differences, trailing spaces, stray punctuation. Recognising these patterns let me write specific cleanup steps rather than trying to build something more complex like keyword matching.

### Why This Problem Needs a Computational Solution

From my stakeholder interviews and the research in Section 1.1, it was clear that the problem -- passive video consumption during revision -- is real and widespread. But why does it need *software* specifically?

**Timing** -- the checkpoint system needs to pause a video within a fraction of a second of hitting a timestamp. A student revising alone can't simultaneously watch content and interrupt themselves at exact moments -- the whole point is that the interruption is external and unavoidable. The 500ms polling loop handles this with a consistency no human could match.

**Feedback speed** -- when a student answers a question, they need to know immediately whether they understood the concept. String normalisation, comparison against the stored answer, and feedback delivery all happen in under a second. Making a student wait -- or worse, asking them to self-mark -- breaks the engagement loop.

**Volume of data** -- a single 15-minute video might have 200+ transcript segments to analyse for checkpoint suggestions. Working through those manually to identify the densest, most important moments would take longer than the video itself. An algorithm can process them in seconds.

**Persistence** -- tracking performance across multiple sessions, identifying weakest topics, and showing improvement over time requires data that outlives any single revision session. The database stores every answer from every session, and the progress algorithm aggregates it into something useful.

**Randomisation** -- Fisher-Yates shuffle prevents students from memorising question order rather than actually learning the material. True randomisation isn't something you can do reliably by hand.

As I put it in Section 1.4 -- a student revising alone can't simultaneously watch, interrupt themselves at precise timestamps, test themselves objectively, and record their progress. Those tasks need the kind of precision and consistency that only a program can provide.
