#!/usr/bin/env python
"""Run a reading-level clarity pass: prepare it, check it, repair it, commit it.

A clarity pass sends one `prose-clarity-opus` agent to each chapter. The
agent reads `tools/data/reading_level_brief.md`, edits the chapter and its
Solutions file, and writes a record of every passage it changed,
`changesNN.json`. This tool serves that brief. It writes the files the
brief names into a scratch folder, DIR, then checks each record against
the files, applies the session's own repairs, and writes one commit
message per chapter. DIR is `--dir`, default `build/reading-pass`, taken
relative to the repo root (`build/` is gitignored).

Subcommands:

- `prep NN [NN ...]`: for each chapter (`02`, `2`, or a range `02-10`),
  writes `DIR/worklistNN.txt` (`tools.reading_level --worklist` over the
  chapter and its Solutions file), `DIR/protectedNN.txt`
  (`tools.protected_lines --out`), `DIR/proseNN.before.log` (`tip prose
  CH=NN`), `DIR/termsNN.txt` (the chapter's italic spans in order of first
  use), the agent's scratch folder `DIR/NN/`, and the agent's prompt
  `DIR/promptNN.md`. It then rewrites `DIR/summary.json` and
  `DIR/launch.txt` over every chapter prepared in DIR so far, merging a
  rerun's rows into the summary, and prints one row per chapter. The
  prompt's notes come from `tools/data/reading_pass_notes.toml`: the
  notes of the chapter's part (`build_site.PARTS`; chapter 01 is
  `intro`), then the chapter's own. `--direct` words the prompt for a
  pass whose fixes go in with no review page; without it the prompt says
  the author reads every change on a review page. A chapter with an open
  editing pass (a tag `edit-start-NN`) is the author's, so `prep` skips
  it and exits 1, unless `--include-open` is given. `--jobs N` (default
  4) prepares that many chapters at once.
- `check [NN ...]`: for each chapter (default: every chapter in
  `DIR/summary.json`), reads `DIR/changesNN.json` and checks each of the
  chapter's files four ways. Every `before` occurs in the base text and
  every `after` in the working file, with whitespace collapsed, since a
  reflow moves line breaks. The base text with every replacement applied
  equals the working file, so the record holds the whole diff. No changed
  base line is on `DIR/protectedNN.txt`. No heading, listing, tool-owned
  line, block quote, or figure line differs. It prints one block per
  problem, writes every change to `DIR/reviewNN.txt` for the session's
  read, and exits 1 when a chapter has a problem. A missing record is a
  problem. `--base REV` (default `HEAD`) gives the base text, so a pass
  that is committed can be checked against the commit before it.
  `--cards` writes `DIR/cards.json` for a review page when every check
  passes. `--stats` ends with the totals of the records: edits by
  chapter and by tree, the unchanged chapters, the count by `repair`,
  and the entries the session reworded.
- `fix`: reads `DIR/fixes.json`, a list of `{"ch", "path", "old", "new",
  "note", "before"?}`, and applies each repair to its file. `old` is
  found with any whitespace between its words and replaced by `new` on
  one line (`tip verify-ch` reflows it), and the `after` of the record
  entry that holds `old` is updated to match; an entry that returns to
  its `before` is dropped. A repair on text no agent changed gives
  `before`, the base wording, and becomes an entry of its own. A repair
  whose `new` is in the file is skipped, so a rerun applies each repair
  once. It exits 1 when an `old` is absent or occurs more than once.
- `commit [NN ...] --model NAME`: writes `DIR/commitNN.txt` for each
  chapter with recorded changes: a title with the count in words, a lead
  paragraph (`--lead FILE`, rewrapped, or a sentence on how the pass ran),
  one bullet per change from the record's `why`, and the trailer
  `Co-Authored-By: NAME <noreply@anthropic.com>`. `--commit` stages the
  chapter's two files by name and commits them with that message.

Every function that reads git or runs a subprocess takes that access as
a parameter, with the repo root as its first argument, and `main()` passes
the defaults. The tests in `tools/tests/test_reading_pass.py` inject fakes
and need no repository.

    uv run tip reading-pass-prep CH="02 03" ARGS=--direct
    uv run tip reading-pass-check ARGS="--base bafe6a3f --stats"
    uv run tip reading-pass-fix
    uv run tip reading-pass-commit MODEL="Claude Opus 5.5" ARGS=--commit
"""

import argparse
import json
import re
import subprocess
import sys
import textwrap
import tomllib
from collections import Counter
from collections.abc import Callable, Iterable, Mapping, Sequence
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Final

from tools.build_site import PARTS
from tools.config import ROOT
from tools.repo import solutions_file, write_text_lf

DEFAULT_DIR: Final = "build/reading-pass"
NOTES_FILE: Final = ROOT / "tools" / "data" / "reading_pass_notes.toml"
REPAIRS: Final = frozenset(
    {"split", "chain", "subject", "word", "positive", "pointer", "other"})
KINDS: Final = ("hand", "approved", "recorded")
NUMBER: Final = {
    1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six",
    7: "seven", 8: "eight", 9: "nine", 10: "ten", 11: "eleven",
    12: "twelve", 13: "thirteen", 14: "fourteen", 15: "fifteen",
    16: "sixteen", 17: "seventeen", 18: "eighteen", 19: "nineteen",
    20: "twenty"}
DEFAULT_LEAD: Final = (
    "A prose-clarity-opus agent read the chapter's worklist (each section "
    "above grade 8 and each sentence of 30 words or more), and the session "
    "read every change in its context.")

type Row = dict[str, Any]
"""One chapter's entry in summary.json."""
type Change = dict[str, Any]
"""One entry of a changesNN.json record."""

Runner = Callable[[Path, Sequence[str]], tuple[int, str]]
"""Root and the words after `python -m`; exit status and output out."""
Show = Callable[[Path, str, str], str]
"""Root, a revision, and a path; the file's text at that revision out.
Raises LookupError when the revision lacks the file."""
Tags = Callable[[Path], list[str]]
"""Root in; the names of the `edit-start-*` tags out."""
Changed = Callable[[Path, str], bool]
"""Root and a path; whether git status shows the path as changed."""
GitWrite = Callable[[Path, Sequence[str]], None]
"""Root and the words after `git`, for a command that writes."""


# ---------------------------------------------------------------- git, runs

def run_module(root: Path, args: Sequence[str]) -> tuple[int, str]:
    """`python -m args` from `root`; the exit status and all output."""
    done = subprocess.run(
        [sys.executable, "-m", *args], cwd=root, capture_output=True,
        text=True, encoding="utf-8", errors="replace")
    return done.returncode, done.stdout + done.stderr


def git_show(root: Path, rev: str, path: str) -> str:
    """The text of `path` at `rev`."""
    done = subprocess.run(
        ["git", "show", f"{rev}:{path}"], cwd=root, capture_output=True,
        text=True, encoding="utf-8")
    if done.returncode:
        raise LookupError(done.stderr.strip() or f"git show {rev}:{path}")
    return done.stdout


def git_tags(root: Path) -> list[str]:
    """The names of the `edit-start-*` tags."""
    done = subprocess.run(
        ["git", "tag", "-l", "edit-start-*"], cwd=root, capture_output=True,
        text=True, encoding="utf-8")
    return done.stdout.split()


def git_changed(root: Path, path: str) -> bool:
    """Whether `git status` lists `path` as changed."""
    done = subprocess.run(
        ["git", "status", "--porcelain", "--", path], cwd=root,
        capture_output=True, text=True, encoding="utf-8")
    return bool(done.stdout.strip())


def git_write(root: Path, args: Sequence[str]) -> None:
    subprocess.run(["git", *args], cwd=root, check=True)


def open_passes(root: Path, tags: Tags = git_tags) -> list[str]:
    """The chapters with an open editing pass, as two-digit numbers."""
    found = {f"{int(m[1]):02d}" for name in tags(root)
             if (m := re.fullmatch(r"edit-start-(\d+)", name))}
    return sorted(found)


# ---------------------------------------------------------------- chapters

def parse_chapters(words: Iterable[str]) -> list[str]:
    """Chapter numbers as two digits, from `2`, `02`, or a range `02-10`.

    A word can hold several numbers separated by commas or spaces. The
    result keeps the order given and drops repeats. Raises ValueError on
    a word that is no number or range.
    """
    found: list[str] = []
    for word in words:
        for part in word.replace(",", " ").split():
            m = re.fullmatch(r"(\d{1,2})(?:-(\d{1,2}))?", part)
            if not m:
                raise ValueError(f"not a chapter number or range: {part!r}")
            low, high = int(m[1]), int(m[2] or m[1])
            if high < low:
                raise ValueError(f"a range runs upward: {part!r}")
            for n in range(low, high + 1):
                if (ch := f"{n:02d}") not in found:
                    found.append(ch)
    return found


def chapter_paths(root: Path, ch: str) -> list[str]:
    """The chapter's file and, when it exists, its Solutions file, as
    repo-relative paths; empty when no chapter has the number."""
    found = sorted((root / "Chapters").glob(f"{ch}_*.md"))
    if not found:
        return []
    paths = [found[0].relative_to(root).as_posix()]
    solutions = solutions_file(found[0], root / "Solutions")
    if solutions.exists():
        paths.append(solutions.relative_to(root).as_posix())
    return paths


def part_of(ch: str, parts: Mapping[str, tuple[str, str]] = PARTS) -> str:
    """The name of the part a chapter belongs to, or `intro` before the
    first part. A part starts at the chapter its PARTS key names."""
    n = int(ch)
    name, start = "intro", -1
    for key, (_, title) in parts.items():
        if key.isdigit() and start < int(key) <= n:
            name, start = title, int(key)
    return name


def load_notes(path: Path = NOTES_FILE) -> dict[str, list[str]]:
    """Each table's `notes` list, keyed by the table's name."""
    data = tomllib.loads(path.read_text(encoding="utf-8"))
    return {key: [str(n) for n in table.get("notes", [])]
            for key, table in data.items()}


def chapter_notes(
    ch: str, notes: Mapping[str, Sequence[str]],
    parts: Mapping[str, tuple[str, str]] = PARTS,
) -> list[str]:
    """The part's notes, then the chapter's own."""
    return [*notes.get(part_of(ch, parts), []), *notes.get(ch, [])]


# ---------------------------------------------------------------- prep

ITALIC: Final = re.compile(r"(?<![*\w])\*([^*\s][^*]*?)\*(?![*\w])")


def italic_terms(text: str) -> list[str]:
    """The italic spans of the prose, in order of first use.

    Fenced listings, headings, block quotes, and figure lines are
    skipped, a code span is hidden, and `**bold**` never matches.
    """
    found: list[str] = []
    fence = False
    for line in text.splitlines():
        if line.lstrip().startswith("```"):
            fence = not fence
            continue
        if fence or line.startswith((">", "#", "![")):
            continue
        bare = re.sub(r"`[^`]*`", "", line)
        for m in ITALIC.finditer(bare):
            term = m[1].strip()
            if term and term not in found:
                found.append(term)
    return found


@dataclass(frozen=True)
class Worklist:
    sections: list[tuple[str, str, float]]
    """(file, section name, grade) for each section above the target."""
    outside: int
    """Long sentences outside those sections; -1 when the line is absent."""
    inside: int
    """Long sentences inside them; -1 when the line is absent."""


def parse_worklist(text: str) -> Worklist:
    """Read the output of `tools.reading_level --worklist`."""
    sections = [(f, n, float(g)) for f, n, g in re.findall(
        r"^(\S+): (.*?)\s+\(grade ([\d.]+)\)$", text, re.M)]
    outside = re.search(r"^== Long sentences outside .*: (\d+)$", text, re.M)
    inside = re.search(r"^\((\d+) more long sentences? sit", text, re.M)
    return Worklist(sections, int(outside[1]) if outside else -1,
                    int(inside[1]) if inside else -1)


def summary_row(
    ch: str, paths: Sequence[str], worklist: str, guard: Sequence[str],
    prose: str, terms: Sequence[str], codes: Sequence[int],
) -> Row:
    """One chapter's entry in summary.json, from the files `prep` wrote."""
    w = parse_worklist(worklist)
    return {
        "ch": ch,
        "chapter": paths[0],
        "solutions": paths[1] if len(paths) > 1 else None,
        "sections": [{"file": f, "name": n, "grade": g}
                     for f, n, g in w.sections],
        "outside": w.outside,
        "inside": w.inside,
        "protected": len(guard),
        "protected_kinds": {k: sum(1 for g in guard if f"[{k}" in g)
                            for k in KINDS},
        "prose_new": sum(1 for line in prose.splitlines()
                         if re.search(r"\bNEW\b", line)),
        "terms": list(terms),
        "codes": list(codes),
    }


def prepare(ch: str, paths: Sequence[str], *, root: Path, out: Path,
            runner: Runner = run_module) -> Row:
    """Write one chapter's inputs into `out` and return its summary row."""
    (out / ch).mkdir(parents=True, exist_ok=True)
    code_w, worklist = runner(root, ["tools.reading_level", *paths,
                                     "--worklist"])
    write_text_lf(out / f"worklist{ch}.txt", worklist)
    guard_file = out / f"protected{ch}.txt"
    code_p, _ = runner(root, ["tools.protected_lines", *paths,
                              "--out", str(guard_file)])
    code_s, prose = runner(root, ["tools.tip", "prose", f"CH={ch}"])
    write_text_lf(out / f"prose{ch}.before.log", prose)
    terms = italic_terms((root / paths[0]).read_text(encoding="utf-8"))
    write_text_lf(out / f"terms{ch}.txt", "\n".join(terms) + "\n")
    guard = (guard_file.read_text(encoding="utf-8").splitlines()
             if guard_file.exists() else [])
    return summary_row(ch, paths, worklist, guard, prose, terms,
                       [code_w, code_p, code_s])


def count(n: int, one: str, many: str | None = None) -> str:
    return f"{n} {one if n == 1 else (many or one + 's')}"


def and_list(items: Sequence[str]) -> str:
    if len(items) <= 2:
        return " and ".join(items)
    return f"{', '.join(items[:-1])}, and {items[-1]}"


def others_note(passes: Sequence[str]) -> str:
    """The note on files that other people are changing."""
    lead = ("Other agents are editing other chapters right now, "
            "each in its own two files.")
    tail = ("A changed file that is not yours belongs to someone else, "
            "so leave it alone.")
    if not passes:
        return f"{lead} {tail}"
    if len(passes) == 1:
        middle = (f"Chapter {passes[0]} has an open editing pass by the "
                  "author, so its files may show as modified.")
    else:
        middle = (f"Chapters {and_list(passes)} have open editing passes "
                  "by the author, so their files may show as modified.")
    return f"{lead} {middle} {tail}"


def review_bullet(direct: bool) -> str:
    """The prompt's first point: how the session reads the changes."""
    bar = ("make no change whose reason you cannot state in one sentence,\n"
           "  and expect to change a minority of the worklist's sentences.")
    if direct:
        return (
            "- The brief says the author sees every change on a review page "
            "before a commit.\n"
            "  For this run he asked for the fixes to be made directly, "
            "with no page.\n"
            "  The session reads every entry of your record file against "
            "the chapter and commits what stands.\n"
            f"  The bar stays where it was: {bar}")
    return (
        "- The author reads every change on a review page before a commit.\n"
        "  The session builds that page from your record file,\n"
        "  so each entry's `why` is the first sentence he reads about it.\n"
        f"  The bar is the brief's: {bar}")


def prompt_text(
    row: Row, *, dir_text: str, notes: Sequence[str], direct: bool,
    passes: Sequence[str], repo: str,
) -> str:
    """The prompt for one chapter's agent, `promptNN.md`."""
    ch: str = row["ch"]
    files = [row["chapter"], *([row["solutions"]] if row["solutions"] else [])]
    sections: list[Row] = row["sections"]
    in_ch = [s for s in sections if s["file"].startswith("Chapters/")]
    in_sol = [s for s in sections if s["file"].startswith("Solutions/")]
    top = max(sections, key=lambda s: s["grade"], default=None)
    every = list(notes)
    terms: list[str] = row["terms"]
    if terms:
        every.append(
            f"Terms to keep: every term the chapter sets in italics, listed "
            f"in `{dir_text}/terms{ch}.txt` ({len(terms)} of them), and "
            "every identifier in a code span. Never swap one for a synonym, "
            "and never give a second name to a thing the chapter names.")
    else:
        every.append(
            "Terms to keep: every identifier in a code span, and every noun "
            "a heading uses for its subject.")
    if top:
        where = ("the Solutions file" if top["file"].startswith("Solutions/")
                 else "the chapter")
        every.append(
            f'"{top["name"]}" in {where} grades {top["grade"]}, the highest '
            "on your worklist. Read it with the most care, and remember that "
            "a section may stay above 8 when its difficulty is its terms.")
    every.append(others_note(passes))
    two = ("two files" if len(files) == 2
           else "one file (this chapter has no Solutions file)")
    kinds: dict[str, int] = row["protected_kinds"]
    solutions = " and its Solutions file" if len(files) == 2 else ""
    editable = " and ".join(f"`{f}`" for f in files)
    bullets = "\n".join(f"- {n}" for n in every)
    return f"""# Reading-level clarity pass: chapter {ch}

A scoped clarity pass over chapter {ch} of the "Thinking in Python" book
(repo `{repo}`){solutions}.

Read `tools/data/reading_level_brief.md` first and follow it.
It holds the scope, what stays as written, the repairs, the style rules, the checks,
the record file you must write, and the report shape.
Where it differs from your standing instructions, the brief wins:
you edit {two} here, `uv run tip verify-ch CH={ch} ISOLATED=1` replaces the single checks,
and the report shape is the brief's.

Three points where this run differs from the brief or sharpens it:

{review_bullet(direct)}
- When a check flags a watch word that sits in the author's part of a sentence you split,
  KEEP your edit and report the pair under "re-keyed". Never revert a good split to make that check pass.
- Write `{dir_text}/changes{ch}.json` even when you change nothing; an unchanged chapter's record is `[]`.

## Your values

- DIR = `{dir_text}`
- NN = {ch}
- Files you may edit: {editable}. Nothing else.
- Worklist: `{dir_text}/worklist{ch}.txt`
  ({count(len(in_ch), "chapter section")} and {count(len(in_sol), "Solutions section")} above grade 8;
  {count(row["outside"], "long sentence")} outside them).
- Protected lines: `{dir_text}/protected{ch}.txt`
  ({count(row["protected"], "line")}: {kinds["hand"]} hand, {kinds["approved"]} approved, {kinds["recorded"]} recorded).
- Scratch folder: `{dir_text}/{ch}/` (it exists).
- Record to write: `{dir_text}/changes{ch}.json`.
- The prose-check run before any edit: `{dir_text}/prose{ch}.before.log`.

## Chapter notes

{bullets}

Run no git command that writes, call no Artifact or publishing tool,
and edit no file but yours (plus your scratch folder and the record file).
"""


def launch_text(row: Row, *, dir_text: str, repo: str) -> str:
    """The short prompt the session passes to one chapter's agent."""
    ch = row["ch"]
    files = [row["chapter"], *([row["solutions"]] if row["solutions"] else [])]
    return (
        f"[{ch}] Reading-level clarity pass over chapter {ch} of the "
        f"\"Thinking in Python\" book (repo {repo}). Your full instructions "
        f"are in `{dir_text}/prompt{ch}.md`: read that file first, then the "
        "brief it names, `tools/data/reading_level_brief.md`, and follow "
        f"both. You edit only {' and '.join(f'`{f}`' for f in files)}. "
        "Run no git command that writes, call no Artifact or publishing "
        f"tool, and write your record to `{dir_text}/changes{ch}.json` (the "
        "array `[]` if you change nothing). Your final message is the "
        "report the brief describes, starting with its SUMMARY line.")


def row_line(r: Row) -> str:
    top = max(r["sections"], key=lambda s: s["grade"], default=None)
    return (
        f"{r['ch']}  sections>8={len(r['sections']):2d}  "
        f"outside={r['outside']:2d}  inside={r['inside']:2d}  "
        f"protected={r['protected']:3d} {r['protected_kinds']}  "
        f"proseNEW={r['prose_new']}  codes={r['codes']}"
        + (f"  top={top['grade']} {top['name'][:40]}" if top else ""))


def read_summary(out: Path) -> list[Row]:
    path = out / "summary.json"
    if not path.exists():
        return []
    return list(json.loads(path.read_text(encoding="utf-8")))


def write_json(path: Path, data: object, indent: int = 2) -> None:
    write_text_lf(path, json.dumps(data, indent=indent, ensure_ascii=False)
                  + "\n")


def prep(
    chapters: Sequence[str], *, root: Path, out: Path, dir_text: str,
    direct: bool = False, include_open: bool = False, jobs: int = 4,
    runner: Runner = run_module, tags: Tags = git_tags,
    notes: Mapping[str, Sequence[str]] | None = None,
    parts: Mapping[str, tuple[str, str]] = PARTS,
) -> int:
    """The `prep` subcommand; the exit status."""
    status = 0
    passes = open_passes(root, tags)
    todo: list[tuple[str, list[str]]] = []
    for ch in chapters:
        paths = chapter_paths(root, ch)
        if not paths:
            print(f"chapter {ch}: no Chapters/{ch}_*.md, skipped")
            status = 1
        elif ch in passes and not include_open:
            print(f"chapter {ch}: the author has an open editing pass "
                  f"(edit-start-{ch}), skipped; --include-open prepares it")
            status = 1
        else:
            todo.append((ch, paths))
    out.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(max_workers=max(1, jobs)) as pool:
        rows = list(pool.map(
            lambda job: prepare(job[0], job[1], root=root, out=out,
                                runner=runner), todo))
    known = load_notes() if notes is None else notes
    repo = str(root)
    for row in rows:
        write_text_lf(out / f"prompt{row['ch']}.md", prompt_text(
            row, dir_text=dir_text, notes=chapter_notes(row["ch"], known, parts),
            direct=direct, passes=passes, repo=repo))
    new = {r["ch"] for r in rows}
    merged = sorted([r for r in read_summary(out) if r["ch"] not in new]
                    + rows, key=lambda r: r["ch"])
    if merged:
        write_json(out / "summary.json", merged, indent=1)
        write_text_lf(out / "launch.txt", "\n\n".join(
            launch_text(r, dir_text=dir_text, repo=repo) for r in merged)
            + "\n")
    for r in merged:
        print(row_line(r))
    print(f"{count(len(rows), 'prompt')} written to {dir_text}")
    return status


# ---------------------------------------------------------------- check

def norm(text: str) -> str:
    return " ".join(text.split())


class Text:
    """A file as one whitespace-collapsed string, with a map back to lines."""

    def __init__(self, raw: str) -> None:
        self.lines = raw.splitlines()
        parts: list[str] = []
        self.spans: list[tuple[int, int, int]] = []  # start, end, line
        at = 0
        for n, line in enumerate(self.lines, 1):
            flat = norm(line)
            if not flat:
                continue
            if parts:
                at += 1
            self.spans.append((at, at + len(flat), n))
            parts.append(flat)
            at += len(flat)
        self.flat = " ".join(parts)

    def lines_of(self, start: int, end: int) -> list[int]:
        return [n for s, e, n in self.spans if s < end and e > start]

    def section(self, line: int) -> str:
        name = "(opening)"
        fence = False
        for text in self.lines[:line]:
            if text.lstrip().startswith("```"):
                fence = not fence
            elif not fence and text.startswith("## "):
                name = re.sub(r"\s*\{#[^}]*\}\s*$", "", text[3:]).strip()
        return name

    def structure(self) -> list[str]:
        kept: list[str] = []
        fence = False
        for text in self.lines:
            s = text.strip()
            if s.startswith("```"):
                fence = not fence
                kept.append(s)
            elif fence or s.startswith(("#", ">", "<", "![", "|", "[^")):
                kept.append(s)
        return kept


def load_protected(text: str) -> dict[tuple[str, int], str]:
    """(path, line) to its reason, from a `protectedNN.txt` list."""
    found: dict[tuple[str, int], str] = {}
    for row in text.splitlines():
        m = re.match(r"^(\S+):(\d+): \[([^\]]+)\]", row)
        if m:
            found[(m[1], int(m[2]))] = m[3]
    return found


def lint(text: str) -> list[str]:
    """Style faults a record's sentence must not carry."""
    flags: list[str] = []
    bare = re.sub(r"`[^`]*`", "`x`", text)
    # A link target can hold a chapter filename, `14_Techniques--X.md`.
    bare = re.sub(r"\]\([^)]*\)", "]", bare)
    if "—" in bare or re.search(r"(?<!-)--(?!-)|---", bare):
        flags.append("em-dash")
    if re.search(r"\brais(?:e|es|ed|ing) the `", text):
        flags.append("raises the <class>")
    return flags


def first_difference(a: Sequence[object], b: Sequence[object]) -> int:
    return next((k for k, (x, y) in enumerate(zip(a, b)) if x != y),
                min(len(a), len(b)))


@dataclass
class ChapterCheck:
    ch: str
    ok: bool = True
    cards: list[Row] = field(default_factory=list)
    report: list[str] = field(default_factory=list)

    def problem(self, line: str) -> None:
        self.ok = False
        self.report.append(line)


def load_record(path: Path) -> list[Change]:
    """A changesNN.json record; ValueError when it is no list of objects."""
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, list) or not all(isinstance(c, dict)
                                             for c in data):
        raise ValueError("the record is no JSON list of objects")
    return data


def check_file(result: ChapterCheck, path: str, changes: Sequence[Change],
               guard: Mapping[tuple[str, int], str], *, root: Path,
               base: str, show: Show) -> None:
    """The four checks on one file of the chapter."""
    ch = result.ch
    try:
        head = Text(show(root, base, path))
    except LookupError as exc:
        result.problem(f"!! {path}: no text at {base} ({exc})")
        return
    work = Text((root / path).read_text(encoding="utf-8"))
    placed: list[tuple[int, int, str, Change]] = []
    cursor = 0
    for c in changes:
        if not isinstance(c.get("before"), str) or not isinstance(
                c.get("after"), str):
            result.problem(f"!! {path}: an entry lacks a before or an after")
            continue
        b, a = norm(c["before"]), norm(c["after"])
        if not b:
            result.problem(f"!! {path}: an entry has an empty before")
            continue
        times = head.flat.count(b)
        if times == 0:
            result.problem(f"!! before not in {base}: {path}: {b[:90]}")
            continue
        pos = head.flat.find(b, cursor)
        if pos < 0:
            pos = head.flat.find(b)
        if times > 1:
            result.report.append(
                f"?? before occurs {times} times, took offset {pos}: {b[:70]}")
        if work.flat.count(a) == 0:
            result.problem(
                f"!! after not in the working file: {path}: {a[:90]}")
            continue
        placed.append((pos, pos + len(b), a, c))
        cursor = pos + len(b)
    placed.sort(key=lambda p: p[0])
    rebuilt: list[str] = []
    at = 0
    for start, end, a, _ in placed:
        if start < at:
            result.problem(f"!! overlapping changes near offset {start} "
                           f"in {path}")
            continue
        rebuilt.append(head.flat[at:start])
        rebuilt.append(a)
        at = end
    rebuilt.append(head.flat[at:])
    again = "".join(rebuilt)
    if again != work.flat:
        i = first_difference(again, work.flat)
        result.problem(f"!! {path}: the record does not rebuild the working "
                       "file")
        result.report.append(
            f"   record gives: ...{again[max(0, i - 120): i + 160]}")
        result.report.append(
            f"   file holds:   ...{work.flat[max(0, i - 120): i + 160]}")
    before, after = head.structure(), work.structure()
    if before != after:
        i = first_difference(before, after)
        result.problem(f"!! {path}: a structural line changed")
        result.report.append(
            f"   {base}: {before[i] if i < len(before) else '(end)'}")
        result.report.append(
            f"   now:  {after[i] if i < len(after) else '(end)'}")
    tree = path.split("/")[0]
    for k, (start, end, a, c) in enumerate(placed, 1):
        head_lines = head.lines_of(start, end) or [0]
        where = work.flat.find(a)
        work_lines = work.lines_of(where, where + len(a)) or [0]
        hits = sorted({guard[(path, n)] for n in head_lines
                       if (path, n) in guard})
        flags = lint(c["after"]) + [f"why: {f}"
                                    for f in lint(str(c.get("why", "")))]
        if c.get("repair") not in REPAIRS:
            flags.append(f"repair={c.get('repair')!r}")
        if hits:
            result.ok = False
        section = work.section(work_lines[0])
        result.report.append("")
        result.report.append(
            f"[{ch} {tree[:3]} {k:02d}] {path}:{head_lines[0]} -> "
            f":{work_lines[0]}  [{section}]  {c.get('repair')}"
            + (f"  !! PROTECTED {hits}" if hits else "")
            + (f"  !! {flags}" if flags else ""))
        result.report.append(f"  BEFORE:  {norm(c['before'])}")
        result.report.append(f"  AFTER:   {norm(c['after'])}")
        result.report.append(f"  WHY:     {c.get('why', '')}")
        result.report.append(f"  CHECKED: {c.get('checked', '')}")
        result.cards.append({
            "chapter": ch, "tree": tree, "file": path,
            "line": work_lines[0], "section": section,
            "before": norm(c["before"]), "after": norm(c["after"]),
            "why": c.get("why", ""), "repair": c.get("repair", "other"),
            "checked": c.get("checked", ""),
        })


def check_chapter(ch: str, *, root: Path, out: Path, base: str = "HEAD",
                  show: Show = git_show) -> ChapterCheck:
    """Check one chapter's record against its files."""
    result = ChapterCheck(ch)
    record = out / f"changes{ch}.json"
    if not record.exists():
        result.problem(f"!! no {record.name} in {out.as_posix()}")
        return result
    try:
        changes = load_record(record)
    except ValueError as exc:
        result.problem(f"!! {record.name}: {exc}")
        return result
    guard_file = out / f"protected{ch}.txt"
    if guard_file.exists():
        guard = load_protected(guard_file.read_text(encoding="utf-8"))
    else:
        result.problem(f"!! no {guard_file.name}, so the protected-line "
                       "check cannot run")
        guard = {}
    paths = chapter_paths(root, ch)
    if not paths:
        result.problem(f"!! no Chapters/{ch}_*.md")
    for path in paths:
        check_file(result, path, [c for c in changes if c.get("file") == path],
                   guard, root=root, base=base, show=show)
    for c in changes:
        if c.get("file") not in paths:
            result.problem(
                f"!! entry names a file outside the chapter: {c.get('file')}")
    return result


def stats_lines(records: Mapping[str, Sequence[Change]]) -> list[str]:
    """The totals of the records, keyed by chapter."""
    kinds: Counter[str] = Counter()
    trees: Counter[str] = Counter()
    session = 0
    for changes in records.values():
        for c in changes:
            kinds[str(c.get("repair", "other"))] += 1
            trees[str(c.get("file", "")).split("/")[0]] += 1
            session += 1 if c.get("session") else 0
    per = {ch: len(changes) for ch, changes in records.items()}
    total = sum(per.values())
    busiest = sorted(per.items(), key=lambda p: -p[1])[:6]
    return [
        f"edits: {total} in {sum(1 for n in per.values() if n)} chapters "
        f"({trees['Chapters']} in chapters, {trees['Solutions']} in "
        "Solutions files)",
        "unchanged: " + ", ".join(ch for ch, n in per.items() if n == 0),
        "by repair: " + ", ".join(f"{k} {n}" for k, n in kinds.most_common()),
        f"entries the session reworded: {session}",
        "most edits: " + ", ".join(f"{ch}:{n}" for ch, n in busiest),
    ]


def check(
    chapters: Sequence[str], *, root: Path, out: Path, base: str = "HEAD",
    cards: bool = False, stats: bool = False, show: Show = git_show,
) -> int:
    """The `check` subcommand; the exit status."""
    all_ok = True
    every: list[Row] = []
    records: dict[str, list[Change]] = {}
    for ch in chapters:
        result = check_chapter(ch, root=root, out=out, base=base, show=show)
        all_ok = all_ok and result.ok
        every.extend(result.cards)
        record = out / f"changes{ch}.json"
        if record.exists():
            write_text_lf(out / f"review{ch}.txt",
                          "\n".join(result.report) + "\n")
            try:
                records[ch] = load_record(record)
            except ValueError:
                pass
        print(f"chapter {ch}: {len(result.cards)} changes, "
              f"{'OK' if result.ok else 'PROBLEMS'}  -> review{ch}.txt")
        for line in result.report:
            if line.startswith(("!!", "??", "   ")) or "!!" in line:
                print("   ", line[:260])
    if stats:
        for line in stats_lines(records):
            print(line)
    if cards:
        if not all_ok:
            print("no cards written: fix the problems above first")
            return 1
        counts: dict[str, int] = {}
        for order, card in enumerate(every, 1):
            counts[card["chapter"]] = counts.get(card["chapter"], 0) + 1
            card["id"] = f"c{card['chapter']}-{counts[card['chapter']]:02d}"
            card["order"] = order
            card["kind"] = "edit"
        write_json(out / "cards.json", every)
        print(f"wrote {(out / 'cards.json').as_posix()}: {len(every)} cards "
              f"{counts}")
    return 0 if all_ok else 1


# ---------------------------------------------------------------- fix

def loose(text: str) -> re.Pattern[str]:
    """A pattern for `text` with any whitespace between its words."""
    return re.compile(r"\s+".join(re.escape(w) for w in text.split()))


def apply_fixes(*, root: Path, out: Path) -> int:
    """The `fix` subcommand; the exit status."""
    source = out / "fixes.json"
    if not source.exists():
        print(f"no {source.as_posix()}: no repairs to apply")
        return 0
    fixes: list[Row] = json.loads(source.read_text(encoding="utf-8"))
    failed = False
    for fix in fixes:
        ch = fix["ch"]
        record = out / f"changes{ch}.json"
        if not record.exists():
            print(f"FAIL  {ch}: no {record.name}")
            failed = True
            continue
        path = root / fix["path"]
        text = path.read_text(encoding="utf-8")
        old, new = fix["old"], fix["new"]
        found = loose(old).findall(text)
        if not found:
            if loose(new).search(text):
                print(f"skip  {ch}: the new text is in the file: {new[:60]}")
                continue
            print(f"FAIL  {ch}: old text not found: {old[:80]}")
            failed = True
            continue
        if len(found) > 1:
            print(f"FAIL  {ch}: old text occurs {len(found)} times: "
                  f"{old[:80]}")
            failed = True
            continue
        write_text_lf(path, loose(old).sub(lambda _: new, text, count=1))
        changes = load_record(record)
        hit = [c for c in changes if c.get("file") == fix["path"]
               and norm(old) in norm(c["after"])]
        if hit:
            entry = hit[0]
            entry["after"] = norm(entry["after"]).replace(norm(old), norm(new))
            entry["session"] = fix.get("note", "")
            if norm(entry["after"]) == norm(entry["before"]):
                changes.remove(entry)
                print(f"ok    {ch}: back to the base wording, entry dropped")
            else:
                print(f"ok    {ch}: entry updated")
        elif "before" in fix:
            changes.append({
                "file": fix["path"],
                "section": fix.get("section", ""),
                "before": fix["before"],
                "after": fix.get("after", new),
                "why": fix.get("note", ""),
                "repair": fix.get("repair", "other"),
                "checked": fix.get("checked", "session edit"),
                "session": fix.get("note", ""),
            })
            print(f"ok    {ch}: session entry appended")
        else:
            print(f"WARN  {ch}: file changed, no record entry matched")
        write_json(record, changes)
    return 1 if failed else 0


# ---------------------------------------------------------------- commit

def wrap(text: str, first: str = "", rest: str = "") -> str:
    return textwrap.fill(
        text, width=72, initial_indent=first, subsequent_indent=rest,
        break_long_words=False, break_on_hyphens=False)


def in_words(n: int) -> str:
    return NUMBER.get(n, str(n))


def commit_message(ch: str, changes: Sequence[Change], *, model: str,
                   lead: str | None = None) -> str:
    """The commit message for one chapter's changes."""
    n = len(changes)
    in_ch = sum(1 for c in changes
                if str(c.get("file", "")).startswith("Chapters/"))
    in_sol = n - in_ch
    noun = "passage" if n == 1 else "passages"
    title = (f"Chapter {ch}: {in_words(n)} {noun} from the reading-level "
             "pass")
    where: list[str] = []
    if in_ch:
        where.append(f"{in_words(in_ch)} in the chapter")
    if in_sol:
        where.append(f"{in_words(in_sol)} in its Solutions file")
    opening = norm(lead) if lead else DEFAULT_LEAD
    paragraph = f"{opening} The changes: {' and '.join(where)}."
    bullets: list[str] = []
    for c in changes:
        tree = ("Solutions, " if str(c.get("file", "")).startswith(
            "Solutions/") else "")
        section = c.get("section") or "(opening)"
        bullets.append(wrap(f"{tree}{section}: {c.get('why', '')}", "- ", "  "))
    trailer = f"Co-Authored-By: {model} <noreply@anthropic.com>"
    return "\n".join([title, "", wrap(paragraph), "", "\n".join(bullets), "",
                      trailer, ""])


def make_commits(
    chapters: Sequence[str], *, root: Path, out: Path, model: str,
    lead: str | None = None, commit: bool = False,
    changed: Changed = git_changed, git: GitWrite = git_write,
) -> int:
    """The `commit` subcommand; the exit status."""
    status = 0
    for row in read_summary(out):
        ch = row["ch"]
        if chapters and ch not in chapters:
            continue
        record = out / f"changes{ch}.json"
        changes = load_record(record) if record.exists() else []
        files = [f for f in (row["chapter"], row["solutions"])
                 if f and changed(root, f)]
        if not changes and not files:
            continue
        if bool(changes) != bool(files):
            print(f"!! {ch}: {len(changes)} recorded changes, files "
                  f"changed: {files}")
            status = 1
            continue
        message = out / f"commit{ch}.txt"
        write_text_lf(message, commit_message(ch, changes, model=model,
                                              lead=lead))
        print(f"{ch}: {len(changes)} changes, files: {files}")
        if commit:
            git(root, ["add", "--", *files])
            git(root, ["commit", "-q", "-F", str(message), "--", *files])
    return status


# ---------------------------------------------------------------- main

def build_parser() -> argparse.ArgumentParser:
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument(
        "--dir", default=DEFAULT_DIR, metavar="DIR",
        help=f"the scratch folder, under the repo root (default {DEFAULT_DIR})")
    ap = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="command", required=True)
    p = sub.add_parser("prep", parents=[common],
                       help="write each chapter's inputs and prompt")
    p.add_argument("chapters", nargs="+", metavar="NN",
                   help="chapter numbers or ranges (02, 2, 02-10)")
    p.add_argument("--direct", action="store_true",
                   help="word the prompts for fixes made with no review page")
    p.add_argument("--jobs", type=int, default=4, metavar="N",
                   help="chapters to prepare at once (default 4)")
    p.add_argument("--include-open", action="store_true",
                   help="prepare a chapter with an open editing pass too")
    c = sub.add_parser("check", parents=[common],
                       help="check each record against the files")
    c.add_argument("chapters", nargs="*", metavar="NN",
                   help="chapters (default: every chapter in summary.json)")
    c.add_argument("--base", default="HEAD", metavar="REV",
                   help="the revision that holds the text before the pass")
    c.add_argument("--cards", action="store_true",
                   help="write cards.json when every check passes")
    c.add_argument("--stats", action="store_true",
                   help="print the totals of the records")
    sub.add_parser("fix", parents=[common],
                   help="apply fixes.json and keep the records true")
    m = sub.add_parser("commit", parents=[common],
                       help="write a commit message per chapter")
    m.add_argument("chapters", nargs="*", metavar="NN",
                   help="chapters (default: every chapter in summary.json)")
    m.add_argument("--model", required=True, metavar="NAME",
                   help="the model named in the Co-Authored-By trailer")
    m.add_argument("--lead", type=Path, default=None, metavar="FILE",
                   help="the lead paragraph, read from FILE")
    m.add_argument("--commit", action="store_true",
                   help="stage each chapter's files and commit them")
    return ap


def main(
    argv: Sequence[str] | None = None, *, root: Path = ROOT,
    runner: Runner = run_module, show: Show = git_show, tags: Tags = git_tags,
    changed: Changed = git_changed, git: GitWrite = git_write,
    notes: Mapping[str, Sequence[str]] | None = None,
) -> int:
    ap = build_parser()
    args = ap.parse_args(argv)
    dir_text = str(args.dir).replace("\\", "/").rstrip("/")
    out = Path(dir_text) if Path(dir_text).is_absolute() else root / dir_text
    try:
        chapters = parse_chapters(getattr(args, "chapters", None) or [])
    except ValueError as exc:
        ap.error(str(exc))
    match args.command:
        case "prep":
            return prep(chapters, root=root, out=out, dir_text=dir_text,
                        direct=args.direct, include_open=args.include_open,
                        jobs=args.jobs, runner=runner, tags=tags, notes=notes)
        case "check":
            if not chapters:
                chapters = [r["ch"] for r in read_summary(out)]
            if not chapters:
                print(f"no chapters named and no {dir_text}/summary.json; "
                      "name the chapters or run `tip reading-pass-prep`")
                return 1
            return check(chapters, root=root, out=out, base=args.base,
                         cards=args.cards, stats=args.stats, show=show)
        case "fix":
            return apply_fixes(root=root, out=out)
        case _:
            if not args.model.strip():
                ap.error('--model needs a name, such as "Claude Opus 5.5"')
            if not (out / "summary.json").exists():
                print(f"no {dir_text}/summary.json; run "
                      "`tip reading-pass-prep` first")
                return 1
            lead = (args.lead.read_text(encoding="utf-8")
                    if args.lead is not None else None)
            return make_commits(chapters, root=root, out=out,
                                model=args.model.strip(), lead=lead,
                                commit=args.commit, changed=changed, git=git)


if __name__ == "__main__":
    raise SystemExit(main())
