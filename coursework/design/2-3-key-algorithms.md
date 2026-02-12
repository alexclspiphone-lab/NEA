## 2.3 Key Algorithms

Those two problems from the end of 2.2 -- checkpoint synchronisation and answer checking -- turned out to be the core algorithmic challenges for the whole system. Along with session scoring and progress tracking, they make up the four main algorithms I need to design. The checkpoint algorithm is the most important because it IS the active engagement mechanism -- it's the bit that actually pauses the video and makes you answer something -- so I started there.

### Checkpoint Synchronisation

This runs in the browser because it needs to talk to the YouTube player directly. Every 500ms (the polling interval I settled on in 2.1), a timer fires and checks whether the video has reached the next checkpoint. All the checkpoint data is already sitting in the browser's memory from when the page loaded, sorted by `timestamp_seconds`, so there's no waiting for the server.

My first attempt looked something like this:

```
PROCEDURE checkForCheckpoint()
    currentTime = player.getCurrentTime()

    FOR EACH checkpoint IN checkpoints
        IF currentTime == checkpoint.timestamp_seconds THEN
            player.pauseVideo()
            showQuestion(checkpoint)
        ENDIF
    ENDFOR
ENDPROCEDURE
```

This had two problems. First, it loops through every single checkpoint on every tick -- even ones I've already triggered. With the timer firing twice a second, that's a lot of pointless checking. Second, and this took me a while to spot -- I used `==` to compare the current time against the checkpoint timestamp. But the timer checks every 500ms, so if a checkpoint is at exactly 60 seconds, the check might happen at 59.8 and then again at 60.3, skipping 60.0 completely. The checkpoint would never trigger. That was probably the trickiest part to get right.

I fixed both problems in the refined version. Instead of looping through all checkpoints, I keep track of which one comes next using an index variable. And I changed `==` to `>=`, which catches the checkpoint on the next tick after the video passes that point:

```
PROCEDURE checkForCheckpoint()
    // if all checkpoints have been done, stop checking
    IF nextCheckpointIndex >= LEN(checkpoints) THEN
        RETURN
    ENDIF

    currentTime = player.getCurrentTime()
    nextCheckpoint = checkpoints[nextCheckpointIndex]

    // I only need to check the next one, not all of them
    IF currentTime >= nextCheckpoint.timestamp_seconds THEN
        player.pauseVideo()
        showQuestion(nextCheckpoint)
        nextCheckpointIndex = nextCheckpointIndex + 1
    ENDIF
ENDPROCEDURE
```

When I stepped back and looked at what I'd actually designed here, I realised it's a linear search -- one of the Group A algorithms we covered in class. I'm going through an ordered list of checkpoints one at a time, checking each one in sequence until I find one that needs triggering. The `nextCheckpointIndex` variable is basically a cursor moving through the list. Over the course of a full session, every checkpoint gets checked and triggered in order.

I did think about whether binary search would be better here -- we covered it in class and it's faster for large lists because it narrows down by halving rather than checking one at a time. But a typical video has maybe 5 to 10 checkpoints. Linear search on 10 items takes microseconds. Binary search would save maybe 6 comparisons, and at that scale the difference is invisible. Plus, because the video plays in order, I'm always checking checkpoints in order too -- there's no jumping around the list. Linear search is simpler to write and basically instant for this size.

A quick note on the pseudocode: I use dot notation like `player.getCurrentTime()` because OCR pseudocode doesn't have built-in syntax for API calls or external libraries. The other procedures this connects to -- `showQuestion` for displaying the pop-up and the AJAX handler that sends answers to Flask -- I'll implement in Development.

*[Figure 2.3a: Checkpoint Synchronisation Flowchart]*

The flowchart shows one full cycle of the checkpoint loop. It starts at the top with the 500ms timer tick. The first diamond checks whether all checkpoints have already been triggered -- if they have, it stops. If not, it gets the current time from the YouTube player and compares it against the next checkpoint's timestamp. If the time hasn't reached the checkpoint, it returns and waits for the next tick. If it has, the video pauses, the question pop-up appears, and the system waits for the student to answer. After the answer is submitted to the server via AJAX, the feedback comes back and the flowchart branches -- green path for correct, red path for wrong with the constructive feedback. Both paths lead to the Continue button. The final diamond checks if there are more checkpoints left: if yes, the video resumes and the loop continues; if no, the session completes and the student gets redirected to the summary page.

### Answer Evaluation

This part runs on the server because the correct answer shouldn't be sitting in the browser's JavaScript where a student could find it before answering. For multiple choice, checking is simple -- the student clicked one of the fixed options, so the answer either matches or it doesn't. Short-answer questions are where it gets tricky.

When I first thought about exact string matching, I realised that typing "Photosynthesis" with a capital P wouldn't match "photosynthesis" stored in the database, even though it's obviously the same answer. Then I thought about students who type a trailing full stop out of habit, or leave a space at the end. All of those would fail exact matching even though the student clearly knows the answer. So I added some cleanup steps: convert both the student's answer and the stored correct answer to lowercase, trim any whitespace, and strip punctuation from the ends.

```
FUNCTION evaluateAnswer(studentAnswer, correctAnswer, questionType, feedbackText)
    IF questionType == "mcq" THEN
        // MCQ is straightforward - they picked from fixed options
        IF studentAnswer == correctAnswer THEN
            RETURN {"is_correct": 1, "feedback": "Correct!"}
        ELSE
            RETURN {"is_correct": 0, "feedback": feedbackText}
        ENDIF
    ENDIF

    // short answer - clean up both strings before comparing
    cleanedStudent = normaliseAnswer(studentAnswer)
    cleanedCorrect = normaliseAnswer(correctAnswer)

    IF cleanedStudent == cleanedCorrect THEN
        RETURN {"is_correct": 1, "feedback": "Correct!"}
    ELSE
        RETURN {"is_correct": 0, "feedback": feedbackText}
    ENDIF
ENDFUNCTION

FUNCTION normaliseAnswer(text)
    text = text.toLower()
    text = text.trim()
    // strip punctuation from the ends
    punctuation = ".!?,"
    WHILE LEN(text) > 0 AND text[LEN(text) - 1] IN punctuation
        text = text.substring(0, LEN(text) - 1)
    ENDWHILE
    RETURN text
ENDFUNCTION
```

I know this won't catch everything. If someone types "the process of photosynthesis" when the correct answer is just "photosynthesis", the system marks it wrong. I thought about keyword matching or substring matching, but that would create the opposite problem -- "photo" would match "photosynthesis." For the scope of this project, I'm keeping it simple and making sure question creators write prompts that expect specific, concise answers.

### Session Scoring

When the student finishes all the checkpoints and clicks Continue on the last one, Flask needs to calculate their score. I already designed the query for this in 2.2 -- the `SUM(is_correct)` trick where summing a column of 0s and 1s gives you the count of correct answers.

```
FUNCTION completeSession(sessionId)
    result = DATABASE_QUERY(
        "SELECT COUNT(*) AS total_answered,
                SUM(is_correct) AS correct_count
         FROM answers WHERE session_id = ?",
        sessionId
    )

    totalAnswered = result.total_answered
    correctCount = result.correct_count

    // this should never actually be zero, but better safe
    IF totalAnswered > 0 THEN
        percentage = ROUND((correctCount / totalAnswered) * 100)
    ELSE
        percentage = 0
    ENDIF

    DATABASE_QUERY(
        "UPDATE sessions SET score = ?, total_questions = ?,
         completed = 1, end_time = CURRENT_TIMESTAMP
         WHERE session_id = ?",
        correctCount, totalAnswered, sessionId
    )

    RETURN {"score": correctCount, "total": totalAnswered, "percentage": percentage}
ENDFUNCTION
```

The function stores the raw count (like 5 out of 7) rather than the percentage, so I can display it as either "5/7" or "71%" depending on the page.

### Progress Tracking

The progress page needs to pull together data from across multiple sessions. If a student has watched the same video three times, I want to group those sessions together and show the best score, the latest score, and how many attempts they've made. I use a dictionary keyed by `video_id` to accumulate the sessions as they come back from the database:

```
FUNCTION getProgressData()
    sessions = DATABASE_QUERY(
        "SELECT sessions.score, sessions.total_questions,
                sessions.start_time, videos.title, videos.video_id
         FROM sessions JOIN videos ON sessions.video_id = videos.video_id
         WHERE sessions.completed = 1
         ORDER BY sessions.start_time DESC"
    )

    videoProgress = {}

    FOR EACH session IN sessions
        id = session.video_id
        IF id NOT IN videoProgress THEN
            videoProgress[id] = {
                "title": session.title,
                "attempts": 0,
                "best_percentage": 0,
                "latest_percentage": 0
            }
        ENDIF

        percentage = ROUND((session.score / session.total_questions) * 100)
        videoProgress[id]["attempts"] = videoProgress[id]["attempts"] + 1

        // first one we see is the latest (query is ordered by start_time DESC)
        IF videoProgress[id]["attempts"] == 1 THEN
            videoProgress[id]["latest_percentage"] = percentage
        ENDIF

        IF percentage > videoProgress[id]["best_percentage"] THEN
            videoProgress[id]["best_percentage"] = percentage
        ENDIF
    ENDFOR

    // sort by weakest first so the videos that need work show up at the top
    progressList = SORT(videoProgress, BY "best_percentage", ASCENDING)

    RETURN progressList
ENDFUNCTION
```

I'm not going to hand-code a sorting algorithm for a handful of videos when Python has `sorted()` built in -- in the actual implementation, that last line would just be `sorted()` with a key function. The specification algorithm is the linear search in the checkpoint synchronisation; using built-in tools for everything else is just common sense.

These four algorithms cover the full processing chain: detect a checkpoint, evaluate the answer, score the session, and track progress over time. The next step is formalising the data structures these algorithms work with -- the checkpoint array, the session state, and the progress data.
