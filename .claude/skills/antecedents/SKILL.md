---
name: antecedents
description: Make every pointer word name its target. A sentence-opening "This" or "That", an "it" or a "one" with two candidates, a stand-in noun ("thing", "something", "the value", "the code"), a clause-level "which", "the former/latter", or "above/below" gets the noun it stands for whenever a reader could pick the wrong one. Use when asked to clarify references or antecedents in a chapter (or the book). The argument names chapters by number or name; no argument means all of Chapters/.
---

# Antecedents: every pointer names its target

A pronoun is a pointer.
It is correct when exactly one thing in the reader's short-term memory
can be its target, and wrong the moment two can.
Strunk's rules have nothing to say about this,
and the sentence that fails is grammatical,
so the style passes leave it alone;
the tell is a sentence that needs a second reading
to find out what "this" was.
This pass hunts pointers with more than one possible target
and replaces each with the noun.
It never replaces a pointer that has one clear target,
because a paragraph that repeats its nouns in every sentence
reads as if written for a machine.
It edits `Chapters/NN_*.md` prose only;
code blocks, `#:` output markers, and quoted material stay untouched.
Given a `Solutions/<chapter>/README.md`, it edits that file's prose the same way,
with one more exclusion:
the block quote under each `## N.` heading is the chapter's exercise statement,
copied there by `tip statements`,
so an edit to it is overwritten on the next verify.
A pointer that needs fixing in a quoted statement gets fixed in the chapter's exercise instead.

Start a chapter with `tip pointers CH=NN`.
Read its lines as mechanical candidates:
a sentence-opening demonstrative pronoun,
or "it" or "they" with two or more same-number nouns in the sentence before,
named on the line,
or a subordinator plus a demonstrative determiner on a code span that is a clause's subject
("Before that `send(2)` returns,", labeled `[SUB]`),
which takes "the", "its", or the noun.
`tip sentence-shapes CH=NN ARGS=--survey` adds `[HEAD]` (2026-11-15),
a compound term shortened to its head noun:
"so the channel stays at `Async`" in a file whose terms are
"the Ability channel" and "the error channel".
It lists a bare "the", "this", or "that" before a noun the file
rarely uses outside its terms.
Write the full term, and keep the short form where the file has one
term of that head and no other sense of the noun
("the checker" where the one checker is the type checker).
A read keep goes into the survey baseline with `ARGS=--survey-accept`.
The book-wide read (2026-11-16) rewrote 9 of 136 hits,
and the second candidate was seldom another of the file's terms.
It was a second sense of the noun in the passage:
a listing's `for` loop a paragraph from the event loop,
a `check()` function beside the type checker,
`# type: ignore` three words before "the comment" that meant the `# ty:` comment,
three kinds of block in one listing.
Read the listing for the second thing before keeping a hit.
Name a loop by what it iterates ("the loop over `tasks.items()`"),
since "the `for` loop" fails `tip positional` when the listing has several.
Check the listing's variable names before writing an owner:
"the group's block" sat under `except* ValueError as group`, and became "the `async with` block".
A listed sentence is not a fault by itself.
The test below decides.
A count word is a pointer too ("the second run", "the first three runs"),
and it has two candidates when the listing offers two ways to count its unit;
the `ambiguity` pass owns that shape and the other double readings,
with `tip positional CH=NN ARGS=--survey` as its candidate list.

Before you run one of the report-only checks this skill names (`tip pointers`, `tip sentence-shapes`, `tip positional`, `tip watch-words`), read its section in `tools/PROSE_CHECKS.md`: what the rule matches, its repair, and its judged keeps.
Read "Accepting hits into a baseline" there before any `-accept`.

## The test

Cover the sentence before the pointer with your hand.
Now read the pointer's sentence.
Can you say, from the pointer's own sentence plus the paragraph's topic,
what it names?
If yes, the pointer is fine.
If you need to uncover the previous sentence,
uncover it and count the candidates:
one candidate, fine;
two or more, name the one meant.

A second test for "it" and "they":
does the pointer's grammatical role match its target's?
"`tkinter` plays no part here. It reuses the same `Observable`"
puts `tkinter` in subject position and then says "It" reuses,
so the grammar hands "It" to `tkinter` even though the model is meant.
The fix names the model.

## Where pointers go wrong

**Sentence-opening "This" and "That" with no noun.**
The commonest case.
"This" at the head of a sentence can name the previous sentence's subject,
its object, its whole claim, or the listing above it.
Add the noun, or restate the claim as the subject:

- "The registry holds one entry per class. This allows lookup by name."
  becomes "... The registry allows lookup by name."
- "Only the metaclass version skips `__init__()`. This is why the first
  call's arguments win."
  becomes "... Skipping `__init__()` is why the first call's arguments win."
- "The type checker accepts the code. This is the problem."
  becomes "... That acceptance is the problem."

Keep "this" when it carries a noun the passage has used
("this proxy", "this listing")
or when the whole preceding sentence is unmistakably the referent
and no noun phrase inside it competes.
A noun the passage has not used is no anchor:
"That difference", after three sentences that never say "differ",
is the bare "That" with a label on it
(see "A demonstrative with a relation noun" under Accrued patterns).

**"It" with two candidates.**
Two singular nouns in the previous sentence make "it" a coin toss:

- "The proxy stores the level on itself, where the next lookup finds it.
  It never consults the implementation again."
  becomes "... The proxy never consults the implementation again."
- "Whoever holds `checkpoint` can restore the drawing.
  It does not reach inside and edit the strokes."
  becomes "... The holder does not reach inside and edit the strokes."

**"One" standing in for a noun.**
"A new one", "the first one", "the one that", "each one", "this one"
make the reader carry the noun forward from wherever it last appeared.
Two candidate nouns in the passage make "one" as ambiguous as "it":

- "`wraps()` returns a new function, and the old one stays registered"
  becomes "`wraps()` returns a wrapper, and the original function stays registered"
- "Each handler gets an event and a context, and passes one along"
  becomes "... and passes the event along"

Keep "one" when its noun sits in the same clause or the one before it
and nothing competes ("pass a `Fetcher`, or a fake one"),
and in "the one place", "the one difference",
where "one" means "single" and is not a pointer.

**Stand-in nouns: "thing", "something", "anything", "stuff", and
"the code", "the value", "the result", "the object", "the call".**
These point as pronouns do, and they hide which noun is meant
behind a word that fits every noun.
When the passage names the specific item, use its name:

- "The handler checks the value before storing it"
  becomes "The handler checks the key before storing the entry"
  when both a key and an entry are in play.
- "The decorator runs the code, then logs the result"
  becomes "The decorator runs the wrapped function, then logs its return value"
  when "the code" could also be the decorator.

Keep the generic word when generality is the claim
("`print()` accepts anything", "Stateless has no such thing")
or when the specific items are named in the very next words
("two things: a clock and a feed").

**Clause-level "which".**
A "which" that points at the whole preceding clause rather than a noun
is legal and often clear,
but it is ambiguous whenever a noun sits just before the comma:

- "the distinction depends on the types `int` and `str`, which is fragile"
  (is `str` fragile, or the distinction?)
  becomes "the distinction depends on the types `int` and `str`,
  and that dependence is fragile"
- "the getter returns the same list, which is the leak"
  becomes "the getter returns the same list, and that sharing is the leak"

**"The former", "the latter", "the first", "the second", "the other".**
These make the reader re-read the list to count.
Name the items:

- "`ABC` and `Protocol` both express the interface; the latter needs no base class"
  becomes "... a `Protocol` needs no base class"
- "One forwards reads, the other forwards writes"
  is fine as a contrast on its own line,
  but "the other" three sentences later is not; name it.

**"Above", "below", "here", "earlier", "the previous section".**
Position words point at the page, and the page changes:
a moved listing or a split section leaves them pointing at nothing,
and no gate catches the drift (see `CLAUDE.md` on splitting a chapter).
Name the listing or link the section:

- "the single generic surrogate above"
  becomes "the single generic surrogate in `state_surrogate.py`"
- "as the previous section showed"
  becomes "as [What the Implementation Supplies](#what-the-implementation-supplies)
  showed" (a named link fails loudly at `heading_links.py` instead of
  quietly misleading)

Keep "above" and "below" when the referent is the adjacent listing
and the sentence introduces or follows it directly
("the listing below", "the output above");
those cannot drift because they move with the listing.

**Subject drift across sentences.**
The pointer is fine but the paragraph switched subjects
without saying so, so "it" inherits the wrong one.
This is the boundary with the `cohesion` pass:
if naming the noun fixes the sentence, do it here;
if the paragraph needs its sentences reordered, leave it for `cohesion`.

## Boundaries

- **One clear target means no change.**
  The goal is zero ambiguous pointers, not zero pronouns.
  If you find yourself replacing every "it" in a paragraph,
  stop and reread with the cover test.
- **Do not introduce a new noun.**
  The replacement is a noun already in the passage,
  not a summary the chapter never used
  ("the mechanism", "this approach", "the process").
  If no existing noun fits, the sentence has a different problem;
  note it in the report.
- **A repeated noun beats a clever pronoun.**
  "The proxy ... the proxy ... the proxy" in three consecutive sentences
  is acceptable when the proxy is the topic;
  cohesion (the running topic in subject position) is what makes
  repetition read as natural rather than mechanical.
- **Quoted material stays.**
- **Bruce's "we" stays.**
  The book addresses the reader as "you", and new prose uses "you"
  unless "we" clearly reads better in that sentence.
  A "we" already in the chapter is Bruce's choice, like his em-dashes:
  do not change it to "you", however the sentence is otherwise rewritten.
- **Headings stay** unless the section is already being edited;
  a renamed heading changes its anchor.
- **A heading copied into link text can carry a pattern name.**
  Replacing "the previous section" with `[Heading](#anchor)` puts the
  heading's words into prose, where `tools/pattern_names.py` requires
  every design-pattern name in italics, and the gate fails on a plain one.
  Check the heading against the names in `tools/data/pattern_names.txt`.
  If the word names the pattern, italicize it in the link text
  (`[A Callable Object as a *Command*](#a-callable-object-as-a-command)`).
  If it is the ordinary word, add the heading to that file's `!` exclusions
  (`!Restoring Part of a State`).
  Run `uv run tip pattern-names` after the pass either way.
- **Check the exemption records first.**
  `deep_review_db.md` in the repo root carries standing exemptions.

## Verify and report

Touched prose gets `tip reflow CH=NN` (Semantic Line Breaks),
which covers the chapter and its Solutions file.
Then run `tip verify`, and read `git diff Chapters/ Solutions/`:
a changed `#:` marker means an edit strayed into code, so investigate it.
Report each change as the pointer, its candidates, and the noun chosen.
List any pointer you judged ambiguous but left,
with the reason (usually that no existing noun fits).
Bruce reviews the diff and commits himself.

## Accrued patterns

Pointer shapes Bruce has flagged that the categories above do not name yet.
When he identifies a new one,
add it here as a bullet with a before/after pair,
and it becomes part of every future pass.

- **"The two", "the other two", "both", "neither" with the items unnamed.**
  "without providing the rest ... the other two parts are liabilities"
  when the three parts were listed a page earlier;
  "`research()` splits the two" with no pair in sight;
  "`@final` on the two classes" when the classes were named in another
  chapter.
  Name the items where the count appears.
  A count of items that were named far above is the same pointer,
  and the names go in the order of anything the reader must match
  them against: "TypeScript types the three channels as
  `Generator<T, TReturn, TNext>`" -> "types the yielded, returned,
  and sent values as `Generator<T, TReturn, TNext>`" (2026-11-15,
  chapter 45, whose list of the channels sits 2,300 lines up, in
  another order). R66 in `bruce_edit_db.md`.
  The items can be a few sentences up and still need their names,
  when the sentences between introduce other nouns: "A generator is
  an iterator, and Python supplies both methods" (2026-12-17, chapter
  22) came three sentences after `__iter__()` and `__next__()`, with
  a function, a generator, and an iterator defined in between ->
  "supplies both `__iter__()` and `__next__()`".
  Grep the scope for `\b(both|either|neither|the two) [a-z]+s?\b`.
  "Each" as a bare subject is the same pointer (Bruce, 2026-11-13,
  chapter 45: "'each' vague"): "a producer computes a series of
  values, a consumer uses them one at a time, and each is simplest to
  write as a loop of its own" offers the values as well as the
  producer and the consumer. Name the items, one clause for each of
  two: "The producer is simplest to write as a loop, and so is the
  consumer." Solutions 27
  had two in one sentence with two referents ("holds one class for
  each, and each is the wrong one"). Grep the scope for
  `\beach (is|has|does|runs|keeps|returns|must|can)\b` and for
  `for each[,.]`.
  The first repair of that sentence put the two names in front of the
  old predicate, "The producer and the consumer are each simplest to
  write as its own loop" (Bruce, the same day: "'each' and 'its' seem
  odd here"). A plural subject takes "are", and an "each" after a
  plural subject leaves the sentence plural, so "its" had no singular
  noun to belong to, and "each simplest" read as a unit.
  "Each" is singular as a determiner or a subject ("each worker keeps
  its own objects"). After a plural subject the verb and every
  pronoun stay plural ("An instance and its class each have their own
  attribute dictionary", "the producer and the consumer each keep
  their own loop").
  When a repair changes a sentence's subject, reread the verb and
  every pronoun after it for number.
  Grep the scope for
  `\b(are|were|have|do|keep|hold|take|get|need|run|return) each\b[^.]*\b(its|it|itself)\b`.
  C81 in `bruce_edit_db.md`.
- **A demonstrative with a relation noun the passage never stated.**
  "That difference matters when a producer computes a series of
  values and a consumer uses them one at a time"
  (Bruce, 2026-11-13, chapter 45: "what difference").
  The paragraph above said what a caller does and what a called
  function does, in three sentences,
  and no sentence called any of it a difference.
  "Difference", "distinction", "contrast", "asymmetry", "trade-off",
  "gap", "split", "separation", and "overlap" each stand for a
  relation between two things, so the reader needs both things and
  the respect in which they are compared.
  The pointer passes when one sentence directly before it states
  both sides ("In a design where adding a type means writing one new
  class, adding an operation ordinarily means editing every class.
  That asymmetry is the expression problem"),
  when the two sides are terms the passage defined
  (*I/O-bound* and *CPU-bound*, then "That distinction"),
  when the phrase states its own terms
  ("That split between the table and the body"),
  or when the noun turns the previous sentence's verb into a noun
  ("chooses ... That choice").
  Otherwise drop the frame and say what happens.
  Chapter 45's sentence led from a claim into an example, so the
  example now opens the paragraph
  ("Consider two ordinary functions in a single thread: a producer
  that computes a series of values, and a consumer that uses each
  value before the producer computes the next"),
  and its sentences repeat the claim's words
  ("starts at its first line on every call") so the reader can match them.
  Where the bridge has to stay, put both sides in it
  ("The difference between X and Y").
  Grep the scope for
  `^(That|This|These|Those) (difference|distinction|contrast|asymmetry|trade-off|gap|split|separation|overlap)`.
  After a paragraph is rewritten, cover it and reread the first
  sentence of the paragraph after it:
  a pointer there was written against the old text.
  C82 in `bruce_edit_db.md`.
- **A pointer at a listing or example by position.**
  "This codec has a bug:" (the one below), "the last example",
  "the single generic surrogate above".
  Adjacent-listing pointers ("the listing below") are fine;
  anything further names the file: "`property_check.py`'s five-letter
  alphabet", "The next codec has a bug:".
- **A noun that assumes an introduction the text never made.**
  "the simulation" before any listing was called a simulation;
  "this opacity" when the earlier sentence said "restraint";
  "the naive loop" for a loop never called naive.
  Use the noun the text did introduce, or introduce this one first.
- **An "it" whose grammatical subject is the wrong noun.**
  "`tkinter` plays no part here. It reuses the same `Observable`" hands
  "It" to `tkinter` by grammar even though the model is meant;
  "`Outlet` ... and it carries the hour" when the request carries it.
  Name the intended noun.
- **A pointer phrase that renames its target.**
  "`trampoline()` is the engine, the loop at `[1]`. PEP 342 calls such
  a driver a *trampoline*" (Bruce, 2026-11-12: "first it calls it an
  engine, then a driver").
  "Such a driver" has one candidate target, so the two-candidate test
  passes it, but its noun is new for that target and the reader takes
  it for a second thing.
  The noun after "such a", "this", or "that" is one the passage has
  already used for the thing: "such a loop", after "The loop at `[1]`".
  When the chapter has defined a role noun, check the thing against
  the definition before using it: chapter 45's driver is "the loop that
  runs such a conversation", which is `run_all()`, not `trampoline()`.
  Grep the scope for the other uses of both nouns; the lead-in above
  that listing had "a driver delegates to it" for the same function.
  C67 in `bruce_edit_db.md`.
- **A part noun with two owners on the page.**
  "The body", "the loop", "the call", "the result", or "the frame"
  stands for a part of one thing while a second thing with that kind
  of part is in the paragraph (Bruce, 2026-11-01, chapter 45: "which
  body?").
  Name the owner: "the generator body", "`watch()`'s body", "the
  innermost body".
  "C# and Kotlin compile the body into a state-machine class", two
  sentences above "the loop body becomes a `yield` function", is
  "compile the generator's body", and the later "while the body runs"
  is "while the loop body runs" (2026-11-15).
  A construct set beside its counterpart in another language takes the
  language's name the same way: "with `yield*` for `yield from`" in a
  paragraph about JavaScript became, in Bruce's hand, "for Python's
  `yield from` behavior".
  Keep "its body" with one candidate, and the bare noun when the
  previous sentence names the owner and nothing else on the page has
  that part.
  For each part noun in the scope, count the things in the paragraph
  that have one. C50 in `bruce_edit_db.md`.
- **A kind noun with "the" in a passage that names several of the kind.**
  Chapter 45's history subsections cite PEPs 255, 342, 380, and 492,
  and used "the PEP" five times (the antecedents pass Bruce asked for,
  2026-11-15).
  "The PEP" passes when the sentence before it names one PEP:
  "PEP 342 ... added the send channel ... The PEP calls coroutines".
  It fails at the head of a paragraph ("The PEP cites" -> "PEP 255
  cites") and when the one meant is further back ("two years before
  the PEP" -> "before PEP 255"; "kept that restriction" -> "kept
  PEP 255's restriction").
  The same test goes on "the listing", "the function", "the class",
  "the exception", and "the language" wherever the section has several.
  For each kind noun, count how many of the kind the section names.
  With more than one, read every "the <kind>" against the sentence
  before it. R12 in `bruce_edit_db.md`.
- **The first noun phrase after a paragraph break.**
  A break strands more than a pronoun.
  Bruce split the paragraph that listed JavaScript, TypeScript, PHP,
  and Dart from "The languages differ in where the suspended frame
  lives" (2026-11-15), and "The languages" then opened a paragraph
  about Python, C#, Kotlin, Ruby, Go, and CLU while pointing at the
  four above it.
  A generic plural drops its article ("Languages differ", R44), and a
  definite singular takes its name ("The PEP's answer" -> "PEP 380's
  answer").
  After any split, read the new paragraph's first noun phrase for a
  "the", "that", or "these" that points back across the break.
  R29's 2026-11-15 sighting in `bruce_edit_db.md`.
- **A count under a noun the passage never gave the items.**
  "An Effect yields both kinds of value, so this chapter calls `A`
  the *Ability channel* and `E` the *error channel*." (Bruce,
  2026-11-16, chapter 46: "weird")
  The two kinds were the Abilities and the failures of the sentence
  before, and nothing had called either one a value.
  It is the unnamed-items pointer with a category on top.
  Name each item with what it is for, and let the next claim stand as
  its own sentence: "An Effect yields an Ability to ask for what it
  needs, and it yields an exception to report a failure. This chapter
  calls `A` the *Ability channel* and `E` the *error channel*."
  Grep the scope for `\bboth (kinds|sorts|types|halves|sides) of\b`.
  R66 in `bruce_edit_db.md`.
- **A free relative leaves unnamed a thing the passage can name.**
  "A bound method ... stores its instance in its `__self__`
  attribute, so whatever holds `self.close` holds `Leaky` through it"
  stood one sentence after "`finalize()` keeps every callback in a
  registry", and became "so the registry holds `Leaky` through
  `self.close`" (the "whatever" read, 2026-11-16; Bruce, 2026-11-04:
  "the use of 'whatever' should be considered circumspect in
  general").
  "Whatever" and "whichever" before a clause pick a thing out by a
  property and leave it unnamed.
  Write the definite noun phrase ("the code that turns out to be
  hot", "the type a `cast()` asserts"), and the name when the passage
  or the listing has one ("the shape it receives", "wraps `other`").
  `tip watch-words CH=NN ARGS="--only whatever"` lists the sites.
  R69 and R54 in `bruce_edit_db.md`; the concessive form is the
  `ambiguity` skill's.
- **An "it" that ends a clause, far from its noun.**
  "A `Need` is a request for an instance, and code outside the
  requesting function answers it" (Bruce, 2026-11-17, chapter 46:
  "what does 'it' refer to? Didn't we already create a rule about
  this?").
  The rule is R12. `tip pointers` lists only an "it" that opens a
  sentence, so this one reached no list.
  For each "it" before a period, comma, or colon, find the nearest
  noun the verb could take. When that noun is another thing, write
  the noun: "answers the `Need`".
  Grep the scope for ` it[.,;:]`. Chapter 46 had 47 sites and four
  rewrites.
- **A term the book defines elsewhere, bare at its first use.**
  "Stateless does dependency injection with `Need`" (Bruce,
  2026-11-17: "Do we introduce dependency injection somewhere? this
  should link to that").
  Chapter 11 defines the term, so its first use in chapter 46 carries
  the link on the term itself.
  For each term of art in a section's opening sentences, grep the
  book for the sentence that sets it in italics. R16 in
  `bruce_edit_db.md`.
- 2026-11-19, chapter 44: a possessive on a bare noun, far from the
  phrase that says what the noun holds.
  "C++11 deprecated its lists" (Bruce: "the list of exceptions?
  something better than 'its lists'").
  The paragraph opened with "a list the programmer writes on each
  function", eight sentences up, and four other nouns had come
  between. "Its" had two owners, C++ and C++11, and the plural
  appeared here alone.
  Write the identifying phrase again, in the paragraph's number:
  "C++11 deprecated the list of exceptions ... C++17 abandoned the
  list altogether."
  The sentence had been moved to the paragraph's end an hour before.
  After a repair moves a sentence, read each of its nouns where it
  lands.
  R12 in `bruce_edit_db.md`.
- 2026-11-19, chapter 44: "the test" for a script that is not a test.
  "Here, the test binds the Effects to `Scripted` and `Capture`, so
  it checks the greeting without using the console:" above
  `greet_demo.py` (Bruce: "let's not call it the test, as that is
  usually reserved for actual test files").
  The listing calls `greet()` and prints a list. It has no `assert`
  and no `test_` name.
  The chapter speaks of tests in general eight times ("a test
  binds", "a test swaps"), and the lead-in carried the noun onto the
  demo.
  Read the filename under each "the test", and give the verb to what
  acts in the listing: "the call to `greet()` binds the Effects ...,
  so `greet()` runs without the console".
  "Checks" and "asserts" go with the noun: a script runs and prints.
  Keep the condition sense ("the test sits between the `pop()` and
  the addition") and a test spoken of in general.
  C104 in `bruce_edit_db.md`.
- 2026-11-19, chapter 44: the plain "what" form of the free relative.
  "The compiler infers the row from what the body calls" (Bruce: "a
  little awkward").
  A preposition, "what", and a clause leave unnamed a thing the
  clause's verb has a noun for: the calls.
  "The compiler infers a function's row from the calls in its body."
  The same paragraph had the noun four lines down ("computes each row
  from the calls in the body"), so the claim stood twice, once in each
  form. The second went.
  Chapter 47's "to what the body raises" became "to the exceptions
  the body raises".
  Grep the scope for
  `(from|of|to|on) what \S+ \S+ (calls|raises|returns|yields|performs)`.
  "What X does" stays: "does" has no noun.
  R69 in `bruce_edit_db.md`.
- 2026-12-12, chapter 47: a listing inserted above a walkthrough
  takes the walkthrough's positional pointers.
  "The error becomes `RetryError[Crashed]`, so the third run catches
  `RetryError` rather than `Crashed`" was written when `retrying.py`
  was the listing above it. Commit `84ccf19f` (Opus 5.5) added
  `retry_screened.py` between the two, a listing with runs, an
  `outcome`, a `match`, and a `RetryError` of its own, and the
  sentence did not change (found by the super-prose pass Bruce asked
  for; the reading is Claude's).
  It is the position-pointer entry above ("anything further names
  the file"), reached with no edit to the sentence: "the third run
  of `retrying.py`", at both sites in the section.
  `tip positional` was quiet, because a judged keep was keyed by its
  sentence alone and the sentence was the same.
  Since that day the key also holds the nearest named listing above
  the hit, so an inserted or moved listing prints each keep below it
  as `NEW` beside a `stale` line that names the old listing.
  Read the pair against the new listing before the scoped accept.
  A pointer the check has no pattern for (a bare name that both
  listings define) is still read by hand, from the new listing down
  to the next listing.
  Keep a name the new listing lacks ("`retried` is:").
  Later that day the signature section moved above "What Retry
  Cannot Judge", back under `retrying.py` (Bruce's "do the
  suggestions"), and the check printed both keeps as `NEW` with
  `(retrying.py)`.
  A move changes the nearest listing of two sections, the one that
  moved and the one it passed.
  The moved section's anchors came off ("the third run"), and the
  section it passed gained one: "Read the trace before you use
  `retry()`" became "Read the trace of `retrying.py` before you use
  `retry()`".
  "The trace" is outside the check's patterns, so reread the first
  sentence of each section a move touches.
  C115 in `bruce_edit_db.md`.
  The key is also blind to a pointer that reaches past its own
  listing (the same day, in the pass over the two subsections on
  either side; the reading is Claude's).
  "The same schedule that governed three attempts now governs three
  repetitions of `save_user()`" stood under `repeating.py` and
  pointed at `retrying.py`.
  `retry_screened.py` went in between them with a `three` and three
  attempts of its own, and the sentence's nearest listing was still
  `repeating.py`, so the check printed nothing.
  It became "Under the schedule that limits `retry()` to three
  attempts, `repeat()` calls `save_user()` three times", which names
  the schedule by what it does and points at no run.
  After a listing is added or a section moves, read every sentence
  from there to the end of the `##` section for a pointer at an
  earlier listing: `same`, `again`, `earlier`, `above`, `before`,
  and a past tense for a run further up.
- 2026-12-12, chapter 47: a term of art the book defines nowhere.
  "`three` comes from the only two schedule combinators the library
  has" (found in a super-prose pass Bruce asked for; the reading is
  Claude's).
  R16's test greps the book for the sentence that sets a term in
  italics and links it.
  For "combinator" that grep finds no sentence, so there is nothing
  to link, and the reader has to bring the word from outside.
  It also misnames one of the two functions: `spaced()` combines
  nothing.
  Write the noun the passage already has: "the library's two
  schedule functions".
  The chapter's other site, "fallback combinator", took the noun of
  its paragraph's opening sentence, "The operator set is small", and
  is now "fallback operator".
  Keep a term said of another system whose documentation uses it,
  when the next sentence shows an instance (chapter 46's "the
  combinators in those libraries", of ZIO and Effect-TS).
  C117 in `bruce_edit_db.md`.
