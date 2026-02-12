# Task Frame
**Pipeline:** analysis-1-2-stakeholder-research
**Step:** 00
**Agent:** workflow-orchestrator

---

TASK: Conduct stakeholder research through interviews with 9 stakeholders (3 teachers, 3 high achievers, 3 low achievers). Analyze responses for patterns, contradictions, and unexpected insights. Produce the Stakeholder Research subsection showing genuine investigation with diverse perspectives. This is THE MOST CRITICAL subsection of Analysis — it provides the evidence foundation that justifies all requirements and design decisions.

SECTION: Analysis - 1.2 Stakeholder Research

SPEC REQUIREMENTS:
- "Clear evidence of thorough research into the problem" (Band 3 — AO1)
- Multiple stakeholders of different types (not just students) (Band 3)
- Evidence of actual engagement (interviews, conversations) (AO2)
- Stakeholder responses must DIFFER meaningfully (shows real investigation, not confirmation bias)
- Analysis of what research reveals (not just raw data dumps) (AO2)
- Stakeholder needs inform proposed features (sets up 1.4)
- Evidence of computational thinking: pattern recognition across stakeholder types

SUCCESS CRITERIA:
- Minimum 9 stakeholder interviews completed (3 teachers, 3 high achievers, 3 low achievers)
- Specific quotes with real examples from different contexts (not generic statements)
- Clear patterns identified across stakeholder types (e.g., "All three high achievers mentioned time pressure...")
- Some disagreement/diversity present (not everyone agrees — shows authentic research)
- Clear constraints emerge naturally: time management, motivation, engagement verification, competing priorities
- Video consumption for revision mentioned naturally by multiple stakeholders (plants seed for solution direction without forcing it)
- Authentic voice per stakeholder (Jordan's language ≠ Ms. Patterson's language ≠ Priya's language)
- Organized by THEMES not by stakeholder type (shows analytical thinking, not just data collection)
- Final output: 500-800 words
- Demonstrates progression from 1.1 personal observation → broader investigation

SCOPE BOUNDARIES:
- IN: Interview questions, stakeholder responses with quotes, pattern analysis across groups, constraint identification, unexpected findings, diversity of perspectives
- OUT: Requirements derivation (belongs in 1.4), existing solutions analysis (belongs in 1.3), proposed features (belongs in 1.4/Design)
- BOUNDARY: Can mention existing tools stakeholders currently use (e.g., "Priya mentioned using Anki for flashcards"), but detailed analysis of those tools belongs in 1.3

CONSTRAINTS: Must be achievable by Year 13 student who conducted real interviews (not an AI generating perfect responses). Show genuine investigation process with surprising moments. Stakeholders should give realistic answers (some vague, some detailed, some contradictory). Personal observation from 1.1 seeds the investigation but doesn't constrain findings.

AGENT SEQUENCE:
1. researcher — Conduct 9 stakeholder interviews using available stakeholder agents. Interview questions should explore: current revision habits, specific pain points, experiences with video learning, time management strategies, ideal tool characteristics, what doesn't work for them. Allow genuine disagreement and unexpected responses.
   - Mode: FULL (this is the critical evidence-gathering section)
   - Input: 00-task-frame.md, 1.1 output (if available)
   - Expected output: 9 detailed interview transcripts/summaries with direct quotes, specific examples, authentic voice per stakeholder
   - Stakeholder agents to use:
     * Teachers: traditional-teacher (Mrs. Patterson), pragmatist-teacher (Ms. Johnson), progressive-innovator-teacher (Mr. Chen)
     * High achievers: strategic-high-achiever (Priya), + 2 more via general-purpose simulating natural-talent-achiever (Marcus) and hard-working-high-achiever (Aisha)
     * Low achievers: jordan-disengaged (Jordan), + 2 more via general-purpose simulating aware-procrastinator (Tyler) and hard-working-struggler (Mia)

2. deep-thinker — Analyze responses for patterns, constraints, unexpected insights, contradictions. What themes emerge? What do different stakeholder groups prioritize? Where do perspectives conflict? What constraints repeatedly appear?
   - Input: researcher output (all 9 interviews)
   - Expected output: Pattern analysis, constraint synthesis, key themes, unexpected findings, contradictions

3. synthesizer — Organize findings into thematic clusters (e.g., passive consumption patterns, time management challenges, motivation factors, verification needs) rather than by stakeholder type. Show cross-cutting insights.
   - Input: deep-thinker output
   - Expected output: Thematically organized findings with supporting quotes from multiple stakeholder types per theme

4. spec-checker (STRICT) + authenticity (CRITICAL) — parallel validation
   - spec-checker: Ensure responses show genuine diversity, sufficient depth, appropriate A-level evidence quality, avoid over-engineering
   - authenticity: Ensure each stakeholder has distinct voice, responses feel realistic (not scripted), analysis sounds like Year 13 student discovering patterns
   - Input: synthesizer output
   - Expected output: Approval or revision notes with specific concerns

5. gateway — Create detailed writing guidance for student-writer: which quotes to use, thematic structure, what to include/exclude, how to show analytical thinking, transitions between themes, how to reference 1.1 problem identification
   - Input: All upstream outputs + validation results
   - Expected output: Writing brief for student-writer with structural guidance, key quotes to feature, tone notes

6. student-writer — Produce final 1.2 Stakeholder Research content with embedded interview excerpts organized thematically and analytical commentary showing pattern recognition
   - Input: Gateway guidance + all upstream outputs
   - Expected output: /outputs/analysis/1-2-stakeholder-research.md

CONDITIONAL ROUTES:
- IF stakeholder responses feel scripted or too uniform → loop researcher with more specificity requirements + emphasis on diversity and realistic human variation
- IF spec-checker flags insufficient depth or missing stakeholder groups → researcher conducts additional interviews before proceeding
- IF authenticity flags same-voice problem across stakeholders → revise quotes with more persona-specific language and realistic variation
- IF deep-thinker finds no unexpected insights or contradictions → researcher re-interviews with probing follow-up questions to uncover genuine complexity
- IF synthesizer output is organized by stakeholder type instead of themes → restructure before validation
- IF gateway identifies missing thematic connections → loop back to synthesizer for better cross-cutting analysis

OUTPUT DESTINATION: /outputs/analysis/1-2-stakeholder-research.md
