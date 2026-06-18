#!/usr/bin/env python3
"""Create a governed task directory from tasks/_template."""

from __future__ import annotations

import argparse
import re
import shutil
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TEMPLATE_DIR = ROOT / "tasks" / "_template"
TASKS_DIR = ROOT / "tasks"


def slugify(value: str) -> str:
    value = value.strip().lower()
    value = re.sub(r"[^a-z0-9]+", "-", value)
    value = value.strip("-")
    return value or "task"


def unique_path(path: Path) -> Path:
    if not path.exists():
        return path

    base = path.name
    for index in range(2, 1000):
        candidate = path.with_name(f"{base}-{index}")
        if not candidate.exists():
            return candidate
    raise RuntimeError(f"could not find a free task directory for {path}")


def replace_placeholders(task_dir: Path, values: dict[str, str]) -> None:
    for file_path in task_dir.rglob("*"):
        if not file_path.is_file():
            continue
        if file_path.suffix.lower() not in {".md", ".txt", ".yaml", ".yml"}:
            continue
        text = file_path.read_text(encoding="utf-8")
        for key, value in values.items():
            text = text.replace(f"{{{{{key}}}}}", value)
        file_path.write_text(text, encoding="utf-8", newline="\n")


def create_task(title: str, slug: str | None) -> Path:
    if not TEMPLATE_DIR.exists():
        raise FileNotFoundError(f"template directory not found: {TEMPLATE_DIR}")

    now = datetime.now()
    created_at = now.strftime("%Y-%m-%d %H:%M:%S")
    timestamp = now.strftime("%Y-%m-%d-%H%M")
    normalized_slug = slugify(slug or title)
    task_dir = unique_path(TASKS_DIR / f"{timestamp}-{normalized_slug}")

    shutil.copytree(TEMPLATE_DIR, task_dir)
    task_dir_display = task_dir.relative_to(ROOT).as_posix()
    replace_placeholders(
        task_dir,
        {
            "TITLE": title,
            "SLUG": normalized_slug,
            "CREATED_AT": created_at,
            "TASK_DIR": task_dir_display,
        },
    )
    return task_dir


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Create a governed task directory under tasks/."
    )
    parser.add_argument("--title", required=True, help="Human-readable task title.")
    parser.add_argument("--slug", help="Optional ASCII slug for the task directory.")
    args = parser.parse_args()

    task_dir = create_task(args.title, args.slug)
    print(task_dir.relative_to(ROOT).as_posix())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
