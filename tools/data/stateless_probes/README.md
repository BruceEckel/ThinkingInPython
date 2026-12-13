# Stateless probes

Six scratch programs that test what chapter 47 and Solutions 47 say about combining Stateless functions.
No listing in the book runs these combinations,
so no gate notices when a Stateless release changes them.
The `tool-upgrade` skill reruns them after a Stateless bump.
Five came from the 2026-12-12 combinator audit,
which tested 28 such claims and found them all true on Stateless 0.6.1 and `ty` 1.4.0;
they are the five closest to the `retry()` bug that chapter 47 now teaches around.
The sixth, `memoize_after_failure.py`, came the next day from a read of `memoize()`'s source.

They import chapter 47's listings (`flaky.py`, `research.py`, `newswire.py`) and `utils/record.py`,
so run them after `tip sync` has refreshed `build/examples/`.
They sit outside every gate:
the gates read the build trees alone, and no file here is named `test_*`.

## Running them

From the repo root, in Git Bash:

```bash
export PYTHONPATH="C:/git/ThinkingInPython/build/examples/47_Effects--Stateless_in_Practice;C:/git/ThinkingInPython/build/examples/utils"
for f in tools/data/stateless_probes/*.py; do echo "== $f"; uv run python "$f" 2>&1 | tail -10; done
uv run ty check --output-format concise \
  --extra-search-path build/examples/47_Effects--Stateless_in_Practice \
  --extra-search-path build/examples/utils tools/data/stateless_probes
```

The `PYTHONPATH` entries are Windows paths,
because Git Bash leaves a `;`-separated list unconverted.

## Expected results (Stateless 0.6.1, `ty` 1.4.0, 2026-12-12)

`retry_catch_crashed.py` checks "What Retry Does to the Signature".
It prints `no Time at runtime: MissingAbilityError ...`, three attempts, `RetryError escaped run(): 3`,
three more attempts, and `AttributeError: 'RetryError' object has no attribute 'errors'`.
`ty` reveals `retried` as `... Need[Database] | Need[Time] | Async | RetryError[Crashed], Any, str]`
and `wrong` with `str | Crashed` as its return type,
and reports one `invalid-argument-type` on the `run()` that omits `Time()`.
That error is deliberate.

`repeat_failure.py` checks "`repeat()` and `memoize()`".
It prints `attempt 1` and `escaped: Crashed database crashed`:
the failure reaches `run()` unchanged, with no `RetryError` around it.
`ty` reveals `... Need[Database] | Need[Time] | Async | Crashed, Any, tuple[str, ...]]`.

`memoize_after_failure.py` checks the same section, and dates from 2026-12-13.
Chapter 47's `memoize_failure.py` listing applies `memoize()` before `catch()` and after it.
The probe runs three orders that no listing runs.
With no `catch()`, it prints `attempt 1`, `first run raised: Crashed`, and `second run: None`.
`retry(three)(memoize(save_user))` under `Database(failures=2)` prints `attempt 1` and `retry over memoize: None`:
the second attempt gets the cached object, and `retry()` counts its `None` as a success.
`catch(RetryError)(memoize(retry(three)(save_user)))` under `Database(failures=9)` prints three attempts and `memoize over retry: RetryError None`.
`ty` reveals `uncaught` as `(user: str) -> Generator[Crashed, Any, str]`,
so each `None` is a value outside the result type `str`.
It reveals `memoize(catch(Crashed)(save_user))` as `... Generator[Need[Database] | Unknown, Any, str | Crashed]`,
and that function under `supply()` as `Unknown`.
`memoize()`'s signature has one type variable for Abilities and one for errors,
and `ty` writes `Unknown` for a variable that matches no member of the yield type.
Chapter 47's `memo_last` supplies and catches first,
and `ty` keeps its result type, `str | Crashed`.

`fork_catch.py` checks "6. `fork()` drops the error channel".
It prints `Boom escaped run(): 1` for both `catch(Boom)(go)` and `catch_all(go)`,
then `go_safe returned Boom(2)`.
`ty` reveals `Boom | int` for the waited value in `go_safe()`,
`Task[Boom | int]` from `fork(catch_all(bad))`,
`int | Boom` as the return type of `catch(Boom)(go)`,
and `Unknown | int` for `catch_all(go)`.

`retry_sleeps.py` checks Solutions 47, "7. Retrying the wrong failure".
It prints `feed: fetching` three times and `RetryError sleeps: 3`:
`retry()` sleeps after the last failed attempt too.

`retry_returned_exception.py` reproduces the bug behind chapter 47's `retry_screened.py`,
filed upstream as [suned/stateless#22](https://github.com/suned/stateless/issues/22) on 2026-12-12,
with a patch and tests in its body.
It prints `attempt` three times and ends in a traceback,
`stateless.functions.RetryError: (Permanent('bad input'), Permanent('bad input'), Permanent('bad input'))`,
while `ty` reveals the return type as `str | Permanent`.
A release that fixes the bug prints `attempt` once and then `bad input`.

## When a result changes

A changed result means a sentence in the book may now be false.
Reread the section the probe's header comment names,
and correct the prose or the listing before you accept the new behavior here.
If `retry_returned_exception.py` stops raising the exception,
chapter 47's "What Retry Cannot Judge" describes a bug that no longer exists.
`retry_screened.py`'s `#:` marker then changes too,
and `tip verify` rewrites that marker without failing,
so the prose around it contradicts its own listing until you rewrite the section.
Solutions 47, exercise 7, makes the same claim.
If `memoize_after_failure.py` stops printing `None`,
chapter 47's walkthrough of `memoize_failure.py` describes behavior that is gone,
and that listing's `None` marker changes with it.
The `memoize` caveat under the Toolkit's tables makes the same claim.
Update the expected results above in the same commit.
