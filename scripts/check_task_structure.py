#!/usr/bin/env python3
"""Validate governed task directory structure or completion state."""

from __future__ import annotations

import argparse
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TASKS_DIR = ROOT / "tasks"
TASK_DIR_RE = re.compile(r"^\d{4}-\d{2}-\d{2}-\d{4}-[a-z0-9][a-z0-9-]*$")
VERDICT_RE = re.compile(r"^verdict:\s*(PASS|FAIL|BLOCKED)\s*$", re.IGNORECASE | re.MULTILINE)
TODO_RE = re.compile(r"\bTODO\b", re.IGNORECASE)

REQUIRED_FILES = [
    "TASK.md",
    "CONTRACT.md",
    "PLAN.md",
    "CHECKPLAN.md",
    "EXECUTION_LOG.md",
    "VERDICT.md",
    "FINAL_REPORT.md",
]

REQUIRED_DIRS = ["artifacts", "generated"]

REQUIRED_HEADINGS = {
    "CONTRACT.md": [
        "contract status",
        "accepted by",
        "goal derivation from user request",
        "independence mode",
        "goal",
        "scope",
        "non-goals",
        "acceptance criteria",
        "applicable rules",
        "required evidence",
        "assumptions",
        "unresolved questions",
    ],
    "CHECKPLAN.md": [
        "checks",
        "commands",
        "evidence",
        "skipped checks",
    ],
    "VERDICT.md": [
        "verdict",
        "rationale",
        "checks performed",
        "checks skipped",
        "concrete evidence",
        "contract items satisfied",
        "contract items violated",
    ],
    "FINAL_REPORT.md": [
        "done",
        "changed files",
        "checks passed",
        "checks failed",
        "checks skipped",
        "human approval needed",
        "artifact location",
    ],
}

COMPLETION_REQUIRED_HEADINGS = [
    ("CONTRACT.md", "goal"),
    ("CONTRACT.md", "acceptance criteria"),
    ("CONTRACT.md", "required evidence"),
    ("CHECKPLAN.md", "checks"),
    ("CHECKPLAN.md", "evidence"),
    ("EXECUTION_LOG.md", "work performed"),
    ("EXECUTION_LOG.md", "commands run"),
    ("VERDICT.md", "rationale"),
    ("VERDICT.md", "checks performed"),
    ("VERDICT.md", "concrete evidence"),
    ("FINAL_REPORT.md", "done"),
    ("FINAL_REPORT.md", "changed files"),
    ("FINAL_REPORT.md", "checks passed"),
    ("FINAL_REPORT.md", "artifact location"),
]


def resolve_task_dir(raw_path: str) -> Path:
    path = Path(raw_path)
    if not path.is_absolute():
        path = ROOT / path
    return path.resolve()


def heading_pattern(heading: str) -> re.Pattern[str]:
    return re.compile(
        r"^\s{0,3}#{2,6}\s+" + re.escape(heading) + r"\s*$",
        re.IGNORECASE | re.MULTILINE,
    )


def heading_count(text: str, heading: str) -> int:
    return len(heading_pattern(heading).findall(text))


def extract_section(text: str, heading: str) -> str | None:
    pattern = re.compile(
        r"^\s{0,3}#{2,6}\s+"
        + re.escape(heading)
        + r"\s*$"
        + r"(?P<body>.*?)(?=^\s{0,3}#{1,6}\s+|\Z)",
        re.IGNORECASE | re.MULTILINE | re.DOTALL,
    )
    match = pattern.search(text)
    if not match:
        return None
    return match.group("body").strip()


def is_template_dir(task_dir: Path) -> bool:
    try:
        return task_dir.resolve() == (TASKS_DIR / "_template").resolve()
    except FileNotFoundError:
        return task_dir.name == "_template"


def is_meaningful_section(body: str | None) -> bool:
    if body is None:
        return False
    stripped = body.strip()
    if not stripped:
        return False
    if TODO_RE.search(stripped):
        return False
    placeholder_values = {"initial placeholder."}
    return stripped.lower().strip(" .") not in placeholder_values


def validate_structure(task_dir: Path, allow_template: bool) -> list[str]:
    errors: list[str] = []

    if not task_dir.exists():
        return [f"task directory does not exist: {task_dir}"]
    if not task_dir.is_dir():
        return [f"task path is not a directory: {task_dir}"]

    template = is_template_dir(task_dir)
    if template and not allow_template:
        errors.append("tasks/_template can only be validated with --allow-template")
    if not template and not TASK_DIR_RE.match(task_dir.name):
        errors.append(
            "task directory name must match YYYY-MM-DD-HHMM-slug, "
            f"got: {task_dir.name}"
        )

    for name in REQUIRED_FILES:
        path = task_dir / name
        if not path.is_file():
            errors.append(f"missing required file: {name}")

    for name in REQUIRED_DIRS:
        path = task_dir / name
        if not path.is_dir():
            errors.append(f"missing required directory: {name}/")

    for file_name, headings in REQUIRED_HEADINGS.items():
        path = task_dir / file_name
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8")
        for heading in headings:
            count = heading_count(text, heading)
            if count == 0:
                errors.append(f"{file_name} missing heading: {heading}")
            elif count > 1:
                errors.append(f"{file_name} duplicate heading: {heading}")

    verdict_path = task_dir / "VERDICT.md"
    if verdict_path.is_file():
        verdict_text = verdict_path.read_text(encoding="utf-8")
        if not VERDICT_RE.search(verdict_text):
            errors.append(
                "VERDICT.md must contain a line like 'verdict: PASS', "
                "'verdict: FAIL', or 'verdict: BLOCKED'"
            )

    return errors


def validate_completion(task_dir: Path, allow_template: bool) -> list[str]:
    errors = validate_structure(task_dir, allow_template=allow_template)

    if is_template_dir(task_dir):
        errors.append("tasks/_template cannot be completion-validated")
        return errors

    for name in REQUIRED_FILES:
        path = task_dir / name
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8")
        if TODO_RE.search(text):
            errors.append(f"{name} contains TODO")

    verdict_path = task_dir / "VERDICT.md"
    if verdict_path.is_file():
        verdict_text = verdict_path.read_text(encoding="utf-8")
        verdict_match = VERDICT_RE.search(verdict_text)
        if verdict_match and verdict_match.group(1).upper() == "BLOCKED":
            errors.append("VERDICT.md still has verdict: BLOCKED")

    for file_name, heading in COMPLETION_REQUIRED_HEADINGS:
        path = task_dir / file_name
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8")
        if not is_meaningful_section(extract_section(text, heading)):
            errors.append(f"{file_name} has empty or placeholder section: {heading}")

    final_path = task_dir / "FINAL_REPORT.md"
    if final_path.is_file():
        final_text = final_path.read_text(encoding="utf-8")
        for heading in [
            "done",
            "changed files",
            "checks passed",
            "checks failed",
            "checks skipped",
            "human approval needed",
            "artifact location",
        ]:
            if not is_meaningful_section(extract_section(final_text, heading)):
                errors.append(f"FINAL_REPORT.md is not complete: {heading}")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate governed task directory structure or completion state."
    )
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--structure",
        action="store_true",
        help="Validate structure only. This is the default.",
    )
    mode.add_argument(
        "--completion",
        action="store_true",
        help="Validate final task completion, including structure.",
    )
    parser.add_argument(
        "--allow-template",
        action="store_true",
        help="Allow structure validation of tasks/_template.",
    )
    parser.add_argument(
        "task_dir",
        help="Path to a task directory, e.g. tasks/2026-06-17-1200-sample.",
    )
    args = parser.parse_args()

    task_dir = resolve_task_dir(args.task_dir)
    if args.completion:
        mode_name = "completion"
        errors = validate_completion(task_dir, allow_template=args.allow_template)
    else:
        mode_name = "structure"
        errors = validate_structure(task_dir, allow_template=args.allow_template)

    if errors:
        print(f"FAIL {mode_name}")
        for error in errors:
            print(f"- {error}")
        return 1

    try:
        display_path = task_dir.relative_to(ROOT).as_posix()
    except ValueError:
        display_path = str(task_dir)
    print(f"PASS {mode_name} {display_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
