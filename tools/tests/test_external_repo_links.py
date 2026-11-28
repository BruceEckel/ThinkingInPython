"""Tests for tools/external_repo_links.py: links checked against a clone."""
from pathlib import Path
import pytest
from tools.external_repo_links import (
    REPO_URL,
    check,
    find_links,
    github_slug,
    heading_slugs,
    main,
    run,
)

DOC_URL = f"{REPO_URL}/blob/main/docs/effect_tracking.md"

ESSAY = """\
# Effect Tracking

## A Row Inside `Annotated`

```python
# tracked_greeting.py
print("hi")
```

## What the Checker Resolves, and What It Cannot See

## Notes

## Notes
"""


def write(path: Path, text: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


@pytest.fixture
def clone(tmp_path: Path) -> Path:
    root = tmp_path / "effect-checker"
    write(root / "docs" / "effect_tracking.md", ESSAY)
    write(root / "README.md", "# effect-checker\n")
    return root


def test_slug_of_a_plain_heading() -> None:
    assert github_slug("Effect Tracking") == "effect-tracking"


def test_slug_drops_a_code_span_s_backticks() -> None:
    assert github_slug("A Row Inside `Annotated`") == "a-row-inside-annotated"


def test_slug_drops_punctuation() -> None:
    assert (github_slug("What the Checker Resolves, and What It Cannot See")
            == "what-the-checker-resolves-and-what-it-cannot-see")


def test_slug_drops_emphasis_and_an_id_attribute() -> None:
    assert github_slug("*Bold* _step_ {#step}") == "bold-step"


def test_slug_keeps_underscores_inside_code_and_words() -> None:
    assert (github_slug("`__init__` and snake_case")
            == "__init__-and-snake_case")


def test_repeated_heading_gets_a_number(clone: Path) -> None:
    slugs = heading_slugs(clone / "docs" / "effect_tracking.md")
    assert slugs[-2:] == ["notes", "notes-1"]


def test_comment_inside_a_fence_is_not_a_heading(clone: Path) -> None:
    slugs = heading_slugs(clone / "docs" / "effect_tracking.md")
    assert "tracked_greetingpy" not in slugs
    assert slugs == [
        "effect-tracking",
        "a-row-inside-annotated",
        "what-the-checker-resolves-and-what-it-cannot-see",
        "notes",
        "notes-1",
    ]


def test_good_links_pass(clone: Path) -> None:
    assert check(REPO_URL, clone) is None
    assert check(f"{REPO_URL}/", clone) is None
    assert check(DOC_URL, clone) is None
    assert check(f"{DOC_URL}#a-row-inside-annotated", clone) is None
    assert check(f"{DOC_URL}#notes-1", clone) is None


def test_missing_file_is_broken(clone: Path) -> None:
    verdict = check(f"{REPO_URL}/blob/main/docs/x.md", clone)
    assert verdict is not None
    assert verdict.broken
    assert verdict.reason == "no such file docs/x.md in the clone"


def test_missing_anchor_names_the_closest_slugs(clone: Path) -> None:
    verdict = check(f"{DOC_URL}#a-row", clone)
    assert verdict is not None
    assert verdict.broken
    assert verdict.reason == (
        "no heading with the slug 'a-row'; closest: "
        "'a-row-inside-annotated'")


def test_wrong_branch_is_broken(clone: Path) -> None:
    verdict = check(
        f"{REPO_URL}/blob/master/docs/effect_tracking.md", clone)
    assert verdict is not None
    assert verdict.broken
    assert verdict.reason == "branch 'master' is not 'main'"


def test_other_forms_are_unchecked_and_pass(clone: Path) -> None:
    for url in (f"{REPO_URL}/tree/main/docs", f"{REPO_URL}/issues/3"):
        verdict = check(url, clone)
        assert verdict is not None
        assert not verdict.broken
        assert verdict.reason == "unchecked form"


def test_links_are_found_with_their_lines(tmp_path: Path) -> None:
    chapter = write(tmp_path / "44_x.md",
                    f"Intro.\n\nSee [the essay]({DOC_URL}#notes).\n"
                    f"The repo is {REPO_URL}.\n"
                    "Not https://github.com/BruceEckel/effect-checker-old.\n")
    assert [(link.line, link.url) for link in find_links([chapter])] == [
        (3, f"{DOC_URL}#notes"),
        (4, REPO_URL),
    ]


def test_run_reports_a_broken_link(
    tmp_path: Path, clone: Path, capsys: pytest.CaptureFixture[str],
) -> None:
    chapter = write(tmp_path / "44_x.md",
                    f"[good]({DOC_URL}#notes)\n[bad]({DOC_URL}#gone)\n")
    assert run([chapter], clone) == 1
    lines = capsys.readouterr().out.splitlines()
    assert lines[0].startswith(f"{chapter.as_posix()}:2: {DOC_URL}#gone: "
                               "no heading with the slug 'gone'")
    assert lines[1] == (f"2 link(s) to effect-checker checked against "
                        f"{clone}, 1 broken")


def test_run_passes_good_links(
    tmp_path: Path, clone: Path, capsys: pytest.CaptureFixture[str],
) -> None:
    chapter = write(tmp_path / "01_x.md", f"[repo]({REPO_URL})\n")
    assert main([str(chapter), "--clone", str(clone)]) == 0
    assert capsys.readouterr().out.endswith(", 0 broken\n")


def test_absent_clone_skips_the_check(
    tmp_path: Path, capsys: pytest.CaptureFixture[str],
) -> None:
    missing = tmp_path / "nowhere"
    assert main(["--clone", str(missing)]) == 0
    out = capsys.readouterr().out
    assert out.count("\n") == 1
    assert str(missing) in out
    assert "--clone" in out
