# Analysis Section Gateway Patterns

## 1.1 Problem Identification
- **Structure**: 4 movements (Personal Obs -> Scale Discovery -> Core Problem -> Transition)
- **Framing**: Problem-first, discovery-driven
- **Key constraint**: Zero solution references. Problem territory only.
- **Best data points**: Freesciencelessons scale, Ofcom video stats, active vs passive retention gap, engagement drop-off at 9-12min, 42% smartphone distraction
- **Authenticity anchor**: The Student Room quotes ("quick revision", "relearn") -- peer voices that reveal passive habits without Alejandro having to claim them
- **Word target**: 300-500 words (tight -- every sentence must earn its place)

## 1.2 Stakeholder Research
- **Structure**: 6 movements (Opening Bridge -> Familiarity Gap -> Passive Video -> Application Test + Feedback Gap -> Solution Convergence + Tensions -> Closing Transition to 1.3)
- **Framing**: Discovery-driven, sense-making. "What I found when I talked to people" not "research findings."
- **Key constraint**: Solution-adjacent quotes must be framed as independent convergence. Do NOT let stakeholders prescribe the solution.
- **Thematic not stakeholder-type organization**: Show the choice was deliberate (tried by type, reorganized by theme). This IS computational thinking.
- **Quote selection**: 10-12 from bank of 20. Tier 1 (6 must-include), Tier 2 (4 recommended), Tier 3 (optional). 60/40 analysis-to-quote ratio.
- **Voice correction pattern**: When authenticity flags voice_issue, provide explicit transformation table (AVOID column / USE INSTEAD column) with 10+ concrete swaps.
- **Word target**: 700-800 words. Most critical subsection; slight overshoot acceptable.
- **Anchor quotes**: Mrs. Patterson "confuse familiarity with understanding," Mia "during revision not after," Tyler "I will always take the easy route if you let me"
- **Must-include elements**: At least one surprise (high achiever vulnerability), at least one disagreement (Mrs. Patterson vs Jordan), Tyler characterized as execution-gap not unintelligent
- **Handoff from 1.1**: 1.1 ends with three direct questions ("did teachers notice...?"). 1.2 opens by answering them.
- **Handoff to 1.3**: End noting stakeholders named current tools but none address passive video consumption. Opens door to existing solutions analysis.

## 1.3 Existing Solutions
- **Structure**: 6 movements (Opening -> Video Platforms -> Active Recall Tools -> Edpuzzle -> Forest -> Gap Synthesis + Table)
- **Framing**: Investigation-driven, discovery narrative. "I started looking at..." not "In this section I evaluate..."
- **Key constraint**: Gap identification ONLY. No solution specification. 1.3 ends at "what's missing," 1.4 starts "what to build."
- **Edpuzzle is the centrepiece**: Gets 120-150 words (most of any tool). Must have emotional discovery beat: excitement -> realisation of limitation. Framing: "proves the concept, but architecturally teacher-dependent."
- **Personal experience map is critical**: First-person for YouTube/Quizlet/Seneca. Research language for Edpuzzle/Anki. Mixing these up = immediate authenticity failure.
- **Summary comparison table**: 7 tools x 6 criteria (Forces Engagement / Video Integration / Application Testing / Real-Time Feedback / Student-Directed / Simple). Makes gap visually undeniable. Frame as student sense-making, not professional matrix.
- **Quote budget**: 2-3 max from 1.2 (section is about TOOLS, not stakeholders). Best connections: Mia "definitions" -> Quizlet; Tyler "easy route" -> forced engagement; Tyler "stopped and asked" -> Edpuzzle.
- **Strawman avoidance**: Every tool gets genuine credit. Edpuzzle "proves the concept works" is essential. YouTube's content library is genuinely valuable. Moderators penalise dismissive evaluations.
- **Word target**: 500-650 words. Seven tools is tight -- Quizlet+Anki paired, Forest in 2 sentences, YouTube brief.
- **Handoff from 1.2**: "That made me want to look at what's already out there." Just pick up and go.
- **Handoff to 1.4**: End with gap pointing forward. "This gap is what I want to address." Reader should ask "so what will you build?"
- **Voice shift**: 1.3 is more investigative/evaluative than 1.1 or 1.2. Alejandro is synthesizing, not discovering feelings. "Analytical" still means student-analytical.

## 1.4 Proposed Solution Features
- **Structure**: 5 movements (Bridge+Synthesis -> Core Mechanism -> Student Control -> Sustained Engagement -> Forward Transition)
- **Framing**: Conclusion-drawing, purposeful. "Here's what it would need to do" not "My proposed features are..."
- **Key constraint**: Solution emergence. Features must feel like inevitable conclusions from 1.1-1.3, not a predetermined spec. Opening paragraph is the highest-risk moment in the entire Analysis.
- **Feature count**: 8 features in 3 implicit clusters (core: pause/questions/feedback; control: student-directed/existing-content; engagement: progress/wrong-answers/commitment). Can merge to 7 if tight.
- **Feature format**: Prose paragraphs, NOT numbered lists. Each feature 1-2 sentences: what it does + brief "because" connecting to earlier evidence.
- **Quote budget**: 0-2 fragments max. All useful quotes already in 1.2-1.3. Reference by context, do not re-quote.
- **WHAT/HOW boundary**: Strictest of any Analysis section. No implementation details whatsoever. "The system tracks performance" (WHAT) not "using a database" (HOW).
- **Word target**: 300-400 words. Shortest Analysis section. Brevity is a strength -- shows analytical maturity.
- **Handoff from 1.3**: "That's the space I want to focus on." Bridge: synthesise requirements, let solution type emerge, then elaborate features.
- **Handoff to 1.5/1.6**: End with forward look toward success criteria. "Now I need to work out what success would look like." One sentence max.
- **Voice shift**: More direct and purposeful than 1.1-1.3. Less narrative, more "here's what I concluded." Confidence from evidence, not from having known all along.
- **Computational thinking**: Decomposition shown through 3-cluster grouping (not labelled). Abstraction shown through synthesising stakeholder voices into requirements. Pattern recognition shown through opening synthesis.
- **Non-obvious mark opportunity**: Mentioning Aisha's "when to stop" need alongside progress tracking signals genuine investigation depth.
- **Enthusiasm**: One moment of genuine conviction allowed. "I think this combination could actually address the problem" -- no more.

## 1.5 Hardware and Software Requirements
- **Structure**: 5 paragraphs (YouTube API constraint -> Backend stack -> Frontend approach -> End-user requirements -> Dev environment)
- **Framing**: Practical, decisive. "Here's what I'm using and why." NOT discovery or narrative.
- **Key constraint**: Name and justify ONLY. Do not architect. No routes, schemas, API call patterns, client-server communication. That is all Design.
- **Most interesting choice leads**: YouTube API constraint forces JS and browser-based delivery. This constraint chain IS the computational thinking. Don't label it.
- **Experience calibration**: Python = full confidence. Flask = researched choice. JavaScript = constraint. SQLite = practical convenience. VS Code = matter-of-fact.
- **Authenticity risks**: "programmatically" (jargon), mark-scheme self-narration ("demonstrate SQL skills from spec"), formal phrasing ("appropriate for this project's scope"), comparison bloat (lengthy Django pros/cons).
- **Quote budget**: Zero. No stakeholder quotes. One Chromebook mention traces to research but needs no quote.
- **Word target**: 260-320 words. Shortest Analysis subsection. Brevity = strength.
- **Handoff from 1.4**: Can be minimal ("To build these features...") or jump straight into the YouTube constraint. 1.4 already set up the features.
- **Handoff to 1.6**: Clean stop is fine. No formal transition needed. VS Code/Chrome closing sentence is a natural endpoint.
- **Voice shift**: Most practical, least emotional section in Analysis. Student explaining tools to CS teacher, not writing narrative.
- **Rejected alternatives**: Max 1 sentence each. Django gets the brief comparison (shows genuine investigation). React/Node.js don't need explicit mention unless natural.
- **Tier 3 exclusions**: Jinja2 (Development), Git (Development), deployment context (Design), exact Python version, SQLite schema (Design), Flask routing (Design).

## 1.6 Success Criteria
- **Structure**: 4 parts (Opening bridge -> Functional criteria list -> Non-functional criteria list -> Closing forward reference)
- **Framing**: Codification. Alejandro draws a line under investigation and gets precise. Tone shifts from exploratory to structured -- natural endpoint of the thinking arc.
- **Key constraint**: WHAT to test, never HOW. No implementation, no test plans, no evaluation.
- **Criteria format**: Numbered list, "The system must..." for each. One sentence per criterion. No inline justifications or traceability.
- **Quote budget**: Zero. All evidence presented in 1.2-1.3. Criteria are self-standing.
- **SC2 metacomment**: Section's strongest mark-scoring moment. Acknowledging measurability difficulty = 9/9 marker. One sentence of candor mid-list.
- **Non-functional criteria**: 3 minimum (performance, compatibility, usability). Bold label, optionally one sentence showing understanding of the distinction.
- **Overlap risk**: Criteria involving similar concepts (session summary, cross-session persistence, completion indicator) must be clearly distinct in wording. Back-to-back reading test.
- **Word target**: 280-350 words. Conciseness = strength. Padding = weakness.
- **Handoff from 1.4/1.5**: 1.4 ends with "I need to define what success would look like." 1.6 opens by answering that call.
- **Handoff to 1.7/Testing**: Closing forward-references Testing and Evaluation. Include "I think" hedge.
- **Downstream multiplier**: Every criterion becomes a test case (Testing) and evaluation point (Evaluation). Specificity cascades into marks elsewhere.
- **13 criteria (10F + 3NF)**: Comfortably within 8-15 range. Proven in existing output.
- **Voice placement**: Formal criteria expected. Student voice in opening paragraph, SC2 metacomment, and closing paragraph only.
- **Formality IS authenticity**: "The system must..." is requirements engineering taught in A-level CS. Moderators expect it. Do not make criteria casual.

## 1.7 Limitations of the Proposed Solution
- **Structure**: 4 paragraphs (Opening + 4 limitations in flowing prose + closing sentence)
- **Framing**: Reflective, self-aware. Most candid section in Analysis. "While working through what the tool would need..." NOT "Before moving to design, I need to acknowledge..."
- **Key constraint**: IDENTIFY limitations only. No mitigations, no workarounds, no "I will..." statements. Analysis identifies; Design solves; Evaluation reflects.
- **Limitation order**: Content creation burden (biggest) -> Voluntary adoption/Jordan (most honest/mature) -> YouTube API dependency (technical) -> Excluded features (scope choices).
- **The Jordan limitation is the mark-maker**: Acknowledging the tool cannot help students who refuse to use it demonstrates the highest analytical maturity. Give it emotional weight: "this one is probably unfixable."
- **Edpuzzle callback**: Content creation limitation should connect back to 1.3's Edpuzzle analysis — "essentially the same limitation, just from a different angle." Shows interconnected thinking.
- **Trade-off language for YouTube**: "I chose YouTube because... but that creates a dependency." Shows deliberate choice awareness, not just risk listing.
- **Excluded features as scope choices, not failures**: "I decided not to include" + brief stakeholder connection (Mia/Tyler) + "but implementing either properly would mean the project becomes about X rather than Y."
- **Quote budget**: Zero direct quotes. Reference stakeholders by name and context only (Jordan, Mia, Tyler). All quotes already appeared in 1.2-1.4.
- **Closing pattern**: Honest triple-negative ("won't work for everyone, won't scale to every video, can't fix every problem") then grounded "I think" conviction. No procedural transition.
- **Word target**: 220-300 words. Concise. Second-shortest Analysis section.
- **Voice**: Most honest, least formulaic. The section where Alejandro sounds like he is genuinely thinking about boundaries, not completing a requirement.
- **Rewrite lesson**: First attempt failed on three counts — (1) proposed solutions ("I'll manually create questions"), (2) box-ticking opening ("I need to acknowledge"), (3) procedural closing ("The next step is to design"). These are the three fastest ways to kill a Limitations section.
- **Boundary violation pattern**: "For the NEA scope, I will..." is ALWAYS Design territory. This is the most common Analysis boundary violation in Limitations sections. Flag it prominently in every brief.

## Structural Template for Analysis Subsections
Each subsection benefits from:
1. Personal grounding (why Alejandro cares about this specific aspect)
2. Evidence/research (what he found when he investigated)
3. Synthesis (what this means for the problem/project)
4. Forward transition (what question this raises next)

## Content Staging Strategy
Evidence often applies to multiple sections. Gateway must decide WHERE each piece goes:
- Problem evidence -> 1.1
- Stakeholder perspectives -> 1.2
- Solution-validating research -> 1.3 or 2.4
- Feature justification -> 1.4
This prevents repetition and ensures each section has fresh material.
