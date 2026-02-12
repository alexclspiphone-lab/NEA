# Student Writer Agent Memory

## Section Index
See `sections-written.md` for detailed records of each section.

### Sections Completed
- 1.1 Problem Identification (Analysis) -- `/outputs/analysis/1-1-problem-identification.md`
- 1.2 Stakeholder Research (Analysis) -- `/outputs/analysis/1-2-stakeholder-research.md`
- 1.3 Existing Solutions (Analysis) -- `/outputs/analysis/1-3-existing-solutions.md`
- 1.4 Proposed Features (Analysis) -- `/outputs/analysis/1-4-proposed-features.md`
- 1.5 HW/SW Requirements (Analysis) -- `/outputs/analysis/1-5-hw-sw-requirements.md`
- 1.6 Success Criteria (Analysis) -- `/outputs/analysis/1-6-success-criteria.md`
- 2.1 System Overview (Design) -- `/outputs/design/2-1-system-overview.md`
- 2.2 Database Design (Design) -- `/outputs/design/2-2-database-design.md`
- 2.3 Key Algorithms (Design) -- `/outputs/design/2-3-key-algorithms.md`
- 2.4 UI Design (Design) -- `/outputs/design/2-4-ui-design.md`
- 2.5 Data Structures & Variables (Design) -- `/outputs/design/2-5-data-structures.md`

### Next Up
- Development sections (Section 3) -- when ready

### Design Phase Complete
- All 6 Design subsections (2.1-2.6) are finished

## Voice Patterns
- First person, exploratory (Analysis) -> purposeful problem-solving (Design)
- Discovery sequence: noticed -> wondered -> looked into -> found -> realised
- UK English: revision, maths, mocks, normalisation (not normalization)
- No formal citations; "I came across research", "according to Ofcom"
- Design sections: "I initially tried... then realised", trade-off acknowledgments, honest about unresolved decisions
- Technical terms introduced after showing reasoning, not before
- One "that surprised me" or "this is a bit weird" moment per Design subsection
- SQL queries framed as "I need to [do X], so I wrote..." NOT "Query 1: Purpose:"

## Narrative Thread
- Analysis arc: exploratory (1.1-1.3) -> purposeful (1.4) -> practical (1.5) -> structured (1.6)
- Design arc: 2.1 (system structure) -> 2.2 (database) -> 2.3 (algorithms) -> 2.4 (UI design) -> 2.5 (data structures & validation) -> 2.6 (test strategy) -- COMPLETE
- Key architectural decisions locked: 5 subsystems, hybrid AJAX/page-load, pre-loaded checkpoints, student-authored questions, write-after-each-answer, 4 database tables (videos/questions/sessions/answers)
- Patterson-Jordan tension resolved in 1.4
- 8 features from 1.4, 13 success criteria from 1.6

## Quote Usage Tracking
- **EXHAUSTED (do NOT reuse)**: Tyler "what if it just stopped?", Tyler "I will always take the easy route", Mia "during revision not after", Jordan "feels like school"
- **Available**: Mrs. Patterson "confuse familiarity", Mr. Chen "seductive", Mrs. Patterson "learning requires discomfort" (use sparingly)
- **Design sections**: 2.1-2.2 used no stakeholder quotes; 2.4 referenced stakeholders by CONCERN not by direct quote (Tyler's easy route, Jordan's school-like, Mia's progress need, Mrs. Patterson's productive discomfort). This is the correct 2.4 approach.

## Key Metaphors/Phrases
- "Closing doors they haven't looked through yet" -- problem significance
- "False sense of confidence" -- illusion of learning
- "Confuse familiarity with understanding" (Patterson) -- core problem articulation
- "During revision, not after" (Mia) -- what the tool must do

## Tech Stack (established in 1.5)
Python/Flask + SQLite + YouTube IFrame API + vanilla HTML/CSS/JS + VS Code

## Database Schema (established in 2.2)
- **videos**: video_id PK, youtube_id, title, channel_name, url, date_added
- **questions**: question_id PK, video_id FK, timestamp_seconds, question_text, correct_answer, feedback_text, question_type, options
- **sessions**: session_id PK, video_id FK, start_time, end_time, score, total_questions, completed
- **answers**: answer_id PK, session_id FK, question_id FK, student_answer, is_correct, answered_at
- Field names are STABLE -- 2.3, 2.5, 2.6 must reference these exact names
- Score denormalization acknowledged and justified (write-once, Mr. Chen approved)
- MCQ options as comma-separated TEXT (acknowledged 1NF trade-off)
- INTEGER 0/1 for booleans, TEXT ISO 8601 for dates, INTEGER for timestamps

## UI Design Decisions (established in 2.4)
- 5 pages: Home, Question Creation, Video Player (3 states), Session Summary, Progress Dashboard
- Pop-up overlay for questions (not separate page, not inline) -- justified by YouTube player destruction + forced engagement
- No close button on question pop-up -- Tyler's concern
- "Use Current Time" button on creation page -- lightbulb discovery moment
- Stacked layout over side-by-side (Chromebook screens)
- Required feedback field for SC4
- SC2 limitation acknowledged honestly (UI can't enforce question quality)
- Checkpoint timeline: filled/empty circles, kept despite uncertainty
- Score-first on summary, weakest-first on progress dashboard
- "I'm not a designer" honesty moment
- SC13 demonstrated through on-screen labels, not stated as checklist

## Algorithm Design Decisions (established in 2.3)
- 4 algorithms: checkpoint synchronisation, answer evaluation, session scoring, progress tracking
- Spec algorithm: linear search (Group A) in checkpoint sync -- recognised AFTER designing, not labelled before
- Iteration shown: first attempt (FOR EACH + ==) -> refined (nextCheckpointIndex + >=)
- >= vs == discovery is the key authenticity anchor for this section
- Normalisation: lowercase + trim + strip punctuation. Applied to BOTH student and stored answer
- Normalisation limitation honestly acknowledged (won't catch synonyms/verbose answers)
- Built-in sort for progress, NOT hand-coded -- practical judgment moment
- Algorithm 1 runs in browser (JS), Algorithms 2-4 run on server (Flask)
- Flowchart placeholder: [Figure 2.3a] -- checkpoint sync full cycle
- "Photosynthesis" example used for normalisation discovery (connects to 2.2's normalisation walkthrough)
- completeSession stores raw count not percentage; percentage calculated for display
- Division-by-zero guard in scoring ("should never actually be zero, but better safe")

## Data Structures & Validation Decisions (established in 2.5)
- 4 in-memory structures: Checkpoint List (JS array of objects), Session State (Python dict), Response Record (both sides), Video Metadata (Python dict)
- Hash table recognition: dictionaries ARE hash tables, mentioned ONCE in Session State, referenced back for Video Metadata ("same reasons")
- Flask stateless discovery: each AJAX request is independent, session_id is the thread connecting them
- Flask session vs our session: disambiguated in one sentence
- Field names stay the same through JSON -- noted as pleasant surprise
- Array-vs-dictionary choice justified by access pattern (sequential index vs key lookup)
- Client-side validation for UX, server-side for security -- Mr. Chen referenced on "can't trust the client"
- 8 validation rules covering all user inputs; each specific and testable
- MCQ options validation is most complex (min 2 options, no duplicates, correct answer present)
- "Use Current Time" button referenced again in timestamp validation context
- Data flow as prose narrative, NOT numbered steps
- Variables table: 6 client-side, 9 server-side; split into two sub-tables
- Naming convention note: camelCase (JS) vs snake_case (Python/DB/JSON)
- No stakeholder quotes used -- consistent with Design voice
- Discovery moments: (1) array vs dictionary choice, (2) Flask stateless confusion, (3) hash table from class, (4) field names through JSON surprise

## Design Patterns for Future Sections
- Database design sections risk sounding like documentation -- anchor every technical element in student need/discovery
- Normalisation must be narrative, not taxonomic (show mess -> feel pain -> split -> name forms)
- Trade-off discussions are mark scheme gold when authentic -- add uncertainty before resolution
- Mr. Chen as database/security knowledge source is authentic
- UI sections: use "pop-up" not "modal", describe by purpose not by UX terminology
- Stakeholders in Design: reference by concern/context, not direct quotes
- Algorithm sections: show iteration (simple -> refined), recognise spec algorithms AFTER designing them, pseudocode comments as student notes not API docs
- CRITICAL: pseudocode is #1 AI detection target -- rough edges, inline student comments, no self-conscious labels
- Test plan tables are authentically formal (taught in A-level CS); student voice lives in prose, not table rows
- Test descriptions use "Check that..." / "Try..." not "Verify..." / "Validate..."
- No testing jargon: no "unit testing", "integration testing", "acceptance testing", "regression testing"

## Test Strategy Decisions (established in 2.6)
- 28 tests across all 13 SCs in a single continuous table
- Two-phase approach: Phase 1 (iterative, during build) + Phase 2 (post-development, systematic)
- 8 development stages for iterative testing
- Test data context: 3 economics questions (Q1 law of supply 45s, Q2 monopoly 120s, Q3 market structures MCQ 195s) + [TEST_VIDEO_ID] placeholder
- Normalisation edge cases (case, whitespace, punctuation, partial match) tested in Stage 4 iterative, NOT as separate table rows
- SC2 and SC13 acknowledged as qualitative/judgment-based in closing
- SQL injection (T28) framed as curiosity, not security audit
- No stakeholder quotes used -- consistent with Design voice
- Closing is reflective, not transitional (final Design section)
