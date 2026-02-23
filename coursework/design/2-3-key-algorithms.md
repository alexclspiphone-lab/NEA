## 2.3 Key Algorithms

Those two problems from the end of 2.2 - checkpoint synchronisation and answer checking - turned out to be the core algorithmic challenges for the whole system. Along with session scoring and progress tracking, they make up the four main algorithms I need to design. The checkpoint algorithm is the most important because it IS the active engagement mechanism - it's the bit that actually pauses the video and makes you answer something - so I started there.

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

This had two problems. First, it loops through every single checkpoint on every tick - even ones I've already triggered. With the timer firing twice a second, that's a lot of pointless checking. Second, and this took me a while to spot - I used `==` to compare the current time against the checkpoint timestamp. But the timer checks every 500ms, so if a checkpoint is at exactly 60 seconds, the check might happen at 59.8 and then again at 60.3, skipping 60.0 completely. The checkpoint would never trigger. That was probably the trickiest part to get right.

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

When I stepped back and looked at what I'd actually designed here, I realised it's a linear search - one of the Group A algorithms we covered in class. I'm going through an ordered list of checkpoints one at a time, checking each one in sequence until I find one that needs triggering. The `nextCheckpointIndex` variable is basically a cursor moving through the list. Over the course of a full session, every checkpoint gets checked and triggered in order.

I did think about whether binary search would be better here - we covered it in class and it's faster for large lists because it narrows down by halving rather than checking one at a time. But a typical video has maybe 5 to 10 checkpoints. Linear search on 10 items takes microseconds. Binary search would save maybe 6 comparisons, and at that scale the difference is invisible. Plus, because the video plays in order, I'm always checking checkpoints in order too - there's no jumping around the list. Linear search is simpler to write and basically instant for this size.

A quick note on the pseudocode: I use dot notation like `player.getCurrentTime()` because OCR pseudocode doesn't have built-in syntax for API calls or external libraries. The other procedures this connects to - `showQuestion` for displaying the pop-up and the AJAX handler that sends answers to Flask - I'll implement in Development.

*[Figure 2.3a: Checkpoint Synchronisation Flowchart]*

The flowchart shows one full cycle of the checkpoint loop. It starts at the top with the 500ms timer tick. The first diamond checks whether all checkpoints have already been triggered - if they have, it stops. If not, it gets the current time from the YouTube player and compares it against the next checkpoint's timestamp. If the time hasn't reached the checkpoint, it returns and waits for the next tick. If it has, the video pauses, the question pop-up appears, and the system waits for the student to answer. After the answer is submitted to the server via AJAX, the feedback comes back and the flowchart branches - green path for correct, red path for wrong with the constructive feedback. Both paths lead to the Continue button. The final diamond checks if there are more checkpoints left: if yes, the video resumes and the loop continues; if no, the session completes and the student gets redirected to the summary page.

### Answer Evaluation

This part runs on the server because the correct answer shouldn't be sitting in the browser's JavaScript where a student could find it before answering. For multiple choice, checking is simple - the student clicked one of the fixed options, so the answer either matches or it doesn't. Short-answer questions are where it gets tricky.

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

I know this won't catch everything. If someone types "the process of photosynthesis" when the correct answer is just "photosynthesis", the system marks it wrong. I thought about keyword matching or substring matching, but that would create the opposite problem - "photo" would match "photosynthesis." For the scope of this project, I'm keeping it simple and making sure question creators write prompts that expect specific, concise answers.

### Session Scoring

When the student finishes all the checkpoints and clicks Continue on the last one, Flask needs to calculate their score. I already designed the query for this in 2.2 - the `SUM(is_correct)` trick where summing a column of 0s and 1s gives you the count of correct answers.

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

I'm not going to hand-code a sorting algorithm for a handful of videos when Python has `sorted()` built in - in the actual implementation, that last line would just be `sorted()` with a key function. The specification algorithm is the linear search in the checkpoint synchronisation; using built-in tools for everything else is just common sense.

Those four algorithms cover the core processing chain that Sprints 1-3 are built around: detect a checkpoint, evaluate the answer, score the session, and track progress over time. But as I was writing up my existing solutions analysis in Section 1.3, something kept nagging at me. Every tool I looked at -- Edpuzzle, Nearpod, Playposit -- requires the person creating questions to manually scrub through a video to find the right moments for checkpoints. I'd written it off as just how things work, but then I started wondering: what if the tool could actually help with that? If a video has captions, the transcript is basically a text version of everything the speaker says. Could I analyse that text to figure out where the important, information-dense moments are and suggest those as checkpoint locations?

That question led me to design four more algorithms for a planned Sprint 4. They're more experimental than the first four -- I haven't implemented them yet, and some of the parameters will need tuning during development -- but the logic is worked out enough to pseudocode.

### Transcript Analysis via Sliding Window

The idea here is to take the full transcript of a YouTube video and work out which sections are the most content-dense, where topic changes happen, and then suggest a set of checkpoint timestamps ranked by how useful they'd probably be for questions.

My first thought was just to count words per segment and put checkpoints wherever there are the most words. But that's not really what "dense" means -- a segment could have loads of words but they're all filler ("so basically what I'm saying is that..."). What I actually care about is vocabulary diversity: sections where the speaker is introducing lots of different terms are probably covering actual content rather than just waffling.

The algorithm works in four stages. First I normalise the raw transcript, then I slide a window across it to calculate density scores, then I look for topic boundaries where the vocabulary shifts, and finally I rank everything and pick the best candidates with spacing constraints so they don't all cluster in one spot.

YouTube's transcript comes back as a list of segments, each with some text, a start time, and a duration. I need to clean these up and add some useful metadata before I can do anything with them.

```
FUNCTION normaliseTranscript(rawTranscript)
    segments = []
    FOR EACH segment IN rawTranscript
        cleaned = {
            "text": segment.text.toLower().trim(),
            "start_seconds": INT(segment.start),
            "duration": segment.duration,
            "word_count": LEN(segment.text.split(" ")),
            "unique_words": SET(segment.text.toLower().split(" "))
        }
        segments.APPEND(cleaned)
    ENDFOR
    RETURN segments
ENDFUNCTION
```

Converting to lowercase and trimming whitespace is the same normalisation idea from the answer evaluation algorithm -- I keep finding myself doing this cleanup step everywhere. The `unique_words` set is what I'll use for density calculations next.

This is where it gets interesting. I use a sliding window -- basically a fixed-size frame that moves across the transcript one segment at a time. For each position of the window, I calculate how many unique words there are compared to the total word count. A high ratio means diverse vocabulary, which I'm treating as a signal for content-dense material.

```
FUNCTION calculateDensityWindows(segments, windowSize)
    // windowSize defaults to 5
    windows = []

    FOR i FROM 0 TO LEN(segments) - windowSize
        // gather all words across this window's segments
        totalWords = 0
        uniqueWords = SET()

        FOR j FROM i TO i + windowSize - 1
            totalWords = totalWords + segments[j].word_count
            uniqueWords = uniqueWords.UNION(segments[j].unique_words)
        ENDFOR

        // density = unique words / total words
        // higher ratio = more diverse vocabulary = likely more content
        IF totalWords > 0 THEN
            density = LEN(uniqueWords) / totalWords
        ELSE
            density = 0
        ENDIF

        window = {
            "start_idx": i,
            "end_idx": i + windowSize,
            "timestamp": segments[i].start_seconds,
            "density": density
        }
        windows.APPEND(window)
    ENDFOR

    RETURN windows
ENDFUNCTION
```

The window size of 5 is a starting guess. Each transcript segment is typically 2-4 seconds of speech, so 5 segments covers roughly 10-20 seconds of video -- what I'd think of as a "concept chunk." Small enough to pick up on specific topics, large enough to smooth out random noise from a single short sentence. I'll definitely need to test different values (3, 5, 7) during development and see which gives the most useful suggestions.

I noticed this is essentially the same idea as a moving average from maths -- we covered moving averages in our statistics unit, where you slide a window across time-series data to smooth out fluctuations. Here instead of averaging prices or temperatures, I'm averaging vocabulary density across transcript segments.

Density tells me which parts are content-rich, but it doesn't tell me where one topic ends and another begins. For that, I compare the vocabulary in consecutive windows. If a window suddenly has a load of words that weren't in the previous window, that's probably a topic change.

```
FUNCTION detectTopicBoundaries(segments, windows, shiftThreshold)
    // shiftThreshold defaults to 0.3
    boundaries = []

    FOR i FROM 1 TO LEN(windows) - 1
        prevWindow = windows[i - 1]
        currWindow = windows[i]

        // collect unique words for each window
        prevWords = SET()
        currWords = SET()

        FOR j FROM prevWindow.start_idx TO prevWindow.end_idx - 1
            prevWords = prevWords.UNION(segments[j].unique_words)
        ENDFOR

        FOR j FROM currWindow.start_idx TO currWindow.end_idx - 1
            currWords = currWords.UNION(segments[j].unique_words)
        ENDFOR

        // how many words in the current window are NEW?
        newWords = currWords.DIFFERENCE(prevWords)
        IF LEN(currWords) > 0 THEN
            shiftScore = LEN(newWords) / LEN(currWords)
        ELSE
            shiftScore = 0
        ENDIF

        // if more than 30% of the vocabulary is new, mark as boundary
        IF shiftScore >= shiftThreshold THEN
            boundary = {
                "timestamp": currWindow.timestamp,
                "shift_score": shiftScore
            }
            boundaries.APPEND(boundary)
        ENDIF
    ENDFOR

    RETURN boundaries
ENDFUNCTION
```

The 0.3 threshold means "if 30% or more of the words in this window are completely new compared to the previous window, that's probably a topic shift." I picked 30% as a starting point -- too low and it would flag every other sentence as a boundary, too high and it would only catch massive topic jumps. Like the window size, this is something I'll tune during development.

The set difference operation here is something we covered in class -- `currWords.DIFFERENCE(prevWords)` gives me only the elements that are in `currWords` but not in `prevWords`. It's the same set theory from our data structures unit, just applied to words instead of numbers. I was actually pleased when I realised I could use it here because it made the "how different are these two windows?" question really clean to answer.

Now I've got density scores for every window position and a list of topic boundaries. The final step is to combine these into a ranked list of checkpoint suggestions, making sure they're spread out across the video rather than all bunched together.

```
FUNCTION rankCheckpointSuggestions(windows, boundaries, minSpacing, maxSuggestions)
    // minSpacing defaults to 60 seconds, maxSuggestions to 8
    candidates = []

    FOR EACH window IN windows
        score = window.density

        // bonus points if this window is near a topic boundary
        FOR EACH boundary IN boundaries
            IF ABS(window.timestamp - boundary.timestamp) <= 10 THEN
                score = score + boundary.shift_score * 0.5
            ENDIF
        ENDFOR

        candidate = {
            "timestamp": window.timestamp,
            "confidence": score
        }
        candidates.APPEND(candidate)
    ENDFOR

    // sort by confidence, highest first
    candidates = SORT(candidates, BY "confidence", DESCENDING)

    // greedy selection: pick the best, skip anything too close to it
    suggestions = []
    FOR EACH candidate IN candidates
        tooClose = FALSE
        FOR EACH selected IN suggestions
            IF ABS(candidate.timestamp - selected.timestamp) < minSpacing THEN
                tooClose = TRUE
                BREAK
            ENDIF
        ENDFOR

        IF NOT tooClose THEN
            suggestions.APPEND(candidate)
        ENDIF

        IF LEN(suggestions) >= maxSuggestions THEN
            BREAK
        ENDIF
    ENDFOR

    // re-sort chronologically for display
    suggestions = SORT(suggestions, BY "timestamp", ASCENDING)

    RETURN suggestions
ENDFUNCTION
```

The greedy selection bit is the part I'm most unsure about, but I think it works. The idea is: take the highest-scored candidate first, then skip over any other candidates within 60 seconds of it, then take the next best remaining one, and so on. This prevents the algorithm from suggesting five checkpoints all within the same two-minute stretch just because that section happened to be dense. I want suggestions spread across the whole video.

I called it "greedy" because it always picks the locally best option without looking ahead -- which is a concept from our algorithms unit. A truly optimal solution would consider every possible combination of spaced-apart checkpoints and pick the one with the highest total score. But for 8 suggestions from maybe 50 candidates, the greedy approach should be close enough, and it's much simpler to implement.

The minimum spacing of 60 seconds is another tunable parameter. For a 10-minute video with 8 suggestions, that means roughly one suggestion per minute, which feels about right. For longer videos I might want to increase it.

*[Figure 2.3b: Transcript Analysis Flowchart]*

The flowchart traces the full pipeline from raw transcript to final suggestions. It starts with the YouTube transcript being fetched (with an early exit diamond: "transcript available?" -- if no, return empty list and fall back to manual mode). If yes, the segments flow into the normalisation step, then into the sliding window loop which produces density scores. Those feed into the boundary detection loop. Both outputs converge at the ranking step, which sorts by confidence, applies greedy spacing, and produces the final suggestion list sorted chronologically for display.

**Limitations I'm aware of**

This whole approach assumes English-language videos with decent captions. Auto-generated captions can be pretty rough -- I've seen "supply and demand" transcribed as "supplying demand" which would throw off the vocabulary analysis. I also know this won't work well for very short videos (under about 3 minutes) because there aren't enough segments for the sliding window to be meaningful. And for a 90-minute lecture, 8 suggestions might not be enough. These are all things I'd want to test and document honestly in development. If the transcript isn't available at all -- some videos just don't have captions -- the system falls back to fully manual checkpoint creation, which is the existing functionality from Sprints 1-3. The suggestions are a helper, not a requirement.

### Binary Search for Preparation Window

The checkpoint synchronisation algorithm above is the specification algorithm -- it handles triggering checkpoints using linear search, and it works well for that. But I started thinking about a different problem: could I show students a "question approaching" indicator a few seconds before a checkpoint hits, so they have time to mentally prepare instead of being caught off-guard?

To do that, I need to repeatedly answer the question "what's the next checkpoint ahead of where the video is right now?" every 500ms. The linear search handles triggering just fine because it walks through checkpoints in order, but for this lookahead problem, binary search is a better fit. The checkpoints are already sorted by timestamp (I established that in 2.1), so binary search can find the next upcoming one in O(log n) time by halving the search space each step.

Honestly, with 5-10 checkpoints, the performance difference between linear and binary search is basically nothing. Linear would check maybe 5 items, binary would check 3. Both take microseconds. But binary search is cleaner for this specific task -- "find the first item greater than or equal to a value in a sorted list" -- and it's exactly the kind of thing we practised in class. Plus it keeps the two algorithms separate: linear search for triggering (sequential, one-at-a-time), binary search for lookahead (finding a position in a sorted list). That also gives me a Group B specification algorithm alongside the Group A linear search.

```
FUNCTION findNextCheckpointBinary(checkpoints, currentTime)
    IF LEN(checkpoints) == 0 THEN
        RETURN null
    ENDIF

    left = 0
    right = LEN(checkpoints) - 1
    result = null

    // find the first checkpoint at or after currentTime
    WHILE left <= right
        mid = (left + right) DIV 2

        IF checkpoints[mid].timestamp_seconds >= currentTime THEN
            // this one's ahead of us -- could be it, but check left half
            result = checkpoints[mid]
            right = mid - 1
        ELSE
            // this one's behind us, search right half
            left = mid + 1
        ENDIF
    ENDWHILE

    RETURN result
ENDFUNCTION

FUNCTION checkPreparationWindow(nextCheckpoint, currentTime, warningWindow)
    // warningWindow defaults to 10 seconds
    IF nextCheckpoint == null THEN
        RETURN FALSE
    ENDIF

    timeUntil = nextCheckpoint.timestamp_seconds - currentTime

    IF timeUntil <= warningWindow AND timeUntil > 0 THEN
        RETURN TRUE
    ELSE
        RETURN FALSE
    ENDIF
ENDFUNCTION
```

The binary search here is the standard textbook version we covered in class, adapted slightly. Instead of searching for an exact match, I'm searching for the leftmost element that's greater than or equal to `currentTime`. Each iteration either narrows to the right half (current checkpoint is behind us) or narrows to the left half while saving the current one as a candidate (it's ahead, but there might be a closer one). When the loop ends, `result` holds the nearest upcoming checkpoint, or null if we've passed them all.

The preparation window check is simple: if the next checkpoint is within 10 seconds, return true. The 10-second window is a guess -- enough time to read a "question coming up" message and refocus, but not so much that the indicator is showing constantly.

**Integration with the existing checkpoint loop**

Both algorithms run in the same 500ms polling loop, but they do different jobs. Here's how they fit together:

```
PROCEDURE checkForCheckpoint()
    // --- EXISTING: linear search for checkpoint triggering ---
    IF nextCheckpointIndex >= LEN(checkpoints) THEN
        RETURN
    ENDIF

    currentTime = player.getCurrentTime()
    nextCheckpoint = checkpoints[nextCheckpointIndex]

    IF currentTime >= nextCheckpoint.timestamp_seconds THEN
        player.pauseVideo()
        showQuestion(nextCheckpoint)
        nextCheckpointIndex = nextCheckpointIndex + 1
    ENDIF

    // --- NEW: binary search for preparation window ---
    upcoming = findNextCheckpointBinary(checkpoints, currentTime)
    inWarning = checkPreparationWindow(upcoming, currentTime, 10)

    IF inWarning THEN
        showPreparationIndicator(upcoming)
    ELSE
        hidePreparationIndicator()
    ENDIF
ENDPROCEDURE
```

The linear search (top half) still handles checkpoint triggering exactly as before -- `nextCheckpointIndex` walks forward one at a time. The binary search (bottom half) separately looks ahead to find the nearest upcoming checkpoint for the preparation indicator. They don't interfere with each other. I could have used linear search for the lookahead too, but binary search felt like the right tool for "find a position in a sorted list," and it gives me a second specification algorithm to demonstrate.

### Keyword Extraction for Preparation Window

If I'm going to show a "question approaching" indicator, it would be useful to include a few keywords from what the video is about to cover -- something like "coming up: supply, demand, equilibrium" so the student knows what to focus on. For that, I need to pull keywords from the transcript segments near the upcoming checkpoint.

My first instinct was to look into something called TF-IDF, which apparently weights words by how rare they are across a whole document. But after reading about it, it felt like it was designed for comparing documents in a search engine, not pulling keywords from a 20-second clip. For my purposes, simple frequency counting should work: count how often each word appears in the segments near the checkpoint, ignore common words like "the" and "is," and take the top 3.

```
FUNCTION extractKeywords(transcriptSegments, timestamp, topN)
    // topN defaults to 3
    // grab segments within 15 seconds either side of the timestamp
    nearbyText = ""
    FOR EACH segment IN transcriptSegments
        IF ABS(segment.start_seconds - timestamp) <= 15 THEN
            nearbyText = nearbyText + " " + segment.text
        ENDIF
    ENDFOR

    // split into words, count frequencies
    words = nearbyText.toLower().split(" ")
    stopwords = {"the", "a", "an", "is", "it", "in", "on", "at", "to",
                 "and", "or", "of", "for", "so", "but", "this", "that",
                 "with", "you", "we", "they", "are", "was", "be", "have",
                 "do", "its", "can", "will", "just", "not", "what", "how"}

    frequency = {}
    FOR EACH word IN words
        IF word NOT IN stopwords AND LEN(word) > 2 THEN
            IF word IN frequency THEN
                frequency[word] = frequency[word] + 1
            ELSE
                frequency[word] = 1
            ENDIF
        ENDIF
    ENDFOR

    // sort by frequency descending, take top N
    sorted = SORT(frequency, BY value, DESCENDING)
    keywords = []
    FOR i FROM 0 TO MIN(topN, LEN(sorted)) - 1
        keywords.APPEND(sorted[i].key)
    ENDFOR

    RETURN keywords
ENDFUNCTION
```

This is honestly the simplest algorithm in the section -- it's just counting words and sorting. The stopwords list is something I put together from the most common English words; in Python I'd probably use a proper stopwords list from a library, but for the pseudocode the idea is the same. The `LEN(word) > 2` filter catches any leftover single letters or two-letter words that slipped through.

I'm reusing the same transcript data that the sliding window algorithm already fetched and normalised, so there's no extra API call here. The ±15 second window around the checkpoint timestamp should capture the content the question is likely about without pulling in too much surrounding material.

### Transcript-Inferred Hints

This was one of those ideas that came from staring at two features I'd already planned and realising they could connect. In Sprint 2, I added multi-stage feedback: when a student gets a question wrong, they see immediate feedback, then a hint if they try again, then a worked example. The hint is written by whoever creates the question. But if I already have the transcript data from the suggestion algorithm, I could also offer a "review what the video said" option that pulls the relevant transcript segment around that checkpoint.

It wouldn't replace the manually-written hint -- that's still probably more targeted because the question creator knows exactly what concept they're testing. But the transcript context gives the student a different kind of support: re-reading what the speaker actually said in their own words around the timestamp where the question was placed. Sometimes hearing the same idea phrased differently is what makes it click.

```
FUNCTION getTranscriptHint(transcriptSegments, checkpointTimestamp, contextWindow)
    // contextWindow defaults to 15 seconds
    relevantText = []

    FOR EACH segment IN transcriptSegments
        IF ABS(segment.start_seconds - checkpointTimestamp) <= contextWindow THEN
            relevantText.APPEND(segment.text)
        ENDIF
    ENDFOR

    IF LEN(relevantText) == 0 THEN
        RETURN null
    ENDIF

    // join segments into a readable paragraph
    hint = JOIN(relevantText, " ")
    RETURN hint
ENDFUNCTION
```

The ±15 second window is the same as the keyword extraction -- it captures what the video was saying around the point where the question was placed. If the transcript isn't available (either the video has no captions or the transcript fetch failed earlier), this function returns null and the system just skips the transcript hint step. The manually-written hint still shows up regardless.

Where this fits in the existing multi-stage feedback flow: immediate feedback first, then the question creator's hint, then this transcript context as an optional extra step ("Here's what the video said about this"), then the worked example. I'm not 100% sure yet whether the transcript context should come before or after the manually-written hint -- that's something I'd want to test with actual students during development to see which ordering feels more helpful.

### How these connect

Looking back at all eight algorithms, the thing that surprised me is how much the Sprint 4 ones reuse from the first four. The answer normalisation (lowercase, trim, strip punctuation) shows up again in transcript normalisation. The sorted-checkpoint assumption that makes linear search work is the same assumption that enables binary search. The dictionary-based counting from progress tracking is basically the same pattern as keyword frequency counting. Even the set operations from class that I used mentally when thinking about data structures turn up explicitly in the topic boundary detection. It's the same toolkit applied to a harder problem -- which I think is how it's supposed to work.

The next step is formalising the data structures these algorithms work with -- the checkpoint array, the session state, the progress data, and now also the transcript segments and suggestion objects.
