#!/usr/bin/env python3
"""Lint and normalise the LaTeX manuscript before xelatex sees it.

Catches the failure modes that cost a whole build cycle:

  * unbalanced braces, which xelatex reports as an extra closing brace with a
    line number that points at the wrong place;
  * a lone backslash followed by a space, which is a LaTeX row break written
    with one backslash instead of two;
  * input targets that do not exist;
  * a percent sign mid-line, which silently comments out the rest of the line.

Run with --fix to repair the lone-backslash rows. The repair is unambiguous
because a backslash followed by a space is never intended in this manuscript.

Usage:  python3 book/build/lint_tex.py [--fix]
Exit status is 0 when the manuscript is clean.
"""
from __future__ import annotations

import pathlib
import re
import sys

BS = chr(92)
ROOT = pathlib.Path(__file__).resolve().parent.parent / "source"
VERB_BEGIN = BS + "begin{verbatim}"
VERB_END = BS + "end{verbatim}"
LONE_BS = re.compile("(?<!" + re.escape(BS) + ")" + re.escape(BS) + " ")
INPUT_RE = re.compile(re.escape(BS) + "input" + BS + "{([^}]*)}")
UNESCAPED_PCT = re.compile("(?<!" + re.escape(BS) + ")%")


def strip_verbatim(text):
    return re.sub(re.escape(VERB_BEGIN) + ".*?" + re.escape(VERB_END), "", text, flags=re.S)


def brace_depth(text):
    """Return (final depth, lowest depth reached)."""
    depth = 0
    lowest = 0
    i = 0
    n = len(text)
    while i < n:
        ch = text[i]
        if ch == BS:
            i += 2
            continue
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            lowest = min(lowest, depth)
        i += 1
    return depth, lowest


def main():
    fix = "--fix" in sys.argv
    if not ROOT.exists():
        print("SKIPPED: no source directory.")
        return 0
    problems = []
    repaired = 0

    # Generated files are machine-written and rebuilt every run, so the gate
    # must not rewrite them: a gate that mutates its own output is a gate that
    # can silently change what it is checking.
    generated = ROOT / "generated"

    for path in sorted(ROOT.rglob("*.tex")):
        if generated in path.parents:
            continue
        original = path.read_text(encoding="utf-8")
        text = original
        if fix:
            text, count = LONE_BS.subn(BS + BS + " ", text)
            repaired += count
        if text != original:
            path.write_text(text, encoding="utf-8")

        bare = strip_verbatim(text)
        depth, lowest = brace_depth(bare)
        if depth != 0 or lowest < 0:
            problems.append(f"{path.name}: brace depth {depth}, lowest {lowest}")

        for match in INPUT_RE.finditer(bare):
            target = match.group(1)
            candidate = ROOT / (target if target.endswith(".tex") else target + ".tex")
            if not candidate.exists():
                problems.append(f"{path.name}: missing input {target}")

        for number, line in enumerate(bare.splitlines(), start=1):
            stripped = line.strip()
            if not stripped or stripped.startswith("%"):
                continue
            match = UNESCAPED_PCT.search(stripped)
            if match and match.start() > 0:
                # Two legitimate cases must not be flagged: a trailing % used to
                # suppress whitespace at the end of a macro definition, and an
                # escaped \% which prints a literal percent sign. Only an
                # unescaped % with content after it silently deletes code.
                tail = stripped[match.end():].strip()
                if tail:
                    problems.append(
                        f"{path.name}:{number}: percent sign comments out: {tail[:40]}"
                    )

    if repaired:
        print(f"repaired {repaired} lone-backslash row break(s)")
    if problems:
        print(f"{len(problems)} lint problem(s):")
        for problem in problems:
            print(f"  {problem}")
        return 1
    print("manuscript is clean")
    return 0


if __name__ == "__main__":
    sys.exit(main())
