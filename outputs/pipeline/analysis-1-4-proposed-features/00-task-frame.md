# Task Frame
**Pipeline:** analysis-1-4-proposed-features
**Step:** 00
**Agent:** workflow-orchestrator

---

TASK: Derive and describe proposed solution features that emerge from the gaps identified in existing solutions (1.3) and stakeholder needs (1.2). Each feature must be justified — connected back to a specific problem, stakeholder need, or gap. The solution type should feel like it EMERGES here, not that it was predetermined.

SECTION: Analysis - 1.4 Proposed Solution Features

SPEC REQUIREMENTS:
- "A clear description of the proposed solution's features, with justification for why these features address the identified problem" (Band 3)
- Features are specific and clear
- Each feature justified (linked to problem/stakeholder/gap)
- Features described in terms of WHAT, not HOW
- 6-12 features (comprehensive but realistic)
- No implementation details (that's Design)

SUCCESS CRITERIA:
- 6-10 specific features listed with justification
- Each feature traces back to a specific finding from 1.2 or 1.3
- Solution type emerges logically ("Given these requirements, the solution needs to...")
- Features are described as WHAT the system does, not HOW it does it
- Framed as logical conclusion, not starting premise
- Uses discovery language ("The research revealed...", "These requirements suggest...")
- 300-500 words

SCOPE BOUNDARIES:
- IN: Feature descriptions, justification links to 1.2/1.3, solution emergence narrative
- OUT: Implementation details, UI design, code architecture, database schemas (all Design)
- BOUNDARY: Can mention "the system must" but not "the system will use X technology to..."

CONSTRAINTS: CRITICAL — this is where solution emergence happens. Must NOT read as if solution was predetermined. Features must feel like inevitable conclusions from the research.

AGENT SEQUENCE:
1. deep-thinker — Derive features from gaps in 1.3 + constraints in 1.2. Ensure every feature has clear traceability. Frame solution emergence narrative
   - Input: 1.2 output, 1.3 output
   - Expected output: Feature list with justification chains

2. synthesizer — Organize features logically, add traceability links
   - Input: deep-thinker output
   - Expected output: Structured feature list with justification

3. spec-checker (STRICT) + authenticity (STANDARD) — parallel validation
   - Input: synthesizer output
   - Expected output: Approval or revision notes

4. gateway — Create writing guidance for solution emergence narrative
   - Input: All upstream
   - Expected output: Writing brief with discovery framing

5. student-writer — Produce 1.4 content with justified feature list
   - Input: Gateway guidance + all upstream
   - Expected output: /outputs/analysis/1-4-proposed-features.md

CONDITIONAL ROUTES:
- IF spec-checker flags features as too vague → deep-thinker makes them more specific
- IF spec-checker flags implementation details → remove HOW, keep WHAT
- IF authenticity flags predetermined tone → gateway rewrites with discovery language
- IF features don't trace to evidence → deep-thinker re-derives with explicit links
