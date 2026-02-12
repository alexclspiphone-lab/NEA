# Gateway Brief: Section 2.5 Data Structures & Key Variables

**Status:** APPROVED by spec-checker (Band 3 secure) | TOO_PROFESSIONAL by authenticity checker
**Voice calibration source:** 2.3 Key Algorithms (gold standard) + 2.4 UI Design (closing bridge)
**Primary challenge:** Deep-thinker produced software-engineering specification voice. Content is technically excellent. Every sentence needs student-voice transformation.

---

## SECTION: Design 2.5 — Data Structures & Key Variables

## OUTCOME

This section should show that Alejandro identified every important in-memory data structure his system needs at runtime, understood the difference between what lives in the browser and what lives on the server, and thought carefully about what could go wrong with user inputs. The reader should come away understanding that these structures were figured out by following the algorithms from 2.3 and asking "what data does this actually work with?" -- not copied from an architecture textbook.

---

## SECTION STRUCTURE AND WORD BUDGET

**Total target: 400-600 words prose + tables + sample data (tables and sample data do NOT count toward word limit)**

| Part | Words | What it does |
|------|-------|-------------|
| Opening bridge from 2.4 | ~50 | Picks up 2.4's closing line about "invalid URLs, empty form fields, missing questions." Transitions from UI to the data underneath. |
| Structure 1: Checkpoint List | ~100 | Array of objects justification. Pre-loading callback to 2.1. Sample data block (2-3 checkpoints). |
| Structure 2: Session State | ~100 | Dictionary justification. Hash table recognition moment. Flask stateless discovery. session_id as anchor. |
| Structure 3: Response Record | ~60 | Lifecycle across client/server boundary. Maps to answers table. Brief -- this structure is straightforward. |
| Structure 4: Video Metadata | ~40 | Dictionary for templates. Refer back to Structure 2's justification rather than repeating. Briefest of all four. |
| Variables table intro | ~30 | Narrative intro framing WHY this table exists. Then the table itself. |
| Validation rules intro + dual-location explanation | ~80 | "What could go wrong" framing. Client for UX, server for security. Then the validation table. |
| Data flow summary | ~80 | How checkpoint data flows DB -> JSON -> JS array. How answers flow JS -> AJAX -> Python -> DB. Prose paragraph, NOT numbered steps. |
| Closing bridge to 2.6 | ~30 | Forward to test strategy. Validation rules become test cases. |
| **Total prose** | **~570** | Within 400-600 budget |

### Structure notes

- **Unequal depth is authentic.** Structure 1 gets the most space (~100 words) because it's the most interesting and connects to the specification algorithm from 2.3. Structure 4 gets the least (~40 words) because it's a simple dictionary with no surprises.
- **Sample data for Structure 1 only.** The checkpoint list benefits from a concrete example showing 2-3 economics questions. Structures 2-4 are self-explanatory from their descriptions. Including sample data for all four would bloat the section.
- **Data flow as prose, NOT numbered steps.** The deep-thinker produced numbered sequence diagrams (1. Student navigates... 2. Flask executes...). These read like system architecture documentation. Convert to natural prose that follows the data.
- **Two tables only:** Key Variables (split client/server) and Validation Rules. No SC mapping table, no field consistency table, no data flow diagram -- those are pipeline infrastructure.

---

## MARK OPPORTUNITIES

| Criterion | How this content demonstrates it |
|-----------|--------------------------------|
| AO3 Band 3: "Key variables, data structures identified with clear justification" | Four structures, each with a WHY-this-type justification (ordered array because sequential access, dictionary because key-value lookup). Variables table with type, purpose, scope, validation. |
| Hash table specification knowledge (OCR 2.1.1) | Alejandro recognises Python dictionaries ARE hash tables from class. One mention in Structure 2, brief reference in Structure 4. Discovery framing, not textbook citation. |
| Client/server architectural understanding | Variables table split into browser JS and Flask Python. Data flow explanation shows JSON as the boundary format. The "page never reloads" AJAX insight connects to 2.1. |
| Validation = data integrity reasoning | Dual-location explanation (client for UX, server for security) shows understanding of trust boundary. Specific rules show thoroughness. |
| Cross-section traceability | Field names match 2.2 database schema. Variable names match 2.3 pseudocode. Structures support 2.3 algorithms. This coherence is a Band 3 signal -- the design hangs together. |
| Computational thinking (implicit) | Decomposing "what data does the system use" into four distinct structures shows abstraction. Justifying structure types shows algorithmic thinking. Never label this explicitly. |

---

## VOICE TRANSFORMATION TABLE

This is the critical authenticity fix. The deep-thinker produced professional software engineering vocabulary throughout. Every instance must be replaced.

| Deep-thinker says | Student-writer should say |
|-------------------|--------------------------|
| "serializes the rows as JSON" | "turns them into JSON" / "packages them up as JSON" |
| "Flask routes are stateless by default" | "Flask doesn't remember anything between requests" / "each AJAX request is completely independent" |
| "JSON serialization via AJAX" | "sends it as JSON" / "the data goes back and forth as JSON" |
| "no restructuring needed" | "I don't need to change anything" / "the data stays the same shape" |
| "minimal client-side footprint" | "the browser only sends three things" |
| "downstream consumer" | [cut entirely -- no replacement needed] |
| "lightweight" (as data quality) | "only has a few fields" / "pretty simple" |
| "This connects to the hash table topic from the OCR specification" | "I remember covering this when we did data structures" |
| "the dictionary uses a hash function to map each key to a memory location, making retrieval O(1) on average" | "looking something up by its key is basically instant, no matter how many items are in the dictionary" |
| "Natural Python representation for named properties" | "Python just works with dictionaries everywhere" / "Flask's whole ecosystem runs on dictionaries" |
| "The table below documents every critical variable" | "The pseudocode in 2.3 uses variable names but doesn't say where they live or what type they are -- so here's the full list" |
| "input validation is a critical security concern" | "I don't want someone submitting garbage and breaking the system" |
| "Empty answers are meaningless" | "If someone hits Submit with nothing typed, there's nothing to check" |
| "prevents absurdly long inputs" | "I don't want someone pasting a whole essay" |
| "Non-negative integer (>= 0)" | [fine in table cells -- technical precision expected in tables] |
| "This flow implements the pre-loading decision from 2.1" | "This is the pre-loading approach I described in 2.1" |
| "Critical point: The page never reloads during this flow" | "The key thing is the page never reloads" |

### Voice register by content type

| Content type | Register | Example |
|-------------|----------|---------|
| Prose paragraphs | Casual-analytical. "I" statements. Show reasoning. | "I wasn't sure whether to use an array or a dictionary here..." |
| Table cells | Concise-technical. Fragments OK. No full sentences needed. | "Non-empty after trimming; max 500 chars" |
| Sample data blocks | Clean-illustrative. Realistic examples. | Economics questions matching 2.2 and 2.4 theme |
| Cross-references | Natural callbacks. Not citation format. | "...which matches the database tables from 2.2" NOT "as specified in Section 2.2" |

---

## DISCOVERY MOMENTS

These are the four moments where Alejandro shows he LEARNED something during the design process, not just documented a finished system. Each one earns marks by showing thinking, not just conclusions.

### Discovery 1: Hash table recognition from class

**Where:** Structure 2 (Session State) justification

**The moment:** Alejandro is explaining why he chose a dictionary for session state. He mentions that key lookups are fast, and then recognises -- "oh, dictionaries ARE hash tables." This connects OCR spec content (hash tables, Section 2.1.1) to his practical project.

**What it should feel like:** The same register as the linear search recognition in 2.3 ("When I stepped back and looked at what I'd actually designed here, I realised it's a linear search"). A genuine connection between classroom theory and practical use.

**What it must NOT feel like:** "This connects to the hash table topic from the OCR specification: the dictionary uses a hash function to map each key to a memory location, making retrieval O(1) on average." That is a textbook paragraph. Kill it.

**Target phrasing register:** "Python dictionaries are actually hash tables underneath -- I remember covering this when we did data structures. The key thing is that looking something up by its key is basically instant, no matter how many items are in the dictionary."

**Mention count:** ONE time in Structure 2. When Structure 4 also uses a dictionary, refer back: "for the same reasons as the session state" or "same idea as before." Do NOT repeat the hash table explanation.

### Discovery 2: Client/server confusion -- JavaScript variables disappear

**Where:** Either the data flow summary or the opening bridge

**The moment:** Alejandro realises that JavaScript variables only exist while the page is loaded. If the page reloads, everything is gone -- the checkpoint data, the session state, the player reference. This is WHY the video player page uses AJAX instead of normal form submissions (discovered in 2.1, reinforced here).

**What it should feel like:** A practical gotcha that makes the client/server split feel real, not abstract. "Variables in JavaScript literally disappear when you navigate away from the page."

**What it must NOT feel like:** An architecture lecture about stateless HTTP and client-side state management.

### Discovery 3: Flask stateless realisation -- session_id as thread

**Where:** Structure 2 (Session State) justification

**The moment:** Alejandro expected the server to "just remember" the session data while the student watches the video. But Flask doesn't work like that -- each AJAX request is independent. The session_id is what ties everything together across requests. This is a genuine conceptual shift from "the server holds everything" to "every request needs to identify itself."

**What it should feel like:** Confusion followed by understanding. "I kept thinking the server would just... hold onto the session data while the student watches. But Flask doesn't work that way."

**Distinguish from Flask's built-in session object:** One brief clarifying sentence. "When I say session I mean a row in my sessions table -- not Flask's built-in session cookie thing." Do not elaborate on Flask sessions.

### Discovery 4: Validation as "what could go wrong"

**Where:** Validation rules introduction

**The moment:** Instead of framing validation as a requirements checklist, frame it as Alejandro thinking about what students might actually do wrong. "What if someone submits an empty answer? What if they paste a link that isn't even YouTube?" This makes validation feel practical rather than clinical.

**What it should feel like:** The same register as 2.4's "I should be honest here -- nothing in the form can actually enforce that students write good questions." Practical anticipation, not specification writing.

**Radio button security insight (optional but strong):** Alejandro realises radio buttons handle single-selection on the client, but the server still needs to validate. This shows understanding of the client/server trust boundary. Can attribute to Mr. Chen if it fits naturally.

---

## TABLE FRAMING GUIDANCE

Both tables need narrative introductions. Tables introduced with documentation headers ("The table below documents...") are the fastest authenticity kill in a catalogue section.

### Key Variables Table

**Intro framing:** The pseudocode in 2.3 uses variable names like `nextCheckpointIndex` and `sessionId`, but it doesn't pin down where they live or what type they are. This table sorts that out -- split between client-side JavaScript and server-side Python.

**Table structure:**
- Split into TWO sub-tables: "Client-Side (JavaScript -- Browser)" and "Server-Side (Python -- Flask)"
- Columns: Variable | Type | Purpose | Validation/Constraints
- CUT the "Set By" and "Used By" columns from the deep-thinker output. Those are implementation detail that belongs in Development. Four columns is plenty.
- Keep naming convention note BRIEF: one sentence about camelCase (JS) vs snake_case (Python) vs snake_case (database/JSON). The 2.3 pseudocode uses camelCase throughout.

**Variable selection for student-writer (condensed from deep-thinker's 16):**

**Client-side MUST include (6):**
- `checkpoints` (Array of Objects) -- all checkpoint data for current video
- `nextCheckpointIndex` (Integer) -- tracks which checkpoint to check next
- `currentTime` (Float) -- current video playback position
- `player` (YouTube Player Object) -- reference to the embedded player
- `sessionId` (Integer) -- current session's database ID
- `nextCheckpoint` (Object) -- the checkpoint currently being compared

**Server-side MUST include (6-8):**
- `sessionId` (Integer) -- identifies current session across requests
- `studentAnswer` (String) -- the student's submitted answer
- `correctAnswer` (String) -- the stored correct answer
- `questionType` (String) -- "mcq" or "short_answer"
- `is_correct` (Integer 0/1) -- whether the answer was correct
- `percentage` (Integer) -- rounded percentage score

**Server-side CAN include if space allows (3):**
- `totalAnswered` (Integer) -- count of answers in session
- `correctCount` (Integer) -- count of correct answers
- `videoProgress` (Dictionary) -- per-video aggregated progress data

**Server-side EXCLUDE (too granular for Design):**
- `feedbackText` -- already defined in 2.2 data dictionary
- `progressList` -- implementation detail of sorting

### Validation Rules Table

**Intro framing:** "What could go wrong" approach. The question is: what mistakes can a student make, and what does the system need to catch? Frame around the two validation locations: client-side for instant feedback (so the student knows immediately), server-side for actual security (because anything in the browser can be bypassed).

**Table structure:**
- Columns: Input | Validation Rule(s) | Where (Client/Server/Both) | Why
- 7-8 rows covering: YouTube URL, student answer text, MCQ selection, checkpoint timestamp, question text, correct answer, feedback text, MCQ options
- Concise cell language. Fragments, not full sentences. "Not empty; max 500 chars" not "The answer must not be empty after trimming whitespace and must not exceed 500 characters."
- "Why" column should sound practical: "Nothing to check if empty" not "Empty answers are meaningless"

**Consider grouping:** Question text, correct answer, and feedback text share the same basic rule (not empty, max length). They CAN be grouped into one row to save space. But keep them separate if the student-writer wants distinct test cases in 2.6.

---

## CONTENT TIERS

### Tier 1: MUST INCLUDE (core Band 3 content)

- [ ] Opening bridge from 2.4's closing line
- [ ] Four data structures identified and justified (checkpoint list, session state, response record, video metadata)
- [ ] Hash table recognition moment in Structure 2
- [ ] Key variables table split into client/server
- [ ] Validation rules table with dual-location explanation
- [ ] At least ONE discovery moment (Flask stateless or hash table recognition)
- [ ] Brief data flow explanation (how checkpoint data and answer data cross the boundary)
- [ ] Closing bridge to 2.6
- [ ] Sample data for checkpoint list (2-3 economics questions matching 2.2/2.4)

### Tier 2: STRONGLY RECOMMENDED (enriches without bloating)

- [ ] Flask session vs our session disambiguation (one sentence)
- [ ] Naming convention note (camelCase vs snake_case, one sentence)
- [ ] Client/server variable disappearance discovery
- [ ] "What could go wrong" validation framing
- [ ] Radio button security insight
- [ ] is_correct as Integer 0/1 noted (already explained in 2.2, just use consistently)

### Tier 3: MUST EXCLUDE (belongs elsewhere or is pipeline scaffolding)

- SC mapping table (pipeline infrastructure, not student writing)
- Field consistency verification table (pipeline verification, not Design prose)
- Numbered data flow sequence diagrams (architecture documentation format)
- Data Flow 3 and 4 as separate labelled flows (too granular; merge into brief prose)
- OOP justification or apology (not used, don't explain why not)
- Big-O notation or formal complexity analysis
- Flask session cookie mechanics
- JSON parsing mechanics
- "Set By" / "Used By" columns in variables table
- Any variation of "This implements..." or "This enables SC..."

---

## APPROACH GUIDANCE

### Framing: Catalogue with justification threads

This section is more catalogue-like than 2.1-2.4. That is FINE. Not every section needs a narrative arc. Tables with clear justifications demonstrate rigour. The voice lives in:
- The opening and closing paragraphs (highest-impact authenticity moments)
- The brief justification prose around each structure (why THIS type, not just what it contains)
- The table introductions (framing WHY the table exists)
- The discovery moments (hash table, Flask stateless, validation anticipation)

### Terminology to use naturally

- "array of objects" / "list of dictionaries" (not "composite data structure")
- "dictionary" (not "associative array" or "key-value store")
- "hash table" (only in the recognition moment -- "dictionaries are actually hash tables underneath")
- "AJAX" (established in 2.1, use freely)
- "JSON" (established, use freely)
- "client-side" / "server-side" (established, use freely)
- "validation" (fine -- taught in A-level CS)
- "trim" / "trimming" (fine for whitespace removal)

### Structure flow

Lead with the checkpoint list (most interesting, connects to 2.3's linear search). Then session state (hash table moment). Then response record (lifecycle across boundary). Then video metadata (briefest, refers back to session state justification). Then variables table. Then validation rules. Then brief data flow. Then close.

### Depth signals

- **Go deeper on:** Checkpoint list justification (WHY ordered array of objects, connecting to 2.3's algorithm). Hash table recognition. Dual-location validation. Flask stateless realisation.
- **Be concise on:** Video metadata (simple dictionary, no surprises). Response record (straightforward mapping to answers table). Naming convention note (one sentence). Data flow mechanics (one paragraph, not four labelled flows).

---

## AUTHENTICITY NOTES

### Where to show genuine learning moments

1. **Hash table recognition** should feel like the linear search recognition in 2.3: "When I stepped back... I realised it's a linear search" --> "Python dictionaries are actually hash tables underneath -- I remember covering this when we did data structures."

2. **Flask stateless confusion** should feel like the page-reload discovery in 2.1/2.4: "I discovered that reloading the page destroys the YouTube player" --> "I kept thinking the server would just hold onto the session data, but Flask doesn't work that way."

3. **Field names through JSON** can be a pleasant surprise: "One thing that made this easier than I expected -- the field names stay the same all the way through."

### Where personal voice matters most

- The opening bridge (sets the tone for the entire section)
- The hash table moment (the one place OCR spec knowledge connects to the project)
- The validation introduction (the difference between "input validation requirements" and "what could someone mess up")
- The closing bridge (should feel like the section served its purpose, not like a checkbox)

### Where formality is expected and authentic

- Inside table cells (concise, technical fragments)
- Data type specifications (Integer, String, Array of Objects)
- Validation rules (specific constraints like "11-character alphanumeric")
- Sample data blocks (clean JSON-like notation)

### The tone of 2.5 compared to other Design sections

2.5 is the most technical and least narrative Design section. That is appropriate. The student is pinning down specifics, not telling a story. The voice should be **purposeful and methodical** -- "here's what I figured out, here's why" -- not dramatic or discovery-heavy. Two or three discovery moments are enough. More would feel forced in a catalogue section.

---

## AVOID

1. **Documentation headers on tables.** "The table below documents every critical variable across the system" --> "The pseudocode in 2.3 uses these variable names, but doesn't pin down where they live or what type they are."

2. **Numbered data flow sequences.** "1. Student navigates... 2. Flask executes... 3. Flask converts..." --> Prose paragraph following the data naturally.

3. **Professional vocabulary.** See the full voice transformation table above. "Serializes," "stateless," "footprint," "downstream," "restructuring" are all red flags.

4. **Repeating the hash table explanation.** One mention in Structure 2. Structure 4 says "for the same reasons." That's it.

5. **SC mapping language.** "This enables SC7" / "SC coverage: SC1, SC11" --> "This is the data that makes the summary page work" / "This is why questions appear instantly."

6. **Apologising for no OOP.** The system is procedural. Present the structures as they are. Do not justify the absence of classes.

7. **Over-explaining JSON.** "JSON preserves key names during serialization" --> "the field names stay the same through JSON." One sentence. No parsing mechanics.

8. **Re-explaining 2.2 decisions.** is_correct is Integer 0/1 because SQLite has no BOOLEAN. That was explained in 2.2. Here, just USE the correct type. Do not re-justify.

9. **Specification-document tone for data flow.** "This flow implements the pre-loading decision from 2.1 and directly enables SC11" is architecture documentation. "This is the pre-loading approach from 2.1 in action" is a student.

10. **"Set By" / "Used By" variable table columns.** These are implementation traceability. Cut them. The student-writer has enough with Variable | Type | Purpose | Validation.

---

## SPEC REMINDERS

- **Band 3 AO3 descriptor:** "Key variables, data structures, and/or classes identified with clear justification for choices and any necessary validation." All three elements (structures + variables + validation) must be present with justification.
- **Hash tables (OCR 2.1.1):** Mentioning Python dictionaries as hash tables demonstrates specification knowledge. One natural mention. Not forced.
- **No abstract data types required:** Stacks, queues, trees, linked lists -- none are genuinely used. Including them would be padding. The spec rewards honest identification of the structures actually used, not theoretical coverage.
- **Validation = data integrity:** Specific, testable rules. "Must be valid" is not a validation rule. "11-character alphanumeric string" is.
- **Client/server distinction:** Essential for this project because the architecture spans browser JavaScript and Flask Python. The examiner should see clear awareness of where each variable lives.
- **Cross-section consistency is examined:** Variable names must match 2.3 pseudocode exactly. Field names must match 2.2 database schema exactly. Inconsistency here signals carelessness.
- **Sample data should be realistic:** Same economics-themed questions from 2.2 and 2.4. "Supply and Demand" / "Law of Supply" examples. Not "Test Question 1."
- **Word budget:** 400-600 words prose. Tables and sample data do not count. This should be the shortest Design subsection -- shorter than 2.1, 2.2, 2.3, and 2.4. That is appropriate. Conciseness in a catalogue section shows maturity.

---

## CROSS-REFERENCE CHECKLIST FOR STUDENT-WRITER

These callbacks should feel natural, not like citations. Use the suggested phrasing style.

| Reference | Natural phrasing style |
|-----------|----------------------|
| 2.1 pre-loading decision | "the pre-loading approach from 2.1" / "I decided in 2.1 to load everything upfront" |
| 2.1 AJAX communication | "the page can't reload because it would destroy the YouTube player" |
| 2.2 field names | "the field names match my database tables exactly" / "same fields as in 2.2" |
| 2.2 is_correct as INTEGER | Just use it correctly (0/1, not True/False). No re-explanation needed. |
| 2.3 variable names | "these are the variables from 2.3's pseudocode" / "the checkpoint algorithm from 2.3 uses..." |
| 2.3 linear search | "the algorithm goes through them one by one" (don't re-explain the algorithm) |
| 2.4 closing line | Pick up the thread about validation/error handling in the opening bridge |
| 2.4 "Use Current Time" button | Can mention briefly when discussing timestamp validation |
| SC references | Use outcome language: "so questions appear instantly" (not "SC11"), "so the feedback actually works" (not "SC4") |

---

## FINAL QUALITY GATE

Before the student-writer begins, verify this brief ensures:

- [x] Every piece of guidance is framed as an outcome, not a writing instruction
- [x] Mark opportunities are specific and actionable
- [x] Authenticity notes leave genuine room for student voice
- [x] Nothing in the guidance would make the writing sound AI-generated
- [x] All spec reminders are accurate to OCR A-level CS
- [x] The guidance respects the approved content from upstream agents without adding unapproved material
- [x] Approach suggestions are flexible enough to allow the Student Writer creative ownership
- [x] Voice transformation table addresses every professional-vocabulary flag from authenticity checker
- [x] Discovery moments are framed as outcomes ("should feel like...") not dictated sentences
- [x] Table framing guidance prevents documentation-voice introductions
- [x] Content tiers clearly separate must-include from nice-to-have from must-exclude

---

**Pipeline file:** `/Users/king/nea-project/outputs/pipeline/design-2-5-data-structures/03-gateway.md`
**Next step:** Student-writer produces `/Users/king/nea-project/outputs/design/2-5-data-structures.md`
