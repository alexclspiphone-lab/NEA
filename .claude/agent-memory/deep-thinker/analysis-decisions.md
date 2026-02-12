# Analysis Phase Decisions (Detailed)

## Key Stakeholder Research Findings (Analysis 1.2)
- **CRITICAL**: 7 of 9 stakeholders independently described "forced engagement during video" concept UNPROMPTED
- The "familiarity-understanding gap" is universal (9/9 stakeholders)
- High achievers also vulnerable to passive consumption (Priya zones out, Marcus memorizes without understanding)
- Critical tension: Mrs. Patterson says revision must be uncomfortable; Jordan won't use anything that feels like school
- Tyler (low achiever) has sophisticated metacognitive insight but execution gap
- Mia (low achiever) cannot self-diagnose, only discovers gaps during exam
- All 3 teachers describe identical pattern using different metaphors
- Universal agreement: understanding = ability to apply in new contexts

## Recurring Stakeholder Constraints (C1-C7)
1. Time efficiency (high achievers reject friction)
2. Application questions, not recall (all groups)
3. Non-punitive feedback (low achievers, especially Mia)
4. Integration with existing workflows (Priya, Marcus)
5. Engagement verification that cannot be gamed (Mr. Chen, Tyler)
6. Visible progress tracking (Mia, Tyler, Aisha)
7. Commitment mechanism to prevent tab-switching (Tyler)

## Key Analysis 1.3 Findings (Existing Solutions)
- Edpuzzle is proof-of-concept, not competitor (teacher-dependent limitation)
- Gap is an empty intersection: video engagement + active learning + student-initiated = nothing
- Khan Academy research: guiding questions during videos = significantly higher scores
- No tool meets more than 3/7 constraints

## Key Analysis 1.4 Decisions (Proposed Features)
- 8 features (F1-F8), all traceable to C1-C7
- 3 clusters: Core mechanism (F1,F2,F3), Student autonomy (F4,F8), Sustained engagement (F5,F6,F7)
- Excluded: Adaptive difficulty, spaced repetition, social features, teacher dashboard

## Key Analysis 1.5 Decisions (Tech Stack)
- Python 3.x (Flask) + vanilla HTML/CSS/JS + SQLite + YouTube IFrame Player API
- YouTube API requires JS in browser — drives dual-language architecture
- Flask over Django (overkill), SQLite over MySQL (sufficient), Vanilla JS over React (student's own code)

## Key Analysis 1.6 Decisions (Success Criteria)
- 13 criteria: SC1-SC10 functional, SC11-SC13 non-functional
- SC1 auto-pause, SC2 application questions, SC3 immediate feedback, SC4 constructive wrong-answer feedback
- SC5 video selection, SC6 YouTube compatibility, SC7 session summary, SC8 cross-session progress
- SC9 completion indicator, SC10 question creation, SC11 3-sec load, SC12 two browsers, SC13 no-instructions UI

## Final Review Findings
- Analysis is Band 3 (8-9 range)
- Primary vulnerability: Question authorship bottleneck
- Examiner's top question: "How do questions get into the system?"
