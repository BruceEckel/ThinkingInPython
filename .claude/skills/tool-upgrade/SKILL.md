---
name: tool-upgrade
description: >-
  Procedure and history for a ty, ruff, pyright, or Stateless upgrade in this repo: what breaks in both directions, the version-pinned probes to re-run, the quoted-diagnostic sweep, and reading the pyright delta. Use after tip tools-upgrade or a Stateless bump, or when running tip pyright-review.
---

# Tool and library upgrades

Moved from `CLAUDE.md`, which keeps the rule that you never start an upgrade yourself.

- **A `ty` upgrade is a book-wide event, not a tooling detail.** Both
  directions bite. New narrowing power turns a once-necessary `cast()`
  or `# type: ignore` into a `redundant-cast`/`unused-type-ignore-comment`
  warning that fails the gate, and lost inference turns working listings
  into errors. The 0.0.58 to 0.0.63 upgrade did all of these at once:
  literal narrowing (ch35 + solutions), `frozendict` support arriving
  (two of ch03's three ignores went unused), `filter(lambda ...)` no
  longer narrowing its element type (ch16's `map`/`filter` listings broke),
  and higher-order union subtraction starting to work (the caveat that
  invalidated has since been removed from the text). The 0.0.70 to 0.0.75
  upgrade added two more shapes: a new `missing-slot` check that misfires
  on typeshed's `weakref.finalize` (its writable `atexit` property is
  modeled as a plain attribute absent from `__slots__`; ch10's
  `finalize_trap.py` carries the `# type: ignore`), and dict keys inferred
  as literal class objects no longer accepting a `type(e)` lookup (fixed
  by annotating the dict explicitly, `Final[dict[type[Expr], int]]`, in
  Solutions ch34). After `tip tools-upgrade`, run
  `uv run ty check build/examples` **and** `uv run ty check build/solutions`
  before assuming the first failure is the only one: `tip verify` stops
  at the first failing gate, and `solutions-gate` runs first, as `gate`'s
  prerequisite.
  The other direction has its own report since 2026-10-30:
  `tip unused-ignores` runs `ty check` over both trees with
  `--error unused-ignore-comment`, a rule that is off by default, so
  the gate's `ty` step never sees an ignore that a new release made
  unnecessary. It exits nonzero on any hit and `tip tools-upgrade`
  ends with it, after the sweep. A hit is a `# type: ignore` to delete
  and a paragraph to reread, since the prose beside an ignore names
  the diagnostic it suppresses, and the release that retired the
  ignore made that sentence false. The upgrades before that day never
  ran the check; the first run, on 0.0.95, found none of the 90
  ignores unused.
  The 0.0.75 to 0.0.77 upgrade (2026-09-02, alongside Python 3.15.0b3 to
  3.15.0rc2) was the first with **no fallout at all**: `tip sweep` green
  on both trees, no marker or reflow drift, and all four version-pinned
  claims below re-probed unchanged. Record the quiet ones too, so the
  next upgrade knows what a clean one looks like.
  The 0.0.78 to 0.0.80 upgrade (2026-09-14) had one gate failure and one
  prose casualty. The gate: typeshed's `weakref.finalize` no longer
  draws `missing-slot`, so ch10 `finalize_trap.py`'s `# type: ignore`
  became an `unused-type-ignore-comment` warning and was removed. The
  prose: nested handler expressions now infer precisely
  (`handle(scripted)(handle(capture)(greet))` reveals
  `() -> Generator[Never, Any, None]`, the same as the named form, and
  a `Need` left unsupplied stays named through `catch_all()` so `run()`
  rejects it), which emptied ch47's "The type checker can give up
  quietly" section; it was rewritten in present tense as "The type
  checker decides what survives handling" around the one asymmetry
  left (below). All 32 quoted diagnostics re-verified; one pre-existing
  off-by-one in Solutions ch40 was fixed. Two probes were wrong before
  they were right: a module-level `feed: Feed = Wire()` is narrowed to
  `Wire`, so `supply(feed, ...)` subtracts `Need[Wire]`, not
  `Need[Feed]`, and the "lost subtraction" that showed was an artifact.
  Probe `supply()` inside a function whose parameters carry the
  Protocol types, as the chapter's `outcome()` does, or through
  `as_type()`.
  The 0.0.80 to 0.0.81 upgrade (2026-09-16, with ruff 0.16.7 to
  0.16.8) was a quiet one: `tip sweep` green on both trees, the
  pyright delta empty, all six version-pinned claims re-probed
  unchanged, and all 40 quoted diagnostics matching. The quote recheck
  ran as one `verify-claims-opus` agent (about 130k tokens, seven minutes),
  and reading that closely it found two stale Solutions passages no
  upgrade caused: Solutions 46 naming line 28 under a quote that points
  at line 29, and Solutions 17 showing a `try`/`except` the listing had
  long since replaced with `with expected(TypeError):` (then named `ignore`).
  The 0.0.81 to 0.0.82 upgrade (2026-09-17) had one gate failure, and
  it retired a claim. 0.0.82 reports instantiating an abstract class
  (`error[call-non-callable]: Cannot instantiate abstract class`),
  directly or through a subclass that leaves an abstract method out.
  The gate: ch25 `proxy_interface.py`'s `Proxy(Partial())` now carries
  a `# type: ignore`, with a sentence saying the checker reports it
  before the runtime refuses it. The claim: Solutions 24 exercise 4
  said `ty` had no such rule and named Pyright and mypy as the
  checkers that report it; it now says the type checker reports the
  construction. Chapter 17's "`@abstractmethod` makes the checker
  report an abstract instantiation" became true of `ty` that day. The
  pyright delta was one GONE, the same line, because pyright honors
  the `# type: ignore` too. The five remaining pinned claims and the
  `record(cls)` gap re-probed unchanged, and all 40 quoted diagnostics
  matched (two `verify-claims-opus` agents, about 80k and 130k tokens).
  The 0.0.84 to 0.0.86 upgrade (2026-10-11, the day Python 3.15.0 final
  replaced rc2, with ruff 0.16.9 to 0.17.0, numpy 2.5.3 to 2.5.4,
  hypothesis 6.168.3 to 6.169.0, and uv 0.12.20 to 0.13.0) had no gate
  failure and one prose casualty. Python first, alone: `tip
  python-upgrade` needed the new uv to see the 3.15.0 download, and the
  whole-book verify was green with no marker or reflow drift; chapter
  10's shutdown transcript and the small-int cache note re-verified.
  Then `tip tools-upgrade`: `tip sweep` green, the pyright delta empty,
  all 43 quoted diagnostics matching (one `verify-claims-opus` agent,
  about 130k tokens, four minutes), and the "Python 3.15 is under
  development" warning gone. The new noise: typeshed deprecates the
  `Iterator` overload of `contextmanager`, so every `@contextmanager`
  generator annotated `-> Iterator[T]` drew `warning[deprecated]` (17
  listings in chapters 15 and 47 and their Solutions); a warning does
  not fail the gate, and the fix was `-> Generator[T]` and
  `-> AsyncGenerator[T]` throughout (PEP 696 defaults make the one-
  argument form valid). The casualty: chapter 09's "`ty` enforces less
  than the declaration states" paragraph. 0.0.86 reports a subclass's
  `sides = "four"` under a base `sides: ClassVar[int]` as
  `invalid-assignment`, and a redeclared `sides: ClassVar[str]` as
  `invalid-attribute-override`; it still accepts a narrowing
  `sides: ClassVar[bool] = True`, which Pyright rejects, and still
  needs no value from a subclass. The paragraph now states those two
  gaps. The other six pinned claims and the `record(cls)` gap re-probed
  unchanged (one `verify-claims-opus` agent, about 90k tokens). Two
  traps from the run: the probing agent's cleanup, `find build -name
  'probe_*.py' -delete`, also removed 46 older scratch files under
  `build/claims-scratch/` (gitignored, so harmless, but delete by
  listed path); and a Python `write_text()` on Windows turns `\n` into
  CRLF, so a script that rewrites Markdown passes `newline="\n"` or
  `tip fix-eol` runs before the commit. winget's pandoc step failed to
  uninstall 3.11 (exit 1603), so pandoc stays at 3.11 with 3.12.1
  available; typst 0.15.1 and vale 3.24.0 were current.
  The 0.0.86 to 0.0.87 upgrade (2026-10-13, with hypothesis 6.169.0
  to 6.169.1; ruff, pyright, uv, and the libraries unchanged) had no
  gate failure and one prose casualty, the same chapter 09 paragraph
  as the upgrade before. `tip sweep` green on both trees; the pyright
  delta was three GONE lines in Solutions 31 `exercise_9.py`, caused by
  that day's typed-rules rewrite of the listing rather than the
  upgrade (pyright had not moved), and accepted. 0.0.87 adds
  `invalid-mutable-override`: a subclass's `sides: ClassVar[bool] =
  True` under a base `sides: ClassVar[int]` is now rejected, so the
  narrowing gap closed and chapter 09's "Two mistakes pass the checker"
  became "One mistake", the missing value; the Pyright contrast and
  the issue 2158 pointer (still open that day, its title is the
  general LSP rule) came out. The other nine probes held (one
  `verify-claims-opus` agent, about 80k tokens, two minutes) and all
  43 quoted diagnostics matched (one agent, about 130k tokens, four
  minutes; it also ran every probe under `uv tool run --from
  ty==0.0.86 ty check` and found the two versions print the same, a
  faster answer to "did the upgrade move a quote" than reading each
  one). Trap: `tip pyright-review` re-extracts both build trees, so
  running it while a probe agent works deletes the agent's scratch
  files mid-run; run it before launching the agents.
  The 0.0.89 to 0.0.90 upgrade (2026-10-22, with Python 3.15.0rc2 to
  3.15.1, uv 0.12.18 to 0.13.5, and hypothesis 6.170.1 to 6.170.5;
  ruff, pyright, and the other libraries unchanged) was a quiet one.
  `ty` had already moved 0.0.87 to 0.0.89 on 2026-10-17 through a bare
  "Update uv.lock" commit with no pin sweep, so the whole-book review
  of 2026-10-21 re-probed every pinned claim on 0.0.89 first. Then, in
  order: `uv self update` alone, because the old uv could not see the
  3.15.1 download; `tip python-upgrade`, whole-book verify green with
  no marker or reflow drift; `tip tools-upgrade`, `tip sweep` green on
  both trees; `tip pyright-review` with one NEW, chapter 03's
  `chain_map.py`, where pyright infers `dict[str, int]` for
  `user = {"zoom": 125}` and rejects `user["theme"] = "dark"` while
  `ty` accepts it (accepted; the chapter makes no checker claim
  there); `tip quoted-diagnostics-probe` 42 of 42 MATCH; and all ten
  pinned probes HOLD, including `record(cls)` still mistyped (one
  report-only Opus agent, about 90k tokens, 70 seconds). Then
  `tip version-pins ARGS=--write`. winget's pandoc step failed to
  uninstall again (exit 1603), so pandoc stays where it was.
  The 0.0.90 to 0.0.91 upgrade (2026-10-22 again, that afternoon on the
  Windows machine, with ruff 0.17.1 to 0.17.2 and hypothesis 6.170.5 to
  6.170.8) was quiet too. The morning's run happened in another clone,
  so this machine pulled the lockfile with uv still at 0.13.1 and its
  managed Python still at 3.15.0: a pull moves `uv.lock`, never uv or
  the interpreter, so each machine runs `uv self update` and
  `tip python-upgrade` on its own. The trigger was `tip` itself failing
  with "did not find executable at 'C:\Python\python.exe'": the tool
  environment `uv tool install` builds keeps the interpreter it was
  built on, and a python.org install that the new Python install manager
  replaced had taken that interpreter away. `uv tool install --reinstall`
  fails on such an environment, because it queries the old interpreter
  first; `uv tool uninstall thinking-in-python`, then `uv tool install
  --managed-python --python 3.15 -e .`, rebuilt it on uv's managed
  Python. Then `tip python-upgrade` (verify green, no drift) and
  `tip tools-upgrade` (`tip sweep` green, pandoc 3.12.1 and typst and
  vale current); `tip check output-check` clean; the pyright delta
  empty; `tip quoted-diagnostics-probe` 42 of 42 MATCH; and all 13
  probes and the 7 pinned sentences HOLD, each byte-identical under
  0.0.90 and 0.0.91 (one report-only Opus agent, about 90k tokens, under
  two minutes).
  The 0.0.91 to 0.0.95 upgrade (2026-10-30, with Python 3.15.1 to
  3.15.2, uv 0.13.5 to 0.13.6, ruff 0.17.2 to 0.17.3, pytest 9.1.1 to
  9.2.0, hypothesis 6.170.8 to 6.170.14, time-machine 3.5.1 to 3.6.0,
  numba 0.68.0 to 0.68.1; pyright, Stateless, and numpy unchanged) was
  quiet across four `ty` releases. In order: `uv self update` (the old
  uv could not see 3.15.2), `tip python-upgrade`, then a second verify
  under `TIP_FULL=1`, because the first one refreshed no markers: the
  stamp digest covered `uv.lock` and `.python-version` and a patch
  upgrade changes neither, so `skip_stamps.marker_context()` hashes
  `sys.version` since that day. Then `tip tools-upgrade` with `tip
  sweep` green on both trees, `tip check output-check` clean, the
  pyright delta one renamed message (chapter 17's `events.py` now says
  `Hour` where it said `int`, from the alias added 2026-10-28, not
  from pyright, which did not move; accepted), `tip
  quoted-diagnostics-probe` 43 of 43 MATCH, no `ty` warnings in either
  tree, and all 13 probes HOLD, byte-identical under 0.0.91 and 0.0.95
  (one report-only Opus agent, about 105k tokens, two and a half
  minutes; its brief is the shape to reuse, in
  `build/upgrade-2026-10-30/PROBES.md` while that directory lasts: one
  numbered probe per pinned claim, both versions through `uv tool run
  --from ty==OLD`, scratch files deleted by listed path). Then `tip
  version-pins ARGS=--write` bumped the ten pins. winget's pandoc
  uninstall failed with 1603 for the third time, so pandoc stays at
  3.12.1 with 3.13 available; vale moved to 3.25.1. The small-int
  cache still reaches 1024 on 3.15.2. Then, on Bruce's "check to see
  if there are any things we can improve with the new ty", a second
  pass the earlier upgrades never made: `uv run ty check build/examples
  --warn unused-ignore-comment` (and `build/solutions`; the printed
  rule name is `unused-type-ignore-comment`, so grep for that; the
  run is `tip unused-ignores` and the last step of `tools-upgrade`
  since that evening) found
  none of the 90 `# type: ignore` lines unused; `redundant-cast` is on
  by default and was silent, and the three `typing.cast()` calls each
  convert an `object` or a `Callable` the next line needs. The four
  changelogs (0.0.92 to 0.0.95) add no rule and change no default:
  narrowing fixes for `match` captures, enum comparisons, and
  `LiteralString`, ParamSpec and TypeVarTuple inference, Django
  support, a preview `baseline` setting, SARIF output. Four
  report-only Opus agents (about 125k tokens and three and a half
  minutes each) then read the 107 unpinned prose lines that say what
  `ty` cannot do, misses, or accepts (`grep -rn -i '`ty` \(does
  not\|cannot\|misses\|accepts\|has no\|reports nothing\|still\)\|the
  type checker \(does not\|cannot\|...\)' Chapters Solutions`), probed
  each under both versions, and found every one still true, and the
  prose beside each of the 70 ignores in those chapters still names
  the diagnostic it suppresses. One imprecision surfaced that no
  version caused: Solutions 12 exercise 8 passes three values through
  one loop, so the suppressed report names `True` beside the two
  values the checker rejects; a sentence now says so. That pass is
  the shape to repeat when a `ty` release adds a rule or a narrowing
  change, since the gate cannot see a "cannot see" sentence turn false.
  The 0.0.95 to 0.0.101 upgrade (2026-11-11, with ruff 0.17.3 to
  0.17.4 and hypothesis 6.170.14 to 6.170.15; Python, uv, pyright,
  and the other libraries unchanged) was the first to rename rules,
  and it had two gate failures and one prose casualty. The renames,
  found by diffing the `# name` headings of `ty explain rule` under
  both versions (`uv tool run --from ty==OLD ty explain rule`):
  `unresolved-attribute` is `missing-attribute`, or
  `missing-union-attribute` when some members of a union have the
  attribute and others lack it (`X | None`, `int | str`,
  `Result[A, E]`); `invalid-method-override` is
  `incompatible-method-override`, or
  `lost-keyword-for-regular-parameter` (new headline, "Override of
  method `op` disallows keyword arguments allowed by the method on
  the base class") when the override renames a keyword-capable
  parameter or makes it positional-only; `invalid-attribute-override`
  and `invalid-mutable-override` are `incompatible-...`;
  `unresolved-import` is `import-not-found`; and instantiating an
  abstract class is `abstract-class-instantiation`, no longer
  `call-non-callable`. An old name in a `# ty: ignore[...]` still
  works and draws `renamed-rule-in-ignore-comment`; `tools/` had
  four. About 50 prose sentences name one of these rules, nearly all
  in `Solutions/`, and no gate reads them. A mechanical replace is
  not enough: of the 41 sentences two Opus agents probed afterward,
  five were the union case and needed `missing-union-attribute`
  (Solutions 08 twice, 16 twice by hand, 23, 42 twice), and the
  replace left "an `missing-attribute`" at eight sites and missed a
  `# ty: unresolved attribute` comment in chapter 11's
  `name_mangling.py`. The gate failures: chapter 32's
  `singledispatch_trap.py` had two `# type: ignore` comments that
  went unused, because 0.0.101 follows the `singledispatchmethod`
  descriptor (`Paper.compete` reveals
  `_SingleDispatchMethodCallable[str]`, where 0.0.95 read
  `(...) -> str` and reported `.register`); and chapter 12's
  `factory_checking.py` failed with `no-matching-overload`, the
  casualty. 0.0.101 checks a bare `field(default_factory=set)`
  against the field's annotation, where 0.0.95 inferred `Unknown`
  and accepted any bare factory (a standalone
  `reveal_type(field(default_factory=set))` is `Unknown` in both;
  the annotation is what supplies the type). That ended the
  section's point, that subscripting the factory buys a check; the
  listing `factory_checking.py` and the subscripted-factory paragraph
  were cut (Bruce's choice, eb315a0c), one sentence in the section
  says the checker compares the factory's type with the annotation
  and points at exercise 7, and exercise 7 and its solution swap
  `dict` for `list` in place of the subscripted form, under a
  `# type: ignore`. `tip quoted-diagnostics-probe` found 5 of 43
  STALE, all rule names or the one new headline; 43 of 43 after the
  requote. The pyright delta was two NEW in `singledispatch_trap.py`
  (pyright rejects `.register` there, which the removed ignores had
  hidden) and one GONE in `factory_checking.py`, accepted. All 13
  pinned probes HOLD, byte-identical under both versions apart from
  the rule names, with `record(cls)` still mistyped (one Opus agent,
  about 110k tokens, two minutes), and four Opus agents (107k to
  166k tokens, two to nine minutes) probed the 120 "cannot, misses,
  accepts" sentences and 44 neighbors and found every one still
  true. The shared brief is `build/upgrade-2026-11-11/BRIEF.md`
  while that directory lasts. Two traps: the first verify after the
  upgrade reran every chapter's markers at once, and under that load
  Solutions 18's `exercise_9.py` timing claim missed all three tries
  (it printed `True` four times standalone and passed on the second
  verify); and probe agents work in the build trees, so the session
  runs no verify, sync, or `pyright-review` until the last one
  reports.
  The 0.0.101 to 0.0.104 upgrade (2026-11-14, with ruff 0.17.4 to
  0.17.5; Python, uv, pyright, and the libraries unchanged) renamed
  rules again, with no gate failure and no prose casualty.
  `invalid-return-type` is split in three: `invalid-implicit-return`
  (the function can, or always does, reach its end and return
  `None`), `invalid-explicit-return` (a `return` whose value does not
  fit the annotation), and `invalid-generator-return-type` (a
  generator function annotated with a type that is not a generator
  type). `call-non-callable` is `not-callable`. Five more renames
  touch no sentence in the book: `call-abstract-method` to
  `abstract-method-call`, `call-top-callable` to
  `call-to-function-with-unknown-signature`, `dataclass-field-order`
  to `invalid-dataclass-field-order`, `unsound-return-statement` to
  `unsound-return`, and
  `implicit-concatenated-string-type-annotation` to
  `implicit-string-concatenation-in-annotation`. The diff of the
  `# name` headings of `ty explain rule` under both versions found
  them. A split cannot be replaced mechanically, so two Opus agents
  (about 140k tokens and two and a half minutes each, brief in
  `build/upgrade-2026-11-14/BRIEF.md` while that directory lasts)
  rebuilt the edit behind each of the 31 sentences that named an old
  rule, 4 in `Chapters/` and 27 in `Solutions/`, ran 0.0.104 on it,
  and wrote the name it printed: 22 implicit, 8 explicit, 1
  `not-callable`, none of the generator rule, and no sentence false.
  A sentence can read either way until it is probed: Solutions 30's
  "appends the function and returns `None`" is implicit when the
  `return fn` is deleted and explicit when it becomes `return None`,
  and the prose's "on `responds()`" picked the first. `tip sweep`
  green on both trees before and after; `tip check output-check`
  clean; `tip unused-ignores` clean; the pyright delta empty;
  `tip quoted-diagnostics-probe` 2 of 43 STALE (chapter 35 and
  Solutions 46, the rule name in the brackets), 43 of 43 after the
  edits; all 13 pinned probes HOLD, byte-identical under both
  versions apart from the rule name in probes 1 and 3, with
  `record(cls)` still mistyped (one report-only Opus agent, about
  140k tokens, under four minutes, working from
  `build/upgrade-2026-10-30/PROBES.md` with the new versions). Then
  `tip version-pins ARGS=--write` bumped the ten pins. One edited
  sentence was a key in `positional_refs_baseline.txt`, so it printed
  as NEW beside a stale twin and took a scoped
  `tip positional-accept CH=13`. The changelogs, read afterward,
  list inference changes beside the renames: 0.0.102 warns by default
  for a single `@overload`; 0.0.103 infers a value type for a bare
  `Final` and a bare `ClassVar`; 0.0.104 narrows class objects in
  `==` and `in` tests and gives a class that defines `__eq__` an
  implicit `__hash__ = None`. So the "cannot, misses, accepts" read
  ran again, on Bruce's go-ahead: four report-only Opus agents (109k
  to 145k tokens, two to four minutes each, brief in
  `build/upgrade-2026-11-14/CLAIMS-BRIEF.md`) probed the 117 such
  sentences under both versions, and every one holds. Three results
  worth keeping. `CACHE: Final = []` still reveals `list[Unknown]`,
  so the bare-`Final` change leaves chapter 08's empty-list example
  alone. 0.0.104 infers `__hash__` as `None` for a class with
  `__eq__` and still reports nothing for `hash()` of an instance or
  for its use as a `dict` key, so chapter 28's hashing sentences,
  which describe runtime behavior, stand. And the membership test in
  Solutions 26's `exercise_10.py` passes under the new narrowing.
  The trap of the day came before any
  of that: Bruce ran `tip tools-upgrade` while a background agent was
  building an unrelated feature, the agent saw `uv.lock` modified,
  took the change for a side effect of its own `uv run`, and ran
  `git checkout uv.lock`. Every `uv run --frozen` after that synced
  the environment back to the old versions, so the upgrade was
  undone with a clean `git status` and a tool stamp saying the tools
  were upgraded minutes ago. `tip tools-status` showed `ty` "behind"
  and the lock's mtime matched the agent's run. The repair, on
  Bruce's answer, was `uv lock --upgrade` and `uv sync`. Every agent
  brief now says that a modified file outside the brief belongs to
  someone else and that the agent runs no git command that writes.
  The 0.0.104 to 0.0.107 upgrade (2026-11-20, with uv 0.13.8 to
  0.13.9, ruff 0.17.5 to 0.17.6, hypothesis 6.170.15 to 6.170.17, and
  vale to 3.28.1; Python, pyright, and the other libraries unchanged)
  was a quiet one: `tip sweep` green on both trees, `tip
  unused-ignores` clean, `tip check output-check` clean, the pyright
  delta empty, and every quoted diagnostic a MATCH. The diff of the
  `# name` headings of `ty explain rule` showed no rule renamed or
  removed and four added, three of them splits that leave the parent
  name on the remaining cases: `missing-module-member` (0.0.105, from
  `import-not-found`, for a `from m import name` whose name the
  module lacks; a whole-module import that fails is still
  `import-not-found`), `invalid-dataclass-post-init` (0.0.105, from
  `invalid-dataclass`, a `__post_init__` signature that does not fit
  the `InitVar` fields), and `disjoint-type-is-narrowing` with
  `suspicious-type-is-narrowing` (0.0.106, from
  `invalid-type-guard-definition`, a `TypeIs[T]` whose `T` is not
  assignable to the parameter's type). A heading diff shows a split
  only as an addition, so read each added rule's "Rule history" line
  and grep both trees and `tools/` for the parent name. No sentence
  in the book names a parent; the four
  `# ty: ignore[import-not-found]` comments in `tools/` are
  whole-module imports and still apply. The book has no `InitVar`,
  and its five sentences about `TypeIs` and `TypeGuard` (chapter 16
  twice, chapter 08's table, appendix B) probed true under both
  versions. All 13 pinned probes HOLD, byte-identical under both
  versions, with `record(cls)` still mistyped (one report-only Opus
  agent for the probes, `ty check tools`, and the `TypeIs` read,
  about 145k tokens, six minutes, brief in
  `build/upgrade-2026-11-20/PROBES.md` while that directory lasts).
  Then `tip version-pins ARGS=--write` bumped the ten pins. The
  changelogs, read afterward, list inference changes beside the
  splits: 0.0.105 changes constrained-`TypeVar` calls, type context
  in nested expressions, and `assert_never` arguments; 0.0.106
  changes overloads called with a union argument and `ParamSpec`
  with `Concatenate`; 0.0.107 has "Reject union narrowing attempts
  with failed nested calls" and an enum-complement change. So the
  "cannot, misses, accepts" read ran, on a wider list: the search
  added "infers", "narrows", "treats", "reads", and "follows", and
  found 210 lines where the 2026-11-14 list had 117
  (`build/upgrade-2026-11-20/claims.py` builds it). Four report-only
  Opus agents by chapter band (153k to 179k tokens, five to seven
  minutes each, brief in `build/upgrade-2026-11-20/CLAIMS-BRIEF.md`)
  probed every line under both versions. No sentence moved with the
  upgrade. Three were false under both versions, which the brief
  asked for as a verdict of its own, "FALSE (both versions)"; a read
  that compares only old with new calls such a sentence unchanged.
  Chapter 31 said that writing the vending machine's rules list
  inline makes each `Rule`'s `I` `Any` and hides the
  `Column`/`choose_row()` mismatch; the checker reports the mismatch
  in both forms, and the paragraph was cut. Chapter 17 said the
  checker "cannot represent a class built any other way" than a
  dataclass-like decorator, against its own `type()` section, and
  said the checker reports every line that uses a metaclass's
  changes; `ty` and Pyright both find an attribute that a
  metaclass's `__init__()` assigns as `cls.name = value` (`setattr()`,
  an assignment in `__new__()`, and an assignment in a class
  decorator are still reported). Both sentences were reworded. Keep
  the "FALSE (both versions)" verdict in the next brief. winget's pandoc
  uninstall failed with 1603 again, so pandoc stays at 3.12.1 with
  3.14 available. `ty check tools` printed one error under both
  versions, `unsupported-operator` at `tools/tests/test_serve.py:282`,
  which no gate reads; commit 42f31831 fixed it the same day, and
  `ty check tools` has been clean since.
  The 0.0.107 to 1.4.0 upgrade (2026-12-11, with uv 0.13.9 to
  0.13.14, ruff 0.17.6 to 0.17.7, and hypothesis 6.170.17 to
  6.173.2; Python, pyright, and the other libraries unchanged) was the
  first across `ty`'s 1.0 line, and it was quiet. 1.0.0 changed the
  versioning policy, not the semantics: a patch release fixes bugs
  alone, and a minor release may add new type errors, so from here a
  minor bump is the one to read closely. `tip sweep` green on both
  trees, `tip unused-ignores` clean, `tip check output-check` clean,
  the pyright delta empty, and 43 of 43 quoted diagnostics a MATCH.
  The heading diff of `ty explain rule` showed three renames:
  `unused-awaitable` to `unused-coroutine` (1.4.0),
  `ignore-comment-unknown-rule` to `unknown-rule-in-ignore-comment`
  (0.0.109), and `mismatched-type-name` split into eight
  `mismatched-*-name` rules, one per construct (0.0.108; the enum and
  named-tuple rules are off by default). The heading diff also lists
  each rule's example headings ("# Also fine", "# error: ..."), so
  read the added names against the rule list, not as rules. One
  sentence named an old rule, chapter 46's "`ty` reports an
  `unused-awaitable` warning" for a `run_async()` call left without
  `await`; it now names `unused-coroutine`. The warning fires on any
  un-awaited coroutine expression statement, in a synchronous
  function, an `async def`, or at module level, so the sentence's "in
  synchronous code" is one case of it and still true. All 13 pinned
  probes HOLD, byte-identical apart from a stub line number in an
  `info:` note, with `record(cls)` still mistyped (one report-only
  Opus agent, about 130k tokens, three and a half minutes, brief in
  `build/upgrade-2026-12-11/PROBES.md` while that directory lasts).
  The four-band "cannot, misses, accepts" read (`claims.py` from
  2026-11-20, 197 lines; four Opus agents, 133k to 172k tokens, three
  to five minutes each, brief in `CLAIMS-BRIEF.md` beside it) found
  every sentence true under both versions, and no sentence false under
  both. Two results worth keeping. A `@dataclass_transform` class's
  `__init__` now reveals as `(self: Q, /, x: int) -> None`, with a
  `/` after `self` that 0.0.107 omitted; no diagnostic moved, and no
  quote in the book shows the old form. And the 1.0.0 changelog's
  "return type inference for unannotated functions" does not show
  under this repo's config: `def g(): return "a"` still reveals
  `-> Unknown`, so chapter 08's and Solutions 47's sentences about
  an unannotated return stand. (Corrected 2026-12-16: the probe
  revealed the function, and `ty` prints `-> Unknown` for an
  unannotated function even with inference on; only a call,
  `reveal_type(g())`, shows the inferred type. The setting is
  `return-type-inference`, default `"never"`. See "Probe: return type
  inference" below.) Then
  `tip version-pins ARGS=--write` bumped the ten pins. Two traps. The
  agents shared the session scratchpad, and two wrote a helper named
  `both.sh` there and overwrote each other's; the next brief names a
  scratch directory per agent under `build/upgrade-<date>/out/`. And
  winget's pandoc uninstall failed with 1603 again. Its verbose MSI
  log named the cause, Error 1730, "You must be an Administrator to
  remove this application": winget had installed pandoc per machine
  (`ALLUSERS = 1`), and Windows Installer turns off the UAC prompt for
  a silent run. The same day pandoc moved to a per-user install (an
  elevated `msiexec /x` of the old product, then `winget install --id
  JohnMacFarlane.Pandoc --scope user`, which puts 3.14 under
  `%LOCALAPPDATA%\Pandoc`), so later upgrades replace it silently.
  `PANDOC_VERSION` in `.github/workflows/ci.yml` followed it to 3.14,
  and `tip preview-check` passed on the site built with it. A session
  started before the move keeps the old PATH, so it finds no `pandoc`
  until it restarts. Since that day `tip tools-check-full` notes a
  pandoc under Program Files on Windows and prints the per-user move,
  so another machine learns of it at its next check.
  The 2026-12-16 run moved no checker (uv 0.13.8 to 0.13.17,
  hypothesis 6.173.2 to 6.177.0, mypy 2.4.1 to 2.5.0, vale to 3.31.0;
  `ty` stayed at 1.4.0, the newest release): `tip sweep`, `tip
  unused-ignores`, and `tip check output-check` clean, 43 of 43 quoted
  diagnostics a MATCH. Bruce asked for astral-sh/ty#5283 (yield type
  inference) to be incorporated. It closed that day, six days after
  1.4.0, so the fix was in no release. A closed issue is not a
  released one: compare its closing date with `gh release list --repo
  astral-sh/ty` before writing a sentence that depends on it. To learn
  what the fix does, the session built `ty` at the merge commit in the
  scratchpad, with `RUSTUP_HOME`, `CARGO_HOME`, and `CARGO_TARGET_DIR`
  set there (`git fetch --depth 1` of the `ruff` commit, then `cargo
  build -p ty`, about eight minutes), and ran it with `--python .venv`.
  The probe section below has the result. winget's pandoc uninstall
  failed with 1603 on this machine, which still has the per-machine
  install.
  **Sweep `Solutions/` for quoted diagnostics too, not just `Chapters/`.**
  The 2026-09-02 exercise pass found ten stale `ty` quotes, every one of
  them in `Solutions/` and not one in `Chapters/`: wrong line numbers,
  wrong diagnostic codes, wrong message text, and twice a claim built on
  the wrong wording that inverts the point being taught (see
  `exercise_review.md` Part 2.1). Earlier upgrade sweeps went through
  `Chapters/` and stopped. Nothing gates this: `output-check`
  validates `#:` markers, and a diagnostic quoted in prose is not a
  marker. `grep -rn "^error\[\|^warning\[\|^info\[" Chapters/ Solutions/`
  finds all 40 in the book (33 errors, 7 `reveal_type` quotes), so the
  sweep is small once you remember it.
  `tip quoted-diagnostics-probe` (`tools/quoted_diagnostics_probe.py`)
  now does that sweep, so it replaces the report-only agent on an
  upgrade. It rebuilds the listing behind each of the 42 quotes in
  `Chapters/` and `Solutions/` (the edit for each, such as a stripped
  `# type: ignore` or a deleted `match` block, lives in
  `tools/data/quoted_diagnostics_probes.txt`), runs `uv run ty check`
  on it, and prints MATCH or STALE per quote with the quoted and actual
  text side by side. The run takes a few seconds and exits nonzero on
  any STALE. Read each STALE against its prose: requote a changed
  message, or fix the spec entry if the book's own edit moved. A new
  quote with no spec entry also fails, so you add its edit when you add
  the quote. The probe is report-only like `tip pyright-review`, and
  joins no gate.
  `tip version-pins` (`tools/version_pins.py`, 2026-10-14) lists every
  pin behind the installed `ty`: the chapters, Solutions, CLAUDE.md, and
  the coding-style skill's two copies. `tools-upgrade` prints that list
  at the end of its run. `tip version-pins ARGS=--write` rewrites the
  stale pins; run it after the probes pass and never before, since a
  bumped pin asserts that someone re-checked the claim on that version.
  Chapters 46-47 and Solutions 43 pin five behavior claims to a
  ty version ("under `ty` 0.0.82"; `grep -rn '0\.0\.[0-9]' Chapters
  Solutions` finds them): the `type`-alias probe (46), the
  chained-`supply()` order and the `Never`/`Unknown` asymmetry, the
  `nested_handle.py` reveal, and the `fork(bad)` reveal (47), and the
  `float | Unknown` without `@final` (Solutions 43). Re-probe on each
  upgrade and update those version strings; the alias probe is a
  scratch generator annotated with a `type X = Depend[...]` alias whose
  `yield from need(Undeclared)` must still draw `invalid-yield`. The
  Since 2026-09-26 `utils/record.py` is a dual-form decorator (two
  `@overload`s, `cls is None` branch) under `@dataclass_transform`, and
  `ty` 0.0.82 reads both forms as frozen data classes; re-probe that
  too: a scratch `@record(slots=False) class Q: x: int` must still
  draw `invalid-argument-type` on `Q("bad")` and `invalid-assignment`
  on `q.x = 4`, and a bare `@record` class the same. If the called form
  loses either, every Stateless Ability in chapters 46-47 and the
  Memento version-skew listings are unchecked.
  ch47 probes run against `build/examples/47_*/`, inside a function
  with `feed: Feed, book: Encyclopedia` parameters: both
  `supply`/`catch_all` orders must reveal the same result union, with
  `supply(feed, book)(catch_all(research))` reading `Never` in the
  Ability channel and `catch_all(supply(feed, book)(research))` reading
  `Unknown`; `supply(feed)(research)` followed by `catch_all()` must
  keep `Need[Encyclopedia]` named and fail `run()`;
  `partial_handling.py` with its `# type: ignore` stripped must still
  report `Generator[Need[Log], Any, None]` against `run()`, nested or
  named; and `handle(scripted)(handle(capture)(greet))` must reveal
  `() -> Generator[Never, Any, None]`, the same as the named `full`,
  with `half` still `() -> Generator[Ask, Any, None]`. Solutions 43:
  strip both `@final` from `describe_isinstance.py` and
  `reveal_type(result.answer)` in the `Ok` branch must read
  `float | Unknown`. A sixth claim, Solutions 24 saying `ty` had no
  rule for instantiating an abstract class, was retired by 0.0.82,
  which added the rule.
- **A Stateless upgrade is a book-wide event too.** The libraries the
  listings import (`libs_check.LIBRARIES`: Stateless, numpy, hypothesis,
  time-machine) sit in the same dev group as the tools, so
  `tip tools-upgrade` moves them along with `ty` (`uv lock --upgrade`
  upgrades everything), and their constraints are floors. `tip
  tools-status` (read-only, no gate) says when a release is waiting,
  for them and for uv and the tools, and notes a library that moved
  since the last stamp. Stateless was 0.6.1 on 2026-09-17, the
  newest on PyPI since 2025-11-11; work on its repository that has no
  release is invisible to uv, and the book does not track it, because a
  reader installs the PyPI release.
  Take a Stateless release alone, never alongside a `ty` bump, so a
  failure has one cause: `uv lock --upgrade-package stateless`, then
  `uv sync`. Then, in this order: `tip sweep`; the five version-pinned
  probes above, since the revealed types come from Stateless's
  annotations as much as from `ty`'s inference; the two quotes that
  list the library's overloads verbatim (nine for `supply()` in
  Chapters 47, four for `fork()` in Solutions 47), which a new overload
  makes stale with no gate reading message text; and one
  `verify-claims-opus` agent each over Chapters 46 and 47 and their
  Solutions files, told to check every sentence about the library's
  behavior against the installed source in
  `.venv/Lib/site-packages/stateless/`. Those sentences carry no
  version string, so no grep finds them: `fork()` running `run()` in
  the worker with no `try`/`except`, `supply()` answering a `Need` with
  the first matching instance, `Async` being one more Ability, no
  defect channel. Before those agents, rerun the six programs in
  `tools/data/stateless_probes/` (its `README.md` has the commands
  and each probe's expected output and revealed types, recorded on
  2026-12-12 and 2026-12-13 under 0.6.1). They test what chapter 47
  and Solutions 47 say about combining `retry()`, `repeat()`,
  `memoize()`, `catch()`, `catch_all()`, and `fork()`, combinations
  no listing runs. Five came from the 2026-12-12 combinator audit,
  which found chapter 47's catch-before-retry advice false on 0.6.1,
  and the sixth from a read of `memoize()`'s source the next day. A
  changed result is a sentence to reread, named in the probe's header
  comment. If
  `retry_returned_exception.py` stops raising its `RetryError`, the
  upstream bug is fixed: `retry_screened.py`'s marker changes and
  `tip verify` rewrites it without failing, so chapter 47's "What
  Retry Cannot Judge" and Solutions 47 exercise 7 must be rewritten
  in the same commit. If `memoize_after_failure.py` stops printing
  `None`, `memoize()` no longer answers a call after a failed first
  run with `None`: `memoize_failure.py`'s marker changes the same
  way, and its walkthrough in "`repeat()` and `memoize()`" and the
  `memoize` caveat in "The Toolkit" must be rewritten with it. The
  `Unknown` that `ty` reveals for `memoize()` over a function with an
  empty error channel is a second thing to recheck there, since the
  chapter's `memo_last` order depends on it.
  The absence claims are the exception, and a release
  falsifies one by adding the thing: `grep -n "Stateless has no\|Stateless
  provides no" Chapters/4[67]*` finds them (nine on 2026-09-17: no
  registration, no container, no scoping mechanism, no defect channel,
  no timeout, no `race`, no fallback combinator). Finish by
  updating project memory `stateless-api-surface` with what the release
  added or removed, and run `tip pyright-review`.
- **`ty` narrows `str` to `Literal[...]` as of 0.0.63,** so the `cast()`
  that used to be required at a boundary function is now flagged as a
  `redundant-cast` warning and fails the gate. `if char not in SPECS:
  raise KeyError(char)` (where `SPECS` is keyed by the literal type) is
  enough; `return char` then satisfies the declared return type.
  Chapter 35's `to_symbol()` and `Solutions/35_Patterns--Flyweight.md` were written
  against the older behavior and were fixed when 0.0.63 landed. The
  boundary-function idiom itself is still right, only the `cast()` inside
  it went away. Project memory (`typing-construct-hierarchy`) has the
  fuller case study.

## Probe: `record(cls)` on a `type[E]` parameter

Moved from the root `CLAUDE.md` (2026-09-29).

  Separately, `ty` 0.0.82 mistypes a direct call to a
  `dataclass_transform` function whenever the argument is typed
  `type[...]` rather than being a class literal: `record(Point)` reveals
  `<class 'Point'>`, but `record(cls)` with `cls: type[E]`,
  `type[Point]`, or bare `type` reveals `<decorator produced by
  dataclass-like function>`, not the declared `type[T]`. The same
  signature without `@dataclass_transform` reveals `type[E]`, so the
  marker is the cause. Inside `event()`, `built = record(cls)` therefore
  draws `invalid-argument-type` on `EVENTS.add(built)` and
  `invalid-explicit-return` on `return built` (`invalid-return-type`
  before 0.0.104). Pyright reveals
  `type[E@event]` for the same call and accepts it. ty's
  `dataclass_transform` tracking issue (astral-sh/ty#1327) did not list
  this on 2026-09-17. Hence
  `tagged_bus.py` calls `dataclass(frozen=True, slots=True)(cls)`
  directly. No sentence in the book states this, so there is no version
  string to bump; re-probe on a `ty` upgrade anyway (a scratch
  `event()` in `build/examples` whose body is `built = record(cls)`,
  `EVENTS.add(built)`, `return built`), and the day it passes,
  `tagged_bus.py` can use `record(cls)`.

## Probe: a `type()`-built class checked against `EventMaker`

Added 2026-09-29, when chapter 17 dropped its two `cast(EventMaker, ...)` calls.

  `ty` 0.0.84 reads a `type(name, (Event,), {"__init__": init})` call
  whose namespace is a dict literal, takes the constructor from `init()`,
  and checks the class against the `EventMaker` alias
  (`Callable[[int, int], Event]`). Since 2026-10-13 the call lives in
  one place, `make()` in chapter 17's `events.py`, which
  `eager_event_classes.py` and `greenhouse.py` import. So `make()`'s
  `return new_cls` passes with no cast, and chapter 17's "A Family of
  Generated Classes" says `ty` verifies the signature, where a cast
  would state it unchecked. Re-probe on each `ty` upgrade: in a scratch
  copy of `events.py` in `build/examples/17_*/`, add a third parameter
  `x: int` to `init()`. It must draw `invalid-explicit-return`
  (`invalid-return-type` before 0.0.104) on `return new_cls` with an `info:` line naming the unexpected extra
  parameter `x`. The unedited listing must stay clean. If `ty` stops
  following the call, the listings fail the gate (the class becomes an
  unknown type that is not an `EventMaker`), and the fix is to restore
  the cast and the paragraph's old wording. If `ty` still accepts the
  listing but misses the extra parameter, the gate stays green while
  the prose turns false. Pyright gives the class `Event`'s
  three-argument constructor and rejects `make()`; that is one
  `pyright_baseline.txt` entry in `events.py` (three before the move,
  one in `eager_event_classes.py` and two in `greenhouse.py`).

## Probe: a misspelled keyword through `Unpack[TypedDict]`

Added 2026-09-29, with chapter 08's "Typing `**kwargs` with a `TypedDict`".

  `ty` 0.0.84 does not check a keyword's name against an unpacked
  `TypedDict` when the key is optional. In a scratch file in
  `build/examples/08_*/`: `class TD(TypedDict): fill: NotRequired[str]`,
  `def f(**kw: Unpack[TD]) -> None: ...`, and the call `f(fil="*")`.
  `ty` reports nothing; Pyright reports `No parameter named "fil"`
  (`reportCallIssue`). Keep `fill` optional in the probe: with a
  required `fill`, `ty` reports the missing argument, which hides the
  question. Chapter 08's `#typed-kwargs` section says, pinned to
  `ty` 0.0.84, that `ty` accepts the misspelled call. The day `ty`
  reports it, rewrite that paragraph (the checkers then agree, and the
  sentence about `fil` becoming an extra key in `style` at run time is
  the part that stays) and drop the version string.
  If `ty` keeps accepting it, bump the version string to the new release.

## Probe: a subclass under a bare `ClassVar` declaration

Added 2026-10-11, when `ty` 0.0.86 started reporting half of what
chapter 09 said it missed.

  Chapter 09's "A Base Class Declares, a Subclass Supplies" pins to a
  `ty` version what the checker enforces of `sides: ClassVar[int]` in a
  base. On 0.0.101: a subclass `sides = "four"` draws `invalid-assignment`
  against the declared type; `sides: ClassVar[str] = "four"` draws
  `incompatible-attribute-override`; `sides: ClassVar[bool] = True` draws
  `incompatible-mutable-override` (both named `invalid-...` before
  0.0.101; the second was new in 0.0.87; on 0.0.86 it passed, and
  the chapter named Pyright's `reportIncompatibleVariableOverride` and
  `ty` issue 2158 as the contrast); and a subclass with no `sides`
  draws nothing. Probe all four in a scratch copy of
  `required_classvar.py` in `build/examples/09_*/`. The day a missing
  value is reported, rewrite the paragraph's "One mistake passes the
  checker" and drop the version string; otherwise bump it.

## Probe: return type inference, and the yield type (ty#5283)

Added 2026-12-16. `[tool.ty.analysis] return-type-inference` is
`"never"` by default and `"always"` on request. Run each probe under
both values (`-c "analysis.return-type-inference='always'"`), and
reveal a call, never the function: `reveal_type(f)` prints
`-> Unknown` either way. Two passages depend on this.

- Solutions 47 exercise 11, pinned to 1.4.0: with `outcome()`'s return
  annotation deleted, `reveal_type(missing)` reads `Unknown` by
  default and the union of four errors and `str` under `"always"`,
  where a caller annotated `-> str` that returns the result draws
  `invalid-explicit-return`. A new default falsifies the first half.
- Chapter 46, the last paragraph of "Retrofitting an Effect",
  pinned to 1.4.0: `ty` infers no return type for an unannotated
  generator function. On 1.4.0 that holds under both values. The first
  release after 1.4.0 should end it, through ruff PR 31766 (merge
  commit 84ee4dbc).

The probe for chapter 46, beside the chapter's listings: `greet_all()`
from `audit_log.py` with its return annotation deleted, then
`reveal_type(greet_all(["Ann"]))`, `reveal_type(supply(Log())(greet_all))`,
and `run(supply(Log())(greet_all)(["Ann"]))`. Results from a build of
the merge commit:

| | default | `"always"` |
|---|---|---|
| `greet_all(["Ann"])` | `Unknown` | `GeneratorType[Need[Console] \| Need[Log], Any, None]` |
| `supply(Log())(greet_all)` | `Unknown` | `Unknown` |
| `run(...)` of the half-supplied Effect | accepted | accepted |

`run(greet_all(["Ann"]))`, a direct call, is rejected under `"always"`.
The middle row is the one the book cares about: `supply()`, `catch()`,
and `@throws` take the function itself, whose signature stays
`Unknown` (a TODO in ty's own test file), so inference does not
replace the annotation on an Effect. Pyright infers both and rejects
the `run()`. On the release that carries the fix, rerun the probe. If
it matches the table, reword the paragraph's second sentence to say
that `ty` infers no return type by default, and add that under
`return-type-inference = "always"` it infers the union for a direct
call and still reads `supply(Log())(greet_all)` as `Unknown`. If the
middle row reveals `Need[Console]`, the paragraph's point is gone
under that setting; rewrite it around the default. On 2026-12-16 both
build trees checked clean under `"always"`, on 1.4.0 and on the merge
commit, so turning the setting on would break no listing.

## Pyright: a periodic review, never a gate

`ty` is the only checker the gates run. Pyright is a pinned dev
dependency with its config in `pyproject.toml` (`[tool.pyright]`), and
its value is the list of places where it disagrees with `ty`, kept in
`tools/data/pyright_baseline.txt`. `tip pyright-review` runs it over
both extracted trees and prints only the delta: NEW for a diagnostic
the baseline lacks, GONE for one that no longer fires. It exits
nonzero on NEW. `tip pyright-accept` rewrites the baseline once every
line in the delta has an explanation. `tools/pyright_review.py` has
the details; `pyright_experiment.md` has the 2026-09-14 measurement
that led here.

Three rules, all deliberate:

- **Nothing pyright-related joins `verify`, `gate`, `sweep`, or `ci`.**
  A green pyright run is not the goal; the changed delta is the
  information.
- **No listing carries a pyright suppression.** A `# pyright: ignore`
  in a book listing explains nothing to a reader using `ty`, so every
  accepted disagreement is a baseline entry instead. (The two checkers'
  comments do coexist, `# ty: ignore[rule]` and `# pyright: ignore[rule]`
  each invisible to the other, but the book does not use that.) The ten
  listings pyright cannot parse (PEP 798 comprehension unpacking) are
  baseline entries too, not an exclude list.
- **"The type checker" in prose means `ty`.** The review's first
  catch was chapter 12 claiming "a type checker" never compares a bare
  `default_factory` with its field, which Pyright does. The 2026-09-14
  sweep of 195 such sentences found fourteen that hold for `ty` alone;
  each now names `ty` and says what the other checkers do. When a NEW
  entry names a listing, reread the nearest "the type checker" sentence
  next to it. mypy is not a candidate for the book: it cannot parse the
  PEP 798 or PEP 661 helpers and rejects a dozen committed Stateless
  listings on its own limitations.

Read the delta at three moments: after editing a chapter's listings
(a NEW entry is a fresh disagreement worth a sentence), after `tip
tools-upgrade` moves pyright (GONE means pyright caught up, NEW means a
new strictness), and after a `ty` upgrade (a disagreement that
disappears because `ty` now reports it too is a listing that may need
an ignore).
