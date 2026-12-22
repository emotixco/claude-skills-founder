#!/usr/bin/env python3
"""Check every SKILL.md the way something other than Claude Code would read it.

`claude plugin validate` is lenient about frontmatter: it passed a skill whose
description held an unquoted colon, which strict YAML rejects outright. The
directories that index these files are not lenient, so this runs the checks
that catch that class of mistake before it ships.

    python3 .github/scripts/check_skills.py

Exits 1 and lists every problem it found.
"""
from __future__ import annotations

import pathlib
import re
import sys

DASHES = {chr(0x2014): "em dash", chr(0x2013): "en dash"}  # written as code points so this file passes its own rule
TEXT_SUFFIXES = {".md", ".json", ".yml", ".yaml", ".py", ".sh"}


PLUGIN_DIR = "plugin"  # the folder submitted to the plugin directory
# What the directory accepts from an organization that is not Verified.
DIRECTORY_SUFFIXES = {".md", ".txt", ".json", ".yml", ".yaml", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico"}
DIRECTORY_TOOLS = {"Read", "Grep", "Glob", "LS"}
# The directory refuses a web address, a bare domain, an install command or a code block in any submitted file.
DIRECTORY_REFUSED_TEXT = {
    "a web address": re.compile(r"https?://|\bwww\."),
    "a domain name": re.compile(r"\b[A-Za-z0-9-]+\.(?:com|io|co|app|org|net|ai|dev|so|me|xyz)\b"),
    "a code block": re.compile(r"^\s*(?:```|~~~)"),
    "an install or download command": re.compile(
        r"/plugin\s+(?:install|marketplace)|\b(?:curl|wget|npx|brew|git clone)\s|\b(?:npm|pip|pip3)\s+install\b"
    ),
}
PLUGIN_TEXT_SUFFIXES = {".md", ".txt", ".json", ".yml", ".yaml"}


def frontmatter(text: str) -> str | None:
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 3)
    return text[4:end] if end != -1 else None


def check_skills(root: pathlib.Path, problems: list[str]) -> int:
    try:
        import yaml
    except ImportError:
        problems.append("pyyaml is not installed, so frontmatter was not parsed")
        return 0
    paths = sorted(root.glob(f"{PLUGIN_DIR}/skills/*/SKILL.md"))
    if not paths:
        problems.append(f"no skills found under {PLUGIN_DIR}/skills/*/SKILL.md")
    for p in paths:
        rel = p.relative_to(root)
        folder = p.parent.name
        fm = frontmatter(p.read_text(encoding="utf-8"))
        if fm is None:
            problems.append(f"{rel}: no frontmatter block")
            continue
        try:
            data = yaml.safe_load(fm)
        except yaml.YAMLError as e:
            first = str(e).splitlines()[0]
            problems.append(
                f"{rel}: frontmatter is not valid YAML ({first}). "
                "A value holding a colon, a hash or a quote needs quoting"
            )
            continue
        if not isinstance(data, dict):
            problems.append(f"{rel}: frontmatter is not a mapping")
            continue
        name = data.get("name")
        if name != folder:
            problems.append(f"{rel}: name is {name!r} but the folder is {folder!r}")
        tools = data.get("allowed-tools", [])
        if isinstance(tools, str):
            tools = tools.replace(",", " ").split()
        extra = [t for t in tools if t not in DIRECTORY_TOOLS]
        if extra:
            problems.append(
                f"{rel}: allowed-tools lists {', '.join(map(str, extra))}. "
                f"The plugin directory accepts only {', '.join(sorted(DIRECTORY_TOOLS))}"
            )
        desc = data.get("description")
        if not isinstance(desc, str) or not desc.strip():
            problems.append(f"{rel}: description is missing or not text")
        elif len(desc) > 1024:
            problems.append(f"{rel}: description is {len(desc)} characters, keep it under 1024")
    return len(paths)


def check_dashes(root: pathlib.Path, problems: list[str]) -> None:
    import subprocess

    out = subprocess.run(
        ["git", "ls-files", "--cached", "--others", "--exclude-standard"],
        cwd=root,
        capture_output=True,
        text=True,
        check=True,
    ).stdout.split()
    for rel in out:
        p = root / rel
        if p.suffix.lower() not in TEXT_SUFFIXES or not p.is_file():
            continue
        if rel.startswith("examples/"):
            continue  # unedited skill output, published as it came back
        text = p.read_text(encoding="utf-8", errors="replace")
        for ch, label in DASHES.items():
            if ch in text:
                line = text[: text.index(ch)].count("\n") + 1
                problems.append(f"{rel}:{line}: {label}, which this repo does not use")


def check_plugin_folder(root: pathlib.Path, problems: list[str]) -> None:
    """The submitted folder holds only file types the directory accepts."""
    for p in sorted((root / PLUGIN_DIR).rglob("*")):
        rel = p.relative_to(root)
        if p.is_symlink():
            problems.append(f"{rel}: is a link, and the submitted folder has to hold real files")
        elif p.is_file() and p.suffix.lower() not in DIRECTORY_SUFFIXES:
            problems.append(
                f"{rel}: the plugin directory does not accept this file type. "
                f"Keep scripts and other tooling outside {PLUGIN_DIR}/"
            )
        elif p.is_file() and p.suffix.lower() in PLUGIN_TEXT_SUFFIXES:
            lines = p.read_text(encoding="utf-8", errors="replace").splitlines()
            for n, line in enumerate(lines, 1):
                for label, pattern in DIRECTORY_REFUSED_TEXT.items():
                    if pattern.search(line):
                        problems.append(
                            f"{rel}:{n}: holds {label}, which the plugin directory refuses. "
                            f"Name the thing in words, and keep links in the repository README"
                        )


def check_manifests(root: pathlib.Path, problems: list[str]) -> None:
    """The root manifest is the plugin's manifest plus a path to its skills.

    The root one lets `claude plugin eval .` and a clone of the whole repo load
    the plugin. A version bumped in one and not the other would ship unnoticed.
    """
    import json

    inner_path = f"{PLUGIN_DIR}/.claude-plugin/plugin.json"
    try:
        inner = json.loads((root / inner_path).read_text(encoding="utf-8"))
        outer = json.loads((root / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        problems.append(f"plugin.json could not be read: {e}")
        return
    want = {**inner, "skills": f"./{PLUGIN_DIR}/skills"}
    if outer != want:
        keys = sorted(k for k in set(outer) | set(want) if outer.get(k) != want.get(k))
        problems.append(
            f".claude-plugin/plugin.json differs from {inner_path} in {', '.join(keys)}. "
            f"It has to be the same file plus \"skills\": \"./{PLUGIN_DIR}/skills\""
        )


def main() -> int:
    root = pathlib.Path(__file__).resolve().parents[2]
    problems: list[str] = []
    count = check_skills(root, problems)
    check_dashes(root, problems)
    check_plugin_folder(root, problems)
    check_manifests(root, problems)
    if problems:
        print(f"{len(problems)} problem(s):\n")
        for p in problems:
            print(f"  {p}")
        return 1
    print(f"{count} skills checked, frontmatter parses, no stray dashes, {PLUGIN_DIR}/ fits the directory rules.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
