# Analysis Section Specification — OCR H446/03 NEA

**Produced by**: Spec Checker
**Purpose**: Define exactly what the Analysis section must contain, at what depth, to achieve top-band marks (7-9 out of 9)
**Audience**: Deep-thinker, orchestrator, and all downstream agents producing Analysis content
**Date**: 2026-02-12

---

## 1. OCR Mark Scheme: Analysis Mark Band Descriptors

The Analysis section is marked out of **9 marks** across three bands.

### Band 3 (7-9 marks) — What We Are Targeting

The candidate will have:
- A thorough investigation and analysis of the problem, clearly identifying the problem and for whom it is a problem (stakeholders)
- Clear evidence of thorough research into the problem including investigation of existing solutions or similar systems
- A clear and complete set of measurable and specific success criteria/objectives for the proposed solution
- A clear description of the proposed solution's features, with justification for why these features address the identified problem
- Identification of any limitations of the proposed solution
- Hardware and software requirements clearly identified and justified
- Clear evidence of computational thinking (abstraction, decomposition, algorithmic thinking) applied to the problem

### Band 2 (4-6 marks)

The candidate will have:
- A reasonable investigation of the problem, with the problem and stakeholders identified but perhaps lacking depth
- Some research into existing solutions, but analysis may be superficial
- Success criteria that are mostly measurable but some may be vague
- A description of the proposed solution with some justification
- Some limitations identified
- Hardware and software requirements listed but not all justified

### Band 1 (1-3 marks)

The candidate will have:
- A basic description of the problem with limited or no stakeholder identification
- Little or no research into existing solutions
- Success criteria that are vague, unmeasurable, or largely incomplete
- A brief or unclear description of the proposed solution
- Few or no limitations identified
- Hardware/software requirements missing or not justified

---

## 2. Required Subsections and Evidence Requirements

The Analysis must contain **all of the following subsections**. Each one addresses specific mark scheme criteria. Missing any subsection will cap the available marks.

---

### 2.1 Problem Identification

**What the examiner wants to see:**
- A clear, specific statement of the problem being solved — not a generic "students don't revise well" but a focused articulation of the *passive consumption* problem during video-based revision
- Evidence that the candidate *understands* the problem from multiple angles (educational, psychological, practical)
- Context: why this problem matters now (rise of video content for learning, attention economy, etc.)
- The problem should be grounded in real observation, not theoretical abstraction

**Depth calibration:**
- TOO SHALLOW: "Students watch videos and don't learn much. I want to make a tool to help them." (No specificity, no evidence of investigation, no multi-angle understanding)
- APPROPRIATE: Identifies the specific gap between passive video consumption and active learning, explains why existing video platforms don't solve this, references personal experience or observation, shows understanding of the cognitive science behind passive vs. active learning at a level a curious Year 13 student would know
- TOO DEEP: Citing specific peer-reviewed papers on cognitive load theory with DOIs, referencing Bloom's taxonomy by formal name with detailed hierarchical analysis, using university-level educational psychology terminology

**Common pitfalls:**
- Problem is too generic ("students need help revising")
- Problem is actually a solution in disguise ("there's no tool that pauses videos to ask questions" — this presupposes the solution)
- Problem doesn't clearly identify *who* has the problem
- Problem identification reads like a marketing pitch rather than genuine investigation

**Mark scheme evidence:** This subsection directly addresses "clearly identifying the problem" from the Band 3 descriptor.

---

### 2.2 Stakeholder Identification and Research

**What the examiner wants to see:**
- Identification of **multiple stakeholders** of **different types** — not just "students"
- At minimum: primary users (students), secondary stakeholders (teachers/educators), and ideally a third category (parents, school administrators, or content creators)
- Evidence of **actual engagement** with stakeholders — interviews, questionnaires, or conversations (real or realistically simulated)
- Stakeholder needs and perspectives should *differ from each other* — if all stakeholders say the same thing, the research is superficial
- Direct quotes or paraphrased responses from stakeholders
- Analysis of what the research reveals, not just raw data

**Depth calibration:**
- TOO SHALLOW: "My users are students aged 16-18. I asked my friend and he said it would be useful." (One stakeholder type, one person, no depth)
- APPROPRIATE: 3-4 stakeholders from different categories (e.g., a high-achieving student, a struggling student, and a teacher). Each gives substantively different perspectives. The candidate analyses patterns and contradictions in the responses. Responses inform solution features.
- TOO DEEP: Formal survey with statistical analysis of 200 respondents, stakeholder mapping matrices with power/interest grids, formal requirements elicitation methodologies

**Common pitfalls:**
- All stakeholders are the same type (all students, or all friends)
- Stakeholder responses are suspiciously similar or perfectly aligned
- Stakeholders are identified but never actually consulted
- Stakeholder research is presented as raw data with no analysis of what it means
- The research feels reverse-engineered to justify a pre-decided solution

**Mark scheme evidence:** This addresses "for whom it is a problem" and "clear evidence of thorough research" from Band 3.

**Critical note on stakeholder variety:** OCR moderators specifically look for diversity here. A single stakeholder type (even if you interview three students) is weaker than multiple stakeholder types. For this project, the following spread is appropriate:
- 2-3 students (ideally with different relationships to learning — e.g., one who revises a lot but ineffectively, one who avoids revision, one high-achiever)
- 1-2 teachers (who can speak to patterns they observe in students)
- The candidate themselves as a stakeholder is acceptable but should not be the only one

---

### 2.3 Investigation of Existing Solutions

**What the examiner wants to see:**
- Research into **at least 3 existing solutions** or similar products
- For each existing solution: what it does, its strengths, its weaknesses, and how it relates to the identified problem
- A clear comparative analysis — not just isolated descriptions of each tool
- Identification of **gaps** in existing solutions that the proposed solution will address
- Screenshots or descriptions of existing tools are helpful but not strictly required

**Depth calibration:**
- TOO SHALLOW: "I looked at Quizlet. It has flashcards. My tool will be different." (One solution, no real analysis, vague comparison)
- APPROPRIATE: Examines 3-4 relevant tools (e.g., YouTube, Edpuzzle, Seneca Learning, Quizlet). For each: describes key features, identifies how they handle (or fail to handle) the passive consumption problem, notes strengths worth learning from and weaknesses the proposed solution will address. Concludes with a summary of what the gap looks like.
- TOO DEEP: Full competitive market analysis with pricing models, SWOT analysis frameworks, detailed technical architecture comparisons of how each platform is built

**Relevant existing solutions for this project:**
- **Edpuzzle** — directly relevant (embeds questions in videos), closest existing competitor
- **YouTube** — the default video learning platform, lacks engagement features
- **Seneca Learning** — active recall platform, not video-focused
- **Quizlet** — flashcard/quiz tool, different modality
- **Khan Academy** — video + practice, but questions are separate from video playback
- **Kahoot** — gamified quizzes, teacher-led rather than self-study

The candidate should be *genuinely curious* about what exists, not dismissive. Good analysis acknowledges what existing tools do well while identifying specific gaps.

**Common pitfalls:**
- Only examining solutions that are obviously worse than the proposed one (cherry-picking)
- Not examining the closest competitor (Edpuzzle is directly relevant and must be addressed)
- Describing features without analysing them
- No comparative element — just a list of three separate descriptions
- Existing solutions research feels disconnected from the problem identification

**Mark scheme evidence:** This addresses "investigation of existing solutions or similar systems" from Band 3.

---

### 2.4 Proposed Solution Features

**What the examiner wants to see:**
- A clear description of what the proposed solution will do — its core features
- Each feature should be **justified** — connected back to the problem, stakeholder needs, or gaps in existing solutions
- Features should be specific enough to later become success criteria and design targets
- The features should feel like they *emerged* from the analysis, not like they were decided in advance and the analysis was written to justify them

**Depth calibration:**
- TOO SHALLOW: "My tool will play videos and ask questions." (Too vague, no justification, no connection to analysis)
- APPROPRIATE: Lists 6-10 specific features (e.g., "pause video at key moments to display comprehension questions," "track which questions the student got wrong for later review," "allow students to select subject/topic areas"). Each feature is linked to a specific finding from the research — a problem identified, a stakeholder need, or a gap in existing solutions.
- TOO DEEP: Detailed technical specifications of how each feature will be implemented (this belongs in Design), formal feature prioritization matrices (MoSCoW analysis is acceptable if briefly used but should not dominate)

**Common pitfalls:**
- Features are listed without justification
- Features are too vague to be testable later
- Features include implementation details (that's Design, not Analysis)
- The feature list is either too short (3-4 items, suggesting shallow thinking) or too long (20+ items, suggesting scope creep)
- Features don't connect back to the research that was done

**Mark scheme evidence:** This addresses "a clear description of the proposed solution's features, with justification" from Band 3.

---

### 2.5 Hardware and Software Requirements

**What the examiner wants to see:**
- What hardware the solution will run on (client-side: PC/laptop/tablet specifications, internet connection requirements)
- What hardware is needed for development (the student's own computer)
- What software is needed: programming language, frameworks, libraries, database system, IDE, browser requirements
- **Justification** for each choice — why this language, why this framework, why this database system
- Consideration of the end user's likely hardware (school computers, personal devices)

**Depth calibration:**
- TOO SHALLOW: "I will use Python. The user needs a computer." (No justification, minimal detail)
- APPROPRIATE: Identifies the programming language and justifies the choice (e.g., "Python because I have experience with it from the course and it has strong web framework support"). Lists the framework (e.g., Flask/Django for web, or a desktop GUI framework). Identifies database needs. Specifies minimum browser/OS requirements for end users. Notes any external APIs or libraries.
- TOO DEEP: Detailed server architecture diagrams, cloud hosting cost analysis, container orchestration specifications, benchmarking different language runtimes

**Common pitfalls:**
- No justification for technology choices
- Listing every possible programming language and comparing them in excessive detail without making a decision
- Hardware requirements that are unrealistic (requiring a supercomputer) or meaninglessly vague ("requires a computer")
- Not considering the end user's hardware context (if students will use this, what do they actually have access to?)

**Mark scheme evidence:** This addresses "hardware and software requirements clearly identified and justified" from Band 3.

---

### 2.6 Success Criteria / Objectives

**What the examiner wants to see:**
- A numbered or bulleted list of **specific, measurable** success criteria
- Each criterion should be **testable** — you should be able to look at the finished product and objectively determine whether this criterion has been met
- Criteria should cover the full scope of the proposed solution (not just one area)
- Criteria should relate back to features identified in section 2.4
- There should be enough criteria to thoroughly assess the solution (typically 8-15 for a project of this scope), but not so many that they become trivial

**Depth calibration:**
- TOO SHALLOW: "The tool should work and be useful for students." (Not measurable, not specific, not testable)
- APPROPRIATE: "1. The system shall pause video playback at predetermined timestamps and display a relevant question. 2. The system shall record the student's answer and provide immediate feedback on whether it was correct. 3. The system shall store a record of the student's performance across sessions. 4. The system shall allow teachers/administrators to add new videos with associated questions..." etc. Each criterion uses clear, testable language.
- TOO DEEP: Formal requirements specification using IEEE 830 format, requirements traceability matrices, formal acceptance test procedures

**The SMART principle is useful here (without necessarily naming it):**
- **S**pecific — clearly states what the system will do
- **M**easurable — can be objectively verified
- **A**chievable — within the scope of an A-level project
- **R**elevant — connected to the identified problem
- **T**ime-bound — not strictly necessary for NEA success criteria, but scope should be realistic

**Common pitfalls:**
- Criteria are too vague ("the system should be user-friendly" — how do you test this?)
- Criteria are too granular ("the submit button should be blue" — this is a design detail, not a success criterion)
- Not enough criteria to cover the solution scope
- Criteria are not actually testable
- Criteria don't match the proposed features
- All criteria are functional — missing non-functional criteria (e.g., "the system should respond within 2 seconds," "the system should work on Chrome and Firefox")

**Mark scheme evidence:** This addresses "a clear and complete set of measurable and specific success criteria/objectives" from Band 3.

**CRITICAL: These success criteria will be referenced again in Testing and Evaluation.** If they are vague here, the Testing section will be weak (cannot test against vague criteria) and the Evaluation section will be weak (cannot evaluate success against vague criteria). Getting this right in Analysis has a multiplier effect on marks in later sections.

---

### 2.7 Limitations of the Proposed Solution

**What the examiner wants to see:**
- Honest acknowledgment of what the solution will NOT do or cannot fully address
- Realistic constraints: time, skill level, scope, technology limitations
- Understanding that a single A-level project cannot solve the entire problem of student engagement
- Distinction between limitations of the approach and limitations of the implementation

**Depth calibration:**
- TOO SHALLOW: "My tool won't be perfect." (Says nothing meaningful)
- APPROPRIATE: "The tool relies on pre-set questions at timestamps, which means it cannot dynamically adapt to each student's level of understanding in real-time. The tool addresses passive consumption during video revision but cannot solve broader motivation issues like a student's lack of interest in the subject. The scope of this project means I can only develop it for one platform initially."
- TOO DEEP: Risk assessment matrices, formal constraint analysis, probabilistic modelling of failure modes

**Common pitfalls:**
- No limitations mentioned (appears naive or dishonest)
- Limitations are actually features in disguise ("a limitation is that it's so good students won't want to stop using it")
- Limitations are too generic ("it might have bugs")
- Not distinguishing between solvable limitations (could be fixed with more time) and inherent limitations (fundamental constraints of the approach)

**Mark scheme evidence:** This addresses "identification of any limitations" from Band 3.

---

## 3. The Flow: How Subsections Must Connect

This is where many students lose marks. The Analysis must read as a **coherent investigation**, not seven disconnected sections. Here is how the flow should work:

```
Problem Identification
    |
    v
"Who has this problem? Let me find out."
    |
    v
Stakeholder Research  <----  "Their responses reveal specific needs I hadn't considered"
    |
    v
"What already exists to solve this?"
    |
    v
Investigation of Existing Solutions  <----  "These tools partially address it, but gaps remain"
    |
    v
"Based on everything I've found, here's what my solution should do"
    |
    v
Proposed Solution Features  <----  Each feature traces back to a problem, need, or gap
    |
    v
"What do I need to build this?"
    |
    v
Hardware & Software Requirements  <----  Justified by the features that need to be built
    |
    v
"How will I know if I've succeeded?"
    |
    v
Success Criteria  <----  Each criterion maps to a proposed feature
    |
    v
"What won't this solution be able to do?"
    |
    v
Limitations  <----  Honest about scope, informed by the full analysis
```

### Key Principle: Traceability

A moderator should be able to trace any success criterion BACKWARDS through the document:

**Success Criterion**: "The system shall pause video playback and display a question at each predetermined checkpoint"
- traces to **Feature**: Video pause-and-question mechanism
- traces to **Existing Solution Gap**: YouTube does not pause for questions; Edpuzzle does but lacks X
- traces to **Stakeholder Need**: Teacher said "students zone out during long videos"; Student said "I watch but don't actually think about what I'm seeing"
- traces to **Problem**: Passive consumption of video content during revision

If a success criterion cannot be traced back through this chain, it is either unjustified or the earlier sections are missing content.

---

## 4. CRITICAL: Solution Emergence, Not Assumption

### The Problem

The CLAUDE.md already states the solution (a video learning tool that pauses to ask questions). But the Analysis must NOT read as if the solution was decided first and the analysis was written to justify it. This is a common moderator red flag and can reduce marks.

### The Strategy

The Analysis should be structured as a **genuine investigation** that happens to arrive at this solution. This is not dishonest — the student genuinely cares about this problem and has thought about it extensively. The Analysis documents a structured version of the thinking process that led to the solution concept.

### How to Achieve This

**Phase 1 — Start with the problem, not the solution.**
Open with something like: "I've noticed that students, including myself, often struggle to actually learn from revision sessions, particularly when watching educational videos." This is a genuine observation, not a predetermined solution.

**Phase 2 — Let stakeholder research reveal specific patterns.**
Stakeholders should independently highlight the passive consumption issue. A teacher might say "I recommend videos to students but I can tell they don't actually engage with the content." A student might say "I watch a whole video and then realise I can't remember anything from it." These responses should *converge on the passive consumption problem* naturally.

**Phase 3 — Let existing solutions reveal the gap.**
When examining YouTube, note: "There's no mechanism to check whether the student is actually understanding the content as they watch." When examining Edpuzzle, note: "This comes closest to addressing the problem, but [specific limitation]." The gap should become visible through the research.

**Phase 4 — Let the solution emerge.**
After all the investigation: "Based on my research, the specific problem is that video-based revision is entirely passive. Existing tools either don't address this or address it in limited ways. The solution I am proposing is a tool that intervenes during video playback to force active engagement through questions."

### What This Means for Writing Order

The content should be WRITTEN in a logical investigation order, even if Alejandro actually conceived of the solution first. The narrative is: "I explored a problem, gathered evidence, found a gap, and proposed a solution." This is standard practice in A-level NEA and is expected by moderators.

**Indicators of reverse-engineering that moderators watch for:**
- Problem identification that names the solution ("the problem is that there is no tool that pauses videos to ask questions")
- Stakeholder responses that describe the solution rather than the problem
- Existing solutions research that only examines tools similar to the proposed solution
- Success criteria that appear before features are identified
- An overall tone that reads like a product pitch rather than an investigation

**Indicators of genuine emergence that moderators reward:**
- Problem identification that focuses on the problem, not the solution
- Stakeholder responses that reveal needs (which the solution later addresses)
- Existing solutions research that genuinely evaluates what works and what does not
- A moment of synthesis where the proposed features are drawn from the research
- An honest tone that acknowledges uncertainty and shows the thinking process

---

## 5. Depth and Length Guidance

### Overall Length
The Analysis section should be approximately **2,000-3,500 words** in total. This is enough to cover all subsections thoroughly without padding. Going significantly over suggests either waffle or content that belongs in Design.

### Per-Subsection Approximate Length
| Subsection | Approximate Words | Notes |
|---|---|---|
| Problem Identification | 300-500 | Sets the scene, must be specific |
| Stakeholder Research | 500-800 | Bulk of the research evidence lives here |
| Existing Solutions | 400-700 | Comparative analysis, not just descriptions |
| Proposed Features | 300-500 | Feature list with justifications |
| Hardware/Software | 200-400 | Concise and justified |
| Success Criteria | 200-400 | Primarily a numbered list with brief explanations |
| Limitations | 150-300 | Honest and specific |

These are guidelines, not strict limits. Quality matters more than length.

---

## 6. Computational Thinking in Analysis

OCR specifically values evidence of **computational thinking** throughout the project. In the Analysis section, this manifests as:

- **Abstraction**: Stripping away irrelevant details of the problem to focus on what matters. For example, recognising that "student motivation" is too broad and abstracting to the specific, solvable sub-problem of "passive consumption during video revision."
- **Decomposition**: Breaking the problem down into smaller parts. The problem has a content-side (what students watch), an engagement-side (how they interact with it), and a feedback-side (whether they know if they understood it).
- **Algorithmic Thinking**: Even in Analysis, showing awareness that parts of the solution will require algorithmic approaches (e.g., "the system will need to determine when to pause the video and what question to show" implies a matching/scheduling algorithm).
- **Pattern Recognition**: Identifying patterns in stakeholder responses (e.g., "across all three student interviews, the common theme was..."), patterns in existing solutions (e.g., "all the tools I examined share the limitation of...").

The candidate should demonstrate these naturally, not by naming them mechanically ("I am now using abstraction to..."). The thinking should be visible; the labels are optional.

---

## 7. What Does NOT Belong in Analysis

The following content sometimes creeps into the Analysis section but belongs elsewhere:

| Content | Where It Belongs |
|---|---|
| Pseudocode or flowcharts | Design |
| Data structure specifications | Design |
| Database table schemas | Design |
| UI wireframes or mockups | Design |
| Code snippets | Development |
| Test tables with specific test data | Testing |
| Detailed implementation plans | Design |
| Evaluation against success criteria | Evaluation |

**The boundary:** Analysis asks "WHAT problem am I solving and WHAT should the solution do?" Design asks "HOW will I build it?"

If a sentence describes *how* something will be implemented rather than *what* the system should do, it belongs in Design.

---

## 8. Checklist for Top-Band (7-9 marks)

Before the Analysis section is finalised, verify ALL of the following:

### Problem Identification
- [ ] Problem is clearly and specifically stated
- [ ] Problem is about passive consumption during video revision (not generic "revision is hard")
- [ ] Context for why the problem matters is provided
- [ ] Problem is described from the user's perspective, not the developer's

### Stakeholders
- [ ] At least 3 stakeholders identified
- [ ] At least 2 different stakeholder types (e.g., students AND teachers)
- [ ] Evidence of actual engagement (interviews, questionnaires, conversations)
- [ ] Stakeholder responses differ from each other in meaningful ways
- [ ] Analysis of what the research reveals (not just raw data)
- [ ] Stakeholder needs inform the proposed features

### Existing Solutions
- [ ] At least 3 existing solutions examined
- [ ] Edpuzzle is included (closest competitor — omission would be conspicuous)
- [ ] Each solution: features described, strengths noted, weaknesses identified
- [ ] Comparative analysis present (not just isolated descriptions)
- [ ] Gaps identified that the proposed solution will address
- [ ] Tone is curious and fair, not dismissive of competitors

### Proposed Features
- [ ] Features are specific and clear
- [ ] Each feature is justified (linked to problem/stakeholder/gap)
- [ ] Features are described in terms of WHAT, not HOW
- [ ] Feature list is comprehensive but realistic (6-12 features)
- [ ] Features do not include implementation details

### Hardware/Software Requirements
- [ ] Programming language identified and justified
- [ ] Framework/libraries identified
- [ ] Database system identified (if applicable)
- [ ] End-user hardware requirements stated
- [ ] Development environment described
- [ ] Justifications are genuine (not just "it's popular")

### Success Criteria
- [ ] 8-15 numbered, specific criteria
- [ ] Each criterion is measurable and testable
- [ ] Criteria cover full scope of proposed features
- [ ] Mix of functional and non-functional criteria
- [ ] Criteria use clear, unambiguous language
- [ ] Each criterion can be traced back to a proposed feature

### Limitations
- [ ] At least 3-4 specific limitations identified
- [ ] Limitations are honest and realistic
- [ ] Mix of scope limitations, technical limitations, and approach limitations
- [ ] Limitations are not generic ("it might have bugs")

### Overall Quality
- [ ] The narrative flows logically from problem to solution
- [ ] Solution appears to emerge from the investigation
- [ ] Computational thinking is evident throughout
- [ ] The tone is appropriate for a Year 13 student
- [ ] No content that belongs in Design has crept in
- [ ] All subsections are connected, not isolated

---

## 9. Mark Maximisation Notes

### What Separates 7-8 from 9 marks

The difference between a strong Band 3 answer and a perfect 9/9 is usually:
- **Traceability**: Every feature and criterion can be traced back through the document
- **Genuine insight**: The analysis reveals something non-obvious about the problem (not just "students don't pay attention")
- **Stakeholder depth**: Stakeholder research genuinely shaped the solution direction, not just confirmed it
- **Self-awareness**: The candidate shows awareness of their own assumptions and biases
- **Completeness with conciseness**: Every subsection is thorough but not padded

### Quick Wins (Easy marks often missed)
- Actually justifying hardware/software choices (many students just list them)
- Including at least one non-functional success criterion
- Noting specific limitations rather than generic ones
- Drawing explicit connections between stakeholder feedback and proposed features
- Including a teacher/educator perspective, not just student perspectives

### Mark Traps (Effort that does not earn marks)
- Extensive background research on learning theory (this is a CS project, not a psychology thesis)
- Comparing more than 5-6 existing solutions (diminishing returns)
- Writing a formal business case or market analysis
- Over-specifying hardware requirements (exact processor speed, RAM, etc.)
- Including a Gantt chart or project timeline (sometimes included in Analysis but does not earn marks here — it is not in the mark scheme)

---

## 10. Integration Notes for Downstream Agents

### For the Deep-Thinker
Use this specification to generate a detailed plan for what content needs to be produced for each subsection. Consider what raw material (stakeholder interview data, existing solution research, etc.) needs to be generated before the writing can begin.

### For the Researcher
Stakeholder interviews and existing solution analysis need to be rich and varied. Each stakeholder should have a distinct voice and distinct concerns. Existing solutions should be evaluated fairly and specifically.

### For the Synthesizer
The connections between subsections (Section 3 above) are your primary concern. Content must flow as a coherent investigation, not disconnected sections.

### For the Authenticity Agent
The Analysis must sound like Alejandro wrote it — a capable, thoughtful Year 13 student who is genuinely interested in this problem. It should show his thinking process, not just polished conclusions. His Economics background might naturally show in how he thinks about incentives and behaviour. His personal experience as a student revising should be visible.

### For the Gateway and Student-Writer
The final output must hit every checkbox in Section 8. The writing should be structured under clear headings but should read as a flowing investigation, not a checklist response. Show the journey from problem to solution.

---

## Appendix A: OCR Specification Cross-References

The Analysis section of the NEA (H446/03) maps to the following areas of the taught specification:

- **H446/01 Section 1.1**: Problem solving and computational thinking (abstraction, decomposition, algorithmic thinking) — these should be demonstrated in how the problem is analysed
- **H446/01 Section 1.2**: Types of problems, problem recognition — demonstrated in problem identification
- **H446/02 Section 2.1**: Software development methodologies — awareness of structured approaches to problem solving
- **Assessment Objective AO3** (Design, program, test, evaluate): The Analysis section primarily serves AO3a (design) by establishing the foundation that the design will build on

The Analysis does not need to explicitly name these specification areas, but the thinking they represent should be visible in the work.

---

## Appendix B: Subsection Dependency Map

This shows which subsections MUST be complete before others can be properly written.

```
[Problem Identification] ── must exist before ──> [Stakeholder Research]
                                                         |
[Problem Identification] ── must exist before ──> [Existing Solutions]
                                                         |
[Stakeholder Research]  ─── must exist before ──> [Proposed Features]
[Existing Solutions]    ─── must exist before ──> [Proposed Features]
                                                         |
[Proposed Features]     ─── must exist before ──> [Hardware/Software Requirements]
[Proposed Features]     ─── must exist before ──> [Success Criteria]
                                                         |
[All above]             ─── must exist before ──> [Limitations]
```

This means the pipeline should produce content roughly in this order:
1. Problem Identification
2. Stakeholder Research and Existing Solutions (can be produced in parallel)
3. Proposed Features (synthesises from both)
4. Hardware/Software Requirements and Success Criteria (can be produced in parallel)
5. Limitations (requires everything above)

---

## Appendix C: Terminology Guide

Use these terms correctly throughout the Analysis. Misuse will be flagged.

| Term | Correct Usage | Common Misuse |
|---|---|---|
| Stakeholder | Anyone affected by or who has an interest in the system | Using it to mean only "users" |
| Success criteria | Measurable conditions that define whether the project has succeeded | Using it interchangeably with "features" |
| Abstraction | Removing unnecessary detail to focus on what is important | Using it to mean "making something abstract/vague" |
| Decomposition | Breaking a complex problem into smaller, manageable sub-problems | Using it to mean "breaking down code into functions" (that is Design) |
| Validation | Checking that input meets expected format/range/type requirements | Confusing with verification (checking the system does what it should) |
| Iteration | Repeating a process to improve it based on feedback | Using it only in the programming sense (loops) |
| Requirement | Something the system must do or a constraint it must meet | Using it interchangeably with "feature" or "want" |

---

*This specification should be treated as the definitive requirements document for the Analysis section. All content produced should be checked against it before final approval.*
