# Governed AI Flow

Governed AI Flow is a lightweight repository template for making AI-assisted work traceable, reviewable, and repeatable.

It is built around a simple idea: before an AI executes a task, the system should define the goal, the acceptance criteria, the checks, the execution log, and the final verdict.

## Why This Exists

AI coding agents are useful, but solo workflows can quickly become hard to audit:

- What was the actual goal?
- Which sources were treated as authoritative?
- What did the AI change?
- Which checks were actually run?
- Was the result reviewed independently, or only self-reported?

This repository answers those questions with a small governed task protocol.

## Core Model

Each real work item is treated as one PDCA cycle around a designed goal.

- **Plan**: convert the user request into a goal, scope, non-goals, acceptance criteria, and check plan.
- **Do**: execute the work according to the contract and check plan.
- **Check**: evaluate evidence against the goal and acceptance criteria.
- **Act**: decide completion, repair, split, next task, or human approval wait.

The workflow separates four roles:

- **Orchestrator**: talks with the human, creates the task directory, integrates results, and writes the final report.
- **Legislature**: defines the contract and acceptance criteria. It does not implement.
- **Judiciary**: defines checks and writes the verdict. It does not fix deliverables.
- **Executive**: performs the contracted work. It does not approve its own result.

## Quick Start

Create a governed task:

```powershell
python scripts/new_task.py --title "Task title" --slug "short-slug"
```

Validate task structure while working:

```powershell
python scripts/check_task_structure.py --structure tasks/<task-dir>
```

Validate completion before final reporting:

```powershell
python scripts/check_task_structure.py --completion tasks/<task-dir>
```

Validate the template itself:

```powershell
python scripts/check_task_structure.py --structure --allow-template tasks/_template
```

## Repository Layout

```text
.
├── AGENTS.md
├── CLAUDE.md
├── GEMINI.md
├── agents/
│   └── roles/
├── governance/
│   ├── checks/
│   ├── rules/
│   └── workflows/
├── scripts/
│   ├── check_task_structure.py
│   └── new_task.py
└── tasks/
    ├── _template/
    └── YYYY-MM-DD-HHMM-slug/
```

Key files:

- `AGENTS.md`: entry instructions for Codex and other coding agents.
- `CLAUDE.md` / `GEMINI.md`: tool-specific entrypoints.
- `governance/workflows/governed-task.md`: canonical workflow.
- `governance/workflows/compatibility.md`: fallback protocol when real subagents are unavailable.
- `governance/rules/active.md`: active operating rules.
- `agents/roles/`: shared role definitions.
- `.agents/skills/governed-task/SKILL.md`: Codex repo skill.
- `.codex/agents/`: Codex custom agents.

## Task Directory

A full governed task contains:

```text
TASK.md
CONTRACT.md
PLAN.md
CHECKPLAN.md
EXECUTION_LOG.md
VERDICT.md
FINAL_REPORT.md
artifacts/
generated/
```

`CONTRACT.md` records:

- `contract status`
- `accepted by`
- `goal derivation from user request`
- `independence mode`
- goal, scope, non-goals, acceptance criteria, and required evidence

## Validation Modes

`check_task_structure.py` has two main modes.

### Structure

`--structure` checks the task shell:

- required files
- required directories
- required headings
- duplicate required headings
- task directory naming
- verdict format

This is the default mode.

### Completion

`--completion` checks final readiness:

- all structure checks
- no unfinished markers in required task files
- no empty required sections
- no `verdict: BLOCKED`
- completed `FINAL_REPORT.md`

Completion validation intentionally checks required task files, not arbitrary reports under `artifacts/`.

## Independence Modes

Each task records how independent the review actually was:

- `file-only`: one AI session separates roles through files only.
- `separate-prompt`: one AI session performs an explicit second-pass review with a separate prompt.
- `real-subagent`: separate subagent threads or workers are used.
- `human-review`: a human reviews or approves the relevant step.

If real subagents are not available, the workflow records the limitation instead of pretending independent review happened.

## Task Modes

Current and planned task modes:

- `full`: the current default seven-file task directory.
- `strict`: high-risk work that should require `real-subagent` or `human-review`.
- `lite`: planned future mode for small tasks. One-file generation is not implemented yet.

## Human Authority

The human user is the final authority.

AI must stop and ask before:

- changing `governance/constitution.md`
- changing `governance/rules/active.md`
- changing scope after the contract is fixed
- destructive operations
- external publication, submission, release, or deployment

## Status

This is an early local workflow template.

The current focus is reliability of the governed task protocol: clear task evidence, explicit validation, and honest reporting of review independence.

## License

No license has been selected yet.
