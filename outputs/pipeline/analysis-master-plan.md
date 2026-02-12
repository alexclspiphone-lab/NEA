# Analysis Section Master Execution Plan

**Created by:** Workflow Orchestrator
**Date:** 2026-02-12
**Purpose:** Comprehensive execution plan for producing all Analysis subsections with optimal agent sequences

---

## Overview

The Analysis section consists of **7 subsections** that must flow as a coherent investigation showing genuine discovery. The execution order respects dependencies — stakeholder research and existing solutions can run in parallel, but both must complete before requirements can be derived.

**Critical Success Factor:** The narrative must show solution emergence, not reverse-engineer justification for a predetermined tool.

---

## Subsection Execution Order

### Sequential Dependencies

```
1. Problem Identification (foundation)
    ↓
2. Stakeholder Research ⟋ (both build on problem context)
   Existing Solutions    ⟍
    ↓
3. Proposed Solution Features (synthesizes from both streams above)
    ↓
4. Hardware/Software Requirements ⟋ (both derive from features)
   Success Criteria             ⟍
    ↓
5. Limitations (requires all above context)
```

### Parallel Execution Opportunities

**Phase 1 (Parallel):**
- Stakeholder Research (analysis-2-stakeholder-research)
- Existing Solutions (analysis-3-existing-solutions)

Both can execute simultaneously after Problem Identification is complete.

**Phase 2 (Parallel):**
- Hardware/Software Requirements (analysis-5-hardware-software)
- Success Criteria (analysis-6-success-criteria)

Both can execute simultaneously after Proposed Features is complete.

---

## Subsection Breakdown

### 1. Problem Identification
**File:** `/outputs/analysis/1-problem-identification.md`
**Pipeline folder:** `/outputs/pipeline/analysis-1-problem-identification/`
**Complexity:** LOW
**Estimated time:** 1 day
**Dependencies:** None (foundation piece)

**Agent sequence:**
```
00-task-frame
  ↓
01-researcher (light web search: passive learning psychology, revision habits research)
  ↓
02-spec-checker + 02-authenticity (parallel: ensure A-level depth, genuine personal voice)
  ↓
03-gateway (create writing guidance for personal observation + problem framing)
  ↓
04-student-writer (produce problem identification content)
```

**Success criteria:**
- Sets investigation scope without predetermining solution
- Personal observation feels authentic (specific anecdote from Alejandro's experience)
- Appropriate context (why effective revision matters)
- Exploratory tone ("I wondered if...") not declarative ("The problem is...")
- 300-500 words

**Key guidance:**
- researcher: Context-setting only, not deep literature review
- spec-checker: Watch for over-complexity (no academic psychology papers)
- authenticity: Personal story must sound real, not contrived
- student-writer: Focus on problem not solution

---

### 2. Stakeholder Research
**File:** `/outputs/analysis/2-stakeholder-research.md`
**Pipeline folder:** `/outputs/pipeline/analysis-2-stakeholder-research/`
**Complexity:** HIGH (most mark-critical section)
**Estimated time:** 2-3 days
**Dependencies:** Problem Identification complete
**Can run parallel with:** Existing Solutions

**Agent sequence:**
```
00-task-frame
  ↓
01-researcher (conduct 9 stakeholder interviews using stakeholder agents)
  ↓
02-deep-thinker (analyze for patterns, constraints, unexpected insights, contradictions)
  ↓
03-synthesizer (organize by THEMES: passive consumption, time management, motivation, verification)
  ↓
04-spec-checker (STRICT) + 04-authenticity (CRITICAL, parallel: verify evidence depth, authentic varied voices)
  ↓
05-gateway (detailed writing guidance: which quotes, how to structure findings)
  ↓
06-student-writer (produce stakeholder research with embedded quotes and analysis)
```

**Success criteria:**
- 9 stakeholders minimum (3 teachers, 3 high achievers, 3 low achievers)
- Specific quotes with examples (not generic statements)
- Patterns identified across types
- Some disagreement/diversity (not everyone agrees)
- Clear constraints emerge (time, motivation, engagement verification)
- Video consumption mentioned naturally (seed planted without forcing)
- 500-800 words

**Key guidance:**
- researcher: Use stakeholder agents fully, demand specificity, allow disagreement
- deep-thinker: Look for unexpected insights, identify contradictions
- synthesizer: Organize by THEMES not stakeholder type (shows analytical thinking)
- spec-checker: STRICT mode — substantial quotes, specific examples, clear patterns required
- authenticity: CRITICAL mode — varied language per stakeholder (Jordan ≠ Ms. Patterson ≠ Priya)
- student-writer: Integrate quotes naturally, show analysis between quotes

**Quality gate:**
- ✓ 9 stakeholders with specific quotes
- ✓ Patterns identified
- ✓ Constraints synthesized
- ✓ Video consumption seed planted
- ✓ Authentic varied voices

---

### 3. Existing Solutions Investigation
**File:** `/outputs/analysis/3-existing-solutions.md`
**Pipeline folder:** `/outputs/pipeline/analysis-3-existing-solutions/`
**Complexity:** MEDIUM-HIGH
**Estimated time:** 2 days
**Dependencies:** Problem Identification complete
**Can run parallel with:** Stakeholder Research
**Must complete before:** Proposed Features

**Agent sequence:**
```
00-task-frame
  ↓
01-researcher (web research: 5-7 tools across categories — Quizlet, Anki, Notion, Khan Academy, YouTube/Edpuzzle, Seneca, Forest)
  ↓
02-deep-thinker (analyze each tool against constraints from stakeholder research, identify gaps, recognize strengths)
  ↓
03-synthesizer (organize by category: flashcard tools, note tools, video platforms, focus tools)
  ↓
04-spec-checker (STRICT) + 04-authenticity (parallel: analytical depth, balanced assessment, student voice)
  ↓
05-gateway (guidance for balanced evaluation: strengths + gaps linked to stakeholder needs)
  ↓
06-student-writer (produce existing solutions with comparison, feature analysis, gap synthesis)
```

**Success criteria:**
- 5-7 tools evaluated in detail
- Organized by category with rationale
- Each tool: strengths + limitations relative to stakeholder constraints
- Gap clearly identified (no tool combines video integration + forced engagement)
- Evidence of investigation (screenshots/specific features)
- Balanced tone (not "none do what I want" strawman)
- 400-700 words

**Key guidance:**
- researcher: Deep investigation (features, limitations), gather screenshots
- deep-thinker: Map EACH tool against constraints from stakeholder research explicitly
- synthesizer: Category organization for clarity
- spec-checker: STRICT — no superficial descriptions
- authenticity: Should feel like student actually tried tools
- student-writer: Balanced tone, clear gap identification without forcing

**Quality gate:**
- ✓ 5-7 tools evaluated
- ✓ Strengths + gaps per tool
- ✓ Gap pattern clear
- ✓ Evidence of investigation

---

### 4. Proposed Solution Features
**File:** `/outputs/analysis/4-proposed-features.md`
**Pipeline folder:** `/outputs/pipeline/analysis-4-proposed-features/`
**Complexity:** MEDIUM
**Estimated time:** 1 day
**Dependencies:** BOTH Stakeholder Research AND Existing Solutions complete
**Must complete before:** Hardware/Software, Success Criteria, Limitations

**Agent sequence:**
```
00-task-frame
  ↓
01-deep-thinker (derive features from stakeholder constraints + existing solution gaps, ensure traceability)
  ↓
02-synthesizer (organize features by priority, ensure comprehensive coverage)
  ↓
03-spec-checker (STRICT) + 03-authenticity (parallel: features specific/testable/A-level appropriate, avoid over-engineering)
  ↓
04-gateway (guidance for writing features with justification links to evidence)
  ↓
05-student-writer (produce features section with traced justifications)
```

**Success criteria:**
- 6-12 specific features
- Each feature justified (linked to problem/stakeholder/gap)
- Features describe WHAT not HOW
- Features are testable (become success criteria later)
- Features don't include implementation details
- Solution type emerges naturally from requirements
- 300-500 words

**Key guidance:**
- deep-thinker: Every feature must trace to stakeholder constraint OR existing gap
- synthesizer: Group related features, prioritize by importance
- spec-checker: STRICT — features must be specific, no vague "user-friendly" statements
- authenticity: Avoid predetermined feel, show emergence
- student-writer: Include justification for each feature

**Quality gate:**
- ✓ Features trace to evidence
- ✓ WHAT not HOW focus
- ✓ Testable specifications
- ✓ Solution emerges naturally

---

### 5. Hardware and Software Requirements
**File:** `/outputs/analysis/5-hardware-software.md`
**Pipeline folder:** `/outputs/pipeline/analysis-5-hardware-software/`
**Complexity:** LOW-MEDIUM
**Estimated time:** 0.5 days
**Dependencies:** Proposed Features complete
**Can run parallel with:** Success Criteria

**Agent sequence:**
```
00-task-frame
  ↓
01-deep-thinker (identify tech requirements from features, justify each choice)
  ↓
02-spec-checker (STRICT) + 02-authenticity (parallel: appropriate depth, genuine justification not buzzwords)
  ↓
03-gateway (guidance for concise justified tech choices)
  ↓
04-student-writer (produce hardware/software section with justifications)
```

**Success criteria:**
- Programming language identified and justified
- Framework/libraries identified
- Database system identified (if applicable)
- End-user hardware requirements stated
- Development environment described
- Justifications genuine (not just "it's popular")
- 200-400 words

**Key guidance:**
- deep-thinker: Link each tech choice to features that need it
- spec-checker: STRICT — every choice must be justified
- authenticity: Justifications should show thinking, not marketing speak
- student-writer: Concise and direct

**Quality gate:**
- ✓ All tech choices justified
- ✓ End-user context considered
- ✓ Appropriate A-level scope

---

### 6. Success Criteria
**File:** `/outputs/analysis/6-success-criteria.md`
**Pipeline folder:** `/outputs/pipeline/analysis-6-success-criteria/`
**Complexity:** MEDIUM
**Estimated time:** 1 day
**Dependencies:** Proposed Features complete
**Can run parallel with:** Hardware/Software

**Agent sequence:**
```
00-task-frame
  ↓
01-deep-thinker (derive testable criteria from features, ensure comprehensive coverage)
  ↓
02-synthesizer (organize into functional/non-functional, check completeness)
  ↓
03-spec-checker (STRICT) + 03-authenticity (parallel: criteria specific/measurable/testable, student language)
  ↓
04-gateway (guidance for writing clear testable criteria)
  ↓
05-student-writer (produce success criteria with feature mapping)
```

**Success criteria:**
- 8-15 numbered specific criteria
- Each criterion measurable and testable
- Criteria cover full scope of features
- Mix of functional and non-functional
- Clear unambiguous language
- Each traces back to a feature
- 200-400 words

**Key guidance:**
- deep-thinker: Every feature must have corresponding criterion/criteria
- synthesizer: Standard functional/non-functional organization
- spec-checker: STRICT — must be testable (sets up Testing section)
- authenticity: Avoid corporate spec language
- student-writer: Include traceability to features

**Quality gate:**
- ✓ Criteria are testable
- ✓ All features covered
- ✓ Functional + non-functional mix
- ✓ Traceability clear

---

### 7. Limitations of Proposed Solution
**File:** `/outputs/analysis/7-limitations.md`
**Pipeline folder:** `/outputs/pipeline/analysis-7-limitations/`
**Complexity:** LOW
**Estimated time:** 0.5 days
**Dependencies:** ALL previous subsections complete

**Agent sequence:**
```
00-task-frame
  ↓
01-deep-thinker (identify honest limitations: scope, technical, approach, skill level)
  ↓
02-spec-checker + 02-authenticity (parallel: appropriately honest, genuine student awareness)
  ↓
03-gateway (guidance for honest but not defeatist tone)
  ↓
04-student-writer (produce limitations section)
```

**Success criteria:**
- 3-5 specific limitations
- Honest and realistic
- Mix of scope/technical/approach limitations
- Not generic ("might have bugs")
- Distinguish solvable vs inherent limitations
- Appropriate self-awareness
- 150-300 words

**Key guidance:**
- deep-thinker: Genuine limitations, not false humility or features-in-disguise
- spec-checker: Verify appropriate honesty for A-level
- authenticity: Show maturity and self-awareness
- student-writer: Honest but not defeatist tone

**Quality gate:**
- ✓ Specific not generic
- ✓ Honest self-awareness
- ✓ Mix of limitation types

---

## Execution Phases

### Phase 1: Foundation (Day 1)
**Run:** analysis-1-problem-identification
**Status:** Pipeline folder created, task frame ready

### Phase 2: Evidence Gathering (Days 2-5) — PARALLEL EXECUTION
**Run simultaneously:**
- analysis-2-stakeholder-research (Days 2-4)
- analysis-3-existing-solutions (Days 3-4)

**Critical:** Phase 3 cannot start until BOTH complete

### Phase 3: Synthesis (Day 5)
**Run:** analysis-4-proposed-features
**Status:** Awaiting Phase 2 completion

### Phase 4: Requirements Detail (Day 6) — PARALLEL EXECUTION
**Run simultaneously:**
- analysis-5-hardware-software (Day 6)
- analysis-6-success-criteria (Day 6)

### Phase 5: Completion (Day 7)
**Run:** analysis-7-limitations

### Phase 6: Integration Review (Day 8)
- Review all subsections for flow
- Check consistency (terminology, stakeholder references)
- Verify discovery arc (solution emerges naturally)
- Final authenticity pass

---

## Quality Gates Summary

### After Phase 2 (Evidence complete):
- ✓ Problem context established without solution predetermination
- ✓ 9 stakeholders with authentic varied voices and specific quotes
- ✓ Stakeholder constraints clearly identified
- ✓ 5-7 tools evaluated with balanced assessment
- ✓ Gap identified (video integration + forced engagement)
- ✓ Evidence sufficient to derive features

### After Phase 3 (Features defined):
- ✓ Features trace to stakeholder needs or existing gaps
- ✓ Features describe WHAT not HOW
- ✓ Solution type apparent from feature set
- ✓ No over-engineering beyond A-level scope

### After Phase 4 (Requirements complete):
- ✓ All tech choices justified
- ✓ Success criteria are testable
- ✓ Full feature coverage in criteria
- ✓ Ready for Design phase transition

### After Phase 5 (Section complete):
- ✓ Honest limitations identified
- ✓ Appropriate self-awareness shown
- ✓ Section feels complete

### After Phase 6 (Integration review):
- ✓ Narrative flows as investigation
- ✓ Solution emerges, not predetermined
- ✓ Consistent terminology and references
- ✓ Authentic student voice throughout
- ✓ No Design/Development content leaked in
- ✓ Traceability clear throughout

---

## Risk Management

### High-Priority Risks

**Risk:** Stakeholder research feels scripted
**Impact:** CRITICAL (evidence foundation fails)
**Mitigation:** Use stakeholder agents fully, demand specific examples, allow disagreement, authenticity CRITICAL mode
**Check at:** Phase 2 completion quality gate

**Risk:** Solution feels predetermined
**Impact:** CRITICAL (undermines investigation narrative)
**Mitigation:** Broaden problem space initially, plant seeds not solutions, show emergence in Phase 3
**Check at:** Phase 3 and Phase 6 integration review

**Risk:** Existing solutions review superficial
**Impact:** HIGH (weakens gap identification)
**Mitigation:** Deep tool investigation, spec-checker STRICT mode, balanced assessment required
**Check at:** Phase 2 completion quality gate

**Risk:** Requirements lack traceability
**Impact:** MEDIUM (weakens justification)
**Mitigation:** Deep-thinker must derive from evidence explicitly, synthesizer creates traceability matrix
**Check at:** Phase 4 completion quality gate

---

## Conditional Routing Rules

**IF stakeholder research feels scripted:**
→ Loop back: researcher revises with more specificity + diversity
→ Authenticity re-reviews before proceeding

**IF existing solutions review is superficial:**
→ Loop back: researcher investigates deeper
→ Deep-thinker analyzes against constraints more explicitly

**IF features don't trace to evidence:**
→ Loop back: deep-thinker re-derives with explicit links
→ Synthesizer adds traceability

**IF success criteria not testable:**
→ Loop back: deep-thinker makes more specific
→ Spec-checker validates before student-writer

**IF discovery arc doesn't feel natural at integration review:**
→ Gateway agent revises writing guidance for problem/stakeholder sections
→ Student-writer adjusts tone/framing

---

## Memory Updates for Orchestrator

After each pipeline completes, update `/Users/king/nea-project/.claude/agent-memory/workflow-orchestrator/MEMORY.md` with:
- Workflow effectiveness (did agent sequence work well?)
- Quality gate patterns (what frequently needed revision?)
- Agent parameter tuning (which modes worked best?)
- Common scope issues (what tried to creep into wrong sections?)
- Discovery narrative techniques (what made emergence feel natural?)

---

## Current Status: PHASE 1 ACTIVE

**Next action:** Execute analysis-1-problem-identification pipeline
**Ready to proceed:** Yes (pipeline folder and task frame prepared)
**Estimated completion:** Analysis section fully complete in 8-10 days
