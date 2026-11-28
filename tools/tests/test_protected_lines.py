"""Tests for tools/protected_lines.py, with injected blame and commits."""

from pathlib import Path
import pytest
from tools.protected_lines import (
    Commit,
    is_prose,
    load_approved,
    main,
    protected,
    reference_runs,
    runs,
    scan,
)

HAND = "a" * 40
LATE = "b" * 40
OLD = "c" * 40
MERGE = "d" * 40
SESSION = "e" * 40
APPROVED = "61a00578" + "0" * 32

COMMITS = {
    HAND: Commit("2026-10-05", "Edit by hand", False),
    LATE: Commit("2026-10-06", "Session work", True),
    OLD: Commit("2026-08-30", "Before the cut-off", False),
    MERGE: Commit("2026-10-07", "Merge branch 'x'", False),
    SESSION: Commit("2026-10-08", "Assisted", True),
    APPROVED: Commit("2026-11-26", "Framing", True),
}


def fake_info(commit: str) -> Commit:
    return COMMITS[commit]


def blamer(rows: list[tuple[str, str]]):
    def blame(path: str) -> list[tuple[str, str]]:
        return rows
    return blame


def classify(
    rows: list[tuple[str, str]], since: str = "2026-09-01",
) -> dict[tuple[str, int], str]:
    return protected(["f.md"], blame=blamer(rows), info=fake_info,
                     references=[], approved=set(), since=since)


def test_hand_commit_after_cutoff_is_protected() -> None:
    assert classify([(HAND, "Some prose.")]) == {("f.md", 1): "hand aaaaaaaa"}


def test_hand_commit_before_cutoff_is_not() -> None:
    assert classify([(OLD, "Some prose.")]) == {}


def test_since_option_moves_the_cutoff() -> None:
    assert classify([(OLD, "Some prose.")], since="2026-08-01") == {
        ("f.md", 1): "hand cccccccc"}


def test_trailer_commit_is_not_hand() -> None:
    assert classify([(LATE, "Some prose.")]) == {}


def test_merge_subject_is_not_hand() -> None:
    assert classify([(MERGE, "Some prose.")]) == {}


def test_approved_commit_is_protected() -> None:
    found = protected(["f.md"], blame=blamer([(APPROVED, "Prose.")]),
                      info=fake_info, references=[], approved={"61a00578"})
    assert found == {("f.md", 1): "approved 61a00578"}


def test_hand_wins_over_approved() -> None:
    found = protected(["f.md"], blame=blamer([(HAND, "Prose.")]),
                      info=fake_info, references=[], approved={"aaaaaaaa"})
    assert found == {("f.md", 1): "hand aaaaaaaa"}


SEVEN = "The generator keeps its place between calls"


def recorded(line: str, size: int = 7) -> dict[tuple[str, int], str]:
    ref = [("bruce_edit_db.md", f"A rule quotes: {SEVEN}.\nThen more.")]
    return protected(["f.md"], blame=blamer([(SESSION, line)]),
                     info=fake_info, references=ref, approved=set(),
                     run=size)


def test_seven_word_run_is_recorded() -> None:
    assert recorded(f"Yes, {SEVEN}, and more.") == {
        ("f.md", 1): "recorded bruce_edit_db.md"}


def test_six_word_run_is_not_recorded() -> None:
    assert recorded("The generator keeps its place between runs.") == {}


def test_run_option_shortens_the_run() -> None:
    line = "The generator keeps its place between runs."
    assert recorded(line) == {}
    assert recorded(line, 6) == {("f.md", 1): "recorded bruce_edit_db.md"}


def test_reference_wraps_across_lines() -> None:
    found = reference_runs([("x.md", "one two three\nfour five six seven")], 7)
    assert found == {"one two three four five six seven": "x.md"}


def test_runs_are_lowercase_words() -> None:
    assert runs("A B, c-d", 3) == ["a b c", "b c d"]


def test_nonprose_lines_are_skipped() -> None:
    rows = [(HAND, text) for text in [
        "# Heading", "", "> A quote.", "<details>", "![alt](x.svg)",
        "| a | b |", "[^1]: Note.", "```python", "x = 1  # fenced",
        "```", "Prose after."]]
    assert classify(rows) == {("f.md", 11): "hand aaaaaaaa"}


def test_fence_toggles_on_each_marker() -> None:
    rows = [(HAND, t) for t in ["```", "Inside.", "```", "Outside."]]
    assert classify(rows) == {("f.md", 4): "hand aaaaaaaa"}


def test_is_prose() -> None:
    assert is_prose("  Text.", False)
    assert not is_prose("Text.", True)


def test_scan_counts_and_commits() -> None:
    rows = [(HAND, "One."), (HAND, "Two."), (LATE, "Three.")]
    found = scan(["f.md"], blame=blamer(rows), info=fake_info,
                 references=[], approved=set())
    stats = found.files[0]
    assert (stats.prose, stats.hand, stats.approved, stats.recorded) == (
        3, 2, 0, 0)
    assert stats.commits == {HAND: 2}


def test_load_approved_reads_hashes_and_comments(tmp_path: Path) -> None:
    path = tmp_path / "a.txt"
    path.write_text("# note\n61a00578  # why\n\nabcd1234\n", encoding="utf-8")
    assert load_approved(path) == {"61a00578", "abcd1234"}
    assert load_approved(tmp_path / "missing.txt") == set()


def test_shipped_approved_file_has_the_seed() -> None:
    assert "61a00578" in load_approved()


def test_main_prints_lines_summary_and_writes_out(
        tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    md = tmp_path / "ch.md"
    md.write_text("x\n", encoding="utf-8")
    out = tmp_path / "list.txt"
    rows = [(HAND, "Own words."), (LATE, "Assisted words.")]
    status = main([str(md), "--out", str(out)], blame=blamer(rows),
                  info=fake_info, references=[], approved=set())
    assert status == 0
    lines = capsys.readouterr().out.splitlines()
    assert lines[0].endswith(":1: [hand aaaaaaaa] Own words.")
    assert any("2 prose lines, 1 hand, 0 approved, 0 recorded" in ln
               for ln in lines)
    assert any("aaaaaaaa 2026-10-05 Edit by hand" in ln for ln in lines)
    assert out.read_text(encoding="utf-8") == lines[0] + "\n"
