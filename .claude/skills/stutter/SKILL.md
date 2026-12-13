---
name: stutter
description: Find and fix word stutters. A prose word beside its own code-span form ("The next `next()`", "without a `return` returns `None`"), one verb said of two or three different things in a sentence ("`close()` returns the value the generator returned ... and the call returns"), and a prose noun and a code variable of one spelling naming different things in one paragraph ("`job`" the loop variable against "the job" the generator). Each candidate is read aloud, tested for whether the two occurrences do different jobs, and reworded with words the passage already has. Use when asked to remove stutters, echoes, or word repeats from a chapter (or the book). The argument names chapters by number or name, optionally followed by `section "<heading>"`; no argument means all of Chapters/.
---

# Stutter: one sound, one job

A stutter is a word that recurs within a few tokens of itself doing a
different job the second time, so the reader hears one sound and has to
re-sort what it points at.
The case that started this pass (chapter 45, 2026-11-07):
"The next `next()` links that frame back into the call stack."
Bruce called it awkward: the adjective "next" and the function `next()`
sit side by side, the font is the only thing separating them, and read
aloud the phrase stutters.
The fix was "The call that resumes the generator links that frame back
into the call stack", which also covers `send()` and `throw()`.
Bruce shortened it by hand on 2026-11-15 to "Resuming the generator
links that frame back into the call stack": a gerund for the action,
which also drops the first of the fix's two "call"s.
Read a repair for the echo it brings in.
The scan he asked for next found two more in the chapter.
"`close()` returns the value the generator returned while handling
`GeneratorExit`, so the driver prints `closed`, and the call returns"
said "return" of three different things, `close()` handing a value
back, the generator's `return` statement, and the call completing;
now `close()` "hands the driver the value".
A walk of `task_runner_send.py` wrote "`job`" (the loop variable) in one
sentence and "job" (the generator) in the next, and "so that `job`
leaves `ready`" read as a purpose clause once the font stopped
separating the words; now the paragraph says "job" in prose throughout.

The shape is rare.
The book-wide sweep that day read 1,311 candidates in 93 files and
reworded 56; a pass that rewrites a tenth of its hits has gone wrong.
This pass edits `Chapters/NN_*.md` prose only;
code blocks, `#:` output markers, headings, and quoted material stay.
Given a `Solutions/<chapter>/README.md`, it edits that file's prose the
same way, except the block quote under each `## N.` heading, which
`tip statements` copies from the chapter; a stutter there is fixed in
the chapter's exercise.

Before you run one of the report-only checks this skill names
(`tip stutter`), read its section in `tools/PROSE_CHECKS.md`: what the
rule matches, its repair, and its judged keeps. Read "Accepting hits
into a baseline" there before any `-accept`.

## Mechanical candidates

Run `tip stutter CH=NN` first (`tools/word_stutter.py`) and keep the
hits inside the scope.
It keeps no baseline, so every hit prints every time.

- `[CODE!]` and `[CODE]`: a prose word within three tokens of a code
  span holding the same identifier; `!` means adjacent or one apart.
- `[STEM~]`: a stem in two inflections within three tokens in one
  sentence ("returns ... returned", "resumes ... resuming"), the tier
  most often worth rewording.
- `[STEM=]`: the same form twice ("the generator ... the generator"),
  mostly the topic noun named again, which the antecedents rule
  prefers to a pronoun; judge these from the context line.
- `[MIXED]`: one spelling used as a prose word and as a lowercase
  code span anywhere in one paragraph, the `job` shape, printed once
  per paragraph with a snippet of each occurrence. A Python keyword
  (`class` beside "the class") is skipped, a builtin a variable can
  shadow (`next`) is not. Most hits name one thing in two fonts ("the
  tolerance" beside `tolerance`), a keep; the first survey
  (2026-11-07) read 177 and found five, each a verb beside a variable
  of that spelling or an ordinal beside a name ("`announce()` calls
  every responder ... `calls` shows that both assignments called",
  "under a second name ... `second`").

The scan is a floor.
A sentence boundary stops the `[CODE]` and `[STEM]` window; a link's
text is hidden; a pair joined by "and", "or", "to", "but", "than", or
a preposition is dropped.
`ARGS="--window 4"` widens the gap by one token (the `close()` sentence
needs it), at about a third more candidates.
A same-shape stutter noticed while reading a paragraph is a hit.

## The test

1. Read the sentence aloud, with the code span read as its identifier.
2. Name the job each occurrence does: the part of speech, the thing it
   names, the subject it is said of.
3. If the two jobs differ and the repeat makes the reader re-sort them,
   reword.
   If the repeat carries structure or names one thing consistently,
   keep.
4. Before rewording a claim about a listing, open the listing and
   confirm which thing each occurrence names.
   A rewrite that names the wrong thing is worse than the stutter.

## Reword when

- A prose word sits beside its own identifier in a different role: an
  adjective beside the function ("the next `next()`"), a verb beside
  the keyword ("a function that finishes without a `return` returns
  `None`" became "reaches the end of its body returns `None`"), a verb
  beside a method of that name ("[Inheritance] shows `Derived.show()`
  printing" became "In [Inheritance], `Derived.show()` prints"), a noun
  beside a variable of that spelling that names a different thing
  ("binds the inner instance, `instance` always holds" became "binds
  the inner object to `instance`, that class variable always holds").
- One verb is said of two or three subjects in one sentence ("The same
  file runs, and the interpreter runs its busiest paths" became "The
  interpreter runs the same file and executes its busiest paths").
- Two compounds share a word in one phrase and the reader hears a
  third sense ("`timeit` times with `time.perf_counter()`" became
  "`timeit` uses `time.perf_counter()`"; "times each variant five
  times" became "in five rounds").
- A noun and a verb of one stem in one clause ("each claimed cell turns
  green in turn" became "in that order"; "the `gc.collect()` call runs
  that collector" became "makes that collector run").
- A `Done when:` criterion with the shape ("runs its body `times`
  times" became "as many times as `times` holds"; "six draws" beside
  `Oval.draw` became "six random shapes"); the criterion is prose the
  pass owns.
- A verb and a variable of one spelling in one paragraph, the
  `[MIXED]` finds: "`again` calls `cube_if_even()` in the filter ...,
  then calls it again ... `calls` shows the order" (Solutions 16),
  "`trace` prints the value ... but the trace reports the wrong
  result" (chapter 14), and a collective noun that is also a member
  of its own list ("The full set is `bool`, ..., `set`, and
  `frozenset`", chapter 13).

## Keep when

- A deliberate parallel: "the yield channel and the return channel",
  "the Moore shape and the Mealy shape", "one state at a time, one
  transition at a time", "Choosing the factory chooses both halves".
- The topic noun named again where a pronoun would have two
  candidates: "a generator function creates the generator. The
  generator body runs later."
  Never trade a repeated noun for a pronoun that could point two ways,
  and never for a synonym: the book uses one name per thing, and
  elegant variation is a worse fault than the repeat.
- A function or listing whose name is the verb it performs, in subject
  position: "`tg.cancel()` cancels every task", "`squares()` yields
  squares", "`flatten.py` flattens nested lists", "C's `round()` rounds
  half away from zero".
- A definition or an identity: "an empty set is `set()`", "`Effect` is
  an alias for", "the `trace` decorator traces calls" where the
  sentence introduces `trace`.
- A plural beside its singular doing the distributive job: "a list of
  tuples, one tuple per case"; "`n` entries, each new entry evicts".
- A compound term beside its head word: "the type checker types each
  field", "a return type the type checker reads", "the `class`
  statement declared the class".
- A quoted diagnostic, an output line, a heading, a bold step label in
  a Solutions ladder ("**Accept any factory.** `build_shapes()`
  accepts"), a book title, and the exercise statement itself, which is
  Bruce's wording.
- A code-font word beside the prose word for the same thing in the
  same role: "every move in `MOVES`", "each `runner.run()` call runs
  one coroutine".

When the test is close, keep.

## The repair

The repair uses words the passage already has.

- Replace one occurrence with the thing's role, the noun the sentence
  is about, or a gerund for the action ("The next `next()`" became
  "The call that resumes the generator" and then, in Bruce's hand,
  "Resuming the generator"; `close()` "returns" became "hands the
  driver").
- Give each occurrence its own clause when one verb carries two
  subjects.
- Delete the occurrence the sentence does not need ("the skipped side
  effect" after "skips the `print()`" became "the side effect").
- Choose one form, prose or code, for a thing the paragraph names both
  ways, and use it throughout: code font when the sentence is about
  the variable or the call, prose for the object it stands for.
- Never introduce a synonym for a technical term.
  A verb the chapter already uses for the action is fine ("executes"
  beside `run()` in chapter 47, which uses it twice more).

## After the edits

1. `uv run tip verify-ch CH=NN` (reflows, syncs, gates).
2. `uv run tip prose CH=NN`: a `NEW` hit on a sentence the pass wrote is
   a sentence to fix; a `stale` entry paired with a `NEW` whose flagged
   word is unchanged is a re-keyed keep, accepted with the scoped
   `tip <check>-accept CH=NN`.
   A rewrite that adds "no", "nothing", "has no", or "whatever" draws a
   watch-words hit of its own: two sweep agents had to reword twice.
3. Read `git diff Chapters/`: a changed `#:` marker means an edit
   strayed into code.
4. Commit the chapter and any baseline files together.

## Report

Each rewrite as `path:line` old -> new, abbreviated to the changed
words, then the keeps grouped by the shapes above with counts, then the
close calls either way.

## Accrued shapes

Shapes Bruce flags that the catalog above lacks go here, with the
sentence, the date, and the repair.

- (none yet beyond the three chapter 45 cases, 2026-11-07)
- 2026-11-13, chapter 45: a predicate repeated across sentences for
  two cases ("the `await` expression evaluates to that result" ...
  "and the `await` expression evaluates to the `Future`'s result";
  Bruce: "echoes an earlier sentence in the paragraph so it confuses
  me"). The scan's window stops at the sentence, so read each
  paragraph that walks two cases for a clause said of both, and state
  it once after both ("In both cases ..."). C78 in
  `bruce_edit_db.md`; the cohesion skill has the repair.
- 2026-11-13, chapter 45: a derived word beside its keyword.
  "each of those three returns an awaitable for the caller to
  `await`" (Bruce: "kind of hard to read"). "Awaitable" and `await`
  are one stem in two forms three tokens apart, and the scan compares
  whole identifiers, so it printed nothing. The noun added no fact:
  an awaitable is a thing to await. Say the action once, with its
  actor: "the caller must `await` a call to any of the three".
  Read for `awaitable` near `await`, `iterable` near "iterate",
  `callable` near "call", and `hashable` near "hash".
- 2026-11-19, chapter 44: a heading lifted from the sentence under
  it.
  "### Languages in This Family" over "Languages in this family
  include Koka, Flix, Eff, Effekt, and Unison." (Bruce pasted the
  pair: "LANGUAGES IN THIS FAMILY / Languages in this family").
  Claude had written the heading that hour from the sentence's first
  four words, and "this" in a heading points at nothing.
  A heading added to existing prose is a noun phrase for the topic,
  and the sentence under it then opens on other words: "### The
  Native Family" over "Languages with native Effects include ...".
  Read every heading a pass adds together with the line under it.
  Keep a term and its definition ("## Lazy Evaluation" over "*Lazy
  evaluation* computes a value only when something needs it"), the
  book's usual way to open a section on a term.
  C106 in `bruce_edit_db.md`.
- 2026-11-26, `HighLevel.md` (the repo-root overview): a noun named
  again to carry one property.
  "Others depend on the world outside your program, and that world
  keeps changing." became, in Bruce's hand, "Others depend on the
  ever-changing world outside your program."
  The second clause held no event and no object, only a property the
  world has all the time, so an adjective before the noun says it and
  the noun appears once.
  The two "world"s sit five tokens apart, outside the scan's window,
  so grep the scope for `, and (that|this|the) ` and read each hit
  for a noun the sentence has used.
  Keep the clause when it chains a new fact onto the noun: an event,
  an identity, or a contrast ("a value, and that value becomes the
  result of the `yield` expression"). The book has 45 of those, and
  they are the "topic noun named again" keep above.
  C110 in `bruce_edit_db.md`.
- 2026-12-12, Solutions 47 exercise 7: a function's code span as the
  sentence's verb.
  "`catch()` the failures that retrying cannot help, and convert
  each one to a value that is not an exception" (found in the pass
  Bruce asked for with "do the suggestions"; the reading is
  Claude's).
  Code font and the call parentheses say "a function", the grammar
  asks for an action, and the reader sorts the word twice.
  No pass owned the shape; this one's test comes closest, a code
  span doing a prose word's job.
  Write the verb in prose and keep the span as a noun: "write a
  function that catches the deterministic failures and converts each
  one". Or write the call the reader makes: the exercise's hint,
  "`catch()` the `RetryError`", became "and then with
  `catch(RetryError)`".
  Keep a keyword with no parentheses, which the book uses as a verb
  ("the caller must `await` a call to any of the three").
  The scan is quiet, so grep the scope for
  `` `[a-z_]+\(\)` (the|a|an|each|every|that|it) `` and read each
  hit for a span in verb position. Both trees held three sites, all
  about `catch()`.
  C116 in `bruce_edit_db.md`.
