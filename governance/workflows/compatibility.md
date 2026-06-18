# Compatibility Protocol

This repository is designed to be usable from Codex, Claude Code, Gemini CLI, and other AI coding tools.

## Role Mode

Every governed task records an `independence mode` in `CONTRACT.md`.

- `file-only`: one AI session separates roles through files only.
- `separate-prompt`: one AI session performs an explicit second-pass review with a separate prompt.
- `real-subagent`: separate subagent threads or workers are used.
- `human-review`: the human reviews or approves the relevant step.

## Fallback Rules

If real subagents are unavailable:

1. Record `independence mode: file-only` or `independence mode: separate-prompt`.
2. Do not claim independent review.
3. Keep role outputs separated in task files.
4. State the limitation in `VERDICT.md` or `FINAL_REPORT.md` when it matters.

If a task is high risk, use `real-subagent` or `human-review` instead of `file-only`.

High-risk examples:

- destructive operations
- external publication, submission, release, or deployment
- non-trivial scope reinterpretation
- active governance rule changes
- broad multi-file implementation

## Tool Notes

- Codex can use project custom agents in `.codex/agents/` when subagents are explicitly requested and available.
- Claude Code and Gemini CLI should follow `AGENTS.md`, their tool-specific entry file, and this compatibility protocol.
- When a tool cannot spawn subagents, it should not pretend that a subagent review occurred.
