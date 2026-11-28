"""Tests for tools/reading_pass.py, with fixtures in tmp_path and
injected git and subprocess functions."""

import json
from collections.abc import Sequence
from pathlib import Path
import pytest
from tools.reading_pass import (
    check_chapter,
    chapter_notes,
    commit_message,
    italic_terms,
    lint,
    main,
    open_passes,
    parse_chapters,
    parse_worklist,
    part_of,
    prompt_text,
    summary_row,
)

PARTS = {"02": ("I", "Foundations"), "11": ("II", "Techniques"),
         "20": ("III", "Patterns"), "A": ("", "Appendices")}
CHAPTER = "Chapters/30_Patterns--Observer.md"
SOLUTIONS = "Solutions/30_Patterns--Observer/README.md"

WORKLIST = """\
Worklist for chapter 30

== Sections above grade 8 (read every sentence in them)
Chapters/30_Patterns--Observer.md: (opening)  (grade 8.4)
Chapters/30_Patterns--Observer.md: Observer and I/O  (grade 8.9)
Solutions/30_Patterns--Observer/README.md: 1. A minimal broadcaster-responder pair  (grade 9.6)

== Long sentences outside those sections (30 words or more): 2
Chapters/30_Patterns--Observer.md:731 (48 words) [The Pythonic Observer]
    Three earlier sections each handle a consequence of that dynamism: the copy in `announce()` guards against a `disconnect()` call during the loop.
Solutions/30_Patterns--Observer/README.md:1035 (33 words) [6. Turning `grid_observer.py` into a flood-fill game]
    `FloodGame` holds one `origin` and one `owned` set, so a two-player version gives each player an origin of their own.

== Long sentences left as written: 1
Chapters/30_Patterns--Observer.md:1848 (32 words) [Exercises]
    3.  Make `Broadcaster.announce()` survive a responder that raises an exception (grade 9.0)
    -> left as written: exercise statement

(2 more long sentences sit inside the sections above.)
"""


# ---- arguments, parts, notes

def test_chapters_take_numbers_padding_and_ranges() -> None:
    assert parse_chapters(["2", "02", "10-12", "7,8"]) == [
        "02", "10", "11", "12", "07", "08"]


def test_chapters_reject_a_word_and_a_falling_range() -> None:
    with pytest.raises(ValueError):
        parse_chapters(["two"])
    with pytest.raises(ValueError):
        parse_chapters(["10-02"])


def test_part_comes_from_parts() -> None:
    assert part_of("01", PARTS) == "intro"
    assert part_of("02", PARTS) == "Foundations"
    assert part_of("19", PARTS) == "Techniques"
    assert part_of("45", PARTS) == "Patterns"


def test_chapter_notes_put_the_part_first() -> None:
    notes = {"Patterns": ["Part."], "30": ["Chapter."], "31": ["Other."]}
    assert chapter_notes("30", notes, PARTS) == ["Part.", "Chapter."]


def test_shipped_notes_file_has_every_part() -> None:
    from tools.build_site import PARTS as REAL
    from tools.reading_pass import load_notes
    notes = load_notes()
    for key, (_, title) in REAL.items():
        if key.isdigit():
            assert title in notes
    assert "intro" in notes and "18" in notes


# ---- prep's parsers

def test_italic_terms_skip_fences_headings_quotes_code_and_bold() -> None:
    text = "\n".join([
        "# A *Heading* term", "> A *quoted* term", "![a *figure*](x.svg)",
        "```python", "x = 1  # *fenced*", "```",
        "The *Observer* pattern, `*code*`, and **bold** text.",
        "Then *Observer* again and *State*."])
    assert italic_terms(text) == ["Observer", "State"]


def test_worklist_parser_reads_sections_and_counts() -> None:
    w = parse_worklist(WORKLIST)
    assert w.sections == [
        (CHAPTER, "(opening)", 8.4), (CHAPTER, "Observer and I/O", 8.9),
        (SOLUTIONS, "1. A minimal broadcaster-responder pair", 9.6)]
    assert (w.outside, w.inside) == (2, 2)


def test_worklist_parser_marks_missing_counts() -> None:
    w = parse_worklist("nothing here\n")
    assert (w.sections, w.outside, w.inside) == ([], -1, -1)


def row(solutions: bool = True) -> dict:
    guard = ["x.md:1: [hand abc] One.", "x.md:2: [recorded db] Two."]
    paths = [CHAPTER, SOLUTIONS] if solutions else [CHAPTER]
    return summary_row("30", paths, WORKLIST, guard, "a NEW hit\nold\n",
                       ["Observer"], [0, 0, 1])


def test_summary_row_counts_kinds_and_new_hits() -> None:
    r = row()
    assert r["protected"] == 2
    assert r["protected_kinds"] == {"hand": 1, "approved": 0, "recorded": 1}
    assert r["prose_new"] == 1 and r["solutions"] == SOLUTIONS


# ---- prompt text

def prompt(direct: bool, passes: Sequence[str] = (), solutions: bool = True
           ) -> str:
    return prompt_text(row(solutions), dir_text="build/rp", notes=["A note."],
                       direct=direct, passes=passes, repo="C:\\repo")


def test_direct_prompt_says_no_page() -> None:
    text = prompt(True)
    assert "asked for the fixes to be made directly, with no page" in text
    assert "commits what stands" in text
    assert "reads every change on a review page" not in text


def test_review_prompt_names_the_page() -> None:
    text = prompt(False)
    assert "The author reads every change on a review page" in text
    assert "directly" not in text


def test_both_modes_keep_the_other_two_points() -> None:
    for direct in (True, False):
        text = prompt(direct)
        assert 'report the pair under "re-keyed"' in text
        assert "`build/rp/changes30.json` even when you change nothing" in text


def test_prompt_with_and_without_solutions() -> None:
    both = prompt(True)
    assert "and its Solutions file." in both and "you edit two files" in both
    assert f"`{CHAPTER}` and `{SOLUTIONS}`. Nothing else." in both
    assert "2 chapter sections and 1 Solutions section above grade 8" in both
    one = prompt(True, solutions=False)
    assert "one file (this chapter has no Solutions file)" in one
    assert "and its Solutions file" not in one


def test_prompt_names_open_passes() -> None:
    none = prompt(True)
    assert "open editing pass" not in none
    assert "Chapter 46" not in none
    assert "belongs to someone else, so leave it alone" in none
    one = prompt(True, ["46"])
    assert "Chapter 46 has an open editing pass by the author" in one
    two = prompt(True, ["31", "46"])
    assert "Chapters 31 and 46 have open editing passes" in two


def test_prompt_carries_notes_terms_and_top_section() -> None:
    text = prompt(True)
    assert "- A note." in text
    assert "`build/rp/terms30.txt` (1 of them)" in text
    assert '"1. A minimal broadcaster-responder pair" in the Solutions file ' \
        "grades 9.6" in text
    assert "(repo `C:\\repo`)" in text


def test_open_passes_reads_tags() -> None:
    def tags(root: Path) -> list[str]:
        return ["edit-start-46", "edit-start-7", "v1.0"]
    assert open_passes(Path("."), tags) == ["07", "46"]


# ---- prep end to end, with a fake runner

def book(root: Path, solutions: bool = True) -> None:
    (root / "Chapters").mkdir()
    (root / "Chapters" / "30_Patterns--Observer.md").write_text(
        "# Observer\n\nThe *Observer* pattern.\n", encoding="utf-8")
    (root / "Chapters" / "46_Effects--X.md").write_text(
        "# X\n\nText.\n", encoding="utf-8")
    if solutions:
        sol = root / "Solutions" / "30_Patterns--Observer"
        sol.mkdir(parents=True)
        (sol / "README.md").write_text("# S\n", encoding="utf-8")


def fake_runner(root: Path, args: Sequence[str]) -> tuple[int, str]:
    if args[0] == "tools.reading_level":
        return 0, WORKLIST
    if args[0] == "tools.protected_lines":
        out = Path(args[args.index("--out") + 1])
        out.write_text("x.md:1: [hand abc] One.\n", encoding="utf-8")
        return 0, ""
    return 0, "prose output\n"


def test_prep_writes_files_and_refuses_an_open_pass(
        tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    book(tmp_path)

    def tags(root: Path) -> list[str]:
        return ["edit-start-46"]
    status = main(["prep", "30", "46", "--dir", "build/rp", "--direct"],
                  root=tmp_path, runner=fake_runner, tags=tags,
                  notes={"Patterns": ["Pattern note."]})
    assert status == 1
    printed = capsys.readouterr().out
    assert "chapter 46: the author has an open editing pass" in printed
    out = tmp_path / "build" / "rp"
    assert (out / "30").is_dir()
    assert (out / "terms30.txt").read_text(encoding="utf-8") == "Observer\n"
    assert not (out / "prompt46.md").exists()
    text = (out / "prompt30.md").read_text(encoding="utf-8")
    assert "- Pattern note." in text and "Chapter 46 has an open" in text
    summary = json.loads((out / "summary.json").read_text(encoding="utf-8"))
    assert [r["ch"] for r in summary] == ["30"]
    assert "`build/rp/prompt30.md`" in (out / "launch.txt").read_text(
        encoding="utf-8")


def test_prep_merges_into_the_summary(tmp_path: Path) -> None:
    book(tmp_path)
    out = tmp_path / "build" / "rp"
    out.mkdir(parents=True)
    (out / "summary.json").write_text(
        json.dumps([{"ch": "05", "chapter": "Chapters/05_X.md",
                     "solutions": None, "sections": [], "outside": 0,
                     "inside": 0, "protected": 0,
                     "protected_kinds": {"hand": 0, "approved": 0,
                                         "recorded": 0},
                     "prose_new": 0, "terms": [], "codes": [0, 0, 0]}]),
        encoding="utf-8")
    status = main(["prep", "30", "--dir", "build/rp"], root=tmp_path,
                  runner=fake_runner, tags=lambda root: [], notes={})
    assert status == 0
    summary = json.loads((out / "summary.json").read_text(encoding="utf-8"))
    assert [r["ch"] for r in summary] == ["05", "30"]


# ---- check

BEFORE = """\
# Observer

The first sentence is long, and it carries two claims at once.
It then goes on.

## Later {#later}

A protected sentence the author wrote.

```python
x = 1
```
"""

AFTER = BEFORE.replace(
    "The first sentence is long, and it carries two claims at once.",
    "The first sentence is long.\nIt carries two claims at once.")


def setup_check(root: Path, after: str, changes: list[dict],
                protected: str = "") -> Path:
    (root / "Chapters").mkdir()
    (root / CHAPTER).write_text(after, encoding="utf-8")
    out = root / "rp"
    out.mkdir()
    (out / "changes30.json").write_text(json.dumps(changes), encoding="utf-8")
    (out / "protected30.txt").write_text(protected, encoding="utf-8")
    return out


def show(root: Path, rev: str, path: str) -> str:
    if (rev, path) == ("base", CHAPTER):
        return BEFORE
    raise LookupError(f"{rev}:{path}")


GOOD = {"file": CHAPTER, "section": "(opening)",
        "before": "The first sentence is long, and it carries two claims "
                  "at once.",
        "after": "The first sentence is long. It carries two claims at once.",
        "why": "Two claims get two sentences.", "repair": "split",
        "checked": "no claim about code"}


def run_check(root: Path, after: str, changes: list[dict],
              protected: str = ""):
    out = setup_check(root, after, changes, protected)
    return check_chapter("30", root=root, out=out, base="base", show=show)


def test_a_record_that_rebuilds_the_file_passes(tmp_path: Path) -> None:
    result = run_check(tmp_path, AFTER, [GOOD])
    assert result.ok, result.report
    assert result.cards[0]["line"] == 3
    assert result.cards[0]["section"] == "(opening)"


def test_a_before_absent_from_the_base(tmp_path: Path) -> None:
    bad = GOOD | {"before": "Words the base never held."}
    result = run_check(tmp_path, AFTER, [bad])
    assert not result.ok
    assert any(line.startswith("!! before not in base") for line in
               result.report)


def test_an_after_absent_from_the_working_file(tmp_path: Path) -> None:
    bad = GOOD | {"after": "Words the file never held."}
    result = run_check(tmp_path, AFTER, [bad])
    assert not result.ok
    assert any("after not in the working file" in line for line in
               result.report)


def test_a_record_that_leaves_out_a_change(tmp_path: Path) -> None:
    after = AFTER.replace("It then goes on.", "It goes on.")
    result = run_check(tmp_path, after, [GOOD])
    assert not result.ok
    assert any("does not rebuild" in line for line in result.report)


def test_a_change_on_a_protected_line(tmp_path: Path) -> None:
    result = run_check(tmp_path, AFTER, [GOOD],
                       f"{CHAPTER}:3: [hand abcd1234] The first sentence\n")
    assert not result.ok
    assert any("PROTECTED ['hand abcd1234']" in line for line in
               result.report)


@pytest.mark.parametrize(("old", "new"), [
    ("## Later {#later}", "## Afterward {#later}"),
    ("```python", "```py"),
])
def test_a_structural_line_changed(tmp_path: Path, old: str, new: str) -> None:
    after = AFTER.replace(old, new)
    change = {"file": CHAPTER, "before": old, "after": new,
              "why": "x", "repair": "word"}
    result = run_check(tmp_path, after, [GOOD, change])
    assert not result.ok
    assert any("a structural line changed" in line for line in result.report)


def test_a_missing_record_is_a_problem(tmp_path: Path) -> None:
    (tmp_path / "Chapters").mkdir()
    (tmp_path / CHAPTER).write_text(BEFORE, encoding="utf-8")
    (tmp_path / "rp").mkdir()
    result = check_chapter("30", root=tmp_path, out=tmp_path / "rp",
                           base="base", show=show)
    assert not result.ok
    assert result.report == ["!! no changes30.json in "
                             f"{(tmp_path / 'rp').as_posix()}"]


def test_a_file_missing_from_the_base_is_a_problem(tmp_path: Path) -> None:
    out = setup_check(tmp_path, AFTER, [GOOD])
    result = check_chapter("30", root=tmp_path, out=out, base="other",
                           show=show)
    assert not result.ok
    assert result.report[0].startswith(f"!! {CHAPTER}: no text at other")


def test_check_main_writes_review_and_stats(
        tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    setup_check(tmp_path, AFTER, [GOOD | {"session": "reworded"}])
    status = main(["check", "30", "--dir", "rp", "--base", "base",
                   "--stats", "--cards"], root=tmp_path, show=show)
    assert status == 0
    printed = capsys.readouterr().out
    assert "chapter 30: 1 changes, OK" in printed
    assert "edits: 1 in 1 chapters (1 in chapters, 0 in Solutions files)" \
        in printed
    assert "by repair: split 1" in printed
    assert "entries the session reworded: 1" in printed
    review = (tmp_path / "rp" / "review30.txt").read_text(encoding="utf-8")
    assert "BEFORE:  The first sentence is long, and it" in review
    cards = json.loads((tmp_path / "rp" / "cards.json").read_text(
        encoding="utf-8"))
    assert cards[0]["id"] == "c30-01"


def test_lint_ignores_a_link_target_and_flags_a_real_dash() -> None:
    assert lint("See [Decorators](14_Techniques--Decorators.md#x).") == []
    assert lint("A `--flag` in code.") == []
    assert lint("A dash -- here.") == ["em-dash"]
    assert lint("A dash \u2014 here.") == ["em-dash"]
    assert lint("It raises the `ValueError`.") == ["raises the <class>"]


# ---- fix

def setup_fix(root: Path, fixes: list[dict], changes: list[dict]) -> Path:
    (root / "Chapters").mkdir()
    (root / CHAPTER).write_text(AFTER, encoding="utf-8")
    out = root / "rp"
    out.mkdir()
    (out / "fixes.json").write_text(json.dumps(fixes), encoding="utf-8")
    (out / "changes30.json").write_text(json.dumps(changes), encoding="utf-8")
    return out


def record(out: Path) -> list[dict]:
    return json.loads((out / "changes30.json").read_text(encoding="utf-8"))


def test_fix_updates_the_entry(tmp_path: Path) -> None:
    fix = {"ch": "30", "path": CHAPTER, "old": "It carries two claims at once.",
           "new": "It carries a second claim.", "note": "Shorter."}
    out = setup_fix(tmp_path, [fix], [GOOD])
    assert main(["fix", "--dir", "rp"], root=tmp_path) == 0
    text = (tmp_path / CHAPTER).read_text(encoding="utf-8")
    assert "It carries a second claim." in text
    entry = record(out)[0]
    assert entry["after"] == "The first sentence is long. It carries a " \
        "second claim."
    assert entry["session"] == "Shorter."
    assert main(["fix", "--dir", "rp"], root=tmp_path) == 0


def test_fix_drops_an_entry_back_at_the_base_wording(tmp_path: Path) -> None:
    fix = {"ch": "30", "path": CHAPTER,
           "old": "The first sentence is long. It carries two claims at once.",
           "new": GOOD["before"], "note": "Put back."}
    out = setup_fix(tmp_path, [fix], [GOOD])
    assert main(["fix", "--dir", "rp"], root=tmp_path) == 0
    assert record(out) == []


def test_fix_appends_a_session_entry(tmp_path: Path) -> None:
    fix = {"ch": "30", "path": CHAPTER, "old": "It then goes on.",
           "new": "It goes on.", "before": "It then goes on.",
           "note": "Cut a word."}
    out = setup_fix(tmp_path, [fix], [GOOD])
    assert main(["fix", "--dir", "rp"], root=tmp_path) == 0
    added = record(out)[1]
    assert (added["before"], added["after"], added["session"]) == (
        "It then goes on.", "It goes on.", "Cut a word.")


def test_fix_fails_on_absent_text(
        tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    fix = {"ch": "30", "path": CHAPTER, "old": "No such words.",
           "new": "Other words."}
    setup_fix(tmp_path, [fix], [GOOD])
    assert main(["fix", "--dir", "rp"], root=tmp_path) == 1
    assert "FAIL  30: old text not found" in capsys.readouterr().out


# ---- commit

CHANGES = [
    GOOD,
    GOOD | {"file": SOLUTIONS, "section": "2. Two views",
            "why": "The pointer had two candidates."},
    GOOD | {"section": ""},
]


def test_commit_message_title_bullets_and_trailer() -> None:
    text = commit_message("30", CHANGES, model="Claude Opus 5.5")
    lines = text.splitlines()
    assert lines[0] == "Chapter 30: three passages from the reading-level pass"
    assert "A prose-clarity-opus agent read the chapter's worklist" in text
    assert "The changes: two in the chapter and one in its Solutions file." \
        in " ".join(text.split())
    assert "- (opening): Two claims get two sentences." in lines
    assert "- Solutions, 2. Two views: The pointer had two candidates." in lines
    assert lines[-1] == "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"


def test_commit_message_one_passage_and_a_custom_lead() -> None:
    text = commit_message("07", [GOOD], model="M",
                          lead="Bruce asked\nfor this pass.\n")
    assert text.startswith("Chapter 07: one passage from the reading-level")
    assert "Bruce asked for this pass. The changes: one in the chapter." in text
    assert "prose-clarity-opus" not in text


def test_commit_main_writes_messages_and_commits_on_request(
        tmp_path: Path) -> None:
    out = tmp_path / "rp"
    out.mkdir()
    (out / "summary.json").write_text(json.dumps([
        {"ch": "30", "chapter": CHAPTER, "solutions": SOLUTIONS},
        {"ch": "31", "chapter": "Chapters/31_X.md", "solutions": None}]),
        encoding="utf-8")
    (out / "changes30.json").write_text(json.dumps(CHANGES), encoding="utf-8")
    (out / "changes31.json").write_text("[]", encoding="utf-8")
    calls: list[list[str]] = []

    def changed(root: Path, path: str) -> bool:
        return path in (CHAPTER, SOLUTIONS)

    def git(root: Path, args: Sequence[str]) -> None:
        calls.append(list(args))
    assert main(["commit", "--dir", "rp", "--model", "M"], root=tmp_path,
                changed=changed, git=git) == 0
    assert (out / "commit30.txt").exists() and not (out / "commit31.txt").exists()
    assert calls == []
    assert main(["commit", "30", "--dir", "rp", "--model", "M", "--commit"],
                root=tmp_path, changed=changed, git=git) == 0
    assert calls[0] == ["add", "--", CHAPTER, SOLUTIONS]
    assert calls[1][:3] == ["commit", "-q", "-F"]
    assert calls[1][-3:] == ["--", CHAPTER, SOLUTIONS]
