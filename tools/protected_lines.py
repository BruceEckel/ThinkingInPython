#!/usr/bin/env python
"""List the prose lines of a chapter that carry the author's own wording.

A clarity pass rewrites sentences, and some sentences are the author's.
This tool marks them so a pass leaves them as written. Three signals,
all mechanical, each one a reason printed beside the line:

- `hand`: `git blame` of HEAD gives the line to a commit with no
  `Co-Authored-By:` trailer, dated on or after a cut-off (`--since`,
  default 2026-09-01), whose subject does not start with `Merge `.
  Before the cut-off the author committed assisted work himself, so a
  missing trailer says nothing there.
- `approved`: the line's commit is listed in
  `tools/data/approved_commits.txt`, one short hash per line with `#`
  comments. These are session commits whose wording the author approved
  one card at a time, so the wording is his although the trailer says
  otherwise.
- `recorded`: the line shares a run of seven words (`--run N`) with a
  file that quotes the author's rulings: `bruce_edit_db.md`, the repo
  `CLAUDE.md`, `tools/PROSE_CHECKS.md`, `~/.claude/CLAUDE.md` when it
  exists, and every `.claude/skills/*/SKILL.md`. Words are lowercase
  runs of letters, digits, and underscores, with an optional apostrophe
  part, and each reference file is read with its line breaks joined,
  since a quoted sentence can wrap.

A line counts only when it is prose: not blank, not inside a fence, and
not a heading, block quote, HTML line, image, table row, or footnote
definition. A line with `hand` is never also `approved`, and neither is
also `recorded`; the first reason in that order wins.

Output: one line per protected line, `path:line: [hand abcd1234] text`
(or `[approved abcd1234]`, or `[recorded <source>]`), then a summary
line per file and the `hand` and `approved` commits with their counts,
dates, and subjects. `--out FILE` also writes the list lines to a file.
The exit status is 0.

`protected(paths)` is the entry point for other tools. It maps
`(path, line)` to the reason, such as `hand abcd1234`. Its git access
(`blame`, `info`), reference texts, and approved set are parameters, so a
test needs no repository history.

    uv run python -m tools.protected_lines Chapters/44_*.md
    uv run tip protected CH=44
    uv run tip protected CH=44 ARGS="--out build/protected44.txt"
"""

import argparse
import re
import subprocess
import sys
from collections import Counter
from collections.abc import (
    Callable,
    Collection,
    Sequence,
)
from dataclasses import dataclass, field
from pathlib import Path
from typing import Final, NamedTuple
from tools.config import ROOT
from tools.repo import (
    add_paths_arg,
    md_files,
    write_text_lf,
)
from tools.stranded_prepositions import display

SINCE: Final = "2026-09-01"
"""Commits before this date say nothing through a missing trailer."""
RUN: Final = 7
"""Words in a run that ties a line to a reference file."""
APPROVED_FILE: Final = ROOT / "tools" / "data" / "approved_commits.txt"
WORD: Final = re.compile(r"[a-z0-9_]+(?:['’][a-z]+)?")
TRAILER: Final = "Co-Authored-By:"
NOT_PROSE: Final = ("#", ">", "<", "![", "|", "```", "[^")


class Commit(NamedTuple):
    """What the tool needs to know of one commit."""

    date: str
    subject: str
    coauthored: bool


Blame = Callable[[str], list[tuple[str, str]]]
"""A repo-relative path in; (commit hash, line text) per line out."""
Info = Callable[[str], Commit]
"""A commit hash in; its date, subject, and trailer out."""
Reference = tuple[str, str]
"""A source name and the text that quotes the author."""


@dataclass(frozen=True)
class Entry:
    path: str
    line: int
    kind: str
    detail: str
    text: str

    @property
    def reason(self) -> str:
        return f"{self.kind} {self.detail}"

    def render(self) -> str:
        return f"{self.path}:{self.line}: [{self.reason}] {self.text}"


@dataclass
class FileStats:
    path: str
    prose: int = 0
    hand: int = 0
    approved: int = 0
    recorded: int = 0
    commits: Counter[str] = field(default_factory=Counter)


@dataclass
class Scan:
    entries: list[Entry] = field(default_factory=list)
    files: list[FileStats] = field(default_factory=list)
    commits: dict[str, Commit] = field(default_factory=dict)


def git(*args: str) -> str:
    done = subprocess.run(
        ["git", *args], cwd=ROOT, capture_output=True, text=True,
        encoding="utf-8", check=True)
    return done.stdout


def git_blame(path: str) -> list[tuple[str, str]]:
    """(commit, text) per line of `path` at HEAD; empty when untracked."""
    try:
        out = git("blame", "--line-porcelain", "HEAD", "--", path)
    except subprocess.CalledProcessError as exc:
        tail = exc.stderr.strip().splitlines()[-1:] if exc.stderr else []
        print(f"protected_lines: no blame for {path} "
              f"({tail[0] if tail else 'git failed'})", file=sys.stderr)
        return []
    lines: list[tuple[str, str]] = []
    commit = ""
    for line in out.splitlines():
        if re.match(r"^[0-9a-f]{40} \d+ \d+", line):
            commit = line[:40]
        elif line.startswith("\t"):
            lines.append((commit, line[1:]))
    return lines


def git_commit(commit: str) -> Commit:
    out = git("log", "-1", "--format=%ad%x00%s%x00%B", "--date=short", commit)
    date, _, rest = out.partition("\0")
    subject, _, body = rest.partition("\0")
    return Commit(date.strip(), subject.strip(), TRAILER in body)


def words(text: str) -> list[str]:
    return WORD.findall(text.lower())


def runs(text: str, size: int) -> list[str]:
    """Every run of `size` words in `text`, in order."""
    w = words(text)
    return [" ".join(w[i:i + size]) for i in range(len(w) - size + 1)]


def reference_files() -> list[Reference]:
    """The files that quote the author's rulings, with their texts."""
    paths = [
        ROOT / "bruce_edit_db.md",
        ROOT / "CLAUDE.md",
        ROOT / "tools" / "PROSE_CHECKS.md",
        Path.home() / ".claude" / "CLAUDE.md",
        *sorted((ROOT / ".claude" / "skills").glob("*/SKILL.md")),
    ]
    found: list[Reference] = []
    for path in paths:
        if not path.exists():
            continue
        name = (f"{path.parent.name} skill" if path.name == "SKILL.md"
                else path.name)
        found.append((name, path.read_text(encoding="utf-8")))
    return found


def reference_runs(references: Sequence[Reference], size: int) -> dict[str, str]:
    """Each run of words, mapped to the first source that holds it."""
    found: dict[str, str] = {}
    for name, text in references:
        # A quoted sentence can wrap, so join the whole file.
        for run in runs(text.replace("\n", " "), size):
            found.setdefault(run, name)
    return found


def load_approved(path: Path = APPROVED_FILE) -> set[str]:
    """Short hashes from the data file; `#` starts a comment."""
    try:
        text = path.read_text(encoding="utf-8")
    except OSError:
        return set()
    found: set[str] = set()
    for line in text.splitlines():
        token = line.partition("#")[0].split()
        if token:
            found.add(token[0])
    return found


def is_prose(line: str, in_fence: bool) -> bool:
    s = line.strip()
    if in_fence or not s:
        return False
    return not s.startswith(NOT_PROSE)


def is_hand(commit: Commit, since: str) -> bool:
    return (not commit.coauthored and commit.date >= since
            and not commit.subject.startswith("Merge "))


def scan(
    paths: Sequence[str], *, since: str = SINCE, run: int = RUN,
    blame: Blame = git_blame, info: Info = git_commit,
    references: Sequence[Reference] | None = None,
    approved: Collection[str] | None = None,
) -> Scan:
    """Classify the prose lines of each repo-relative path."""
    refs = reference_runs(
        reference_files() if references is None else references, run)
    ok = load_approved() if approved is None else approved
    result = Scan()
    hand_cache: dict[str, bool] = {}
    for path in paths:
        stats = FileStats(path)
        result.files.append(stats)
        in_fence = False
        for n, (commit, text) in enumerate(blame(path), 1):
            if text.strip().startswith("```"):
                in_fence = not in_fence
                continue
            if not is_prose(text, in_fence):
                continue
            stats.prose += 1
            if commit not in hand_cache:
                result.commits[commit] = info(commit)
                hand_cache[commit] = is_hand(result.commits[commit], since)
            short = commit[:8]
            shown = text.strip()
            if hand_cache[commit]:
                stats.hand += 1
                stats.commits[commit] += 1
                result.entries.append(Entry(path, n, "hand", short, shown))
            elif any(commit.startswith(a) for a in ok):
                stats.approved += 1
                stats.commits[commit] += 1
                result.entries.append(
                    Entry(path, n, "approved", short, shown))
            elif source := next(
                    (refs[r] for r in runs(text, run) if r in refs), None):
                stats.recorded += 1
                result.entries.append(
                    Entry(path, n, "recorded", source, shown))
    return result


def protected(
    paths: Sequence[str], *, since: str = SINCE, run: int = RUN,
    blame: Blame = git_blame, info: Info = git_commit,
    references: Sequence[Reference] | None = None,
    approved: Collection[str] | None = None,
) -> dict[tuple[str, int], str]:
    """(repo-relative path, 1-based line) to its reason, `hand abcd1234`."""
    found = scan(paths, since=since, run=run, blame=blame, info=info,
                 references=references, approved=approved)
    return {(e.path, e.line): e.reason for e in found.entries}


def summary(found: Scan) -> list[str]:
    out: list[str] = []
    for stats in found.files:
        out.append(f"{stats.path}: {stats.prose} prose lines, "
                   f"{stats.hand} hand, {stats.approved} approved, "
                   f"{stats.recorded} recorded")
        for commit, count in stats.commits.most_common():
            c = found.commits[commit]
            out.append(f"    {count:4d}  {commit[:8]} {c.date} {c.subject}")
    return out


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter)
    add_paths_arg(ap)
    ap.add_argument("--since", default=SINCE, metavar="DATE",
                    help=f"first date a missing trailer counts (default {SINCE})")
    ap.add_argument("--run", type=int, default=RUN, metavar="N",
                    help=f"words in a recorded run (default {RUN})")
    ap.add_argument("--out", type=Path, default=None, metavar="FILE",
                    help="also write the list lines to FILE")
    return ap


def main(
    argv: list[str] | None = None, *, blame: Blame = git_blame,
    info: Info = git_commit, references: Sequence[Reference] | None = None,
    approved: Collection[str] | None = None,
) -> int:
    args = build_parser().parse_args(argv)
    named: list[str | Path] = list(args.paths)
    paths = [display(p) for p in md_files(named)] if named else []
    found = scan(paths, since=args.since, run=args.run, blame=blame,
                 info=info, references=references, approved=approved)
    lines = [e.render() for e in found.entries]
    for line in lines:
        print(line)
    for line in summary(found):
        print(line)
    if args.out is not None:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        write_text_lf(args.out, "".join(f"{line}\n" for line in lines))
        print(f"wrote {display(args.out)} ({len(lines)} lines)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
