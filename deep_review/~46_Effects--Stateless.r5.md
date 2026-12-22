> When this file has been applied, change this file's name so it has a leading
> `~` to indicate completion.

# Deep review: 46_Effects--Stateless, fifth review (2026-12-21)

This review follows `~46_Effects--Stateless.r3.md` (2026-10-13) and the
fourth review, `46_Effects--Stateless.md` (2026-11-17), which is still the
active file: its two blocks (a third named channel for `R`, and a second
name for `dependency_injection.py`'s `greet()`) have no answer yet, and this
review leaves that file as it stands.
Bruce's request for this one: "First do a deep review of chapter 46, and fix
any problems you find. ... Do everything without requiring my interaction."
It has no live blocks, so it is filed complete.

What I checked:

- The order table first, one line per section for what it assumes and what
  it introduces, over all 27 sections. The fourth review's moves hold: no
  name is used before a listing or a sentence shows it, and every forward
  mention carries its link.
- Every claim in the chapter and in `Solutions/46_Effects--Stateless/`
  against the Stateless 0.6.1 source (all twelve modules), `ty` 1.4.0,
  Python 3.15.2, and the chapters the text names (11, 39, 42, 44, 45, 47).
  Four `verify-claims-opus` agents read the chapter in two halves, the
  cross-chapter claims with the exercises, and the Solutions file. I tested
  each of their findings with a probe of my own before any edit; the probes
  are in `build/claims-46-2026-12-21/s/`.
- The seven quoted diagnostics in the chapter and the six in Solutions:
  `tip quoted-diagnostics-probe` reports 7 of 7 and 6 of 6 MATCH.
- The listings against `thinking-in-python-skill.md`. No finding. The
  `__main__` guards with markers after them are the standing exemption in
  `deep_review_db.md`.

`tip verify-ch CH=46` and `tip verify-ch CH=44` pass 28 of 28, and
`tip prose CH=46` and `CH=44` show no new hit after the keeps below were
read and accepted. The whole-book `tip verify` was not run.

## Applied directly

Chapter 46, in chapter order.

- Declaring a Dependency: "A caller now has two options" is "To run
  `greet()`, a caller now has two options". A caller that builds the Effect
  and drops it does neither and passes the type check.
- Effects Propagate: the closing contrast with chapter 44's `ask_tell.py`
  was false. It said an intermediate function there "is free to construct
  its own `Console` and perform an Effect that no signature declares", and
  "Here, the signature and the body must agree". A Stateless function that
  constructs its own `Console` and prints passes `ty`, and so does one
  annotated `Success[None]` that calls `print()` (probe
  `t6_undeclared.py`). `ask_tell.py` defines no `Console`. The paragraph
  now says what the check compares (the annotation with what the body
  yields) and links chapter 47's first limit for an Effect the body
  performs directly.
- Retrofitting an Effect: "Here is that exercise in Stateless" misdescribed
  `audit_log.py`, which is the same kind of change and not chapter 44's
  exercise 2. The lead-in now says what that exercise does (the change, to
  a program that passes its dependencies as parameters, with a count of the
  signatures that use the `Log` they declare) and "Here is that change in
  Stateless".
- Supplying an Interface: "Most listings in this chapter and the next use a
  concrete `Console`" was false of chapter 47, where 1 of 37 listings
  mentions a `Console`. Now "Where this chapter's listings need a `Console`,
  most use a concrete class" (18 of 21).
- When Two Implementations Match: "Both instances need the `as_type(Console)`
  upcast" was false. `Need` is covariant, so one upcast gives
  `Handler[Need[Console]]` and passes `ty` (probe `t1_upcast.py`). Now "The
  listing upcasts both instances". Alternative, not taken: say that one
  upcast is enough. The uniform rule from Supplying an Interface is the
  simpler lesson, and the one-upcast result is `ty`'s union simplification.
- Dependency Injection: four sentences said of "DI" what holds for the
  service locator alone, and the chapter's next paragraph (constructor
  injection) contradicted each. "DI meets its goal ... DI relocates a side
  cause" is "The service locator meets DI's goal ... the service locator
  relocates"; consequence 3's "DI leaves that information in the function
  bodies ... what a DI function needs" names the service locator and "a
  function that calls `get()`"; "Under DI, the same change leaves every
  signature as it was" is "With a service locator". "The simplest form is a
  service locator" is "The simplest container".
- Dependency Injection: "`supply(recorder)` is a `Handler[Need[Recorder]]`,
  and no `Need[Console]` matches it" was true for the type checker and
  false at runtime, where `isinstance()` matches. Now "to the type checker
  ... which leaves `greet()`'s `Need[Console]` in place", the wording of
  Supplying an Interface.
- Dependency Injection: after "`register()`'s signature therefore states the
  invariant", two sentences say the signature leaves it unenforced. The
  type checker accepts `register(Console, 42)`, with `T` as `object`
  (probe `t4_register.py`; Pyright accepts it too).
- No Container, Three Consequences: "`supply()` binds for one execution of
  one Effect" was false. `effect_runs_once.py` builds two Effects from one
  `bound`. Now "Each `supply()` call binds its instances for the function it
  wraps".
- Churn in Every Signature: "every function above it" is "its return type
  and the return type of every function between it and the `supply()`
  call", as Retrofitting an Effect has it.
- Waiting on a Coroutine: "Because the one `await` runs in the driver"
  miscounted. `fetch()` has an `await` of its own. Now "Because the driver
  does the awaiting".
- Where to Call `run()`: the two figures were stale by half. Measured
  today, `run(success(42))` takes 308 to 335 microseconds on Windows
  (Python 3.15.2) and 33 to 35 on Linux (WSL, 3.15.0rc2), against 10 to 14
  nanoseconds for a plain call, so the text says about 320 and about 35.
  "More than four orders of magnitude" holds on Windows (21,000 to 30,000).
  Chapter 47's `run_cost.py --numbers` printed 335 and 35. "Building and
  tearing down that loop" now links chapter 47's section that measures it.
  Alternative, not taken: magnitudes only ("a few hundred microseconds"),
  which cannot go stale.
- Declaring a Failure with `@throws`: "`@safe`, which turns every exception
  into an `Err`" is "every ordinary exception", chapter 42's words for
  `except Exception`.
- Errors Propagate: "If you drop the `KeyError` from the annotation, `ty`
  reports an `invalid-yield`" was false as a reader would do it. Deleting
  the type argument leaves `Effect[Need[Console], None]`, and `ty` reports
  two `invalid-type-arguments`. The sentence now names the annotation that
  gives the quoted result, `Depend[Need[Console], None]` (probe
  `t3_announce.py`).
- Turning an Error Into a Value: "every caller must match on it" is "a
  caller must narrow the value to an `int` before using it as a number". A
  caller can pass the union on or test it with `isinstance()`.
- Catching Is Not Handling: "provided no handler sits between `run()` and
  that generator" left out `catch()`. A `catch()` that names another error
  type yields the failure outward, and the driver's `throw()` raises it in
  the `catch()` wrapper's frame: `run(catch(ValueError)(guarded)("Carol"))`
  raises the `KeyError` and `guarded()`'s `except` never runs (probe
  `r2_catch_other.py`). The proviso names `catch()`, and a closing paragraph
  states the case.
- Emptying the Channels: "The type checker checks both declarations.
  Forgetting to declare either is a type error" contradicted Declaring Is
  Not Handling, which says an exception raised without `@throws` stays
  outside the type. Now the type checker "compares both declarations with
  what the function yields", and the error is for an Ability or a failure
  that a `yield from` relays.
- Exercise 2: "by changing only the annotation" is "in the annotation and
  leave the body as it is". The fix needs three imports as well.
- Exercise 6: "declare a second Ability" is "define a second dependency
  class". The sentence follows a link to the section that defines a custom
  Ability, and the exercise needs a second `Need`.
- Exercise 7: "why the checker catches assigning a dropped request" is "why
  the type checker reports a dropped request when the body uses its value".
  The diagnostic is on the use, and an assignment with no use is accepted.

Chapter 44.

- Library Effect Management: "Calling an effectful function from one
  annotated as pure is a type error" is "Running". A bare call builds the
  Effect and passes `ty`; chapter 46's A Missing `yield from` teaches that
  as the trap.

Solutions 46.

- Exercise 2: the Done-when criterion and "The fix is the annotation, and
  only the annotation" follow the exercise's new wording.
- Exercise 3: "Only `all_handled()` has turned what it caught into a
  result" skipped the `KeyError` that `one_unhandled()` turns into a
  `str`. Now each function gets its sentence.
- Exercise 6: "`Need[Clock]` and `Need[Console]` are the same runtime
  class" is "a `Need[Clock]` request and a `Need[Console]` request are
  instances of one class, `Need`". The two expressions are two aliases.
- Exercise 7: "`ty check` and `ruff check` silent" is "passing" (both print
  a line). "So an unused value goes unchecked" contradicted the chapter's
  `unused-coroutine` sentence. Now `ty` warns about a discarded coroutine
  and accepts a discarded generator (probe `t8_unused.py`).
- Exercise 8: "By the time the first attempt fails, that attempt has run
  the generator to its end" was false. `retry()`'s `catch_all()` returns
  the failure with the attempt's generator suspended where it yielded the
  failure. The conclusion stands on the reason that a generator cannot
  start again from its first line. "The same reasoning explains `repeat()`
  and `memoize()`" now names `repeat()` alone; `memoize()` calls the
  function once per argument and takes a function for its cache key.

Keeps read and accepted into the prose baselines for these files: "provided
no handler and no `catch()` sits between" (the absence is the condition),
"To run `greet()`, a caller now has two options" (a count bounded by its
purpose), exercise 6's statement, and the two "measured" sentences.

## Considered and declined

- The opening's "If you forget to declare an Effect, the check fails." The
  check covers an Effect that a `yield from` relays, and an Effect performed
  directly passes. The lines are Bruce's, the chapter's thesis, and chapters
  44 and 47 state the limit, as Effects Propagate now does at the point
  where the check is shown.
- Aligning Dependency Injection with chapter 39's catalog, which calls
  *Service Locator* "the usual alternative to *Dependency Injection*". This
  chapter defines DI by its goal and treats the service locator as its
  simplest form, and "Constructor injection is the stronger, more common
  form of DI" is a recorded line. The 2026-11-06 sweep had "a service
  locator, the usual alternative to injection" in the lead-in; the fourth
  review's rewrite of that lead-in dropped the clause. Restoring it is one
  clause.
- "Every function called from there passes the dependency onward as a
  parameter." Too broad for a constructor, which stores the dependency. It
  sits between two ruled lines and sets up the EMS sentence after it.
- "A class that subclasses both satisfies each at once, and at runtime it
  counts as a failure." A subclass of `Async` and `Exception` would be
  answered as a request, since `run_async()` tests `Async` first. Nobody
  writes that class.
- "`memoize()` is the one decorator that gives a second `run()` a result."
  It holds when `memoize()` is outermost and the first run returned.
  Chapter 47 owns those conditions.
- "For the opposite mistake ... `ty` reports an `unused-coroutine`
  warning." True of the bare statement, the mistake the sentence describes.
  An assigned and unused coroutine gets no warning.
- "A failure leaves the error channel in one of two ways." `retry()`
  replaces the error type; it does not empty the channel.
- The ZIO sentence in A Missing `yield from`, "in a `for` comprehension it
  is the `<-` binding". The sentence gives the fix, which is right. The
  zio-direct documentation describes `.run` and has no rule about an
  Effect left as a bare statement.
- "A handler answers the Abilities `supply()` gives it." `supply()` gives
  the handler instances, and the handler's type holds the Abilities. The
  sentence reads either way.
- A sentence on `reporter`'s annotation in `catch_score.py`. It would read
  the annotation aloud.
- "Without the annotation, `ty` stops checking the requests." `ty` infers
  `Unknown` for every unannotated function, generator or not. The line is
  recorded and true.
- Solutions: the exercise 1 demo that supplies `Scripted` (the solution
  says so), exercise 2's "reports an error at any of those functions"
  (recorded line), exercise 8's `memoize()` clause (recorded line) and
  "between attempts" (chapter 47's wording), and the opening "Each listing
  below is self-contained".
- Exercises for the sections that have none: The Simplest Effect, One
  Effect at a Time, Built-in Dependencies, Dependency Injection, the two
  `sleep()` subsections, Catching Is Not Handling, and Emptying the
  Channels. Eleven exercises is the chapter's size, and each new one needs
  a solution ladder.

## Notes on other chapters

- Chapter 45, A Generator in the Middle: "a handler answers the requests
  `supply()` gives it" has the wording of the Layering Handlers sentence
  above.
- Chapter 47, lines 172 and 180: "Each tool in the library is a version of
  `drive()`" and "Every tool in the library packages those two calls".
  `success()`, `need()`, `as_type()`, and the schedules drive nothing.
- Chapter 47's "`run()` Builds a Loop per Call" shows the same
  `RuntimeError` as this chapter's `inside_a_loop.py` and measures what
  Where to Call `run()` states. This chapter now links it. Whether both
  chapters keep the `RuntimeError` demonstration is a call for chapter 47's
  next review.

## For the session

- `tip self-reference-report` lists two SR002 lines with no verdict, in
  chapters 26 and 31, both links to chapter 22. Neither comes from this
  review; `tip grounding-triage` settles them. The three sentences this
  review changed that link another chapter draw no finding.
- `tip prose` prints one stale `internal-names` entry,
  `pizza_builder.py::PizzaBuilder.no_cheese`, from chapter 26.
- The `edit-start-46` pass is still open.
