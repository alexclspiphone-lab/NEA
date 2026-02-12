# Agent Pipeline Protocol

This directory is the **shared communication channel** between NEA workflow agents. Each agent reads the previous agent's output and writes its own, creating a chain of progressive refinement.

## Core Principle: Variable Workflows

**Pipelines are NOT fixed templates.** The workflow-orchestrator determines the exact sequence of agents for each task based on what the task actually needs. Two research tasks might have completely different pipelines. A design task might loop back to the deep-thinker if the spec-checker flags issues. The only constant is the protocol — how agents read, write, and hand off.

## How It Works

1. The **workflow-orchestrator** creates a new pipeline run folder and writes `00-task-frame.md`
2. The task frame includes the **exact agent sequence** for this specific run
3. Each agent reads previous outputs and writes its own, following the sequence
4. Agents signal their status — the next agent only proceeds if the previous one signals `ready`
5. If an agent signals `needs-revision` or `blocked`, the orchestrator decides whether to loop back or adjust the sequence

## Pipeline Run Structure

```
/outputs/pipeline/{task-name}/
  00-task-frame.md         ← orchestrator: task definition + agent sequence
  01-{agent-name}.md       ← first agent in sequence
  02-{agent-name}.md       ← second agent in sequence
  ...
  {N}-student-writer.md    ← final deliverable (if write-up is needed)
  pipeline-status.md       ← orchestrator: live tracking
```

File numbering is sequential by execution order. The agent names in filenames will vary per run.

## Example Pipelines (illustrative, not exhaustive)

**Stakeholder research + writeup:**
```
00-task-frame → 01-researcher → 02-deep-thinker → 03-synthesizer → 04-spec-checker → 04-authenticity → 05-gateway → 06-student-writer
```

**Quick existing solutions comparison:**
```
00-task-frame → 01-researcher → 02-spec-checker → 03-gateway → 04-student-writer
```

**Complex algorithm design:**
```
00-task-frame → 01-deep-thinker → 02-synthesizer → 03-spec-checker(STRICT) → 04-gateway → 05-student-writer
```

**Research-only (no writeup yet):**
```
00-task-frame → 01-researcher → 02-deep-thinker
```

**Quick doc addition:**
```
00-task-frame → 01-spec-checker → 02-gateway → 03-student-writer
```

**Design with spec rejection loop:**
```
00-task-frame → 01-deep-thinker → 02-spec-checker(STRICT) → [REJECTED] → 03-deep-thinker-v2 → 04-spec-checker → 05-gateway → 06-student-writer
```

**Broad research gathering (no interviews):**
```
00-task-frame → 01-researcher → 02-synthesizer → 03-deep-thinker
```

## The Task Frame Defines the Pipeline

The `00-task-frame.md` must include an `AGENT SEQUENCE` section that explicitly lists which agents run and in what order. This is the single source of truth for the pipeline. Example:

```markdown
AGENT SEQUENCE:
1. researcher — gather existing solutions data via web search
2. deep-thinker — analyze gaps between existing solutions and our tool
3. synthesizer — organize findings into NEA-ready clusters
4. spec-checker (STRICT) + authenticity (parallel) — validate
5. gateway — create writing guidance
6. student-writer — produce Analysis section content

CONDITIONAL ROUTES:
- IF spec-checker rejects → loop deep-thinker with spec feedback
- IF researcher finds insufficient data → expand search scope before proceeding
```

## Pipeline Status File Format

```markdown
# Pipeline: {task-name}
## Workflow: CUSTOM (determined by orchestrator)
## Started: {date}

| Step | Agent | Status | File |
|------|-------|--------|------|
| 00 | orchestrator | complete | 00-task-frame.md |
| 01 | researcher | complete | 01-researcher.md |
| 02 | deep-thinker | in-progress | 02-deep-thinker.md |
| 03 | synthesizer | pending | — |

## Current Step: 02
## Next Agent: deep-thinker → synthesizer
## Conditional Routes Active:
- IF deep-thinker produces 4+ approaches → synthesizer REQUIRED
- IF deep-thinker produces 1-2 approaches → skip synthesizer, go to spec-checker
## Notes:
- Researcher completed with 5 findings about existing solutions
```

## Agent Responsibilities

### When Reading (Input)
- **Always read `00-task-frame.md`** first — it defines your role in this specific pipeline
- Read ALL previous pipeline files, not just the immediately preceding one
- Check the `AGENT SEQUENCE` to understand what came before you and what comes after
- If a previous agent flagged concerns, address them explicitly
- If you're in a loop iteration (e.g., deep-thinker-v2), read the rejection feedback

### When Writing (Output)
- Write your output to the correct numbered file: `{step}-{your-agent-name}.md`
- Include the standard header (see template below)
- End with a clear status signal for the next agent
- If you identify issues with previous steps, note them in your output — do NOT modify previous files
- If your status is `needs-revision` or `blocked`, explain exactly what needs to happen

### Status Signals
- **ready** — work is complete, next agent can proceed
- **needs-revision** — something from a previous step needs fixing before this step can finish
- **blocked** — cannot proceed without external input (e.g., need user clarification)
- **ready-with-concerns** — can proceed but flagging issues for downstream agents to address

## Output File Header Template

```markdown
# {Agent Name} Output
**Pipeline:** {task-name}
**Step:** {step-number}
**Read from:** {list of files read}
**Status:** {ready / needs-revision / blocked / ready-with-concerns}

---

{agent's actual output here}
```

## Rules

1. **Never modify another agent's file** — append concerns to your own output
2. **Always read the task frame** (step 00) regardless of your position in the pipeline
3. **Write to the pipeline directory**, not directly to `/outputs/{section}/`
4. **Only the student-writer's final output** gets copied to the section output folder
5. **The workflow-orchestrator owns pipeline-status.md** — other agents don't modify it
6. **Follow the sequence in the task frame** — don't skip ahead or rearrange unless you signal `blocked` with a reason
7. **Parallel agents share a step number** — if spec-checker and authenticity run in parallel, they both use the same step number
8. **Loop iterations get new step numbers** — if deep-thinker runs a second time after a rejection, it gets the next available step number with a `-v2` suffix in the filename
