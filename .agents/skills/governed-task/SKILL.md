---
name: governed-task
description: Governed task workflow for this repository. Use when Codex is asked to perform real work here that edits files, generates artifacts, prepares submission/release/deployment, or needs later verification; create a task directory, separate Orchestrator/Legislature/Judiciary/Executive responsibilities, preserve SSOT discipline, and record evidence. Do not use for pure conversation, explanation, brainstorming, or simple question answering with no repository changes.
---

# Governed Task

## Overview

Use this skill to run this repository's governed task workflow.
The canonical process lives in `governance/workflows/governed-task.md`.

When the user gives a task, first design the goal, then run PDCA against that goal.

## Quick Start

1. Read `AGENTS.md`, `governance/constitution.md`, `governance/rules/active.md`, `governance/workflows/governed-task.md`, and `governance/workflows/compatibility.md`.
2. Create a task directory:

```powershell
python scripts/new_task.py --title "<task title>" --slug "<short-slug>"
```

3. Fill task files in order: `TASK.md`, `CONTRACT.md`, `PLAN.md`, `CHECKPLAN.md`, `EXECUTION_LOG.md`, `VERDICT.md`, `FINAL_REPORT.md`.
4. Use `--structure` while working and `--completion` before final reporting:

```powershell
python scripts/check_task_structure.py --structure tasks/<task-dir>
python scripts/check_task_structure.py --completion tasks/<task-dir>
```

## Role Separation

- Orchestrator: own human conversation, create task directory, integrate outputs, write `TASK.md`, `PLAN.md`, `FINAL_REPORT.md`.
- Legislature: write `CONTRACT.md`; define goal, scope, non-goals, acceptance criteria, applicable rules, required evidence, assumptions, unresolved questions.
- Judiciary: write `CHECKPLAN.md` and `VERDICT.md`; verify outputs; do not fix deliverables.
- Executive: perform contracted work; write `EXECUTION_LOG.md`; do not change criteria or verdict.

## Contract Metadata

Each `CONTRACT.md` must include:

- `contract status`
- `accepted by`
- `goal derivation from user request`
- `independence mode`

Use `accepted by: ai-assumed` only for clear, low-risk tasks.
Use `accepted by: human-confirmed` for non-obvious, high-risk, destructive, external, or post-contract scope changes.

Use `independence mode: file-only` when roles are only separated through files.
Do not claim independent review unless `real-subagent` or `human-review` actually happened.

## Source Discipline

Treat these as SSOT:

- `governance/constitution.md`
- `governance/rules/active.md`
- user-provided source materials
- accepted task contracts
- manually approved specifications

Treat `generated/` outputs, summaries, inferred requirements, and AI-created analysis as derived data until explicitly promoted by the human.

## Stop And Ask

Stop and return to the human when the task requires:

- `governance/constitution.md` changes
- `governance/rules/active.md` changes
- scope changes after `CONTRACT.md` is fixed
- destructive actions
- external publication, submission, release, or deployment
- credentials, missing datasets, or unavailable tools
- more than two repair loops

## Validation Modes

Use:

```powershell
python scripts/check_task_structure.py --structure tasks/<task-dir>
python scripts/check_task_structure.py --completion tasks/<task-dir>
python scripts/check_task_structure.py --structure --allow-template tasks/_template
```

`--completion` rejects unfinished required task files, including TODO, empty required sections, `verdict: BLOCKED`, and incomplete final reports.

## Evidence Requirements

Every role report should include:

- role
- input files read
- output files written
- assumptions
- unresolved questions
- next recommended action

Do not claim a check passed unless it was actually run or otherwise concretely inspected.
