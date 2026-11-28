#!/usr/bin/env python3
"""Check the book's links to the effect-checker repo against its local clone.

Two former appendices of the book live in a separate repo,
https://github.com/BruceEckel/effect-checker, and chapters link to it
by full GitHub URL: the repo itself, a file under `/blob/main/`, and a
heading in that file by its `#anchor`. `heading_links.py` checks links
inside the book, and `check_links.py` (`tip links`) asks the network
whether a page answers. Neither one sees a file or a heading renamed in
the other repo, since GitHub answers a missing anchor with the page.
This check reads the local clone instead, with no network access.

It finds every URL that starts with `REPO_URL` in `Chapters/*.md` and
`Solutions/*/README.md`, fenced lines included, and decides each one:

- The bare repo URL, with or without a trailing slash, passes.
- `/blob/<branch>/<path>` passes when `<branch>` is `BRANCH` and
  `<path>` is a file in the clone.
- A `#anchor` on a `.md` file must also equal the GitHub slug of one of
  that file's headings (`github_slug()` has the rule). The headings
  come from `tools.markdown.Document`, so a `# name.py` comment inside a
  fenced listing is not a heading.
- Any other shape (`/tree/...`, `/issues/...`, an anchor on a file that
  is not Markdown) prints as an unchecked form and does not fail.

The clone is the sibling directory `effect-checker` beside the book
repo, or the directory `--clone PATH` names. When that directory does
not exist, the check prints one line and exits 0, so a machine without
the clone skips the check and never fails it.

Each broken link prints as `path:line: url: reason`, followed by a
summary line. The exit status is 1 when a link is broken, 0 otherwise.
It is report-only and runs in no gate.

Usage:
    python -m tools.external_repo_links
    python -m tools.external_repo_links --clone ../effect-checker
    python -m tools.external_repo_links Chapters/44_*.md
"""

import argparse
import difflib
import re
from collections.abc import Iterator
from dataclasses import dataclass
from pathlib import Path
from typing import Final
from urllib.parse import unquote, urlsplit
from tools.config import CHAPTERS_DIR, ROOT
from tools.markdown import Document
from tools.repo import solutions_files

REPO_URL: Final = "https://github.com/BruceEckel/effect-checker"
BRANCH: Final = "main"
DEFAULT_CLONE: Final[Path] = ROOT.parent / "effect-checker"

# A URL under REPO_URL. The lookahead rejects a longer repo name, such
# as effect-checker-old or effect-checker.wiki, and lets a period that
# ends a sentence through. The URL ends at a character that closes a
# Markdown link, an autolink, a code span, or a quotation.
URL: Final = re.compile(
    re.escape(REPO_URL) + r"(?![\w-]|\.[\w-])[^\s()<>\[\]`\"']*")

# Sentence punctuation that can follow a bare URL in prose.
TRAILING: Final = ".,;:!?"

BLOB: Final = re.compile(r"^/blob/([^/]+)/(.+)$")
CODE_SPAN: Final = re.compile(r"(`+)(.*?)\1")
LINK: Final = re.compile(r"\[([^\]]*)\]\([^)]*\)")
ID_ATTRIBUTE: Final = re.compile(r"\s*\{#[^}]*\}\s*$")
EMPHASIS_UNDERSCORE: Final = re.compile(
    r"(?<![^\W_])_+|_+(?![^\W_])")
NOT_SLUG: Final = re.compile(r"[^\w\- ]")


@dataclass(frozen=True)
class Link:
    """One URL under REPO_URL, located in a book file."""

    path: Path
    line: int
    url: str


@dataclass(frozen=True)
class Verdict:
    """What the check decided about one link."""

    reason: str
    broken: bool


def book_files() -> list[Path]:
    """The chapters and the Solutions files, in that order."""
    return [*sorted(CHAPTERS_DIR.glob("*.md")), *solutions_files()]


def find_links(paths: list[Path]) -> Iterator[Link]:
    """Each URL under REPO_URL in `paths`, with its file and line."""
    for path in paths:
        text = path.read_text(encoding="utf-8")
        for number, line in enumerate(text.split("\n"), start=1):
            for m in URL.finditer(line):
                yield Link(path, number, m.group(0).rstrip(TRAILING))


def _strip_markup(text: str) -> str:
    """Heading text as GitHub renders it, before the slug rule runs.

    A code span keeps its content and loses its backticks. Outside code,
    a link keeps its text, `*` is dropped, and an underscore that opens
    or closes a word is dropped as emphasis, while one inside a word
    (`snake_case`) stays, since Markdown does not read it as emphasis.
    """
    parts: list[str] = []
    last = 0
    for m in CODE_SPAN.finditer(text):
        parts.append(_strip_prose_markup(text[last:m.start()]))
        parts.append(m.group(2))
        last = m.end()
    parts.append(_strip_prose_markup(text[last:]))
    return "".join(parts)


def _strip_prose_markup(text: str) -> str:
    text = LINK.sub(r"\1", text).replace("*", "")
    return EMPHASIS_UNDERSCORE.sub("", text)


def github_slug(heading: str) -> str:
    """The anchor GitHub gives a heading, before any duplicate suffix.

    `heading` is the text after the leading `#`s. The rule drops a
    trailing pandoc `{#id}` and the inline markup, lowercases the rest,
    removes every character that is not a letter, a digit, a space, a
    hyphen, or an underscore, and turns each space into a hyphen.
    """
    text = _strip_markup(ID_ATTRIBUTE.sub("", heading.strip()))
    return NOT_SLUG.sub("", text.lower()).replace(" ", "-")


def heading_slugs(path: Path) -> list[str]:
    """Every heading anchor in a Markdown file, in file order.

    A slug seen before in the file gets `-1`, `-2`, ... on its second
    and later occurrences, as GitHub numbers them.
    """
    counts: dict[str, int] = {}
    slugs: list[str] = []
    for _, heading in Document.parse(path).headings():
        slug = github_slug(heading)
        seen = counts.get(slug, 0)
        counts[slug] = seen + 1
        slugs.append(f"{slug}-{seen}" if seen else slug)
    return slugs


def _missing_anchor(anchor: str, slugs: list[str]) -> str:
    """The reason for a missing anchor, with up to three likely targets.

    A slug that contains the anchor comes first, since a shortened
    heading leaves a short anchor that `difflib` scores below its cutoff.
    """
    close = [s for s in slugs if anchor in s]
    close += [s for s in difflib.get_close_matches(anchor, slugs, n=3)
              if s not in close]
    reason = f"no heading with the slug '{anchor}'"
    if not close:
        return f"{reason}; no close match"
    return f"{reason}; closest: {', '.join(f"'{s}'" for s in close[:3])}"


def check(url: str, clone: Path) -> Verdict | None:
    """None when `url` resolves in `clone`, else what is wrong with it."""
    parts = urlsplit(url)
    rest = parts.path.removeprefix(urlsplit(REPO_URL).path)
    if rest in ("", "/"):
        if parts.fragment:
            return Verdict("unchecked form", broken=False)
        return None
    m = BLOB.match(rest)
    if m is None:
        return Verdict("unchecked form", broken=False)
    branch, relative = m.group(1), unquote(m.group(2))
    if branch != BRANCH:
        return Verdict(f"branch '{branch}' is not '{BRANCH}'", broken=True)
    target = clone / relative
    if not target.is_file():
        return Verdict(f"no such file {relative} in the clone", broken=True)
    if not parts.fragment:
        return None
    if target.suffix.lower() != ".md":
        return Verdict("unchecked form", broken=False)
    anchor = unquote(parts.fragment)
    slugs = heading_slugs(target)
    if anchor in slugs:
        return None
    return Verdict(_missing_anchor(anchor, slugs), broken=True)


def _display(path: Path) -> str:
    """The path relative to the repo root when it sits under it."""
    try:
        return path.resolve().relative_to(ROOT).as_posix()
    except ValueError:
        return path.as_posix()


def run(paths: list[Path], clone: Path) -> int:
    """Check every link in `paths` against `clone`, print, return status."""
    links = list(find_links(paths))
    broken = 0
    unchecked = 0
    for link in links:
        verdict = check(link.url, clone)
        if verdict is None:
            continue
        if verdict.broken:
            broken += 1
        else:
            unchecked += 1
        print(f"{_display(link.path)}:{link.line}: {link.url}: "
              f"{verdict.reason}")
    summary = (f"{len(links)} link(s) to effect-checker checked against "
               f"{clone}, {broken} broken")
    if unchecked:
        summary += f", {unchecked} in an unchecked form"
    print(summary)
    return 1 if broken else 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument(
        "paths", nargs="*", type=Path,
        help="Markdown files to read (default: Chapters/*.md and "
             "Solutions/*/README.md)")
    ap.add_argument(
        "--clone", type=Path, default=DEFAULT_CLONE,
        help=f"the effect-checker clone (default: {DEFAULT_CLONE})")
    args = ap.parse_args(argv)
    clone: Path = args.clone
    if not clone.is_dir():
        print(f"Skipped: no effect-checker clone at {clone}; "
              "pass --clone PATH to name one.")
        return 0
    return run(args.paths or book_files(), clone)


if __name__ == "__main__":
    raise SystemExit(main())
