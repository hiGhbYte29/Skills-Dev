#!/usr/bin/env python3
"""Copy the skill to a new installation without merging into existing user files."""
import argparse
import os
import shutil
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[1] / "ai-method-figures"


def install(skills_dir):
    dest = skills_dir.expanduser() / SOURCE.name
    if dest.exists() or dest.is_symlink():
        print(f"保留已有路径，未写入 {dest}")
        return False
    if not (SOURCE / "SKILL.md").is_file():
        raise FileNotFoundError("未找到完整的 ai-method-figures 目录")
    shutil.copytree(SOURCE, dest, ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store"))
    print(f"已安装到 {dest}")
    return True


if __name__ == "__main__":
    home = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skills-dir", type=Path, default=home / "skills",
                        help="Destination parent, defaults to CODEX_HOME/skills.")
    install(parser.parse_args().skills_dir)
