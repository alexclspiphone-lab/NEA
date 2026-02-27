## Sprint 3: UI Modernisation, CRUD Completion, and Anti-Gaming

Sprint 3 came from a second round of stakeholder interviews. Seven out of nine rated the UI at 5/10 or below. Mrs Patterson identified that students could skip ahead and game the checkpoints. Mr Chen called the lack of edit/delete an "adoption blocker." So this sprint had three goals: visual overhaul, complete CRUD, and anti-gaming measures.

I split it into six stages, though the interesting technical work is really concentrated in Stages 2-4. The UI and messaging stages were important for the user experience but aren't where the computational substance lives.

---

### Stage 1: UI Modernisation

Stage 1 was a visual overhaul. The Sprint 1/2 UI was functional but plain -- white background, default fonts, green buttons. Looking at tools like Khan Academy and Quizlet, they all use blue as their primary colour, which apparently signals trust. I set up CSS custom properties so every colour, spacing value, and shadow is defined in one place -- changing `--primary` updates the entire app. The card-based layout uses CSS grid with `minmax(320px, 1fr)` for automatic responsive wrapping, and modals got backdrop blur and fade-in animations.

The key design decision was replacing red with purple for low-score badges. Mia said "red badge = failure, not learning" and Jordan said "if the tool makes me feel stupid, I'm closing it immediately." So the lowest band uses purple with the label "Building Understanding" instead of the old red "Needs Work."

The CSS went from roughly 200 lines to over 1000. Not computationally substantial -- the interesting work in Sprint 3 is in the next stages.

[Screenshot: Home page before Sprint 3 - plain green-and-white design with flat list of videos]

[Screenshot: Home page after Sprint 3 - blue trust palette, card grid layout, YouTube thumbnails, hover effects]

[Screenshot: Watch page modal with backdrop blur and fade-in animation]

[Screenshot: Responsive layout on mobile (375px width) showing single-column cards]

---

### Stage 2: Edit Questions

Mr Chen's feedback was really clear: "The moment I spot a typo... I can't fix it." In Sprints 1 and 2 I only had CREATE and READ -- no UPDATE or DELETE. This meant the system was technically missing half of CRUD. The questions table already supported all the fields I needed from Design 2.2. The missing piece was a route and template for editing.

I created a new route at `/edit-question/<question_id>` that handles both GET (show the form pre-filled) and POST (validate and update). The pattern is almost identical to the `/create/<video_id>` route from Sprint 1, but with two key differences: it fetches existing data to pre-populate the form, and it uses an UPDATE query instead of INSERT.

I thought about extracting the validation into a shared function to avoid repeating myself, but decided against it. The two routes are similar but not identical (create inserts, edit updates), and having the validation code right there in each route makes it easier to follow. If I had ten routes that all needed the same validation, I'd refactor -- but for two routes, the duplication is fine.

The UPDATE query was new for this project -- up until this point I'd only used INSERT, SELECT, and the PRAGMA statement:

```python
# All good -- update the question in the database
cursor.execute('''
    UPDATE questions
    SET timestamp_seconds = ?, question_text = ?, correct_answer = ?,
        feedback_text = ?, hint_text = ?, worked_example = ?,
        question_type = ?, options = ?
    WHERE question_id = ?
''', (timestamp_seconds, question_text, correct_answer, feedback_text,
      hint_text, worked_example, question_type, options, question_id))
conn.commit()
```

The `WHERE question_id = ?` is critical -- without it, the UPDATE would change every single question in the table. Parameterised queries prevent SQL injection here just like they do with INSERT.

The edit template mirrors the create form but pre-fills each field with the existing question data, using `form_data if form_data else question` so validation errors preserve the student's edits rather than reverting to the database values.

On the create page, each question now has Edit and Delete buttons alongside it.

[Screenshot: The create page showing the questions list with Edit and Delete buttons alongside each question]

[Screenshot: The edit question form pre-filled with existing question data]

---

### Stage 3: Delete Routes and CASCADE Ordering

This was closely connected to Stage 2 -- completing the CRUD cycle with DELETE operations for both questions and videos. When I designed the database back in 2.2, I'd actually written that I didn't need delete functionality, so I hadn't thought through what happens to related records when you remove something. Mr Chen's feedback changed that -- and once I started implementing delete, I had to properly deal with all the foreign key chains I'd set up but never tested in this direction. The fact that I'm now adding operations I explicitly said I wouldn't need in the Design is worth noting -- it shows how stakeholder feedback during development can push you beyond your original scope.

#### Deleting a Question

Deleting a single question is straightforward, but I had to think about what happens to answers that reference it. The answers table has a foreign key `question_id` pointing at the questions table, so if I delete a question without deleting its answers first, SQLite would either block the delete (if foreign keys are enforced) or leave orphaned records.

```python
@app.route('/delete-question/<int:question_id>', methods=['POST'])
def delete_question(question_id):
    conn = get_db()
    cursor = conn.cursor()

    # Need the video_id for the redirect before we delete the question
    cursor.execute('SELECT video_id FROM questions WHERE question_id = ?', (question_id,))
    question = cursor.fetchone()

    if not question:
        conn.close()
        return 'Question not found', 404

    video_id = question['video_id']

    # Delete any answers first (foreign key constraint would block otherwise)
    cursor.execute('DELETE FROM answers WHERE question_id = ?', (question_id,))

    # Now delete the question itself
    cursor.execute('DELETE FROM questions WHERE question_id = ?', (question_id,))
    conn.commit()
    conn.close()

    return redirect(url_for('create', video_id=video_id))
```

The route is POST-only -- no GET endpoint. If delete were a GET request, then a browser refreshing the page, or a web crawler following links, could accidentally trigger a deletion. Each delete button has a `confirm()` dialog -- standard browser API, nothing fancy, but it prevents accidental clicks. Mrs Patterson specifically asked for this.

#### Deleting a Video (Full Cascade)

Deleting a video is more complex because of the foreign key chain. A video has questions, which have answers. A video also has sessions, which also have answers. So the cascade path splits two ways:

```
video -> questions -> answers (via question_id)
video -> sessions -> answers (via session_id)
```

I have to delete answers BEFORE questions and sessions, and questions and sessions BEFORE the video. Here's the full cascade:

```python
@app.route('/delete-video/<int:video_id>', methods=['POST'])
def delete_video(video_id):
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute('SELECT * FROM videos WHERE video_id = ?', (video_id,))
    video = cursor.fetchone()

    if not video:
        conn.close()
        return 'Video not found', 404

    # Get all question IDs for this video
    cursor.execute('SELECT question_id FROM questions WHERE video_id = ?', (video_id,))
    question_ids = [row['question_id'] for row in cursor.fetchall()]

    # Delete all answers for these questions
    for qid in question_ids:
        cursor.execute('DELETE FROM answers WHERE question_id = ?', (qid,))

    # Get all session IDs for this video
    cursor.execute('SELECT session_id FROM sessions WHERE video_id = ?', (video_id,))
    session_ids = [row['session_id'] for row in cursor.fetchall()]

    # Delete all answers for these sessions
    for sid in session_ids:
        cursor.execute('DELETE FROM answers WHERE session_id = ?', (sid,))

    # Now delete sessions
    cursor.execute('DELETE FROM sessions WHERE video_id = ?', (video_id,))

    # Now delete questions
    cursor.execute('DELETE FROM questions WHERE video_id = ?', (video_id,))

    # Finally delete the video itself
    cursor.execute('DELETE FROM videos WHERE video_id = ?', (video_id,))

    conn.commit()
    conn.close()

    return redirect(url_for('home'))
```

I know I could have defined `ON DELETE CASCADE` in the schema and just deleted the video, letting SQLite handle the rest. But back in Stage 1 of Sprint 1, I found that SQLite's CASCADE behaviour isn't always reliable -- it depends on `PRAGMA foreign_keys = ON` being set for every connection, and if one connection misses it, you get orphaned records. Being explicit about the delete order is more code, but it's predictable.

To trace through what this does: say I want to delete a video that has 2 questions, 2 sessions, and a total of 6 answers across them. First, I find all question IDs for this video (2 questions). For each one, I delete any answers that reference it. Then I find all session IDs (2 sessions) and delete any answers referencing those. That's the answers layer cleared.

Now I can safely delete the sessions (nothing references them anymore), then the questions, then finally the video itself. If I tried to delete the video first, the foreign key constraint would block it because questions and sessions still point to it. It's like peeling an onion from the outside in -- you remove the outermost dependencies first.

For a typical video with 5 questions and 3 sessions, that's about 8 DELETE queries for the answers (one per question and session), plus 3 more for sessions, questions, and the video. Not something I need to worry about performance-wise.

The confirmation message explicitly says "all its questions and sessions" so the user knows what they're losing before confirming.

[Screenshot: Home page with Delete button visible on each video card]

[Screenshot: Browser confirmation dialog asking "Delete this video and all its questions and sessions?"]

---

### Stage 4: Anti-Gaming Measures

This was the most algorithmically interesting stage. Mrs Patterson pointed out that "students can skip ahead in the video, trigger all checkpoints in 90 seconds, guess answers to get worked examples." Tyler admitted he'd "read the hint and immediately look at the worked example rather than trying." Jordan said "just guess -- worst case you get it wrong and it shows the answer."

I implemented four anti-gaming measures.

#### Fisher-Yates Shuffle for MCQ Options

The biggest issue with MCQ questions was that the options always appeared in the same order. If a student watched the same video twice, they could just memorise "it's always option B" without understanding why. I needed to randomise the option order on every page load.

We'd covered the Fisher-Yates shuffle in class as one of the standard algorithms, and I realised this was a perfect chance to actually use it on a real problem instead of just a textbook exercise. Python has `random.shuffle()` which does the same thing, but I wanted to implement it myself -- partly because I'd never had a genuine reason to use Fisher-Yates before, and partly because implementing the algorithm shows I understand how shuffling actually works rather than just calling a library function.

This wasn't in my original Design 2.3 -- I hadn't thought about MCQ option order back then because the memorisation problem only came up when stakeholders actually used the tool after Sprint 2. The pseudocode from 2.3 handles checkpoint synchronisation, and the shuffle slots in just before the data gets sent to the browser.

Here's my pseudocode alongside the actual Python:

**Pseudocode (Design 2.3 pattern):**
```
FOR i FROM length - 1 DOWN TO 1:
    j = RANDOM INTEGER FROM 0 TO i (inclusive)
    SWAP array[i] WITH array[j]
```

**Actual Python:**
```python
# Fisher-Yates shuffle -- randomise option order on every page load
for i in range(len(options) - 1, 0, -1):
    j = random.randint(0, i)
    options[i], options[j] = options[j], options[i]
```

The algorithm iterates backwards from the last element to the second element. At each step, it picks a random index from 0 to `i` (inclusive) and swaps. I actually looked into why this particular approach gives a uniform distribution -- where every possible ordering is equally likely. It's because at each step, every remaining element has an equal probability of being placed in position `i`. I read that if you just swap each element with any random position (not just the remaining ones), some orderings end up more likely than others, which I wouldn't have guessed.

The time complexity is O(n) where n is the number of options -- one pass through the array, one swap per iteration. For MCQ questions with 4-5 options, that's 3-4 swaps, trivially fast. But the algorithm scales to any list size.

The shuffle also involves some string manipulation -- the MCQ options are stored as a comma-separated string in the database, so I split them into a list, shuffle the list, then join them back. The `[o.strip() for o in checkpoint['options'].split(',')]` handles any whitespace around the commas.

I put the shuffle in the server-side `/api/checkpoints/` endpoint rather than in JavaScript because it was simpler to modify the data before sending it:

```python
for checkpoint in checkpoints_list:
    # Remove correct_answer from the response
    del checkpoint['correct_answer']

    # Shuffle MCQ options using Fisher-Yates
    if checkpoint['question_type'] == 'mcq' and checkpoint['options']:
        options = [o.strip() for o in checkpoint['options'].split(',')]

        # Fisher-Yates shuffle
        for i in range(len(options) - 1, 0, -1):
            j = random.randint(0, i)
            options[i], options[j] = options[j], options[i]

        checkpoint['options'] = ','.join(options)
```

Notice I also `del checkpoint['correct_answer']` from the response. In Sprint 2, the correct answer was included in the checkpoint data so the worked-example flow could display it. But that meant a student could open the browser console, look at the JavaScript checkpoint array, and find the answer before even trying. Now the correct answer is only returned by `/api/submit-answer` after the student has submitted a wrong answer twice. The actual checking still happens server-side, so they can't fake a correct submission.

#### Skip-Ahead Prevention

The second anti-gaming measure stops students from dragging the YouTube progress bar past the next checkpoint. I added this to the `checkForCheckpoint()` function in `player.js` -- the same linear search algorithm from Design 2.3 that fires every 500ms:

```javascript
// Anti-gaming measure: prevent skip-ahead
const maxAllowed = checkpoints[nextCheckpointIndex].timestamp_seconds;
if (currentTime > maxAllowed + 2) {  // 2-second grace period
    player.seekTo(maxAllowed - 1, true);
    return;
}
```

The 2-second grace period was important. My first version used `maxAllowed + 0` (no buffer), but this caused false positives -- when the video was buffering or the YouTube player was adjusting its internal time, it would sometimes report a time a second or two ahead of where it actually was. Students were getting snapped back even when they weren't trying to skip. Adding a 2-second buffer fixed this.

I also seek to `maxAllowed - 1` rather than exactly `maxAllowed` because seeking to the exact checkpoint timestamp would immediately trigger the checkpoint detection on the next 500ms tick. Seeking one second earlier gives the student a moment to see the video resume before hitting the checkpoint naturally.

#### Minimum Answer Time

Tyler's strategy of just clicking through quickly was easy to counter. I added a 2-second delay before the submit button becomes active:

```javascript
// Anti-gaming measure: disable submit button for 2 seconds
const submitBtn = document.getElementById('submit-answer-btn');
submitBtn.disabled = true;
submitBtn.textContent = 'Wait...';

setTimeout(() => {
    submitBtn.disabled = false;
    submitBtn.textContent = 'Submit Answer';
}, 2000);
```

The button text changes to "Wait..." while disabled, so the student knows it's intentional. The CSS greys it out so it's visually obvious. Two seconds might not sound like much, but it's enough to force someone to actually read the question text. I considered longer delays (5 seconds, 10 seconds) but that felt punishing for students who genuinely read quickly.

#### Correct Answer Hidden from Browser

As described above with the `del checkpoint['correct_answer']`, the correct answer is no longer in the initial checkpoint data. This was one of those changes where the code is a single line but the reasoning behind it matters -- it closes the easiest cheating route (opening DevTools and reading the answer) without affecting any legitimate use of the tool.

[Screenshot: Submit button showing "Wait..." with greyed-out disabled styling]

[Screenshot: Browser console showing the checkpoint data with correct_answer removed from the JSON response]

---

### Stage 5: Onboarding

Mia said she'd "abandon immediately without guidance" and Ms Johnson said "if I have to spend 30 minutes in training, it's dead in the water." So the onboarding had to be quick.

I built the modal in JavaScript rather than HTML because it needs to appear on every page but only once. `localStorage.getItem('hasSeenOnboarding')` checks whether the user has seen it before -- if not, the modal is created dynamically with `document.createElement`, appended to the DOM, and dismissed on button click (which sets the localStorage flag). It's per-browser since there's no authentication, which means clearing data or using a different browser will show it again -- a known limitation.

The question creation form also has CSS-only tooltips on the hint and worked example fields, using the `::after` pseudo-element with `attr(data-tooltip)` to pull tooltip text from HTML attributes. No JavaScript needed.

[Screenshot: The onboarding modal showing the 3-step walkthrough on first visit]

[Screenshot: Tooltip appearing on hover over the "?" next to the Hint field label]

---

### Stage 6: Supportive Messages

This stage was about reframing how the tool communicates performance. The old badges from Sprint 1 were "Strong" (green), "Getting There" (orange), and "Needs Work" (red). Four out of nine stakeholders said this felt punitive.

I replaced red with purple for the lowest band, using the label "Building Understanding" instead of "Needs Work." Purple doesn't carry the same negative connotation as red. The threshold for "Well Understood" is 80% (up from 70% for the old "Strong" badge) because 70% felt too easy.

The summary page shows score-dependent encouragement -- from "Perfect score!" at 100% down to "You're making a start!" below 50%. Every message acknowledges effort and suggests a next step. Jordan's feedback was "no judgment -- if the tool makes me feel stupid, I'm closing it immediately." So every message is framed as the beginning of a journey rather than a failure.

The trajectory display compares the latest and previous session percentages. If the latest is higher, it shows "Improved by X%!" in green. If lower, a supportive "Keep practicing" message. This required extending `get_progress_data()` to track the second-most-recent session for each video (the `previous_percentage` field I mentioned in 3.7).

[Screenshot: Progress page showing purple "Building Understanding" badge and trajectory indicator with green "Improved by 20%!" text]

[Screenshot: Summary page showing encouraging message for a 60% score]

---

### Problems I Hit

**Bug: `previous_percentage` not being set in the Python**

This was genuinely embarrassing. I built the trajectory display in the progress template using `video.previous_percentage`, wrote the CSS for the green improvement indicator, and loaded the page... and got a Jinja2 `UndefinedError`. I'd added the template code referencing `previous_percentage` but completely forgot to actually set it in `get_progress_data()`.

The fix was adding another field to the `video_progress` dictionary and recording the percentage when we encounter the second session for each video:

```python
# In get_progress_data(), inside the session loop:
if video_progress[video_id]['attempts'] == 2:
    video_progress[video_id]['previous_percentage'] = percentage
```

And initialising it as 0 in the dictionary setup. This took me about 15 minutes to notice because the error message pointed at the template, not at the Python -- I initially thought my Jinja2 syntax was wrong.

**Bug: Skip-ahead snapping with no grace period**

As described in Stage 4, my first version of the skip-ahead prevention used `currentTime > maxAllowed` with no buffer. YouTube's internal time reporting wobbles slightly during buffering, causing students who were watching normally to occasionally get their video snapped back. The 2-second grace period fixed it.

**Bug: Cascade delete missing session answers**

My first version of `delete_video` only deleted answers by `question_id`, not by `session_id`. This meant that if a student had completed a session, answers linked through `session_id` wouldn't get cleaned up. I found this by deleting a video that had completed sessions, then checking the database directly with `SELECT * FROM answers` -- there were orphaned answer rows pointing at sessions that no longer existed. I added the second loop that deletes answers by `session_id` too, covering both foreign key paths.

---

### Testing

I tested Sprint 3 against both the original test plan from Design 2.6 and new scenarios for the added features:

| Test ID | Description | Test Data | Expected Outcome | Actual Outcome | Data Type | SC Ref | Result |
|---------|-------------|-----------|-------------------|----------------|-----------|--------|--------|
| T35 | Edit a question and verify changes saved | Changed question text from "What is GDP?" to "Explain what GDP measures" and timestamp from 45 to 60 | Database reflects new text and timestamp, create page shows updated question | Refreshed create page showed new text. Checked DB with SQLite browser -- both fields updated correctly | Normal | SC10 | Pass |
| T36 | Edit with invalid data (empty required field) | Cleared the question_text field on an existing question and submitted | Validation error shown, form re-rendered with other fields preserved | Error message "Question text is required" appeared. Other fields (timestamp, answer, feedback) kept their values | Erroneous | SC10 | Pass |
| T37 | Delete a question | Clicked Delete on a question with 2 existing answers, confirmed dialog | Question and its answers removed from database | Question disappeared from create page. Checked answers table -- both answer rows gone. No orphaned records | Normal | SC10 | Pass |
| T38 | Delete a video with cascade | Deleted video with 3 questions, 2 sessions, 6 answers | All related records removed -- no orphaned rows in any table | Initially failed -- orphaned session-linked answers remained. After fixing the cascade bug (adding session_id loop), all records cleaned up correctly | Normal | SC10 | Pass (after fix) |
| T39 | Fisher-Yates shuffle produces different orders | Loaded same MCQ question (4 options: A, B, C, D) 10 times, recorded option order each time | At least 2 different orderings observed | 8 different orderings in 10 loads. Two loads happened to match by chance, which is expected | Normal | SC3 | Pass |
| T40 | Skip-ahead prevention | Dragged YouTube progress bar from 20s to 120s with next checkpoint at 45s | Video snaps back to 44s (checkpoint - 1) | Video snapped back smoothly. Tried 3 times -- consistent behaviour. No false triggers during normal playback with the 2s grace period | Normal | SC1 | Pass |
| T41 | Minimum answer time | Clicked submit button immediately when question appeared | Button disabled, shows "Wait..." text, click has no effect | Button was greyed out and said "Wait..." for 2 seconds. Clicking during countdown did nothing. After 2s, button became active | Normal | SC3 | Pass |
| T42 | Correct answer hidden from browser | Opened DevTools Network tab, inspected /api/checkpoints/ response JSON | correct_answer field not present in any checkpoint object | Confirmed -- each checkpoint object has question_text, feedback_text, hint, worked_example, but no correct_answer | Normal | SC3 | Pass |
| T43 | Onboarding shows on first visit | Cleared localStorage via DevTools, refreshed home page | Modal appears with 3-step walkthrough | Modal appeared immediately on load with the three steps and "Get Started" button | Normal | SC13 | Pass |
| T44 | Onboarding doesn't repeat | Clicked "Get Started" to dismiss, refreshed page | Modal does not appear again | No modal on refresh. Checked localStorage -- `hasSeenOnboarding` was set to "true" | Boundary | SC13 | Pass |
| T45 | Responsive layout at 375px | Resized browser to 375px width using DevTools device toolbar | Cards stack to single column, modals fill 95% width, text readable | Single-column layout at 375px. Modal content filled the screen width. All text readable, no horizontal overflow | Normal | SC12 | Pass |
| T46 | Supportive badges shown | Completed session scoring 2/5 (40%), checked progress page | Purple "Building Understanding" badge shown (not red) | Purple badge appeared with correct label. Checked that 50% threshold triggers "Making Progress" (blue) -- worked correctly | Normal | SC8 | Pass |
| T47 | Trajectory improvement indicator | Completed same video twice: first session 40%, second session 70% | Progress page shows "Improved by 30%!" in green | Green text showed "Improved by 30%!" between the two percentages. Arrow indicator displayed correctly | Normal | SC8 | Pass |

All tests passed, though T38 only passed after I fixed the cascade delete bug described above. T39 is probabilistic -- there's a small chance all 10 loads could produce the same order, but with 4 options there are 24 possible permutations, so 10 identical results would be extremely unlikely.

I also re-ran the original tests from Sprints 1 and 2 (T05-T34) to make sure the UI changes and anti-gaming measures didn't break existing functionality. Everything still passed -- the answer normalisation, multi-stage feedback, session completion, and progress tracking all work as before.

---

### Stakeholder Validation

I went back to the stakeholders after Sprint 3 to see if the changes actually made a difference. The one I was most nervous about was Mrs Patterson, since she'd been the most critical:

- **Mrs Patterson** (most sceptical): Robustness rating went from 4 to 7. The skip-ahead prevention and answer hiding addressed her main concerns. She said the delete confirmation was "exactly what I'd expect." She still thinks a determined student could cheat by opening another tab, but accepted that closing the obvious loopholes is a realistic goal.
- **Mia** (hard-working struggler): Attractiveness went from 5 to 7, usefulness from 6 to 7. The onboarding modal was "really helpful" and the purple badges felt "less scary."
- **Marcus** (natural talent): Usefulness went from 4 to 6, attractiveness from 5 to 7. The modern UI made him take the tool more seriously.
- **Mr Chen**: Specifically noted that edit/delete resolved his "adoption blocker." The Fisher-Yates shuffle and minimum answer time were "sensible" measures.

The average attractiveness rating moved from 5.2/10 to above 7/10, which was the target from the sprint plan.

---

### Reflection

Sprint 3 was the biggest sprint so far -- six stages touching CSS, Python, JavaScript, and HTML across nearly every file. The UI modernisation alone took longer than all of Sprint 2. But looking at the before and after screenshots, the difference is dramatic. It actually looks like a real tool now, not a school project.

The most interesting technical work was the Fisher-Yates shuffle and the cascade delete ordering. The shuffle is a clean implementation of a standard algorithm -- O(n) time, guaranteed uniform distribution, and it actually solves a real problem (students memorising MCQ positions). The cascade delete forced me to think about foreign key relationships properly -- not just designing them in 2.2, but actually dealing with the consequences when you want to remove data.

The anti-gaming measures won't stop a determined student from cheating (they could always look answers up on another tab), but they close the obvious loopholes that every stakeholder noticed. Mrs Patterson's robustness rating doubling from 4 to 7 suggests the measures are working as intended.

One thing I'd do differently is extract the validation logic into a shared function. The edit and create routes have almost identical validation code, and keeping two copies means I have to update both if I add a new field. For now it's manageable, but it's something to note for the evaluation.
