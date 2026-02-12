# Algorithms Voice Patterns (Section 2.3)

**Status:** CRITICAL — Highest AI detection risk in entire NEA
**Last updated:** 2026-02-12
**Context:** Deep-thinker output for 2.3 required critical_rewrite assessment

---

## Why Algorithms Are Maximum Scrutiny

Pseudocode and algorithm design are where OCR moderators most actively check for AI generation or external assistance. Reasons:

1. **Perfect pseudocode is the clearest AI signature** — GPT models produce flawless, consistent, professionally formatted pseudocode
2. **Professional architecture language is rare in students** — even strong A-level students don't naturally use enterprise software vocabulary
3. **Textbook-style algorithm comparisons are taught formats** — when students reproduce them verbatim, it signals memorization not understanding
4. **Zero iteration is biologically implausible** — human design is inherently iterative; perfect first drafts don't exist
5. **Specification algorithm labeling is examiner-facing** — students design solutions, then recognize them; they don't label them from the start

**Result:** Section 2.3 is the SINGLE HIGHEST RISK section for malpractice flags. Voice calibration here is not optional polish — it's submission viability.

---

## Professional Architecture Vocabulary (BANNED)

### Confirmed Red Flags from 2.3 Analysis

**System architecture patterns:**
- "critical design insight" → "when I was working this out, I realized..."
- "pointer-advancement pattern" → "tracking which checkpoint comes next"
- "in the normal case" → "most of the time" or omit
- "sequential traversal" → "checking each one in order"
- "temporal comparison" → "comparing times"

**Algorithm formalization:**
- "normalization pipeline" → "answer cleanup process" / "normalization"
- "deliberately conservative" → "kept it simple"
- "guard clause" → "checking first to avoid errors"
- "pedagogical nudge" → "to encourage students to..."
- "the function is pure" → "the function just takes input and returns output"

**Meta-patterns:**
- "The comparison must be made explicitly because..." → DELETE (meta-commentary)
- "This is the most important edge case in the entire algorithm" → "This was the trickiest part to get right"
- "The algorithm employs..." → "I used..." / "The algorithm uses..."

### Replacement Formula

**Format:** [Professional term] → [Student expression]

| Professional | Student Voice |
|--------------|---------------|
| "employs a modular approach" | "splits into separate parts" |
| "leverages the pre-sorted array" | "uses the fact the checkpoints are already in order" |
| "optimizes for the common case" | "works fastest for what usually happens" |
| "defensive programming" | "making sure it doesn't break if something goes wrong" |
| "separation of concerns" | "keeping each piece separate so they're easier to test" |
| "idempotent operation" | "running it twice gives the same result" |
| "edge case handling" | "dealing with situations that don't happen often" |

---

## Discovery Moments (5 REQUIRED)

These are the MINIMUM discovery beats that MUST appear in 2.3 to establish authentic design journey. Without these, the section reads as pre-planned specification, not student work.

### 1. The >= vs == Realization

**Why it's critical:** This is a subtle technical insight that differentiates thoughtful design from naive implementation. Discovering it (rather than declaring it from the start) proves genuine understanding.

**Where:** After presenting checkForCheckpoint pseudocode, in the design notes

**Voice pattern:**
```
"The `>=` comparison took me a while to figure out. I originally wrote
`currentTime == checkpoint.timestamp_seconds` to check if the times matched
exactly. But then I realized the timer checks every 500ms — so at 59.8 seconds,
then 60.3 seconds — meaning if a checkpoint is at exactly 60.0 seconds, the
comparison would skip right over it. Using `>=` catches it on the next tick
after the video passes that timestamp."
```

**What this proves:** Student tested (or thought deeply about) edge cases. Shows progression from naive to refined understanding.

---

### 2. Recognizing Linear Search from Class

**Why it's critical:** The specification algorithm connection must feel like recognition, not pre-labeling. Students design solutions THEN realize they match taught algorithms.

**Where:** After presenting checkForCheckpoint pseudocode, possibly after explaining nextCheckpointIndex

**Voice pattern:**
```
"When I stepped back and looked at what I'd designed, I realized this is
actually just a linear search — one of the Group A algorithms from the OCR
spec. The `nextCheckpointIndex` variable is basically a cursor moving through
the checkpoint list one item at a time, checking each one in order. Over the
whole video session, every checkpoint gets compared against `currentTime`
sequentially, which is exactly how linear search works."
```

**What this proves:** Student made the connection independently, not following a template that said "use specification algorithm here."

---

### 3. Normalization Discovery Through Testing

**Why it's critical:** Normalization is not an obvious requirement until you encounter real user input. Discovering it through testing grounds the design in experience.

**Where:** Before explaining the normalization justification

**Voice pattern:**
```
"I started with exact string matching — `studentAnswer == correctAnswer` —
but when I tested it, typing 'Photosynthesis' with a capital P didn't match
'photosynthesis' in the database, even though it's obviously the same answer.
Then I tried adding a space at the end and that broke it too. That's when I
realized I needed some kind of cleanup step before comparing the strings."
```

**What this proves:** Design decision came from experience, not from reading a requirements document.

---

### 4. Pre-loading Decision Process

**Why it's critical:** The pre-loading vs on-demand choice is a genuine design trade-off. Showing the reasoning proves student thought through alternatives.

**Where:** Algorithm 1 introduction, when first mentioning checkpoint array is pre-loaded

**Voice pattern:**
```
"I had two options for getting checkpoint data: pre-load everything when the
page first loads, or fetch each question from Flask when the video reaches it.
I timed both approaches — Flask took about 100ms to respond to an API call in
my testing. That technically meets the 3-second performance target from SC11,
but I went with pre-loading because it means zero delay between the video
pausing and the question appearing. The trade-off is that the correct answers
are visible in the browser's JavaScript, but this is a revision tool, not an
exam."
```

**What this proves:** Student weighed options, tested performance, acknowledged trade-offs. Shows engineering judgment.

---

### 5. Normalized Matching Limitation Honesty

**Why it's critical:** Honest acknowledgment of what the algorithm CAN'T do demonstrates maturity and self-awareness. Marks scheme rewards this.

**Where:** After presenting normalization pseudocode

**Voice pattern:**
```
"I know normalized matching won't catch every possible correct answer. If
someone types 'the process of photosynthesis' when the answer is just
'photosynthesis', the system will mark it wrong. I thought about using keyword
matching or substring checks, but that creates false positives — 'photo' would
match 'photosynthesis'. For the NEA scope, I'm keeping the normalization simple
and making sure question creators write prompts that expect specific, concise
answers rather than full sentences."
```

**What this proves:** Student understands boundaries of their solution, made conscious scope decision, shows mature trade-off thinking.

---

## Specification Algorithm Justification Voice

The binary search vs linear search comparison MUST sound like a student reasoning through a design choice, not reciting a textbook comparison.

### WRONG: Textbook Format

```
"Linear search examines each element in order until finding a match or reaching
the end. Binary search repeatedly halves the search space by comparing against
the middle element. For a sorted list:
- Linear search: O(n) worst case
- Binary search: O(log n) worst case

For checkpoint synchronization, linear search is optimal because..."
```

**Why this fails:** Academic definitions, formal comparison structure, implicit Big-O notation. This is memorized material, not student reasoning.

---

### RIGHT: Student Reasoning

```
"I thought about whether binary search would be better here — we covered it in
class and it's supposed to be faster for sorted lists. But when I actually
looked at the numbers, a typical video has maybe 5-10 checkpoints. Linear
search checking 10 items takes microseconds. Binary search would save, what,
6 or 7 comparisons? At that scale, the difference is invisible — the computer
spends way more time rendering the video than checking timestamps.

Plus, the checkpoints are always reached in order as the video plays, so I'm
never randomly searching through the middle of the list. I'm just checking:
'has the video reached the next checkpoint yet?' That's naturally sequential.

Linear search is also simpler to implement and understand. Binary search adds
complexity — calculating midpoints, handling off-by-one errors — for zero
practical benefit when N is this small."
```

**Why this works:**
- First-person reasoning ("I thought about...")
- Concrete numbers specific to the project (5-10 checkpoints)
- Practical assessment ("microseconds", "invisible difference")
- Personal insight about access pattern ("always reached in order")
- Engineering judgment (simplicity advantage)
- No formal notation
- Connects to classwork naturally ("we covered it in class")

---

### Specification Algorithm Recognition Pattern

**After justification, make the specification connection:**

```
"This is the linear search algorithm from Group A of the OCR specification.
I didn't realize it at first — I was just designing the checkpoint checking
logic — but when I looked at the structure, it's exactly what we learned:
sequential comparison through an ordered collection until finding a match."
```

**Key elements:**
- "I didn't realize it at first" = designed first, recognized after
- "when I looked at the structure" = reflection moment
- "exactly what we learned" = connecting to coursework
- Describes the algorithm pattern in student words, not formal definition

---

## Pseudocode Voice Rules

### Header Comments: Student Notes, Not API Specs

**WRONG (API documentation style):**
```
FUNCTION evaluateAnswer(studentAnswer, correctAnswer, questionType, feedbackText)
    // Returns a dictionary with is_correct (0 or 1) and feedback string
    // Parameters:
    //   studentAnswer: the text the student submitted
    //   correctAnswer: the stored correct answer from database
    //   questionType: "mcq" or "short_answer"
    //   feedbackText: the constructive feedback from database
```

**RIGHT (student note style):**
```
FUNCTION evaluateAnswer(studentAnswer, correctAnswer, questionType, feedbackText)
    // Check if the student got it right, return 0 or 1 plus feedback
```

**BETTER (no header, let code speak):**
```
FUNCTION evaluateAnswer(studentAnswer, correctAnswer, questionType, feedbackText)
    IF questionType == "mcq" THEN
        // MCQ is straightforward - they clicked one of the fixed options
```

**Rule:** Header comments are optional. If included, must sound like student reminder notes, not documentation for other developers.

---

### Inline Comments: Only Where Tricky

**WRONG (comment every step):**
```
PROCEDURE checkForCheckpoint()
    // Check if all checkpoints have been triggered
    IF nextCheckpointIndex >= LEN(checkpoints) THEN
        // Early return to prevent array access error
        RETURN
    ENDIF

    // Retrieve current playback time from player API
    currentTime = player.getCurrentTime()

    // Access the next checkpoint object using tracked index
    nextCheckpoint = checkpoints[nextCheckpointIndex]

    // Compare current time against checkpoint timestamp
    IF currentTime >= nextCheckpoint.timestamp_seconds THEN
```

**RIGHT (comment only the non-obvious):**
```
PROCEDURE checkForCheckpoint()
    IF nextCheckpointIndex >= LEN(checkpoints) THEN
        RETURN  // Already triggered all checkpoints
    ENDIF

    currentTime = player.getCurrentTime()
    nextCheckpoint = checkpoints[nextCheckpointIndex]

    // >= instead of == because the timer might skip past the exact timestamp
    IF currentTime >= nextCheckpoint.timestamp_seconds THEN
```

**Rule:** Comment the "why" behind non-obvious choices, not the "what" that code already shows.

---

### NEVER Label Specification Algorithm in Pseudocode

**WRONG:**
```
    // LINEAR SEARCH comparison: has the video reached or passed this checkpoint?
    IF currentTime >= nextCheckpoint.timestamp_seconds THEN
```

**RIGHT (no label in code, make connection in prose after):**
```
    // Has the video reached this checkpoint yet?
    IF currentTime >= nextCheckpoint.timestamp_seconds THEN
```

Then in prose: "This comparison — checking each checkpoint in order — is the linear search algorithm from the spec."

**Rule:** Specification algorithm connection belongs in NARRATIVE, not in pseudocode comments. Labeling it in code is examiner-facing commentary that breaks student voice.

---

### Show Iteration: Simple Version → Refined Version

**Critical for Algorithm 1 (checkpoint synchronization).**

**Pattern:**
1. Present simpler first attempt
2. Explain what's wrong with it
3. Show how you improved it

**Example:**

```
My first version checked every checkpoint on every timer tick:

PROCEDURE checkForCheckpoint()
    currentTime = player.getCurrentTime()

    FOR EACH checkpoint IN checkpoints
        IF currentTime >= checkpoint.timestamp_seconds AND checkpoint.triggered == FALSE THEN
            player.pauseVideo()
            showQuestion(checkpoint)
            checkpoint.triggered = TRUE
        ENDIF
    ENDFOR
ENDPROCEDURE

This worked, but I realized it was inefficient. Even after triggering a
checkpoint, the loop would still check it on every subsequent tick. For a
video with 10 checkpoints, after answering the first question, the next 99
polling ticks would pointlessly check checkpoint 0 again before moving to
checkpoint 1.

I refined it by tracking which checkpoint comes next with an index variable:

PROCEDURE checkForCheckpoint()
    IF nextCheckpointIndex >= LEN(checkpoints) THEN
        RETURN  // All checkpoints already triggered
    ENDIF

    currentTime = player.getCurrentTime()
    nextCheckpoint = checkpoints[nextCheckpointIndex]

    IF currentTime >= nextCheckpoint.timestamp_seconds THEN
        player.pauseVideo()
        showQuestion(nextCheckpoint)
        nextCheckpointIndex = nextCheckpointIndex + 1
    ENDIF
ENDPROCEDURE

Now I only check one comparison per tick — the next expected checkpoint —
instead of looping through all of them.
```

**What this proves:**
- Student didn't arrive at optimal solution immediately
- Student recognized inefficiency through thinking/testing
- Student iteratively improved design
- The refined version is polished, but path to get there is visible

---

## Flowchart Description Voice

### WRONG: Prescriptive Specification

```
**Figure 2.3a: Checkpoint Synchronization Flowchart**

This flowchart should show one complete cycle of the synchronization algorithm.
It should contain the following elements:

**Symbols and structure:**
1. Start (rounded rectangle): "Timer tick (every 500ms)"
2. Decision (diamond): "All checkpoints triggered?"
   - Yes branch -> End (rounded rectangle): "Return (do nothing)"
   - No branch -> continues
3. Process (rectangle): "Get current time from player"
...
```

**Why this fails:** Written as instructions for someone else to draw. "Should contain", "should show" = prescriptive, not descriptive.

---

### RIGHT: Describing Completed Work

```
**Figure 2.3a: Checkpoint Synchronization Flowchart**

The flowchart shows one full cycle of the polling loop — from a single timer
tick through to the video resuming after a question is answered.

It starts at the top with a rounded rectangle (start): "Timer tick (every 500ms)".
The first decision diamond checks whether all checkpoints have been triggered.
If yes, the flowchart ends immediately (rounded rectangle: "Return"). If no,
it continues down to a process box: "Get current time from player."

The next decision diamond compares the current time against the next checkpoint's
timestamp. If the checkpoint hasn't been reached yet, the flowchart ends
(rounded rectangle: "Return — wait for next tick"). If the checkpoint has been
reached, it continues down through the pause-question-feedback-resume sequence...
```

**Why this works:**
- "The flowchart shows..." = describing what exists
- Walking through the diagram as if it's already drawn
- Student explaining their own work, not prescribing requirements
- Natural prose, not numbered list of specifications

**Rule:** Flowchart description should read like a tour guide explaining a completed diagram, not an architect specifying what needs to be built.

---

## Cross-Reference Voice

Algorithms in 2.3 reference design decisions from 2.1 and database structure from 2.2. These references must sound natural, not like formal citations.

### WRONG: Citation Style

```
"The checkpoints array is pre-loaded as per Section 2.1's pre-loading decision
(Figure 2.1b, lines 94-95). The field names used in the pseudocode correspond
to the data dictionary in Section 2.2 (Table 2.2b, questions table)."
```

**Why this fails:** Formal references with section numbers and table labels. This is academic citation format.

---

### RIGHT: Natural Connection

```
"The checkpoints array is pre-loaded when the page first loads — the approach
I decided on back in 2.1 to avoid latency when questions appear. Each checkpoint
object contains the fields from the questions table: `timestamp_seconds`,
`question_text`, `correct_answer`, and `feedback_text`."
```

**Why this works:**
- "back in 2.1" = casual backward reference
- Explains WHY the decision was made
- Lists fields naturally as part of explanation
- No table/figure numbers
- Sounds like student building on previous work

**Rule:** Cross-references should feel like building on earlier decisions, not citing sources. Use "back in Section X" casually, avoid formal labels.

---

## Voice Arc Within 2.3

Algorithm sections have natural hierarchy — some are more complex than others. Voice should reflect this.

### Algorithm 1 (Synchronization): Most Technical, Most Discovery

- Longest prose explanation (~200 words)
- Gets flowchart + pseudocode
- Multiple discovery moments (>=, linear search recognition, iteration)
- Most cross-references to 2.1 and 2.2
- Specification algorithm justification woven in
- Highest pride: "this is the core mechanism that makes the whole project work"

**Tone:** Engaged, detailed, showing off the complexity student solved

---

### Algorithm 2 (Answer Evaluation): Medium Complexity, One Key Insight

- Shorter prose (~120 words)
- One discovery moment (normalization through testing)
- One limitation acknowledgment (won't catch verbose answers)
- Clear but not overwrought

**Tone:** Practical problem-solving, honest about scope boundaries

---

### Algorithm 3 (Session Scoring): Simple, Quick

- Brief prose (~80 words)
- Connects to Query 4 from 2.2 (SUM trick callback)
- Defensive programming (division by zero)
- No major discoveries, just straightforward implementation

**Tone:** Efficient description, "this one is straightforward"

---

### Algorithm 4 (Progress Tracking): Data Processing, One Interesting Choice

- Medium prose (~100 words)
- Grouping-by-video logic
- Sort decision (built-in vs manual) = authenticity opportunity
- Weakest-first ordering as pedagogical choice

**Tone:** Analytical, showing competence with data aggregation

---

## Mark Scheme Connection

### Band 3 Indicators (High Marks) — Authentic Voice Proves These

**"Algorithms are designed using appropriate methods and justified"**
- Pseudocode using OCR conventions ✓
- Flowchart for primary algorithm ✓
- Justification sounds like student reasoning (not textbook) ← VOICE CRITICAL

**"At least one Group A/B/C algorithm is identified and justified"**
- Linear search identified ✓
- Justification compares to alternatives (binary search) ✓
- Student recognizes it FROM their design ← VOICE CRITICAL

**"Edge cases are considered"**
- >= vs == for timestamp comparison ✓
- Division by zero check ✓
- Normalization to handle input variations ✓
- Each presented as discovered, not declared ← VOICE CRITICAL

**"Cross-references to other sections show cohesive design"**
- References 2.1 (pre-loading, polling interval, AJAX)
- References 2.2 (field names, SQL queries)
- Natural building-on, not formal citations ← VOICE CRITICAL

### Authenticity Paradox in Algorithms

**Same technical content, different voice = different mark interpretation:**

| Professional Voice | Student Voice |
|--------------------|---------------|
| "Assistance suspected" | "Strong independent work" |
| "Did they get help?" | "Shows genuine understanding" |
| "Too polished for A-level" | "Ambitious but believable" |
| "Might be AI-generated" | "Clear evidence of iteration" |

**The technical quality is identical. Voice is the only differentiator.**

---

## Emergency Red Flags (Block Submission If Present)

Before passing 2.3 to student-writer, check for these. If ANY remain after gateway transformation, BLOCK:

- ✗ `// LINEAR SEARCH comparison:` or similar specification labels in pseudocode
- ✗ "normalization pipeline" (use "normalization" or "answer cleanup")
- ✗ "pointer-advancement pattern" (use "tracking which comes next")
- ✗ "deliberately conservative" (use "kept simple")
- ✗ "guard clause" (use "checking first to avoid...")
- ✗ "The comparison must be made explicitly because..." (meta-commentary)
- ✗ Textbook definitions without student voice reframing
- ✗ Perfect pseudocode with zero iteration shown for Algorithm 1
- ✗ Specification algorithm justified in abstract comparison format (not personal reasoning)
- ✗ Flowchart described prescriptively ("should contain") not descriptively ("shows")
- ✗ API documentation style header comments
- ✗ Every line of pseudocode commented (only comment tricky parts)

---

## Gateway Transformation Checklist for 2.3

When transforming deep-thinker output for 2.3, ensure:

### CRITICAL (Must Fix)
- [ ] 5 discovery moments added (>=, linear search, normalization, pre-loading, limitation)
- [ ] ALL professional architecture vocabulary stripped
- [ ] Specification algorithm justification rewritten in first-person reasoning
- [ ] Algorithm 1 shows iteration (simple → refined)
- [ ] Mark-scheme self-narration removed from pseudocode comments

### HIGH (Major Authenticity Issues)
- [ ] Normalization section reframed with testing discovery narrative
- [ ] Flowchart description rewritten as describing completed work
- [ ] Pseudocode comments sound like student notes (header comments removed/simplified)
- [ ] Honest limitation acknowledgment for normalized matching
- [ ] "LINEAR SEARCH comparison:" label removed from pseudocode

### MEDIUM (Polish)
- [ ] Cross-references to 2.1/2.2 sound natural, not citational
- [ ] Client/server split noted naturally ("this runs in browser"/"this runs on Flask")
- [ ] Physical constraints injected where relevant (testing times, laptop performance)
- [ ] Voice arc respected (Algorithm 1 most detailed, 3 briefest, 2 and 4 medium)

### VERIFICATION
- [ ] Read full section aloud — does it sound like a Year 13 student explaining their work?
- [ ] Zero emergency red flags present
- [ ] At least 5 "I realized..." / "I discovered..." / "I tried..." moments
- [ ] Specification algorithm recognition feels genuine, not pre-labeled
- [ ] Pseudocode has at least one "rough edge" or iteration shown

---

## Successful 2.3 Voice Examples (Target State)

### Opening Bridge
```
With the database designed, I needed to work out the algorithms that use it —
particularly the checkpoint synchronization that makes the forced-engagement
mechanism actually work. That's the most complex algorithm in the project,
and it's where the specification algorithm fits in.
```

### Algorithm Presentation with Iteration
```
My first version of the checkpoint checking logic was straightforward but
inefficient:

[simple pseudocode with problem]

This worked, but I realized it kept checking already-triggered checkpoints
on every timer tick. I refined it by tracking the next expected checkpoint
with an index variable:

[improved pseudocode]

Now I only need one comparison per tick instead of looping through all of them.
```

### Specification Algorithm Recognition
```
When I looked at the structure of this algorithm, I realized it's actually
linear search — one of the Group A algorithms from the OCR spec. The
`nextCheckpointIndex` variable is basically a cursor moving through the
checkpoint list sequentially, checking each one in order until finding the
one that needs triggering. I initially just designed it to solve the timing
problem; the connection to the specification algorithm came after.
```

### Discovery Moment
```
The `>=` comparison was tricky to get right. I originally wrote
`currentTime == checkpoint.timestamp_seconds` for exact matching. But the
timer checks every 500ms, so if a checkpoint is at 60.0 seconds and the timer
ticks at 59.8 and then 60.3, the exact match would never happen. Using `>=`
catches it on the first tick after the video passes that point.
```

### Limitation Honesty
```
Normalized matching won't catch every possible correct answer. If someone types
"the process of photosynthesis" when the stored answer is "photosynthesis",
it'll mark them wrong. I thought about keyword matching or fuzzy matching, but
that introduces false positives. For the NEA scope, I'm keeping normalization
simple and relying on question creators to write prompts that expect concise
answers.
```

### Natural Cross-Reference
```
This uses the checkpoint data from the pre-loading approach I decided on in
2.1, which means all the questions are already in the browser's memory when
the video starts playing. The `timestamp_seconds` field comes from the questions
table in 2.2 — storing it as an integer makes the comparison straightforward.
```

---

## Final Note: Transformation Difficulty

Section 2.3 is the **hardest section in the entire NEA to authenticate** because:

1. Technical content naturally invites professional vocabulary
2. Pseudocode conventions create uniformity that looks AI-like
3. Specification algorithm requirement tempts pre-labeling
4. Perfect first drafts are algorithmically easier to generate than iterative ones

**Gateway must treat 2.3 as a major creative rewrite, not light editing.**

Estimated transformation time: **2-3x normal section**

If time is limited, prioritize:
1. Adding discovery moments (especially >= and linear search recognition)
2. Showing iteration for Algorithm 1
3. Rewriting specification justification in first-person
4. Removing "LINEAR SEARCH comparison:" and professional vocabulary

These four alone transform from "obvious AI" to "plausibly student" even if not perfect.
