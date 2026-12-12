#!/usr/bin/env python3
"""Run the AI editing passes over chapters' prose (`tip rewrite CH=25`).

Each pass is one headless `claude -p "/<skill> <chapter>"` run: a skill
from this repo (`.claude/skills/`) or an installed plugin, applied to the
chapter file in place with `--permission-mode acceptEdits`, so it needs
no terminal and no confirmation. `--model` picks the model for every
pass (`tip rewrite MODEL=claude-sonnet-5`); the default is
`DEFAULT_MODEL` below, Opus, because the passes' failure mode is
over-editing and restraint is what the stronger model buys. Each pass
header prints the model so a diff can be traced to it. After every pass
the chapter is reflowed (`reflow_prose.py --write`) and the cheap prose
gates run (`banned_phrases.py` and `heading_links.py` on that chapter,
then the book-wide `extract_examples.py` drift check), so a pass that
touched a listing, broke a link, or added a banned phrase fails right
there, not at the next `tip verify`. A chapter's chain stops at its
first failure.

Before anything runs, every selected pass's skill is looked up:
a repo skill must have `.claude/skills/<name>/SKILL.md`, and a plugin
skill (`plugin:skill`) must come from a plugin that is installed and
not disabled in `~/.claude/settings.json`. A missing one fails the run
at once with the install command, instead of every chapter's chain
stopping at the same "Unknown command" after a headless session has
already started.

Several chapters run in parallel by default (`CH="25 28 30"`), one
pass chain per chapter, up to `--jobs` at once. Each chain writes only
its own chapter, and its banned-phrase and link checks read only that
chapter, so chains never fail each other; the drift check is book-wide
because a changed listing anywhere is a problem whichever chain caused
it, and its message says so. In parallel mode each chain's output is
captured and printed per step under a `[NN]` prefix instead of
interleaving. `--serial` runs the chapters one after another with
output streamed as it happens, the mode to use when watching a pass
work.

The passes live in `PASSES` below, in the order they run. Adding a tool
is appending an entry. A pass with `default=True` runs on a bare `tip
rewrite`; the rest are opt-in. `--also NAME ...` adds opt-in passes to
the defaults, `--passes NAME ...` runs only the passes named (replacing
the default set), and `--all` runs every pass. A pass whose own rules
say "only when explicitly asked" (`readability`) stays off until one of
those names it, which counts as asking.

This is not a gate. Each run costs tokens and is nondeterministic, so it
never joins `verify`/`gate`/`ci`, it refuses to run under `CI`, and
`verify_targets.py` excludes it. Each pass runs once per invocation, by
design: Strunk's Rule 13 has no floor, and repeated cut-passes sand the
voice off a chapter. Rerun `tip rewrite` by hand for a second lap, and
review the diff before committing.

Usage:
    python -m tools.rewrite 25                # default passes on chapter 25
    python -m tools.rewrite 25 28 30          # three chapters, in parallel
    python -m tools.rewrite 30-40             # a range, inclusive
    python -m tools.rewrite 25 28 --serial    # the same, one at a time
    python -m tools.rewrite --list            # show the passes, run nothing
    python -m tools.rewrite 25 --dry-run      # print the commands only
    python -m tools.rewrite 25 --also activate    # defaults + activate
    python -m tools.rewrite 25 --passes activate  # activate only
    python -m tools.rewrite 25 --model claude-sonnet-5
    python -m tools.rewrite Chapters/24_Patterns--Template_Method.md --all
    python -m tools.rewrite Solutions/24_Patterns--Template_Method/README.md

A Solutions file named by its path runs the same passes, reflow
included, since the gate reflows `Solutions/` too (2026-10-25).
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from pathlib import Path

from tools.reflow_prose import _resolve
from tools.config import ROOT


@dataclass(frozen=True)
class Pass:
    name: str
    skill: str  # the slash command, without the leading "/"
    what: str
    default: bool = False
    model: str = ""  # "" means DEFAULT_MODEL; --model overrides every pass
    install: str = ""  # for a plugin skill: the commands that install it


# Ordered: general rules first, the most specific (Bruce's own captured
# practices) last, so a later pass never has its work undone by an
# earlier, blunter one. The two cutting passes (elements-of-style,
# activate) go before the five that only rephrase or reorder (literal,
# positive, straighten, cohesion, antecedents). The three sentence-level
# passes run in the order say-what, then build-how: literal replaces a
# figure with the mechanism, positive turns a negation around (which
# often shortens the sentence straighten would otherwise restructure),
# and straighten fixes what is left. cohesion and antecedents come last
# because they clean up after a split sentence, and cohesion precedes
# antecedents because moving a sentence can change what a pronoun points
# at. ambiguity follows antecedents: it tests every sentence that
# counts, compares, coordinates, modifies, or limits for a second
# reading, and it goes after the pointer pass because a pronoun just
# replaced by its noun can be the noun the listing has two of.
# alternative follows bruce-edit-apply: it reads each post-listing
# paragraph against its listing for a sentence describing the road not
# taken in the walkthrough's own register, and a split or a reframed
# sentence from the passes above can strand an alternative's
# continuation from its opener, so it has to see the settled text. stutter
# runs last of all: every pass above it writes new sentences (a frame
# is new words), and a rewrite can put a word beside its own code span
# ("without a `return` returns") or repeat a stem within three tokens,
# so the pass that reads for that shape has to see the settled text.
PASSES: tuple[Pass, ...] = (
    Pass(
        "elements-of-style",
        "elements-of-style:writing-clearly-and-concisely",
        "Strunk: active voice, positive form, omit needless words",
        default=True,
        install=("claude plugin marketplace add "
                 "obra/superpowers-marketplace && claude plugin install "
                 "elements-of-style@superpowers-marketplace"),
    ),
    Pass(
        "activate",
        "activate",
        "active register: clear passive, there-is, and weak-verb warnings",
    ),
    Pass(
        "literal",
        "literal",
        "say what the machinery does: a literal verb for each figure",
        default=True,
    ),
    Pass(
        "positive",
        "positive",
        "say what happens, not what does not: keep only the negations that claim",
        default=True,
    ),
    Pass(
        "straighten",
        "straighten",
        "one sentence, one load: name the actor, split at the seam",
        default=True,
    ),
    Pass(
        "cohesion",
        "cohesion",
        "old before new: one topic string per paragraph, news at the end",
        default=True,
    ),
    Pass(
        "antecedents",
        "antecedents",
        "name what each this/it/one/thing points at when two nouns could",
        default=True,
    ),
    Pass(
        "ambiguity",
        "ambiguity",
        "one reading per sentence: a count with two units, a word with two senses, a modifier with two heads",
        default=True,
    ),
    Pass(
        "readability",
        "readability",
        "remove AI-writing tells (off by default; naming it here is the ask)",
    ),
    Pass(
        "bruce-edit-apply",
        "bruce-edit-apply",
        "apply the promoted rules in bruce_edit_db.md",
        default=True,
    ),
    Pass(
        "alternative",
        "alternative",
        "the road not taken says so: an alternative inside a listing walkthrough gets a frame",
        default=True,
    ),
    Pass(
        "stutter",
        "stutter",
        "one sound, one job: a word beside its own code span, a stem repeated within three tokens",
        default=True,
    ),
)

# The model a pass runs on when its Pass entry names none, and the one
# --model forces on every pass. Every pass currently resolves to this
# one; the per-pass field exists so a measured difference can be acted
# on without touching the runner. MODEL_NOTES holds the evidence so far.
DEFAULT_MODEL = "claude-opus-5-5"

MODEL_NOTES = """
2026-09-01, chapter 25, straighten and positive, Opus 5 vs Fable 5,
same prompt, same chapter reset between runs:
  straighten  Opus 10 edits / 144 s   Fable 6 edits / 138 s
  positive    Opus 14 edits / 183 s   Fable 18 edits / 121 s
Both models made the same core edits. Opus's extra straighten edits
were splits of two-fact sentences that read fine as one thought; its
positive pass added two "only"s (on that pass's own negation list) and
three flourishes ("for free", "in silence", "has force"). Fable's
positive pass removed three "only"s and produced two odd phrasings.
Net: Fable slightly more restrained on straighten, a wash on positive.
Bruce's wider observation, chapters 28-47 on Fable against 27 on Opus,
pointed the same way, so the judgment passes run on Fable.

2026-09-02, the whole-book correctness sweep, calibrating on chapters
08, 09, 16, and 26 with byte-identical report-only prompts:
  chapter 08  Opus 2 findings   Fable 0
  chapter 09  Opus 1 finding    Fable 0
  chapter 16  Opus 0            Fable 0
  chapter 26  Opus 0            Fable 0
Zero false positives from either model, and both returned clean on 16
and 26 and said so, rather than padding. All three Opus findings were
real: restating `ClassVar[int]` on an override restores a check the bare
override drops (09), a whole-book claim a grep settles (08), and one
that needed Bruce's judgment (08's `object` sentence). Fable weighed
that last one explicitly and declined it.

This inverts the result above, and the reason matters more than the
numbers. The editing passes fail by over-editing, so restraint is what
the more conservative model buys. A verification pass fails by not
looking hard enough, and there the same conservatism shows up as a
miss, not as restraint. An A/B measured on one says nothing about the
other. The sweep ran Opus over all 47 chapters on that basis and found
56 false claims with no false positives; see CLAUDE.md's routing table
for the row this produced.

The rule passes (activate, bruce-edit-apply, readability) looked like
candidates for a cheaper model, but no objective A/B was possible:
Chapters/ carries zero vale warnings (every tip prose warning is in
Solutions/), so activate's measurable job is done and what remains of
it is judgment. Until a measured run says otherwise they stay on the
default. MODEL=claude-sonnet-5 is the cheap lap to try one by hand;
score bruce-edit-apply by its rule-firing report against a by-hand
count, and activate by the metadiscourse it removes and the voice it
keeps.

2026-09-25: DEFAULT_MODEL moved from Fable 5 to Opus 5.5 at Bruce's
request, to keep tip rewrite from drawing on his Fable usage. This is
not a new A/B result. The 2026-09-01 comparison was against Opus 5,
and Opus 5.5 has not been measured on these passes. When reading its
first runs, look for what Opus 5 did there: added "only"s, figurative
flourishes, and splits of two-fact sentences that read fine as one.
MODEL=claude-fable-5 still selects Fable for a run.

2026-11-07: stutter joined as the last default pass, on the default
model. The evidence is the book-wide sweep that day, not an A/B: 43
Opus agents (edit-file-opus) read 1,311 `tip stutter` candidates in
93 files against their listings and reworded 51, about 4%, which is
the restraint the pass needs (its skill says a pass that rewrites a
tenth of its hits has gone wrong). The session, on Fable, found two
rewrites to touch up out of the 51: one put a figure where the
original verb was literal ("reaches every observer" for "calls"), and
one attached "without a subclass" to the wrong noun. Opus also left
every `Done when:` criterion alone because the brief listed criteria
among the keeps; the skill now says criteria are the pass's to edit.
So read an Opus stutter diff for a figure of speech and a misattached
modifier, and for a criterion it should have reworded.

2026-11-08: alternative joined as a default pass, before stutter, on
the default model. The evidence is again a sweep, not an A/B: 49
Opus agents (edit-file-opus) read every post-listing paragraph in
the book against its listing and framed 84 passages in 39 chapters,
0 to 4 a chapter, nearly all of them the second sentence of an
alternative whose opener was framed and whose continuation was not.
Opus probed each alternative's claim under `uv run` before framing
it and found one false claim that way (Solutions 30's `show(model)`
fails `ty`). Two things to read an Opus alternative diff for: a
frame put on a general fact that is true of the listing too, and a
"would" that drifts into the sentences after the conditional, where
the standing fact should be in the present.

2026-12-12: the first read of prose Opus 5.5 wrote unaided, not a
rewrite pass and not an A/B. Opus 5.5, as the session model, wrote
chapter 47's retry_screened.py passage (84ccf19f, twelve sentences in
"What Retry Cannot Judge" and the closing section) and five lines of
Solutions 47 exercise 7 (11473a0e). The facts were right: a probe and
the Stateless source confirmed every claim. A Fable super-prose pass
at Bruce's request changed ten of the twelve sentences and two of
the five lines. Of the three faults the 2026-09-25 note says to look
for, one appeared:
  added "only"s        none
  two-fact splits      none (one sentence restated the #: markers)
  figures              in five of the twelve sentences: "keep a
                       failure away from retry()", "the way retry()
                       reads an attempt", "a fresh failure", "sees a
                       success", "before retry() sees it"
Four more shapes, each with a rule in bruce_edit_db.md: a verb varied
across three sentences for one test (counts, treats, sees; C77), a
new name for a thing the chapter had named ("the retried error" for
the error channel; C67), a lead-in appended to the paragraph above
(R29), and a reason inside a recipe that was true of the version the
recipe replaces (R57). The commit also left two positional pointers
in the next section aimed at the listing it had inserted above them
(C112). So prose Opus 5.5 writes with a listing change gets a
literal read and a read of the prose below the new listing before it
is called done; its claims held up.
"""

# How many chapters run at once in parallel mode. Each is a live
# `claude` session, so this caps tokens in flight, not CPU.
DEFAULT_JOBS = 4

# What the headless run may do. Read/Grep/Glob to read the skill's own
# reference files and the chapter; Edit/Write for the chapter; `uv run`
# so a skill that verifies its work with a repo tool can. No git, so a
# pass can never commit.
ALLOWED_TOOLS = ("Read", "Edit", "Write", "Grep", "Glob", "Bash(uv run *)")

SCOPE_NOTE = (
    "You are running as one pass of tools/rewrite.py. Edit only the "
    "chapter file named in the prompt. Never change a fenced code block "
    "or a line starting with #: (an output marker); prose only. Before "
    "rewriting a sentence that describes what a listing does, read the "
    "listing and confirm the claim; fix a wrong claim in the same edit. "
    "Leave a term of art the book uses in other chapters (grep first). "
    "Run `uv run vale` on the chapter before and after, and undo any "
    "warning you introduced. Do not run git. Do not ask questions; "
    "there is no one to answer. When done, stop."
)

# (label, argv, scoped) triples run after every pass, in order; the
# first nonzero exit stops that chapter's chain. reflow first, so the
# gates see settled lines. A scoped check gets the chapter path
# appended, so parallel chains never read each other's chapter.
CHECKS: tuple[tuple[str, tuple[str, ...], bool], ...] = (
    ("reflow", ("-m", "tools.reflow_prose", "--write"), True),
    ("banned phrases", ("-m", "tools.banned_phrases",), True),
    ("heading links", ("-m", "tools.heading_links",), True),
    ("examples in sync", ("-m", "tools.extract_examples",), False),
)

DRIFT_NOTE = (
    "a fenced listing somewhere in Chapters/ no longer matches Examples/; "
    "if another rewrite is running, its chapter may be the one that changed"
)


def plugin_skill_available(
    plugin: str, skill: str, home: Path
) -> bool:
    """Whether an installed, enabled plugin named `plugin` provides `skill`.

    Reads Claude Code's registry, `~/.claude/plugins/installed_plugins.json`
    (keys `name@marketplace`, each with an `installPath`), and the
    `enabledPlugins` map in `~/.claude/settings.json`, where `false`
    disables a plugin that is still installed. The skill is present when
    the install has `skills/<skill>/SKILL.md` or `commands/<skill>.md`.
    """
    registry = home / ".claude" / "plugins" / "installed_plugins.json"
    settings = home / ".claude" / "settings.json"
    try:
        plugins = json.loads(registry.read_text(encoding="utf-8"))
        plugins = plugins.get("plugins", {})
    except (OSError, ValueError):
        return False
    try:
        enabled = json.loads(settings.read_text(encoding="utf-8"))
        enabled = enabled.get("enabledPlugins", {})
    except (OSError, ValueError):
        enabled = {}
    for key, installs in plugins.items():
        if key.partition("@")[0] != plugin or enabled.get(key) is False:
            continue
        for install in installs:
            root = Path(install.get("installPath", ""))
            if (root / "skills" / skill / "SKILL.md").is_file():
                return True
            if (root / "commands" / f"{skill}.md").is_file():
                return True
    return False


def missing_skills(
    passes: list[Pass], root: Path = ROOT, home: Path | None = None
) -> list[str]:
    """One line per selected pass whose skill cannot be found.

    Empty means every pass can start. Checked before any headless session
    runs, so `tip rewrite` fails fast on an uninstalled plugin instead of
    each chapter's chain stopping at "Unknown command".
    """
    home = Path.home() if home is None else home
    problems: list[str] = []
    for p in passes:
        plugin, sep, skill = p.skill.partition(":")
        if sep:
            if not plugin_skill_available(plugin, skill, home):
                install = p.install or (
                    f"claude plugin install {plugin}@<marketplace>")
                problems.append(
                    f"pass `{p.name}` needs `/{p.skill}`, and no installed, "
                    f"enabled plugin named `{plugin}` provides it. "
                    f"Install it: `{install}`, or leave the pass out "
                    f"with --passes")
        elif not (root / ".claude" / "skills" / p.skill
                  / "SKILL.md").is_file():
            problems.append(
                f"pass `{p.name}` needs `/{p.skill}`, and "
                f".claude/skills/{p.skill}/SKILL.md does not exist")
    return problems


def claude_argv(
    claude: str, skill: str, chapter: Path, model: str
) -> list[str]:
    """The headless invocation for one pass."""
    return [
        claude,
        "-p",
        f"/{skill} {chapter.as_posix()}",
        "--model",
        model,
        "--permission-mode",
        "acceptEdits",
        "--allowedTools",
        *ALLOWED_TOOLS,
        "--append-system-prompt",
        SCOPE_NOTE,
    ]


def chapter_tag(chapter: Path) -> str:
    """`[25]` from `Chapters/24_Patterns--Template_Method.md`, and `[S25]`
    from `Solutions/24_Patterns--Template_Method/README.md`, for parallel
    output."""
    if chapter.parts[0] == "Solutions":
        return f"[S{chapter.parent.name.split('_', 1)[0]}]"
    return f"[{chapter.stem.split('_', 1)[0]}]"


class Reporter:
    """Where one chapter's chain sends its output.

    Serial mode streams each subprocess to the terminal as it runs.
    Parallel mode captures each step and prints it whole under the
    chapter's tag, so two chains' lines never interleave.
    """

    def __init__(self, chapter: Path, capture: bool) -> None:
        self.tag = chapter_tag(chapter)
        self.capture = capture

    def say(self, text: str) -> None:
        prefix = f"{self.tag} " if self.capture else ""
        print(prefix + text, flush=True)

    def run(self, argv: list[str], label: str) -> int:
        """Run argv; return its exit code. Output goes to the terminal
        directly, or is captured and printed under the tag."""
        self.say(f"--- {label}")
        if not self.capture:
            return subprocess.run(argv, cwd=ROOT).returncode
        done = subprocess.run(argv, cwd=ROOT, capture_output=True, text=True)
        for line in (done.stdout + done.stderr).splitlines():
            self.say(line)
        return done.returncode


def changed_lines(chapter: Path) -> str:
    """`git diff --stat` for the chapter, or an empty string if clean."""
    out = subprocess.run(
        ["git", "diff", "--stat", "--", chapter.as_posix()],
        cwd=ROOT,
        capture_output=True,
        text=True,
    ).stdout.strip()
    return out.splitlines()[-1].strip() if out else ""


def checks_after(chapter: Path, python: list[str], out: Reporter) -> bool:
    """Reflow the chapter and run the prose gates; False on the first failure."""
    for label, argv, scoped in CHECKS:
        full = [*python, *argv]
        if scoped:
            full.append(chapter.as_posix())
        if out.run(full, f"check: {label}") != 0:
            why = (DRIFT_NOTE if label == "examples in sync"
                   else "after the pass; the chapter is left as is")
            out.say(f"FAILED: {label} ({why})")
            return False
    return True


def rewrite_chapter(
    chapter: Path,
    selected: list[Pass],
    claude: str,
    python: list[str],
    model: str,
    dry_run: bool,
    capture: bool,
) -> bool:
    """Run every selected pass over one chapter; False if any step failed."""
    out = Reporter(chapter, capture)
    if not dry_run and changed_lines(chapter):
        out.say(f"note: {chapter.as_posix()} already has uncommitted "
                "changes; the per-pass diff below includes them")
    for p in selected:
        use = model or p.model or DEFAULT_MODEL
        argv = claude_argv(claude, p.skill, chapter, use)
        if dry_run:
            out.say(subprocess.list2cmdline(argv))
            continue
        code = out.run(argv, f"pass: {p.name} on {use} ({p.what})")
        if code != 0:
            out.say(f"FAILED: pass {p.name} exited {code}; stopping")
            return False
        if not checks_after(chapter, python, out):
            return False
        out.say(f"after {p.name}: {changed_lines(chapter) or 'no change'}")
    if not dry_run:
        out.say(f"done: {len(selected)} pass(es) over "
                f"{chapter.as_posix()}; review `git diff` before committing")
    return True


_RANGE = re.compile(r"^(\d+)-(\d+)$")


def expand_specs(specs: list[str]) -> list[str]:
    """Split comma-separated specs and expand numeric ranges: `30-32`
    becomes `30`, `31`, `32`, zero-padded to two digits so `5-7`
    resolves `05`..`07` by prefix rather than by substring."""
    out: list[str] = []
    for spec in (s for arg in specs for s in arg.split(",") if s):
        m = _RANGE.match(spec)
        if not m:
            out.append(spec)
            continue
        lo, hi = int(m.group(1)), int(m.group(2))
        if lo > hi:
            raise SystemExit(f"rewrite: range {spec!r} runs backwards")
        out.extend(f"{n:02d}" for n in range(lo, hi + 1))
    return out


def resolve_chapters(specs: list[str]) -> list[Path]:
    """Each spec (number, stem prefix, name part, path, a numeric range
    like `30-40`, or a comma-separated run of them) must match exactly
    one chapter; a range must match one chapter per number.

    `_resolve` pairs a chapter selector with the chapter's Solutions
    file, as the gate's reflow does (since 9526c189), so a selector
    keeps the chapter alone here: a Solutions file runs by its path.
    """
    chapters: list[Path] = []
    for spec in expand_specs(specs):
        matched = _resolve(spec)
        if not Path(spec).is_file():
            matched = [p for p in matched if "Solutions" not in p.parts]
        if len(matched) != 1:
            found = ", ".join(p.name for p in matched) or "nothing"
            raise SystemExit(
                f"rewrite: {spec!r} must match one chapter, matched {found}")
        chapter = matched[0].resolve().relative_to(ROOT)
        if chapter not in chapters:
            chapters.append(chapter)
    return chapters


def main() -> int:
    parser = argparse.ArgumentParser(
        description=(__doc__ or "").split("\n\n")[0]
    )
    parser.add_argument("chapters", nargs="*", metavar="CHAPTER",
                        help="chapter number, stem prefix, name part, or "
                             "path; several run in parallel")
    which = parser.add_mutually_exclusive_group()
    which.add_argument("--also", nargs="+", metavar="NAME",
                       help="the default passes plus these opt-in ones")
    which.add_argument("--passes", nargs="+", metavar="NAME",
                       help="only these passes, replacing the default set")
    which.add_argument("--all", action="store_true",
                       help="every pass, including the opt-in ones")
    parser.add_argument("--list", action="store_true",
                        help="list the passes and exit")
    parser.add_argument("--model", default="", metavar="ID",
                        help="force one model on every pass (default: each "
                             "pass's own, shown by --list)")
    parser.add_argument("--serial", action="store_true",
                        help="run the chapters one at a time, output streamed")
    parser.add_argument("-j", "--jobs", type=int, default=DEFAULT_JOBS,
                        metavar="N",
                        help=f"chapters at once in parallel mode "
                             f"(default: {DEFAULT_JOBS})")
    parser.add_argument("--dry-run", action="store_true",
                        help="print each command instead of running it")
    args = parser.parse_args()

    if args.list:
        print("Passes, in the order they run. A bare run does the defaults;")
        print("--also NAME adds an opt-in pass to them, --passes NAME runs only it.")
        for p in PASSES:
            tag = "default" if p.default else "opt-in "
            print(f"  {tag}  {p.name:<18} /{p.skill}  "
                  f"[{p.model or DEFAULT_MODEL}]\n{'':12}{p.what}")
        return 0

    if os.environ.get("CI"):
        print("rewrite: refusing to run under CI (costs tokens, not a gate)")
        return 2
    if not args.chapters:
        parser.error('a chapter is required (CH=25, or CH="25 28" for '
                     'several), or --list')
    chapters = resolve_chapters(args.chapters)

    named = args.passes or args.also or []
    unknown = set(named) - {p.name for p in PASSES}
    if unknown:
        parser.error(f"unknown pass(es): {', '.join(sorted(unknown))}")
    if args.passes:
        selected = [p for p in PASSES if p.name in args.passes]
    elif args.also:
        selected = [p for p in PASSES if p.default or p.name in args.also]
    elif args.all:
        selected = list(PASSES)
    else:
        selected = [p for p in PASSES if p.default]

    problems = missing_skills(selected)
    if problems:
        for line in problems:
            print(f"rewrite: {line}")
        print("rewrite: nothing run")
        return 2

    claude = shutil.which("claude")
    if claude is None and not args.dry_run:
        print("rewrite: no `claude` on PATH (Claude Code CLI); nothing run")
        return 2
    python = [sys.executable]
    parallel = len(chapters) > 1 and not args.serial

    def one(chapter: Path) -> bool:
        return rewrite_chapter(chapter, selected, claude or "claude",
                               python, args.model, args.dry_run, parallel)

    if parallel:
        jobs = max(1, min(args.jobs, len(chapters)))
        print(f"rewrite: {len(chapters)} chapters, {jobs} at a time "
              "(--serial for one after another)")
        with ThreadPoolExecutor(max_workers=jobs) as pool:
            results = list(pool.map(one, chapters))
    else:
        results = [one(c) for c in chapters]

    failed = [c.as_posix() for c, ok in zip(chapters, results) if not ok]
    if failed:
        print(f"rewrite: failed: {', '.join(failed)}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
