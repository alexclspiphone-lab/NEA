# Task Frame
**Pipeline:** analysis-1-1-problem-identification
**Step:** 00
**Agent:** workflow-orchestrator

---

TASK: Write the Problem Identification subsection of the Analysis. Start with Alejandro's personal observation about passive video consumption during revision, provide context for why this matters, and set up the investigation that follows. The problem must NOT name or assume the solution — it should frame a genuine investigation.

SECTION: Analysis - 1.1 Problem Identification

SPEC REQUIREMENTS:
- "A thorough investigation and analysis of the problem, clearly identifying the problem and for whom it is a problem" (Band 3)
- Problem must be specific (passive consumption during video revision, not generic "revision is hard")
- Problem described from user's perspective, not developer's
- Context for why it matters now
- Evidence of computational thinking (abstraction — narrowing broad "revision problems" to specific passive consumption issue)

SUCCESS CRITERIA:
- Problem is clearly and specifically stated
- Personal observation grounds the investigation (Alejandro's own experience)
- Broader context provided (rise of video content for learning, attention economy)
- Problem does NOT name the solution
- Tone is exploratory ("I wondered if...") not declarative ("The problem is...")
- Sets up stakeholder research naturally ("I wanted to find out if others experienced this")
- Appropriate length: 300-500 words

SCOPE BOUNDARIES:
- IN: Problem identification, personal observation, broader context, who has the problem
- OUT: Stakeholder responses (1.2), existing solutions (1.3), proposed features (1.4)
- BOUNDARY: Can mention revision methods briefly as context, but detailed analysis of methods belongs in 1.2/1.3

CONSTRAINTS: Must be achievable by a Year 13 student. Use Alejandro's notes in CLAUDE.md as starting material. Show thinking process, not just conclusions.

AGENT SEQUENCE:
1. researcher — Light web research on student revision habits, passive learning during video consumption, scale of video-based revision among UK students
   - Mode: LIGHT
   - Input: CLAUDE.md market notes, web search
   - Expected output: Brief research context (stats, trends) to ground personal observation

2. spec-checker + authenticity (parallel) — Validate researcher output is A-level appropriate and authentic
   - Mode: STANDARD / STANDARD
   - Input: researcher output
   - Expected output: Approval or revision notes

3. gateway — Create writing guidance for student-writer
   - Input: Approved research context + task frame
   - Expected output: Structural guidance, tone notes, what to include/exclude

4. student-writer — Produce final 1.1 content
   - Input: Gateway guidance + all upstream outputs
   - Expected output: /outputs/analysis/1-1-problem-identification.md

CONDITIONAL ROUTES:
- IF researcher finds surprisingly relevant statistics → include them naturally
- IF spec-checker flags over-complexity → simplify before gateway
- IF authenticity flags AI voice → gateway must add specific voice guidance
