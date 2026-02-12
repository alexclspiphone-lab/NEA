# Task Frame
**Pipeline:** analysis-1-5-hw-sw-requirements
**Step:** 00
**Agent:** workflow-orchestrator

---

TASK: Identify and justify hardware and software requirements for the proposed solution. Cover: programming language, frameworks/libraries, database, browser/OS requirements, development environment, end-user hardware context.

SECTION: Analysis - 1.5 Hardware and Software Requirements

SPEC REQUIREMENTS:
- "Hardware and software requirements clearly identified and justified" (Band 3)
- Programming language identified and justified
- Framework/libraries identified
- Database system identified (if applicable)
- End-user hardware requirements stated
- Development environment described
- Justifications are genuine (not just "it's popular")

SUCCESS CRITERIA:
- Programming language choice justified with genuine reasoning (experience, suitability)
- Framework and key libraries identified
- Database needs addressed
- End-user context considered (school computers, personal devices, browsers)
- Development environment described
- Each choice justified specifically, not generically
- 200-400 words

SCOPE BOUNDARIES:
- IN: Technology choices, justifications, hardware specs, user context
- OUT: Architecture diagrams, detailed setup guides, cost analysis
- BOUNDARY: Mention what needs to be built (from 1.4) to justify choices, but don't design it

CONSTRAINTS: Justify choices genuinely — Alejandro's personal experience with the language is a valid reason. Consider what A-level students actually have access to.

AGENT SEQUENCE:
1. deep-thinker — Identify appropriate tech stack based on proposed features from 1.4. Consider Alejandro's CS course experience, project scope, user context
   - Input: 1.4 output (features to build)
   - Expected output: Tech stack recommendation with justifications

2. spec-checker (STANDARD) + authenticity (STANDARD) — parallel validation
   - Input: deep-thinker output
   - Expected output: Approval or revision notes

3. gateway — Create writing guidance
   - Input: All upstream
   - Expected output: Writing brief

4. student-writer — Produce 1.5 content
   - Input: Gateway guidance + all upstream
   - Expected output: /outputs/analysis/1-5-hw-sw-requirements.md

CONDITIONAL ROUTES:
- IF spec-checker flags over-specification → simplify to appropriate A-level depth
- IF tech choices don't match features → deep-thinker re-evaluates
