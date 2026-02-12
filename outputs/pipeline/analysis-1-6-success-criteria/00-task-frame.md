# Task Frame
**Pipeline:** analysis-1-6-success-criteria
**Step:** 00
**Agent:** workflow-orchestrator

---

TASK: Define specific, measurable, testable success criteria for the proposed solution. Each criterion must trace back to a proposed feature (1.4) and ultimately to stakeholder needs (1.2) or gaps (1.3). Include both functional and non-functional criteria.

SECTION: Analysis - 1.6 Success Criteria

SPEC REQUIREMENTS:
- "A clear and complete set of measurable and specific success criteria/objectives for the proposed solution" (Band 3)
- 8-15 numbered, specific criteria
- Each criterion is measurable and testable
- Criteria cover full scope of proposed features
- Mix of functional and non-functional criteria
- Clear, unambiguous language
- Each criterion traces back to a proposed feature

SUCCESS CRITERIA:
- 8-15 numbered criteria
- Each is SMART (Specific, Measurable, Achievable, Relevant)
- Mix: mostly functional + some non-functional (performance, usability, compatibility)
- Each traces back to a feature from 1.4
- Testable — Testing section can verify each one objectively
- Language is clear: "The system shall..." or "The tool must..."
- 200-400 words

SCOPE BOUNDARIES:
- IN: Criteria list, brief explanations, traceability to features
- OUT: Test plans (Testing section), evaluation (Evaluation section), implementation details
- BOUNDARY: Criteria define WHAT to test, not HOW to test

CONSTRAINTS: CRITICAL — these criteria will be referenced in Testing and Evaluation. If vague here, those sections are weak. Getting this right has multiplier effect on marks.

AGENT SEQUENCE:
1. deep-thinker — Derive success criteria from features (1.4). Ensure traceability. Include functional + non-functional
   - Input: 1.4 output (features), 1.2 output (stakeholder needs)
   - Expected output: Numbered criteria with traceability

2. spec-checker (STRICT) + authenticity (STANDARD) — parallel validation
   - Input: deep-thinker output
   - Expected output: Approval or revision notes

3. gateway — Create writing guidance
   - Input: All upstream
   - Expected output: Writing brief

4. student-writer — Produce 1.6 content
   - Input: Gateway guidance + all upstream
   - Expected output: /outputs/analysis/1-6-success-criteria.md

CONDITIONAL ROUTES:
- IF spec-checker flags vague criteria → deep-thinker makes them more specific/measurable
- IF criteria don't cover full feature scope → deep-thinker adds missing coverage
- IF criteria are too granular ("button should be blue") → consolidate to appropriate level
