"""The book's tasks: what `tip` runs, and what its picker lists.

This file replaces the Makefile. Each task is a function taking the
command line's variables (`Vars`), registered by `@task` under the
section most recently opened by `section()`. The decorator's first
argument is the one-line doc the listing shows; the docstring is the
long-form help the picker shows on `?`, and the body is the recipe,
shown under it. Put a task's one-line doc in the decorator so the
listing and the recipe never drift apart, and anything longer in the
docstring.

`secondary=True` folds a task out of the listing (still documented,
still smoke-tested by `tip verify-targets`) because a sibling's doc
text names it (`fix-eol` under `eol`). `also(name, ...)` repeats tasks
defined in other sections into the section it sits in, at that point
in the listing, so the everyday section can show `check-ch` and
`spell` without moving their definitions. The sections run from the
everyday loop down to setup and cleanup: what you run most is at the
top of the menu, what you run rarely at the bottom.

A variable a task's doc mentions as `NAME=example` is prompted for by
the picker before the task runs; `defaults=` says what Enter means.
The steps are `py()` (a `tools.` module), `tool()` (a console script
from the project environment), and `run()` (any command); tools/tip.py
has the machinery.
"""
import os
import shutil

from tools.config import ROOT
from tools.parse_check import PROSE_CHECKS
from tools.skip_stamps import FULL_ENV
from tools.tip import (
    StepFailed, Vars, also, invoke, py, run, section, task, tool)
from tools.tool_stamp import UPGRADE_REQUESTED

# The Markdown checks the gate enforces, run together by check_all.py in one
# process with one parse per file, rather than as separate scripts. Names
# come from `tip checks ARGS=--list`. This is check_all's whole registry:
# prose-lint joined once its last findings were cleared, and widths joined
# when the book moved to 60-character listings, so a new violation of
# either now fails the gate rather than sitting in a backlog. widths also
# runs over Solutions/ (a separate step in `gate`), since Solutions
# listings render on the same small screens. records runs there too:
# most of the book's frozen data classes are in Solutions/. pattern-names
# joined them on 2026-10-06, once the hints' section-title links carried
# their italics.
GATE_CHECKS = ("listings widths banned comment-periods "
               "comment-caps comment-spacing anchors "
               "footnotes listing-tags epigraph "
               "self-reference prose-lint pattern-names "
               "records").split()

# Markdown outside Chapters/ that still carries intra-document links worth
# gating. Only `anchors` runs over it: `banned` would fire on the tooling
# README's own worked example of a banned phrase (and on the `from
# __future__ import annotations` lines still in a few Solutions listings),
# and the listing checks have no ```python blocks to inspect in the README.
# Two of these links were dead for a while precisely because nothing looked
# outside Chapters/, and three anchors in Solutions/ were dead for the same
# reason. check_solutions.py covers the other half of a Solutions link, the
# `../../Chapters/` prefix that `anchors` cannot see is missing.
GATE_DOCS = ["tools/README.md", "Solutions"]

SOLUTIONS_TREE = str(ROOT / "build" / "solutions")


def prose_files(v: Vars) -> list[str]:
    """Files for spell/prose: all of DOCS (default Chapters and
    Solutions), or one chapter via CH= (a number or stem prefix), e.g.
    `tip prose CH=33` or `tip prose CH=33_Patterns--Visitor`. CH= covers
    the chapter and its Solutions file together, and a CH matching
    nothing is passed through as a pattern so the tool still errors
    loudly instead of silently linting everything. The `-accept`
    tasks pass the same files, so `tip stranded-accept CH=33` adds and
    drops baseline entries for those two files and keeps every other
    file's entries."""
    ch = v.get("CH")
    if not ch:
        return v.words("DOCS") or ["Chapters", "Solutions"]
    found = [str(p.relative_to(ROOT).as_posix())
             for pattern in (f"Chapters/{ch}*.md",
                             f"Solutions/{ch}*/README.md")
             for p in sorted(ROOT.glob(pattern))]
    return found or [f"Chapters/{ch}*.md"]


def remove(path: str) -> None:
    """Delete a directory under the repo root, if it is there. On
    Windows a shell whose cwd sits inside it holds it open and the
    delete fails silently; run from the root."""
    print(f"remove {path}")
    shutil.rmtree(ROOT / path, ignore_errors=True)


section("Everyday")


@task("The verify loop for one chapter and its Solutions file (CH=28), "
      "a few seconds")
def verify_ch(v: Vars) -> None:
    """`tip verify` scoped to one chapter and its Solutions file, in a few
    seconds instead of tens: fix-eol, reflow, both extracts, this chapter's #:
    markers (chapter and Solutions), both syncs and drift checks, the Markdown
    gates on these two files, then ty/ruff/run/pytest over the chapter's
    directory in each build tree. GATE_CHECKS is passed through so the Markdown
    checks are the gate's by construction. It writes no gate stamp: a change
    that can reach other chapters (a renamed listing, a utils/ helper, a
    heading others link to) still needs `tip verify`.

    ISOLATED=1 extracts into build/verify-ch-<NN>/ instead of the shared
    build/examples and build/solutions, so several chapters can run in
    parallel without wiping each other's trees. Delete build/verify-ch-*
    whenever you like.
    """
    isolated = ["--isolated"] if v.get("ISOLATED") else []
    py("tools.verify_chapter", *v.words("CH"), *isolated,
       "--checks", *GATE_CHECKS)


also("check-ch", "run-one")


@task("The everyday loop: every fixer, refresh #: markers, sync "
      "Examples/ and Solutions/, figures, then every gate but the "
      "site build (ARGS=--help lists the steps)")
def verify(v: Vars) -> None:
    """The edit-and-check loop to repeat after touching a chapter: every
    mutating fixer (the comment-style fixers, import sorting, blank-line
    cleanup), a refresh of the #: output markers, a sync of the committed
    Examples/ and Solutions/ code, the figure gallery, then the full
    gate. Each fixer repairs something the gate would otherwise fail on,
    and the gate already self-heals line endings, reflow, and markers, so
    a fixer-free loop would only trade a fix for a failure. The marker
    refresh runs before the sync on purpose: the gate refreshes markers
    too, but only after its own sync step already copied the Markdown, so
    a stale marker would otherwise stay one sync behind until the next
    run caught it up. The ordered step list, and the doc text ARGS=--help
    prints for each one, both live in tools/verify.py (VERIFY_TARGETS);
    add a target there to include it, nothing else needs to change.
    """
    py("tools.verify", *v.words("ARGS"))


@task("Do everything with no shortcuts: verify with TIP_FULL=1, spell, "
      "prose, site and preview check, EPUB, PDF (ARGS=--help lists them)")
def everything(v: Vars) -> None:
    """The heavyweight run. `verify` skips work that cannot find anything
    new (tools/skip_stamps.py); this turns every shortcut off with
    TIP_FULL=1, runs verify, then the spelling and house-style checks no
    gate runs, then the site build with its link-preview test, and the
    EPUB and PDF builds. It keeps going after
    a failure and lists every target's result at the end. Run it before
    a release, after a tool upgrade, or when a shortcut is in doubt. The
    list lives in tools/everything.py (EVERYTHING).
    """
    py("tools.everything", *v.words("ARGS"))


@task("Run every check over both trees, reporting all failures instead "
      "of the first")
def sweep(v: Vars) -> None:
    """`gate` stops at its first failure, and since `solutions-gate` is one of
    its deps, that half runs first and can hide every Chapters/
    failure behind it. So one `gate` rarely shows the whole blast radius of
    a tool upgrade. This runs every static check over both trees to
    completion and summarizes which failed. `tools-upgrade` ends with it;
    run it directly after any change wide enough that the first failure is
    unlikely to be the only one. The #: markers are excluded on purpose
    (see the script docstring).
    """
    py("tools.sweep_checks")


def full_if_asked(v: Vars) -> None:
    """RUN=full: set TIP_FULL=1 for this process and every step it runs,
    which turns off both of tools/skip_stamps.py's shortcuts."""
    if v.get("RUN") == "full":
        os.environ[FULL_ENV] = "1"


def markers_fresh(v: Vars) -> bool:
    """True when the caller refreshed the #: markers in this same run."""
    return v.get("MARKERS") == "fresh"


@task("The gate without sync or site (check, reflow, slugs, output,"
      " placement, ty, ruff, run, pytest, solutions-gate)",
      deps=("solutions-gate",))
def gate(v: Vars) -> None:
    """The local gate without the site build: line endings, listing density,
    drift check, output markers, ty, ruff, run, pytest, plus the same checks
    for Solutions/ (solutions-gate). `verify` runs `sync` first; `ci` adds the
    site. validate_output.py runs with --update: a stale #: marker self-heals
    (rewriting Chapters/) the same way fix-eol/sync already do, rather than
    failing the build. A raised exception where none is expected still fails
    the gate; only marker text is self-corrected. The drift check also fails on
    an orphaned stray under Examples/ (a file no block generates and no chapter
    mentions); run `tip prune` to delete those. solutions-gate applies the same
    stray check to Solutions/ against each Solutions/<chapter>/README.md;
    `prune` covers that tree too (and never deletes a Markdown file). reflow_prose.py runs here with --write, so prose that drifts out
    of Semantic Line Breaks self-heals (rewriting Chapters/ and the
    Solutions/ READMEs, both trees since 2026-10-25) the same way
    fix-eol and validate_output's marker --update do, instead of failing the
    build and forcing a `tip reflow` plus a second full run. The safety valve
    stays: a paragraph that fails reflow's round-trip check is never rewritten,
    and that failure still exits nonzero and stops the gate.

    exercise_statements.py runs with --write twice, and each run self-heals
    the exercise statements copied into Solutions/ the same way. The first
    sits right after the line-ending fix and before the check_all calls: the
    `anchors` check reads Solutions/, so a statement link left stale by a
    renamed chapter heading would otherwise fail the gate before the copy
    could be refreshed, and never heal. The second sits right after the
    reflow: reflow can rewrap a chapter's exercise lines, and the copy must
    match the reflowed chapter in the same run instead of one run later.
    solution_steps.py runs with --write once, after the first, so the
    `<details>` ladders and the generated shape blocks in Solutions/ heal
    the same way (`tip steps` has the format).

    Two steps skip work that cannot find anything new (tools/skip_stamps.py
    has the policy): the tools' own tests run only when tools/ changed
    since they last passed, and `run` executes only the listings without
    #: markers, since the marker refresh just executed the rest, with a
    full run once a day. RUN=full turns both shortcuts off for this gate.

    MARKERS=fresh skips the marker refresh here and in solutions-gate. `tip
    verify` passes it, because its own `output` step refreshed every marker
    in both trees moments before, and nothing between that step and this one
    edits a listing (sync and figures write no Markdown; the reflow here
    touches prose only). The refresh executes every marked block, about half
    of `verify`'s gate time, so running it twice cost ~15 s a run for no
    information. Run alone, the gate always refreshes.

    marker_placement.py runs after the refresh, in both gates, and fails on
    a #: run that sits below a statement other than the one that printed it
    (`tip marker-placement` has the details). It reports rather than
    self-heals: a move can need a human's eye, as the first sweep's
    misplaced comment in chapter 20 showed. It keeps its own stamp, so a
    chapter unchanged since its markers were last in place is skipped.
    """
    full_if_asked(v)
    py("tools.tools_tests", *v.words("PYTEST_N"))
    py("tools.check_line_endings")
    py("tools.exercise_statements", "--write")
    py("tools.solution_steps", "--write")
    py("tools.check_all", *GATE_CHECKS)
    py("tools.check_all", "anchors", "--paths", *GATE_DOCS)
    py("tools.check_all", "widths", "records", "pattern-names",
       "listing-tags", "--paths", "Solutions")
    py("tools.coupling_panels", "--check")
    py("tools.story_figures", "--check")
    py("tools.check_quoted_diagnostics")
    py("tools.exercise_refs")
    py("tools.reflow_prose", "--write")
    py("tools.exercise_statements", "--write")
    py("tools.check_unique_slugs")
    py("tools.skill_copies")
    py("tools.extract_examples")
    py("tools.extract_rust")
    py("tools.extract_effects")
    py("tools.archive_contents")
    py("tools.readme_coverage")
    py("tools.check_skip_lists")
    py("tools.extract_examples", "--write")
    if not markers_fresh(v):
        py("tools.validate_output", "--update", "Chapters")
    py("tools.marker_placement", "--changed-only", "Chapters")
    tool("ty", "check", "build/examples")
    tool("ruff", "check", "build/examples")
    py("tools.run_examples", "--quick")
    tool("pytest", *v.words("PYTEST_N"), "build/examples")
    py("tools.gate_stamp", "--write", "gate")
    py("tools.tool_stamp", "--nag")


@task("The Solutions gate: numbering, check, output, ty, ruff, run, "
      "pytest",
      secondary=True)
def solutions_gate(v: Vars) -> None:
    """Mirrors `gate`, but for Solutions/: numbering, drift check, output
    markers, ty, ruff, run, pytest. This skipped the run step until 2026-08-31,
    on the reasoning that every extractable block carries a #: marker and so is
    already executed by the marker refresh. That was wrong: 24 answers carry no
    marker and are not tests, so nothing ran them, and the first run over the
    tree found one that could not execute at all. It costs about six seconds.
    The numbering check runs first because it is the cheapest and reports a
    missing answer, which no later step here would notice. extract_solutions.py
    also fails on an orphaned stray under Solutions/; `tip prune` deletes
    exactly those (never a README.md). Folded out of the listing: `gate` names it, and `gate` is
    what you run. MARKERS=fresh skips the marker refresh, as in `gate`, and
    `run` is quick here too.
    """
    full_if_asked(v)
    py("tools.check_solutions")
    py("tools.extract_solutions")
    py("tools.extract_solutions", "--write")
    if not markers_fresh(v):
        py("tools.validate_output", "--update", "--tree", SOLUTIONS_TREE,
           "Solutions")
    py("tools.marker_placement", "--changed-only", "Solutions")
    tool("ty", "check", "build/solutions")
    tool("ruff", "check", "build/solutions")
    py("tools.run_examples", "--quick", "--tree", SOLUTIONS_TREE)
    tool("pytest", *v.words("PYTEST_N"), "build/solutions")


@task("Report when the gate last passed and what changed since")
def gate_status(v: Vars) -> None:
    """When did the book last pass the gate, and has anything changed since?
    The stamp records a hash per Chapters/ and Solutions/ file, so this answers
    the second half too. `gate` writes it; `verify`, `ci`, and `all` inherit
    it, since each runs `gate`.
    """
    py("tools.gate_stamp")


also("local", "spell", "prose")


section("Writing and spelling")


@task("codespell + prose_lint + full-dictionary spellcheck (CH=29 for one)")
def spell(v: Vars) -> None:
    """Spell-check the book and lint it for small mechanical slips. codespell
    catches known misspellings (prose and code comments); prose_lint catches
    spacing/blank-line/punctuation slips; spellcheck.py is a full-dictionary
    check of the prose, with accepted terms in tools/data/wordlist.txt. Run one
    chapter with CH= (e.g. `tip spell CH=29`) or a path with DOCS=. All
    three run whether or not an earlier one failed, and the task fails at
    the end if any did: on 2026-10-10 twelve prose_lint findings hid
    sixteen unknown words from the dictionary check for a day.
    """
    files = prose_files(v)
    failed: list[str] = []
    for name, step in (
        ("codespell", lambda: tool("codespell", *files)),
        ("prose_lint", lambda: py("tools.prose_lint", *files)),
        ("spellcheck", lambda: py("tools.spellcheck", *files)),
    ):
        try:
            step()
        except StepFailed as fail:
            print(f"{name} failed (exit {fail.code}); continuing.")
            failed.append(name)
    if failed:
        print(f"tip spell: {len(failed)} step(s) failed: {', '.join(failed)}")
        raise StepFailed(1)


@task("Accept every unknown word: spellcheck's into wordlist.txt, "
      "codespell's into codespell-ignore.txt (review the diff!)")
def spell_add(v: Vars) -> None:
    """Accept every word spellcheck.py doesn't recognize into
    tools/data/wordlist.txt and every word codespell flags into
    tools/data/codespell-ignore.txt (both sorted, deduplicated) instead of
    failing. The two checkers keep separate lists, and codespell reads code
    where spellcheck.py reads prose only, so a class name codespell dislikes
    needs the second list. It cannot tell a real term from a typo, so always
    review the diff before committing; a real typo belongs in the prose, not in
    either list.
    """
    py("tools.spellcheck", *prose_files(v), "--add")


@task("Load chapter CH=NN into the chapter editor page's documents "
      "(ARGS=--refresh to update the open round, --force)")
def editor_load(v: Vars) -> None:
    """Writes build/chapter_editor/NN/: one JSON file per database
    document, the ArtifactData batch lists that write them, and the page
    copy to publish. After the first load, only the blocks a round changed
    or consumed are written. The session writes the batches to the page;
    the `chapter-editor` skill has the round procedure.

    ARGS=--refresh stays in the open round, for a change made to the
    chapter while the page waits with no marks on it: the changed blocks
    are outlined with the round's other changes. A plain load starts the
    next round, and --force starts it over a round that was never applied.
    """
    py("tools.chapter_editor", "load", *v.words("CH"), *v.words("ARGS"))


@task("Apply a chapter editor round to chapter CH=NN")
def editor_apply(v: Vars) -> None:
    """Reads the page's documents from build/chapter_editor/NN/read (saved
    there by ArtifactData's list), writes Bruce's in-place edits and
    deletions into the chapter, and prints the Rewrite marks for the
    session to do. See the `chapter-editor` skill.
    """
    py("tools.chapter_editor", "apply", *v.words("CH"), *v.words("ARGS"))


@task("Pin chapter editor batch writes for CH=NN to versions read with get "
      "(ARGS=\"blocks/b0011=4 ...\")")
def editor_pin(v: Vars) -> None:
    """For a batch write the store refused for a missing or stale pin:
    after a `get` of that document, this sets the version it reported
    as the entry's `if_version` in build/chapter_editor/NN/batch*.json
    and records the version the write leaves in the ledger,
    build/chapter_editor/NN/versions.json, so the next load pins it.
    """
    py("tools.chapter_editor", "pin", *v.words("CH"), *v.words("ARGS"))


@task("House-style lint with Vale (CH=29 for one chapter; needs vale binary)")
def prose(v: Vars) -> None:
    """House-style lint with Vale: no em-dashes and no filler phrases, then
    the report-only stranded-preposition, stranded-possessive,
    watch-word, positional-reference, italics, trailing-tag, subject-gap,
    sentence-shape, passive-voice, past-tense, expletive, and internal-name
    scans (the last reads the whole book; the parse-based ones, listed in
    `parse_check.PROSE_CHECKS`, share one spaCy parse, run in a throwaway
    Python 3.12 environment uv caches and kept under build/parses/).
    Run one chapter with CH= (e.g. `tip prose CH=29`) or a path with DOCS=.
    Vale is a standalone binary (not uv-managed; `tip tools-check-full`
    says how to install it). Its style packages (.vale.ini's Packages)
    download into the gitignored styles/ on the first run here, since
    without them every run dies with "style 'write-good' does not exist".
    """
    if not (ROOT / "styles" / "write-good").exists():
        run(["vale", "sync"])
    run(["vale", *prose_files(v)])
    py("tools.stranded_prepositions", *prose_files(v))
    py("tools.stranded_possessives", *prose_files(v))
    py("tools.watch_words", *prose_files(v))
    py("tools.positional_refs", *prose_files(v))
    py("tools.italics", *prose_files(v))
    py("tools.trailing_tags", *prose_files(v))
    py("tools.overclaims", *prose_files(v))
    for module in PROSE_CHECKS:
        py(module, *prose_files(v))
    py("tools.internal_names")


@task("List prose edits no session has learned from yet (report-only)")
def uncaptured(v: Vars) -> None:
    """List prose commits with no Co-Authored-By trailer since the last
    commit that touched bruce_edit_db.md, and uncommitted prose changes.
    Prints nothing when there are none. The SessionStart hook in
    .claude/settings.json runs the same module. After reading the listed
    commits and filing their lessons, `tip uncaptured ARGS=--mark`
    records HEAD in tools/data/edits_read_through.txt, the marker the
    next run counts from.
    """
    py("tools.uncaptured_edits", *v.words("ARGS"))


@task("Report new clauses ending on a stranded preposition "
      "(report-only; accept with `tip stranded-accept`)")
def stranded(v: Vars) -> None:
    """Report prose clauses that end on a stranded preposition ("the
    field they sit on"). It reports and never gates; `tip prose` runs it
    after Vale. CH= picks one chapter and its Solutions file. Hits
    judged false positives live in tools/data/stranded_baseline.txt, so
    the run prints only new ones; ARGS=--all lists every hit.
    """
    py("tools.stranded_prepositions", *prose_files(v), *v.words("ARGS"))


@task("Add new stranded-preposition hits to the baseline and drop "
      "stale entries", secondary=True)
def stranded_accept(v: Vars) -> None:
    py("tools.stranded_prepositions", "--accept", *prose_files(v))


@task("Report new possessives whose head noun is elided "
      "(report-only; accept with `tip possessives-accept`)")
def possessives(v: Vars) -> None:
    """Report prose clauses with a stranded possessive ("not the
    base's"), a possessive whose head noun is elided. It reports and
    never gates; `tip prose` runs it after the stranded-preposition
    scan. CH= picks one chapter and its Solutions file. Hits judged
    false positives live in
    tools/data/stranded_possessives_baseline.txt, so the run prints
    only new ones; ARGS=--all lists every hit.
    """
    py("tools.stranded_possessives", *prose_files(v), *v.words("ARGS"))


@task("Add new stranded-possessive hits to the baseline and drop "
      "stale entries", secondary=True)
def possessives_accept(v: Vars) -> None:
    py("tools.stranded_possessives", "--accept", *prose_files(v))


@task("Report new trailing participle tags and transactional connectives "
      "(report-only; accept with `tip trailing-accept`)")
def trailing(v: Vars) -> None:
    """Report prose clauses that end on a participle tag ("belongs in
    that state's row, written once", rule R32) or hold a transactional
    connective ("in return", "the trade-off", rule R35). It reports and
    never gates; `tip prose` runs it after the positional-reference
    scan. CH= picks one chapter and its Solutions file. Hits judged
    keeps live in tools/data/trailing_tags_baseline.txt, so the run
    prints only new ones; ARGS=--all lists every hit.
    """
    py("tools.trailing_tags", *prose_files(v), *v.words("ARGS"))


@task("Add new trailing-tag hits to the baseline and drop stale "
      "entries", secondary=True)
def trailing_accept(v: Vars) -> None:
    py("tools.trailing_tags", "--accept", *prose_files(v))


@task("Report new clauses that bound a set with a count or exclusivity "
      "word (report-only; accept with `tip overclaims-accept`)")
def overclaims(v: Vars) -> None:
    """Report prose clauses that bound a set with a count or
    exclusivity word ("one restriction", "the only way", "nothing
    else", "all it does"), the overclaim candidates. It reports and
    never gates; `tip prose` runs it after the trailing-tag scan. CH=
    picks one chapter and its Solutions file. Hits judged keeps live in
    tools/data/overclaims_baseline.txt, so the run prints only new
    ones; ARGS=--all lists every hit. ARGS=--survey adds the `[LEAD]`
    survey rule: a list lead-in that bounds every item ("Each
    approach gives up one side's loop:") above an item that exempts
    itself ("The list keeps both loops"). `[LEAD]` keeps its own
    baseline, tools/data/overclaims_lead_baseline.txt, written by
    ARGS=--survey-accept after a read, so the survey prints only
    lead-ins not yet judged.
    """
    py("tools.overclaims", *prose_files(v), *v.words("ARGS"))


@task("Add new overclaim hits to the baseline and drop stale entries",
      secondary=True)
def overclaims_accept(v: Vars) -> None:
    py("tools.overclaims", "--accept", *prose_files(v))


@task("Report new sentences whose subject is held open from its verb "
      "(report-only; accept with `tip subject-gap-accept`)")
def subject_gap(v: Vars) -> None:
    """Report sentences whose subject head sits nine or more words
    from its verb behind a relative clause, a participle, a "such as"
    phrase, or a parenthetical ("an action that must run on every
    entry into that state appears once"). The parse is spaCy's, run
    in a throwaway Python 3.12 environment that uv caches (the first
    run downloads it) and kept under build/parses/ by
    tools/parsed_prose.py, so a repeat run takes about a second. It
    reports and never gates; `tip prose` runs it after the trailing-tag scan.
    CH= picks one chapter and its Solutions file. Hits judged keeps
    live in tools/data/subject_gap_baseline.txt, so the run prints
    only new ones; ARGS=--all lists every hit, ARGS="--gap 12" moves
    the threshold for one run.
    """
    py("tools.subject_gap", *prose_files(v), *v.words("ARGS"))


@task("Add new subject-gap hits to the baseline and drop stale "
      "entries", secondary=True)
def subject_gap_accept(v: Vars) -> None:
    py("tools.subject_gap", "--accept", *prose_files(v))


@task("Report new imperative-plus-consequence sentences, split-worthy "
      "\"and\"s, colon-led clauses, pair words with a stray "
      "conjunction, and phrasal verbs split around a noun phrase "
      "(report-only; accept with `tip sentence-shapes-accept`)")
def sentence_shapes(v: Vars) -> None:
    """Report sentence shapes from the style rules, found with the
    cached spaCy parse (tools/parsed_prose.py). The default rules,
    judged against a baseline: [IMP] a command plus its consequence
    ("Remove `frozen=True` and the pattern fails"), [COLON+AND] a
    colon followed by a clause whose verb joins a second clause with
    "and", and [PAIR] a pair word ("between", "both", "either",
    "neither") whose conjunction arrives from the next clause and
    opens a noun phrase ("keeps state between values and the consumer
    has a loop"), [AND+REL] an "and" that brings in a second
    subject after a first clause that already carries a relative
    clause or a parenthetical, and [PRT] a phrasal verb's particle
    after a noun-phrase object ("carries the request out", which the
    style writes "carries out the request"; a pronoun object stays
    before the particle). The survey rules, printed only under
    ARGS=--survey and kept out of that baseline: [AND] an "and"
    joining two clauses with different
    subjects, [COLON] a colon followed by an independent clause, and
    [ADD] an additive adverb ("also", "too", "as well") in a sentence
    whose subject differs from the previous sentence's, where the
    reader attaches the adverb to the new subject ("the generator
    keeps its place as well" read as the closure keeping its place).
    [REL+AND] is a relative clause that ends on its verb directly
    before "and" and a second verb ("holds the generator `outer()`
    returned and calls `throw()` on it"), where the reader joins the
    two verbs under the clause's subject.
    Two more survey rules follow: [CAN] a modal "can" that hedges an
    event the sentence reports, and [SAME] a "same" with nothing to
    compare against ("the same `yield`" where the listing has one
    `yield`, which "its `yield`" says). [SAME+NEW] is a "same" on a
    noun the 30 lines above never use. [HEAD] is a compound term
    shortened to its head noun ("the channel" in a chapter whose
    terms are "Ability channel" and "error channel"). [VERB+OBJ] is
    a rule's verb with a second, generic object ("If you forget to
    declare a dependency" in a paragraph that says "declare each
    Effect"); it prints the verb, both nouns, and the rule sentence.
    [ADD], [CAN],
    [SAME], [SAME+NEW], [HEAD], [VERB+OBJ], [TWO] (a comparison whose
    two terms each carry a verb), and [CAUS] (a causative verb whose
    object is the actor) share a baseline of their own,
    tools/data/sentence_shapes_survey_baseline.txt, written by
    ARGS=--survey-accept after a read, so the survey prints only the
    sentences of those eight rules not yet judged.
    Run `tip sentence-shapes CH=31 ARGS=--survey` at the start of a
    chapter pass. It reports and never gates; `tip prose` runs it after
    the subject-gap scan. CH= picks one chapter and its Solutions file.
    Hits judged keeps live in tools/data/sentence_shapes_baseline.txt,
    so the run prints only new ones; ARGS=--all lists every default
    hit, and ARGS=--calibrate runs every rule over
    tools/data/edit_pairs.json and the built-in examples.
    ARGS="--rule NAME" (repeatable, any case, brackets optional)
    restricts the run to one rule's hits, its stale entries, and its
    counts, so ARGS="--survey --rule HEAD" reports only [HEAD].
    """
    py("tools.sentence_shapes", *prose_files(v), *v.words("ARGS"))


@task("Add new sentence-shape hits to the baseline and drop stale "
      "entries", secondary=True)
def sentence_shapes_accept(v: Vars) -> None:
    """Add the NEW default-rule hits of CH= (and its Solutions file) to
    tools/data/sentence_shapes_baseline.txt and drop the stale entries.
    ARGS="--rule NAME" restricts the accept to that rule: its NEW hits
    are added, its stale entries dropped, and every other entry stays
    as it was. For the survey baseline, run `tip sentence-shapes` with
    ARGS="--survey-accept --rule NAME".
    """
    py("tools.sentence_shapes", "--accept", *prose_files(v),
       *v.words("ARGS"))


@task("Report new passive clauses (report-only; accept with "
      "`tip passive-accept`)")
def passive(v: Vars) -> None:
    """Report passive clauses, found with the cached spaCy parse
    (tools/parsed_prose.py): a verb with a passive auxiliary and a
    passive subject. [PASSIVE] names no actor; [PASSIVE+BY] writes the
    actor out in a by-phrase, the form most often worth turning around.
    It reports and never gates; `tip prose` runs it after the
    sentence-shape scan. CH= picks one chapter and its Solutions file.
    Hits judged keeps live in tools/data/passive_voice_baseline.txt, so
    the run prints only new ones; ARGS=--all lists every hit.
    ARGS=--calibrate compares the check with tools/data/edit_pairs.json
    and with Vale's write-good Passive rule (it runs vale over the
    book), listing the hits both flag and the ones only one flags.
    """
    py("tools.passive_voice", *prose_files(v), *v.words("ARGS"))


@task("Add new passive-voice hits to the baseline and drop stale "
      "entries", secondary=True)
def passive_accept(v: Vars) -> None:
    py("tools.passive_voice", "--accept", *prose_files(v))


@task("Report new past-tense verbs in prose and headings (report-only; "
      "accept with `tip past-tense-accept`)")
def past_tense(v: Vars) -> None:
    """Report past-tense verbs, found with the cached spaCy parse
    (tools/parsed_prose.py): a simple-past verb, or a participle with a
    past auxiliary ("was built", "had loaded"). The style rule is
    present tense for standing behavior; the past stays for an event the
    text can point at. The default rules are [PAST], the past verb of a
    main clause, and [PAST-HEADING], a past verb in a heading. Most
    pasts are subordinate ("the function the caller passed"), an
    anterior reference in present narration, so [PAST-SUB] prints only
    under ARGS=--survey, for an activate pass, and is never baselined.
    A sentence with a year, a version number, a PEP number, or a modal
    (would, could, might, should) is skipped, and so is a verb inside
    double quotes, a main-clause past with the subject I or we, and an
    "If ... were" subjunctive. It reports and never gates; `tip prose` runs it after the passive-voice scan. CH= picks
    one chapter and its Solutions file. Hits judged keeps live in
    tools/data/past_tense_baseline.txt, so the run prints only new ones;
    ARGS=--all lists every hit. ARGS=--calibrate compares the check with
    tools/data/edit_pairs.json and runs the built-in examples.
    """
    py("tools.past_tense", *prose_files(v), *v.words("ARGS"))


@task("Add new past-tense hits to the baseline and drop stale entries",
      secondary=True)
def past_tense_accept(v: Vars) -> None:
    py("tools.past_tense", "--accept", *prose_files(v))


@task("Report new expletive frames: there is, it is easy to "
      "(report-only; accept with `tip expletives-accept`)")
def expletives(v: Vars) -> None:
    """Report expletive frames, found with the cached spaCy parse
    (tools/parsed_prose.py). [THERE] is the existential "there is", a
    "there" whose verb has no subject of its own; [IT-IS] is the
    extraposed "it is easy to add" or "it is true that" frame. The style rule is a
    real actor in the subject and the action in the verb. It reports and
    never gates; `tip prose` runs it after the past-tense scan. CH=
    picks one chapter and its Solutions file. Hits judged keeps live in
    tools/data/expletives_baseline.txt, so the run prints only new ones;
    ARGS=--all lists every hit. ARGS=--calibrate compares the check with
    tools/data/edit_pairs.json, runs the built-in examples, and compares
    the [THERE] hits with Vale's write-good ThereIs rule (it runs vale
    over the book).
    """
    py("tools.expletives", *prose_files(v), *v.words("ARGS"))


@task("Add new expletive hits to the baseline and drop stale entries",
      secondary=True)
def expletives_accept(v: Vars) -> None:
    py("tools.expletives", "--accept", *prose_files(v))


@task("Survey sentences that open with a pointer pronoun, for the "
      "antecedents pass")
def pointers(v: Vars) -> None:
    """Survey sentences that open with a pointer pronoun, found with the
    cached spaCy parse (tools/parsed_prose.py). [THIS] opens with a
    demonstrative pronoun ("This is the fast path"); [IT] opens with it
    or they and fires when the previous sentence holds two or more nouns
    the pronoun could mean, named on the line, or when the pronoun opens
    the paragraph. It prints every hit and keeps no baseline, since the
    calibration shows the author's rewrites fire as often as his
    originals; each hit is a judgment the antecedents pass makes. Run
    `tip pointers CH=NN` at the start of that pass. CH= picks one
    chapter and its Solutions file; ARGS=--calibrate compares the check
    with tools/data/edit_pairs.json and runs the built-in examples.
    """
    py("tools.pointer_words", *prose_files(v), *v.words("ARGS"))


@task("Survey paragraphs dense with negation, for the positive pass")
def negatives(v: Vars) -> None:
    """Survey paragraphs dense with negation, found with the cached
    spaCy parse (tools/parsed_prose.py). It counts the style rule's
    family per paragraph: not, no, never, nothing, un-/non-/-less words,
    without, verbs like omit and lack, with the restrictive only shown
    apart. A paragraph is listed at THRESHOLD negatives (default 3;
    ARGS="--threshold 4" raises it), and a per-file table of negatives
    per 1000 words follows. ARGS="--top 20" prints only the 20 densest
    paragraphs. It keeps no baseline and is not part of `tip prose`; a
    listed paragraph is a candidate for the positive pass, which keeps
    the negations that carry the claim. Run `tip negatives CH=NN` at the
    start of that pass. CH= picks one chapter and its Solutions file;
    ARGS=--calibrate compares the count with tools/data/edit_pairs.json
    and runs the built-in examples.
    """
    py("tools.negation_density", *prose_files(v), *v.words("ARGS"))


@task("Survey word stutters (a word beside its own code span, a stem "
      "repeated within three tokens), for the stutter pass")
def stutter(v: Vars) -> None:
    """Survey word stutters in prose (tools/word_stutter.py, 2026-11-07,
    from chapter 45's "The next `next()`"). [CODE!] and [CODE] are a
    prose word within three tokens of a code span holding the same
    identifier ("without a `return` returns `None`"); [STEM~] and
    [STEM=] are a stem repeated within three tokens in one sentence,
    in two inflections ("returns ... returned") or the same form ("the
    generator ... the generator"). A sentence boundary stops the
    window, link text is hidden, and a pair joined by "and", "or",
    "to", or a preposition is dropped. It prints every hit and keeps no
    baseline: the book-wide sweep that day reworded 56 of 1,311, so
    each hit is a judgment the `stutter` pass makes (the eleventh pass of
    `super-prose`), and most are the topic noun named again, a
    deliberate parallel, or a function doing what its name says. Run
    `tip stutter CH=NN` at the start of that pass. CH= picks one chapter
    and its Solutions file; ARGS="--window 4" widens the gap;
    ARGS=--calibrate runs the built-in examples.
    """
    py("tools.word_stutter", *prose_files(v), *v.words("ARGS"))


@task("Survey reading level per file and per section (report-only)")
def reading_level(v: Vars) -> None:
    """Survey the reading level of the prose (tools/reading_level.py).
    Each file and each `##` section gets a row with its words,
    sentences, words per sentence, syllables per word, and three
    scores: the Flesch-Kincaid grade, SMOG, and Coleman-Liau. Fenced
    listings, headings, block quotes, tables, HTML, link definitions,
    and `#:` lines are skipped; list items and footnotes are read, and
    a link counts as its text. A code span counts as the identifiers in
    it, one word each, with their syllables summed over the parts
    (`StopIteration` is Stop and Iteration); ARGS="--code it" counts
    every span as the one word "it" instead, the lower bound that treats
    every name as known to the reader. Each file ends with its longest
    sentences. CH=NN picks one chapter and its Solutions file;
    DOCS=HighLevel.md picks any Markdown path; ARGS="--target 8" marks
    each row above grade 8 and ends with the count of sections above
    it; ARGS=--summary prints one table of every file, hardest first,
    for a book-wide read; ARGS=--calibrate compares the syllable
    counter with the CMU Pronouncing Dictionary and ARGS="--calibrate
    --write" updates the table of corrections with the words of the
    paths it reads. It keeps no baseline and is not part of `tip prose`.
    """
    py("tools.reading_level", *prose_files(v), *v.words("ARGS"))


@task("List the prose lines that carry the author's own wording "
      "(report-only)")
def protected(v: Vars) -> None:
    """List the prose lines of a chapter and its Solutions file that
    carry the author's wording (tools/protected_lines.py), so a clarity
    pass leaves them as written. A line is `hand` when `git blame` of
    HEAD gives it to a commit with no Co-Authored-By trailer dated on or
    after 2026-09-01 (ARGS="--since DATE" moves the date), `approved`
    when its commit is in tools/data/approved_commits.txt, and
    `recorded` when it shares a run of seven words (ARGS="--run N")
    with bruce_edit_db.md, a CLAUDE.md, tools/PROSE_CHECKS.md, or a
    skill. Each line prints as `path:line: [reason] text`, then a
    summary per file and the commits behind the `hand` and `approved`
    lines. CH=NN picks one chapter and its Solutions file; DOCS=path
    picks any Markdown path; ARGS="--out FILE" also writes the list
    lines to a file. The worklist of `tip reading-level
    ARGS=--worklist` reads the same list. It reports and gates
    nothing.
    """
    py("tools.protected_lines", *prose_files(v), *v.words("ARGS"))


def pass_dir(v: Vars) -> list[str]:
    """`--dir DIR` for tools/reading_pass.py when DIR= is set; without
    it the tool uses build/reading-pass."""
    return ["--dir", v.get("DIR")] if v.get("DIR") else []


@task('Prepare a reading-level clarity pass: worklists, protected lines, '
      'and one agent prompt per chapter (CH="02 03")')
def reading_pass_prep(v: Vars) -> None:
    """Prepare a reading-level clarity pass (tools/reading_pass.py prep).
    For each chapter in CH= (`02`, `2`, or a range `02-10`) it writes
    the files tools/data/reading_level_brief.md names into DIR, default
    build/reading-pass: the worklist, the protected lines, the prose
    check before any edit, the chapter's italic terms, a scratch folder,
    and the agent's prompt, promptNN.md. It then rewrites summary.json
    and launch.txt, the short prompt for each agent, over every chapter
    prepared in DIR. The notes in each prompt come from
    tools/data/reading_pass_notes.toml, by part and by chapter.
    ARGS=--direct words the prompts for fixes made with no review page;
    without it the prompts say the author reads every change on one. A
    chapter with an open editing pass (an edit-start-NN tag) is skipped
    unless ARGS=--include-open; ARGS="--jobs 8" prepares eight chapters
    at once (default 4). It edits nothing under Chapters/ or Solutions/.
    """
    py("tools.reading_pass", "prep", *v.words("CH"), *pass_dir(v),
       *v.words("ARGS"))


@task("Check a reading-level pass's records against the files (repair "
      "with `tip reading-pass-fix`, then `tip reading-pass-commit`)")
def reading_pass_check(v: Vars) -> None:
    """Check each chapter's changesNN.json in DIR (tools/reading_pass.py
    check). For each file of the chapter, every `before` occurs in the
    base text and every `after` in the working file, the base text with
    every replacement applied equals the working file, no changed line
    is protected, and no heading, listing, block quote, or figure line
    differs. It prints the problems, writes every change to reviewNN.txt
    for your read, and exits 1 when a chapter has a problem. CH= picks
    chapters (default: every chapter in DIR/summary.json); DIR= is the
    scratch folder (default build/reading-pass); ARGS="--base REV" reads
    the base text at REV instead of HEAD, for a pass that is committed;
    ARGS=--stats prints the totals of the records; ARGS=--cards writes
    cards.json for a review page when every check passes.
    """
    py("tools.reading_pass", "check", *v.words("CH"), *pass_dir(v),
       *v.words("ARGS"))


@task("Apply the session's repairs in DIR/fixes.json and keep the "
      "records true", secondary=True)
def reading_pass_fix(v: Vars) -> None:
    """Apply each repair in DIR/fixes.json to its file and update the
    matching changesNN.json entry (tools/reading_pass.py fix). A repair
    that brings an entry back to its base wording drops the entry, and a
    repair on text no agent changed adds an entry of its own. A repair
    whose new text is in the file is skipped, so a rerun applies each
    one once. It exits 1 when a repair's old text is absent or occurs
    twice. DIR= is the scratch folder (default build/reading-pass).
    """
    py("tools.reading_pass", "fix", *pass_dir(v))


@task('Write a commit message per chapter of a reading-level pass '
      '(MODEL="Claude Opus 5.5")', secondary=True)
def reading_pass_commit(v: Vars) -> None:
    """Write DIR/commitNN.txt for each chapter whose record holds changes
    (tools/reading_pass.py commit): a title with the count, a lead
    paragraph, one bullet per change from the record's `why`, and the
    trailer `Co-Authored-By: MODEL <noreply@anthropic.com>`. MODEL= is
    required. CH= picks chapters (default: every chapter in
    DIR/summary.json); DIR= is the scratch folder (default
    build/reading-pass); ARGS="--lead FILE" reads the lead paragraph
    from FILE; ARGS=--commit stages each chapter's files by name and
    commits them with its message.
    """
    py("tools.reading_pass", "commit", *v.words("CH"), *pass_dir(v),
       "--model", v.get("MODEL"), *v.words("ARGS"))


@task("Report public class names that only their class uses "
      "(report-only; accept with `tip internal-names-accept`)")
def internal_names(v: Vars) -> None:
    """Report public class names (methods, properties, class
    attributes, `self.x` stores) that nothing outside their own class
    uses, in code or in a prose code span, candidates for a leading
    underscore; record fields are skipped by design. It
    reports and never gates; `tip prose` runs it last. Hits judged keeps
    live in tools/data/internal_names_baseline.txt, so the run prints
    only new ones; ARGS=--all lists every hit.
    """
    py("tools.internal_names", *v.words("ARGS"))


@task("Add new internal-name hits to the baseline and drop stale "
      "entries", secondary=True)
def internal_names_accept(v: Vars) -> None:
    py("tools.internal_names", "--accept")


@task("Report new uses of the style guide's watch words "
      "(report-only; accept with `tip watch-words-accept`)")
def watch_words(v: Vars) -> None:
    """Report prose uses of the words the style guide says to cut
    (Tier 3: ships, lands, wants) or to weigh (Tier 2: already, even,
    never). It reports and never gates; `tip prose` runs it after the
    stranded scan. Tier 1 (only, itself, actually) is advisory and
    prints only with ARGS=--all or ARGS="--tier 1". CH= picks one chapter; hits judged keeps live in
    tools/data/watch_words_baseline.txt; ARGS=--all lists every hit,
    ARGS="--tier 3" only Tier 3, ARGS=--fail exits 1 on a new Tier 3 hit.
    ARGS="--only WORD" (repeatable, case-insensitive) restricts the run
    to the hits, stale entries, and counts of that flagged word. A
    phrase takes quotes inside the value: ARGS='--only "has no"'.
    """
    py("tools.watch_words", *prose_files(v), *v.words("ARGS"))


@task("Add new watch-word hits to the baseline and drop stale "
      "entries", secondary=True)
def watch_words_accept(v: Vars) -> None:
    """Add the NEW Tier 2 and 3 hits of CH= (and its Solutions file) to
    tools/data/watch_words_baseline.txt and drop the stale entries.
    ARGS="--only WORD" restricts the accept to that flagged word: its
    NEW hits are added, its stale entries dropped, and every other
    entry stays as it was, so unread hits of other words are not taken
    in. A phrase takes quotes inside the value:
    ARGS='--only "has no"'.
    """
    py("tools.watch_words", "--accept", *prose_files(v),
       *v.words("ARGS"))


@task("Report new prose that points at a listing line by position or "
      "by a repeated construct (report-only; accept with "
      "`tip positional-accept`)")
def positional(v: Vars) -> None:
    """Report prose that points at a listing line by position ("the
    second `print()`", "the last line", "line 3") or by a construct the
    listing holds more than once ("the `for` loop"), where a numbered
    tag belongs. It reports and never gates; `tip prose` runs it after
    the watch-word scan. CH= picks one chapter and its Solutions file.
    Hits judged keeps live in tools/data/positional_refs_baseline.txt,
    so the run prints only new ones; ARGS=--all lists every hit.
    Since 2026-11-04 the `count+unit` rule also lists a count on an
    execution noun ("the first three runs", "both attempts"), where
    the fault is a listing that offers two ways to count the unit; the
    same shape on `call` and `time` prints under ARGS=--survey only and
    is never baselined. The `ambiguity` skill reads both per chapter.
    """
    py("tools.positional_refs", *prose_files(v), *v.words("ARGS"))


@task("Add new positional-reference hits to the baseline and drop "
      "stale entries", secondary=True)
def positional_accept(v: Vars) -> None:
    py("tools.positional_refs", "--accept", *prose_files(v))


@task("Report new italics that emphasize instead of introducing a term "
      "(report-only; accept with `tip italics-accept`)")
def italics(v: Vars) -> None:
    """Report italic spans that break the rule that italics introduce
    a term once: [EMPHASIS] a span of function words ("*is*",
    "defers *how*"), [REPEAT] a term italicized again in the same
    file, and [EARLIER] a term italicized after the file's prose
    already used it. Pattern names, which are italic on every mention,
    and capitalized titles are skipped. It reports and never gates;
    `tip prose` runs it after the positional-reference scan. CH= picks
    one chapter and its Solutions file. Hits judged keeps live in
    tools/data/italics_baseline.txt, so the run prints only new ones;
    ARGS=--all lists every hit.
    """
    py("tools.italics", *prose_files(v), *v.words("ARGS"))


@task("Add new italics hits to the baseline and drop stale entries",
      secondary=True)
def italics_accept(v: Vars) -> None:
    py("tools.italics", "--accept", *prose_files(v))


also("checks", "pattern-names")


@task("Rewrite prose to one sentence per line (CH=02 for one chapter)")
def reflow(v: Vars) -> None:
    """Rewrite prose paragraphs to one sentence per line (code, tables, lists,
    and headings are left untouched; a file is rewritten only if it
    round-trips), over Chapters/ and the Solutions/ READMEs. Target one
    chapter and its Solutions file with CH=, e.g. `tip reflow CH=02` or
    `tip reflow CH=Tour`.
    """
    py("tools.reflow_prose", "--write", *v.words("CH"))


@task("Report which chapters would reflow, no write (CH=02 for one)")
def reflow_check(v: Vars) -> None:
    py("tools.reflow_prose", *v.words("CH"))


@task("AI editing passes over chapters' prose (CH=\"25 28\"; MODEL=; "
      "ARGS=--list)")
def rewrite(v: Vars) -> None:
    """AI editing passes over one chapter's prose, edited in place. Each pass
    is one headless `claude -p "/<skill> <chapter>"` run. Reflow and the
    prose gates run after every pass, and the chain stops at the first
    failure. It costs tokens and is nondeterministic, so it is never part
    of verify/gate/ci, refuses to run under CI, and needs a `git diff`
    review before you commit.

    The passes, in the order they run (PASSES in tools/rewrite.py):

      elements-of-style  default  Strunk: active voice, positive form,
                                  omit needless words
      activate           opt-in   clear the passive, there-is, and
                                  weak-verb warnings from `tip prose`
      literal            default  say what the machinery does: a literal
                                  verb for each figure of speech
      positive           default  say what happens, not what does not:
                                  keep only the negations that claim
      straighten         default  one sentence, one load: name the actor,
                                  split at the seam
      cohesion           default  old before new: one topic string per
                                  paragraph, the news at the end
      antecedents        default  name what each this/it/which points at
                                  when two things could be meant
      ambiguity          default  one reading per sentence: a count with
                                  two units, a word with two senses, a
                                  modifier with two heads
      readability        opt-in   remove AI-writing tells; its own rule
                                  is "only when asked", so it never runs
                                  unless you name it here
      bruce-edit-apply   default  apply the promoted rules in
                                  bruce_edit_db.md
      alternative        default  an alternative inside a listing
                                  walkthrough gets a frame ("In that
                                  version"); after the passes above,
                                  which can strand one from its opener
      stutter            default  a word beside its own code span, a stem
                                  repeated within three tokens; last,
                                  since the passes above write sentences

    A bare `tip rewrite CH=25` runs the ten defaults. To add an opt-in
    pass to them: ARGS="--also activate". To run only the passes you
    name: ARGS="--passes activate readability". To run all twelve:
    ARGS=--all. ARGS=--list prints this table; ARGS=--dry-run prints the
    commands without running them.

    Several chapters run in parallel: CH="25 28 30" or CH=30-40 (a range,
    inclusive; CH="25 30-32" mixes them) runs one pass chain per chapter,
    four at a time (ARGS=-j2 changes that). Each chain edits
    only its own chapter and checks only its own chapter, so they never
    trip each other, and their output arrives per step under a [NN]
    prefix. ARGS=--serial runs them one after another with output
    streamed live, the mode for watching a pass work.

    Each pass names its own model (PASSES in tools/rewrite.py; ARGS=--list
    shows them). MODEL= forces one model on every pass for a run:
    MODEL=claude-sonnet-5 is the cheap lap. Each pass header prints the
    model it used.
    """
    model = ["--model", v.get("MODEL")] if v.get("MODEL") else []
    py("tools.rewrite", *v.words("CH"), *model, *v.words("ARGS"))


@task("Outside review of a chapter by Gemini through the Antigravity CLI "
      "(CH=17; MODEL=; ARGS=\"--retries 0\"; ARGS=--dry-run)")
def outside_review(v: Vars) -> None:
    """Send one chapter to Google's Antigravity CLI (`agy`, a Gemini front
    end) for an outside review, and save the reply as
    outside_review/<stem>.md. It never edits a chapter. The folder
    outside_review/ is tracked, like deep_review/. Applying the review
    is a separate step, done in a Claude session that tests each item
    against the chapter before editing anything, then appends a
    `## Verdicts` section to the review file: one line per item, applied
    or rejected, with the evidence and the commit.

    It needs an `agy` that is installed and signed in. Install it from
    https://antigravity.google/docs/getting-started?tab=cli and sign in
    once by running `agy`. The default model is gemini-3.1-pro-high;
    MODEL= picks another, such as gemini-3.8-flash-high.

    CH="17 18" reviews several chapters one after another, in the order
    given. ARGS="--suffix .r2" saves a second round as <stem>.r2.md beside
    the first instead of overwriting it. A transient failure is rerun up
    to two more times, each attempt logged with its number: an ERROR
    result because the reply exceeded the output token limit, or an
    empty response after agy denied a tool call. An ERROR result that
    says the stream was interrupted keeps the reply it carries, flagged
    in the file's second line, and is rerun when it carries none; a
    server error (code 500) is rerun too. ARGS="--retries N"
    changes the count, and ARGS="--retries 0" makes one attempt. Other
    failures (a timeout, a nonzero exit, another kind of ERROR) are final
    for that chapter. ARGS=--dry-run prints each command, the output
    path, and the message length, and calls nothing. It costs tokens and
    is nondeterministic, so it is never part of verify/gate/ci and
    refuses to run under CI.
    """
    model = ["--model", v.get("MODEL")] if v.get("MODEL") else []
    py("tools.outside_review", *v.words("CH"), *model, *v.words("ARGS"))


section("Code examples (build/examples/, build/solutions/)")


@task("Run the code checks for one chapter only (CH=12), ~1s")
def check_ch(v: Vars) -> None:
    """The edit loop for one chapter's listings. `gate` checks every chapter
    and spends most of its time executing listings you did not touch; this runs
    the same code-example checks (markers, listing style, ty, ruff, pytest)
    against one chapter, in about a second. It is not a substitute for `gate`,
    which also catches cross-chapter breakage: run that before committing.
    """
    py("tools.check_chapter", *v.words("CH"))


@task("Run one example or Solutions answer and show its output "
      "(`tip deque_timing`, `tip 18/exercise_1`)", positional="F")
def run_one(v: Vars) -> None:
    """Run one example the way the book assumes: from inside its own chapter
    directory, with the tree's utils/ on PYTHONPATH, so its sibling imports and
    data files resolve and `from benchmark import report` finds the shared
    helper. F takes a path or just the file's name (F=deque_timing). It reads
    Examples/, the committed tree, so it needs no extract step, and it prints
    the equivalent cd + PYTHONPATH commands before running: that is what you
    type when this target is not at hand. `tip run-one deque_timing` is the
    same as F=deque_timing (`positional="F"` binds the word to F).
    `tip deque_timing` is the short form: a first word that names no task
    and names a listing runs it, with or without .py, and every word after
    it goes to the program (`tip membership --numbers`). A test_*.py file
    runs through pytest instead, with the words after it as pytest's
    (`tip test_account -q`). Solutions answers
    are searched too; pieces of the path pick one out (`tip 18/exercise_1`,
    `tip Solutions/47/research_by_hand`).
    """
    py("tools.run_one_example", *v.words("F"))


@task("Run every extracted .py in both build trees and report failures",
      deps=("extract",), name="run")
def run_all(v: Vars) -> None:
    """These all read the build trees, so each depends on `extract` to rebuild
    them first. tip runs `extract` once per invocation, so depending on it
    from several targets does not re-extract, and `extract` wipes each tree
    before writing it, so a stale tree (a gitignored build/ left over from an
    older Markdown) never survives to be checked. Each target covers both
    trees. `output` alone executes only a block that carries a #: marker and
    `test` only a test_*.py, which together leave two dozen Solutions answers
    that nothing else runs (importable helpers, and standalone programs whose
    behavior the answer describes in prose), so `run` runs every one. The
    absolute --tree is required, not stylistic: it goes on PYTHONPATH, and a
    relative path stops resolving the moment an example changes directory.
    """
    py("tools.run_examples")
    py("tools.run_examples", "--tree", SOLUTIONS_TREE)


@task("Open every example that needs a human, all at once, and report "
      "how each one exits (ARGS=--list to only list them)")
def by_hand(v: Vars) -> None:
    """Start every example listed under `# [by-hand]` in tools/data/norun.txt,
    all at once, each from its own chapter directory with utils/ on PYTHONPATH.
    Today that is the four Tkinter views, which no gate executes. Try each
    window and close it; the tool prints a line as each one ends, then the
    traceback of any that exited nonzero, and exits 1 if one did. ARGS=--list
    prints what would start and opens nothing. Excluded from verify-targets'
    smoke test: it opens windows and waits for a human.
    """
    py("tools.by_hand", *v.words("ARGS"))


@task("Update the #: output markers in Chapters/ and Solutions/ "
      "listings",
      deps=("extract",))
def output(v: Vars) -> None:
    """Rewrite the #: output markers inside the Markdown's ```python listings,
    in Chapters/ and Solutions/, to the stdout each listing actually produces.
    Depends on extract so each listing runs from its build directory, where its
    sibling imports and data files live. validate_output.py needs an absolute
    --tree for Solutions: a block runs with cwd inside
    build/solutions/<chapter>, and a relative tree argument stops resolving
    once cwd changes (the same gotcha run_examples.py's --tree has; see
    tools/README.md). A chapter unchanged since its markers last passed is
    skipped (--changed-only; tools/skip_stamps.py has what "unchanged"
    covers), so after a one-chapter edit only that chapter runs.
    """
    py("tools.validate_output", "--update", "--changed-only", "Chapters")
    py("tools.validate_output", "--update", "--changed-only",
       "--tree", SOLUTIONS_TREE, "Solutions")


@task("Verify the #: output markers in Chapters/ and Solutions/ without"
      " rewriting",
      deps=("extract",))
def output_check(v: Vars) -> None:
    """Same, but report mismatches instead of rewriting (a gate-friendly
    check).
    """
    py("tools.validate_output", "Chapters")
    py("tools.validate_output", "--tree", SOLUTIONS_TREE, "Solutions")


@task("Report #: runs not directly after the statement that printed them",
      deps=("extract",))
def marker_placement(v: Vars) -> None:
    """Run each marked listing one top-level statement at a time and report
    every #: run that sits below a statement other than the one that printed
    it, such as markers gathered at the end of a listing. validate_output.py
    cannot see this: it checks a run against everything printed since the
    previous run. The gate runs it on changed chapters only. ARGS=--write
    moves the runs; the module docstring of
    tools/marker_placement.py gives the layout rules (import output goes
    below the import block, for ruff's I001).
    """
    py("tools.marker_placement", "Chapters", "Solutions", *v.words("ARGS"))


@task("Run the pytest examples (test_*.py) in both build trees",
      deps=("extract",))
def test(v: Vars) -> None:
    """One pytest run per tree, so a failure report names the tree it is in.
    """
    tool("pytest", *v.words("PYTEST_N"), "build/examples")
    tool("pytest", *v.words("PYTEST_N"), "build/solutions")


@task("Type-check build/examples/ and build/solutions/ (must be clean)",
      deps=("extract",))
def ty(v: Vars) -> None:
    """One ty run over both trees, so a failure in build/examples never hides
    one in build/solutions (a failing step stops the steps after it).
    """
    tool("ty", "check", "build/examples", "build/solutions")


@task("PEP8-lint both build trees with ruff (must be clean)",
      deps=("extract",))
def lint(v: Vars) -> None:
    tool("ruff", "check", "build/examples", "build/solutions")


@task("Sort imports and drop unused ones in the listings (ruff I,F401),"
      " in the Markdown",
      deps=("extract",))
def fix_imports(v: Vars) -> None:
    """Organize imports in the book's python listings (ruff's I rule), writing
    the result back into the Markdown. Depends on extract so ruff sees each
    listing's siblings and classifies imports the way the lint gate does.
    """
    py("tools.fix_imports", "--fix")


@task("Update the committed Examples/ and Solutions/ code from the"
      " Markdown")
def sync(v: Vars) -> None:
    """Write the extracted trees straight into the committed copies, Examples/
    from Chapters/ and each Solutions/<chapter>/ from its README.md, beside
    the README, so the drift check passes. Run after editing a code block. Each Solutions block is
    self-contained (it redeclares whatever book context it needs) rather
    than importing from Examples/, so that tree never breaks when a book
    example changes.
    """
    py("tools.extract_examples", "--write", "-o", "Examples")
    py("tools.extract_solutions", "--write", "-o", "Solutions")


@task("Verify the committed Examples/, Solutions/, rust/, and effects/ "
      "code matches the Markdown")
def check(v: Vars) -> None:
    """extract_rust runs in its default check mode: it reads the
    rust/ files chapter 18's blocks name and compares them with the
    book, needing no Rust toolchain. Before 2026-10-16 nothing in the
    gate compared them, and rust/fastcount/demo.py sat two sample-run
    numbers behind the chapter for three days with every gate green;
    `tip rust-sync` is the fix when this reports drift. extract_effects
    does the same for chapter 44's four Effect programs under effects/
    (since 2026-10-21), needing none of their toolchains; `tip
    effects-sync` is its fix. archive_contents (since 2026-10-24)
    compares archive/README.md's Contents bullets with the files in
    archive/, so an archived file with no entry fails here.
    readme_coverage (same date) fails on a module or package in
    tools/ that tools/README.md never names.
    """
    py("tools.extract_examples")
    py("tools.extract_solutions")
    py("tools.extract_rust")
    py("tools.extract_effects")
    py("tools.archive_contents")
    py("tools.readme_coverage")


@task("Delete orphaned stray files under Examples/ and Solutions/ "
      "(see `check`)")
def prune(v: Vars) -> None:
    """`check`/`gate` already fail on an orphaned stray (a file under Examples/
    with no matching block and no mention anywhere in the book, typically left
    behind by a rename). This deletes exactly those; a stray whose filename is
    still mentioned somewhere in the book is left alone for a human to review.
    It prunes Solutions/ in the same run, since a renamed listing that both
    trees copy (a utils/ helper) otherwise fails solutions-gate after the
    Examples/ prune looked complete. It never deletes Markdown, so the
    authored README.md files in Solutions/ are safe.
    """
    py("tools.extract_examples", "--prune")
    py("tools.extract_solutions", "--prune")


@task("Write build/examples/ and build/solutions/ from the Markdown")
def extract(v: Vars) -> None:
    """Both build trees, each wiped before it is written.
    """
    py("tools.extract_examples", "--write")
    py("tools.extract_solutions", "--write")


@task("Diff pyright over both trees against the baseline (advisory; "
      "accept with `tip pyright-accept`)",
      deps=("extract",))
def pyright_review(v: Vars) -> None:
    """Pyright is a second opinion, not a gate. The listings carry no pyright
    suppressions; every disagreement with `ty` is an entry in
    tools/data/pyright_baseline.txt, and the review prints only the delta:
    NEW (a fresh disagreement) and GONE (pyright caught up, or the listing
    changed). Read it after editing listings or after `tip tools-upgrade`
    moves pyright. `pyright` is the raw run.
    """
    py("tools.pyright_review")


@task("Rewrite tools/data/pyright_baseline.txt from the current pyright"
      " run",
      deps=("extract",), secondary=True)
def pyright_accept(v: Vars) -> None:
    py("tools.pyright_review", "--accept")


@task("Run pyright raw over both build trees",
      deps=("extract",), secondary=True)
def pyright(v: Vars) -> None:
    tool("pyright", "build/examples", "build/solutions")


@task("Re-derive every quoted ty diagnostic and compare it with the book "
      "(advisory; run after a ty upgrade)",
      deps=("extract",))
def quoted_diagnostics_probe(v: Vars) -> None:
    """Report-only, in no gate. Rebuilds the listing each quoted `ty`
    diagnostic describes (the edit per quote lives in
    tools/data/quoted_diagnostics_probes.txt), runs `uv run ty check` on
    it, and compares the headline, location, source lines, caret labels,
    and `info:` lines the quote shows with what `ty` prints. Prints MATCH
    or STALE per quote and exits nonzero on any STALE. Run it after
    `tip tools-upgrade`; `ARGS=--keep` leaves the probes under
    build/quoted-probe/, `ARGS=--list` prints the spec, and
    `ARGS="--only Chapters/46_Effects--Stateless.md"` checks one file.
    """
    py("tools.quoted_diagnostics_probe", *v.words("ARGS"))


@task("Report a `# type: ignore` the installed ty no longer needs "
      "(advisory; run after a ty upgrade)",
      deps=("extract",))
def unused_ignores(v: Vars) -> None:
    """Report-only, in no gate. One `ty check` over both trees with the
    `unused-ignore-comment` rule promoted to an error, so an ignore
    that `ty` no longer needs fails the run; the rule is off by
    default, which is why the gate's `ty` step never sees one. A hit
    means a `ty` release learned the construct, and the fix is to
    delete the comment and reread the prose beside it, which usually
    says why the checker needed help (the printed rule name is
    `unused-type-ignore-comment`). `tools-upgrade` ends with this task.
    The listings' `reveal_type()` calls print their `info` lines here as
    they do under `tip ty`; `revealed-type` is not a rule, so they
    cannot be turned off.
    """
    tool("ty", "check", "build/examples", "build/solutions",
         "--error", "unused-ignore-comment")


section("Book builds (site, EPUB, PDF)")


@task("Build the site, serve it with live reload and copy-on-select, "
      "open a browser",
      deps=("site",))
def local(v: Vars) -> None:
    """--watch polls Chapters/ and rebuilds the edited chapter (one pandoc run,
    not a full site build), then the open page reloads itself. The
    book's index page is rebuilt on demand, when it is next requested
    after a save, since matching the whole book is a build's slowest step. An edit
    to the build code (any tools/ module the server imports) restarts
    the server, which rebuilds the whole site with the new code first.
    --copy-on-select makes a mouse selection copy itself to the clipboard
    as «text» (NN Chapter › Section #anchor, Chapters/NN_....md:LINE), for
    lifting passages out of the rendered book; the file and line are where
    the passage starts in the Markdown. --bookmark adds b (save your
    reading place to bookmark.json and commit it, never pushing) and g
    (go to it), and the new browser tab starts at the bookmarked place
    when bookmark.json exists. All the scripts are added
    to pages as they are served; build/site/ and the published site never
    carry them. `tip serve` is the same server without the build first
    or the new browser tab.
    """
    py("tools.serve", "--open", "--watch", "--copy-on-select",
       "--bookmark")


@task("Serve the existing build/site/ at http://localhost:8000 with "
      "live reload and copy-on-select")
def serve(v: Vars) -> None:
    """`tip local` without its full site build or its new browser tab,
    for restarting the server when a tab is already open. The watcher
    still rebuilds each chapter you edit, and a build-code change
    restarts the server with a full rebuild. build/site/ must exist.
    --bookmark saves and restores a reading place with b and g.
    """
    py("tools.serve", "--watch", "--copy-on-select", "--bookmark")


@task("Render Chapters/ into build/site/ with pandoc")
def site(v: Vars) -> None:
    py("tools.build_site")


@task("Build the site, then test its link previews under jsdom (needs "
      "node)",
      deps=("site",))
def preview_check(v: Vars) -> None:
    """Hovers and taps every link on every built page under jsdom and fails on
    a link into the book that shows no panel, a navigation link that shows
    one, or a panel with something wrong in it. In no gate: it needs node,
    and its first run installs jsdom under build/node/ from the network.
    `tip release` and `tip everything` run it; CI stopped on 2026-10-24,
    once ci.yml pinned pandoc to the local version.
    `tools/tests/test_site_preview.py` runs the checker over chapter 11's
    page and its Solutions page, rendered into a temp directory, in the
    tools tests that run when `tools/` changed, so a template or build
    change that adds links the checker cannot classify fails before a
    release.
    After an edit to resources/static/link-preview.js alone, `node
    tools/site_preview_check.js` reruns it against the site already built.
    """
    run(["node", "tools/site_preview_check.js"])


@task("Render Chapters/ into "
      "build/epub/ThinkingInPython-{color,eink}.epub with pandoc")
def epub(v: Vars) -> None:
    """Two EPUBs from the same Chapters/, for e-readers: -color (syntax
    highlighting in color, for backlit readers) and -eink (bolding instead, for
    grayscale screens). The site keeps one HTML page per chapter, so a
    cross-reference stays a link between files; an EPUB is a single document,
    so build_epub.py namespaces every heading id by chapter (ch12-immutability)
    before merging. Without that, the 45 chapters ending in `## Exercises` and
    the other repeated headings would collide and pandoc would quietly
    retarget those links. Needs pandoc, like `site`.
    """
    py("tools.build_epub")


@task("Render Chapters/ into build/pdf/ThinkingInPython.pdf with pandoc"
      " and typst")
def pdf(v: Vars) -> None:
    """One PDF from the same merged, anchor-namespaced Markdown stream the
    EPUB uses (build_pdf.py reuses build_epub.py's assembly), rendered by
    pandoc through typst. Typst draws the SVG diagrams directly and
    highlights the listings itself, so this build needs no rasterizer.
    Needs pandoc and the typst binary (`tip tools-check-full` verifies).
    """
    py("tools.build_pdf")


@task("Send the e-ink EPUB to a Kindle via the Send to Kindle app, "
      "rebuilding it first if stale (VARIANT=color for the other)")
def kindle(v: Vars) -> None:
    """Hands the built EPUB to Amazon's Send to Kindle desktop app, which
    opens its dialog with the file queued, and opens an Explorer window
    with the file selected for drag and drop; the Send click is the app's.
    Rebuilds the EPUB first (the same build as `epub`) only when it is
    missing or older than Chapters/, resources/, or the builder, so a
    fresh build is sent as-is. Excluded from verify-targets' smoke
    test: it opens a GUI.
    """
    py("tools.send_to_kindle", *v.words("VARIANT"))


@task("Build build/figures/index.html, a numbered gallery of every "
      "figure in the book, to check style by eye (`tip figures-open` "
      "opens it)")
def figures(v: Vars) -> None:
    """Every figure the prose references, in book order and numbered, on one
    page, with the SVG the site and PDF draw (read live from
    resources/images/) and the PNG the EPUB draws, to check the drawings
    against each other by eye: arrowheads, stroke widths, fonts, palette.
    A style line under each figure lists what it draws with and marks
    what falls outside the cover palette. Fails on a reference to a
    figure with no file, since the book would render nothing there. `tip
    verify` runs it, so the gallery tracks the working tree.
    """
    py("tools.figure_gallery")


@task("Build the figure gallery and open it in a browser", secondary=True)
def figures_open(v: Vars) -> None:
    py("tools.figure_gallery", "--open")


@task("Rebuild the covers from resources/cover-source.jpg (and the favicon)")
def cover(v: Vars) -> None:
    """The cover images and favicon are generated files under
    resources/static/, committed so the builds never depend on the
    generator's tools (resvg, Pillow). To use new cover art, drop
    the image at resources/cover-source.jpg and rerun this; with no
    source image the script falls back to its own drawn serpent.
    """
    py("tools.make_cover")


@task("Write the book's index to build/index/index.md and print its "
      "counts, without a full build")
def index(v: Vars) -> None:
    """The index the site, EPUB, and PDF builds add, as one Markdown
    file whose links reach the chapter files and their sections, plus
    the counts: entries by kind, locators, principal locators, injected
    anchors, and entries over eight locators. The entries live in
    tools/data/index_terms.toml, and tools/book_index.py's docstring has
    the matching rules. Run it for a quick look after editing the term
    file, and run `index-report` to see what to edit next.
    """
    py("tools.book_index", "--markdown", "build/index/index.md")


section("Publishing a release")


@task("Verify, rebuild the PDF and EPUBs, publish them with the reader "
      "guides as a GitHub release, then prune releases older than the "
      "newest two (VERSION=1.0)")
def release(v: Vars) -> None:
    """Publish a GitHub release whose uploaded assets are exactly the
    freshly rebuilt PDF and the two EPUBs. release.py orchestrates:
    preflight (clean tree, HEAD pushed, tag free, gh authenticated),
    then `tip verify` so a book that fails the gate can never ship,
    then `tip preview-check` (the site's link previews, which CI no
    longer tests), then fresh `tip pdf` + `tip epub`, then
    `gh release create vVERSION`. Deliberately excluded from
    verify-targets' smoke test: it tags the repo and publishes to GitHub.
    """
    py("tools.release", *v.words("VERSION"))


@task("Delete GitHub releases older than the newest two (their tags stay)")
def release_prune(v: Vars) -> None:
    """The prune step of `release` on its own. Tags stay, so history and the
    menu's next-version guess are untouched. Excluded from verify-targets'
    smoke test: it deletes from GitHub.
    """
    py("tools.release", "--prune")


@task("Run the full local gate: check, ty, ruff, run, pytest, site")
def ci(v: Vars) -> None:
    """Mirrors the GitHub Actions gates plus a site build, all run locally. The
    default GitHub Actions path only builds and publishes the site; these gates
    run in CI only on request (see tools/README.md). Runs with TIP_FULL=1, so
    the gate skips nothing: every tools test, every listing in its own
    process.
    """
    os.environ[FULL_ENV] = "1"
    invoke("gate", v)
    invoke("site", v)


also("kindle", "tools-status")


section("Style gates")


@task("Check tracked text files for CRLF; `tip fix-eol` converts them")
def eol(v: Vars) -> None:
    """Fail if any tracked text file has CRLF in the working tree.
    .gitattributes keeps the committed blobs LF; this catches a drifted working
    copy. Run `tip fix-eol` to convert offenders.
    """
    py("tools.check_line_endings")


@task("Convert any CRLF in tracked text files to LF", secondary=True)
def fix_eol(v: Vars) -> None:
    py("tools.check_line_endings", "--fix")


@task("Check listings keep blank lines minimal; `tip fix-listings` "
      "strips them")
def listings(v: Vars) -> None:
    """Fail if any ```python listing has more than one blank line in a row or a
    blank line between import groups. Run `tip fix-listings` to remove them.
    """
    py("tools.listing_format")


@task("Remove the offending blank lines from listings", secondary=True)
def fix_listings(v: Vars) -> None:
    py("tools.listing_format", "--fix")


@task("Fail if a listing line exceeds the 60-character width")
def widths(v: Vars) -> None:
    """Fail if any listing line in Chapters/ or Solutions/ is wider than 60
    characters (a trailing `# type: ignore` pragma is the one exemption).
    There is no fixer: wrap the statement, move the comment, or shorten
    the printed output.
    """
    py("tools.listing_width", "Chapters", "Solutions")


@task("Fail if any tools/data/banned_phrases.txt phrase is in the book")
def banned(v: Vars) -> None:
    """Fail if any phrase in tools/data/banned_phrases.txt appears anywhere in
    the book.
    """
    py("tools.banned_phrases")


@task("Report prose \"raise\" words with no object (advisory)")
def bare_raise(v: Vars) -> None:
    """Report prose where "raise" or "raises" has no object, per the
    writing-style rule. It reports and never gates; false alarms are
    clauses with the object before the verb and non-exception senses
    such as raising a question or a limit.
    """
    py("tools.bare_raise", *v.words("ARGS"))


@task("Fail if a one-line comment ends with a period; `tip "
      "fix-comment-periods` strips them")
def comment_periods(v: Vars) -> None:
    """A one-line listing comment ends without a period; only multiline
    comments use periods. Run `tip fix-comment-periods` to strip the offenders.
    """
    py("tools.comment_periods")


@task("Remove those trailing periods", secondary=True)
def fix_comment_periods(v: Vars) -> None:
    py("tools.comment_periods", "--fix")


@task("Fail if a prose comment is not capitalized; `tip "
      "fix-comment-caps` applies it")
def comment_caps(v: Vars) -> None:
    """A prose comment starts with a capital. Heuristic, so false positives are
    listed in tools/data/comment_caps_allow.txt. Run `tip fix-comment-caps` to
    apply.
    """
    py("tools.capitalize_comments")


@task("Capitalize them", secondary=True)
def fix_comment_caps(v: Vars) -> None:
    py("tools.capitalize_comments", "--write")


@task("Fail if an inline comment isn't two spaces after code; `tip "
      "fix-comment-spacing` collapses the gap")
def comment_spacing(v: Vars) -> None:
    """An inline comment (code precedes it on the line) must start exactly two
    spaces after the code; a full-line comment or a #: output marker is left
    alone. Run `tip fix-comment-spacing` to collapse the gap to two spaces.
    """
    py("tools.comment_spacing")


@task("Collapse inline-comment gaps to two spaces", secondary=True)
def fix_comment_spacing(v: Vars) -> None:
    py("tools.comment_spacing", "--fix")


@task("Fail if a heading-anchor link points at no real heading")
def anchors(v: Vars) -> None:
    """Fail if a heading-anchor link (file.md#id or #id) points at no real
    heading.
    """
    py("tools.heading_links", "Chapters", *GATE_DOCS)


@task("Fail if a footnote label is defined in more than one chapter")
def footnotes(v: Vars) -> None:
    """Fail if two chapters define the same [^label] footnote. The EPUB and
    PDF concatenate every chapter before pandoc sees them, and pandoc
    keeps a label's first definition, so the second chapter's note is
    silently replaced; the site, one page per chapter, never shows it.
    """
    py("tools.footnote_labels")


@task("Fail if a listing tag # [n] is out of order, "
      "uncited, or cited wrongly")
def listing_tags(v: Vars) -> None:
    """Fail if a listing's # [n] tags do not run 1, 2,
    ..., n, if the prose below a listing (up to the next
    block or heading) leaves a tag uncited, if a `[n]` code
    span names no tag in the listing above it, or if prose
    holds a bare [n] outside a code span. The EPUB and PDF
    concatenate every chapter, so one stray [n]: definition
    would turn every bare [n] into a link.
    """
    py("tools.listing_tags")


@task("Fail if a chapter does not open with its epigraph")
def epigraph(v: Vars) -> None:
    """Fail if a chapter from 02 on does not open with a two-to-four-line
    `>` blockquote directly under its # heading. The site, EPUB, and PDF
    style that blockquote as the chapter's epigraph, and a chapter
    without one builds silently with none.
    """
    py("tools.opening_epigraph")


@task("Fail if a claim the book makes about its own chapters is false")
def self_reference(v: Vars) -> None:
    """Fail if the book says something about its own chapters that those
    chapters disprove: an "appears nowhere else" that does appear, or an
    "earlier chapter" link pointing forward. Both are settled by substring
    search, which is why they gate. The third rule, grounding, gates only
    where a verdict stored by `grounding-triage` says the sentence
    attributes its code names to a chapter that lacks them (SR004); an
    untriaged finding is listed by `self-reference-report` below.
    """
    py("tools.check_self_reference")


@task("Diff quoted ty diagnostics against their listings and the "
      "baseline (accept with `tip quoted-diagnostics-accept`)",
      deps=("extract",))
def quoted_diagnostics(v: Vars) -> None:
    """A quoted ty diagnostic is prose, so a listing edit that shifts a
    quoted line, or a ty upgrade that rewords a message, leaves the quote
    stale with every other gate green. This compares each quote's gutter
    lines with the extracted listing it points at. The dozen quotes the
    book deliberately makes against an edited copy (a line removed, a
    line added) live in tools/data/quoted_diagnostics_baseline.txt, and
    the run prints the delta: NEW fails the gate until the quote is fixed
    or, for a new deliberate edit, accepted. Part of `gate`.
    """
    py("tools.check_quoted_diagnostics", *v.words("ARGS"))


@task("Rewrite tools/data/quoted_diagnostics_baseline.txt from the "
      "current run",
      deps=("extract",), secondary=True)
def quoted_diagnostics_accept(v: Vars) -> None:
    py("tools.check_quoted_diagnostics", "--accept")


@task("Diff prose \"exercise N\" references against the exercise titles "
      "in the baseline (accept with `tip exercise-refs-accept`)")
def exercise_refs(v: Vars) -> None:
    """A sentence that names an exercise by number ("exercise 3 makes this
    concrete") is prose, so inserting or reordering an exercise leaves it
    pointing at the wrong one with every other gate green: the chapter's
    list and its Solutions headings still agree with each other. This
    pairs each reference with the Solutions title under its number and
    compares the pairs with tools/data/exercise_refs_baseline.txt. NEW
    fails the gate: reread the sentence against that title, then fix the
    number or accept the pair. Reads Markdown only. Part of `gate`.
    """
    py("tools.exercise_refs", *v.words("ARGS"))


@task("Rewrite tools/data/exercise_refs_baseline.txt from the current "
      "run",
      secondary=True)
def exercise_refs_accept(v: Vars) -> None:
    py("tools.exercise_refs", "--accept")


@task("Fail if two chapters name two listings the same")
def unique_slugs(v: Vars) -> None:
    """Fail if two chapters give different listings the same filename. Nothing
    else catches this: the two files land in different Examples/ directories,
    so the drift check passes, while a repo search for the name returns two
    unrelated listings and a pytest run can import the wrong one. `gate` runs
    it too, so a new collision fails the build; this target is the standalone
    way to ask the same question while editing.
    """
    py("tools.check_unique_slugs")


@task("Fail if the two copies of the coding-style skill differ")
def skill_copies(v: Vars) -> None:
    """Fail if thinking-in-python-skill.md and
    .claude/skills/thinking-in-python/SKILL.md differ. The repo sets
    core.symlinks = false, so they are duplicate copies, and an edit to
    one leaves the other stale unless someone copies it over. `gate` runs
    it too; this target is the standalone way to ask while editing.
    """
    py("tools.skill_copies")


@task("Fail if a norun.txt or timing.txt pattern matches no listing")
def skip_lists(v: Vars) -> None:
    """Fail on a pattern in tools/data/norun.txt or tools/data/timing.txt that
    matches no file under Examples/ or Solutions/. A renamed or deleted
    listing, or a renumbered chapter, leaves its pattern behind, and a stale
    timing.txt entry is the dangerous one: the listing's wall-clock marker
    stops being a claim, and the gate rewrites its next flip into the chapter
    with everything green. `gate` runs this right after the drift check, so the
    committed trees it reads are known to be current.
    """
    py("tools.check_skip_lists")


@task("Verify each chapter's exercises have matching solutions")
def solutions_numbering(v: Vars) -> None:
    """The one correspondence neither tree's own checks can see: whether the
    `## N.` headings here answer the exercises the chapter asks. Pure prose
    on both sides, so extract_solutions.py (code) and heading_links.py
    (anchors) both look straight past it. It also fails an `exercise_N.py`
    listing whose N is not its heading's number, which a reordering of the
    exercises leaves behind. It also fails a chapter whose `## Exercises`
    section has no link to its own Solutions folder, or links another one.
    Takes chapter numbers to check one, e.g.
    `tip solutions-numbering ARGS=19`.
    """
    py("tools.check_solutions", *v.words("ARGS"))


@task("Insert or correct each chapter's link to its Solutions folder")
def fix_solutions_links(v: Vars) -> None:
    """Add the sentence `Try each exercise before opening its
    [solution](../Solutions/<chapter stem>/).` under each `## Exercises`
    heading that lacks a link to its own Solutions folder, and correct the
    target of a link that names anything else (a chapter rename, or the old
    flat `../Solutions/<stem>.md`, leaves one behind) to the folder form.
    A reworded sentence keeps its wording. Prints the chapters it changed,
    and a second run changes nothing. No gate runs this, since no tool
    rewrites `Chapters/` prose on its own; `tip solutions-numbering` fails
    until it has run. Takes chapter numbers to fix one, e.g.
    `tip fix-solutions-links ARGS=19`.
    """
    py("tools.check_solutions", "--write", *v.words("ARGS"))


@task("Copy each exercise statement into its Solutions heading")
def statements(v: Vars) -> None:
    """Rewrite the block quote under each numbered `## N.` heading in
    Solutions/ from the chapter's exercise statement, so a reader sees the
    question above its answer. The chapter is the source; the quote is
    generated and replaced on every run. `gate` runs this too, twice, so the
    copy self-heals. Takes chapter numbers to rewrite one, e.g.
    `tip statements ARGS=19`.
    """
    py("tools.exercise_statements", "--write", *v.words("ARGS"))


@task("Fold each hinted solution into reveal-one-at-a-time steps")
def steps(v: Vars) -> None:
    """Rewrite the `<details>` ladder under each `## N.` heading in
    Solutions/ whose section carries a `Hint:` paragraph: "Where to look"
    (the hint), "The shape" (each listing with its function bodies
    elided, generated), "Done when" (an authored `Done when:` paragraph
    right after the hint, when there is one), then "Solution" (the rest,
    as authored, closed by a generated self-diagnosis line). GitHub
    and the site render the ladder collapsed, so a reader opens one step
    at a time; `tip hint` prints the same steps at the command line. The
    tags and the shape blocks are generated and replaced on every run,
    and `gate` runs this too, so they self-heal. Takes chapter numbers
    to rewrite one, e.g. `tip steps ARGS=30`.
    """
    py("tools.solution_steps", "--write", *v.words("ARGS"))


@task("Fail if a solution's steps differ from what `tip steps` writes")
def steps_check(v: Vars) -> None:
    """Report each `## N.` section in Solutions/ whose `<details>` ladder
    or generated shape block is missing or stale, and exit nonzero. `tip
    steps` rewrites them. Takes chapter numbers to check one, e.g.
    `tip steps-check ARGS=30`.
    """
    py("tools.solution_steps", *v.words("ARGS"))


@task("Reveal the next step of one solution: CH=30 N=3, ARGS=--reset "
      "or --all")
def hint(v: Vars) -> None:
    """Print the exercise statement and the next unrevealed step of its
    solution: where to look, then the shape of the listing, then the
    solution. Progress is kept in build/hints.json, per chapter and
    exercise, so each run reveals one more step. `ARGS=--reset` forgets
    the progress and `ARGS=--all` prints every step together. An exercise
    with no `Hint:` paragraph has one step, the solution itself.
    """
    py("tools.hint", v.get("CH"), v.get("N"), *v.words("ARGS"))


@task("Fail if a Solutions exercise statement differs from its chapter")
def statements_check(v: Vars) -> None:
    """Report each generated exercise statement in Solutions/ that is
    missing or differs from the chapter's, and exit nonzero. `tip statements`
    rewrites them. Takes chapter numbers to check one, e.g.
    `tip statements-check ARGS=19`.
    """
    py("tools.exercise_statements", *v.words("ARGS"))


@task("Check every design pattern name is written *Capitalized*; `tip "
      "fix-pattern-names` rewrites the unambiguous ones")
def pattern_names(v: Vars) -> None:
    """Every naming of a design pattern is *Capitalized* and italic, on every
    mention, since names like State, Command, and Proxy are ordinary words
    otherwise. The names live in tools/data/pattern_names.txt. In GATE_CHECKS
    since 2026-09-16, once chapter 28's misses were fixed, and run over
    Solutions/ by the gate since 2026-10-06.
    """
    py("tools.pattern_names", *prose_files(v))


@task("Wrap plain pattern names in italics (sentence-start ambiguities "
      "are reported, not rewritten)",
      secondary=True)
def fix_pattern_names(v: Vars) -> None:
    py("tools.pattern_names", "--fix", *prose_files(v))


@task("Fail if a frozen data class after chapter 18 could be @record, "
      "or a @record has an unslotted base")
def records(v: Vars) -> None:
    """From chapter 18's utils/record.py on, a frozen data class is written
    @record. Fails on @dataclass(frozen=True) where every base is slotted,
    and on @record under a base with no __slots__. The deliberate long-form
    listings are in tools/data/record_exceptions.txt; run alone, this also
    fails on an entry there that matches nothing. Covers Chapters/ and
    Solutions/.
    """
    py("tools.record_check")


@task("Fail if chapter 21's coupling_gallery.svg differs from its spec in "
      "tools/coupling_panels.py; `tip fix-coupling-panels` regenerates,"
      " `tip coupling-panels-png` rasterizes to look")
def coupling_panels(v: Vars) -> None:
    """Chapter 21's gallery of six patterns in the coupling notation is
    generated from the `Cell` specs in tools/coupling_panels.py; this fails
    when the committed SVG differs from what the specs draw, or an edge
    misses its box. In `gate` since 2026-09-23. Until 2026-09-29 the same
    file drew a panel at the top of each pattern chapter; the story figures
    in tools/story_figures/ replaced them.
    """
    py("tools.coupling_panels", "--check")


@task("Regenerate chapter 21's coupling_gallery.svg from its spec",
      secondary=True)
def fix_coupling_panels(v: Vars) -> None:
    py("tools.coupling_panels")


@task("Rasterize every resources/images/coupling_*.svg into "
      "build/coupling/ with the EPUB's rasterizer, to check by eye",
      secondary=True)
def coupling_panels_png(v: Vars) -> None:
    """Text that fits in a browser can collide once rasterized, so look at a
    spec edit the way the EPUB will render it. Writes only build/coupling/.
    """
    py("tools.coupling_panels", "--png")


@task("Fail if a story figure differs from its module "
      "in tools/story_figures/ or fails a figure check; "
      "`tip fix-story-figures` regenerates")
def story_figures(v: Vars) -> None:
    """Each pattern chapter's story figure, and several body figures, is
    drawn by a module in tools/story_figures/ (chNN_<name>.py); this
    fails when a committed SVG differs from what its module draws, or when
    a figure fails one of `tip figures`' per-figure checks. ARGS=--only NN
    limits it to one chapter, and ARGS="--png DIR" rasterizes to look.
    In `gate` since 2026-09-29.
    """
    py("tools.story_figures", "--check", *v.words("ARGS"))


@task("Regenerate the story figures from "
      "tools/story_figures/", secondary=True)
def fix_story_figures(v: Vars) -> None:
    py("tools.story_figures", *v.words("ARGS"))


@task("Run every Markdown check the gate enforces (ARGS=--list lists "
      "them); `tip fix-checks` applies the fixable ones")
def checks(v: Vars) -> None:
    """Every Markdown check at once, parsing each file once instead of per
    tool: check_all's whole registry, which is the GATE_CHECKS list the gate
    runs, so a bare `tip checks` answers "will the gate's Markdown checks
    pass?" and `sweep` runs it. The individual targets above still work. Vale
    is `tip prose`, so `tip checks prose` is the whole prose answer.
    """
    py("tools.check_all", *v.words("ARGS"))


@task("Apply every fix those checks can make", secondary=True)
def fix_checks(v: Vars) -> None:
    py("tools.check_all", "--fix")


section("Reports (advisory, no gate)")


@task("Check the book's external URLs for link rot (advisory, needs network)")
def links(v: Vars) -> None:
    """Advisory only, and deliberately not part of `verify` or `ci`: the
    network is flaky and a dead external site should never block a build. Run
    it now and then to catch link rot; heading_links.py covers internal links.
    """
    py("tools.check_links")


@task("Check the book's links to the effect-checker repo against the "
      "local clone (report-only, in no gate)")
def effect_links(v: Vars) -> None:
    """Check each https://github.com/BruceEckel/effect-checker URL in
    Chapters/ and Solutions/ against the local clone of that repo
    (tools/external_repo_links.py), with no network access: a `/blob/main/`
    path must be a file in the clone, and a `#anchor` on a Markdown file
    must be the GitHub slug of one of its headings. The clone is the
    sibling directory `effect-checker` beside this repo; ARGS="--clone
    PATH" names another. Without a clone it prints one line and exits 0.
    It exits 1 on a broken link and is not part of `verify`/`gate`/`ci`.
    """
    py("tools.external_repo_links", *v.words("ARGS"))


@task("Size of the instruction files against Claude Code's 150k limit "
      "(report-only)")
def instruction_size(v: Vars) -> None:
    """Print the size of CLAUDE.md, CLAUDE.local.md, and ~/.claude/CLAUDE.md
    against Claude Code's 150,000-character limit, then the largest `##`
    sections of the root CLAUDE.md. ARGS="--top N" changes the number of
    sections listed. The SessionStart hook in .claude/settings.json runs
    the module with --hook and prints one line when the total passes
    130k. It gates nothing and always exits 0.
    """
    py("tools.instruction_size", *v.words("ARGS"))


@task("List TODO(tag): ... markers left in the book (advisory)")
def todos(v: Vars) -> None:
    """Advisory only, like `links` above: lists `TODO(tag): ...` HTML-comment
    markers left in the Markdown (see tools/list_todos.py), each one an
    example that stays illustrative until something outside the book's
    control changes (a dependency ships a wheel, a build becomes the
    default). Never fails, and is not part of `verify`/`gate`/`ci`.
    """
    py("tools.list_todos")


@task("Ask Gemini whether each fact in the outside-review prompt is still "
      "disputed, and log the answers (MODEL=; ARGS=--dry-run)")
def prompt_facts(v: Vars) -> None:
    """Send the bullets under "Treat these as valid" in
    tools/data/outside_review_prompt.md to Gemini through `agy`, without
    the prompt's framing, and ask whether each statement is true. The
    table shows a verdict per bullet. A "no" row is a bullet the model
    still disputes, so it still earns its place in the prompt. A "yes"
    row is a candidate to drop once a later run agrees. Each run's table
    is appended to tools/data/prompt_facts_runs.md (--save, passed
    here), the tracked log the next run is read against; commit it.

    The default model is gemini-3.8-flash-high, the one whose reviews
    prompted the bullets; MODEL= picks another. ARGS=--raw prints the
    model's reply before the table, and ARGS=--dry-run prints the
    command and the message and calls nothing. It costs tokens, is
    nondeterministic, never joins verify/gate/ci, and refuses to run
    under CI. It needs a signed-in agy; see the outside-review task.
    """
    model = ["--model", v.get("MODEL")] if v.get("MODEL") else []
    py("tools.prompt_facts_probe", "--save", *model, *v.words("ARGS"))


@task("List cross-chapter links whose text makes an unchecked claim")
def claims(v: Vars) -> None:
    """Advisory. heading_links.py proves a cross-chapter link resolves; this
    asks the question it cannot, whether the target says what the link text
    claims. Most links either name the chapter or quote the target heading,
    and neither can drift; what is left is the handful of author-written
    phrases describing what is over there. Run one chapter with ARGS=33.
    """
    py("tools.check_claims", *v.words("ARGS"))


@task("List chapter sections that no exercise practices")
def exercise_coverage(v: Vars) -> None:
    """Advisory. Which `##` sections no exercise practices, per chapter. A
    worklist rather than a gate: a conclusion or a table wants no exercise,
    and the matching is literal, so it under-reports coverage. Confirm a
    reported section by eye. ARGS=18 for one chapter, ARGS=--deep for ###.
    """
    py("tools.exercise_coverage", *v.words("ARGS"))


@task("Report on the index's term file: untracked italic terms, dead "
      "entries, broken cross-references (advisory)")
def index_report(v: Vars) -> None:
    """Advisory, and outside verify, gate, sweep, and ci until the entry
    list settles (INDEXING.md, Decision 5). Lists five things about
    tools/data/index_terms.toml: italic spans in Chapters/ that no entry
    matches (a term the book introduced since the file was last
    edited), entries whose patterns match nothing, `see`, `see_also`,
    and `under` targets that name no entry, entries that differ only by
    case or plural, and entries over eight locators. Always exits 0.
    """
    py("tools.book_index", "--report")


@task("List listing comments added since a git ref (SINCE=ref, default "
      "HEAD; advisory)")
def comment_report(v: Vars) -> None:
    """Advisory. Lists the comments in listings that are new since a git
    ref, for a human to judge: a comment that says what its own line says
    (`class Contact:  # A Contact has a Name and an Address`) comes out,
    and no rule can tell that one from a comment that teaches. Directives,
    `#:` markers, and the file-name line are skipped. SINCE=v0.5.9 for a
    tag or commit (default HEAD, the uncommitted edits); ARGS=--all lists
    every comment in the book.
    """
    py("tools.comment_report", "--since", v.get("SINCE", "HEAD"),
       *v.words("ARGS"))


@task("List grounding findings no verdict has settled yet (advisory)")
def self_reference_report(v: Vars) -> None:
    """Advisory, like `claims`. Adds the grounding rule's findings that have
    no verdict in tools/data/grounding_verdicts.json: a sentence linking to
    a chapter that contains none of the code terms the sentence names.
    `grounding-triage` settles them; an empty list means every finding has
    a verdict.
    """
    py("tools.check_self_reference", "--advisory", *v.words("ARGS"))


# The TypeSafe SDK builds pydantic-core from source on the pinned Python,
# so it stays out of pyproject.toml and joins only the runs that ask
# TypeSafe: grounding-triage, link-support, and edit-patterns.
TYPESAFE = ("uv", "run", "--with", "typesafe-sdk", "python", "-m")


@task("Ask TypeSafe about new grounding findings; the gate reads the "
      "stored verdicts (ARGS=--dry-run, --calibrate)")
def grounding_triage(v: Vars) -> None:
    """Needs TYPESAFE_API_KEY. The grounding rule cannot tell a sentence
    that attributes its code names to the chapter it links (a real error)
    from one that credits that chapter with an idea while the names are
    its own. This asks, once per new finding, and commits the answer to
    tools/data/grounding_verdicts.json. The self-reference gate reads that
    file offline: a misattribution becomes SR004 and fails, an idea drops
    out, and a finding with no verdict stays in `self-reference-report`.
    """
    run([*TYPESAFE, "tools.grounding_triage", *v.words("ARGS")])


@task("Ask TypeSafe whether each anchored link's section covers what "
      "its sentence claims (advisory; ARGS=--report, --all)")
def link_support(v: Vars) -> None:
    """Needs TYPESAFE_API_KEY unless ARGS=--report. Asks about each
    anchored cross-chapter link not yet in
    tools/data/link_support_verdicts.json, then lists the links whose
    section says nothing about, or contradicts, what the sentence credits
    it with. Advisory, like `claims`, which narrows the same question
    without reading.
    """
    run([*TYPESAFE, "tools.link_support", *v.words("ARGS")])


@task("Find the book's sentences with a fault Bruce's rewrites fixed "
      "(advisory; ARGS=--dry-run, --since REF, --from-rules, --report)")
def edit_patterns(v: Vars) -> None:
    """Needs TYPESAFE_API_KEY unless ARGS=--dry-run or --report. Collects
    the sentences the open edit-start pass rewrote (or everything since
    REF), as one before/after diff whoever made each edit, and adds each
    before/after pair to tools/data/edit_pairs.json. A pair with a
    `fault` line there is checked against its own before and after, then
    searched for across Chapters/; the hits go to build/edit_patterns.md.
    A pair without one waits for `/bruce-edit-capture` to name its
    fault. About five minutes per pass, most of it one screening
    question for each of the book's 10,400 sentences.
    """
    run([*TYPESAFE, "tools.edit_patterns", *v.words("ARGS")])


@task("Show every listing line wider than WIDTH=nn (default 60) in the "
      "browser (ARGS=--tsv for rows)",
      defaults={"WIDTH": "60"})
def code_width(v: Vars) -> None:
    """A survey, not a gate: every listing line wider than WIDTH (raw width,
    no pragma exemption), with its Examples/ or Solutions/ path and
    line, its Markdown path and line, its width, and the line itself.
    For sizing questions ("what breaks at 50?"), not for enforcement.
    Writes build/reports/code_width.html and opens it in the browser,
    where a slider re-filters the width live, and stays running (Ctrl+C
    to stop) so a click on a row can open that line in Zed through its
    CLI. ARGS=--tsv prints one tab-separated row per line instead;
    ARGS=--no-open only writes the page.
    """
    py("tools.code_width", "--width", v.get("WIDTH", "60"),
       *v.words("ARGS"), "Chapters", "Solutions")


also("pyright-review", "gate-status", "tools-status")


section("Setup and upgrades")


@task("Check the tools a reader needs (uv, ty, ruff, pytest)")
def tools_check(v: Vars) -> None:
    """What a reader needs for the everyday commands below: uv, plus the
    uv-managed dev tools (ty, ruff, pytest). git is checked too but assumed
    present, since you needed it to get this far.
    """
    py("tools.check_tools")


@task("Check every tool, including pandoc, typst, and vale (site/pdf/prose)")
def tools_check_full(v: Vars) -> None:
    """Adds the tools a book maintainer needs for the rest of `tip help`:
    pandoc (site/local/epub/pdf), typst (pdf), and the standalone vale
    binary (prose).
    """
    py("tools.check_tools", "--full")


@task("Diagnose environment problems (stale uv, locked .venv); read-only")
def doctor(v: Vars) -> None:
    """Read-only: catches a stale uv silently stuck on an old Python
    prerelease, and (Windows) a process running from .venv that would lock it
    on upgrade. Prints the exact fix command instead of applying anything
    itself.
    """
    py("tools.doctor")


@task("Run the harness's own unit tests (tools/tests/)")
def tools_test(v: Vars) -> None:
    """The harness's own unit tests (tools/tests/), covering the shared library
    modules and the pure logic inside the entry points. Distinct from `test`,
    which runs the book's example tests under build/examples/. `gate` runs this
    first: every later step trusts these tools, so a broken one makes the rest
    of the gate's verdict meaningless. The gate skips the suite (all but the
    tests marked `book`) while tools/ is unchanged since it last passed; this
    task always runs all of it, and refreshes that stamp.
    """
    py("tools.tools_tests", "--always", *v.words("PYTEST_N"))


@task("Smoke-test every task; mutating ones run in a disposable "
      "worktree")
def verify_targets(v: Vars) -> None:
    """Runs every other target here and reports which ones fail.
    Read-only/idempotent targets run directly; a target that bakes
    --fix/--write/--add into its recipe (reflow, spell-add, fix-imports,
    fix-listings, fix-comment-periods, fix-comment-caps, fix-comment-spacing,
    and the clean-* targets, which would otherwise wipe the logs below) runs in
    a disposable git worktree instead, so this working tree is never touched.
    tools-upgrade, python-upgrade, serve, and local never run
    (network/environment mutation, or a server that blocks forever); see
    tools/verify_targets.py's docstring. Logs land in build/target_test_logs/.
    """
    py("tools.verify_targets")


@task("Smoke-test every task in the WSL clone, fast-forwarded to this "
      "checkout's master first (LIMIT=40; ARGS=--only gate)")
def verify_targets_wsl(v: Vars) -> None:
    """The same smoke test, run in the WSL clone (~/ThinkingInPython), where
    it takes seven minutes against most of an hour here. Fetches this
    checkout's master into the clone over /mnt/<drive> (no push needed),
    resets the clone's tracked files and fast-forwards it, then runs
    verify-targets there with its output streamed here: the summary and
    each failed target's excerpt come at the end. The clone is for
    running, never for editing: a working-tree edit there is reset, and
    a commit there fails the fast-forward. Refuses to start without wsl
    on PATH; LIMIT= is the whole run's cap in minutes (default 40, the
    measured run times six), and ARGS= goes to verify-targets.
    """
    limit = ["--limit", v.get("LIMIT")] if v.get("LIMIT") else []
    py("tools.verify_targets_wsl", *limit, *v.words("ARGS"))


@task("Report when the dev tools were last upgraded, and whether PyPI has"
      " newer releases")
def tools_status(v: Vars) -> None:
    """When were the dev tools last upgraded, and is an upgrade waiting?
    Compares uv, the locked tools (ty, ruff, pytest, pyright), and the
    libraries the listings import with the latest on PyPI, marking each
    one that is behind. Offline, each reads "latest unknown" and the
    task still exits 0. `tools-upgrade` writes the stamp; `gate` reads
    it and prints one line (nothing more, never a failure, and no
    network) once it is older than tool_stamp.py's threshold. With no
    stamp yet, uv.lock's mtime stands in, so a fresh clone is correctly
    treated as current. When something is behind and a person is at the
    terminal, it asks whether to run `tools-upgrade`, and a yes runs it
    here; a captured or CI run is never asked.
    """
    try:
        py("tools.tool_stamp", "--offer")
    except StepFailed as failed:
        if failed.code != UPGRADE_REQUESTED:
            raise
        invoke("tools-upgrade", v)


@task("List the prose pins of an older `ty` version (ARGS=--write bumps "
      "them)")
def version_pins(v: Vars) -> None:
    """Finds every "`ty` 0.0.N" pin in the chapters, the Solutions,
    CLAUDE.md, and the coding-style skill's two copies, and lists the
    ones that differ from the installed `ty`. Historical lines are listed
    in tools/data/version_pins_keep.txt and never rewritten. `ARGS=--write`
    rewrites the stale pins; run it after the probes in the tool-upgrade
    skill pass, since a bumped pin asserts the claim was re-checked on
    that version. `ARGS=--all` also lists current and kept pins. Reports
    only: it exits 0 with stale pins and 2 on an error.
    """
    py("tools.version_pins", *v.words("ARGS"))


@task("Update uv, the uv-managed dev tools, and (best-effort) global "
      "ty/pandoc/typst/vale")
def tools_upgrade(v: Vars) -> None:
    """Updates uv itself (when it was installed via its standalone installer),
    best-effort upgrades a globally installed `ty` (`uv tool upgrade ty`,
    what bare `ty` on PATH resolves to), then upgrades every uv-managed dev
    tool (ty, ruff, pytest, ...) to the latest version pyproject.toml
    allows, rewriting uv.lock. pandoc, typst, and vale are updated
    best-effort through winget or Homebrew, whichever is on PATH.
    git is left alone. Review `git diff uv.lock` before committing.
    For the pinned Python version itself, use `tip python-upgrade`.

    Ends by stamping the upgrade (so the gate can stop nagging) and running
    `sweep`, which reports every check the new tools broke rather than
    stopping at the first. A failing sweep here means the upgrade landed
    and the book needs fixing, not that the upgrade failed; the stamp is
    written first for that reason. The task then prints the prose pins
    that name an older `ty` version; once the probes in the tool-upgrade
    skill pass, `tip version-pins ARGS=--write` bumps them. Last comes
    `unused-ignores`, after the sweep, since its `ty` run is readable
    only on trees the sweep found clean: a `# type: ignore` the new
    `ty` no longer needs fails it, and that comment comes out along
    with a reread of the prose beside it.
    """
    py("tools.upgrade_tools")
    invoke("tools-check-full", v)
    py("tools.tool_stamp", "--write")
    py("tools.version_pins")
    invoke("sweep", v)
    invoke("unused-ignores", v)


@task("Upgrade the dev Python (latest patch; TO=3.15 to repin a minor),"
      " resync, verify")
def python_upgrade(v: Vars) -> None:
    """Upgrade the development Python and re-check the book against it. `tip
    python-upgrade` pulls the latest patch of the pinned minor (from
    .python-version); `tip python-upgrade TO=3.15` repins to a new minor first
    (rewriting .python-version and the requires-python floor). Both resync the
    venv and run the gate. Run through `uv run --no-project` so the
    orchestrating interpreter is not the venv that `uv sync` rebuilds.
    """
    run(["uv", "run", "--no-project", "python", "-m",
         "tools.upgrade_python", *v.words("TO")])
    invoke("verify", v)


section("Rust examples (rust/, needs cargo)")

# The crates under rust/ that chapter 18's Rust section builds.
CRATES = ["fastcount"]


@task("Sync every crate from the book, then build and run its demo "
      "(needs cargo and rustc)", deps=("rust-sync", "rust-test"))
def rust_all(v: Vars) -> None:
    """Chapter 18's PyO3/maturin crates, kept apart from every other
    task: nothing outside this section enters rust/ or needs a Rust
    toolchain, so `verify`, `gate`, and `ci` work with none installed.
    `uv run` builds each crate through maturin (its pyproject.toml names
    maturin as the build backend) into its own .venv/ under the crate,
    so nothing here touches the repository root's .venv either.
    """


@task("Regenerate each crate's src/lib.rs, stub, and demo.py from Chapters/")
def rust_sync(v: Vars) -> None:
    """Never touches the rest of a crate (Cargo.toml, pyproject.toml,
    .gitignore, .python-version): those are real, hand-maintained
    project files, not generated by this step.
    """
    py("tools.extract_rust", "--write")


@task("Build and install every crate, via maturin, without running "
      "its demo")
def rust_build(v: Vars) -> None:
    """`uv sync` alone builds and installs a crate (via maturin, in
    release mode) without running anything, useful to separate "does it
    compile" from "does the demo pass".
    """
    for crate in CRATES:
        run(["uv", "sync"], cwd=ROOT / "rust" / crate)


@task("Build every crate and run its demo.py against the real extension")
def rust_test(v: Vars) -> None:
    for crate in CRATES:
        run(["uv", "run", "python", "demo.py"], cwd=ROOT / "rust" / crate)


@task("Remove every crate's target/ and .venv/ (does not touch the book)")
def rust_clean(v: Vars) -> None:
    for crate in CRATES:
        remove(f"rust/{crate}/target")
        remove(f"rust/{crate}/.venv")


section("Effects examples (effects/, needs Koka, Flix, scala-cli, Node)")


@task("Sync chapter 44's four programs from the book, fetch what they "
      "need, then build and run each (a missing toolchain is skipped)",
      deps=("effects-sync", "effects-fetch", "effects-test"))
def effects_all(v: Vars) -> None:
    """Chapter 44's greeting program in Koka, Flix, Scala (ZIO), and
    TypeScript (Effect), kept apart from every other task the way the
    rust-* tasks are: nothing outside this section enters effects/ or
    needs any of the four toolchains, so `verify`, `gate`, and `ci`
    work with none installed. The gate's one read is extract_effects in
    check mode, in `check`. Each program is fed the same name on stdin
    and its output compared with effects/expected.txt; the compile step
    is the real test, since the chapter's claims about these listings
    are claims about their signatures. effects/README.md has the setup.
    """


@task("Regenerate the four program files from Chapters/")
def effects_sync(v: Vars) -> None:
    """Never touches the project files beside them (package.json and its
    lockfile, tsconfig.json, project.scala, expected.txt): those are
    real, hand-maintained files, not generated by this step.
    """
    py("tools.extract_effects", "--write")


@task("Download the pinned Flix compiler jar and install the TypeScript "
      "packages (both gitignored, skipped when present)")
def effects_fetch(v: Vars) -> None:
    py("tools.effects_run", "--fetch")


@task("Build and run every program whose toolchain is installed, "
      "comparing its output with effects/expected.txt")
def effects_test(v: Vars) -> None:
    """REQUIRE=1 turns a missing toolchain from a skip into a failure,
    which CI's effects job passes since it installs all four. ONLY=
    limits the run to the named programs (koka, flix, zio, ts). A tool
    not on PATH can be named in the environment: KOKA, FLIX_JAR,
    SCALA_CLI.
    """
    args: list[str] = []
    if v.get("REQUIRE"):
        args.append("--require")
    if v.get("ONLY"):
        args += ["--only", v.get("ONLY")]
    py("tools.effects_run", *args)


@task("Remove the fetched jar and packages and every build directory "
      "under effects/ (does not touch the book)")
def effects_clean(v: Vars) -> None:
    remove("effects/ts/node_modules")
    remove("effects/zio/.scala-build")
    remove("effects/zio/.bsp")
    remove("effects/koka/.koka")
    for file in ("effects/flix/flix.jar", "effects/koka/greet",
                 "effects/koka/greet.exe"):
        print(f"remove {file}")
        (ROOT / file).unlink(missing_ok=True)


section("Cleanup")


@task("Remove all of build/ (clean-examples, -solutions, -site, -epub, "
      "-pdf remove one subdirectory each)")
def clean(v: Vars) -> None:
    """Everything under build/ is derived and gitignored, so wiping it loses
    nothing that a gate or build cannot regenerate. The stamps go too: the
    next `gate-status` reports no passing run and the next `gate` re-checks
    the tools, which is the honest state after a full clean. On Windows a
    shell whose cwd sits inside build/ holds the directory open and the
    rmtree fails silently (ignore_errors); run this from the repo root.
    """
    remove("build")


@task("Remove build/examples/", secondary=True)
def clean_examples(v: Vars) -> None:
    remove("build/examples")


@task("Remove build/solutions/", secondary=True)
def clean_solutions(v: Vars) -> None:
    remove("build/solutions")


@task("Remove build/site/", secondary=True)
def clean_site(v: Vars) -> None:
    remove("build/site")


@task("Remove build/epub/", secondary=True)
def clean_epub(v: Vars) -> None:
    remove("build/epub")


@task("Remove build/pdf/", secondary=True)
def clean_pdf(v: Vars) -> None:
    remove("build/pdf")
