# Workflow Orchestrator Memory

## Project Progress
- **Analysis section**: COMPLETE (7 subsections, all final outputs in /outputs/analysis/)
- **Design section**: COMPLETE (6 subsections, all final outputs in /outputs/design/)
- **Development section**: READY TO START
  - Master plan COMPLETE (at /outputs/pipeline/development-master-plan.md)
  - Stage 1 task frame COMPLETE (at /outputs/pipeline/development-stage-1/00-task-frame.md)
  - Stages 1-8 planned and ready for execution
- **Testing/Evaluation**: Not started (depends on Development completion)

## Cross-Section Consistency (Design)
- 2.1 DFD data stores D1-D4 map 1:1 to 2.2 tables (videos, questions, sessions, answers)
- Route names consistent between 2.1 route table and 2.2 SQL query references
- Minor note: 2.1 uses F-numbers (F1-F8), 2.2 uses SC-numbers (SC1-SC13) — both valid
- Canonical naming established in consistency report for downstream agents
- Consistency report at: /outputs/pipeline/design-cross-section-consistency.md

## Canonical Database Field Names (for cross-section consistency)
- videos: video_id, youtube_id, title, channel_name, url, date_added
- questions: question_id, video_id, timestamp_seconds, question_text, correct_answer, feedback_text, question_type, options
- sessions: session_id, video_id, start_time, end_time, score, total_questions, completed
- answers: answer_id, session_id, question_id, student_answer, is_correct, answered_at

## OCR H446/03 NEA Mark Allocation
- Analysis: 1-9 marks (Band 3: 7-9)
- Design: 1-12 marks (Band 3: 9-12)
- Development: 1-25 marks
- Testing: 1-8 marks
- Evaluation: 1-6 marks
- Total: 70 marks

## Design Section Key Findings
- Design is 12 marks, NOT 15 (some web sources were wrong; spec-checker agent file confirmed 1-12)
- OCR spec breaks Design into: decomposition, solution description, algorithms, data structures, UI, test strategy
- Test plan/strategy is assessed WITHIN Design, not in Testing (Testing = test evidence/screenshots)
- Must include at least one specification algorithm (search/sort) for higher marks
- Specification algorithms: linear search, binary search, bubble/insertion/merge/quick sort, Dijkstra, A*, PageRank
- Normalization to 3NF is a strong differentiator for database design
- Pseudocode must follow OCR conventions (WHILE/FOR/IF/FUNCTION keywords, indentation)

## Design Section Structure (6 subsections)
1. 2.1 System Overview & Decomposition (500-700 words)
2. 2.2 Database Design (600-900 words)
3. 2.3 Key Algorithms (700-1000 words)
4. 2.4 User Interface Design (500-700 words)
5. 2.5 Data Structures & Key Variables (400-600 words)
6. 2.6 Test Strategy (400-600 words)
Total: 3,100-4,500 words + diagrams, ~12-18 pages

## Development Section Structure (8 stages)
1. 3.1 Database Setup (4 tables, constraints)
2. 3.2 Video Entry & Storage (/ route, URL parsing)
3. 3.3 Question Creation (/create/<video_id>)
4. 3.4 Video Playback & Checkpoints (/watch/, /api/checkpoints/, YouTube IFrame API)
5. 3.5 Answer Submission & Feedback (/api/submit-answer)
6. 3.6 Session Completion & Summary (/api/complete-session, /summary/)
7. 3.7 Progress Tracking (/progress)
8. 3.8 Cross-Browser Testing & Polish
Total: ~3,000-5,000 words prose + code blocks

## Workflow Patterns That Worked
**Analysis/Design:**
- STRICT spec-checker mode essential for technical sections
- CRITICAL authenticity mode needed for sections most scrutinized (stakeholder research, code)
- Parallel spec-checker + authenticity saves time without quality loss
- Master plan format (with quality gates, dependencies, conditional routing) was effective
- Pipeline folder structure: /outputs/pipeline/{section}-{num}-{name}/

**Development (different workflow):**
- NO multi-agent pipeline (no deep-thinker/synthesizer/gateway)
- Code written FIRST, then documented AFTER
- Single-agent pipeline: development-documenter only
- Workflow: write code → test it → invoke documenter → produces NEA write-up
- Each of 8 stages is independent pipeline run with own task frame
- Development-documenter reads actual code files and Design sections, produces interleaved code+prose

## Scope Calibration Notes
- Over-engineering is the #1 risk for Design (enterprise patterns, formal UML, advanced design patterns)
- Under-engineering risk: plain English algorithms, no diagrams, no validation
- Sweet spot: 4 database tables normalized to 3NF, pseudocode + 1 flowchart, 4-5 wireframes
- OOP: include only if genuinely used in implementation (Flask is primarily procedural)

## Key File Paths
- Analysis outputs: /Users/king/nea-project/outputs/analysis/1-{N}-{name}.md
- Design outputs: /Users/king/nea-project/outputs/design/2-{N}-{name}.md
- Development outputs: /Users/king/nea-project/outputs/development/3-{N}-{name}.md
- Application code: /Users/king/nea-project/app/ (app.py, database.py, static/, templates/)
- Database file: /Users/king/nea-project/app/video_learning.db
- Pipeline working: /Users/king/nea-project/outputs/pipeline/{section}-{stage}/
- Master plans: /Users/king/nea-project/outputs/pipeline/{section}-master-plan.md
- Agent definitions: /Users/king/nea-project/.claude/agents/
- Pipeline protocol: /Users/king/nea-project/outputs/pipeline/PIPELINE.md

## Tech Stack (Confirmed in Analysis 1.5)
- Backend: Python + Flask
- Database: SQLite (via sqlite3)
- Frontend: HTML, CSS, vanilla JavaScript
- API: YouTube IFrame Player API
- Dev environment: VS Code on macOS
- Target browsers: Chrome (primary), Firefox

## 13 Success Criteria (from Analysis 1.6)
Functional: checkpoint pause, application questions, immediate feedback, constructive wrong-answer feedback, video selection, YouTube works, session summary, progress tracking, completion indicator, question creation mechanism
Non-functional: 3-sec question load, Chrome+Firefox compatibility, no-instructions navigation
