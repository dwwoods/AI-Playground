#!/usr/bin/env python3
"""Helper CLI for creating agent artifacts and logging handoffs."""

import argparse
from datetime import datetime
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
TEMPLATES = {
    "spec": ROOT / "docs" / "specs" / "SPEC-TEMPLATE.md",
    "task": ROOT / "docs" / "tasks" / "TASK-TEMPLATE.md",
    "review": ROOT / "docs" / "reviews" / "REVIEW-TEMPLATE.md",
}


def _ensure_template(name: str) -> str:
    path = TEMPLATES[name]
    if not path.exists():
        sys.exit(f"Template not found: {path}")
    return path.read_text()


def _write_file(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        sys.exit(f"File already exists: {path}")
    path.write_text(content)
    print(f"Created {path.relative_to(ROOT)}")


def create_spec(args: argparse.Namespace) -> None:
    slug = args.slug.strip().lower()
    spec_id = f"SPEC-{slug}"
    title = args.title or slug.replace("-", " ").title()
    content = _ensure_template("spec")
    today = datetime.utcnow().date().isoformat()
    replacements = {
        "[Component/Feature Name]": title,
        "SPEC-[slug]": spec_id,
        "[YYYY-MM-DD]": today,
    }
    for old, new in replacements.items():
        content = content.replace(old, new)
    output = ROOT / "docs" / "specs" / f"{spec_id}.md"
    _write_file(output, content)


def create_task(args: argparse.Namespace) -> None:
    task_id = args.task_id.upper()
    if not task_id.startswith("TASK-"):
        task_id = f"TASK-{task_id}"
    spec_id = args.spec_id
    adr_refs = args.adr_refs or "None"
    title = args.title or "TBD"
    content = _ensure_template("task")
    replacements = {
        "[TASK-ID]": task_id,
        "[Task Title]": title,
        "[TASK-XXX]": task_id,
        "[SPEC-slug]": spec_id,
        "[ADR-###, ... / None]": adr_refs,
    }
    for old, new in replacements.items():
        content = content.replace(old, new)
    output = ROOT / "docs" / "tasks" / f"{task_id}.md"
    _write_file(output, content)


def create_review(args: argparse.Namespace) -> None:
    task_id = args.task_id.upper()
    if not task_id.startswith("TASK-"):
        task_id = f"TASK-{task_id}"
    review_id = task_id.replace("TASK", "REVIEW")
    spec_id = args.spec_id
    adr_refs = args.adr_refs or "None"
    title = args.title or "TBD"
    content = _ensure_template("review")
    replacements = {
        "[TASK-ID]": task_id,
        "[Task Title]": title,
        "[TASK-XXX]": task_id,
        "[SPEC-slug]": spec_id,
        "[ADR-###, ... / None]": adr_refs,
    }
    for old, new in replacements.items():
        content = content.replace(old, new)
    output = ROOT / "docs" / "reviews" / f"{review_id}.md"
    _write_file(output, content)


def log_handoff(args: argparse.Namespace) -> None:
    timestamp = datetime.utcnow().isoformat(timespec="seconds") + "Z"
    log_path = ROOT / "docs" / "workflows" / "HANDOFF-LOG.md"
    if not log_path.exists():
        sys.exit("Handoff log not found. Run from repo root after cloning.")
    row = (
        f"| {timestamp} | {args.from_agent} | {args.to_agent} | {args.artifact} "
        f"| {args.state_from} → {args.state_to} | {args.notes} |\n"
    )
    with log_path.open("a", encoding="utf-8") as handle:
        handle.write(row)
    print(f"Logged handoff to {log_path.relative_to(ROOT)}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Agent helper tools")
    sub = parser.add_subparsers(dest="command", required=True)

    spec = sub.add_parser("spec", help="Create a SPEC-* file from the template")
    spec.add_argument("slug", help="Slug portion of the SPEC ID (e.g. payments-api)")
    spec.add_argument("--title", help="Human-readable component title")
    spec.set_defaults(func=create_spec)

    task = sub.add_parser("task", help="Create a TASK-* file from the template")
    task.add_argument("task_id", help="Task identifier, with or without TASK- prefix")
    task.add_argument("spec_id", help="Related SPEC ID (e.g. SPEC-payments-api)")
    task.add_argument("--title", help="Task title")
    task.add_argument("--adr-refs", help="ADR references, comma separated")
    task.set_defaults(func=create_task)

    review = sub.add_parser("review", help="Create a REVIEW-* file for a task")
    review.add_argument("task_id", help="Task ID to review")
    review.add_argument("spec_id", help="Related SPEC ID")
    review.add_argument("--title", help="Task title for the review header")
    review.add_argument("--adr-refs", help="ADR references, comma separated")
    review.set_defaults(func=create_review)

    handoff = sub.add_parser("handoff", help="Append a handoff entry to the log")
    handoff.add_argument("from_agent", help="Agent initiating the handoff")
    handoff.add_argument("to_agent", help="Recipient agent")
    handoff.add_argument("artifact", help="Primary artifact link")
    handoff.add_argument("state_from", help="Current state (e.g. PLANNING)")
    handoff.add_argument("state_to", help="Next state (e.g. TASKING)")
    handoff.add_argument("notes", help="Short notes for context")
    handoff.set_defaults(func=log_handoff)

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
