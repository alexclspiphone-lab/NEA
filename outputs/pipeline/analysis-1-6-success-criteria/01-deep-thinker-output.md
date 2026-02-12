# Deep Analysis: Success Criteria for Analysis Section 1.6

**Agent**: deep-thinker
**Input**: 1.2 (Stakeholder Research), 1.3 (Existing Solutions), 1.4 (Proposed Features), Task Frame, Spec Requirements
**Output for**: spec-checker, authenticity, gateway, student-writer

---

## Section Placement

**Analysis 1.6 -- Success Criteria / Objectives**

This is squarely within Analysis. The criteria define WHAT the system must achieve, expressed as testable outcomes. They do NOT define HOW (that is Design), do NOT include test plans or test data (that is Testing), and do NOT evaluate whether criteria were met (that is Evaluation).

**Downstream impact is critical**: These exact criteria will be referenced verbatim in Testing (to construct test plans) and Evaluation (to assess whether the project succeeded). Vague criteria here cascade into weak Testing and weak Evaluation. This is the highest-leverage subsection relative to its word count.

---

## Problem Decomposition

The task has three sub-problems:

1. **Derive criteria from features**: Each of the 8 features from 1.4 must map to at least one testable criterion. Some features (F1 auto-pause, F5 progress tracking) are complex enough to warrant 2 criteria each to capture distinct testable behaviors.

2. **Ensure measurability**: Every criterion must be objectively verifiable -- a moderator reading the Testing section should be able to say "yes, this was tested" or "no, it was not." Qualitative features like "application-based questions" (F2) and "non-punitive feedback" (F6) require operationalization into concrete, observable behaviors.

3. **Balance functional and non-functional**: The spec explicitly requires a mix. Most criteria describe what the system DOES (functional), but 2-3 must describe qualities like performance, compatibility, and usability (non-functional). Non-functional criteria are an "easy marks often missed" item per the spec.

---

## Depth Assessment: Medium

This is a structured derivation task, not an open-ended design problem. The features are already defined in 1.4. The main analytical challenge is:
- Making each criterion specific enough to be unambiguously testable
- Not making them so granular they become design specifications
- Operationalizing the qualitative features (F2, F6, F7) into testable statements
- Ensuring non-functional criteria are meaningful, not generic

---

## Feature-to-Criteria Mapping

Below is the recommended set of **14 success criteria** -- 11 functional, 3 non-functional. This covers all 8 features comprehensively, with complex features (F1, F5, F7) receiving 2 criteria each where distinct behaviors warrant separate testing.

### Functional Criteria

---

**SC1: The system shall automatically pause video playback at predetermined checkpoints and display a question that the student must respond to before the video continues.**

- Maps to: F1 (Auto-pause with questions)
- Testability: Binary -- either the video pauses and blocks continuation until answered, or it does not.
- Traceability: F1 <-- Tyler ("what if it just stopped?") + 7/9 stakeholders describing forced engagement <-- Edpuzzle proving the concept works <-- passive consumption problem
- Notes: "Must respond to before the video continues" captures the FORCED aspect. Without this, a student could dismiss the question and keep watching, which defeats the purpose. Tyler was explicit: "I will always take the easy route if you let me."
- Testing difficulty: LOW. Play a video, observe whether it pauses and requires a response.

---

**SC2: The system shall support multiple checkpoints within a single video session.**

- Maps to: F1 (Auto-pause with questions) -- the sustained engagement dimension
- Testability: Load a video with 2+ checkpoints and confirm all trigger correctly in sequence.
- Traceability: F1 <-- sustained engagement throughout a video, not a single intervention <-- the passive consumption problem occurs across the full duration, not just at one moment
- Notes: This is needed separately from SC1 because a system with only one question per video would be trivially easy to endure. The whole point is that engagement is forced THROUGHOUT the video, not just once. This also distinguishes the tool from Khan Academy's approach (questions after, not during).
- Testing difficulty: LOW.

---

**SC3: Questions presented at checkpoints shall require the student to apply, explain, or connect concepts rather than solely recall definitions.**

- Maps to: F2 (Application-based questions)
- Testability: Inspect a sample of questions and verify they ask students to apply knowledge to scenarios, explain reasoning, or connect concepts -- not just recall definitions. The three verbs (apply, explain, connect) provide an operational definition.
- Traceability: F2 <-- all 9 stakeholders defining understanding as "ability to apply in new contexts" <-- Mia: "Not just 'what is the definition of...' because I can do definitions. It's the application stuff I struggle with" <-- gap in Quizlet/Anki (recall-only)
- **FLAG for spec-checker**: This is the hardest criterion to test with pure objectivity. The three verbs operationalize it reasonably well -- a tester can categorize each question as "applies/explains/connects" vs. "recalls a definition." The student-writer could acknowledge this is harder to measure precisely, which shows self-awareness and is authentic.
- Testing difficulty: MEDIUM. Requires showing sample questions and demonstrating they meet the definition.

---

**SC4: The system shall provide feedback on the student's response immediately after submission, indicating whether the answer was correct and explaining the reasoning.**

- Maps to: F3 (Immediate feedback)
- Testability: Answer a question and verify feedback appears immediately with (a) correctness indication and (b) an explanation of the reasoning.
- Traceability: F3 <-- Mia: "I wish there was something that told me during revision, not after, that I haven't actually understood it yet" <-- Khan Academy research: students who answered questions DURING videos scored significantly higher than those who answered AFTER
- Notes: "Explaining the reasoning" elevates this beyond mere correct/incorrect. Stakeholder evidence (Mia, Mrs. Patterson) emphasizes understanding WHY, not just knowing WHAT.
- Testing difficulty: LOW for correctness indication, MEDIUM for "explaining the reasoning" (requires showing the explanation is substantive).

---

**SC5: When a student answers incorrectly, the system shall provide a constructive explanation that helps them understand the correct answer, rather than simply marking them wrong.**

- Maps to: F6 (Non-punitive response handling / wrong answers lead to learning)
- Testability: Deliberately answer incorrectly and verify the response includes an explanation of the correct answer, not just "Wrong" or a negative indicator.
- Traceability: F6 <-- Mrs. Patterson's "learning requires discomfort" balanced against Jordan's rejection of punitive experience <-- Mia's need for guidance, not judgment
- Notes: This is distinct from SC4. SC4 verifies feedback EXISTS for all answers. SC5 verifies its QUALITY specifically for wrong answers. This distinction matters because the Mrs. Patterson / Jordan tension is a central research finding -- the system must challenge without punishing.
- Testing difficulty: MEDIUM. Best demonstrated with screenshots of actual wrong-answer feedback showing explanatory content.

---

**SC6: The system shall allow the student to select which video they want to study, rather than requiring pre-assigned content.**

- Maps to: F4 (Student-directed content)
- Testability: Binary -- can a student provide/select a video and begin a session with it?
- Traceability: F4 <-- Edpuzzle's fatal limitation (teacher must set up everything) <-- Jordan: "anything that feels like school" <-- student autonomy as essential for voluntary adoption
- Testing difficulty: LOW.

---

**SC7: The system shall be compatible with YouTube videos as the primary content source.**

- Maps to: F8 (Works with existing YouTube content)
- Testability: Load a real YouTube video URL and confirm it plays within the system with checkpoints functional.
- Traceability: F8 <-- students already use YouTube channels (Freesciencelessons, TLMaths, Cognito) <-- integration with existing workflows, not replacement (Priya, Marcus)
- Notes: Distinct from SC6. SC6 tests student CHOICE; SC7 tests PLATFORM COMPATIBILITY. A system could let students choose from a pre-loaded library (SC6 pass, SC7 fail) or could work with YouTube but only teacher-selected videos (SC7 pass, SC6 fail).
- Testing difficulty: LOW-MEDIUM. May involve YouTube embed constraints that need verification.

---

**SC8: The system shall provide a way for questions to be created and associated with specific timestamps in a video.**

- Maps to: F1 (Auto-pause with questions) + F4 (Student-directed content) -- the content creation dimension
- Testability: Can a user create a question and link it to a specific point in a video? Demonstrate by creating a question at a chosen timestamp.
- Traceability: F1 + F4 <-- if students choose their own videos (F4), questions cannot all be pre-loaded for every possible YouTube video <-- the entire Edpuzzle critique is that teachers must create questions; if this system also requires someone to pre-load questions for every video, it has not solved the problem
- Notes: This criterion closes a critical logical gap. Without it, the system could theoretically pass SC1 with hardcoded questions for one specific video. With student-chosen content (SC6), there MUST be a mechanism to create questions for any video.
- Testing difficulty: LOW-MEDIUM. Demonstrate the question creation flow.

---

**SC9: The system shall record the student's performance on each question and store this data across multiple sessions.**

- Maps to: F5 (Progress tracking across sessions) -- the persistence dimension
- Testability: Complete a session, close the application, reopen it, and verify previous results are still accessible.
- Traceability: F5 <-- Aisha needing to know when to stop revising <-- Mia needing evidence that revision is working <-- Tyler wanting visible progress <-- revision is a "guessing game" without data
- Testing difficulty: LOW-MEDIUM. Requires testing data persistence across sessions.

---

**SC10: The system shall display a summary of the student's performance, showing which questions were answered correctly and incorrectly.**

- Maps to: F5 (Progress tracking across sessions) -- the display dimension
- Testability: After completing questions, verify a summary screen shows results with a correct/incorrect breakdown.
- Traceability: F5 <-- Aisha's need to know when she has done "enough" <-- Mia's inability to self-diagnose understanding gaps <-- progress visibility as motivational tool (Tyler)
- Notes: Distinct from SC9. SC9 tests that data PERSISTS; SC10 tests that it is PRESENTED to the user. Storage without display is useless. A system could store everything in a database but never show the student (SC9 pass, SC10 fail).
- Testing difficulty: LOW.

---

**SC11: The system shall display a session completion summary when all checkpoints in a video have been answered, showing the student's results for that session.**

- Maps to: F7 (Session commitment / encourages session completion)
- Testability: Complete all checkpoints in a video and verify a completion summary appears.
- Traceability: F7 <-- Tyler describing needing "something external to keep him on track" <-- passive consumption manifesting as abandoning videos partway through <-- providing closure and evidence of active engagement
- Notes: "Encourages session completion" is subjective, so this criterion operationalizes it as a concrete, observable behavior: the presence of a completion summary. The summary itself serves the encouragement function (it rewards finishing) without requiring subjective quality judgment.
- Testing difficulty: LOW.

---

### Non-Functional Criteria

---

**SC12: The system shall load and display a question within 3 seconds of the video pausing at a checkpoint.**

- Maps to: F1 performance dimension + Stakeholder constraint C1 (time efficiency)
- Testability: Time the interval between video pause and question display. Pass if under 3 seconds.
- Traceability: C1 <-- high achievers reject friction (Priya, Marcus would not tolerate sluggishness) <-- competing with entertainment platforms that are instant
- Notes: 3 seconds is generous enough to be achievable for a Year 13 student's implementation, tight enough to feel responsive. Web usability research generally cites 3 seconds as the threshold where users perceive delay.
- Testing difficulty: LOW. Stopwatch or browser dev tools.

---

**SC13: The system shall function correctly on at least two major web browsers (e.g., Chrome and Firefox).**

- Maps to: General accessibility + F8 (YouTube compatibility implies web-based)
- Testability: Run through a standard test sequence on Chrome and Firefox, verify identical core behavior.
- Traceability: Students use different devices and browsers <-- ensuring the tool is accessible regardless of setup <-- the spec requirements document explicitly calls out browser compatibility as an example non-functional criterion
- Testing difficulty: MEDIUM. Requires systematic cross-browser testing.

---

**SC14: A new user shall be able to start their first video session without requiring external instructions or training.**

- Maps to: General usability + Jordan's "feels like school" concern + Tyler's tool fatigue
- Testability: Give the system to someone who has never used it and observe whether they can start a session without guidance. Alternatively: verify that all core functions are accessible from clearly labelled on-screen controls.
- Traceability: C1 (time efficiency) + Jordan's rejection of complex tools + Tyler's decision paralysis from too many tools <-- if setup is complex, adoption fails
- Notes: This operationalizes "user-friendly" without using that vague phrase. The observation-based test (having a peer attempt to use the system) is actually excellent evidence for the Testing section -- it shows real user testing, not just developer testing. Alejandro should plan for this.
- Testing difficulty: MEDIUM-HIGH. Requires a usability observation, which is harder to document rigorously than functional tests -- but highly valuable.

---

## Coverage Verification

| Feature (from 1.4) | Criteria Covering It | Coverage Quality |
|---|---|---|
| F1: Auto-pause with questions | SC1, SC2, SC8, SC12 | Strong -- behavior, multiplicity, content creation, and performance |
| F2: Application-based questions | SC3 | Adequate -- single criterion with operationalized definition |
| F3: Immediate feedback | SC4 | Adequate -- covers both correctness and explanation |
| F4: Student-directed content | SC6, SC8 | Strong -- choice mechanism + content creation |
| F5: Progress tracking over time | SC9, SC10 | Strong -- split into persistence and display |
| F6: Non-punitive response handling | SC5 | Adequate -- tests feedback quality for wrong answers |
| F7: Session completion encouragement | SC11 | Adequate -- operationalized as completion summary |
| F8: Works with YouTube content | SC7 | Adequate -- tests platform compatibility |

**All 8 features have at least one criterion. No feature is uncovered.**
**Total: 14 criteria (11 functional + 3 non-functional). Comfortably within the 8-15 range.**

---

## Flags and Concerns

### [FLAG: SC3 measurability -- acceptable risk]
"Application-based questions" requires some qualitative judgment in Testing. However, the three verbs (apply, explain, connect) provide an operational definition, and the Testing section can demonstrate this with categorized sample questions. The student-writer could acknowledge this is harder to measure, which shows self-awareness. Trying to make it more quantified ("50% of questions shall be application-based") introduces an arbitrary threshold that feels manufactured.

### [FLAG: SC14 requires usability testing -- plan ahead]
The student-writer should be aware that this criterion requires asking a peer to test the system and documenting the result. This is actually excellent evidence for Testing (shows real user testing), but Alejandro needs to plan for it. Worth flagging to the gateway agent.

### [FLAG: SC8 closes a critical logical gap]
Without a criterion for question creation, the system could pass SC1 with hardcoded questions for one specific video -- which would defeat the entire purpose of student-directed content (SC6, SC7). SC8 ensures the system can work with ANY video the student chooses. Spec-checker should confirm this is the right level of abstraction and does not cross into Design.

### [FLAG: Word budget is tight -- format matters]
14 criteria in 200-400 words means roughly 15-28 words per criterion. The student-writer should present these as a concise numbered list with "The system shall..." format. A one-sentence introduction ("Before building this, I need to define what success looks like -- specific things I can test the finished product against") and no per-criterion justification paragraphs. Traceability is implicit from the structure of the entire Analysis, not restated here.

### [CONFIRMED: All criteria achievable by Year 13 student]
None of these criteria require machine learning, complex distributed systems, or advanced optimization. SC8 (question creation) requires a data entry interface, not AI generation. SC12 (3-second performance) is achievable with standard web technologies. SC13 (browser compatibility) requires basic cross-browser testing, not framework-level expertise.

---

## Guidance for Downstream Agents

### For spec-checker
Pay particular attention to:
- SC3 (application questions) -- is the measurability framing sufficient?
- SC5 vs SC4 -- is the distinction between general feedback and wrong-answer feedback clear enough?
- SC8 (question creation) -- is this the right level of abstraction, or does it cross into Design territory?
- SC11 (session completion) -- is "completion summary" concrete enough, or still too vague?

### For authenticity agent
- The "The system shall..." language is appropriate and expected in a success criteria section -- this is one place where formal language is standard, even for a Year 13 student.
- One honest metacomment about SC3 being harder to measure would be authentic and show genuine reflection.
- The criteria should feel like they flow naturally from 1.4, not like a disconnected spec document.

### For student-writer
1. **Format**: Numbered list, "The system shall..." language, one criterion per item. No paragraph justifications.
2. **Opening**: 1-2 sentences bridging from 1.4 ("Before I start building this, I need to be specific about what success looks like -- criteria I can actually test the finished product against."). Natural, not mechanical.
3. **Grouping options**: Either a flat numbered list (saves words) or grouped by feature cluster (Core Mechanism: SC1-SC5, Student Autonomy: SC6-SC8, Sustained Engagement: SC9-SC11, Non-Functional: SC12-SC14) to mirror 1.4's structure. Both are valid.
4. **Closing**: One sentence acknowledging these will be tested formally. ("I will test each of these criteria against the finished system in the Testing section.") Sets up the forward reference.
5. **Do NOT**: Include per-criterion justifications (wastes budget), test methods (that is Testing), or evaluation of success (that is Evaluation).
6. **Word budget estimate**: 14 criteria at ~20 words each = ~280 words of criteria + ~40 words of framing = ~320 words. Well within 200-400.

---

## Recommendation

**Proceed with 14 criteria (11 functional + 3 non-functional) as detailed above.**

Reasoning chain:
1. 8 features from 1.4 --> each needs at least 1 criterion --> minimum 8
2. F1 (auto-pause) is complex enough for 2 criteria (SC1 behavior + SC2 multiplicity) --> 9
3. F5 (progress tracking) requires separate persistence and display testing (SC9 + SC10) --> 10
4. SC8 (question creation) closes a logical gap that would otherwise make student-chosen content untestable --> 11
5. 3 non-functional criteria (performance, compatibility, usability) hit the "easy marks" requirement --> 14 total
6. 14 sits comfortably in the 8-15 range
7. At 200-400 words, 14 concise criteria plus brief framing is achievable at ~320 words

---

## Status: [STATUS: ready]

The criteria are fully derived, traced, and coverage-verified. All 8 features from 1.4 are covered. The work can proceed to spec-checker and authenticity validation, then to gateway and student-writer.
