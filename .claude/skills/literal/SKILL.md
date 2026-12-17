---
name: literal
description: Replace figurative language with a statement of what the machinery does. Every metaphor, image, or personification standing in for a mechanism becomes the mechanism, named with its actor and its event. Use when asked to make a chapter (or the book) literal, or to remove metaphors. The argument names chapters by number or name; no argument means all of Chapters/.
---

# Literal language: say what the machinery does

The book explains mechanisms,
and a metaphor in place of a mechanism asks the reader to decode an image
and then guess which mechanism it stands for.
Orwell's first rule covers it
("never use a metaphor, simile, or other figure of speech
which you are used to seeing in print"),
and the book's own edits show the replacement every time:
not a shorter sentence, but a more specific one.
"`__getattr__()` trades that for reach" became
"`__getattr__()` gives up that check to forward every method,
including ones added later."
The metaphor was two words; the mechanism is a clause;
the clause is what the reader needed.

This pass never shortens prose for its own sake
and never makes a sentence more abstract.
Its one move is to replace an image with the event it stands for.
It edits `Chapters/NN_*.md` prose only;
code blocks, `#:` output markers, and quoted material stay untouched.

Before you run one of the report-only checks this skill names (`tip watch-words`), read its section in `tools/PROSE_CHECKS.md`: what the rule matches, its repair, and its judged keeps.
Read "Accepting hits into a baseline" there before any `-accept`.

## The test

For each verb or verb phrase that is not the plain name of an action,
ask two questions.

1. **Is it the documented term?**
   A word that Python's documentation, the typing PEPs, or the
   standard library uses for this exact thing is literal,
   whatever its origin.
   *Raise* and *catch* an exception, *bind* a name, *hook*,
   *wrap*, *forward*, *delegate*, *fall through*, *shadow*,
   *mangle*, *leak* (memory), *thread*, *pool*, *stack*, *queue*,
   *pipe*, *stream*, *sandbox*, *fixture*, *mock*, *stub*
   are all terms, not figures. Keep them.
2. **What actually happens?**
   Name the actor and the event.
   If the literal sentence says more than the image did,
   it is the right sentence.
   If you cannot say what happens without the image,
   the image was hiding a claim the chapter never made,
   and the fix is a block in a deep review, not a rewording here.

## Where figures hide

**Motion and place standing for control flow.**
Code does not travel. It runs, returns, raises, calls, forwards, reports.

- "the check lands before the loop"
  becomes "the check runs before the loop"
- "the error surfaces as `RecursionError`"
  becomes "the error is reported as `RecursionError`",
  or better, name who reports it:
  "Python reports it as `RecursionError`"
- "`Need[Dough]` and `Need[Oven]` travel up through `yield from`"
  becomes "`yield from` carries the inner Effect's abilities to its caller"
  (the verb "carries" is the documented behavior of `yield from`,
  which relays what the inner generator yields)
- "the failure bubbles up to `run()`"
  becomes "the failure propagates out of every frame to `run()`",
  since *propagate* is the term the exception documentation uses
- "the guarantee is lost at the hop through the surrogate"
  becomes "the checker cannot see a method that `__getattr__()` supplies"

**Force and physical work standing for an effect.**
*Fires, trips, bites, hits, breaks, bolts on, bakes in, wires up,
plugs in, sands off, chews through.*

- "the trap fires on the first attribute access"
  becomes "the first attribute access calls `__getattr__()`,
  which reads the missing name and calls `__getattr__()` again"
- "the decorator bolts a registry onto the class"
  becomes "the decorator adds the class to a registry"
- "the rule is baked into the type"
  becomes "the type declares the rule"
  or "the checker enforces the rule from the annotation"

**Commerce standing for a consequence.**
*Costs, buys, pays, earns, trades, cheap, expensive, the price, the bargain.*
A measured cost (time, memory, a benchmark, a line count) is literal
and stays.
A rhetorical one names nothing:

- "`@final` costs one decorator and protects everyone who runs the checker"
  becomes "`@final` is one decorator,
  and the checker reports an override of `run()` before the program runs"
- "the abstraction buys you nothing here"
  becomes "the abstraction adds a class and removes no line of caller code"
- "that is the price of `__getattr__()`"
  becomes "that is what `__getattr__()` cannot do"

`bruce_edit_db.md`'s R2 already cuts a running tally of costs;
this category handles the single figurative "cost" that R2 leaves.

**Perception standing for verification.**
A type checker does not see, notice, or look through anything.
It verifies, reports, accepts, rejects, infers, narrows.

- "the version a type checker can see through"
  becomes "the version whose calls the checker verifies,
  because `p.f()` reaches a declared method with a declared return type"
- "the checker is blind to the swap"
  becomes "the checker cannot report the swap,
  because both implementations satisfy `Behavior`"
- "`ty` notices the missing method"
  becomes "`ty` reports the missing method"

**Personification standing for a rule.**
Code does not want, know, care, expect, promise, trust, or forget.
The exception is *expect* in its typing sense
("the parameter expects a `str`"), which the checker's own messages use.

- "the proxy knows nothing about the implementation"
  becomes "the proxy names no method of the implementation"
- "the annotation promises a `Console`"
  becomes "the annotation declares a `Console`"
  (the `deep_review_db.md` note on *promise* applies:
  Python readers map it onto `Future`)
- "the registry forgets an unregistered class"
  becomes "the registry never held the class"

**Containers and gaps standing for a limit.**
*A hole in, a gap, closes the gap, escapes the net, slips past, inside the type.*

- "identity has the same gap"
  becomes "identity is the same limit:
  delegation forwards the methods, not the type"
- "a `@runtime_checkable` `Protocol` does not close that gap"
  becomes "a `@runtime_checkable` `Protocol` does not change that"
- "an exception raised where no `@throws` wraps the body slips past the type"
  becomes "an exception raised where no `@throws` wraps the body
  is not in the type"

## Vague descriptions

The same test applies to a phrase that is not a figure but an
abstraction: an abstract noun, a pointer phrase, or a verdict standing
where the sentence could say what the machinery does. The reader asks
"which arrangement?", "what work?", "the same as what?", "better
how?" and the sentence does not answer. Replace the phrase with what
the reader would observe: the value, the call, the frame, the line of
output, the diagnostic, the field. Bruce named the shape on chapter
45's "states the arrangement" (2026-10-22) and had the book swept for
it the same day, about 150 edits in 47 chapters.

Calibration pairs from that chapter:

- "so the annotation states the arrangement and a type checker
  enforces it" becomes "so the annotation says which kind of value
  each channel carries, and a type checker rejects a value on the
  wrong channel".
- "`next()` and `send()` do that work" becomes "`next()` and
  `send()` run the body".
- "Resuming continues the existing computation" becomes "Resuming
  runs the body from that position, with every local variable intact".
- "The driver receives one more question and the same shape of
  trace" becomes "..., and the trace gains one more `request` line
  and one more `ask()` line" (checked against the two listings'
  markers).
- "`Iterator[int]` describes the same one-way generator and reads
  better" becomes "... without relying on the defaults".
- "That loop silently discards every sent value" becomes "discards
  every sent value, and nothing reports the loss".

Usual carriers: "the arrangement", "the same thing", "the same
way", "that work", "the job", "the right thing", "the details",
"the rest", "something", "many times", "the machinery", "the
logic", "the behavior", "properly", "correctly", "handles", "deals
with", "takes care of", "reads better", "is cleaner", "is
simpler", "the point", "matters", "as expected", "the problem".
None is a hit on its own. The test is whether the sentence leaves the
reader to supply what the code does. A phrase whose referent is in the
sentence before or after it, or in the listing beside it with no
competing candidate, is fine; so is a judgment that sits beside its
mechanism ("easy to confuse", followed by what the two share), and a
term the chapter defines ("a conversation", "a description of
work"). Every rewrite that states a fact about a listing is checked
against the listing first; the sweep found sentences whose referent
was not in the listing at all (chapter 45's "exhausted answer
source", in a listing whose answers are a `dict`).

## Boundaries

- **Terms stay.** The first test above is decisive.
  When in doubt, search the Python documentation for the word;
  if the docs use it for this thing, keep it.
- **A dead metaphor in a heading stays unless the section is being edited
  anyway.** A renamed heading changes its anchor,
  and every cross-reference must follow (`heading_links.py` gates it).
- **Quoted material and GoF's own vocabulary stay.**
  "Smart reference", "virtual proxy", and a quoted sentence
  keep their words.
- **Bruce's "we" stays.**
  The book addresses the reader as "you", and new prose uses "you"
  unless "we" clearly reads better in that sentence.
  A "we" already in the chapter is Bruce's choice, like his em-dashes:
  do not change it to "you", however the sentence is otherwise rewritten.
- **Do not replace an image with an abstraction.**
  "The check lands before the loop" is not fixed by
  "the check occurs prior to the loop";
  it is fixed by naming who runs the check and when.
- **Do not add hedges.** The literal sentence states what happens.
  If the original hedged ("can cost", "tends to bite"),
  decide whether the hedge was real
  (a condition the chapter should name) or decorative (drop it).
- **The Accrued patterns in `activate`'s SKILL.md apply here too**,
  since an activated verb must be literal.
  Never trade a passive for a figure, and never trade a figure for a passive.
- **Check the exemption records first.**
  `deep_review_db.md` in the repo root carries standing exemptions
  and the note on *promise*.

## Verify and report

Touched prose gets `tip reflow CH=NN` (Semantic Line Breaks),
then `tip verify`, then read `git diff Chapters/`:
a changed `#:` marker means an edit strayed into code, so investigate it.
Report the figures you replaced as before/after pairs,
and separately list any you kept as documented terms
when the call was close, with the documentation that settles it.
Bruce reviews the diff and commits himself.

## Accrued patterns

Figures Bruce has flagged that the categories above do not name yet.
When he identifies a new one,
add it here as a bullet with a before/after pair,
and it becomes part of every future pass.

- "`__getattr__()` trades that for reach" becomes
  "`__getattr__()` gives up that check to forward every method,
  including ones added later" (`d1ec3ac4`).
- "That verification stops at the proxy" becomes
  "Calls on the proxy get no such check" (`458530ea`).
- "the version a type checker can see through" becomes
  "`p.f()` reaches a declared method with a declared return type,
  and the checker verifies it" (`458530ea`).
- "Each has a cost, and each protects against" becomes
  "Each guards against" (`74d84ea3`).
- "The registry also never forgets:" becomes
  "The registry also never removes an entry:" (`40323f50`).
- "hides the problem by throwing the builder away on the same line that
  creates it" becomes "never shows the problem, because it keeps no
  reference to the builder after `build()` returns" (`40323f50`).
- "each implementation picks a side" becomes
  "each implementation chooses one behavior or the other" (`40323f50`).
  These three are R10 in `bruce_edit_db.md`: a judgment or figure about a
  mechanism becomes the mechanism.
- "The split pays off when you swap the controller" becomes
  "Splitting the controller out lets you swap it" (`e5613e31`).
  "Pays off" and "pays for itself" are a cost figure: write what is
  gained ("saves time", "delivers its speedup"), or "beneficial",
  "justified", or "a better choice" where the sentence weighs the
  construct against an alternative. Bruce's rulings (2026-10-09):
  "worth its cost" and "worth its machinery" keep the cost figure,
  "worth having" is awkward, and it is "a better choice", never
  "the better choice". Tier 3 in `tip watch-words` since that day,
  when the fourteen in the book were fixed.
- "`close()` is how a driver ends a generator early" becomes
  "To end a generator early, a driver calls `close()`" (2026-11-09,
  Bruce: "I don't like the hand-waviness of 'is how'"). "X is how",
  "is where", "is when", or "is why" with a thing as X hides the verb
  that relates X to the clause: lead with the purpose and make the
  action the verb (R60), or state X's part ("by calling `close()`", "in a `TaskGroup`", "at
  `right`"), or give X its verb ("An assignment makes a name local").
  Keep an abstraction whose content the clause is ("The difference is
  how many places you edit") and a pronoun connective ("which is
  why"). R59 in `bruce_edit_db.md`; `is how` is Tier 2 in
  `tip watch-words`.
- "A `yield` inside a `finally` clause draws the same `RuntimeError`"
  becomes "If a generator yields inside a `finally` clause, `close()`
  raises a `RuntimeError` with the message shown for `stubborn()`"
  (2026-11-09, Bruce: "'draws' is
  confusing"). "Draws" with an exception or a diagnostic as its object
  is "attracts" in a book where `draw()` sketches shapes. It makes the
  offending code the subject, hides the actor, and replaces the verb
  the book taught. Name the actor with that verb: `close()` or Python
  raises an exception, the type checker reports a diagnostic. The
  offending code becomes the condition or the place ("on that line",
  "when you pass it"). Never "produces" for a `yield`, which produces
  values. Keep the literal sense and "draws a distinction". R62 in
  `bruce_edit_db.md`; the shape is Tier 2 in `tip watch-words`.
- **A part the design lacks does not "disappear".**
  "so each state receives the data it needs and the machine object
  disappears" (Bruce, 2026-11-12: "??").
  Nothing on the page disappears: the generator design never had a
  machine object, and the reader asks which object, and from where.
  "Disappears", "vanishes", "goes away", and "is gone" read as plain
  verbs, and the positive pass reaches for them to replace "needs no".
  Say which construct in this design does the part's job, in the words
  of both listings: "parameters and locals hold the data that
  `VendingMachine` keeps in attributes".
  Keep the verb for a thing a narrated step removes from the page.
  Grep the scope for the four verbs. C68 in `bruce_edit_db.md`.
- **An action credited to a clause that performs none.**
  "The `for` loop's `except` catches the `StopIteration` from a job
  that finishes before its first `yield`, and drops that job" (Bruce,
  2026-11-13: "the StopIteration comes from next(job), and the
  sentence makes it sound like this is an active thing ... the
  append() never occurs because of the StopIteration").
  The `except` body is `pass`, so no statement drops anything: the job
  is absent from `ready` because the exception left the `try` before
  `append()` ran. "Drops", "discards", "removes", "filters out", and
  "ignores" each promise a statement. Find it in the listing. When
  the listing has none, the effect is a statement that did not run,
  so write the call that raises, the statement the exception skips,
  and the state that results: "`next(job)` raises `StopIteration` ...
  the exception arrives before `append()` runs, and that job stays
  out of `ready`". Name the call as the source of the exception
  ("`next(job)` raises"), not the object it was called on ("the
  `StopIteration` from a job").
  Keep the verb where a statement performs it (`del`, `pop()`,
  `remove()`, a comprehension's `if`).
  Grep the scope for `except`, `pass`, and `continue`, and read each
  sentence against its line. C73 in `bruce_edit_db.md`.
  The intransitive form is the same fault (Bruce, the same day:
  "'leaves' is a strange way to put it" on "and the job leaves
  `ready`"): a thing that "leaves", "exits", or "drops out of" a
  container did nothing, and a statement removed it, often several
  lines earlier. Give that statement the verb: "`popleft()` has
  already removed that job from `ready`, and the `continue` skips the
  `append()` that puts a job back". Add `leaves?` to the grep; the
  transitive "leaves `x` as it was" is a keep.
  An argument as the subject of "raises" is the object form again
  (2026-12-12, chapter 47, in a pass Bruce asked for; the reading is
  Claude's): "An unhashable one, such as a `list`, raises a
  `TypeError` at the call" became "A call with an unhashable
  argument, such as a `list`, raises a `TypeError`". The argument
  raises no exception: `lru_cache` hashes it when the memoized
  function is called. Grep the scope for `raises` and read each
  subject for a value, an argument, a key, or a field.
- **An expression evaluates to a value.**
  "the `await` expression takes that value and the coroutine keeps
  running" (Bruce, 2026-11-13: "'takes' is unclear").
  "Takes" has three readings here: accepts an argument, removes the
  value from the `Future`, or has it as its result. The Python
  reference's verb is "evaluates to", and the chapter uses it for
  `yield from` ("it evaluates to the helper's return value").
  An expression "takes", "gets", "picks up", or "receives" nothing;
  write "evaluates to", and keep the noun the sentence already used
  ("that result" after "has its result", not "that value").
  Both sites were Claude's, written to avoid repeating "result" and
  to show the result does not arrive through `send()`. The first aim
  was elegant variation, and the second is carried by the
  `send(None)` in the same sentence.
  Grep the scope for `expression` and for `takes (its|that|the) value`.
- **An argument named in place of its effect.**
  "A Python iterator ends, so the `next()` call in the `match`
  statement takes a default of `""`" (Bruce, 2026-11-13: "which means
  it returns "" instead of StopIterator?").
  The sentence names the argument and leaves its effect to a reader
  who knows the API. Say what the call does without the argument, then
  what it does with it: "`next()` on an iterator with no more items
  raises `StopIteration`. The `next()` call in the `match` statement
  passes `""` as a second argument, and `next()` returns that default
  when `chars` has no more characters". Where the listing has the same
  call without the argument, say what happens there too.
  Keep a bare mention when the chapter taught the argument's effect
  under that name or the next sentence states it.
  In a walkthrough, read each sentence about a call's argument,
  default, or keyword against this test. C83 in `bruce_edit_db.md`.
- **A feature that "reaches" a version.**
  "`yield from`, which reached Python 3.3 in 2012" became, in Bruce's
  hand (2026-11-15, chapter 45), "`yield from`, adopted in Python 3.3
  (2012)".
  "Reached" is a figure of travel with no actor,
  the family of "ships" and "lands" on the don't-use list.
  Write the adoption, or give the PEP the verb
  ("PEP 492 added `async`/`await` to Python 3.5 in 2015").
  Keep a value that reaches a number and execution that reaches a line.
  Grep the scope for `reach(ed|es)? (Python|[0-9])`.
  C87 in `bruce_edit_db.md`.
- **A check equated with the act it checks.**
  "If you forget to declare a dependency, the check fails. If you
  forget to supply one, the check fails. Those two checks are the
  Effect tracking and delayed binding of a full EMS. In Stateless,
  the type checker performs both." (Bruce, 2026-11-16, chapter 46:
  "Does the type checker perform delayed binding?")
  It does not. A caller binds a dependency by supplying it, and the
  type checker reports a dependency left unsupplied.
  "Are" made a check the same thing as the act it checks, and "both"
  then handed the act to the checker.
  The sentence passes every claim check that asks whether the outcome
  holds, since both checks do fail in the type checker.
  Put the checker in front of the act's own verb ("the type checker
  binds the dependency"). When that sentence is false, give the check
  "enforces" or "verifies", and give the act its actor in the same
  passage: "Those two checks enforce the Effect tracking and the
  delayed binding of a full EMS. The type checker ensures that you
  declare each Effect and supply each dependency."
  The second sentence is Bruce's (2026-11-17). The first repair gave
  the acts and the check a sentence apiece and joined them with
  "both"; his puts the checker in front of "ensures that" and the
  reader in front of both acts.
  Keep an identity that holds: a test that is the specification, a
  type check that is the whole of a property.
  Grep the scope for `checks? (is|are) the` and
  `checker (performs|does|provides|supplies|binds)`.
  C89 in `bruce_edit_db.md`.
- **"Builds on".**
  "Stateless builds on generators." (Bruce, 2026-11-16, chapter 46:
  "'builds on' is awkward; 'implemented using' or something like
  that")
  The phrase is a figure of construction, and it leaves the relation
  to the reader: implemented with, extends, requires, runs on.
  Name the relation with the verb for it.
  A library and its mechanism: "Stateless implements Effects using
  generators"; "frameworks such as FastAPI's `Depends` use it".
  "Using" is Bruce's word (2026-11-17, over the first repair's
  "with"): after a noun, "with" can attach to the noun ("Effects with
  generators"), and "using" attaches to the verb.
  A listing that adds to an earlier one "extends" it or "adds" the
  new part to it.
  A chapter that needs an earlier one "uses" or "assumes" what that
  chapter taught.
  Keep the literal sense, a thing constructed on another ("building
  one that holds 0" is a different verb, to build).
  `tip watch-words` lists the phrase as Tier 2 (since 2026-11-16), so
  `tip verify-ch` fails on a new one.
  R70 in `bruce_edit_db.md`.
- **"Leaves open".**
  "`need(SomeClass)` is an Effect that produces an instance of
  `SomeClass` and leaves open what supplies that instance:" (Bruce,
  2026-11-17, chapter 46: "awkward")
  The phrase says a thing is undecided, and its object ("what
  supplies") names neither the thing nor who decides it.
  Ask who decides. When the sentence before says so ("code outside
  the requesting function answers the `Need`"), cut the clause.
  Otherwise state the decision with its actor, or say what remains:
  "The type records which Abilities each layer leaves open" ->
  "After each layer, the type lists the Abilities still to supply."
  Keep the literal sense, a file or a stream left open.
  Grep the scope for `leaves? open`.
  C95 in `bruce_edit_db.md`.
- "C++11 deprecated its lists and put a single bit in their place:
  whether a function can throw an exception." (Bruce, 2026-11-19,
  chapter 44: "'a single bit' is confusing and less clear than using
  'noexcept'")
  "A single bit" measures how much the construct says and gives the
  reader nothing to look up. `noexcept` is a keyword on a function's
  declaration, and no bit appears in the source.
  Write the construct's keyword or name, then what it states: "added
  the `noexcept` keyword, which states whether a function can throw
  an exception."
  A language the book does not teach gets the same treatment: the
  name is what a reader searches for.
  Keep "bit" and "flag" for a real one, a boolean in a listing or a
  command-line option.
  C101 in `bruce_edit_db.md`.
- "Standard practice combines the first and third, the `Result` and
  the `NonZero` type." (Bruce, 2026-11-19, chapter 44: "is it?")
  An appeal to practice is a claim about what programmers do, and
  nothing on the page supports it. In Python most code that validates
  input raises an exception; parsing into a narrow type and returning
  a `Result` is what the book teaches.
  Ask whose practice. When the answer is "the book recommends it",
  cut the phrase and say what the design does or where it applies:
  "The first and third approaches, the `Result` and the `NonZero`
  type, combine where input enters the program."
  Keep a practice the field holds and a reference would confirm ("The
  standard solution is a thread-safe queue").
  Grep the scope for
  `(standard|common|usual|accepted|typical) (practice|approach|way|solution|answer|fix)`.
  C102 in `bruce_edit_db.md`.
- "A language with built-in Effects intercepts an Effect where it
  runs." and "Scala cannot intercept an Effect at the point where it
  runs, the way a native handler does." (2026-11-26, chapters 46 and
  44, proposed on the Framing Proposals page and approved by Bruce.)
  "Intercept" leaves the reader to work out who catches what, and an
  Effect "runs" in the handler, after the thing the sentence is
  describing.
  Say what the language does with the call: "transfers execution from
  the line that requests an Effect to a handler". For a library, say
  what an ordinary call does: "a Scala call runs the function it
  names, at the line where you wrote it. A library cannot send that
  call to a handler".
  Keep chapter 44's `except` analogy ("A handler intercepts an Effect
  and decides what it means"), which has the transfer in the next
  paragraph, and a special method that intercepts attribute access
  or construction, the reference's own verb.
  Grep the scope for `intercept`.
  R73 in `bruce_edit_db.md`.
- **A mechanism keeps the verb the passage gave it.**
  "`retry()` then counts any returned `Exception` as a failed
  attempt", and then, two and four sentences on, "so `retry()` treats
  it as a fresh failure" and "`retry()` sees a success and stops
  after one fetch" (2026-12-12, chapter 47's "What Retry Cannot
  Judge", written by Opus 5.5 and read at Bruce's request; the
  reading is Claude's).
  The three verbs are one act: `retry()` matches the returned value
  against `case Exception()`. A reader who meets three verbs looks
  for three acts, and "sees" and "fresh" are figures besides.
  Repeat the passage's verb at each later step: "so `retry()` counts
  all three attempts as failed", "`retry()` counts a `str` as a
  success and stops after one fetch".
  "Perception standing for verification" above speaks of the type
  checker. This is the same figure for a runtime function, at the
  step the passage exists to explain.
  Keep "sees" for a function that receives values ("`drive()` sees
  two requests"), "reads" for one that reads data ("`archive()`
  reads the clock twice"), and "treats X as Y" where the passage has
  given the act no other verb.
  Grep the scope for `(sees|reads|treats)` after a code span.
  The same passage had an adjective standing for the test: "return an
  ordinary value in its place" became "return a value that is not an
  exception", since the chapter calls a caught exception a value and
  "ordinary" excluded nothing a reader could name.
  C77 (sighting 2) and R10 in `bruce_edit_db.md`.
- **A figure replaced by a fact the page has not stated.**
  "The generators in this chapter travel one way" became "produce
  values without receiving any" in the clarity pass of 2026-09-06, and
  Bruce flagged the result (2026-12-16, chapter 22: "confusing").
  The new words were literal. The fact behind them, that a generator
  can receive a value, was nowhere in the chapter.
  After you replace a figure, find the sentence on the page that
  states what the figure stood for. If there is none, write it, and
  let the old sentence say what the reader needs at that point.
  C86 (sighting 2) in `bruce_edit_db.md`.
