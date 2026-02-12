# NEA Project Configuration

## What I'm Building

An A-level Computer Science NEA project: A video learning tool that addresses the passive consumption problem in student revision. The system pauses educational videos to ask questions, forcing active engagement instead of passive watching.

## Core Problem Being Solved

Students consume educational content passively (like entertainment) rather than actively learning. They focus on memorization over understanding, get distracted easily, and don't see how content applies to real life. This tool creates "forced engagement moments" during video revision.

## My Agent System

### Core Workflow Agents (`.claude/agents/`)

- **workflow-orchestrator**: Entry point — frames tasks, builds custom agent sequences, manages pipeline
- **workflow-router**: Determines optimal agent sequence for framed tasks
- **researcher**: Gathers ALL information — stakeholder interviews, web research, existing solutions, market analysis
- **deep-thinker**: Analyzes complex problems and generates multiple solution approaches
- **synthesizer**: Organizes ideas into logical clusters
- **spec-checker**: Ensures everything follows OCR A-level CS specification (not too simple, not too complex)
- **authenticity**: Makes sure my writing sounds like a Year 13 student, not AI
- **gateway**: Translates technical analysis into guidance for writing
- **student-writer**: Writes actual NEA content in authentic student voice
- **meta-learning**: Observes patterns and suggests system improvements

### Stakeholder Agents (`.claude/agents/stakeholders/`)

Teachers: traditional-teacher (skeptical veteran), pragmatist-teacher (experienced realist), progressive-innovator-teacher (tech-savvy early adopter)
High achievers: strategic-high-achiever (Priya-type), natural-talent-achiever (Marcus-type), hard-working-high-achiever (Aisha-type)
Low achievers: jordan-disengaged (checked out), aware-procrastinator (Tyler-type), hard-working-struggler (Mia-type)

## Agent Workflow — Variable Pipelines

Pipelines are NOT fixed templates. The orchestrator builds a custom sequence for each task based on what it actually needs. Examples:

- **Full research + writeup**: researcher → deep-thinker → synthesizer → spec-checker + authenticity → gateway → student-writer
- **Research only (no writeup)**: researcher → deep-thinker
- **Quick existing solutions check**: researcher → spec-checker → gateway → student-writer
- **Complex design**: deep-thinker → synthesizer → spec-checker (STRICT) → gateway → student-writer
- **Quick doc addition**: spec-checker (LIGHT) → gateway → student-writer
- **Spec rejection loop**: deep-thinker → spec-checker → [REJECTED] → deep-thinker-v2 → spec-checker → gateway → student-writer

### Pipeline Communication

Agents communicate through shared files in `/outputs/pipeline/{task-name}/`. Each agent reads previous outputs and writes its own. See `/outputs/pipeline/PIPELINE.md` for the full protocol.

## Output Rules

- All Analysis work → `/outputs/analysis/`
- All Design work → `/outputs/design/`
- All Development work → `/outputs/development/`
- All Testing work → `/outputs/testing/`
- All Evaluation work → `/outputs/evaluation/`

## Writing Standards

1. Sound like a Year 13 student (show thinking process, not just results)
2. Include genuine learning moments ("I initially thought... but then realized...")
3. Show iterations and changes in approach
4. Reference stakeholder feedback naturally
5. Demonstrate mark scheme criteria without being robotic

## Project Context

- Student: Alejandro, Year 13, studying CS/Maths/Economics
- Current stage: Analysis phase
- Focus: Video learning tool for active engagement during revision
- Target users: Students who struggle with passive content consumption

Market

What is a student? A student is an individual who is currently within an educational program or course and is learning skills to achieve personal goals or pursue passions/careers.

What is the purpose of an education? To make sense and expand, not only your knowledge, but your genuine understanding in a topic or area of study for it to be applicable and transferrable in other areas of the subject, and then also the real world.

---

What Often Goes Wrong

Students don't often pair what they learn with what they are doing, and often when students revise, they often get more distracted by trying to memorise then to actually learn. This, for some students, isn't effective or efficient, constant repetition of this approach makes learning and studying become far more boring, causing a diminishing private benefit to there studies, and shifts their focus to other forms of media and entertainment in order to benefit short term from what actual benefits them as an individual and society in the long run.

---

How Do Students Often Revise?

Active recall - to constantly test themself on material that they have already learned or made notes on. This is either through doing exam questions, verbally rephrasing the content they had just revised to themselves, using flashcards or doing quickfire practice questions.

Problems - As mentioned in the "what often goes wrong" paragraph, students end up focusing more on less efficient approaches to how they are using the revision technique, bottlenecking the potential of it.

Spaced repetition - Revisiting material over time rather than cramming everything the night before. Reviewing what you learnt a few days ago

Practice problems and past papers

Elaboration – Really important technique that can be integrated into everything: explaining the piece of content/education you had just revised as if you where teaching someoene, apply it to something else which you are: learning, hold an interest with, something which you interact with day to day. Reapply your learning to another scenario and theorise cause and effect.

Problems – to expand applicability, an individual requires the ability to be self-driven, often people with this ability are often curious and creative. If the student doesn't have a purposed level of exposure on their personal interest, or broad understanding of what there is out there in life, it bottlenecks the effectiveness of this method, can have adverse impacts on accuracy of learning if it's not applied effectively or accurately. Can have adverse impacts on motivation and the interest aspect, might be overwhelming and forced if not applied effectively.

Organized notes – writing notes in a notebook or digital platform like word or notability, most common method used as it is deemed "most effective" as writing something down helps individuals remember it more according to studies etc. It is the go to method of learning and revising which teachers often try to enforce in some sort of way.

Problems – Notes are not always effective if you don't like the subject, or if you are not actually understanding whats being written, often seen that it causes students to focus more on the writing aspect (looking neat, keeping up, trying to be efficient) then actually learning and absorbing. If notes are not paired with another technique of revision it can be extremely inefficient and uninteresting causing students to build the idea that studying is boring or long.

Variety in your methods (disagree to a certain extent) – applying multiple different revision techniques in order to stay interested and not get "bored" of focusing on one thing. Effective when the problem with the individual isn't that there isn't interest in the subject, rather that they don't see the method they are using consistently effective based on the subject, or type of content they are learning.

Problems – applying different methods of revision don't fix underlying issues that exist within the current market of students, where they concentrate a lot of their life and free time on social media or short term fun. the goal here isn't to façade interest with short term fixes, but to try provide a long term solution.

Group study

---

What's the Problem Here?

Procrastination Lack of motivation Poor time management Overconfidence Distraction Unclear methods Exam anxiety Too much content No immediate rewards Competing priorities Mental health problems

---

Why Does the Problem Exist?

Students don't like studying. They don't see the benefit. They don't know why or how it would apply to them. They don't always have a view on education as something important. Young people are significantly more exposed to alternative methods of satisfaction through the usage of media and games. Circumstance (not always possible to amend solely using a service). Don't know where to start. Development factors as a young person (brain developing, not directly fixable with a solution, but can be shifted over consistent positive habits or behaviours). Students are used to an educational approach which they don't like. Too many resources and solutions which don't fully cater to the specific needs of a student.

Gap in the market, where there are so many different alternatives of learning that don't always suit all the specific needs of a students ability to revise accurately and with purpose, there is a need for a single point of access where one tool is able to factor in the students unknowing needs.

Mindset, students aren't always aware of the gap in their potential that they are causing due to a belief that it's not worth the hassle, they are closing doors that they hadn't yet looked through. Students don't see the need to fix the issue.

These problems are under the umbrella of lacking the passion and ability to extend learning of there content to how it can be applied in the day to day. Students often driven by pressure rather then passion.

---

Time Structure & Balance

Focus aswell on actualy time structure, some struggle with focusing to much on one thing because they see more necessary, but in reality, benefit to spreading time across other subjects is essential, not only would it be different content and maintain strong focus, but it will also be effective as its like doing spaced revision, where during that time you are not studying that topic, you are doing something else. So in summary:

being more efficient with time

keeping brain active

maintaining interest and focus

having an effective time schedule

not overworking in one, which can cause people to not do it for a long time after completing revision causing imbalances

However interest isn't only factored by diversity of content and subject, but also by the time you take consistently revising. Stopping after a while etc.
