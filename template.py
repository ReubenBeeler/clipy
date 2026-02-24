#!/usr/bin/env python3
"""template.py — clipy template management tool.

Usage:
    python template.py init <dest>        Copy template to <dest>, renaming 'clipy' → dest name
    python template.py rename <new_name>  In-place rename across .py/.toml/.md files
"""

import argparse
import re
import shutil
import sys
from pathlib import Path

_EXCLUDE = {
    ".git",
    ".venv",
    "__pycache__",
    ".pytest_cache",
    ".ruff_cache",
    "dist",
    "build",
    "*.egg-info",
    ".coverage",
    "htmlcov",
}

_TEXT_EXTENSIONS = {".py", ".toml", ".md", ".txt", ".cfg", ".ini", ".yml", ".yaml"}


def _should_exclude(path: Path) -> bool:
    for part in path.parts:
        if part in _EXCLUDE or part.endswith(".egg-info"):
            return True
    return False


def _rename_content(text: str, old: str, new: str) -> str:
    """Replace all occurrences of old name with new name in text."""
    return text.replace(old, new)


def _rename_path(path: Path, old: str, new: str) -> Path:
    """Return path with old name replaced in each component."""
    parts = list(path.parts)
    new_parts = [p.replace(old, new) for p in parts]
    return Path(*new_parts)


def cmd_init(dest_str: str) -> int:
    src = Path(__file__).parent
    dest = Path(dest_str).resolve()

    if dest.exists():
        print(f"Error: destination '{dest}' already exists.", file=sys.stderr)
        return 1

    new_name = dest.name.replace("-", "_")
    if not new_name.isidentifier():
        print(
            f"Error: '{new_name}' is not a valid Python identifier. "
            "Use letters, digits, and underscores only.",
            file=sys.stderr,
        )
        return 1

    old_name = "clipy"
    print(f"Initializing '{new_name}' in {dest} ...")

    for src_file in sorted(src.rglob("*")):
        rel = src_file.relative_to(src)
        if _should_exclude(rel):
            continue
        if src_file.name == "template.py" and src_file.parent == src:
            continue

        dest_rel = _rename_path(rel, old_name, new_name)
        dest_file = dest / dest_rel

        if src_file.is_dir():
            dest_file.mkdir(parents=True, exist_ok=True)
        elif src_file.is_file():
            dest_file.parent.mkdir(parents=True, exist_ok=True)
            if src_file.suffix in _TEXT_EXTENSIONS:
                text = src_file.read_text(encoding="utf-8")
                text = _rename_content(text, old_name, new_name)
                dest_file.write_text(text, encoding="utf-8")
            else:
                shutil.copy2(src_file, dest_file)

    shutil.copy2(src / "template.py", dest / "template.py")

    print(f"Done. Next steps:\n  cd {dest}\n  uv sync\n  uv run {new_name} --help")
    return 0


def cmd_rename(new_name: str) -> int:
    root = Path(__file__).parent
    old_name = _detect_current_name(root)

    if old_name is None:
        print("Error: could not detect current package name.", file=sys.stderr)
        return 1

    if not new_name.isidentifier():
        print(
            f"Error: '{new_name}' is not a valid Python identifier.",
            file=sys.stderr,
        )
        return 1

    if old_name == new_name:
        print(f"Already named '{new_name}'. Nothing to do.")
        return 0

    print(f"Renaming '{old_name}' → '{new_name}' ...")

    files_to_update: list[Path] = []
    for path in sorted(root.rglob("*")):
        rel = path.relative_to(root)
        if _should_exclude(rel):
            continue
        if path.is_file() and path.suffix in _TEXT_EXTENSIONS:
            files_to_update.append(path)

    for path in files_to_update:
        text = path.read_text(encoding="utf-8")
        new_text = _rename_content(text, old_name, new_name)
        if new_text != text:
            path.write_text(new_text, encoding="utf-8")
            print(f"  updated {path.relative_to(root)}")

    _rename_paths_inplace(root, old_name, new_name)

    print("Done. Run 'uv sync' to rebuild the venv.")
    return 0


def _rename_paths_inplace(root: Path, old: str, new: str) -> None:
    """Rename files and directories containing old name (bottom-up)."""
    targets = [
        p
        for p in sorted(root.rglob("*"), key=lambda x: len(x.parts), reverse=True)
        if old in p.name and not _should_exclude(p.relative_to(root))
    ]
    for path in targets:
        new_path = path.parent / path.name.replace(old, new)
        if new_path != path:
            path.rename(new_path)
            print(f"  renamed {path.relative_to(root)} → {new_path.relative_to(root)}")


def _detect_current_name(root: Path) -> str | None:
    """Detect package name from pyproject.toml [project] name field."""
    pyproject = root / "pyproject.toml"
    if not pyproject.exists():
        return None
    text = pyproject.read_text(encoding="utf-8")
    match = re.search(r'^\s*name\s*=\s*"([^"]+)"', text, re.MULTILINE)
    return match.group(1).replace("-", "_") if match else None


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="clipy template management tool",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    subparsers = parser.add_subparsers(dest="command", metavar="<command>")

    init_p = subparsers.add_parser("init", help="Copy template to a new destination")
    init_p.add_argument("dest", help="Destination directory (name becomes the new project name)")

    rename_p = subparsers.add_parser("rename", help="Rename project in-place")
    rename_p.add_argument("new_name", help="New project name (valid Python identifier)")

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "init":
        return cmd_init(args.dest)
    elif args.command == "rename":
        return cmd_rename(args.new_name)
    else:
        parser.print_help()
        return 2


if __name__ == "__main__":
    sys.exit(main())
