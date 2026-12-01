"""Report the size of the instruction files Claude Code loads each session.

Claude Code loads its instruction files into every session and warns
when they pass 150,000 characters together. The root `CLAUDE.md` grows
as sessions record lessons, so the total creeps toward the limit. This
module makes the size visible before the warning returns.

It counts three files, in this order, and skips any that is missing:

- `CLAUDE.md` in the repo root.
- `CLAUDE.local.md` in the repo root.
- `~/.claude/CLAUDE.md`, the user's global file.

The list is this tool's reading of what Claude Code counts, taken from
the warning it printed on 2026-11-30 ("2 instruction files add up to
153.2k chars, over the 150.0k-char total limit"). A nested `CLAUDE.md`
such as `tools/CLAUDE.md` loads on request, so the count leaves it out.

The full report lists each file's size, the total against the limit,
and the largest `##` sections of the root `CLAUDE.md`. With `--hook` the
module prints one line when the total passes 130k characters and
nothing below that, and it prints nothing when anything goes wrong:
the SessionStart hook that runs it must not fail a session. The exit
status is 0 in every mode.

The module uses the standard library alone and imports nothing from
`tools.*`, so the hook cannot fail on an import.

Usage:

    uv run python -m tools.instruction_size
    uv run tip instruction-size
    uv run tip instruction-size ARGS="--top 10"
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path

LIMIT = 150_000
WARN_AT = 130_000
TOP = 5
ROOT = Path(__file__).resolve().parent.parent
PREAMBLE = "(preamble)"
FENCES = ("```", "~~~")


@dataclass(frozen=True)
class Section:
    title: str
    line: int
    chars: int


def instruction_files(root: Path, home: Path) -> list[tuple[str, Path]]:
    """The instruction files that exist, as (display name, path)."""
    candidates = [
        ("CLAUDE.md", root / "CLAUDE.md"),
        ("CLAUDE.local.md", root / "CLAUDE.local.md"),
        ("~/.claude/CLAUDE.md", home / ".claude" / "CLAUDE.md"),
    ]
    return [(name, path) for name, path in candidates if path.is_file()]


def file_chars(path: Path) -> int:
    """The character count of a file read as UTF-8."""
    return len(path.read_text(encoding="utf-8"))


def sections(text: str) -> list[Section]:
    """Split Markdown at each `## ` line outside a fenced block."""
    parts = text.split("\n")
    lines = [part + "\n" for part in parts[:-1]]
    if parts[-1]:
        lines.append(parts[-1])
    found: list[Section] = []
    title, start, chars = PREAMBLE, 1, 0
    in_fence = False
    for number, line in enumerate(lines, start=1):
        stripped = line.strip()
        if stripped.startswith(FENCES):
            in_fence = not in_fence
        if not in_fence and line.startswith("## ") and not stripped.startswith(FENCES):
            if title != PREAMBLE or chars:
                found.append(Section(title, start, chars))
            title, start, chars = line[3:].strip(), number, 0
        chars += len(line)
    if title != PREAMBLE or chars:
        found.append(Section(title, start, chars))
    return found


def k(n: int) -> str:
    return f"{n / 1000:.1f}k"


def report(
    sizes: list[tuple[str, int]], top: list[Section], limit: int = LIMIT
) -> str:
    """The full report: file sizes, the total, and the largest sections."""
    total = sum(size for _, size in sizes)
    percent = round(100 * total / limit)
    if total > limit:
        margin = f"{k(total - limit)} over"
    else:
        margin = f"{k(limit - total)} of headroom"
    rows = [(k(size), name) for name, size in sizes]
    rows.append((k(total), f"total, {percent}% of the limit, {margin}"))
    sec_rows = [(k(s.chars), f"line {s.line}  {s.title}") for s in top]
    width = max(len(size) for size, _ in rows + sec_rows)
    out = [f"Instruction files against Claude Code's {k(limit)}-character limit:"]
    out += [f"  {size:>{width}}  {label}" for size, label in rows]
    if top:
        out += ["", "Largest sections of CLAUDE.md:"]
        out += [f"  {size:>{width}}  {label}" for size, label in sec_rows]
    return "\n".join(out)


def notice(
    sizes: list[tuple[str, int]],
    largest: Section | None,
    warn_at: int = WARN_AT,
    limit: int = LIMIT,
) -> str:
    """One line for the hook, empty when the total is at or below warn_at."""
    total = sum(size for _, size in sizes)
    if total <= warn_at:
        return ""
    names = ", ".join(f"{name} {k(size)}" for name, size in sizes)
    parts = [
        f"Instruction files total {k(total)} of Claude Code's "
        f"{k(limit)} characters ({names})."
    ]
    if largest is not None:
        parts.append(
            f'The largest section of CLAUDE.md is "{largest.title}" '
            f"at {k(largest.chars)}."
        )
    parts.append(
        "Move a record into a file a task reads on request, such as "
        "tools/PROSE_CHECKS.md or a skill."
    )
    parts.append('Run "uv run tip instruction-size" for the sections.')
    return " ".join(parts)


def gather(root: Path, home: Path) -> tuple[list[tuple[str, int]], list[Section]]:
    """File sizes, and the root CLAUDE.md's sections, largest first."""
    files = instruction_files(root, home)
    sizes = [(name, file_chars(path)) for name, path in files]
    ranked: list[Section] = []
    for name, path in files:
        if name == "CLAUDE.md":
            text = path.read_text(encoding="utf-8")
            ranked = sorted(sections(text), key=lambda s: s.chars, reverse=True)
    return sizes, ranked


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawTextHelpFormatter
    )
    parser.add_argument(
        "--hook", action="store_true",
        help="print one line past the warning threshold, else nothing",
    )
    parser.add_argument(
        "--top", type=int, default=TOP,
        help=f"sections to list in the full report (default {TOP})",
    )
    args = parser.parse_args(argv)
    if args.hook:
        try:
            sizes, ranked = gather(ROOT, Path.home())
            line = notice(sizes, ranked[0] if ranked else None)
            if line:
                print(line)
        except Exception:
            pass
        return 0
    sizes, ranked = gather(ROOT, Path.home())
    print(report(sizes, ranked[: max(args.top, 0)]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
