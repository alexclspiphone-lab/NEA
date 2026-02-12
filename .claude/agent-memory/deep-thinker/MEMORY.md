# Deep-Thinker Agent Memory

## Project Overview
- NEA project: Video learning tool pausing YouTube videos for checkpoint questions
- Student: Alejandro, Year 13, CS/Maths/Economics
- Current phase: Design (as of 2026-02-12)
- Tech stack: Python/Flask + vanilla HTML/CSS/JS + SQLite + YouTube IFrame API

## Detailed Topic Files
- [Analysis Decisions](analysis-decisions.md) — Stakeholder findings, features, tech stack, success criteria
- [Design Decisions](design-decisions.md) — Architecture, database, algorithms, UI, data structures
- [Patterns & Conventions](patterns.md) — Writing patterns, authenticity rules, scope calibration, section boundaries

## Critical Architectural Facts (Quick Reference)
- 5 subsystems, 9 routes, 4 DB tables (videos/questions/sessions/answers)
- AJAX for /watch page only; normal page loads everywhere else
- Pre-loaded checkpoints into browser memory for instant question display
- 13 success criteria: SC1-SC10 functional, SC11-SC13 non-functional
- Spec algorithm: Linear search (Group A) in checkpoint synchronization
- No OOP; procedural Flask; student-authored questions (no AI)

## Key Consistency Requirements
- DB field names (2.2): timestamp_seconds, question_text, correct_answer, feedback_text, question_type, options, is_correct, student_answer, youtube_id, etc.
- JS variables (2.3/2.5): checkpoints, nextCheckpointIndex, currentTime, player, sessionId
- Python variables (2.3/2.5): sessionId, studentAnswer, correctAnswer, totalAnswered, correctCount, percentage, videoProgress, progressList
- Naming: JS=camelCase, Python=snake_case, DB fields=snake_case, JSON preserves DB names

## Completed Sections
- Analysis: 1.1-1.7 (all complete, Band 3)
- Design: 2.1 (system overview), 2.2 (database), 2.3 (algorithms), 2.4 (UI), 2.5 (data structures), 2.6 (test strategy - deep-thinker complete, in pipeline)
- Remaining: Development/Testing/Evaluation

## 2.6 Test Strategy Key Facts
- 28 tests covering all 13 SCs, both iterative + post-development phases
- Test data uses economics theme (consistent with 2.2-2.5 examples)
- 3 reference questions: Q1 (short-answer, 45s), Q2 (short-answer, 120s), Q3 (MCQ, 195s)
- Algorithm edge cases covered: >= timing, rewind past checkpoint, single checkpoint, timestamp 0, normalisation, division-by-zero guard, weakest-first sorting
- SC2 and SC13 are qualitative/subjective tests (acknowledged as such)
- SQL injection test (T11b) framed as erroneous data, NOT security audit
- Normalisation edge cases tested in Phase 1 iterative (not separate table rows)
- Pipeline path: `/Users/king/nea-project/outputs/pipeline/design-2-6-test-strategy/`

## File Paths
- Analysis outputs: `/Users/king/nea-project/outputs/analysis/`
- Design outputs: `/Users/king/nea-project/outputs/design/`
- Pipeline working files: `/Users/king/nea-project/outputs/pipeline/`
- Pipeline 2.5: `/Users/king/nea-project/outputs/pipeline/design-2-5-data-structures/`
