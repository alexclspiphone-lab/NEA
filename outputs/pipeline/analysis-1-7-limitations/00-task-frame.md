# Task Frame
**Pipeline:** analysis-1-7-limitations
**Step:** 00
**Agent:** workflow-orchestrator

---

TASK: Honestly acknowledge limitations of the proposed solution. Include scope limitations, technical constraints, approach limitations, and what the solution cannot fully address. Show self-awareness about what an A-level project can realistically achieve.

SECTION: Analysis - 1.7 Limitations of the Proposed Solution

SPEC REQUIREMENTS:
- "Identification of any limitations of the proposed solution" (Band 3)
- At least 3-4 specific limitations
- Honest and realistic
- Mix: scope limitations, technical limitations, approach limitations
- Not generic ("it might have bugs")
- Distinguish between solvable limitations (more time) and inherent limitations (fundamental constraints)

SUCCESS CRITERIA:
- 3-5 specific, honest limitations
- Mix of types: scope, technical, approach
- Some are inherent to the approach (can't be fixed with more time)
- Shows self-awareness about A-level project constraints
- Doesn't undermine the project (honest but not defeatist)
- Connected to the analysis (references stakeholder concerns, known gaps)
- 150-300 words

SCOPE BOUNDARIES:
- IN: Limitations, constraints, honest assessment, what the solution won't do
- OUT: Mitigation strategies (Design), future development plans
- BOUNDARY: Can acknowledge a limitation exists without solving it here

CONSTRAINTS: Must be genuine self-reflection, not generic filler. Should reference specific aspects of the analysis (stakeholder concerns, technical constraints, scope of A-level project).

AGENT SEQUENCE:
1. deep-thinker — Identify genuine limitations based on all previous subsections. Consider: approach limits, scope limits, technical limits, time/skill limits
   - Input: All previous subsection outputs (1.1-1.6)
   - Expected output: Categorized limitation analysis

2. spec-checker (STANDARD) + authenticity (STANDARD) — parallel validation
   - Input: deep-thinker output
   - Expected output: Approval or revision notes

3. gateway — Create writing guidance
   - Input: All upstream
   - Expected output: Writing brief

4. student-writer — Produce 1.7 content
   - Input: Gateway guidance + all upstream
   - Expected output: /outputs/analysis/1-7-limitations.md

CONDITIONAL ROUTES:
- IF limitations are too generic → deep-thinker makes them more specific
- IF limitations undermine the project → gateway balances honest + constructive tone
- IF no inherent limitations identified → deep-thinker reconsiders approach constraints
