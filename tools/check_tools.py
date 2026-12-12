#!/usr/bin/env python
"""Check that the tools this project needs are actually installed.

Two tiers:

- basic (default): what a reader needs for the everyday commands
  (`tip verify`, `tip test`, `tip ty`, `tip lint`, ...): `uv`
  itself, plus the uv-managed dev tools (`ty`, `ruff`, `pytest`) that
  `uv run` resolves from `uv.lock`. `git` is checked too but marked
  "assumed", since you already needed it to get this far; it never
  fails the check.
- --full: everything above, plus what a book maintainer needs for
  the rest of `tip help`: `pandoc` (`tip site`, `tip local`,
  `tip epub`, `tip pdf`), `typst` (the PDF engine `tip pdf`
  drives pandoc with), the standalone `vale` binary (`tip prose`),
  `gh` (`tip release`), pyright (`tip pyright-review`), and an SVG
  rasterizer (the EPUB's figures, `tip cover`, `coupling-panels-png`).

Each row prints ok, MISSING, or OLD (present but below the version the
builds need, which today is only pandoc), and a failing run ends with the commands
that install what is missing on this machine: one `winget install`
line on Windows, one `brew install` line on macOS or wherever
Homebrew is on PATH, one `sudo apt install` line on a Debian-family
Linux, and a download command for a tool the package manager lacks
(typst and vale on Ubuntu, which packages neither). Exit status is 0
only if every non-assumed tool for the requested tier is present.

The full tier also compares the local pandoc with `PANDOC_VERSION` in
`.github/workflows/ci.yml`, the pandoc CI builds the deployed site
with. The two must match, because `tip preview-check` tests the site
locally and CI no longer does (since 2026-10-24). A mismatch prints a
note asking for the pin to be updated. It is a reminder, so it leaves
the exit status alone: a pandoc upgrade on this machine is fine, as
long as the pin follows it. On Windows it also notes a pandoc
installed per machine, under Program Files, which winget's silent
upgrade cannot replace, and prints the one-time move to a per-user
install (`pandoc_scope_note()`).

Usage:
    python -m tools.check_tools         # basic tier
    python -m tools.check_tools --full  # basic + site/prose tools
"""
import argparse
import os
import platform
import re
import shutil
import sys
from collections.abc import Callable
from dataclasses import dataclass, field

from pathlib import Path

from tools.config import ROOT
from tools.repo import run_capture
from tools.upgrade_tools import PER_USER_FIX

# The package managers a machine can have. `winget` is Windows, `brew`
# is macOS or Linuxbrew, `apt` is the Debian family. A tool with no
# entry for the chosen manager falls back to its `other` command,
# which is a download or a URL.
INSTALL = {
    "winget": "winget install",
    "brew": "brew install",
    "apt": "sudo apt install",
}

_ARCH = platform.machine().lower()
_ARM = _ARCH in ("aarch64", "arm64")
_TYPST_TARGET = ("aarch64" if _ARM else "x86_64") + "-unknown-linux-musl"
_VALE_ASSET = "Linux_arm64" if _ARM else "Linux_64-bit"
_DEB_ARCH = "arm64" if _ARM else "amd64"
_LINUX = sys.platform.startswith("linux")
_WINDOWS = sys.platform == "win32"

# The EPUB build's `--syntax-highlighting` and `--split-level` are
# pandoc 3.x options (Ubuntu 22.04's 2.9 rejects them as unknown), and
# the PDF build's typst engine needs 3.1. Both builds check this floor
# through build_site.check_pandoc(), and the pandoc row here reports a
# pandoc below it as OLD rather than ok.
PANDOC_MINIMUM = (3, 5)

# Ubuntu's apt packages neither typst nor vale, and its pandoc (2.9 on
# 22.04, 3.1 on 24.04) is older than the EPUB and PDF builds need, so on
# a Debian-family machine those three come from their GitHub releases.
# typst's latest release has a fixed asset name; pandoc's and vale's
# carry the version number, so those commands ask the release API for
# the asset's URL.
_TYPST_TARBALL = (
    "curl -L https://github.com/typst/typst/releases/latest/download/"
    f"typst-{_TYPST_TARGET}.tar.xz | tar -xJ -C /tmp && "
    f"sudo install /tmp/typst-{_TYPST_TARGET}/typst /usr/local/bin/")
_VALE_TARBALL = (
    "curl -sL https://api.github.com/repos/errata-ai/vale/releases/latest"
    f" | grep -o 'https://[^\"]*{_VALE_ASSET}.tar.gz' | xargs curl -L"
    " | tar -xz -C /tmp vale && sudo install /tmp/vale /usr/local/bin/")
_PANDOC_DEB = (
    "curl -sL https://api.github.com/repos/jgm/pandoc/releases/latest"
    f" | grep -o 'https://[^\"]*-{_DEB_ARCH}.deb' | head -1"
    " | xargs -I{} curl -L -o /tmp/pandoc.deb {} && sudo dpkg -i /tmp/pandoc.deb")


# The pandoc the CI workflow installs, read from its `env:` block.
CI_WORKFLOW = ROOT / ".github" / "workflows" / "ci.yml"
PANDOC_PIN = re.compile(r'^\s*PANDOC_VERSION:\s*"?([0-9][0-9.]*)"?',
                        re.MULTILINE)


def _by_os(*, linux: str, windows: str | None = None, other: str) -> str:
    """The `other` hint for this machine's operating system."""
    if _LINUX:
        return linux
    if _WINDOWS and windows is not None:
        return windows
    return other


@dataclass(frozen=True)
class Tool:
    """One tool: how to detect it and how to install it per manager.

    `command` prints its version; `alternatives` are other commands
    that satisfy the same need (any SVG rasterizer), tried in turn.
    `packages` maps a manager name to the package the manager installs
    it as; `other` is the command or URL for a machine with none of
    those. `assumed` tools never fail the check.
    """
    name: str
    command: list[str]
    tier: str
    other: str
    packages: dict[str, str] = field(default_factory=dict)
    assumed: bool = False
    alternatives: tuple[list[str], ...] = ()
    minimum: tuple[int, ...] = ()

    def hint(self, manager: str | None) -> str:
        """The one-line install hint printed beside a MISSING row."""
        if manager and manager in self.packages:
            return f"{INSTALL[manager]} {self.packages[manager]}"
        return self.other

    def version(self) -> str | None:
        """The first command that answers, or None when none does."""
        for cmd in (self.command, *self.alternatives):
            line = first_line(cmd)
            if line is not None:
                return line
        return None

    def too_old(self, version_line: str) -> bool:
        """Whether the version in `version_line` is below `minimum`.

        The number is the first word that starts with a digit
        (`pandoc 2.9.2.1`, `typst 0.15.1 (9dfd3a08)`); a line with
        none is not judged.
        """
        if not self.minimum:
            return False
        number = version_number(version_line)
        if number is None:
            return False
        found = tuple(int(n) for n in number.split(".") if n.isdigit())
        return found < self.minimum


TOOLS: list[Tool] = [
    Tool("git", ["git", "--version"], "basic",
         "https://git-scm.com/downloads",
         {"winget": "Git.Git", "brew": "git", "apt": "git"}, assumed=True),
    Tool("uv", ["uv", "--version"], "basic",
         "https://docs.astral.sh/uv/getting-started/installation/",
         {"winget": "astral-sh.uv", "brew": "uv"}),
    Tool("python (via uv)", ["uv", "run", "python", "--version"], "basic",
         "uv sync"),
    Tool("ty (via uv)", ["uv", "run", "ty", "--version"], "basic",
         "uv sync"),
    Tool("ruff (via uv)", ["uv", "run", "ruff", "--version"], "basic",
         "uv sync"),
    Tool("pytest (via uv)", ["uv", "run", "pytest", "--version"], "basic",
         "uv sync"),
    # pyright's Python package downloads its own node, which on Ubuntu
    # fails to start until libatomic1 is installed ("error while loading
    # shared libraries: libatomic.so.1").
    Tool("pyright (via uv)", ["uv", "run", "pyright", "--version"], "full",
         _by_os(linux="uv sync, then sudo apt install libatomic1 if node "
                      "cannot load libatomic.so.1",
                other="uv sync"),
         {"apt": "libatomic1"}),
    Tool("pandoc", ["pandoc", "--version"], "full",
         _by_os(linux=_PANDOC_DEB,
                other="https://pandoc.org/installing.html"),
         {"winget": "JohnMacFarlane.Pandoc", "brew": "pandoc"},
         minimum=PANDOC_MINIMUM),
    Tool("typst", ["typst", "--version"], "full",
         _by_os(linux=_TYPST_TARBALL,
                other="https://github.com/typst/typst/releases"),
         {"winget": "Typst.Typst", "brew": "typst"}),
    Tool("vale", ["vale", "--version"], "full",
         _by_os(linux=_VALE_TARBALL, other="https://vale.sh/docs/install"),
         {"winget": "errata-ai.Vale", "brew": "vale"}),
    Tool("gh", ["gh", "--version"], "full",
         "https://cli.github.com",
         {"winget": "GitHub.cli", "brew": "gh", "apt": "gh"}),
    # Any one of these rasterizes the SVG figures: the EPUB's PNGs,
    # the cover, and coupling-panels-png. resvg is preferred (it is the
    # renderer typst uses, so the EPUB's figures match the PDF's) and
    # on Windows comes from scoop, not winget.
    Tool("svg rasterizer", ["resvg", "--version"], "full",
         _by_os(linux="sudo apt install librsvg2-bin",
                windows="scoop install resvg",
                other="https://github.com/linebender/resvg/releases"),
         {"brew": "resvg", "apt": "librsvg2-bin"},
         alternatives=(["rsvg-convert", "--version"],
                       ["magick", "--version"],
                       ["inkscape", "--version"])),
]


def version_number(version_line: str) -> str | None:
    """The first word of `version_line` that starts with a digit."""
    return next((w for w in version_line.split() if w[:1].isdigit()), None)


def ci_pandoc(workflow: Path = CI_WORKFLOW) -> str | None:
    """The `PANDOC_VERSION` the CI workflow pins, or None."""
    try:
        match = PANDOC_PIN.search(workflow.read_text(encoding="utf-8"))
    except OSError:
        return None
    return match.group(1) if match else None


def pandoc_pin_note(version_line: str, pinned: str | None) -> str | None:
    """A note when the local pandoc differs from the CI pin, else None."""
    local = version_number(version_line)
    if pinned is None or local is None or local == pinned:
        return None
    return (f"note: CI builds the site with pandoc {pinned} "
            f"(PANDOC_VERSION in .github/workflows/ci.yml), and this "
            f"machine has {local}. Set PANDOC_VERSION to {local} so the "
            f"deployed site is the one tip preview-check tests.")


def pandoc_scope_note(exe: str | None,
                      machine_dirs: list[str]) -> str | None:
    """A note when pandoc is installed per machine on Windows, else None.

    A per-machine MSI under Program Files cannot be removed by winget's
    silent upgrade, so every `tip tools-upgrade` fails on it with 1603
    (the 2026-12-11 record in the tool-upgrade skill). The note prints
    the one-time move to a per-user install.
    """
    if exe is None:
        return None
    path = Path(exe).resolve()
    if not any(path.is_relative_to(Path(d)) for d in machine_dirs if d):
        return None
    fix = PER_USER_FIX.format(winget_id="JohnMacFarlane.Pandoc")
    return (f"note: pandoc is installed per machine ({path.parent}), so "
            f"winget cannot upgrade it without administrator rights.\n"
            f"{fix}")


def install_hint(name: str) -> str:
    """The install command for tool `name` on this machine, for a
    tool's own error message to print."""
    tool = next(t for t in TOOLS if t.name == name)
    return tool.hint(package_manager())


def first_line(cmd: list[str]) -> str | None:
    """First line of cmd's output, or None if missing/failed."""
    result = run_capture(cmd, timeout=60, combine_stderr=True)
    if result is None:
        return None
    output, returncode = result
    if returncode != 0:
        return None
    output = output.strip()
    return output.splitlines()[0] if output else ""


def package_manager(which: Callable[[str], object] = shutil.which,
                    platform_name: str = sys.platform) -> str | None:
    """The manager this machine installs with, or None.

    Windows gets winget. Elsewhere Homebrew wins when it is on PATH
    (macOS, or Linuxbrew), then apt on the Debian family.
    """
    if platform_name == "win32":
        return "winget" if which("winget") else None
    if which("brew"):
        return "brew"
    if which("apt-get"):
        return "apt"
    return None


def install_commands(missing: list[Tool],
                     manager: str | None) -> list[str]:
    """The commands that install `missing` on this machine, one per
    line: the manager's packages folded into a single install line,
    then each remaining tool's own command."""
    packaged = [t.packages[manager] for t in missing
                if manager and manager in t.packages]
    lines: list[str] = []
    if packaged and manager:
        lines.append(f"{INSTALL[manager]} {' '.join(packaged)}")
    lines += [t.other for t in missing
              if not (manager and manager in t.packages)]
    return lines


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument(
        "--full", action="store_true",
        help="also check the site/prose tools (pandoc, typst, vale, gh)")
    args = ap.parse_args(argv)

    tiers = {"basic", "full"} if args.full else {"basic"}
    tools = [t for t in TOOLS if t.tier in tiers]
    width = max(len(t.name) for t in tools)
    manager = package_manager()

    missing: list[Tool] = []
    notes: list[str] = []
    for tool in tools:
        version = tool.version()
        if version is not None and tool.name == "pandoc":
            note = pandoc_pin_note(version, ci_pandoc())
            if note:
                notes.append(note)
            if sys.platform == "win32":
                note = pandoc_scope_note(shutil.which("pandoc"), [
                    os.environ.get("ProgramFiles", ""),
                    os.environ.get("ProgramFiles(x86)", "")])
                if note:
                    notes.append(note)
        if version is not None and tool.too_old(version):
            want = ".".join(map(str, tool.minimum))
            print(f"  {tool.name:<{width}}  OLD      {version} "
                  f"(needs {want}): {tool.hint(manager)}")
            missing.append(tool)
        elif version is not None:
            print(f"  {tool.name:<{width}}  ok       {version}")
        else:
            label = "assumed" if tool.assumed else "MISSING"
            print(f"  {tool.name:<{width}}  {label:<7}  {tool.hint(manager)}")
            if not tool.assumed:
                missing.append(tool)

    print()
    for note in notes:
        print(note)
        print()
    if missing:
        print(f"{len(missing)} required tool(s) missing: "
              f"{', '.join(t.name for t in missing)}")
        print("To install them on this machine:")
        for line in install_commands(missing, manager):
            print(f"  {line}")
        return 1
    print("Everything required for this tier is installed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
