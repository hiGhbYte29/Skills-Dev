#!/usr/bin/env python3
"""Copy the skill to a new installation without merging into existing user files."""
import argparse
import os
import shutil
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[1]
SKILL_NAME = "ai-method-figures"
CONTENTS = ("SKILL.md", "agents", "assets", "references", "scripts")


def install(skills_dir):
    dest = skills_dir.expanduser() / SKILL_NAME
    if dest.exists() or dest.is_symlink():
        print(f"Existing installation left unchanged at {dest}")
        return False
    for item in CONTENTS:
        if not (SOURCE / item).exists():
            raise FileNotFoundError(f"Missing skill component in this checkout: {item}")
    # A checkout also has project documentation, tools, and possibly local proofs.
    # Only the runtime files belong in the skill directory.
    dest.mkdir(parents=True)
    for item in CONTENTS:
        src = SOURCE / item
        if src.is_dir():
            shutil.copytree(src, dest / item,
                            ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store"))
        else:
            shutil.copy2(src, dest / item)
    print(f"Installed at {dest}")
    return True


if __name__ == "__main__":
    home = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skills-dir", type=Path, default=home / "skills",
                        help="Destination parent, defaults to CODEX_HOME/skills.")
    install(parser.parse_args().skills_dir)
