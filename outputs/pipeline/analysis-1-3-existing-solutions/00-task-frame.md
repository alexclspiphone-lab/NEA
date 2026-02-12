# Task Frame
**Pipeline:** analysis-1-3-existing-solutions
**Step:** 00
**Agent:** workflow-orchestrator

---

TASK: Investigate and evaluate existing solutions that attempt to address revision and learning engagement problems. Evaluate 5-7 tools across categories (flashcard apps, note-taking tools, video platforms, focus apps). Identify strengths, weaknesses, and gaps — the gap between video content delivery and active engagement verification should emerge naturally from the analysis.

SECTION: Analysis - 1.3 Investigation of Existing Solutions

SPEC REQUIREMENTS:
- "Clear evidence of thorough research into the problem including investigation of existing solutions or similar systems" (Band 3)
- At least 3 existing solutions examined (we target 5-7)
- Edpuzzle MUST be included (closest competitor — omission would be conspicuous)
- Each solution: features described, strengths noted, weaknesses identified
- Comparative analysis present (not just isolated descriptions)
- Gaps identified that the proposed solution will address
- Tone is curious and fair, not dismissive of competitors

SUCCESS CRITERIA:
- 5-7 tools evaluated in detail across categories
- Organized by category with clear rationale
- Each tool: strengths + limitations relative to stakeholder constraints from 1.2
- Gap clearly identified (no tool combines video integration + forced engagement verification)
- Evidence of actual investigation (specific features mentioned, balanced assessment)
- Doesn't feel like "none of these do what I want" strawman
- Connected to stakeholder quotes from 1.2 where relevant
- 400-700 words

SCOPE BOUNDARIES:
- IN: Tool features, strengths, weaknesses, gap identification, comparative analysis
- OUT: Detailed design comparison (too Design-like), proposed features (1.4), requirements
- BOUNDARY: Can reference stakeholder constraints from 1.2 but detailed stakeholder analysis stays in 1.2

CONSTRAINTS: Must read as genuine curiosity about what exists, not dismissal. Acknowledge what tools do well. Must be achievable by Year 13 student who has actually tried/researched these tools.

AGENT SEQUENCE:
1. researcher — Web research on 5-7 tools: Edpuzzle, YouTube, Khan Academy, Seneca Learning, Quizlet, Anki, Forest app. For each: key features, how they handle engagement, limitations
   - Mode: STANDARD
   - Input: 00-task-frame.md, 1.2 output (stakeholder constraints)
   - Expected output: Detailed tool research with specific features

2. deep-thinker — Analyze each tool against stakeholder constraint set from 1.2. Identify specific gaps. Recognize strengths worth learning from
   - Input: researcher output + 1.2 constraints
   - Expected output: Gap analysis, strength recognition, pattern identification

3. synthesizer — Organize by category (flashcard tools, note tools, video platforms, focus tools)
   - Input: deep-thinker output
   - Expected output: Categorized comparative analysis

4. spec-checker (STRICT) + authenticity (STANDARD) — parallel validation
   - Input: synthesizer output
   - Expected output: Approval or revision notes

5. gateway — Create guidance for balanced evaluation (strengths + gaps linked to stakeholder needs)
   - Input: All upstream outputs
   - Expected output: Writing brief

6. student-writer — Produce 1.3 content with comparison, feature analysis, gap synthesis
   - Input: Gateway guidance + all upstream
   - Expected output: /outputs/analysis/1-3-existing-solutions.md

CONDITIONAL ROUTES:
- IF researcher finds insufficient tool detail → expand research scope
- IF spec-checker flags superficial descriptions → deep-thinker re-analyzes with more depth
- IF authenticity flags "AI tool review" tone → gateway adds specific voice guidance
- IF deep-thinker can't connect to stakeholder constraints → re-read 1.2 output first

TOOLS TO RESEARCH:
1. Flashcard/Active Recall: Quizlet, Anki
2. Video Platforms: YouTube (base), Khan Academy, Edpuzzle (CRITICAL — closest competitor)
3. Structured Learning: Seneca Learning
4. Focus/Time Management: Forest app
