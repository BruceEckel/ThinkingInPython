#!/usr/bin/env python
"""Lint Markdown prose for small mechanical slips a spell checker misses.

Checks the prose in `Chapters/*.md` for:

  MULTI-SPACE    more than one space between words
  SPACE-BEFORE   a space before . , ; ! or ?
  BLANK-RUN      more than one blank line in a row
  QUOTE-PUNCT    a period or comma after a closing " (it belongs inside)
  TRAILING-WS    trailing whitespace (a two-space hard break is allowed)
  SET-FIX        "fix" meaning "set" or "determine", which reads as "repair"
  BARE-RAISE     "raises" with no object ("raises instead", "returns or raises")
  RAISE-THE      "raises the `X`" with an exception class: write "raises `X`"
  GENERATOR-FN   "generator" for the function: write "generator function"

QUOTE-PUNCT applies to quoted prose, where the book puts the mark inside the
quote ("easier to ask forgiveness than permission,"). A quoted *literal* is the
opposite case: moving the mark inside would put a comma into a `pytest -k`
substring or a period into an error message the reader is meant to match
against. Two shapes count as literal and are skipped, both of which the book
already writes with the mark outside: a quote holding an inline code span, and
a single-token quote whose token also appears in a code span on the same line,
as "overdraft" does next to `pytest -k overdraft`. A single quoted word with
no such code span nearby is prose ("this", "forgotten") and is reported.
Quote a literal that is neither, like a multi-word message, as an inline code
span instead of prose.

SET-FIX catches the verb "fix" used to mean "set", "pin down", or
"determine". A reader takes "fixes the type" as repairing the type, so the
book says "sets", "binds", "defines", "determines", or "presets" instead.
Two shapes are flagged: the verb followed by an inline code span and then
"to", "at", or "as" ("fixes `T` to `str`"), and the verb followed within a
few words by a noun the book used it with in that sense ("fixes the
sequence", "fixes its maximum size"). The repair sense stays legal ("fix the
loop", "fixes the leak", "Fix the algorithm"), and so do the adjective
"fixed" and the noun ("the fix", "two fixes for").

BARE-RAISE enforces the style rule that "raises" always takes an object:
"raises a `TypeError`", "raises an exception", never "raises instead",
"returns or raises", or "raises in `__post_init__()`" (Bruce, 2026-10-21,
after the chapter 44 pass wrote the last of those). The verb (raise,
raises, raising; "raised" is passive and has no object by nature) is a
hit when what follows it on the line is clause punctuation or a word
that cannot open an object (`_BARE_RAISE_NEXT`: in, on, when, instead,
and so on), unless the object comes before the verb. Two shapes put it
there and are excused: a clause with "that", "which", "what", "whatever",
or "to" before the verb ("the exception that `f()` raises", "what the
body raises", "no failure to raise"), and a contact relative clause,
where the verb's subject follows a content word ("the exception it
raises", "the exceptions a callee can raise"). The subject is the token
before the verb past any modal or adverb (`_SKIP_BEFORE_SUBJECT`), and
when a determiner precedes it the word before that is the head. A
verb at the end of a line is not a hit, since the Solutions are
hand-wrapped and its object may open the next line; in `Chapters/`
reflow never ends a line on a verb. A code span counts as one token.
A causative ("makes `parse()` raise at the first byte") has the
contact-relative shape and is missed; the book has none.

RAISE-THE enforces rule R46: when the object of "raise" is an exception
class in a code span, no "the" comes before it. Write "Python raises
`StopIteration`" and "its `yield` raises `ValueError`", never "raises the
`StopIteration`" (Bruce, 2026-10-23, reaffirmed 2026-11-01 after commit
70c89ad0 fixed four sites: two in chapter 45 and one each in Solutions 14
and 28). The verb is any form of raise (raises, raised, raising,
re-raise, reraises, and so on, in any case), followed by "the" and then a
code span whose whole content is a bare capitalized identifier. Three
shapes stay legal. The indefinite article ("raises a `TypeError`") is
correct. A word between "the" and the span ("raises the same `KeyError`
a missing key raises") makes the object a particular instance. A span
that is not a bare class name ("raises the `Failed("card declined")`
instance", "the `raise` statement") names something else.

GENERATOR-FN holds one meaning of "generator" across the book: the
iterator that a generator function returns (Bruce, 2026-12-16, after
chapter 22 called both by one name). Python's glossary accepts the word
for the function too, so the function sense comes back with any sentence
written from habit. Six shapes are a hit: a function name with empty
parentheses that "is a generator" or is renamed as one ("`tally()`, a
generator that yields"), "a generator `walk()`", a "`@contextmanager`
generator", "write a generator" and "written as a generator", a
"recursive generator", and "decorate a generator". A call with arguments
is the iterator ("`fibonacci(8)` is a generator") and is clean, and so is
each compound that has its own meaning: generator function, expression,
object, manager, body. The shapes under-report by design. A sentence that
says a generator takes an argument, or that a helper must be a generator,
needs a reader.

Code is skipped through the shared classifier in `tools.prose`: fenced code,
indented code, tables, blockquotes, HTML, and rules are ignored, and inline code
spans and footnotes are ignored within a prose line. Headings and list-item text
are checked, but their markers are not. That classifier is stateless, so it sees
only the opening line of a multi-line HTML comment; this walk tracks the rest of
the comment the way it tracks a fence.

Exit status is non-zero if any issue is found, so it works as a gate. It is run
as part of `tip spell`.

Usage:
    python -m tools.prose_lint                 # all of Chapters/
    python -m tools.prose_lint Chapters/07_Foundations--Classes.md
    python -m tools.prose_lint Chapters        # a directory: every *.md in it
"""

import argparse
import re
from collections.abc import Iterator

from tools.markdown import Document
from tools.prose import (
    FENCE, HEADING, HTML_COMMENT_CLOSE, HTML_COMMENT_OPEN, LIST_ITEM,
    code_spans, is_prose_line,
)
from tools.repo import add_paths_arg, md_files
from tools.report import Check, Finding, report

_MULTI_SPACE = re.compile(r"(?<=\S) {2,}(?=\S)")
_SPACE_BEFORE = re.compile(r" +([.,;!?])")
_QUOTE_PUNCT = re.compile(r'"([.,])')
_TRAILING_WS = re.compile(r"[ \t]+$")
# "fix" as a verb: never "fixed", and never the noun after an article or a
# count ("the fix", "Two fixes for").
_FIX_VERB = (r"(?<!\bthe )(?<!\ba )(?<!\bone )(?<!\btwo )(?<!\bthree )"
             r"\bfix(?:es|ing)?\b(?!\s+for\b)")
# The verb, an optional "the" or "only", a code span, then to/at/as.
_SET_FIX_SPAN = re.compile(
    _FIX_VERB + r"\s+(?:(?:the|only)\s+)?`[^`]+`\s+(?:to|at|as)\b",
    re.IGNORECASE)
# The verb, up to four words (no code, no punctuation), then a noun the
# book used it with in the "set" sense. "algorithm" is deliberately absent.
_SET_FIX_NOUN = re.compile(
    _FIX_VERB + r"(?:\s+[\w'’]+){0,4}?\s+(?:types?|order|sequence|flow"
    r"|shape|size|arguments?|bounds|moment)\b",
    re.IGNORECASE)
_SET_FIX_MESSAGE = ('"fix" in the sense of "set" reads as "repair"; use '
                    "sets, binds, defines, determines, or presets")

_RAISE_VERB = re.compile(r"\b(?:raises|raise|raising)\b")
# Words after the verb that cannot open its object.
_BARE_RAISE_NEXT = frozenset("""
    in on at before after when if instead inside from for with without
    rather and or but as to because so during there here again too
    immediately early late later first once only anyway by until unless
    where while like than yet still even also then up out
""".split())
# Words before the verb that are not its subject: modals and adverbs.
_SKIP_BEFORE_SUBJECT = frozenset("""
    can could would will may might must should shall do does did not
    never always still also then already each both all
""".split())
_DETERMINERS = frozenset("""
    the a an its their your our his her this that these those each
    every no any some another one
""".split())
# A head in this set is no head: the subject opens its clause.
_FUNCTION_WORDS = frozenset("""
    the a an and or but nor yet so because when if unless until while
    where as than since whether though although not in on at to of
    for from with by into onto about over under after before through
    then there here
""".split())
_FRONTED = frozenset("that which what whatever whichever to".split())
_PRONOUNS = frozenset("""
    it they he she you we i this these those one none each both
""".split())
_BARE_RAISE_MESSAGE = ('"raises" takes an object: "raises a `TypeError`", '
                       '"raises an exception"')
# "raise the " up to a code span; the span itself is checked in raise_the().
_RAISE_THE = re.compile(
    r"\b(?:re-?)?(?:raises|raise|raised|raising)\s+the\s+(?=`)",
    re.IGNORECASE)
_CLASS_NAME = re.compile(r"[A-Z][A-Za-z0-9_]*")
_RAISE_THE_MESSAGE = ('write the class alone after "raises": '
                      '"raises `TypeError`", not "raises the `TypeError`" '
                      "(rule R46)")
# "generator" in the function sense (GENERATOR-FN). Words after it that
# make another term of it: "generator function", "generator body".
_GENERATOR = (r"(?:(?:recursive|async|asynchronous|single|second|new|short"
              r"|simple)\s+)*(?P<word>generators?)\b"
              r"(?!\s+(?:functions?|expressions?|objects?|managers?|body"
              r"|bodies)\b)")
_A_GENERATOR = r"an?\s+\[?\*?" + _GENERATOR
_GENERATOR_FN = tuple(re.compile(pattern, re.IGNORECASE) for pattern in (
    # `walk()` is a generator; `tally()`, a generator that yields ...
    r"`\w+\(\)`(?:,|\s+(?:is|are|becomes?)(?:\s+(?:still|also|itself))?)\s+"
    + _A_GENERATOR,
    # a recursive generator `all_subclasses()`, not "the generator `rows()`
    # returned", where the span is the subject of a relative clause
    r"\b(?P<word>generators?)\s+`\w+\(\)`"
    r"(?!\s+(?:returns?|returned|creates?|created|builds?|built|makes?|made)\b)",
    r"`@(?:async)?contextmanager`\s+" + _GENERATOR,
    # write a generator; writes the machine as one generator. "One" is an
    # article here alone: "`ask()`, one generator below" counts generators
    r"\bwrit(?:es?|ing|ten)\s+"
    r"(?:(?:(?!\b(?:that|which|so|and|when|if|to)\b)[^.;:]){0,60}?\bas\s+)?"
    r"(?:an?|one)\s+" + _GENERATOR,
    r"\brecursive\s+" + _GENERATOR,
    r"\bdecorat(?:es?|ing)\s+(?:an?|the|your)\s+" + _GENERATOR,
))
_GENERATOR_FN_MESSAGE = ('"generator" means the iterator in this book; the '
                         'function that contains `yield` is a "generator '
                         'function"')
_WORD = re.compile(r"[A-Za-z][A-Za-z'’-]*")
_CLAUSE_START = re.compile(r"[.,;:?!]")
_SPAN_FILL = "\x00"


def _tokens_before(masked: str, end: int) -> list[str]:
    """The lowercased words of the clause that ends at `end`.

    `masked` has each code span replaced by the one token "CODE".
    """
    clause_start = 0
    for m in _CLAUSE_START.finditer(masked, 0, end):
        clause_start = m.end()
    return [w.lower() for w in _WORD.findall(masked, clause_start, end)]


def _has_fronted_object(before: list[str]) -> bool:
    """Does the clause put the verb's object before the verb?"""
    if any(w in _FRONTED for w in before):
        return True
    words = list(before)
    while words and words[-1] in _SKIP_BEFORE_SUBJECT:
        words.pop()
    if not words:
        return False
    subject = words.pop()
    if subject in _FUNCTION_WORDS or subject in _DETERMINERS:
        return False
    if subject not in _PRONOUNS and subject != "code":
        if words and words[-1] in _DETERMINERS:
            words.pop()
    head = words[-1] if words else None
    return head is not None and head not in _FUNCTION_WORDS


def bare_raises(body: str, spans: list[tuple[int, int]]) -> Iterator[int]:
    """Column offsets of each "raises" with no object, outside code spans."""
    masked = list(body)
    for start, end in spans:
        masked[start:end] = list("CODE".ljust(end - start, _SPAN_FILL))
    text = "".join(masked).replace(_SPAN_FILL, " ")
    for m in _RAISE_VERB.finditer(text):
        if _in_span(m.start(), spans):
            continue
        after = text[m.end():].lstrip()
        if not after:
            continue
        if after[0] not in ".,;:)!?":
            nxt = _WORD.match(after)
            word = nxt.group().lower() if nxt else ""
            if word not in _BARE_RAISE_NEXT:
                continue
        before = _tokens_before(text, m.start())
        if before and before[-1] in {"a", "an", "the"}:
            continue  # the noun: "a raise"
        if _has_fronted_object(before):
            continue
        yield m.start()


def raise_the(body: str, spans: list[tuple[int, int]]) -> Iterator[int]:
    """Column offsets of each "raises the `X`" with a bare class name.

    A span's offsets include its backticks, so the content is
    `body[start + 1:end - 1]`. A verb inside a span is never a hit.
    """
    for m in _RAISE_THE.finditer(body):
        if _in_span(m.start(), spans):
            continue
        for start, end in spans:
            if start == m.end() and body[start:start + 2] != "``":
                if _CLASS_NAME.fullmatch(body[start + 1:end - 1]):
                    yield m.start()
                break


def generator_functions(
    body: str, spans: list[tuple[int, int]]
) -> Iterator[int]:
    """Column offsets of each "generator" that names the function.

    Two patterns can match one word ("write a recursive generator"), so
    the offsets are collected before they are reported.
    """
    found = {m.start("word")
             for pattern in _GENERATOR_FN for m in pattern.finditer(body)}
    yield from sorted(pos for pos in found if not _in_span(pos, spans))


Issue = tuple[int, int, str, str]  # line, column, code, message


def _in_span(pos: int, spans: list[tuple[int, int]]) -> bool:
    return any(start <= pos < end for start, end in spans)


def _quoted(text: str) -> dict[int, int]:
    """Closing-quote index -> its opening-quote index, for each pair.

    Straight quotes carry no direction, so the pairing is positional: the
    first `"` on the line opens, the second closes, and an unpaired last
    quote is dropped rather than guessed at.
    """
    pairs: dict[int, int] = {}
    opened: int | None = None
    for i, char in enumerate(text):
        if char != '"':
            continue
        if opened is None:
            opened = i
        else:
            pairs[i] = opened
            opened = None
    return pairs


def _is_literal(text: str, opened: int, closed: int,
                spans: list[tuple[int, int]]) -> bool:
    """Whether the quote spanning `opened`..`closed` quotes a literal.

    See this module's docstring: a quote holding an inline code span, or
    one holding a single token that a code span on the same line also
    contains, keeps its punctuation outside.
    """
    if any(opened < start < closed for start, _ in spans):
        return True
    tokens = text[opened + 1:closed].split()
    if len(tokens) != 1:
        return False
    return any(tokens[0] in text[start:end] for start, end in spans)


def _prose_text(line: str) -> tuple[str, int] | None:
    """Return (text, offset) for the prose part of a line, or None to skip it.

    A heading or list marker is stripped so its own spacing is not flagged;
    `offset` is where the returned text starts, for column reporting.
    """
    heading = HEADING.match(line)
    if heading:
        return line[heading.end():], heading.end()
    item = LIST_ITEM.match(line)
    if item:
        indent, bullet, gap, text = item.groups()
        return text, len(indent) + len(bullet) + len(gap)
    if is_prose_line(line):
        return line, 0
    return None


def lint_text(text: str) -> list[Issue]:
    """Return every prose issue in one Markdown document."""
    findings: list[Issue] = []
    lines = text.splitlines()
    n = len(lines)
    in_fence = False
    in_comment = False
    fence_marker = ""
    blank_run = 0

    # Skip YAML front matter.
    start = 0
    if lines and lines[0].strip() == "---":
        start = 1
        while start < n and lines[start].strip() not in ("---", "..."):
            start += 1
        start += 1

    for idx in range(start, n):
        line = lines[idx]
        lineno = idx + 1

        if in_fence:
            if FENCE.match(line) and line.strip().startswith(fence_marker):
                in_fence = False
            blank_run = 0
            continue
        fence = FENCE.match(line)
        if fence:
            in_fence = True
            fence_marker = fence.group(1)[0] * 3
            blank_run = 0
            continue

        # An HTML comment's first line is not prose (the classifier says so),
        # but an unindented continuation line looks like prose to it.
        if in_comment:
            in_comment = not HTML_COMMENT_CLOSE.search(line)
            blank_run = 0
            continue
        if HTML_COMMENT_OPEN.match(line):
            in_comment = not HTML_COMMENT_CLOSE.search(line)
            blank_run = 0
            continue

        if not line.strip():
            blank_run += 1
            if blank_run > 1:
                findings.append((lineno, 1, "BLANK-RUN",
                                 "more than one blank line in a row"))
            if line:
                findings.append((lineno, 1, "TRAILING-WS",
                                 "whitespace on a blank line"))
            continue
        blank_run = 0

        # Trailing whitespace; a Markdown hard break is exactly two spaces.
        trailing = _TRAILING_WS.search(line)
        if trailing and trailing.group(0) != "  ":
            findings.append((lineno, trailing.start() + 1, "TRAILING-WS",
                             "trailing whitespace"))

        prose = _prose_text(line)
        if prose is None:
            continue
        body, offset = prose
        spans = code_spans(body)

        for m in _MULTI_SPACE.finditer(body):
            if not _in_span(m.start(), spans):
                findings.append((lineno, offset + m.start() + 1, "MULTI-SPACE",
                                 "more than one space between words"))

        for m in _SPACE_BEFORE.finditer(body):
            punct = m.group(1)
            if punct == "." and body[m.end():m.end() + 1] == ".":
                continue  # ellipsis, not a misplaced period
            if not _in_span(m.start(1), spans):
                findings.append((lineno, offset + m.start() + 1, "SPACE-BEFORE",
                                 f"space before '{punct}'"))

        quoted = _quoted(body)
        for m in _QUOTE_PUNCT.finditer(body):
            if _in_span(m.start(), spans):
                continue
            opened = quoted.get(m.start())
            if opened is not None and _is_literal(body, opened, m.start(),
                                                  spans):
                continue
            findings.append((lineno, offset + m.start() + 1, "QUOTE-PUNCT",
                             f"'{m.group(1)}' after a closing quote; "
                             "put it inside"))

        flagged: set[int] = set()
        for pattern in (_SET_FIX_SPAN, _SET_FIX_NOUN):
            for m in pattern.finditer(body):
                if m.start() in flagged or _in_span(m.start(), spans):
                    continue
                flagged.add(m.start())
                findings.append((lineno, offset + m.start() + 1, "SET-FIX",
                                 _SET_FIX_MESSAGE))

        for col in bare_raises(body, spans):
            findings.append((lineno, offset + col + 1, "BARE-RAISE",
                             _BARE_RAISE_MESSAGE))

        for col in raise_the(body, spans):
            findings.append((lineno, offset + col + 1, "RAISE-THE",
                             _RAISE_THE_MESSAGE))

        for col in generator_functions(body, spans):
            findings.append((lineno, offset + col + 1, "GENERATOR-FN",
                             _GENERATOR_FN_MESSAGE))

    findings.sort()
    return findings


def find(doc: Document) -> Iterator[Finding]:
    """This document's prose issues, as Findings.

    A thin adapter over `lint_text`, which keeps its own line walk rather
    than using `doc.blocks`. That walk handles two things Document does
    not: tilde fences (``~~~``), and matching a fence's closing marker to
    its opener so a ``` inside a ~~~ block does not end it. It also skips
    YAML front matter. Reimplementing that on top of Document would risk
    the accuracy of the one check whose whole job is punctuation detail,
    for no gain, so the text is what gets passed through.
    """
    for lineno, col, code, message in lint_text(doc.text):
        yield Finding(doc.path, lineno, message, col=col, code=code)


CHECK = Check(
    # Not "prose": `tip prose` already means the Vale house-style lint,
    # and these are two different tools with two different rule sets.
    name="prose-lint",
    doc="prose has no double spaces, stray whitespace or misplaced punctuation",
    run=find,
    clean="No prose issues.",
    problem="{n} prose issue(s).",
)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter)
    add_paths_arg(ap)
    args = ap.parse_args(argv)

    findings = (
        f for p in md_files(args.paths) for f in find(Document.parse(p))
    )
    return report(findings, clean=CHECK.clean, problem=CHECK.problem)


if __name__ == "__main__":
    raise SystemExit(main())
