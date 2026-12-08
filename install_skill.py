#!/usr/bin/env python3
"""Conservative local installer for a single, already-reviewed Claude Skill folder.

This script does not download repositories, execute skill code, or install dependencies.
Usage:
  python install_skill.py /path/to/skill-folder [--project /path/to/project] [--force]
Default destination is ~/.claude/skills/<folder>.
Use --project to target <project>/.claude/skills/<folder>.
Existing destinations are never overwritten unless --force is supplied.
"""
from __future__ import annotations
import argparse
import re
import shutil
from pathlib import Path

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("--project", type=Path)
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()

    source = args.source.expanduser().resolve(strict=True)
    if not source.is_dir() or source.is_symlink():
        raise SystemExit("Source must be a real directory, not a symlink.")
    skill_md = source / "SKILL.md"
    if not skill_md.is_file() or skill_md.is_symlink():
        raise SystemExit("Source folder must contain a regular SKILL.md at its root.")

    name = source.name
    if not NAME_RE.fullmatch(name):
        raise SystemExit("Skill folder name must use lowercase kebab-case.")

    # Refuse symlinks and special files anywhere in the source tree.
    for item in source.rglob("*"):
        if item.is_symlink():
            raise SystemExit(f"Symlink refused: {item.relative_to(source)}")
        if not (item.is_dir() or item.is_file()):
            raise SystemExit(f"Special file refused: {item.relative_to(source)}")

    base = (args.project.expanduser().resolve() / ".claude" / "skills") if args.project else (Path.home() / ".claude" / "skills")
    base.mkdir(parents=True, exist_ok=True)
    destination = base / name

    if destination.exists():
        if not args.force:
            raise SystemExit(f"Destination already exists: {destination}\nBack it up or rerun with --force after reviewing.")
        if destination.is_symlink() or not destination.is_dir():
            raise SystemExit("Refusing to replace a symlink or non-directory destination.")
        shutil.rmtree(destination)

    shutil.copytree(source, destination, symlinks=False)
    print(f"Installed reviewed skill to: {destination}")
    print("No repository code was executed.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
