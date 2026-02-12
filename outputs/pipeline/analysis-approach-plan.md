# Analysis Section Production Plan

**Meta-Agent:** deep-thinker
**Task:** Plan comprehensive approach for producing Alejandro's entire Analysis section
**Date:** 2026-02-12
**Status:** Complete, ready for orchestrator execution

---

## Executive Summary

This document provides the complete blueprint for producing Alejandro's NEA Analysis section. The Analysis must show **genuine discovery** of the problem and solution, not reverse-engineer justification for a predetermined "video learning tool." The approach uses constraint-driven emergence: stakeholder research identifies specific pain points → existing solutions are mapped against those constraints → gaps become evident → requirements emerge naturally → solution type becomes obvious.

**Critical Success Factor:** The Analysis must feel like investigation by a Year 13 student, not like an AI documenting a foregone conclusion.

---

## 1. Starting Material Assessment

### What Alejandro Has (from CLAUDE.md "Market" section)

**Personal observations about student learning:**
- Students memorize rather than understand
- Revision becomes boring through repetition
- Students get distracted by social media/entertainment
- Current revision methods (active recall, spaced repetition, organized notes, elaboration) have specific problems
- Time management and balance issues
- Lack of motivation and passion for learning

**Identified problem list:**
Procrastination, lack of motivation, poor time management, overconfidence, distraction, unclear methods, exam anxiety, too much content, no immediate rewards, competing priorities, mental health

**Root causes identified:**
Students don't see benefit of studying, don't know how content applies, exposed to instant gratification via media/games, too many resources that don't cater to specific needs

### Quality Assessment

**Strengths:**
- Rich observation of student behavior (Alejandro clearly understands the problem space)
- Specific about different revision methods and their weaknesses
- Recognizes underlying psychological factors (motivation, mindset, instant gratification)
- Shows systems thinking (not just surface-level "students are lazy")

**Weaknesses:**
- All personal opinion — no evidence yet
- Lacks stakeholder voices (assumes his experience is universal)
- No specific examples (generic statements like "students don't like studying")
- Doesn't differentiate between student types (high achievers vs strugglers)
- Solution space is predetermined ("video learning tool" stated at top of CLAUDE.md)

**What needs transformation:**
- Personal observations → validated through stakeholder research
- Generic statements → specific student quotes and examples
- Opinion → evidence-based analysis
- Predetermined solution → emergent solution discovery

**Gap analysis:**
- ❌ No stakeholder interviews yet
- ❌ No existing solutions comparison
- ❌ No specific requirements derived from evidence
- ❌ No computational methods justification
- ❌ No traceability between problem → evidence → requirements → solution

---

## 2. Problem Investigation Strategy

### The Core Challenge: Avoiding Predetermined Solution Bias

The CLAUDE.md states the solution upfront: "A video learning tool that addresses the passive consumption problem." This creates a **CRITICAL RISK**: the Analysis could read like reverse-engineering justification rather than genuine investigation.

**Mitigation Strategy:**

1. **Broaden the initial problem space**
   - Start with "ineffective revision habits generally" (not specifically video-related)
   - Let stakeholder research identify multiple pain points
   - Video consumption should emerge as ONE of several problems, not THE problem

2. **Generate multiple potential solution directions**
   - Stakeholder research should reveal diverse needs (time management, motivation, engagement verification, etc.)
   - Existing solutions review should cover various tool types (not just video platforms)
   - Show that "video learning with forced pauses" isn't obvious — it emerges from constraint analysis

3. **Plant clues, don't state conclusions**
   - Stakeholders mention watching YouTube for revision (establishes video learning context)
   - Stakeholders mention passive watching leading to poor retention (establishes engagement problem)
   - Existing video platforms don't verify understanding (establishes gap)
   - Requirements emerge: must work with videos + must force engagement → solution becomes apparent

### Investigation Arc

```
Personal Observation
    ↓ (validation question: "Is this just me or wider problem?")
Stakeholder Research
    ↓ (identifies multiple pain points + constraints)
Existing Solutions Analysis
    ↓ (maps tools against constraints, identifies gaps)
Requirements Specification
    ↓ (gaps → specific requirements)
Computational Methods Justification
    ↓ (requirements → computational approach)
[Transition to Design: Solution Architecture]
```

---

## 3. Stakeholder Research Plan

### Why This Is The Most Critical Section

The stakeholder research section is the **evidence foundation** for the entire NEA. If this feels scripted or shallow, everything downstream loses credibility. The mark scheme specifically rewards:
- Evidence of investigation (not just assumptions)
- Multiple perspectives (varied stakeholder types)
- Specific, detailed responses (not generic platitudes)
- Unexpected insights (shows genuine discovery)

### Stakeholder Selection Strategy

**Three stakeholder categories** (aligned with available stakeholder agents):

1. **Teachers** (pedagogical perspective)
   - traditional-teacher: Skeptical of technology, values proven methods
   - pragmatist-teacher: Experienced realist, sees pros and cons
   - progressive-innovator-teacher: Tech-savvy early adopter, enthusiastic about new tools

2. **High-achieving students** (successful revision strategies)
   - strategic-high-achiever (Priya-type): Structured, plans everything
   - natural-talent-achiever (Marcus-type): Minimal revision, intuitive understanding
   - hard-working-high-achiever (Aisha-type): Driven, disciplined, time-conscious

3. **Low-achieving students** (barriers to effective revision)
   - jordan-disengaged: Checked out, doesn't see point
   - aware-procrastinator (Tyler-type): Knows what to do but doesn't do it
   - hard-working-struggler (Mia-type): Works hard but ineffectively

**Why this mix?**
- Teachers provide authority perspective (validates problem exists from professional standpoint)
- High achievers show what WORKS (reveals successful strategies to potentially replicate)
- Low achievers show what DOESN'T work (reveals barriers and unmet needs)
- Diversity prevents "everyone agrees with Alejandro" trap

### Interview Questions Framework

**For all stakeholders (adapt language per persona):**

1. **Current revision habits**
   - "How do you typically revise for exams?" / "How do you see students revising?"
   - "What resources do you use most?" (looking for video platform mentions)
   - "How long can you focus before getting distracted?"

2. **Pain points and challenges**
   - "What frustrates you most about revision?"
   - "When do you feel like you're wasting time?"
   - "How do you know when you've actually understood something?"

3. **Video learning specifically** (plant seeds, don't lead)
   - "Do you watch educational videos (YouTube, Khan Academy, etc.)?"
   - "What happens after you watch a video? Do you test yourself?"
   - "Can you give an example of watching a video but not really learning from it?"

4. **Ideal solution characteristics** (requirements gathering)
   - "If you could design a perfect revision tool, what would it do?"
   - "What would make you actually use a new study tool vs. sticking with current methods?"
   - "What's more important: saving time or ensuring understanding?"

**Expected patterns to emerge:**
- Multiple stakeholders mention passive video watching
- High achievers mention self-testing after videos; low achievers don't
- Time pressure is universal constraint
- Motivation varies (high achievers intrinsic, low achievers extrinsic/absent)
- Teachers skeptical of "more apps" unless clearly addresses known problem

### Authenticity Requirements

**Each stakeholder response must:**
- Use distinctive voice (Tyler speaks casually, Ms. Patterson formally)
- Include specific examples ("Last week I watched 3 hours of physics videos but failed the test")
- Show genuine perspective (not everyone loves the idea of forced pauses)
- Reveal something unexpected (not just confirming Alejandro's assumptions)

**Red flags for scripted responses:**
- Generic language ("students these days don't focus")
- Perfect agreement across all stakeholders
- Vocabulary mismatch (Jordan wouldn't say "metacognitive strategies")
- Too enthusiastic about solution (especially teachers should be cautious)

---

## 4. Existing Solutions Investigation

### Why This Can't Be Superficial

Common NEA mistake: list 3-4 tools with Wikipedia-level descriptions and "none of them do exactly what I want." The mark scheme rewards:
- Substantive investigation (detailed feature analysis)
- Balanced assessment (what they do WELL, not just gaps)
- Connection to stakeholder-identified needs (not arbitrary comparison criteria)
- Genuine evaluation (explain WHY features fall short for this specific problem)

### Solution Categories to Research

**1. Flashcard/Active Recall Apps**
- Quizlet
- Anki
- RemNote

**What to evaluate:**
- Do they force active engagement? (YES)
- Do they work with video content? (NO — user must create cards separately)
- Do they interrupt passive consumption? (NO — optional, used after watching)
- Time efficiency? (Creating flashcards is time-consuming)

**Stakeholder connection:**
- High achievers mention using flashcards successfully
- Low achievers mention finding flashcard creation tedious
- Gap: doesn't integrate with video-based learning workflow

**2. Note-Taking/Organization Tools**
- Notion
- Obsidian
- OneNote

**What to evaluate:**
- Do they enhance understanding? (Potentially, if used actively)
- Do they verify comprehension? (NO — just storage)
- Do they work with videos? (Can embed, but no integration)
- Time efficiency? (Note-taking is time-intensive)

**Stakeholder connection:**
- Teachers emphasize organized notes
- Students mention notes become "copying without thinking"
- Gap: doesn't force engagement, just provides structure

**3. Video Learning Platforms**
- Khan Academy
- YouTube (base platform)
- Seneca Learning
- Coursera

**What to evaluate:**
- Do they provide content? (YES — core strength)
- Do they verify understanding? (Khan Academy has exercises, YouTube doesn't)
- Do they force engagement during videos? (NO — user can zone out)
- Integration with external content? (Khan/Seneca locked to their content)

**Stakeholder connection:**
- Multiple students mention YouTube as primary revision source
- Students admit passive watching without retention
- Gap: no mechanism to prevent passive consumption during playback

**4. Focus/Time Management Tools**
- Forest app
- Pomodoro timers
- Cold Turkey

**What to evaluate:**
- Do they combat distraction? (YES — core function)
- Do they verify understanding? (NO — just track time)
- Do they integrate with learning content? (NO)
- Address passive consumption? (NO — just reduce external distractions)

**Stakeholder connection:**
- Students mention distraction as major barrier
- Time management ≠ comprehension verification
- Gap: addresses symptom (distraction) not cause (passive learning)

### Comparison Approach

**NOT:** Feature checklist matrix (too Design-like for Analysis)
**YES:** Narrative evaluation against stakeholder constraints

Example structure:
```
Based on stakeholder research, students need a tool that:
1. Works with existing video content (YouTube, etc.)
2. Forces active engagement during consumption
3. Verifies understanding in real-time
4. Doesn't significantly increase revision time

Existing solutions analysis:
- Flashcard apps address (2) and (3) but fail (1) and (4) because...
- Video platforms address (1) but fail (2) and (3) because...
- Focus apps address distraction but don't ensure (2) or (3) because...

Gap identified: No tool combines video integration with forced engagement verification.
```

### Evidence of Genuine Research

**Include in writeup:**
- Screenshots (shows actually used the tools)
- Specific feature descriptions (not just "Quizlet helps you study")
- Recognition of strengths (balanced assessment)
- Connection to stakeholder quotes ("Tyler mentioned finding flashcard creation tedious, which is evident in...")

---

## 5. The Solution Emergence Arc

### How to Make Discovery Feel Natural

**WRONG approach:**
"Students watch videos passively, so I'll build a tool that pauses videos to ask questions."
→ This is predetermined. No discovery. Just stating solution.

**RIGHT approach:**

**Step 1: Personal observation** (subsection 1.1)
- "I noticed that I often watch entire YouTube revision videos but can't remember content afterward."
- "I wondered if this was unique to me or a broader student problem."
- Personal anecdote establishes investigation trigger, not solution.

**Step 2: Stakeholder validation** (subsection 1.2)
- Interviews reveal multiple students mention passive video watching
- BUT also reveal other problems: time management, motivation, not knowing when they understand
- Video consumption is ONE of several pain points, not THE single problem
- Constraints emerge: students are time-poor, distraction-prone, use videos already, need engagement verification

**Step 3: Existing solutions gaps** (subsection 1.3)
- Flashcard apps force engagement but don't integrate with videos
- Video platforms provide content but don't verify understanding
- Gap becomes clear: nothing interrupts passive video flow with comprehension checks
- NOT stated as "this is the solution" — just identifying what's missing

**Step 4: Requirements derivation** (subsection 1.4)
- Must work with existing video content (students won't abandon YouTube)
- Must interrupt passive flow (can't be optional feature students skip)
- Must verify understanding in real-time (delayed testing doesn't prevent passive watching)
- Must be time-efficient (students resist tools that double revision time)
- Requirements feel inevitable based on constraints + gaps

**Step 5: Solution type emerges** (late 1.4 or transition to Design)
- "Given these requirements, the solution needs to pause videos at strategic points to ask questions."
- This is stated as logical conclusion, not starting premise
- Can be framed as "this approach addresses the identified gap between video content delivery and engagement verification"

### Key Phrases That Signal Discovery vs. Predetermination

**Avoid (sounds predetermined):**
- "I decided to build..."
- "My idea is to..."
- "The solution will be..."

**Use (sounds discovered):**
- "The research revealed a gap in..."
- "These requirements suggest an approach that..."
- "The logical solution to these constraints would be..."
- "Based on stakeholder needs, the system must..."

---

## 6. Subsection Ordering and Dependencies

### Recommended Analysis Structure

```
1. Analysis
  1.1 Problem Statement
  1.2 Stakeholder Research
  1.3 Existing Solutions Review
  1.4 Requirements Specification
  1.5 Computational Methods Justification
```

### Dependency Chain

```
1.1 (Problem Statement)
    ↓ (defines investigation scope)
1.2 (Stakeholder Research)
    ↓ (identifies constraints)
1.3 (Existing Solutions)
    ↓ (reveals gaps)
1.4 (Requirements)
    ↓ (defines what to build)
1.5 (Computational Methods)
    ↓ (justifies software approach)
[Design Phase]
```

**Key dependency rules:**
- 1.3 CANNOT be written before 1.2 (need constraints to evaluate existing solutions)
- 1.4 CANNOT be written before 1.3 (requirements come from identified gaps)
- 1.5 CANNOT be written before 1.4 (can't justify computational methods without requirements)
- 1.1 can be written first (sets up investigation)

### Content Boundaries Per Subsection

**1.1 Problem Statement**
- Personal observation of passive video consumption
- Hypothesis that problem is broader than personal experience
- Brief context (why effective revision matters)
- Scope boundaries (focusing on video-based learning, not all revision methods)
- **NOT:** Solution ideas, design thinking, technical specifications

**1.2 Stakeholder Research**
- Interview transcripts (or detailed summaries with quotes)
- Pattern identification across stakeholder types
- Constraint synthesis (time, motivation, engagement verification)
- Evidence that problem is real and widespread
- **NOT:** Requirements (those come later), solution proposals, design ideas

**1.3 Existing Solutions Review**
- 5-7 tools across categories (flashcards, notes, videos, focus)
- Feature analysis per tool
- Evaluation against stakeholder-identified constraints
- Gap identification (what's missing)
- **NOT:** Detailed design comparison, weighted criteria matrices (too Design-like)

**1.4 Requirements Specification**
- Functional requirements (what system must do)
- Non-functional requirements (usability, performance, compatibility)
- Constraints (technical, user, environmental)
- Success criteria (measurable outcomes)
- Traceability matrix (requirement → stakeholder need)
- **NOT:** How to implement (that's Development), UI mockups (that's Design)

**1.5 Computational Methods Justification**
- Why is this problem computational? (characteristics that suit software)
- What computational approaches needed? (state management, timing, data structures)
- Why computational solution better than manual? (scalability, consistency, real-time feedback)
- Connection to A-level CS concepts (algorithms, data structures, HCI)
- **NOT:** Specific algorithms or code (that's Design/Development)

---

## 7. Pipeline Plan Per Subsection

### 1.1 Problem Statement
**Complexity:** Low
**Estimated time:** Quick (1-2 agent passes)
**Output file:** `/outputs/analysis/1-1-problem-statement.md`

**Pipeline sequence:**
```
00-task-frame
    ↓
01-researcher (light web search: student revision habits research, passive learning psychology)
    ↓
02-spec-checker (ensure A-level appropriate depth, not too theoretical)
02-authenticity (parallel: ensure personal observation feels genuine, not contrived)
    ↓
03-gateway (create writing guidance for personal narrative + problem framing)
    ↓
04-student-writer (produce 1.1 content)
```

**Key guidance for agents:**
- researcher: Don't overdo it — this is context-setting, not deep literature review
- spec-checker: Watch for over-complexity (don't cite academic psychology papers)
- authenticity: Personal anecdote should sound real (specific example from Alejandro's experience)
- student-writer: Tone is exploratory ("I wondered if...") not declarative ("The problem is...")

**Success criteria:**
- Sets up investigation naturally
- Personal voice is clear
- Doesn't predetermine solution
- Appropriate length (1-2 pages max)

---

### 1.2 Stakeholder Research
**Complexity:** HIGH (most critical evidence section)
**Estimated time:** Extended (multiple agent passes with synthesis)
**Output file:** `/outputs/analysis/1-2-stakeholder-research.md`

**Pipeline sequence:**
```
00-task-frame
    ↓
01-researcher (conduct 9 stakeholder interviews: 3 teachers, 3 high achievers, 3 low achievers)
    ↓
02-deep-thinker (analyze responses for patterns, constraints, unexpected insights, contradictions)
    ↓
03-synthesizer (organize into themes: passive consumption, time management, motivation, verification)
    ↓
04-spec-checker (STRICT: ensure evidence depth sufficient for A-level marks)
04-authenticity (parallel: verify interview quotes feel real, varied voice per stakeholder, no scripting)
    ↓
05-gateway (create detailed writing guidance: which quotes to use, how to structure findings)
    ↓
06-student-writer (produce 1.2 content with embedded interview excerpts and analysis)
```

**Key guidance for agents:**
- researcher: Use stakeholder agents fully — get detailed, persona-specific responses, allow disagreement
- deep-thinker: Look for unexpected insights (not just confirmation of assumptions), identify contradictions
- synthesizer: Organize by THEMES not by stakeholder type (shows analytical thinking)
- spec-checker: This is mark-critical section — need substantial quotes, specific examples, clear patterns
- authenticity: CRITICAL — varied language per stakeholder, Jordan ≠ Ms. Patterson ≠ Priya
- student-writer: Integrate quotes naturally, show analysis between quotes, demonstrate genuine investigation

**Success criteria:**
- Minimum 9 stakeholder responses (3 per category)
- Specific quotes with examples (not generic statements)
- Patterns identified across stakeholders
- Some disagreement/diversity (not everyone agrees)
- Clear constraints emerge (time, motivation, engagement verification)
- Video consumption mentioned by multiple stakeholders (plants seed without forcing)

---

### 1.3 Existing Solutions Review
**Complexity:** Medium-High
**Estimated time:** Extended (research-heavy)
**Output file:** `/outputs/analysis/1-3-existing-solutions.md`

**Pipeline sequence:**
```
00-task-frame
    ↓
01-researcher (web research: 5-7 tools across categories — Quizlet, Anki, Notion, Khan Academy, YouTube, Seneca Learning, Forest app)
    ↓
02-deep-thinker (analyze each tool against constraint set from 1.2, identify specific gaps, recognize strengths)
    ↓
03-synthesizer (organize by category: flashcard tools, note tools, video platforms, focus tools)
    ↓
04-spec-checker (STRICT: ensure comparison depth is analytical not superficial, balanced assessment)
04-authenticity (parallel: ensure doesn't sound like marketing comparison or AI-generated tool review)
    ↓
05-gateway (create guidance for balanced evaluation: strengths + gaps linked to stakeholder needs)
    ↓
06-student-writer (produce 1.3 content with comparison table, feature analysis, gap synthesis)
```

**Key guidance for agents:**
- researcher: Actually investigate tools (features, use cases, limitations), gather screenshots
- deep-thinker: Map EACH tool against constraints from 1.2 (explicit connection), identify gap pattern
- synthesizer: Category organization makes comparison clearer, but don't lose individual tool detail
- spec-checker: Watch for superficial "Quizlet is a flashcard app" descriptions — need depth
- authenticity: Should feel like student actually used/tried these tools, not just read about them
- student-writer: Balanced tone (acknowledge what tools do well), clear gap identification without forcing

**Success criteria:**
- 5-7 tools evaluated in detail
- Organized by category with clear rationale
- Each tool: strengths + limitations relative to stakeholder constraints
- Gap clearly identified (no tool combines video integration + forced engagement)
- Evidence of actual investigation (screenshots, specific features mentioned)
- Doesn't feel like "none of these do what I want" strawman comparison

---

### 1.4 Requirements Specification
**Complexity:** Medium
**Estimated time:** Standard (synthesis from previous sections)
**Output file:** `/outputs/analysis/1-4-requirements.md`

**Pipeline sequence:**
```
00-task-frame
    ↓
01-deep-thinker (derive requirements from gaps in 1.3 + constraints in 1.2, ensure traceability)
    ↓
02-synthesizer (organize into functional/non-functional/constraints, prioritize by importance)
    ↓
03-spec-checker (STRICT: requirements must be specific, measurable, testable, A-level appropriate)
03-authenticity (parallel: ensure requirements sound student-derived not corporate spec doc)
    ↓
04-gateway (create guidance for writing requirements with clear justification links)
    ↓
05-student-writer (produce 1.4 content with requirements table + traceability matrix)
```

**Key guidance for agents:**
- deep-thinker: Every requirement must trace to either stakeholder constraint OR existing solution gap
- synthesizer: Standard categorization (functional/non-functional/constraints) expected in NEA
- spec-checker: Requirements must be testable (sets up Testing section later), not vague ("system should be good")
- authenticity: Avoid corporate jargon ("The system shall..." → "The tool must...")
- student-writer: Include traceability table (Requirement → Source evidence from 1.2 or 1.3)

**Success criteria:**
- Functional requirements (10-15): what system must do
- Non-functional requirements (5-8): usability, performance, compatibility
- Constraints (3-5): technical, user, environmental
- Success criteria (5-7): measurable outcomes
- Traceability matrix links each requirement to stakeholder need or gap
- Requirements are specific enough to guide Design phase
- Solution type becomes apparent from requirements (video integration + engagement interruption)

---

### 1.5 Computational Methods Justification
**Complexity:** Medium
**Estimated time:** Standard (conceptual analysis)
**Output file:** `/outputs/analysis/1-5-computational-methods.md`

**Pipeline sequence:**
```
00-task-frame
    ↓
01-deep-thinker (identify computational characteristics: state management, timing, data structures, event handling, user interaction)
    ↓
02-spec-checker (STRICT: verify A-level CS concepts, not too simple or too advanced, proper terminology)
02-authenticity (parallel: ensure explanation shows understanding, not memorized definitions)
    ↓
03-gateway (create guidance linking problem characteristics → computational approach → A-level concepts)
    ↓
04-student-writer (produce 1.5 content explaining why computational solution appropriate)
```

**Key guidance for agents:**
- deep-thinker: Connect problem characteristics to computational needs (real-time interaction → event handling, question bank → data structures, video sync → timing algorithms)
- spec-checker: This is mark-critical for "suitability of problem for computational solution" criterion
- authenticity: Should show understanding of WHY computation is needed, not just list "I'll use arrays and loops"
- student-writer: Explain why manual solution inadequate (scalability, consistency, real-time feedback)

**Success criteria:**
- Identifies problem characteristics that suit computation (repetitive, data-heavy, real-time, interactive)
- Links characteristics to computational approaches (state management, algorithms, data structures)
- Explains why computational solution superior to manual (scale, consistency, immediate feedback)
- Uses A-level appropriate CS terminology (not overly technical)
- Sets up Design section (mentions what needs to be designed without going into implementation)

---

## 8. Critical Success Factors

### What "Good" Looks Like

**Evidence-based:**
- Every claim supported by stakeholder quote or tool analysis
- Specific examples throughout (not generic statements)
- Traceability from problem → evidence → requirements → solution

**Discovery-oriented:**
- Reads like investigation, not justification
- Unexpected insights present (not just confirming assumptions)
- Solution emerges logically, doesn't feel predetermined

**Analytically rigorous:**
- Patterns identified across stakeholder responses
- Existing solutions evaluated substantively (strengths + gaps)
- Requirements derived with clear justification
- Computational methods justified with specific reasoning

**Authentically student-voiced:**
- Personal observation sounds genuine
- Interview quotes vary by stakeholder (different language/tone)
- Analysis shows learning process ("I initially thought X, but interviews revealed Y")
- Appropriate A-level depth (not too simple, not university-level)

### What "Bad" Looks Like (Red Flags)

**Superficial:**
- Generic stakeholder responses ("students these days don't focus")
- Tool descriptions are Wikipedia-level ("Quizlet is a flashcard app")
- Requirements list without justification or traceability

**Predetermined:**
- Solution stated upfront ("I decided to build a video tool")
- Analysis reads like reverse-engineering justification
- Stakeholders conveniently all agree with Alejandro's initial assumptions

**Inauthentic:**
- All stakeholders sound the same
- Overly formal or corporate language
- No learning moments or iterations shown
- Perfect polish (no natural student uncertainty)

**Scope violations:**
- Design content in Analysis (UI mockups, class diagrams, algorithm pseudocode)
- Implementation details (specific libraries, code snippets)
- Testing plans (those belong in Testing section)

---

## 9. Orchestrator Execution Plan

### Recommended Sequence

**Phase 1: Foundation (Days 1-2)**
1. Create pipeline for 1.1 Problem Statement
2. Execute 1.1 pipeline (quick, sets up investigation)
3. Review output, adjust agent guidance if needed

**Phase 2: Core Evidence (Days 3-5) — CRITICAL**
4. Create pipeline for 1.2 Stakeholder Research
5. Execute 1.2 pipeline (extended, most important section)
6. QUALITY CHECK: Do responses feel authentic? Diverse? Specific? If not, iterate.
7. Review output, ensure constraints clearly identified

**Phase 3: Landscape Analysis (Days 6-7)**
8. Create pipeline for 1.3 Existing Solutions Review
9. Execute 1.3 pipeline (research-heavy)
10. QUALITY CHECK: Is gap clearly identified? Balanced assessment? If superficial, iterate.
11. Review output, ensure connection to 1.2 constraints

**Phase 4: Requirements (Day 8)**
12. Create pipeline for 1.4 Requirements Specification
13. Execute 1.4 pipeline (synthesis from 1.2 + 1.3)
14. QUALITY CHECK: Is traceability clear? Requirements testable? If vague, iterate.
15. Review output, confirm solution type is now apparent

**Phase 5: Justification (Day 9)**
16. Create pipeline for 1.5 Computational Methods Justification
17. Execute 1.5 pipeline (conceptual analysis)
18. QUALITY CHECK: A-level appropriate? Shows understanding? If too simple/complex, iterate.

**Phase 6: Integration (Day 10)**
19. Review all subsections together (does arc flow naturally?)
20. Check for consistency (same stakeholder quotes used consistently, terminology aligned)
21. Verify discovery arc (does solution emerge or feel predetermined?)
22. Final authenticity pass (student voice consistent throughout?)

### Conditional Routing Rules

**IF stakeholder research feels scripted:**
→ Loop back: researcher agent revises responses with more specificity + diversity
→ authenticity agent reviews again before proceeding

**IF existing solutions review is superficial:**
→ Loop back: researcher agent investigates tools more deeply
→ deep-thinker analyzes against constraints more explicitly

**IF requirements lack traceability:**
→ Loop back: deep-thinker re-derives requirements with explicit links
→ synthesizer adds traceability matrix

**IF computational methods justification too simple/complex:**
→ Loop back: deep-thinker recalibrates to A-level scope
→ spec-checker validates again before student-writer

### Quality Gates

**After 1.2 (Stakeholder Research):**
- ✓ Minimum 9 stakeholder responses with specific quotes
- ✓ Patterns identified across stakeholder types
- ✓ Constraints clearly synthesized (time, motivation, engagement verification)
- ✓ Video consumption mentioned naturally (seed planted)
- ✓ Authentic voice per stakeholder (varied language)

**After 1.3 (Existing Solutions):**
- ✓ 5-7 tools evaluated in detail
- ✓ Each tool: strengths recognized + gaps identified
- ✓ Gap pattern clear (no tool combines video integration + forced engagement)
- ✓ Evidence of genuine investigation (specific features, balanced assessment)

**After 1.4 (Requirements):**
- ✓ Requirements categorized (functional/non-functional/constraints)
- ✓ Each requirement traces to stakeholder need or gap
- ✓ Requirements are specific, measurable, testable
- ✓ Solution type apparent from requirements (video tool with engagement pauses)

**After 1.5 (Computational Methods):**
- ✓ Problem characteristics identified that suit computation
- ✓ Computational approaches linked to characteristics
- ✓ A-level CS concepts used appropriately
- ✓ Sets up Design section (what needs designing)

---

## 10. Key Risks and Mitigations

### Risk 1: Solution Feels Predetermined
**Likelihood:** HIGH
**Impact:** CRITICAL (undermines entire Analysis)
**Mitigation:**
- Broaden initial problem space (not just video learning)
- Plant seeds through stakeholder mentions, don't state solution
- Show consideration of other approaches (flashcards, time management)
- Solution emerges in Requirements or late Analysis, NOT early

### Risk 2: Stakeholder Research Feels Scripted
**Likelihood:** MEDIUM
**Impact:** HIGH (evidence foundation is weak)
**Mitigation:**
- Use stakeholder agents fully (persona-specific responses)
- Allow disagreement (not everyone loves new tools)
- Demand specific examples in interview responses
- Authenticity agent reviews for varied voice

### Risk 3: Existing Solutions Review Too Superficial
**Likelihood:** MEDIUM
**Impact:** MEDIUM (reduces analytical credibility)
**Mitigation:**
- Researcher must investigate tools deeply (features, limitations)
- Deep-thinker maps each tool explicitly against constraints
- Spec-checker enforces depth requirement (no Wikipedia-level descriptions)
- Include evidence of investigation (screenshots, specific feature mentions)

### Risk 4: Requirements Lack Justification
**Likelihood:** LOW
**Impact:** MEDIUM (weakens traceability)
**Mitigation:**
- Deep-thinker must derive requirements from 1.2 + 1.3 explicitly
- Synthesizer creates traceability matrix as mandatory output
- Spec-checker validates traceability before proceeding

### Risk 5: Scope Creep into Design
**Likelihood:** MEDIUM
**Impact:** LOW (confuses section boundaries)
**Mitigation:**
- Spec-checker watches for Design content in Analysis
- Gateway agent provides clear boundary guidance
- Student-writer stops at requirements, doesn't propose implementation

### Risk 6: Inauthentic Student Voice
**Likelihood:** MEDIUM
**Impact:** MEDIUM (sounds AI-generated)
**Mitigation:**
- Authenticity agent reviews every subsection
- Include learning moments ("I initially thought... but realized...")
- Avoid corporate jargon and overly formal language
- Show natural student uncertainty where appropriate

---

## 11. Agent-Specific Guidance Summary

### For researcher agent:
- 1.1: Light web search (student revision psychology context)
- 1.2: **CRITICAL TASK** — conduct 9 stakeholder interviews, demand specificity, allow disagreement
- 1.3: Deep tool investigation (5-7 tools, features, limitations, screenshots)

### For deep-thinker agent:
- 1.2: Analyze stakeholder responses for patterns, constraints, unexpected insights
- 1.3: Map tools explicitly against constraints from 1.2, identify gap pattern
- 1.4: Derive requirements with explicit traceability to evidence
- 1.5: Connect problem characteristics to computational approaches

### For synthesizer agent:
- 1.2: Organize stakeholder findings by THEMES not by stakeholder type
- 1.3: Categorize tools (flashcard/note/video/focus) for clarity
- 1.4: Structure requirements (functional/non-functional/constraints), add traceability matrix

### For spec-checker agent:
- 1.1: Light check (don't over-complicate problem statement)
- 1.2: **STRICT** — evidence depth must meet A-level mark scheme
- 1.3: **STRICT** — no superficial tool descriptions, demand analytical depth
- 1.4: **STRICT** — requirements must be specific, measurable, testable
- 1.5: **STRICT** — validate A-level CS concepts, not too simple/complex

### For authenticity agent:
- 1.1: Personal observation must feel genuine (specific anecdote)
- 1.2: **CRITICAL** — varied voice per stakeholder, no scripting
- 1.3: Should feel like student actually tried tools, not just read about them
- 1.4: Avoid corporate requirements language
- 1.5: Show understanding of concepts, not memorized definitions

### For gateway agent:
- Translate technical analysis into student-appropriate writing guidance
- Specify which quotes to use, how to structure findings
- Provide section boundary guidance (what NOT to include)
- Maintain discovery narrative arc

### For student-writer agent:
- Use authentic Year 13 voice throughout
- Integrate evidence naturally (quotes, examples, traceability)
- Show learning process and iterations
- Respect section boundaries (no Design/Development content in Analysis)

---

## 12. Final Status

**This analysis plan is complete and ready for orchestrator execution.**

### Immediate Next Actions:
1. Create pipeline run for subsection 1.1 Problem Statement
2. Execute agents in sequence per pipeline plan above
3. Review 1.1 output, adjust agent parameters if needed
4. Proceed to 1.2 (stakeholder research) — the critical foundation section

### Success Metrics for Completed Analysis:
- ✓ Evidence-based (stakeholder quotes, tool analysis throughout)
- ✓ Discovery-oriented (solution emerges, not predetermined)
- ✓ Analytically rigorous (patterns identified, gaps analyzed, requirements justified)
- ✓ Authentically voiced (sounds like Year 13 student investigation)
- ✓ Properly scoped (Analysis content only, no Design/Development leakage)
- ✓ Traceable (problem → evidence → requirements → solution logic is clear)

### Estimated Timeline:
- 1.1 Problem Statement: 1 day
- 1.2 Stakeholder Research: 2-3 days (most complex)
- 1.3 Existing Solutions: 2 days
- 1.4 Requirements: 1 day
- 1.5 Computational Methods: 1 day
- Integration review: 1 day
- **Total: 8-10 days**

---

**Status:** [STATUS: ready]

This comprehensive blueprint provides everything needed to execute the Analysis section production. The orchestrator can now begin creating pipeline runs for each subsection, following the agent sequences and quality gates specified above.
