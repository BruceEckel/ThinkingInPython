---
name: ambiguity
description: Find and fix sentences that have two readings. A count or ordinal the listing offers two ways to count ("the first three runs"), a word carrying two senses in one passage ("run", "state", "call"), a modifier or relative clause that can attach to two heads, a coordination or a negation whose scope is open, a definite noun the listing has several of ("the `yield`"), a comparison or an ellipsis missing its second term, a connective with two senses ("once", "since", "as"). Each candidate is tested against the listing and rewritten so only the true reading survives. Use when asked to disambiguate a chapter, remove its ambiguities, or find double readings (or the book's). The argument names chapters by number or name, optionally followed by `section "<heading>"`; no argument means all of Chapters/.
---

# Ambiguity: one reading per sentence

An ambiguous sentence is grammatical, true under one of its readings,
and invisible to every gate.
The reader who has the listing in view picks a reading,
and when the listing supports the other one the sentence is false for that reader.
The case that started this pass (chapter 45, 2026-11-04):
"In the first three runs the exception arrives in place of a value"
stood after `throw_close_basics.py`, a listing with three `g = worker()` generators and four tagged resumptions.
The writer counted the tags, and under that count the sentence was true.
The chapter counts generators everywhere else ("In the second run, `drive()` sees two requests"),
and under that count "the first three runs" meant all three, including the one that gets no exception.
The section's last sentence, "Every run leaves the generator `GEN_CLOSED`",
was true under the generator count alone.
The fixes cited the tags ("At `[1]`, `[2]`, and `[3]` the exception arrives in place of a value")
and named the unit ("All three generators end in `GEN_CLOSED`").

The other prose passes each own one species of this fault.
`antecedents` owns pronouns and stand-in nouns.
`tip positional` owns a pointer at a listing line.
`straighten` owns a sentence whose subject is held open.
The `[SAME]` survey rule owns a "same" with nothing compared.
This pass owns the rest, and it runs the one test below over every sentence that counts, compares, coordinates, modifies, or limits.
It edits `Chapters/NN_*.md` prose only;
code blocks, `#:` output markers, headings, and quoted material stay untouched.
Given a `Solutions/<chapter>/README.md`, it edits that file's prose the same way,
except the block quote under each `## N.` heading, which `tip statements` copies from the chapter;
an ambiguity there is fixed in the chapter's exercise.

Before you run one of the report-only checks this skill names (`tip positional`, `tip sentence-shapes`, `tip possessives`, `tip stranded`, `tip pointers`, `tip watch-words`, `tip overclaims`), read its section in `tools/PROSE_CHECKS.md`: what the rule matches, its repair, and its judged keeps.
Read "Accepting hits into a baseline" there before any `-accept`.

## The test

1. Read the sentence as a reader who has the listing above it and the paragraph before it, and nothing else.
   The writer's intention is not available to that reader.
2. Write down each reading.
   If no second reading comes, move on.
3. Check the listing for which reading is true.
   Count what the sentence counts; run the listing from `build/examples` under `uv run` when the claim needs it.
4. If the readings agree, leave the sentence.
   If one reading is false, or the two differ, rewrite so only the true one survives:
   name the unit, move the modifier beside its head, repeat the shared word, place the limiter, supply the missing term.

The rewrite is a more specific word that the passage or the listing already uses,
never a parenthesis that explains which reading was meant
and never a hedge.

## Mechanical candidates

Run these first and keep the hits inside the scope.
Each line is a candidate, and the test decides;
most of the book's hits read one way.

- `tip positional CH=NN ARGS=--survey`: `count+unit` is a count on an execution noun (run, round, attempt, pass, resumption, trace, exchange),
  the `survey count+unit` lines are the same shape on `call` and `time`,
  and `construct xN` and `ordinal+span` are definite or ordinal pointers at a listing that has several of the thing.
  `survey alternative` (2026-11-08) is a sentence in a walkthrough paragraph that names a construct the listing lacks, with no marker word;
  it sees the opener of an alternative, and the continuation shape below is read by hand.
- `tip sentence-shapes CH=NN ARGS=--survey`: `[SAME]`, `[SAME+NEW]`, `[PAIR]`, `[TWO]`, `[AND+REL]`, and `[REL+AND]`.
  `[REL+AND]` (2026-11-11) is a relative clause that ends on its verb directly before a conjunction and a second verb; it has no judged list, so every hit prints.
  `[HEAD]` (2026-11-15) is a compound term shortened to its head noun ("the channel" in a file whose terms are "the Ability channel" and "the error channel"); it prints the head (`[HEAD] channel: ...`) and is judged like `[SAME]`.
  It fires only for a noun the file rarely uses outside its terms, so the head-noun grep in Accrued shapes (2026-11-13) still finds the rest, such as "the loop" in a chapter with an event loop and `for` loops.
  `[VERB+OBJ]` (2026-11-18) is a rule's verb with a second, generic object: one sentence of a paragraph says "declare each Effect" and another says "declare a dependency".
  It prints the verb, both nouns, and the rule sentence (`[VERB+OBJ] declare: dependency / Effect: ... | rule: ...`).
  Run the claim with the rule's noun; write that noun when the claim holds, and keep a contrast or a consequence the passage draws.
  It sees a rule only when the object carries "each", "every", "all", or "any", so the by-hand list of each rule verb's objects (Accrued shapes, 2026-11-18) still covers a rule stated another way.
  `[SAME+NEW]` (2026-11-09) is a "same" on a noun that no line in the 30 above uses, and it prints the noun (`[SAME+NEW] separation: ...`);
  ask "same as what?" and check that the passage called the thing by that noun.
  The survey prints only the `[SAME]`, `[SAME+NEW]`, and `[TWO]` hits not yet judged and ends on `K survey, J judged` (`[ADD]` is judged the same way; `[PAIR]` and `[AND+REL]` are default rules with the ordinary baseline).
  After the read, `tip sentence-shapes CH=NN ARGS=--survey-accept` records the keeps in `tools/data/sentence_shapes_survey_baseline.txt`.
  The accept takes in every unjudged hit in the chapter and its Solutions file, so a pass over one section reads the rest of that list first,
  or records one rule at a time with `ARGS="--survey-accept --rule SAME"`, which leaves the other rules' hits unjudged.
- `tip possessives CH=NN` and `tip stranded CH=NN`: an elided head noun, which the reader supplies from two candidates.
- `tip pointers CH=NN`: `antecedents` reads these; take only what that pass left.

## Where a sentence gets two readings

**A count with two units.**
An ordinal, a cardinal, or a quantifier on an execution noun: run, pass, attempt, round, call, time, step, case, iteration.
A listing offers several things to count:
its top-level driver calls, its tagged lines, its generators or objects, its printed lines, the repetitions inside one call.
Test: count the unit each way the listing allows; if the counts differ, the sentence is ambiguous.
Fix: name the unit ("all three generators", "the second `run()` call", "three repetitions of `save_user()`"), or cite the tags.
An ordinal has the same fault when the listing offers two orders:
"finishes when the last generator beneath it finishes" (the last to finish, or the lowest in the chain?)
became "finishes when every generator beneath it has finished".
Chapter 47 said "The same schedule that governed three attempts now governs three runs"
after pages where "run" counted `run()` calls, over a listing with one `run()`;
the repair names the repeated function.

**One word, two senses in one passage.**
A word the code uses as a name and the prose uses as an ordinary word:
"run" (Stateless's `run()` and executing), "state" (the *State* pattern and a generator's state),
"call" (a call expression and the act of calling), "yield" (the keyword and the handing over),
"generator" (the function that contains `yield` and the iterator it returns),
"driver", "handler", "return", "pass", "answer".
Test: does the passage use the word in both senses within a few sentences?
Fix: keep the word for the sense the code gives it and choose another for the other sense ("executes", "a resumption", "the machine's position").
The italic pattern-name rule already separates *State* from state.

**A modifier with two heads.**
A prepositional phrase, a participle, or a relative clause that can attach to two nouns or to a noun and a verb:
"the value of the generator that finished" (the value finished, or the generator?),
"resumes the generator with `send()` twice" (two resumptions, or two `send()` calls?),
"prints the name in the handler" (prints inside the handler, or the name stored there?).
Test: attach the modifier to each head and read each result.
Fix: move the modifier next to its head, or split the sentence so each head keeps its own.

**A coordination with open scope.**
"old tests and docs", "a handler or a driver and a generator".
Test: bracket the "and" or "or" each way.
Fix: repeat the shared word ("old tests and old docs"), move the shared word to the end, or split.
The verb form of this shape is a relative clause that ends on its verb directly before the conjunction:
"The driver holds the generator `outer()` returned and calls `throw()` on it" (does `outer()` call, or the driver?).
The clause's verb and the main clause's second verb sit on either side of "and", so the reader joins them under the clause's subject.
A code-span subject and a dropped "that" make it worse, since nothing marks where the clause starts.
Fix: give the second verb its own sentence, move the relative clause to the end of its sentence,
or replace the clause with the name the listing gives the thing ("The driver calls `g.throw()`").
Use the name with no sentence to introduce it: "`g` is `outer()`'s generator" reads the listing's `g = outer()` aloud, and R47 cuts it.
`tip sentence-shapes CH=NN ARGS=--survey` lists it as `[REL+AND]`; about half its hits are a real coordination inside the clause ("one value that every instance reads and writes"), which stays.
A second verb form is a shared object that arrives after the second verb, when the first verb also reads with no object:
"A driver that holds the outermost generator stops and cleans up every generator beneath it" (the driver stops?).
Test: cover the sentence from the conjunction on. If what is left is a complete sentence, the reader has taken it as the claim.
Fix: give the first verb its object at once, with the thing that acts as the subject
("One `close()` call on the outermost generator stops that generator and every generator beneath it, and each one runs its cleanup").
The keeps are a first verb meant with no object ("the script runs and prints") and a set pair ("opens and closes a file"). C60 in `bruce_edit_db.md`.

**A negation or a limiter with open scope.**
"every driver does not answer", "all generators are not closed",
and "only", which limits whatever it stands next to:
"the first `send()` accepts only `None`" and "only the first `send()` accepts `None`" are different claims.
Test: say what the "not" or "only" limits under each placement.
Fix: put the limiter directly before the word it limits,
and prefer the positive statement (the `positive` pass's territory when a paragraph is full of them).

**A definite noun the listing has several of.**
"the `yield`" over a body with two, "the generator" when two are live, "the exception" when two are raised, "the handler", "the loop".
`tip positional`'s `construct` rule lists the keyword cases; this covers nouns and names.
Test: count that thing in the listing.
Fix: the detail that identifies it (`yield "recovered"`, "the inner generator", "the `TypeError`"), or a `[n]` tag.

**A comparison or an ellipsis missing its term.**
"runs faster", "the same way", "does too", "likewise", "the second does as well", "twice as much",
and "the other" far from its pair.
Test: supply the missing term; if two candidates fit, the sentence is ambiguous.
Fix: write the term.

**A connective with two senses.**
"once" (one time, or as soon as), "since" (because, or from the time), "as" (while, or because),
"while" (during, or whereas), "then" (next, or therefore), "when" (whenever, or at the moment),
"however" (nevertheless, or no matter how: "stays with its target until that generator finishes, however many `next()` calls that takes" reads as a contrast until "many" arrives; chapter 45, 2026-11-08).
Test: substitute each sense.
Fix: the connective with one sense ("after", "because", "during", "whereas", "one time").
For the concessive "however", a universal over a count or a manner, state the independence or name the range
("as `n` grows", "at any depth of delegation", "whether the block completed or raised an exception", "whether you then take 100 items or one"),
or drop the clause where the verb already says the thing holds still; rule R58 in `bruce_edit_db.md`.
`tip watch-words CH=NN` lists it as Tier 2 and skips the contrastive "However," with its comma.

**An alternative in the walkthrough's register.**
A paragraph narrates the listing, and a sentence in it says what a construct the listing lacks does, in the plain present with no marker:
"A `for` loop treats `StopIteration` as the normal end of the loop, so it discards the exception" under a listing whose driver is a `try` statement (chapter 45, 2026-11-08).
Two readings: the listing's next step, or the road not taken.
The second sentence of an alternative is the usual site:
the opener is framed ("Writing the fix as `type(self).total += 1`", "An `__init__()` that assigns `_value_`")
and the continuation is bare ("`C().show()` then runs `B`'s version", "The lookup table then stays keyed by the tuples"),
and the bare sentence often contradicts the listing's `#:` output.
Test: is the sentence true of the listing on the page? If not, does a word in it, or an earlier sentence of the paragraph, say so?
Fix: the lightest frame that carries over: what it replaces ("With a `return` at the match in place of the `break` at `[1]`"),
a condition ("If `__init__()` assigns `_value_`"), "In that version", a gerund subject, or a tie to the listing's choice ("because a `for` loop would discard the exception").
Keep a general fact that holds for the listing too, and a continuation whose opener in the same paragraph is a real conditional.
Rule R57 in `bruce_edit_db.md`; the `alternative` pass (`.claude/skills/alternative/SKILL.md`) owns the paragraph-by-paragraph read, so this pass takes only the sentence it meets while testing for a second reading.

## Boundaries

- **Readings that agree mean no change.**
  The goal is one reading per sentence, not a noun repeated in every sentence.
- **A reading no reader with the listing can take is not a reading.**
  The test is the reader in step 1, not a parser.
- **No gloss, no hedge.**
  The fix is a word the passage or the listing already uses.
  If no such word exists, the sentence has a different problem; note it in the report.
- **Every claim a rewrite makes is checked against the listing first.**
  The 2026-09-01 sweep found nine factual errors in rewrites that skipped this.
- **Pronouns go to `antecedents`, listing lines to a `[n]` tag, a held subject to `straighten`, a dense paragraph of negatives to `positive`.**
- **Quoted diagnostics, headings, Bruce's "we", and his em-dashes stay.**

## Working a chapter

1. Run the mechanical candidates and keep those inside the scope.
2. Read each listing's prose region with the listing in view,
   and apply the test to every sentence that counts, compares, coordinates, modifies, or limits.
3. For a count or a definite noun, count in the listing; for a claim, run the listing.
4. `uv run tip verify-ch CH=NN`, then `uv run tip prose CH=NN`:
   read each `NEW` and `stale` pair, fix or accept with the scoped `tip <check>-accept CH=NN`,
   read `git diff Chapters/` for a changed `#:` marker, and commit the chapter with its baseline files in one commit.

## Report

One line per rewrite: the sentence before and after, the two readings, and which one the listing supports.
List the candidates read and kept, each with its single reading.
Name the shapes that found nothing.

## Accrued shapes

Shapes Bruce flags that the catalog above did not name, dated, with the sentence.

- 2026-11-04, chapter 45: a count with two units.
  "In the first three runs the exception arrives in place of a value", over three generators and four tags.
  Added as the first shape and as `tip positional`'s `count+unit` rule.
- 2026-11-08, chapter 45: an alternative in the walkthrough's register.
  "A `for` loop treats `StopIteration` as the normal end of the loop, so it discards the exception and loses the return value", under `drive_by_hand.py`, whose driver is a `try` statement.
  Added to the catalog, as R57, and as `tip positional`'s `survey alternative` rule;
  the book-wide read that day (brief in `build/alt-2026-11-08/`) found most hits in the second sentence of an alternative, where the opener's frame had lapsed.
- 2026-11-08, chapter 45: a concessive "however" read as the contrastive adverb.
  "each `yield from` stays with its target until that generator finishes, however many `next()` calls that takes" (Bruce: "unclear usage of 'however'").
  Added to the connective entry above, as R58, and as a Tier 2 watch word; the book sweep that day rewrote all 39 concessive sites.
- 2026-11-09, chapter 45: "the same X" with its second term unnamed.
  "`close()` raises the same `RuntimeError`, `generator ignored GeneratorExit`" (Bruce: "same as what").
  The second term was the run of `stubborn()` in the listing above, and the message after the noun read as the term.
  At every "the same X", ask "same as what?" with the sentence, the one before it, and the adjacent listing in view.
  Rewrite when two candidates fit, when the term is further away than that, when a phrase after the noun poses as the term, or when nothing is compared:
  "`close()` raises a `RuntimeError` with the message shown for `stubborn()`".
  Keep a term in the sentence, a single adjacent candidate, and the idioms. Rule R63 in `bruce_edit_db.md`; the `[SAME]` survey lists only the nothing-compared shape, so read every "same" in the scope.
  The read of the 42 close calls that day added two tests.
  Was the noun after "same" introduced? "The same separation", "the same hazard", and "the same machinery" each named a thing the passage had described and never called that, so the repair says what the thing is.
  Are the two things the same? "The same `Queue`" stood beside a listing that uses a `PriorityQueue`, and "the same guard" joined two different `isinstance()` tests; check the claim against the listing as for any other claim.
  Two repairs joined the list: where the thing is no longer than the pointer, write the thing ("with `metaclass=Singleton`"), and where the second term is the sentence's own "each" or "every", put it before an appositive ("makes the same call on each element, `element.accept(visitor)`").
  The first test became the `[SAME+NEW]` survey rule the same day. Its first run had 117 hits and 20 rewrites, most of them a second noun for a thing the passage had named:
  "the same generic caretaker" for `History`, "the same question" for a request, "the same model" one sentence after "this design", "the same guarantee" one sentence after "the rule".
  Use the passage's noun. The keeps are a summary noun for the sentence before ("Gradual typing faced the same problem").
  The 96 keeps of that run are in the rule's baseline, so a pass reads only a sentence written or edited since.
  `[SAME]` joined that baseline the same day, after a reread of its 143 hits in context: 139 kept, 4 rewritten.
  Three of the 4 were the first test again, in places `[SAME+NEW]` is quiet by design, so the read still applies it by hand.
  A command is quiet: "Add `ContextDecorator` only when the same bracket should also wrap whole functions", one sentence after "one setup, one teardown", is now "the same setup and teardown".
  A cognate in another sense inside the 30 lines is quiet too: "moves the same declaration" under "Declaring that a design should have low coupling" is now "moves that description", after "It describes what a caller needs";
  "makes the same substitution" under a quoted "Liskov Substitution Principle" is now "does the same".
  So is "the same shape", a quiet noun: check that the sentence before or after says what the shape is.
  The fourth was the second test: "The weapon ranking is a cycle. ... The same cycle appears at the group level" named a second, different cycle, and is now "A second cycle appears at the group level".
- 2026-11-11, chapter 45: a relative clause's verb, a conjunction, and the main clause's second verb.
  "The driver holds the generator `outer()` returned and calls `throw()` on it" (Bruce: "jumbled").
  The catalog's coordination entry showed nouns only, `[AND]` needs two subjects, and `[AND+REL]` needs a comma and a second subject, so no pass and no tool saw it.
  Added to the coordination entry above, as C59, and as the `[REL+AND]` survey rule; the first book-wide run had 19 hits and 10 rewrites.
- 2026-11-12, chapter 45: a verb that reads with or without an object, a conjunction, a second verb, and then the object both share.
  "A driver that holds the outermost generator stops and cleans up every generator beneath it with one call" (Bruce: "it sounds like the driver stops").
  `[REL+AND]` is quiet because the relative clause ends on a noun, and that noun before "stops" gives a second false clause, "the outermost generator stops".
  Added to the coordination entry above and as C60. No tool lists it: grep the scope for
  `\b(stop|start|end|run|close|open|resume|return|finish|move|change|fail)e?s? (and|or|then) \w+` and apply the cover test to each line.
  The grep of both trees that day had about 55 lines and this one site.
- 2026-11-12, chapter 45: a modifier that narrows a true claim.
  "`copy.deepcopy()` and `pickle` both raise a `TypeError` on a suspended generator" (Bruce: "because a suspended generator cannot be copied? can a generator in any state be copied?").
  The reader takes "suspended" as the boundary of the claim and infers that an unstarted or finished generator copies.
  A probe showed the same `TypeError` for a generator in every state, so the modifier was the case the writer had in mind, not a condition.
  The repair states the full range, then the fact that puts the passage's case in the range, then the consequence:
  "raise a `TypeError` for every generator, started or not. A machine in this design is a generator, so a program cannot copy it or save it."
  The first repair ended "so a program cannot copy or save a machine that is paused in a state" and drew the same question
  (Bruce: "Only a Machine, or any generator? If it's not paused can it be copied?"): the modifier had moved to the consequence.
  Apply the test to the repair before the commit.
  For each restricting adjective or participle on the object of a claim about what Python does (suspended, started, frozen, empty, nested, async), run the claim on the other case.
  Keep the modifier when the other case differs, and say how. The claim check passes these sentences because they are true. C70 in `bruce_edit_db.md`.
- 2026-11-13, chapter 45: a trailing appositive after "X starts Y".
  "`asyncio.run()` starts the `asyncio` event loop, a driver like
  `task_runner()`" (Bruce: "is run() or the event loop the driver?").
  A noun phrase after a comma can rename the object beside it or
  sum up the whole clause, so a role noun there has two candidates:
  the subject that acts and the object it acts on. The appositive
  gets a sentence with its own subject: "`asyncio.run()` starts the
  `asyncio` event loop. The event loop is a driver like
  `task_runner()`". Where the role is split between two parts, say
  so ("with the work divided between the loop and its tasks") and
  keep the role verb for one of them ("each task resumes one
  coroutine", not "drives", C67).
  Grep the scope for `, an? \w+ (like|that|which|for)` after a verb
  with a code-span subject and object.
- 2026-11-13, chapter 45: a list of shared members that omits one the reader knows.
  "A coroutine object has `send()`, `throw()`, and `close()`, as a
  generator does" (Bruce: "but no next()?").
  The chapter drives every generator with `next()`, so the reader
  counts three of four and cannot tell an omission from a difference.
  Probe the second thing for the missing member and say what it does:
  "It is not an iterator, so `next()` on a coroutine object raises a
  `TypeError`, and each `asyncio` task starts and resumes one
  coroutine with `send(None)`".
  For each "as X does", "like X", or "the same methods as", list what
  the chapter has taught X to have and compare.
  R75 in `bruce_edit_db.md`.
- 2026-11-13, chapter 45: "through" as path or as means.
  "It drives a coroutine through a task" (Bruce: "does this mean
  through the steps of a task, or via a task").
  After a verb of motion or control (drive, run, step, walk, send,
  pass), "through X" first reads as the path travelled, and the book
  uses it that way ("drive it through a sequence of inputs", "drives
  an object through a known set of states").
  For the means, give each actor its own verb: "The loop runs tasks,
  and a task holds one coroutine: the task calls `send(None)` on its
  coroutine". "Via" and "by way of" only swap the preposition and
  leave the reader to work out who calls what.
  Grep the scope for `through an?` after those verbs.
  This was Claude's third repair of one paragraph in a session, each
  flagged in turn, so a repair is reread as a new sentence under every
  shape in this catalog before it is committed.
- 2026-11-13, chapter 45: a compound term shortened to its head noun.
  "The event loop is a driver ... The loop keeps a queue of the tasks"
  (Bruce: "the event loop?").
  "Event loop" is a term, and "the loop" in this chapter is a `for`,
  a `while`, or an `async for`, so the short form has a second
  candidate at every use, however near the full term sits.
  Write the full term each time: "The event loop keeps a queue",
  "the event loop puts the task back".
  Claude's super-prose pass over the section an hour earlier saw the
  clash at "The loop ends when `__anext__()` raises" and fixed that
  one sentence, the minority sense, while writing two new "The loop"
  sentences for the event loop. When one use of a word is changed
  for a clash, grep the scope for every other use of the word.
  For each compound term in the scope (event loop, type checker,
  class attribute, stack frame), grep for its head noun alone.
  C67 in `bruce_edit_db.md`, sighting 4.
- 2026-11-13, chapter 45: a condition clause with its other branch unstated.
  "an `await` on a `Future` is a `yield` when the `Future` is still
  waiting for its result" (Bruce: "sounds like there's another option
  as well?").
  A "when", "if", or "unless" on a claim about what Python does is
  C70's narrowing modifier in clause form. Probe the other branch.
  Here it differs, so both get a sentence, the short case first:
  "If the `Future` has its result, the `await` expression takes that
  value and the coroutine keeps running. If the `Future` is still
  waiting for its result, the `await` is a `yield`."
  Grep the scope for `when`, `if`, and `unless` after a main clause
  whose verb is "is" or a behavior verb, and ask what the other
  branch does.
  The two branches take "If", not "When" (Bruce, the same hour:
  "would 'if' be better than 'when' here?"): "when" reads as a time,
  and the paragraph's next sentence opens on a real time, "When the
  result arrives". One of two alternative conditions is "if"; an
  event that comes later in the run is "when" (R40).
- 2026-11-13, chapter 45: "alone" as "only this" or as "unaided".
  "`AsyncIterator` supplies an `__aiter__()` that returns `self`, so
  `Countdown` defines `__anext__()` alone" (Bruce: "not sure what
  'alone' means here").
  R27 writes "X alone" for an `only` on a verb's object. At the end of
  a clause the word can also attach to the subject, and it does when
  the sentence names a helper.
  Test: put "by itself" after the subject. If the sentence parses and
  means something else, say what becomes of the excluded item:
  "`Countdown` inherits that method and defines `__anext__()`".
  `tip overclaims CH=NN` lists every "X alone"; read each one whose
  subject is a class or a function and whose sentence names a second
  class or function. R27's Keep-when has the record.
- 2026-11-15, chapter 45: a bare "frame" where the passage has two kinds.
  "A `yield` suspends one frame, the frame of the function that
  contains the `yield`. A function that the generator calls runs in a
  frame of its own and cannot suspend the generator's frame" (Bruce:
  "clarify what kind of frame this paragraph references").
  Chapter 5 defines an *execution frame*, the object that holds a
  call's locals and its position, and a *stack frame*, that object
  while it is on the call stack. A generator's execution frame is
  stored in the generator object.
  Write the kind wherever both are in the passage: "suspends one
  execution frame, the frame of the generator whose body contains the
  `yield`. A function that the generator calls runs in a stack frame
  of its own and cannot suspend the generator's execution frame".
  The pair also said "function" for the generator and then for the
  ordinary function it calls; the chapter's noun for the first is
  "generator" (C67).
  Grep the scope for `\bframes?\b` and read each one that has neither
  "execution" nor "stack" before it. R68 in `bruce_edit_db.md`.
- 2026-11-15, chapter 45: a time word on a standing fact.
  "Python unlinks the generator's execution frame from the call
  stack, after which the execution frame lives on the heap inside the
  generator object" (a sentence from Bruce's hand, found when he asked
  for a review of his edits to the subsection).
  "After which" says the frame is on the heap from the `yield` on,
  and so that it was somewhere else before. It is in the generator
  object from the generator's creation.
  This is C70's narrowing modifier in time form. For "after which",
  "from then on", "then", or "now" on a statement of where a thing is
  or what it has, ask whether the statement was true before the event.
  If it was, the standing fact gets a sentence in the present with no
  time word, and the event keeps what it changes: "... from the call
  stack. The execution frame lives on the heap inside the generator
  object, so it stays there with its locals and position intact."
  A sentence made by joining two true sentences is probed at the
  join, whoever joined them.
- 2026-11-15, chapter 45: "the same X" said of a list.
  "PHP and Dart follow the same design, with delegation as `yield
  from` and `yield*`" (Bruce: "verify the Dart and PHP claim and fix
  it").
  "The same design" was JavaScript's `send()`, `throw()`, and
  `close()`. PHP's `Generator` has `send()` and `throw()`, and a Dart
  generator has no send channel.
  "Same" over several things is one claim for each of them (R63,
  test 7): check every member against its reference, and give a
  member that differs a sentence of its own.
  Two lists paired by "respectively" or by order ("X and Y ... as A
  and B") get the same unpacking, one sentence for each pair.
- 2026-11-16, the book's 54 "whatever" sites: a concessive "whatever"
  is a universal the reader has to trust.
  Bruce, 2026-11-04: "the use of 'whatever' should be considered
  circumspect in general." His own edit cut the phrase ("carries one
  meaning, finish, whatever the driver's reason" -> "finish.").
  Cut it when the sentence or its neighbor says the same ("picks the
  field by name, whatever its position", two sentences after
  "Unpacking assigns by position").
  Otherwise name the options ("with or without a leading underscore",
  "file or directory", "whether a coroutine, a thread, or a process
  runs underneath") or the range ("in any field order", "for every
  `y`", "as the source grows"), with the listing's name where it has
  one ("with or without a `Drawable` base class").
  Test the universal before restating it. "`repr()` ... raises a
  `RecursionError` that reports a stack overflow, whatever the limit
  says" was false at the default limit, which raises "maximum
  recursion depth exceeded", and became "despite the raised limit".
  After a cut, read the sentence against the next one for a clause
  the two now share.
  The read rewrote all 54 and kept none. R69 in `bruce_edit_db.md`;
  the free relative is the `antecedents` skill's.
- 2026-11-17, chapter 46: a list of three, and the next sentence
  speaks of two.
  "This chapter calls `A` the *Ability channel* and `E` the *error
  channel*", under a list of `A`, `E`, and `R` (Bruce: "does it not
  mention the result channel?").
  It is R75 with the list on the page: the reader counts the members
  the sentence names against the list just given, and chapter 45 had
  called all three parts of a generator channels.
  Say what the left-out member does: "Both are parts of the Effect's
  yield channel. The Effect returns its result, of type `R`, on its
  return channel."
  After every list or table in the scope, count the members the next
  sentences speak of.
- 2026-11-17, chapter 46: a claim set on one row of a table.
  "In `Success`, `Never` stands in for both `A` and `E`", under a
  table of `Success`, `Depend`, and `Try` (Bruce: "does 'Never' also
  stand in with Depend and Try?").
  "In `Success`" is C70's narrowing modifier, and the other cases are
  the other rows.
  The probe (`ty`: `Depend[A, R]` and `Effect[A, Never, R]` reveal as
  one type) showed the claim holds for all three, so the table gained
  a column with each alias's full signature and the sentence became
  "`Never` stands in for each parameter an alias leaves out."
  The same day, "A synchronous program calls it once" (Bruce: "why
  are we introducing 'synchronous' here?") was the other outcome: the
  asynchronous case differs and is taught 1,300 lines on, so the
  sentence went to that section.
- 2026-11-17, chapter 46: a comparison of two names that is false of
  the things.
  "`success()` and `Success` differ only in case" (Bruce: "not
  really, one is callable and the other is a type").
  Replace each code span with what it denotes and read the sentence
  again. If it is false, make "the names" the subject, or cut it when
  the next sentences already say what each thing is.
  C93 in `bruce_edit_db.md`.
- 2026-11-18, chapter 46: a member noun where the paragraph's rule is
  about the class.
  "If you forget to declare a dependency, the check fails. If you
  forget to supply one, the check fails." (Bruce: "should this be
  Effect rather than dependency?").
  The sentence above said "handles each Effect or declares it" and
  the one below "declare each Effect and supply each dependency", so
  "a dependency" as the object of "declare" told the reader an
  undeclared failure might pass.
  This is C70's narrowing modifier in noun form. The probe (`ty`: a
  `KeyError` dropped from `announce()`'s signature draws an
  `invalid-yield`) showed the claim holds for the class, so the
  sentences became "If you forget to declare an Effect, the check
  fails. If you forget to supply a dependency, the check fails."
  For each verb in a paragraph's rule sentence, list the objects the
  paragraph's other sentences give it, and after rewriting one
  sentence of a paragraph, reread the others for the old noun: both
  neighbors had been rewritten in the two days before, around these
  two.
  When the noun changes, a pronoun that pointed at it ("one") gets
  its noun.
- 2026-11-19, chapters 44 and 45: a capability word with a second
  sense two chapters on.
  "A handler can even invoke the continuation several times, which is
  how native systems express retries and backtracking as ordinary
  handlers" (Bruce: "zio is a library effect system, yet it is able
  to do things that native effect systems achieve using
  continuations, like retries? Does Scala have continuations?").
  Resuming a continuation again runs the rest of the computation from
  the point of the Effect. `retry()` in Stateless and `retry` in ZIO
  run the whole computation again from its start, by calling the
  function again or interpreting the description again, with no
  continuation.
  The sentence was true in its own sense, and the reader who had met
  `retry()` in chapter 47 took the two for one thing.
  When a sentence says a mechanism is how a system does a named
  thing, grep the Part for the name. If a design the book says lacks
  the mechanism has it, cut that capability from the sentence or say
  how the two differ.
  Both sentences now say "a backtracking search" alone.
  C99 in `bruce_edit_db.md`.
- 2026-11-26, chapter 46 (a proposal on the Framing Proposals page):
  an adjective for what cannot be known, with a bare "from" phrase.
  "A side cause makes a function unpredictable from its arguments."
  (Bruce: "'unpredictable from its arguments' is unclear; fix that.")
  "From its arguments" reads as the evidence a reader predicts from
  or as the cause of the unpredictability, the sentence names no one
  who predicts, and `roll()`, the function under it, takes no
  arguments.
  Say what stays the same and what differs, in a clause the listing
  can confirm: "A side cause makes a function unpredictable: the same
  call returns different results."
  Keep a "to" phrase that names who cannot tell ("unpredictable to a
  reader who sees only its signature") and a spatial "from"
  ("reachable from the root").
  Grep the scope for `predictable (from|by)` and read each "-able
  from".
  C111 in `bruce_edit_db.md`.
- 2026-11-28, chapter 46: a relative clause with no "that", opening
  on a phrase that reads as a time or a place.
  "[Generators] covers three topics this chapter uses:" (Bruce: 'fix
  " this chapter uses" which is awkward'; the sentence was Claude's,
  the lead-in of a list he had just chosen for the opening).
  "Covers three topics this chapter" is a complete sentence, as
  "covers three topics this week" is, so "uses" arrives with no
  subject. The verb is a second fault: a chapter does not use a
  topic.
  Cover the sentence from the clause's verb on. If the rest stands,
  write "that", or give the clause a subject that cannot be an
  adverbial: "covers three topics you need here:".
  Keep the clause in subject position ("The vocabulary this chapter
  builds,") and after a definite noun that needs it ("the part this
  chapter replaces").
  Grep the scope for
  `\w+ (this|each|every) (chapter|section|call|run|time) \w+s\b`
  and apply the cover test to each line.
  He did not say what made it awkward, so the test is Claude's
  reading. R74 in `bruce_edit_db.md`.
  He then cut Claude's replacement by hand to "[Generators] covers:".
  Try a flagged phrase as a deletion first, together with the words
  it props up (here the count, "three topics"): if the colon still
  points at the items, the rest was scaffolding (R11).
  The three sibling sites, fixed the same day at his request, each
  took "that", since each verb fits its noun ("the mechanics that
  this section uses").
- 2026-12-12, chapter 47: a "which" clause between commas, then "and
  then" and a verb.
  "Its body runs each attempt through `catch_all()`, which turns
  every failure into a return value, and then counts any returned
  `Exception` as a failed attempt" (written by Opus 5.5, found by the
  super-prose pass Bruce asked for; the reading is Claude's).
  The comma pair gives "counts" to "Its body", and "then" continues
  the action the clause has just described, so the reader gives the
  count to `catch_all()`. Which function counts is the paragraph's
  point.
  `[REL+AND]` is quiet: the clause ends on a noun, behind a comma.
  Give each verb its subject: "`retry()` runs each attempt through
  `catch_all()`, which turns every failure into a return value.
  `retry()` then counts any returned `Exception` as a failed
  attempt."
  Grep the scope for `, which` and read on to the next `, and`.
  Keep a short clause that closes on its comma with no "then"
  ("`catch()` removes the error from the error type parameter, which
  becomes `Never`, and adds it to the result type parameter"), a
  series inside the clause, and a second verb whose number differs.
  The scan of both trees that day found nine other sentences, all
  kept.
  C59 in `bruce_edit_db.md`.
- 2026-12-12, chapter 47: a union in a listing's signature is a
  list, and the listing spoke for one member.
  `research()` declares `Unavailable | NotInteresting | NoArticle`.
  `screened()` in `retry_screened.py` converted `NotInteresting`,
  the walkthrough said why, and no sentence said what became of
  `NoArticle`, a failure as deterministic as the one converted
  (reported by the super-prose pass, applied at Bruce's "do the
  suggestions").
  It is the list-of-three shape above with the list in code: the
  reader counts the union's members against the cases the listing
  handles.
  A probe under `uv run` and `ty` showed that a `screened()` that
  converts both runs and types cleanly, so the listing converts
  both, and each failure has a sentence that opens on the fact about
  it: "A missing article stays missing between attempts, so
  `screened()` catches `NoArticle` along with `NotInteresting`", "A
  feed that is offline on one attempt can be online on the next, so
  `screened()` leaves `Unavailable` in its error channel".
  When a listing's argument sorts the members of a union, count the
  members the listing and its walkthrough account for.
  R75 in `bruce_edit_db.md`.
- 2026-12-13, chapter 47: an equation with a tool the reader knows,
  and one of the tool's behaviors left out.
  "`memoize()` is [`@cache`] for a function that returns an Effect"
  (Claude's find from a read of `memoize()`'s source, applied at
  Bruce's "do the suggestions").
  The section went on to account for hashable arguments, `maxsize`,
  and the cache key, and every listing's first run succeeded.
  A reader who knows `@cache` also knows that a call that raises an
  exception stays out of the cache, so a later call runs the function
  again, and the equation told that reader `memoize()` does the same.
  It does not: `memoize()` caches its recording object before the
  Effect runs, and after a failed first run a later call resumes the
  used Effect and gets `None`, with the result type still `str`.
  An equation ("X is Y for Z", "X is the Effect version of Y") is the
  list-of-shared-members shape with the list unwritten: the members
  are what the reader knows Y does.
  Write that list down (a hit, a new argument, an unhashable one, an
  exception) and probe X for each member the section leaves out.
  Where X differs, the difference gets a listing, since the claim is
  about a run that no other listing makes:
  `memoize_failure.py` runs `memoize()` before and after `catch()`,
  and its walkthrough opens on what `@cache` does.
  Grep the scope, across line breaks, for "is", a code span, and
  "for a", and for "counterpart of", "equivalent of", and "version
  of" before a code span.
  The grep of both trees that day found this one equation and five
  pairings ("the async counterpart of `closing()`"), each a keep: it
  states the one behavior the pair shares.
  R75 in `bruce_edit_db.md`.
- 2026-12-12, chapter 47: "the same X" whose second term is two
  listings up.
  "The same schedule that governed three attempts now governs three
  repetitions of `save_user()`" (found in a super-prose pass Bruce
  asked for; the reading is Claude's).
  The sentence stood under `repeating.py` and meant the schedule in
  `retrying.py`.
  Since `retry_screened.py` went in between, two listings above
  define `three`, and both walkthroughs say "three attempts", so
  "same as what?" has two answers.
  Name the thing by what it does where the reader last saw it, and
  give each function its verb: "Under the schedule that limits
  `retry()` to three attempts, `repeat()` calls `save_user()` three
  times."
  The description is true in every listing that defines `three`, so
  the sentence compares no runs.
  For each "the same X" whose second term is above the nearest
  listing, count the listings between that hold an X.
  R63 in `bruce_edit_db.md`; C115 there has why `tip positional`
  printed nothing.
- 2026-12-16, chapter 22: one noun for a function, the object it
  returns, and the kind that object belongs to.
  "You rarely write `__iter__()` and `__next__()` yourself. A
  *generator* writes them" opened a section that then said "The
  generator pauses", "its `__iter__()` is a generator", and "A
  generator can be infinite", the last of `itertools.count()`
  (Bruce: "it is talking about iterators but calling them
  generators").
  Python's glossary allows the first two senses, so a reader who
  knows Python picks one without noticing, and a claim check passes
  each sentence.
  Give each thing its term where the word enters, and say what kind
  of thing the new one is: "you write a function containing `yield`.
  This is a *generator function*. Calling it returns a *generator*. A
  generator is an iterator that supplies both `__iter__()` and
  `__next__()`."
  Keep each term's one meaning in every chapter and Solutions file,
  exercises included (Bruce, the same day: "use one meaning across the
  book"), and write the wider noun for a claim true of the whole kind
  ("An iterator can be infinite").
  For each italic term in the scope, grep both trees for the word and
  write beside each use the thing it stands for.
  A use in another sense takes that thing's own name ("a seeded
  generator" -> "a seeded random number generator").
  C67 (sightings 8 and 9), C70 (sighting 7), and C118 in
  `bruce_edit_db.md`.
- 2026-12-16, chapter 22, later that day: a defined term in a sentence
  its definition does not fit.
  "The two forms agree for a generator function that yields values and
  returns `None`" (Claude's, from the edit that defined the term).
  Calling a generator function returns a generator, and it is the
  generator that returns `None` when it finishes.
  "The two forms agree when the inner generator yields values and
  returns `None`, as it does in `flatten()`."
  The same read (Bruce: "check the rest of the chapter for
  consistency") found "every value the source can yield", of a source
  that is any iterator, and "which no generator has", of a check the
  type checker makes on the declared `Iterator[T]`.
  After a term gets its definition, put the definition in the term's
  place at each use and test the verb.
  Test a new listing against the definition too (chapter 45,
  2026-12-17: "the *driver* (the loop that runs such a conversation)"
  -> "the code", when a test with no loop became a driver).
  C119 in `bruce_edit_db.md`.
- 2026-12-21, chapter 46 and its Solutions file: two repairs of a
  super-prose pass gave a word of the Part a second sense (found in
  a reread of the pass's own diff; the reading is Claude's).
  "so today the inheritance has one effect:" used "effect" for a
  consequence, in a chapter where every other lowercase use is "side
  effect" and the capital form is the term. -> "has one
  consequence:".
  "so `all_handled()`'s return type is a bare `str`" stood nine lines
  under "`all_handled()`'s return type" said of `Success[str]`, the
  type of the generator. -> "`all_handled()`'s return channel carries
  a bare `str`", with the noun of the sentence between the two.
  In an Effects chapter, grep each new sentence for a lowercase
  `effect` and for `return type`, and say which type is meant: the
  function's annotation, or the `R` inside it.
  C119 in `bruce_edit_db.md`, sighting 3.
