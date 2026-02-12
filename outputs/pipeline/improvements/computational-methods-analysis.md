# Deep Analysis: Computational Methods Justification in Analysis Section

**Produced by**: Deep-Thinker
**Date**: 2026-02-12
**Task**: Determine what computational methods content is needed, where it goes, and draft the addition

---

## Section Placement

This content belongs in **Analysis**, specifically addressing the Band 3 descriptor: "Clear evidence of computational thinking (abstraction, decomposition, algorithmic thinking) applied to the problem." The spec-checker document (Section 6, lines 370-380) explicitly states these concepts should be "demonstrated naturally, not by naming them mechanically."

The question is WHERE within the Analysis section. Options A-D are evaluated below.

---

## Problem Decomposition

The actual gap identified by the spec check is narrow but specific. The mark scheme wants evidence that the student has:

1. Recognised that this problem has characteristics that make it **solvable by a computer** (as opposed to, say, a better textbook or a tutor)
2. Shown computational thinking in how they approached the problem

**What the Analysis ALREADY does well (implicit computational thinking):**
- 1.1 demonstrates **abstraction** — it strips the broad "students don't revise well" problem down to the specific sub-problem of passive video consumption. The movement from personal anecdote to statistics to cognitive research is textbook problem narrowing.
- 1.2 demonstrates **pattern recognition** — Alejandro explicitly reorganised by theme because he "kept seeing the same ideas repeated across groups." He identifies cross-stakeholder patterns (familiarity-understanding gap, application as the test of understanding, forced engagement concept appearing independently in 7/9 interviews).
- 1.3 demonstrates **decomposition** — the comparison table breaks the problem into six independent requirements and evaluates each tool against them.
- 1.4 demonstrates **decomposition** — features are broken into distinct, independent capabilities.

**What is MISSING:**
A brief, explicit statement of WHY a computational solution is the right tool for this specific problem. The sentence currently in 1.4 starts this ("controlling exactly when a video pauses, presenting questions at specific timestamps, checking answers automatically, and tracking performance over time") but it reads as a passing observation rather than a justified claim. It needs slightly more substance — specifically, it needs to articulate what makes these tasks computational rather than manual.

---

## Depth Assessment

**Surface level.** This is a targeted gap-fill, not a complex decision. The computational thinking is already demonstrated throughout the Analysis — what's missing is a single moment where the student makes the connection explicit. The risk is overwriting, not underwriting.

---

## Solution Pathways

### Option A: Expand the existing sentence in 1.4

**The approach:** Take the current sentence ("When I thought about what that actually involves...") and expand it into 2-3 sentences that explain why these specific tasks require a computational solution.

**Pros:**
- Minimal disruption to existing flow
- The sentence already introduces the idea — expansion feels natural
- 1.4 is where features are justified, so computational justification belongs here logically
- Avoids adding weight to 1.1, which is already at a good length (~490 words)

**Cons:**
- Slightly front-loads 1.4 with justification before features are described
- The current sentence sits in the first paragraph, which is doing "synthesis bridge" work — adding too much here could slow the transition from gap identification to feature description

**Spec fit:** Good. The computational justification lands alongside the feature justification, which is where the mark scheme expects it.

**Scope:** Just right. 2-3 sentences in context of feature introduction.

### Option B: Add a paragraph to 1.1 at the end

**The approach:** Before the transition to stakeholder research, add a brief statement about why this problem calls for a computational solution.

**Pros:**
- Frames the entire investigation through a computational lens from the start
- Could strengthen the "I started wondering" moment — moving from "this is a problem" to "this is a problem a computer could help with"

**Cons:**
- 1.1 currently ends with a beautiful transition to stakeholder research ("But I wanted to understand how different people experienced this problem..."). Inserting content before this disrupts the narrative flow.
- At 1.1, the student hasn't yet identified WHAT the solution will be. Talking about computational methods before knowing you're building a tool feels premature and risks the "reverse engineering" problem the spec-checker document warns about (Section 4, lines 306-340).
- Section 1.1 is about the PROBLEM. Computational solvability is about the SOLUTION. This is a subtle section boundary issue.

**Spec fit:** Risky. Could make the Analysis feel like it's jumping to "I'll build software" before the investigation is complete.

**Scope:** Misplaced rather than wrong-sized.

### Option C: Create a new mini-section (1.1b or similar)

**The approach:** A short standalone section titled something like "Why This Problem Needs a Computational Solution."

**Pros:**
- Maximally explicit for the examiner
- Cannot be missed during marking

**Cons:**
- Feels like a mark-scheme checkbox, not a natural observation
- Breaks the narrative flow of the Analysis
- At ~50-100 words, it would be the shortest section by far and would look odd
- The spec-checker warns against content that "reads like a checklist response" (line 511)
- Adding a named section for this is what a student does when they've read the mark scheme and are ticking boxes — it undermines authenticity

**Spec fit:** Technically addresses the criterion but in a way that signals mark-scheme chasing rather than genuine analytical thinking.

**Scope:** Over-formalized for the content needed.

### Option D: Weave it into both 1.1 and 1.4

**The approach:** A brief computational observation in 1.1 and the expanded justification in 1.4.

**Pros:**
- Shows computational thinking is present throughout, not bolted on

**Cons:**
- All the problems of Option B apply to the 1.1 portion
- Splits a small amount of content across two locations, making neither feel substantial
- Creates a sense of repetition in a 4200-word document
- The content needed is only 50-100 words total — splitting that across two sections dilutes both

**Spec fit:** Marginally better coverage but at the cost of coherence.

**Scope:** Over-engineered for the amount of content needed.

---

## Flags & Concerns

**[CONCERN: Voice risk]** The biggest danger with computational methods content is that it sounds like a textbook. Phrases like "this problem is amenable to computational solution because..." or "the characteristics that make this computationally tractable are..." would immediately break Alejandro's voice. The content must sound like a practical observation, not an academic claim.

**[CONCERN: Don't over-explain]** The existing Analysis already demonstrates computational thinking implicitly. The addition is making it explicit for the examiner, not adding new intellectual content. If it's too long, it signals that the student didn't realise they were already doing it — which paradoxically weakens the impression.

**[CONCERN: The existing sentence is almost right]** The current 1.4 sentence lists the right things (timing control, question delivery, automated checking, persistence). What's missing is the WHY — why a human can't do these things reliably. That's a single additional observation, not a paragraph.

---

## Recommendation

**Option A: Expand the existing sentence in 1.4.** Here is the reasoning chain:

1. The computational thinking is already demonstrated implicitly throughout 1.1-1.4 (abstraction in 1.1, pattern recognition in 1.2, decomposition in 1.3-1.4). The examiner needs one moment where the student explicitly connects the dots.

2. That moment belongs in 1.4 because this is where the student transitions from "here's the problem" to "here's what a tool would need to do." The computational justification is the bridge between identifying needs and specifying features — it answers "why build software for this?"

3. The existing sentence already opens this door. It just needs to step through it with one more beat: the reason a computer is necessary is that the core tasks (pausing at exact timestamps, delivering questions in real-time, evaluating responses instantly, persisting data across sessions) require precision, consistency, and automation that a human cannot provide during a self-directed revision session. A student revising alone at 9pm cannot simultaneously watch a video, interrupt themselves at the right moments, generate questions, evaluate their own answers objectively, and track their performance over time.

4. This maps naturally to Alejandro's voice — it's the kind of practical observation a CS student would make when thinking about implementation.

### Draft Content (for downstream agents to refine)

**Replace the existing sentence in 1.4 paragraph 1:**

Current:
> "When I thought about what that actually involves — controlling exactly when a video pauses, presenting questions at specific timestamps, checking answers automatically, and tracking performance over time — it's clear this is a problem that needs a computational solution."

Proposed replacement (approximately 80 words):

> "When I thought about what that actually involves — pausing a video at the exact right moment, presenting a question before the student can continue, evaluating their response instantly, and tracking how they perform across sessions — I realised none of that can happen reliably without software. A student revising alone can't simultaneously watch, interrupt themselves at precise timestamps, test themselves objectively, and record their progress. Those tasks need the kind of precision and consistency that only a program can provide."

**Word count impact:** Net addition of approximately 40 words (from ~40 to ~80). Total Analysis moves from ~4200 to ~4240. Negligible.

### What this draft achieves:
- **Lists the computational tasks** (pausing, presenting, evaluating, tracking) — these are the operations
- **States why a human can't do them** (can't simultaneously watch, interrupt, test, record) — this is the justification
- **Uses Alejandro's natural framing** ("I realised," "a student revising alone") — grounded in the project's specific context, not abstract theory
- **Does NOT name computational concepts** — no "abstraction," no "decomposition," no "algorithmic thinking"
- **Feels like a practical observation** — a CS student thinking "wait, this literally requires a computer"

### What should be REMOVED:
Nothing else needs to be removed. The existing sentence is replaced entirely by the proposed text. No other content in the Analysis duplicates this.

---

## Summary of Action Required

| Item | Detail |
|------|--------|
| **Section** | 1.4, paragraph 1 |
| **Action** | Replace single existing sentence with ~80-word expansion |
| **Net word change** | +~40 words |
| **Voice** | Practical CS student observation, not academic terminology |
| **What it demonstrates** | Why the identified problem requires a computational solution |
| **What it does NOT do** | Name computational thinking concepts explicitly |

---

### Status: [STATUS: ready]

The analysis is complete. The content needed is narrow, the placement is clear, and the draft provides a starting point for the gateway and student-writer agents. No further research is needed — this is a gap-fill based on existing material, not new investigation.
