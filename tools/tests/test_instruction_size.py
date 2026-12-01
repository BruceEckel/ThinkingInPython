"""Tests for tools/instruction_size.py."""

from pathlib import Path

import pytest

from tools import instruction_size as ins
from tools.instruction_size import (
    Section, instruction_files, k, main, notice, report, sections)

TEXT = (
    "Intro line\n"
    "\n"
    "## First\n"
    "body one\n"
    "## Second\n"
    "body two\n"
    "more\n"
    "## Third\n"
    "end\n"
)


def test_sections_split_and_sizes() -> None:
    found = sections(TEXT)
    assert [s.title for s in found] == [
        "(preamble)", "First", "Second", "Third"]
    assert [s.line for s in found] == [1, 3, 5, 8]
    assert [s.chars for s in found] == [12, 18, 24, 13]
    assert sum(s.chars for s in found) == len(TEXT)


def test_sections_ignore_fenced_heading() -> None:
    text = "## A\n```\n## not a heading\n```\ntail\n~~~\n## also not\n~~~\n"
    found = sections(text)
    assert [s.title for s in found] == ["A"]
    assert found[0].chars == len(text)


def test_sections_no_preamble() -> None:
    found = sections("## Only\nbody\n")
    assert [s.title for s in found] == ["Only"]
    assert found[0].line == 1


def test_sections_level_three_is_not_a_section() -> None:
    found = sections("## A\n### B\ntext\n")
    assert [s.title for s in found] == ["A"]


def test_sections_without_trailing_newline() -> None:
    text = "## A\nbody"
    assert sum(s.chars for s in sections(text)) == len(text)


def make(tmp_path: Path, local: bool = False) -> tuple[Path, Path]:
    root = tmp_path / "repo"
    home = tmp_path / "home"
    (home / ".claude").mkdir(parents=True)
    root.mkdir()
    (root / "CLAUDE.md").write_text("## A\nbody\n", encoding="utf-8")
    (home / ".claude" / "CLAUDE.md").write_text("global\n", encoding="utf-8")
    if local:
        (root / "CLAUDE.local.md").write_text("mine\n", encoding="utf-8")
    return root, home


def test_instruction_files_order(tmp_path: Path) -> None:
    root, home = make(tmp_path)
    files = instruction_files(root, home)
    assert files == [
        ("CLAUDE.md", root / "CLAUDE.md"),
        ("~/.claude/CLAUDE.md", home / ".claude" / "CLAUDE.md"),
    ]


def test_instruction_files_missing_left_out(tmp_path: Path) -> None:
    root, home = make(tmp_path)
    (root / "CLAUDE.md").unlink()
    assert [n for n, _ in instruction_files(root, home)] == [
        "~/.claude/CLAUDE.md"]


def test_instruction_files_local_included(tmp_path: Path) -> None:
    root, home = make(tmp_path, local=True)
    assert [n for n, _ in instruction_files(root, home)] == [
        "CLAUDE.md", "CLAUDE.local.md", "~/.claude/CLAUDE.md"]


def test_k() -> None:
    assert k(61_800) == "61.8k"


SIZES = [("CLAUDE.md", 85_000), ("~/.claude/CLAUDE.md", 46_200)]
LARGEST = Section("Traps (learned the hard way)", 633, 21_000)


def test_notice_quiet_at_and_below_threshold() -> None:
    assert notice([("CLAUDE.md", 130_000)], LARGEST) == ""
    assert notice([("CLAUDE.md", 10)], LARGEST) == ""


def test_notice_one_line_above_threshold() -> None:
    line = notice(SIZES, LARGEST)
    assert "\n" not in line
    assert line == (
        "Instruction files total 131.2k of Claude Code's 150.0k "
        "characters (CLAUDE.md 85.0k, ~/.claude/CLAUDE.md 46.2k). "
        'The largest section of CLAUDE.md is "Traps (learned the hard '
        'way)" at 21.0k. Move a record into a file a task reads on '
        "request, such as tools/PROSE_CHECKS.md or a skill. "
        'Run "uv run tip instruction-size" for the sections.')


def test_notice_without_largest() -> None:
    line = notice(SIZES, None)
    assert "largest section" not in line
    assert "131.2k" in line


def test_report_headroom() -> None:
    text = report([("CLAUDE.md", 108_000)], [LARGEST])
    assert "total, 72% of the limit, 42.0k of headroom" in text
    assert "line 633  Traps (learned the hard way)" in text


def test_report_over_limit() -> None:
    text = report([("CLAUDE.md", 153_200)], [])
    assert "total, 102% of the limit, 3.2k over" in text


def test_main_hook_missing_files(
        tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
        capsys: pytest.CaptureFixture[str]) -> None:
    monkeypatch.setattr(ins, "ROOT", tmp_path / "none")
    monkeypatch.setattr(Path, "home", lambda: tmp_path / "nohome")
    assert main(["--hook"]) == 0
    assert capsys.readouterr().out == ""


def test_main_hook_under_threshold(
        tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
        capsys: pytest.CaptureFixture[str]) -> None:
    root, home = make(tmp_path)
    monkeypatch.setattr(ins, "ROOT", root)
    monkeypatch.setattr(Path, "home", lambda: home)
    assert main(["--hook"]) == 0
    assert capsys.readouterr().out == ""


def test_main_hook_over_threshold(
        tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
        capsys: pytest.CaptureFixture[str]) -> None:
    root, home = make(tmp_path)
    (root / "CLAUDE.md").write_text(
        "## Big\n" + "x" * 140_000 + "\n", encoding="utf-8")
    monkeypatch.setattr(ins, "ROOT", root)
    monkeypatch.setattr(Path, "home", lambda: home)
    assert main(["--hook"]) == 0
    out = capsys.readouterr().out
    assert out.count("\n") == 1
    assert '"Big"' in out


def test_main_hook_swallows_errors(
        tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
        capsys: pytest.CaptureFixture[str]) -> None:
    root, home = make(tmp_path)
    (root / "CLAUDE.md").write_bytes(b"\xff\xfe\x00bad")
    monkeypatch.setattr(ins, "ROOT", root)
    monkeypatch.setattr(Path, "home", lambda: home)
    assert main(["--hook"]) == 0
    assert capsys.readouterr().out == ""


def test_main_full_report(
        tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
        capsys: pytest.CaptureFixture[str]) -> None:
    root, home = make(tmp_path)
    monkeypatch.setattr(ins, "ROOT", root)
    monkeypatch.setattr(Path, "home", lambda: home)
    assert main([]) == 0
    out = capsys.readouterr().out
    assert "Instruction files against" in out
    assert "Largest sections of CLAUDE.md:" in out
