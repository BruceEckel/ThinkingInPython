---
name: positive
description: Say what happens, not what does not. A paragraph that makes the reader build an image and then cancel it, several times over, gets restated in positive form, keeping only the negatives that carry the claim. Use when asked to remove negatives from a chapter, or to state it positively (or the book). The argument names chapters by number or name; no argument means all of Chapters/.
---

# Positive: state what happens

To understand a negative, a reader builds the positive picture and then
cancels it.
One cancellation costs nothing.
Four in a paragraph, and the reader is assembling and discarding images
faster than the paragraph delivers information,
which is why a technically clear passage can still be exhausting.
Strunk's Rule 11 says to put statements in positive form,
but it is one rule among eighteen in the `elements-of-style` pass,
which is how a paragraph carrying eight negatives went through that pass
unchanged.
This one does nothing else, so it counts.
Bruce's principle (2026-10-04), which this pass serves: "The human
brain does not automatically understand negative statements. It
requires extra effort to analyze a negative statement and turn it from
what it is excluding to what it actually means. I would like to avoid
this extra effort as much as possible."
So the count test below finds the dense paragraphs first, and the
per-negation test then applies everywhere: a single accidental
negation with a positive form turns around too.
It edits `Chapters/NN_*.md` prose only;
code blocks, `#:` output markers, and quoted material stay untouched.

Start a chapter with `tip negatives CH=NN`, and use
`tip negatives ARGS="--top 20"` for the whole book.
The tool counts the family below per paragraph and lists the dense
ones, so read those first.
A listed paragraph is a candidate for the test, not a fault:
many of its negations may be the claim.

Before you run one of the report-only checks this skill names (`tip negatives`, `tip watch-words`), read its section in `tools/PROSE_CHECKS.md`: what the rule matches, its repair, and its judged keeps.
Read "Accepting hits into a baseline" there before any `-accept`.

## The test

Read a paragraph and count its negations.
Count the whole family, not just the word "not":

- **Plain**: not, no, never, nothing, none, nobody, neither, nor
- **Prefixed**: un-, in-, im-, non-, dis-, -less
- **Verbs that mean "did not"**: omit, lack, fail, avoid, refuse, miss,
  skip, ignore, stop, prevent
- **Nouns that mean "did not"**: omission, absence, failure, lack
- **Comparative**: less than, fewer than, other than, rather than,
  short of
- **Restrictive**: only, merely, just, at least, nothing but
- **Concessive**: all the same, even so, still, nevertheless, anyway
- **"Without" plus a gerund**: without deriving, without naming

Three or more in a paragraph, or two inside one sentence, marks the
paragraph for a rewrite first.
A paragraph under that count still gets each negation asked the
question below (since 2026-10-04; before that, two or fewer passed).

Then ask of each one: is this negation the claim, or is it an accident
of how the sentence came out?
Only the accidents change.

## How to turn one around

**Name the positive term.**
English usually has a word for the negated thing.

- "does not remember" becomes "forgets"
- "does not have many" becomes "has few"
- "did not pay attention to" becomes "ignored"
- "is not able to" becomes "cannot", and better, name what it does
  instead

**Say what happens, not what fails to.**
The strongest version of this rule.
The sentence describing a failure usually knows what did occur:

- "a concrete factory that omits `make_obstacle()` constructs with no
  error and raises an exception only when something calls the missing
  method"
  becomes "Constructing a concrete factory that supplies only
  `make_character()` succeeds, and the error waits until something calls
  `make_obstacle()`."
- "An `@abstractmethod` fails at instantiation ... and at least reports
  the omission before any call happens"
  becomes "An `@abstractmethod` moves that error earlier, to the
  constructor."

**Name the excluded item's fate.**
An `only` before a code span hides a negative (the other members do
not), and the first repair, "X and not Y", states it.
The better repair says what becomes of Y:

- "`hasattr()` catches only `AttributeError`" becomes "`hasattr()`
  catches `AttributeError` and lets every other exception propagate"
- "a double that overrides only `print()`" becomes "a double that
  overrides `print()` and inherits `input()`"
- "answers only `Need[Console]`" becomes "answers `Need[Console]` and
  leaves `Need[Clock]` open", not "and not `Need[Clock]`"
- "reads its argument without changing it" is still a negation;
  "reads its argument and leaves it as it was" is the positive

**Delete a negation that only hedges.**
"at least", "all the same", "even so", "still" often soften a claim the
sentence should make outright:

- "The checker verifies conformance all the same" becomes "The checker
  verifies conformance", or the clause goes entirely when a later
  paragraph makes the same point.

**Cut a negative preview.**
A paragraph that says what something does not do, ahead of a listing
that shows what it does, is spending negation on material the reader is
about to see stated positively.
Let the later passage carry it.

## What stays

- **The negation that is the claim.**
  "Python does not need a `Factory` class nested in every shape" is the
  point of its paragraph.
  So is "no error to signal it", "nothing imported the module that
  defines the class", and "`make()` never reads it".
  These are the book's findings, not accidents of phrasing.
- **Traps and warnings.**
  Part of what this book teaches is what a construct fails to guarantee.
  Those paragraphs are legitimately dense in negation, and the count
  test flags them; check whether each negation carries a distinct fact
  before touching one.
- **Half of a real contrast.**
  "a convention rather than concealment" needs both halves.
  So does "the mistake, not the model".
- **Code, always.**
  `NotImplementedError`, `is not`, `not in`, `None`, a `no_cheese()`
  method: identifiers and listings are outside this pass.
- **A negation with no positive term.**
  "not a data class" has no single word. Leave it rather than invent
  one, or restate the sentence around what the thing *is*.
- **A list of negations that is a definition.**
  "It has no side effects: no printing, no file or network access, no
  mutation" and "The test needs no `capsys`, no monkeypatching, and no
  mock" enumerate what the definition excludes, and each item is a
  distinct fact.
  The count test flags them; the per-item test clears them.
- **The deliberate two-beat contrast.**
  "The `list()` copy looks redundant. It is not." and "Failures never
  vanish. They relocate." are rhythm the author chose, with the
  positive half present.
  Leave a contrast whose second beat supplies the positive; rewrite one
  that stops at the negation ("The `Any` is not laziness." with no
  second beat became "The `Any` is there to let ...").
- **A negation that names what an `only` excluded, when no positive
  fate exists.**
  "governs `total()`, not the caller" replaced "covers only
  `total()`'s side" in the 2026-10-04 sweep, and the next sentence
  says what the caller keeps, so the "not" stays as half of that
  contrast.
  Where Y's fate can be stated ("leaves `Need[Clock]` open",
  "inherits `input()`"), state it: see "Name the excluded item's
  fate" above (`bruce_edit_db.md` R9 and R24).
- **Bruce's "we" stays.**
  The book addresses the reader as "you", and new prose uses "you"
  unless "we" clearly reads better in that sentence.
  A "we" already in the chapter is Bruce's choice, like his em-dashes:
  do not change it to "you", however the sentence is otherwise rewritten.
- **Check the exemption records first.**
  `deep_review_db.md` in the repo root carries standing exemptions,
  and `bruce_edit_db.md` carries the promoted editing rules.

## Boundary with the neighboring passes

- `elements-of-style` carries this as Rule 11 among eighteen. If it had
  caught the paragraph, there would be nothing here; in practice its
  attention goes to needless words and active voice.
- `activate` fixes voice and register. A passive sentence and a negative
  sentence are different failures, and a passage can have both.
- `straighten` fixes the architecture of a sentence. Turning a negation
  around often shortens a sentence enough that `straighten` has less to
  do, which is why this pass runs first.

## Verify and report

Touched prose gets `tip reflow CH=NN` (Semantic Line Breaks),
then `tip verify`, then read `git diff Chapters/`:
a changed `#:` marker means an edit strayed into code, so investigate it.
Report per paragraph: the negation count before and after, and the
negations kept with the reason each carries its own claim.
Bruce reviews the diff and commits himself.

## Accrued patterns

Negation shapes Bruce has flagged that the families above do not name
yet. When he identifies a new one, add it here as a bullet with a
before/after pair, and it becomes part of every future pass.

- **The appositive summary noun with a negative relative.**
  "a job no parameter can do", "a case no listing here builds".
  The negation is one of four stacked costs, so the repair is
  structural.
  `straighten`'s Accrued patterns carries the full entry and the
  before/after pair.
- **A negative pronoun as the subject of a verb.**
  "Nothing calls `throw()` on the first booking, so `list()` runs it to its end and no `except` clause runs"
  (Bruce, 2026-11-12: "what is this 'Nothing' that is calling throw()?").
  The reader looks for the actor and finds none.
  Ask what does run and write that with its real actor:
  "`list(book())` drives the steps with `next()`. Each `yield from` finishes normally, and every step runs to its end."
  Turning it into the object form ("receives no `throw()`") is the same fault.
  `tip watch-words CH=NN` lists `nothing`, `nobody`, and `no one` before a verb as Tier 2; C61 in `bruce_edit_db.md`.
  The shape is most often written outside a prose pass, in a sentence added with a listing change, so apply the test there too.
- **A limiter that puts the negation back.**
  "`list(book())` drives the steps with `next()` alone" (Bruce, 2026-11-12: "We can leave off the 'alone'").
  "Alone", "only", "just", and "nothing but" tell the reader an alternative is excluded and leave them to find it.
  Cut the limiter when the passage has not yet named the alternative, or names it in the next sentence.
  Keep it when the exclusion is the claim and the alternative is on the page. C62 in `bruce_edit_db.md`.
  The test is deletion: read the sentence without the limiter.
  "`book()` creates every `undo` generator, and an `undo` body starts only at `[1]`" lost its "only" the same day,
  because the next sentence ("The successful run finishes without reaching `[1]`") carried the contrast.
  `tip watch-words CH=NN ARGS="--tier 1"` lists every `only`.
  When the exclusion is the claim and the excluded thing is off the page, say where the whole comes from:
  "`double()` depends on its argument alone, and it cannot fail" (Bruce, 2026-11-17, chapter 46: "don't we have a rule about 'alone'?")
  explained "pure", and the paragraph had named no dependency for "alone" to exclude.
  "`double()` computes its result from its argument" carries the exclusion in a positive verb.
- **"X with no Y" for a thing that nothing handles.**
  "An input with no `case` leaves the state's `while` loop running, so the machine stays in that state"
  (Bruce, 2026-11-12: "'with no case' is negative and confusing").
  The phrase gives the input a possession it lacks, and the fact is a relation: no `case` in the `match` matches it.
  State the positive case first, then name the rest as "any other":
  "An input that matches a `case` returns the next state, which ends the loop.
  After any other input, the loop runs its `yield` again and reports the state's name."
  The construct that produces the behavior gets a sentence as its subject, named as the listing writes it:
  "Each state's `while True` loop keeps the machine in that state."
  Keep "with no" for a property of the thing itself ("a function with no parameters", "`f()` with no arguments").
  `tip watch-words` skips a `no` after a preposition, so grep the scope for `with no`. C66 in `bruce_edit_db.md`.
- **A trailing "rather than X" that restates a contrast the passage has made.**
  "The annotation describes that returned object rather than how the body reads."
  (Bruce, 2026-11-16, chapter 46: "awkward")
  Three sentences up, the paragraph says "Python decides generator-function status from the body alone".
  The tag tells the reader an alternative is excluded, as a trailing "instead" or "only" does,
  and here the paragraph had already named it.
  Delete the tag and reread: "The annotation describes that returned object."
  The positive sentence is complete.
  The tag also set a noun phrase against a clause, and "how the body reads" is a figure for what the body contains.
  Keep "rather than" where it alone marks the substitution, and between two bare verb phrases ("return a description rather than raise an exception").
  Keep it too where the tag is the one place the passage states the alternative, most often a clause set against a clause of the same form ("describing what the system does rather than how to build it"); the book read that day kept all six other sites for that reason.
  Grep the scope for `instead[.,:]` and `rather than (how|what|where|when|whether)`. C54 in `bruce_edit_db.md`.
