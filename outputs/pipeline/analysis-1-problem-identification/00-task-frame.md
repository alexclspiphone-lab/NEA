# Task Frame: Problem Identification

**Pipeline:** analysis-1-problem-identification
**Section:** Analysis — Problem Identification (1.1)
**Created:** 2026-02-12
**Orchestrator:** workflow-orchestrator

---

## TASK

Produce the Problem Identification subsection (1.1) of the Analysis section. This is the foundation piece that sets up the investigation without predetermining the solution. The content must establish Alejandro's personal observation of passive video consumption during revision, frame this as a genuine question worth investigating (not a foregone conclusion), and provide appropriate context for why effective revision matters.

**Core challenge:** Start with the problem space broadly (ineffective revision habits) then narrow to video-based passive consumption through personal observation — WITHOUT stating "I decided to build a video tool with questions." The solution must emerge later from evidence, not be announced here.

---

## SECTION

**Analysis — Problem Identification (1.1)**

**Spec requirements (from OCR H446/03 NEA):**
- AO1 (Knowledge): Demonstrates understanding of what makes revision effective/ineffective
- AO2 (Analysis): Identifies specific problem (passive video consumption) not generic "students struggle"
- AO3 (Design foundation): Establishes investigation scope for stakeholder research

**Mark scheme criteria addressed:**
- "Clearly identifying the problem" (Band 3 descriptor)
- Problem must be specific, grounded in observation, showing multi-angle understanding
- Context: why this problem matters now

---

## SPEC REQUIREMENTS

**From spec-checker's analysis-spec-requirements.md:**

**What the examiner wants to see:**
- A clear, specific statement of the problem — focused on passive consumption during video-based revision
- Evidence that candidate understands problem from multiple angles (educational, psychological, practical)
- Context: why this problem matters now (rise of video content for learning)
- Problem grounded in real observation, not theoretical abstraction

**Depth calibration:**
- TOO SHALLOW: "Students watch videos and don't learn much. I want to make a tool to help them."
- APPROPRIATE: Identifies specific gap between passive video consumption and active learning, explains why existing video platforms don't solve this, references personal experience, shows understanding of cognitive science at curious Year 13 level
- TOO DEEP: Citing peer-reviewed papers with DOIs, formal Bloom's taxonomy analysis, university-level educational psychology

**Common pitfalls to AVOID:**
- Problem too generic ("students need help revising")
- Problem is solution in disguise ("there's no tool that pauses videos to ask questions")
- Problem doesn't identify WHO has the problem
- Reads like marketing pitch rather than genuine investigation

**Content boundaries:**
- IN: Personal observation, hypothesis that problem is broader, brief context
- OUT: Solution ideas, design thinking, technical specifications, stakeholder data (that's next section)

---

## SUCCESS CRITERIA

This subsection will be considered complete and ready for downstream use when:

1. **Personal observation is authentic** — includes specific anecdote from Alejandro's experience (e.g., "last week I watched a 40-minute physics video but couldn't recall the key concepts afterward")

2. **Problem framing is exploratory** — tone is "I wondered if..." not "The problem is..." or "I decided to..."

3. **Scope is appropriately bounded** — focuses on video-based learning revision, not all revision methods or all learning problems

4. **Context is sufficient** — explains why video-based revision is common (YouTube, Khan Academy prevalence) and why passive consumption is problematic (doesn't ensure understanding)

5. **No solution predetermination** — doesn't mention "pausing videos" or "asking questions" or any specific tool concept

6. **A-level appropriate depth** — shows understanding of active vs. passive learning without academic citations or overly formal psychology terminology

7. **Length appropriate** — 300-500 words (sets up investigation without over-elaborating)

8. **Sets up next section naturally** — ends with implicit question "is this just me or do other students experience this?" which motivates stakeholder research

---

## SCOPE BOUNDARIES

**IN SCOPE:**
- Alejandro's personal observation of passive video watching during revision
- Specific example from his experience (watched video, didn't retain content)
- Recognition that video content is prevalent for student revision
- Understanding that passive consumption doesn't ensure learning
- Framing this as something worth investigating (not assumed universal)
- Brief context on why effective revision matters (exam preparation, understanding vs. memorization)

**OUT OF SCOPE:**
- Solution proposals (any mention of what tool to build)
- Stakeholder voices (those come in 1.2)
- Existing solutions analysis (that's 1.3)
- Technical considerations (that's later in Analysis)
- Design ideas (that's Design section)
- Detailed learning theory (too academic for this section)
- Other revision problems unrelated to video consumption (time management, motivation as primary focus)

**BOUNDARY CASES:**
- Brief mention of other revision methods (flashcards, notes) is OK as context, but focus must be video-based learning
- Noting that "other students might experience this too" is OK as investigation motivation, but don't present stakeholder data yet
- Mentioning cognitive science concepts like "active vs. passive learning" is OK at Year 13 understanding level, but don't cite academic sources

---

## CONSTRAINTS

**Realism constraints (Year 13 student capability):**
- Personal observation must sound genuine, not manufactured for NEA
- Understanding of learning psychology should be at "curious A-level student" level (read articles, thought about it) not university researcher level
- Problem identification should show thinking process, including initial assumptions and uncertainty
- Writing tone should be personal and exploratory, not formal academic paper

**NEA structural constraints:**
- Must connect logically to next subsection (stakeholder research) — the investigation arc must be clear
- Cannot predetermine solution (that would undermine entire Analysis narrative)
- Must be substantial enough to demonstrate "thorough investigation" but not so long it becomes unfocused
- Should show computational thinking awareness (recognizing a problem suitable for systematic investigation) without explicitly naming it

**Project context constraints:**
- Alejandro is Year 13 studying CS/Maths/Economics — can reference his own revision habits
- Current educational environment: heavy use of YouTube/video platforms for learning
- Target audience awareness: students like himself who revise using videos

---

## AGENT SEQUENCE

### 01 — researcher
**Focus:** Light web research for context-setting

**Tasks:**
- Web search: "student revision habits passive learning"
- Web search: "video-based learning effectiveness challenges"
- Web search: "active vs passive learning students"
- Gather 3-4 key insights about passive video consumption as a recognized educational challenge

**Output requirements:**
- Brief summary of why video-based revision is common
- Key insights about passive vs. active learning (at accessible level)
- Any statistics or observations about student video consumption habits
- Should take 15-20 minutes of web research — this is context-setting, NOT a literature review

**Conditional routing:**
- IF researcher finds insufficient accessible resources → expand search terms to include "YouTube learning," "educational videos effectiveness"
- IF all sources are too academic → find student-facing articles or educational blog posts instead

---

### 02 — spec-checker (parallel with authenticity)
**Mode:** STANDARD (not STRICT — this is a simple section)
**Focus:** Ensure A-level appropriate depth, no over-complexity

**Tasks:**
- Check that problem framing doesn't predetermine solution
- Verify depth is appropriate (not too shallow "videos are bad" or too deep with academic citations)
- Ensure computational thinking is implicit (recognizing solvable problem) without being mechanically stated
- Confirm personal observation feels motivated (not "I need to write an NEA so I picked this problem")

**Quality checks:**
- [ ] Problem is specific (passive video consumption) not generic (all revision is hard)
- [ ] No solution predetermination visible
- [ ] Context appropriate for Year 13 student knowledge
- [ ] No scope creep into stakeholder research or existing solutions
- [ ] Sets up investigation naturally

**Output requirements:**
- Validation notes on problem framing
- Flag any solution predetermination language
- Confirm depth calibration is correct
- Approve for gateway → student-writer OR request revision with specific guidance

**Status signal:**
- `ready` if checks pass
- `ready-with-concerns` if minor adjustments needed (note them for gateway)
- `needs-revision` if major issues (solution predetermined, too vague, wrong scope)

---

### 02 — authenticity (parallel with spec-checker)
**Mode:** STANDARD
**Focus:** Ensure personal observation feels genuine, not contrived for NEA

**Tasks:**
- Verify personal anecdote sounds real (specific video, specific subject, specific outcome)
- Check that exploratory tone is natural ("I noticed..." not "The problem facing modern students is...")
- Ensure Alejandro's voice is present (Year 13, studying CS/Maths/Econ, personally experiences this)
- Confirm no AI-sounding generic statements ("In today's digital age, students...")

**Quality checks:**
- [ ] Personal anecdote is specific (which video? which subject? what happened?)
- [ ] Tone is exploratory and personal, not declarative or formal
- [ ] Shows genuine thinking process (wondered if, noticed that, realized)
- [ ] Language appropriate for Year 13 student (not corporate, not overly casual)
- [ ] No manufactured "perfect" problem statement — should show natural discovery

**Output requirements:**
- Validation notes on authenticity
- Flag any manufactured-sounding elements
- Suggest specific details if anecdote feels generic
- Confirm personal voice is present

**Status signal:**
- `ready` if authentic
- `ready-with-concerns` if needs minor adjustments (note them for gateway)
- `needs-revision` if sounds scripted or AI-generated

---

### 03 — gateway
**Focus:** Create writing guidance for student-writer

**Input dependencies:**
- Read researcher's context insights
- Read spec-checker's validation notes
- Read authenticity's validation notes
- Review any concerns flagged

**Tasks:**
- Translate researcher's findings into student-accessible context points
- Incorporate spec-checker's guidance on depth and framing
- Incorporate authenticity's guidance on personal voice
- Create specific writing directions: structure, tone, key points to include/avoid

**Output requirements:**
- Clear section structure (opening personal anecdote, recognition of pattern, context on why it matters, framing as investigation question)
- Specific guidance on tone (exploratory, personal, not formal)
- List of key points to include from researcher's findings
- List of pitfalls to avoid (solution predetermination, generic problem statements)
- Example phrases that capture right tone
- Suggested transitions to next section (stakeholder research)

**Status signal:**
- `ready` when comprehensive guidance document complete

---

### 04 — student-writer
**Focus:** Produce the actual Problem Identification content

**Input dependencies:**
- Read gateway's writing guidance thoroughly
- Review researcher's context insights
- Note spec-checker and authenticity validation points

**Tasks:**
- Write 300-500 words of Problem Identification content
- Use authentic Alejandro voice (Year 13, CS/Maths/Econ student)
- Open with specific personal anecdote
- Frame problem as genuine observation worth investigating
- Provide context on video-based revision prevalence and passive consumption issue
- End with implicit investigation motivation (is this just me or broader issue?)

**Writing standards:**
- Personal and exploratory tone
- Show thinking process ("I noticed... I wondered... I realized...")
- Specific example from Alejandro's experience
- No solution predetermination
- Appropriate depth (curious Year 13 student level)
- Natural transitions and flow

**Output file:** `/outputs/analysis/1-problem-identification.md`

**Status signal:**
- `ready` when content complete and meets all success criteria

---

## CONDITIONAL ROUTES

**IF spec-checker flags solution predetermination:**
→ Gateway revises guidance to emphasize exploratory framing
→ Student-writer rewrites problem statement without solution references
→ Spec-checker reviews again before final

**IF authenticity flags manufactured anecdote:**
→ Gateway provides guidance for more specific, believable personal example
→ Student-writer revises with concrete details (subject, video length, what happened after)
→ Authenticity reviews again before final

**IF researcher finds insufficient context:**
→ Expand search scope to student-facing educational resources
→ Gather at least 2-3 accessible insights before proceeding

**IF student-writer output too long (>600 words):**
→ Gateway identifies areas to condense
→ Student-writer revises for conciseness
→ Aim for 300-500 word target

**IF student-writer output too short (<250 words):**
→ Gateway identifies areas needing expansion (usually context or personal observation detail)
→ Student-writer expands without padding
→ Maintain focus on problem not solution

---

## OUTPUT DESTINATION

**Pipeline working file:** `/outputs/pipeline/analysis-1-problem-identification/04-student-writer.md`
**Final deliverable:** `/outputs/analysis/1-problem-identification.md`

The student-writer's output will be copied to the final location after all quality checks pass.

---

## INTEGRATION NOTES

**Connects to:**
- **Next subsection (1.2 Stakeholder Research):** This subsection should end with implicit question "is this my experience or do others face this too?" which motivates stakeholder investigation
- **Spec-checker's requirements:** Directly addresses "clearly identifying the problem" criterion from Band 3 descriptor
- **Master plan Phase 1:** This is the foundation piece — all other subsections depend on getting this problem framing right

**Used by:**
- Stakeholder research (what to ask about)
- Existing solutions analysis (what problem to evaluate solutions against)
- Requirements specification (what problem features must solve)

---

## NOTES FOR AGENTS

**For researcher:**
- Keep it brief — you're providing context, not conducting literature review
- Find accessible sources (student blogs, educational articles) not academic papers
- 3-4 key insights are enough to set context

**For spec-checker:**
- Primary concern: solution predetermination
- Secondary concern: depth calibration (not too shallow or too academic)
- This section is relatively simple — don't over-complicate

**For authenticity:**
- Personal anecdote must be specific and believable
- Tone must be exploratory, not declarative
- Should sound like Alejandro genuinely experienced this and wants to investigate

**For gateway:**
- Your guidance determines whether student-writer produces appropriate content
- Be specific about tone, structure, and key points
- Translate technical validation into practical writing directions

**For student-writer:**
- This is YOUR voice (Alejandro) — make it personal
- Show your thinking process, not just conclusions
- Specific example > generic statement
- End with natural transition to stakeholder research (investigation motivation)

---

**Status:** [STATUS: ready-for-execution]
**Next step:** researcher begins web research for context
