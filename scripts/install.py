#!/usr/bin/env python3
"""Install repository skills into a user skill directory without overwrites."""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
SKILLS_ROOT = REPO_ROOT / "skills"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Install personal Codex skills using symlinks or copies."
    )
    parser.add_argument(
        "--target",
        type=Path,
        default=Path.home() / ".agents" / "skills",
        help="destination directory (default: ~/.agents/skills)",
    )
    parser.add_argument(
        "--copy",
        action="store_true",
        help="copy skill directories instead of creating symlinks",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="show planned actions without changing the filesystem",
    )
    return parser.parse_args()


def skill_dirs() -> list[Path]:
    return sorted(
        path
        for path in SKILLS_ROOT.iterdir()
        if path.is_dir() and (path / "SKILL.md").is_file()
    )


def same_link(destination: Path, source: Path) -> bool:
    if not destination.is_symlink():
        return False
    try:
        return destination.resolve(strict=True) == source.resolve(strict=True)
    except OSError:
        return False


def main() -> int:
    args = parse_args()
    target = args.target.expanduser().resolve()
    skills = skill_dirs()
    if not skills:
        print("No installable skills found", file=sys.stderr)
        return 2

    conflicts: list[Path] = []
    current: list[Path] = []
    for source in skills:
        destination = target / source.name
        if same_link(destination, source):
            current.append(destination)
        elif destination.exists() or destination.is_symlink():
            conflicts.append(destination)

    if conflicts:
        print("Installation stopped; existing paths would be overwritten:", file=sys.stderr)
        for path in conflicts:
            print(f"  {path}", file=sys.stderr)
        print("Move or reconcile those paths manually, then rerun.", file=sys.stderr)
        return 2

    mode = "copy" if args.copy else "link"
    if args.dry_run:
        print(f"Target: {target}")
        print(f"Mode: {mode}")
        for source in skills:
            destination = target / source.name
            status = "already installed" if destination in current else "install"
            print(f"{status}: {source.name}")
        return 0

    target.mkdir(parents=True, exist_ok=True)
    for source in skills:
        destination = target / source.name
        if destination in current:
            print(f"unchanged: {destination}")
            continue
        if args.copy:
            shutil.copytree(source, destination)
        else:
            destination.symlink_to(source, target_is_directory=True)
        print(f"installed ({mode}): {destination}")

    print(f"Installed {len(skills)} skills. Restart Codex if they are not visible yet.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
