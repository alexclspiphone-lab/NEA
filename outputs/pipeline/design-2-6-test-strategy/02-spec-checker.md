# Spec Compliance Report: 2.6 Test Strategy

**NEA Section**: Design (2.6 — Test Strategy)
**Content Summary**: Comprehensive test plan with 28 tests covering all 13 success criteria using normal, boundary, and erroneous data types, with two-phase testing strategy (iterative + post-development), specific test data, and justification for test data choices.
**Overall Status**: [STATUS: approved]

---

## Mark Scheme Alignment

**Target Band**: Band 3 (9-12 marks out of 12 for Design)
**Current Assessment**: Band 3 (10-11/12) — securely within top band
**Mark Scheme References**: OCR H446 AO3 Design Band 3 descriptor: "A clear test strategy identifying test data for both iterative development and post-development testing, with justification for the choice of test data."

### Specific Criteria Addressed:

✅ **"Clear test strategy"** — Two-phase approach (iterative during development, post-development systematic end-to-end) is explained with distinct purposes for each phase.

✅ **"Identifying test data"** — All 28 tests include SPECIFIC test data: exact route names, exact YouTube video references, exact question text, exact answer strings, exact timestamps. NO vague "some data" descriptions.

✅ **"Both iterative development and post-development testing"** — Both phases are described. Iterative testing section outlines 8 development stages with testing at each stage. Post-development table contains 28 tests mapped to Phase 1 (iterative) or Phase 2 (post-development).

✅ **"Justification for the choice of test data"** — Separate justification section explains WHY normal/boundary/erroneous categories exist and what each reveals about system robustness.

---

## STRICT MODE CHECK RESULTS

### 1. All 13 SCs Covered? ✅ PASS

**Mapping:**

| SC# | Test Numbers | Count |
|-----|--------------|-------|
| SC1 (Checkpoint pause) | T01, T02, T03 | 3 |
| SC2 (Application questions) | T04 | 1 |
| SC3 (Immediate feedback) | T05, T06 | 2 |
| SC4 (Constructive feedback) | T07, T08 | 2 |
| SC5 (Video selection) | T09, T10, T11, T11b | 4 |
| SC6 (YouTube works) | T12, T13 | 2 |
| SC7 (Session summary) | T14, T15 | 2 |
| SC8 (Progress tracking) | T16, T17 | 2 |
| SC9 (Completion indicator) | T18, T19 | 2 |
| SC10 (Question creation) | T20, T21, T22 | 3 |
| SC11 (3-second load) | T23, T24 | 2 |
| SC12 (Chrome + Firefox) | T25, T26 | 2 |
| SC13 (No-instructions UI) | T27 | 1 |

**Total: 28 tests**

Every success criterion has at least one test. Most have 2-3 tests. SC5 has 4 tests (including the SQL injection test). This is comprehensive without being excessive.

---

### 2. All Three Data Types Present? ✅ PASS

**Count by type:**
- Normal: 14 tests (T01, T04, T05, T06, T07, T08, T09, T12, T14, T16, T17, T18, T20, T25, T26)
- Boundary: 7 tests (T02, T03, T10, T15, T19, T21)
- Erroneous: 4 tests (T11, T11b, T13, T22)
- Performance: 2 tests (T23, T24)
- Compatibility: 2 tests (T25, T26) — these are also counted as Normal above
- Usability: 1 test (T27)

**Normal, boundary, AND erroneous data types are all present.** The distribution is appropriate: normal data dominates (this is expected behaviour testing), boundary tests hit edge cases, erroneous tests verify validation.

---

### 3. Test Data is SPECIFIC? ✅ PASS

**Examples of specificity:**

| Test | Specific Data | Why This Is Good |
|------|---------------|------------------|
| T01 | "Q1 (45s), Q2 (120s), Q3 (195s)" | Exact timestamps provided |
| T05 | "type 'As price increases, quantity supplied increases'" | Exact answer string |
| T07 | "type 'oligopoly' and click [Submit Answer]. Correct answer is 'monopoly'" | Exact incorrect answer, exact correct answer |
| T09 | "paste `https://www.youtube.com/watch?v=[TEST_VIDEO_ID]`" | Exact URL format |
| T11 | "paste `https://www.vimeo.com/123456789`" | Exact erroneous URL |
| T11b | "type `'; DROP TABLE videos; --`" | Exact SQL injection string |
| T20 | Full question specification with all fields | Exact question_text, correct_answer, feedback_text |
| T22 | "leave the Question text field blank" | Exact field to test |

**NO vague descriptions.** Every test specifies what data to use, what action to take, and what outcome to expect.

The use of `[TEST_VIDEO_ID]` as a placeholder is acceptable and explicitly justified (lines 56-57): "The specific YouTube video ID will be confirmed during development (any stable public economics video works -- the system is video-agnostic)."

---

### 4. Both Phases Described? ✅ PASS

**Phase 1: Iterative Testing (during development)** — Lines 33-44 describe the purpose and approach. Lines 242-264 provide the detailed 8-stage iterative strategy:
1. Database setup (test constraints)
2. Video entry and storage (routes `/`, T09, T11)
3. Question creation (`/create/<video_id>`, T20, T22)
4. Video playback with checkpoints (T12, checkpoint synchronisation, normalisation edge cases)
5. Answer submission and feedback (`/api/submit-answer`, T05, T06, T07, T08)
6. Session completion and summary (T14, T18)
7. Progress tracking (T16, T17)
8. Cross-browser testing (T25, T26)

**Phase 2: Post-Development Testing (after system is complete)** — Lines 40-44 describe systematic end-to-end testing against all 13 SCs. The test plan table (lines 63-152) marks each test as Phase 1 or Phase 2 in the final column.

**Why two phases is justified:** Lines 43-44: "Iterative testing catches component-level bugs cheaply. Post-development testing catches integration bugs -- problems that only appear when components interact. Neither phase alone is sufficient."

---

### 5. Test Data JUSTIFIED? ✅ PASS

Lines 230-239 provide a clear, student-appropriate justification for the three data categories:

- **Normal data** (lines 234-235): "represents typical, expected inputs... confirms the system works under standard conditions."
- **Boundary data** (lines 237-238): "targets edge cases at the limits of valid input... test the system's behaviour at the extremes where bugs are most likely to hide."
- **Erroneous data** (lines 240-241): "represents invalid inputs that the system must reject gracefully... verify that the system shows helpful error messages instead of crashing."

The justification explicitly connects erroneous testing to the validation rules from 2.5 (line 240) and uses concrete examples (timestamp 0, SQL injection) to illustrate why each category matters.

---

### 6. Cross-Section Consistency: ✅ PASS

#### 6a. Route Names Match 2.1

Verified against reference sheet Section A:

| Test | Route Referenced | Match? |
|------|------------------|--------|
| T01, T02, T03, T12, T23, T24 | `/watch/<video_id>` | ✅ |
| T05, T06, T07, T08 | `/api/submit-answer` | ✅ |
| T09, T10, T11, T11b | `/` (home page) | ✅ |
| T14, T15 | `/summary/<session_id>` | ✅ |
| T16, T17 | `/progress` | ✅ |
| T18 | `/api/complete-session` | ✅ |
| T20, T21, T22 | `/create/<video_id>` | ✅ |
| T23, T24 | `/api/checkpoints/<video_id>` | ✅ |

All route names match 2.1 exactly.

#### 6b. Button/Element Labels Match 2.4 Wireframes

Verified against reference sheet Section B:

| Test | UI Element Referenced | Match? |
|------|-----------------------|--------|
| T01, T02 | "Question X of 3" counter | ✅ (Figure 2.4c) |
| T05, T06, T07, T08 | [Submit Answer] button | ✅ (Figure 2.4d) |
| T07, T08, T18 | [Continue Watching] button | ✅ (Figure 2.4e) |
| T09, T10, T11 | [Go] button | ✅ (Figure 2.4a) |
| T20, T21, T22 | [Save Question] button | ✅ (Figure 2.4b) |
| T27 | All on-screen labels and buttons | ✅ (mentions specific labels from 2.4) |

All UI labels match 2.4 wireframes exactly.

#### 6c. Algorithm Edge Cases from 2.3 Tested

Verified against reference sheet Section C:

| Edge Case | Test | Coverage |
|-----------|------|----------|
| `>=` timing (not `==`) | T01, T21 | ✅ T01 verifies checkpoints trigger even if polled slightly after exact second. T21 tests timestamp 0. |
| Already-triggered checkpoints | T03 | ✅ Rewinding past answered checkpoint does not re-trigger. |
| All checkpoints done | T01, T18 | ✅ Session completion after final checkpoint. |
| Single checkpoint boundary | T02, T19 | ✅ Video with exactly 1 question. |
| Case insensitivity | Iterative Phase 1 | ✅ Mentioned in lines 253-257 (Stage 4). |
| Trailing whitespace/punctuation | Iterative Phase 1 | ✅ Mentioned in lines 254-256. |
| Normalisation does NOT fix partial matches | Iterative Phase 1 | ✅ Mentioned in line 256. |
| MCQ exact match (no normalisation) | T06, T08 | ✅ MCQ tests use radio button selections. |
| Score storage as raw count | T14 | ✅ "2 / 3 correct (67%)" shows both raw and percentage. |
| Weakest-first sorting | T17 | ✅ Two videos with different scores, verify ordering. |

All major algorithm edge cases from 2.3 are covered. The normalisation edge cases (case, whitespace, punctuation, partial match) are correctly placed in the iterative phase (component-level testing) rather than the post-development table (end-to-end testing). This shows good understanding of what belongs where.

#### 6d. Validation Rules from 2.5 Have Corresponding Erroneous Tests

Verified against reference sheet Section D:

| Validation Rule | Test | Coverage |
|-----------------|------|----------|
| V1: YouTube URL not empty | T11 (partially) | ⚠️ Non-YouTube URL tested; empty URL not explicitly tested. Client-side validation prevents empty submission, so this is acceptable. |
| V2: Valid 11-char YouTube ID | T11 | ✅ Non-YouTube domain fails regex. |
| V3: YouTube URL format regex | T09, T10, T11 | ✅ Full URL, short URL, non-YouTube. |
| V4: youtu.be short format accepted | T10 | ✅ Boundary test for short format. |
| V5: Student answer not empty | Iterative Phase 1 | ✅ Mentioned in line 221 (Section D cross-reference). |
| V7: Timestamp non-negative | Iterative Phase 1 | ✅ Mentioned in line 222 (Section D cross-reference). |
| V10: Question text not empty | T22 | ✅ Explicitly tests blank question field. |
| V12: Correct answer not empty | T22 | ✅ Note says "repeat for empty correct_answer". |
| V13: Feedback text not empty | T22 | ✅ Note says "repeat for empty feedback_text". |
| V18: SQL injection | T11b | ✅ Explicit injection attempt. |

All critical validation rules have corresponding tests. Some are in the iterative phase (component-level validation testing) rather than the post-development table, which is appropriate.

#### 6e. Field Names Match 2.2

Verified against reference sheet Section E:

| Test | Field Referenced | Match 2.2? |
|------|------------------|------------|
| T01, T02, T03, T20, T21, T22 | `timestamp_seconds` | ✅ |
| T01, T04, T20, T22 | `question_text` | ✅ |
| T05, T07, T20 | `correct_answer` | ✅ |
| T07, T08, T20 | `feedback_text` | ✅ |
| T03, T20 | `question_type` | ✅ |
| T03, T20 | `options` | ✅ (MCQ field) |
| T09 | `youtube_id`, `title`, `channel_name` | ✅ |
| T14 | `score`, `total_questions` | ✅ |
| T18 | `completed` | ✅ |
| T05, T07, T08 | `is_correct` | ✅ |

All field names match the database schema from 2.2 exactly.

---

### 7. A-Level Appropriate? ✅ PASS

**What the content includes (appropriate):**
- Manual testing approach
- Browser developer tools for performance testing (line 137: "Using browser developer tools (Network tab)")
- Informal usability testing (line 151: "Ask someone unfamiliar with the tool")
- Reproducible test data with specific values
- Normal/boundary/erroneous data categories (standard A-level testing terminology)
- Two-phase testing (iterative + post-development)

**What the content does NOT include (correctly avoided):**
- No automated testing frameworks (unittest, pytest, Selenium)
- No unit test code or test scripts
- No formal test coverage metrics
- No load testing or stress testing methodology
- No CI/CD pipeline references
- No formal security audit (SQL injection is framed as a single erroneous test, not penetration testing)

**Grey area items handled appropriately:**
- SQL injection test (T11b) is framed as "a single erroneous data test that demonstrates awareness of parameterized queries" (flag at line 276), NOT as comprehensive security testing.
- Performance testing uses browser dev tools (accessible to a Year 13 student), not formal benchmarking tools.
- Usability testing is informal ("ask someone unfamiliar"), not a formal UX study.

The technical depth is spot-on for Band 3 A-level: thorough without being over-engineered.

---

### 8. Test Count: ✅ PASS

**Total: 28 tests**

Task frame guidance: 25-28 tests (line 112 of task frame, line 298 of reference sheet).

28 tests is at the upper end of the recommended range. This is appropriate given:
- 13 success criteria (several require multiple tests for different data types)
- Comprehensive data type coverage (normal, boundary, erroneous)
- SQL injection test added as a bonus security awareness demonstration

The count is NOT excessive or padded. Every test serves a clear purpose and maps to a specific SC or validation rule.

---

## Technical Depth Assessment

**Level**: Appropriate (Band 3, A-level)

**Details:**

✅ **Correct complexity level:**
- Test plan uses standard software testing concepts (normal/boundary/erroneous data, iterative vs. post-development testing)
- Specific, reproducible test data (required for Band 3)
- Cross-references to design decisions from previous sections (demonstrates integrated thinking)
- Acknowledges qualitative tests (SC2, SC13) honestly rather than pretending they can be fully automated

✅ **No over-engineering:**
- No automated testing frameworks
- No formal test coverage metrics
- No load testing beyond basic performance checks
- No enterprise testing methodologies

✅ **No under-engineering:**
- Test data is SPECIFIC (actual values, not "some data")
- All 13 SCs covered
- Both testing phases described
- Justification for test data choices provided

✅ **Student-appropriate voice:**
- Lines 270, 276-277 include honest flags about test limitations ("SC2 is inherently qualitative", "This is not penetration testing")
- Iterative strategy is framed as "feature-by-feature development with testing at each stage" (student-appropriate language, not enterprise jargon)
- Justification section uses accessible explanations ("bugs are most likely to hide at the extremes")

---

## Issues Found

**None.** All STRICT MODE checks pass.

---

## What's Working Well

1. **Comprehensive SC coverage** — All 13 success criteria have corresponding tests, with appropriate distribution (2-3 tests per criterion for most SCs).

2. **Specificity of test data** — Every test includes exact values: exact route names, exact timestamps, exact question text, exact answer strings. NO vague descriptions like "test with valid data."

3. **Cross-section consistency** — Route names match 2.1, field names match 2.2, algorithm edge cases from 2.3 are tested, UI labels match 2.4, validation rules from 2.5 have erroneous tests. The test plan demonstrates that the student understands how all Design subsections connect.

4. **Two-phase testing strategy** — Both iterative (during development) and post-development (systematic end-to-end) phases are clearly described with distinct purposes. The iterative section provides 8 development stages, showing a logical build sequence.

5. **Test data justification** — The justification section clearly explains WHY normal/boundary/erroneous categories are used and what each reveals. This is not just "I need these for the mark scheme" — it demonstrates understanding of why different test types matter.

6. **Algorithm edge cases** — The normalisation edge cases (case, whitespace, punctuation, partial match) are correctly placed in the iterative phase (component-level testing) rather than the post-development table. This shows sophisticated understanding of testing granularity.

7. **Honest acknowledgment of limitations** — The flags at lines 270-279 acknowledge that SC2 (question quality) and SC13 (usability) are qualitative tests, that the SQL injection test is not comprehensive security testing, and that test video stability depends on YouTube. This honesty is a Band 3 marker — it shows the student understands the constraints of their testing approach.

8. **SQL injection test** — T11b demonstrates security awareness without over-engineering. It is framed as a single erroneous data test to verify parameterized queries, not as penetration testing.

9. **Performance testing** — SC11 tests (T23, T24) use browser developer tools (accessible to a student) and acknowledge the pre-loading design decision from 2.1. This shows how design decisions affect testing strategy.

10. **Test plan table structure** — The table format (Test #, SC#, Description, Type, Test Data, Expected Outcome, Phase) provides all information a tester would need to execute each test. The table is reproducible.

---

## Recommended Adjustments

**None.**

All STRICT MODE requirements are met. The content is ready to proceed to the gateway.

---

## Additional Notes for Gateway/Student-Writer

### 1. Presentation Order

The deep-thinker has structured the content in this order:
1. Testing Approach Overview (two-phase strategy, why two phases)
2. Complete Test Plan Table (28 tests)
3. Test Data Justification (normal/boundary/erroneous)
4. Iterative Testing Strategy (8 development stages)

This is a logical order. The student-writer should follow this structure.

### 2. Test Data Context Block

Lines 49-58 provide a "Test Data Context" block that explains the three pre-created test questions (Q1, Q2, Q3) used throughout the test plan. This block should appear BEFORE the test plan table in the student-written version. It makes the table more readable by avoiding repetition of full question text in every test.

### 3. Table Formatting

The test plan table (lines 63-152) should be presented as a single table in the student-written version, not split by SC groups. The grouping headers (e.g., "### SC1: Checkpoint Pause (3 tests)") are for pipeline readability; the student output should be one continuous table.

### 4. T11b Placement

Test T11b (SQL injection) is listed separately in lines 157-160 with a note that it could be folded into the main table or kept as a 28th test. **Recommendation:** Keep it as the 28th test in the main table, placed after T27. This makes the total count clean (28) and avoids disrupting the SC5 grouping.

### 5. Distribution Summary Table

The distribution summary table (lines 167-184) is pipeline infrastructure. The student-writer does NOT need to include this table in the final 2.6 output. The test plan table itself is sufficient.

### 6. Algorithm Edge Cases Covered Table

The table at lines 189-206 is also pipeline infrastructure (cross-reference for spec-checker). The student-writer does NOT need to include this table. The iterative testing strategy section (Stage 4, lines 252-257) mentions the normalisation edge cases in prose, which is sufficient.

### 7. Validation Rules Covered Table

The table at lines 211-227 is pipeline infrastructure. The student-writer does NOT need to include this table. The test plan itself provides the coverage.

### 8. Flags Section

The flags section (lines 267-279) is for the spec-checker and gateway. The student-writer should NOT include a "Flags & Concerns" section in the final output. However, the flags inform how certain tests should be framed:
- T04 and T27 should be presented as manual review checks, not binary pass/fail tests.
- T11b should be framed as "I included a SQL injection string as erroneous test data to verify that my parameterized queries handle it safely."
- The iterative section should note that if the test video becomes unavailable, any public YouTube video can be substituted.

### 9. Word Count Target

Task frame specifies 400-600 words prose + test plan table (20-30 rows).

**Current word counts (estimated from deep-thinker output):**
- Testing Approach Overview: ~175 words (lines 33-44)
- Test Data Justification: ~130 words (lines 230-239)
- Iterative Testing Strategy: ~300 words (lines 242-264)
- **Total prose: ~605 words** (slightly over target)

The student-writer should aim for 550-600 words total by trimming slightly from the iterative section if needed (Stage 4's detailed normalisation examples could be condensed). The test plan table is 28 rows (within the 20-30 target).

### 10. Test Plan Table vs. Prose Balance

The test plan table is the centrepiece. If word count needs to be trimmed, trim from prose, NOT from the test plan table. The table must remain complete with all 28 tests and all columns (Test #, SC#, Description, Type, Test Data, Expected Outcome, Phase).

---

## Approval Decision

**APPROVED for next stage.**

All STRICT MODE checks pass. The content is comprehensive, specific, and appropriately scoped for Band 3 Design marks. The test plan covers all 13 success criteria with normal, boundary, and erroneous data types, uses specific reproducible test data, describes both testing phases clearly, justifies test data choices, and maintains perfect cross-section consistency with 2.1-2.5.

No revisions required. Proceed to gateway for writing guidance, then to student-writer for final 2.6 output.

---

## Mark Scheme Prediction

**Design Section 2.6 (as part of overall Design AO3 mark):** Band 3, 10-11/12

**Justification:**
- All Band 3 descriptors met: "clear test strategy identifying test data for both iterative development and post-development testing, with justification for the choice of test data"
- Specificity of test data (actual values, not vague descriptions) secures Band 3
- Comprehensive coverage (all 13 SCs) prevents any deductions for gaps
- Cross-section consistency (references to 2.1-2.5) demonstrates integrated design thinking
- Honest acknowledgment of qualitative test limitations (SC2, SC13) shows maturity

**Why not 12/12:** Perfect marks require perfect execution across ALL Design subsections (2.1-2.6). This is a 10-11/12 contribution from 2.6, but the overall Design mark depends on 2.1-2.5 as well. If any previous subsection has minor gaps, the overall mark may be 10/12. If all subsections are strong (which they appear to be based on the reference sheet), the overall Design mark should be 11/12.

The 1-mark deduction from 12/12 is typical of A-level NEA work — perfect marks are extremely rare and usually reserved for work that demonstrates exceptional insight or goes beyond what is explicitly required. This test plan is thorough and well-executed, but it does not exceed the spec in any notable way (which is fine — meeting the spec securely is the goal).

---

## Spec-Checker Memory Update

This review confirms the following patterns for future reference:

1. **Test plan specificity is critical for Band 3.** Every test must have actual values (exact URLs, exact question text, exact timestamps). Vague descriptions ("test with valid data") drop from Band 3 to Band 2 immediately.

2. **28 tests is appropriate for 13 success criteria** when comprehensive data type coverage is required. The 25-28 range in the task frame guidance is accurate.

3. **Iterative testing section should mention component-level tests** (like normalisation edge cases) even if they don't appear as separate rows in the post-development table. This shows understanding of testing granularity.

4. **SQL injection test is appropriate A-level content** when framed as a single erroneous data test to verify parameterized queries, NOT as comprehensive security testing.

5. **Performance testing with browser dev tools is appropriate A-level methodology.** No formal benchmarking tools needed.

6. **Qualitative tests (SC2, SC13) should be acknowledged honestly** as manual review checks, not pretended to be automated or objectively measurable.

7. **Cross-section consistency is a Band 3 requirement** that is often missed. Every route name, field name, UI label, algorithm edge case, and validation rule referenced in the test plan must match previous Design subsections EXACTLY. This test plan demonstrates perfect consistency.

Status: [STATUS: approved] — Ready for gateway.
