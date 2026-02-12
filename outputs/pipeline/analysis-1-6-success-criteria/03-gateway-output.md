# Gateway Writing Brief: Analysis 1.6 — Success Criteria

**Agent**: gateway
**Input**: deep-thinker (01), spec-checker (02), authenticity (02), existing student-writer output, 1.4 and 1.5 final outputs
**Output for**: student-writer
**Date**: 2026-02-12

---

SECTION: Analysis 1.6 — Success Criteria

OUTCOME: This section should show that Alejandro has taken his proposed features (1.4) and translated them into a clear, complete set of testable objectives. The reader — and the moderator — should come away thinking: "This student knows exactly what 'success' means for this project, and every criterion can be verified." The section should feel like a natural codification of the thinking that has been building since 1.1, not a disconnected specification document.

---

## 1. Structure Recommendation

**Keep 13 criteria. Do not merge to 12.**

Rationale for the student-writer: The existing output already works at 13 criteria (10 functional + 3 non-functional). The spec-checker identified two possible merges (SC1+SC2 and SC4+SC5) that would bring the count to 12, but both counts are valid and within the 8-15 range. The existing output has already been validated by both spec-checker and authenticity agents. The cost of restructuring outweighs the marginal gain. The current SC3/SC4 split (feedback for all answers vs. specifically constructive wrong-answer responses) maps to a genuine stakeholder tension (Mrs. Patterson's "discomfort" vs. Jordan's rejection of punishment) and having them as separate criteria means separate tests in Testing, which strengthens downstream sections.

**Overall structure (confirmed from existing output):**

1. Opening paragraph (2-3 sentences) — bridge from 1.4, frame what success criteria are and why they matter
2. **Functional criteria:** label (bold)
3. Criteria 1-10, numbered list, "The system must..." format
4. SC2 metacomment inline (the measurability self-awareness moment)
5. **Non-functional criteria:** label (bold)
6. Criteria 11-13, numbered list continuing from above
7. Closing paragraph (2 sentences) — forward reference to Testing and Evaluation

**Word target**: 280-350 words. The existing output is approximately 310 words — right in the sweet spot. This is the shortest Analysis section and that is a strength.

---

## 2. Criteria List (Confirmed — with minor wording refinements)

The existing 13 criteria are the right criteria. Below is the confirmed list with notes on what the student-writer should check or adjust.

### Functional (1-10)

| # | Criterion (essence) | Status | Notes |
|---|---|---|---|
| 1 | Auto-pause at checkpoints; must answer before continuing | KEEP AS-IS | Core mechanism. "Predetermined checkpoint timestamps" is fine. |
| 2 | Questions must require application/explanation, not recall | KEEP AS-IS | The metacomment after this criterion is the single best line in the section. Do not touch it. |
| 3 | Immediate feedback after each answer, indicating correctness | KEEP AS-IS | Clean, testable. |
| 4 | Wrong answers get constructive response, not just "wrong" | KEEP AS-IS | Separate from #3 — different test case, different stakeholder root. |
| 5 | Students select their own videos | KEEP AS-IS | |
| 6 | Works with YouTube videos | KEEP AS-IS | |
| 7 | Session performance summary after completion | CHECK WORDING vs. #8 | Must be clearly about a single session's results. See note below. |
| 8 | Performance data stored across sessions for progress tracking | CHECK WORDING vs. #7 | Must be clearly about persistence/cross-session tracking. See note below. |
| 9 | Completion indicator when student finishes video session | CHECK WORDING vs. #7 | Must be distinct from #7. #7 = detailed performance breakdown. #9 = completion signal/closure moment. |
| 10 | Questions can be created and associated with specific timestamps | KEEP AS-IS | Closes the critical logical gap for student-directed content. |

### Non-Functional (11-13)

| # | Criterion (essence) | Status | Notes |
|---|---|---|---|
| 11 | Question loads within 3 seconds | KEEP AS-IS | Specific threshold, easily measurable. |
| 12 | Works on Chrome and Firefox | KEEP AS-IS | |
| 13 | Navigable without instructions; on-screen controls and labels | KEEP AS-IS | Will require peer testing in Testing section — student-writer should be aware this needs advance planning. |

### SC7/SC8/SC9 Distinctness — The One Wording Issue

The spec-checker and deep-thinker both flagged that criteria 7, 8, and 9 (in the existing output's numbering) risk sounding similar. They all involve "showing performance." The student-writer should ensure the wording makes clear:

- **#7 (session summary)**: After finishing a session, the student sees their results for THAT session — which questions they got right/wrong. This is the immediate "how did I do?" moment.
- **#8 (cross-session persistence)**: Data is stored and accessible ACROSS sessions. Student can come back tomorrow and see their history. This is about data surviving beyond a single use.
- **#9 (completion indicator)**: A signal that the student has finished — the closure/commitment moment. This is about session completion encouragement, NOT about detailed performance data.

In the existing output, the student-writer has these as criteria 7, 8, and 9 respectively. The wording is already fairly distinct, but the student-writer should read them back-to-back and ask: "Could a tester tell these apart without my explanation?" If any ambiguity remains, tighten the wording.

---

## 3. Voice and Tone Guidance

### Where voice lives in this section

This is one of the most structured, formal sections in the Analysis. That formality is correct and expected — "The system must..." is requirements engineering language from the A-level CS specification. A moderator would expect it here. The student's authentic voice lives in three specific places:

1. **The opening paragraph**: This is where Alejandro connects the criteria back to his research journey. It should sound like him drawing a line under the investigation and getting practical.
2. **The SC2 metacomment**: The single best authentic moment. "This one is harder to measure precisely than the others..." breaks the formal pattern just enough to show a real student thinking about their own criteria.
3. **The closing paragraph**: Forward-looking, with a characteristic hedge.

### Specific tone adjustments (from authenticity agent)

**Opening — make one phrase more natural:**

The existing opening has: "I need a set of specific, testable criteria that I can use to objectively assess the finished system."

"Objectively assess" is slightly more textbook than Alejandro's 1.5 voice. The outcome should sound more like Alejandro working something out, less like a requirements engineering slide. Something in the register of "specific criteria I can actually test the final product against" — concrete and purposeful, not academic.

**Closing — add a hedge:**

The existing closing has: "it will have successfully addressed the core problem that came out of my research."

This is more declarative than Alejandro's usual voice. In 1.4, he writes "I genuinely think this combination addresses the actual problem." That characteristic "I think" hedge should appear here too. The outcome should feel like earned confidence tempered by honest uncertainty — not absolute declaration.

**Non-functional transition — optional one-liner:**

The existing output uses just a bold label. If word count has room (and at ~310 words, it does), one natural sentence before the non-functional list would show that Alejandro understands the distinction in his own words, not just as a formatting label. Something in the register of "how well it works, not just what it does." This costs about 15 words and demonstrates CS knowledge naturally.

---

## 4. Mark Opportunities

MARK OPPORTUNITIES:

- **Band 3 Analysis (7-9 marks): "a clear and complete set of measurable and specific success criteria/objectives"** — Met. Every criterion is specific, measurable, and traceable to a feature from 1.4. Full scope coverage with no gaps.

- **Functional/non-functional split demonstrates syllabus knowledge** — The H446/01 specification includes requirements categories. Using this distinction naturally (with labels but without explaining it) shows understanding without being patronizing.

- **SC2 metacomment is a 9/9 marker** — Acknowledging that "application-based questions" is harder to measure than the other criteria, and explaining how you would actually verify it, shows self-awareness about the limits of measurability. This is the kind of metacognitive insight moderators actively look for at the top of Band 3. Do NOT cut it to save words.

- **SC10 (question creation at timestamps) demonstrates analytical depth** — Recognizing that student-directed content creates a dependency on a question creation mechanism shows genuine systems thinking. Without this criterion, the system could theoretically pass all other criteria with hardcoded questions for one specific video.

- **Cross-session persistence vs. session summary split (SC7/SC8) shows decomposition** — Recognizing that "storing data" and "displaying data" are separate testable behaviors demonstrates understanding of distinct system functions.

- **Downstream multiplier** — Every criterion here becomes a test case in Testing and an evaluation point in Evaluation. Specific criteria cascade into strong downstream sections. Vague criteria cascade into weak ones. The examiner will trace backwards from Testing to here.

---

## 5. Red Lines — What Must NOT Appear

AVOID:

- **Test plans or test data.** No "I will test this by..." or "Test data: valid URL, invalid URL, empty field." That belongs in Testing. The criteria define WHAT to verify, not HOW.
- **Implementation details.** No "using SQLite" or "with the YouTube API" or "a form with fields for..." That belongs in Design/Development.
- **Per-criterion justifications.** No paragraphs explaining why each criterion exists or which stakeholder inspired it. Traceability should be implicit from the document's position after 1.4.
- **Traceability tables or feature codes.** No "Maps to F1" or "Traces to 1.2." No coverage matrices. These are pipeline apparatus.
- **Pipeline labels or agent vocabulary.** No "FLAG," "STATUS," "operationalized," "convergence," "traceability chain," "coverage verification."
- **Over-quoting stakeholders.** Zero stakeholder quotes in this section. All useful quotes have already appeared in 1.2-1.3. The criteria stand alone.
- **Evaluation language.** No "the system successfully..." or "this was achieved." That is Evaluation's territory.
- **"Shall" instead of "must."** The deep-thinker used IEEE "shall" convention. The student-writer uses "must" throughout — more natural for Year 13.
- **Explaining what functional/non-functional means.** Alejandro labels the categories. He does not define them. A student who understands the distinction demonstrates it by using it, not by explaining it.

---

## 6. Comparison with Existing Output — What to Keep, What to Fix

The existing output at `/outputs/analysis/1-6-success-criteria.md` is strong. It was produced without formal gateway guidance but landed well. Here is a precise keep/fix assessment:

### KEEP (do not change)

- **All 13 criteria** — confirmed by spec-checker and authenticity as complete, measurable, and well-scoped
- **The SC2 metacomment** — "This one is harder to measure precisely than the others..." — the best line in the section, authenticity gold
- **"The system must..." format throughout** — consistent, correct, expected
- **Functional/Non-functional labels** — clean categorization
- **Overall structure** — intro, functional list, non-functional list, closing
- **Opening first sentence** — "Before I start designing or building anything, I need to be clear about what success actually looks like" — natural bridge from 1.4's closing
- **Bridge from 1.4** — the opening explicitly references features from 1.4 without re-listing them
- **Word count** — approximately 310 words, well within 200-400 range

### FIX (minor adjustments)

1. **Opening "objectively assess" phrase** — Replace with something more natural. Current: "I need a set of specific, testable criteria that I can use to objectively assess the finished system." Target register: "I need specific criteria I can test the final product against." The outcome should sound like a student getting practical, not an engineer citing methodology.

2. **Closing hedge** — Current: "it will have successfully addressed the core problem." Add Alejandro's characteristic "I think" hedge. Target register: "I think it will have addressed the core problem." Small change, big authenticity impact. Matches the voice pattern from 1.4's closing.

3. **Non-functional transition** — Current: just a bold label. Add one brief sentence before the non-functional list showing understanding of the distinction in student language. Something in the register of "how well it performs, not just what it does." ~15 words.

4. **SC7/SC8/SC9 distinctness check** — Read criteria 7, 8, and 9 back-to-back. Ensure the wording unambiguously distinguishes: session performance summary (#7) vs. cross-session data persistence (#8) vs. completion indicator (#9). The existing wording is close but could be tightened if any overlap is felt.

### DO NOT CHANGE (even if tempted)

- Do NOT merge criteria 3 and 4 (feedback + wrong answers). The spec-checker suggested this as an option, but the existing split is defensible, maps to distinct stakeholder tensions, and creates separate test cases downstream.
- Do NOT add per-criterion justifications. The concise format is a strength.
- Do NOT re-quote any stakeholders. The criteria stand on their own.
- Do NOT add feature codes, traceability references, or coverage tables.

---

## 7. Quality Checklist for Student-Writer

Before finalizing, verify:

- [ ] Every criterion uses "must" (not "shall," "should," or "will")
- [ ] Every criterion defines WHAT, never HOW
- [ ] No implementation details (no technology names, no database references, no API mentions)
- [ ] No test plans or test data (no "I will verify by..." or "Expected: ...")
- [ ] The SC2 metacomment is preserved exactly — it is the section's strongest mark-scoring moment
- [ ] Criteria 7, 8, and 9 are unambiguously distinct when read back-to-back
- [ ] The opening bridges naturally from 1.4's closing ("But before building anything, I need to define what success would look like")
- [ ] The closing forward-references Testing and Evaluation
- [ ] The closing includes a hedge ("I think") rather than absolute declaration
- [ ] The non-functional transition has at least a brief sentence showing understanding of the distinction
- [ ] Zero stakeholder quotes appear in this section
- [ ] Zero pipeline apparatus (FLAG, STATUS, F1-F8, traceability chains) visible
- [ ] Total word count is 280-350 words
- [ ] All 8 features from 1.4 have at least one corresponding criterion
- [ ] At least 3 non-functional criteria are present

---

## 8. Approach Guidance Summary

APPROACH GUIDANCE:

- **Framing**: Codification. This is Alejandro drawing a line under his investigation and getting precise about what "working" means. The tone shifts from exploratory (1.1-1.3) to purposeful (1.4) to structured (1.6). This is the natural endpoint of a thinking arc, not a pivot.

- **Terminology**: "Must" throughout criteria. "Specific, testable" in the opening (standard requirements language a student would learn in class). "Functional" and "non-functional" as labels without definition. "Checkpoint" (established in 1.4). "Session" (established in 1.4/1.5).

- **Structure**: Intro (2-3 sentences) -> Functional criteria (1-10, numbered, one sentence each, with SC2 metacomment inline) -> Brief non-functional transition -> Non-functional criteria (11-13) -> Closing (2 sentences).

- **Depth signals**: Go deeper on the SC2 metacomment (the measurability self-awareness). Be concise everywhere else. Success criteria SHOULD be concise — a student who pads them looks worse, not better.

AUTHENTICITY NOTES:

- The formality of "The system must..." IS authentic for this section. Do not try to make the criteria themselves sound casual.
- Voice lives in the margins: opening paragraph, SC2 metacomment, closing paragraph. These three moments are where Alejandro's personality appears.
- The opening should feel like a student getting practical after a research journey, not like a requirements engineer starting a specification.
- The closing hedge ("I think") matches a pattern established across 1.1-1.5 — Alejandro is confident but never absolute.
- The SC2 metacomment should feel like a student pausing mid-list to be honest about a difficulty, then moving on. Not a formal caveat, just a moment of candor.

SPEC REMINDERS:

- Band 3 Analysis: "a clear and complete set of measurable and specific success criteria/objectives for the proposed solution"
- 8-15 criteria required. 13 sits comfortably within range.
- Functional and non-functional mix required. 10F + 3NF exceeds the minimum.
- Every criterion must trace back to a feature from 1.4 (trace is implicit from document structure, not stated).
- Criteria define WHAT, not HOW. No implementation details.
- Criteria define WHAT TO TEST, not HOW TO TEST. No test plans.
- These criteria WILL be referenced verbatim in Testing and Evaluation. Precision here has a multiplier effect on marks.

---

**Summary for student-writer**: The existing output is strong. Apply three minor fixes (opening naturalness, closing hedge, non-functional transition sentence) and do a distinctness check on criteria 7/8/9. Everything else stays as written. This is a 15-minute revision, not a rewrite.
