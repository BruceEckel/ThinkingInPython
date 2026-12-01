---
name: straighten
description: Unwind sentences the reader must hold open too long. A buried actor, a subject far from its verb, a noun rescued by stacked modifiers, or one sentence carrying three consequences gets straightened, usually by naming the actor or splitting at the seam. Use when asked to straighten, simplify, or untangle a chapter's sentences (or the book's). The argument names chapters by number or name; no argument means all of Chapters/.
---

# Straighten: one sentence, one load

A sentence fails when the reader must hold something open
across too much text before it resolves.
The failure is not the words, which the cutting passes already trimmed,
and not the paragraph, which `cohesion` already ordered.
It is the architecture of the single sentence:
what sits in subject position,
how far that subject is from its verb,
and how many claims ride on one predicate.
The tell is a sentence you have to read twice
even though every word in it is right.
This pass finds those and straightens them,
almost always by naming the actor or splitting at the seam.
It edits `Chapters/NN_*.md` prose only;
code blocks, `#:` output markers, and quoted material stay untouched.

Before you run one of the report-only checks this skill names (`tip subject-gap`, `tip sentence-shapes`, `tip reading-level`), read its section in `tools/PROSE_CHECKS.md`: what the rule matches, its repair, and its judged keeps.
Read "Accepting hits into a baseline" there before any `-accept`.

## The test

Read the sentence once, at normal speed, and stop at the main verb.
Ask what you were holding in your head when you got there.
If the answer is "a subject I had to keep open" or "I had not found the
verb yet", the sentence needs straightening.

A second test for overload:
count the independent claims after the main verb.
One is a sentence.
Two joined by a real relation is a sentence.
Three, or two joined only by "and", is two sentences waiting to be split.

## Where sentences go wrong

**The buried actor.**
Something in the sentence is doing the acting,
and it is not the subject.
Put it in front and the sentence usually needs no other repair:

- "A `Factory` class nested in every shape is machinery Python does not need."
  becomes "Python does not need a `Factory` class nested in every shape."
- "A dictionary of classes, whether you fill it by hand or the classes
  fill it themselves, is the ordinary Python factory."
  becomes "The ordinary Python factory is a dictionary of classes,
  whether you fill it by hand or the classes fill it themselves."
- "and uncommenting the line that passes a `BrokenFactory` to
  `GameEnvironment` produces `protocol member ... is not defined`"
  becomes "Uncomment the line that passes one to `GameEnvironment`,
  and the checker reports `protocol member ... is not defined`."

**The subject held open.**
The subject arrives, then a relative clause, a participle, a "such
as" phrase, a parenthetical, or a citation, and only then the verb.
Ten or so words of gap is the threshold (nine was enough for Bruce to
mark "an action that must run on every entry into that state appears
once" in chapter 31); a parenthetical citation in the gap is the
threshold on its own.
`tip subject-gap` (`tools/subject_gap.py`) lists the sentences at nine
or more words, with a baseline of judged keeps.
Three repairs, each putting the verb right after its subject:

- Move the modifier after the verb, as a comparison or a trailing
  "such as": "A caretaker that keeps every past state, such as the
  `History` class in `history.py`, keeps every one of those tuples
  alive" becomes "A caretaker that keeps every past state keeps every
  one of those tuples alive, as the `History` class in `history.py`
  does"; "Every optimization that skips or reuses work, from a cache
  to a database query planner, depends on the same
  interchangeability" becomes "Every optimization that skips or
  reuses work depends on the same interchangeability, from a cache to
  a database query planner".
- Turn the modifier into a when-clause: "A handler far enough up the
  stack to report the failure cannot read the locals that would
  explain it" becomes "When a handler sits far enough up the stack to
  report the failure, the locals that would explain it are out of
  reach"; "A field that stays small, or that each edit replaces
  instead of extends, keeps the total proportional to `k`" becomes "A
  field keeps the total proportional to `k` when it stays small, or
  when each edit replaces it instead of extending it".
- Give the modifier its own sentence: "A decorator like `@final`,
  which sets an attribute and leaves enforcement to the type checker,
  is a *marker*" becomes "A decorator like `@final` is a *marker*. It
  sets an attribute and leaves enforcement to the type checker"; a
  parenthetical gloss moves the same way: "The `[CV]` tag (for "class
  variable," another name for a class attribute) marks an attribute
  the class stores" becomes "The `[CV]` tag marks an attribute the
  class stores. It stands for "class variable," another name for a
  class attribute".

Leave alone a coordinated subject ("A module or a package with the
same name"), a short appositive that names the subject, and a
relative clause of nine or ten words that is the sentence's claim and
reads once ("A method that needs the class rather than an instance
can be a `classmethod`").
The older examples:

- "Letting each subclass register itself through `__init_subclass__()`
  (see [Metaprogramming](...)) removes that line too"
  becomes "`__init_subclass__()` (see [Metaprogramming](...)) lets each
  subclass register itself. That removes the `SHAPES` line too"
- "so a `kind` read from a configuration file, a request, or a command
  line is arbitrary code rather than a shape name"
  becomes "so a configuration file, a request, or a command line can hand
  it arbitrary code instead of a shape name"

**The overloaded sentence.**
One main verb, then a colon and three consequences,
or two independent facts joined by "and".
Split at the seam and let each stand:

- "Because a `class` statement is executable code, every call would
  define fresh `Circle` and `Square` classes: two shapes from different
  calls would share behavior but not a class, failing `type(a) is
  type(b)` and `isinstance()` alike, and `Shape.__subclasses__()` would
  be empty until the first call, then gain a duplicate on every call
  after that."
  becomes three sentences: the classes get redefined; what that does to
  identity; what it does to `__subclasses__()`.
- "The module body, and with it the registration, does not run until the
  first use of the imported name, and an import written only to trigger
  registration never uses that name."
  becomes two sentences, since the second fact does not depend on the
  first.

A because-clause and a so-clause in the same sentence is the same
finding: split at the seam.

**The noun rescued by stacked modifiers.**
A vague noun ("the form", "the way", "the machinery", "the effect")
followed by a reduced relative clause and then a "where" or "that"
clause. The reader holds the noun open across two layers.
Delete the noun and state the mechanism:

- "uses one to show the form a factory-object design takes where a class
  is not an object you can store"
  becomes "includes one because a language that cannot store a class in
  a dictionary must wrap each constructor in an object"

**The elliptical predicate.**
A "do", "does", or "is" standing in for a verb phrase that is now a
clause away. Spell the verb out, or split so the ellipsis sits next to
what it replaces:

- "the two nested classes satisfy it without naming it, and the
  `ShapeMaker` in the annotation makes the checker verify they do"
  becomes "... conform without naming it. The `ShapeMaker` in the
  annotation makes the checker verify that they conform."

**Punctuation carrying too much.**
A parenthetical wedged between verb and object, or a comma where the
sentence needs a colon:

- "raises a `TypeError` (`cannot pickle '_thread.lock' object`) instead
  of cloning" becomes "raises a `TypeError` instead of cloning:
  `cannot pickle '_thread.lock' object`"
- "removes the other reasonable use, configuring a builder once and
  building from it twice" becomes "... use: configuring a builder once
  and building from it twice"

**Doubled possession and other said-twice phrases.**
Small, but they are what makes a straightened sentence still feel heavy:

- "a subclass that gives itself a `registry` of its own"
  becomes "a subclass that defines its own `registry`"
- "a list of references to each direct subclass of `Shape`"
  becomes "a list of `Shape`'s direct subclasses"

## Boundaries

- **A definitional "is" stays.**
  "Checking against a Protocol is structural typing" is a definition,
  where "is" carries the claim.
  The finding is an abstract noun propped up by a relative clause,
  not every copula.
- **Terms of art stay.**
  "That is the dissolution *Design Patterns* describes" looks like a
  buried actor, but "dissolution" is the book's word in chapters 22, 26,
  and 27, and chapter 27 phrases it the same way.
  Grep the book before rewording a noun that reads like jargon;
  if other chapters use it, it is a term, and changing one instance
  breaks the set.
- **Bruce's "we" stays.**
  The book addresses the reader as "you", and new prose uses "you"
  unless "we" clearly reads better in that sentence.
  A "we" already in the chapter is Bruce's choice, like his em-dashes:
  do not change it to "you", however the sentence is otherwise rewritten.
- **Splitting is not always right.**
  Two clauses joined by a real relation (because, so, but) are one
  thought and stay one sentence.
  Split when the join is "and" or a colon carrying a third claim.
- **Do not cut past the meaning.**
  A sentence that loses its reason or its consequence is not
  straightened, it is broken.
  Restore the missing half rather than trimming further.
- **Leave the listings alone.**
  A long line inside a fenced block is the listing's problem,
  gated by ruff and the `widths` check, not this pass's.
- **Check the exemption records first.**
  `deep_review_db.md` in the repo root carries standing exemptions,
  and `bruce_edit_db.md` carries the promoted editing rules.

## Boundary with the neighboring passes

- `elements-of-style` and `activate` cut words and fix voice.
  If deleting words fixes the sentence, they already did it;
  what is left for this pass is a sentence whose every word earns its
  place and still reads twice.
- `literal` replaces a figure of speech with the mechanism.
  That often produces a longer noun phrase, which is why this pass runs
  after it.
- `cohesion` orders sentences within a paragraph.
  Splitting a sentence hands `cohesion` and `antecedents` new material,
  which is why this pass runs before both.
  If the fix is to move a sentence, leave it for `cohesion`.

## Check the claim while you have the sentence open

A straightened sentence states its claim more plainly than the tangled
one did, which is exactly when a wrong claim becomes visible.
Before rewriting any sentence that describes what a listing does,
read the listing and confirm the claim.
The chapter 30-47 sweep found nine factual errors this way, none of
which any gate could catch: a click that recolors neighbors described
as recoloring the clicked cell, "every concrete class must inherit"
when one concrete class in the listing did not, "two details" that
listed three, a method credited with promoting the wrong operand.
Fix the claim in the same edit; a clear sentence that says the wrong
thing is worse than the muddle it replaced.

## Verify and report

Touched prose gets `tip reflow CH=NN` (Semantic Line Breaks),
then `tip verify`, then read `git diff Chapters/`:
a changed `#:` marker means an edit strayed into code, so investigate it.
A split sentence can add a `prose` warning (a new sentence opening with
"There is", a new passive), so run `tip prose CH=NN` too,
and compare its warning count against the committed chapter
(`git show HEAD:Chapters/NN_*.md > scratch.md; vale scratch.md`,
never `git stash`, which races with any other pass running beside you).
Report each change as the sentence's failing shape and the fix.
List any sentence you judged overloaded but left, with the reason.
Bruce reviews the diff and commits himself.

## Accrued patterns

Sentence shapes Bruce has flagged that the categories above do not name
yet. When he identifies a new one, add it here as a bullet with a
before/after pair, and it becomes part of every future pass.

- **The intransitive verb that reads as transitive.**
  "A factory that omits `make_obstacle()` still constructs" means "can
  be instantiated" but invites "constructs what?", and worse when the
  subject is a factory, whose job is constructing.
  Name what succeeds: "Python accepts a concrete factory class that
  leaves out `make_obstacle()`, and accepts its instances too."
- **The misplaced modifier.**
  "a class with a `find()` method deriving from a `FindRoot` interface"
  has the method deriving.
  Move the modifier next to what it modifies: "a class deriving from a
  `FindRoot` interface, with a `find()` method".
- **Cause after effect.**
  "`publish` still calls `.get()` instead of indexing. Indexing inserts
  an empty list as a side effect" makes the reader hold the effect open
  until the cause arrives.
  Lead with the cause, or join them with "because":
  "`publish` reads with `.get()` because indexing a `defaultdict` inserts
  an empty list as a side effect."
  Within one sentence the same rule: the construction that succeeds
  comes before the error that waits for the call.
- **A term used before it is introduced.**
  "the half that reaches a caller before they run anything" three lines
  before "the mark works in two halves"; "untagged" a page before "tag"
  is explained; "the naive loop" for a loop the text never called naive.
  Introduce the term at its first use, or use the plain noun there and
  save the term for where it is defined.
- **A definition quoted instead of explained.**
  "Separate the construction of a complex object from its representation"
  is GoF's sentence, the one everyone repeats and nobody parses.
  Say what it means: "build a complex object in steps, keeping the
  step-by-step assembly separate from the finished object."
  The book may still cite the source; the reader gets the meaning first.
- **The verbless fragment posing as a sentence.**
  "An `Observer` interface, an `Observable` base class, and a two-phase
  notification:" before a listing, or "A well-known object others use to
  find services" in a table of imperative intents.
  Give it a verb: "The classic design has three parts: ..." and "Keep
  one well-known object where ...".
- **A hypothetical the reader must build mid-sentence.**
  "Define a factory class and stop there: creating an instance of it
  still succeeds" asks the reader to write imaginary code, then changes
  subject twice.
  Give the sentence one actor for its whole length, the one that is
  really acting (Python, the checker, the driver), and state what that
  actor does with the case.
- **The appositive summary noun with a negative relative.**
  "The Context becomes useful when something must hold the current
  algorithm between calls, a job no parameter can do" stacks four costs
  in five words: the reader supplies the missing "that", holds "job"
  open across an object gap, builds "a parameter does this" in order to
  cancel it, and works out which job "a job" names, since it names only
  the preceding clause.
  Name the actor and say what it does:
  "A parameter carries a strategy into one call and is gone when the
  call returns, so a Context earns its place when the algorithm must
  outlast the call."
  The same shape appears as "a case no listing here builds", "a way no
  argument list records", "a name no descriptor claims", and in subject
  position as "a builder nothing decorates is absent from the table".
  Restoring "that" fixes only the first cost, so it is not the repair.
  Where the absence is the claim, keep the negative and give it a main
  clause with its object in place ("No listing here builds one."),
  or name the thing instead of the quantifier ("an undecorated
  builder", "the type with no values").
- **An "and" joining two clauses with different subjects** (2026-10-15).
  "`action` defaults to a function that does nothing, and a state with
  more to do supplies an `action` as the third constructor argument"
  joins a default and its override with an additive "and", so the
  reader expects the second clause to continue the first subject's
  story and must work out the contrast from the content.
  Test by substitution: if "but", "so", "while", or "whereas" fits where
  the "and" sits without changing the meaning, the "and" is not additive,
  and the fix is a period: "`action` defaults to a function that does
  nothing. A state with more to do supplies an `action` as the third
  constructor argument."
  A second tell is weight: each clause is a claim the reader needs on
  its own, so neither should ride on the other.
  Keep the "and" when the clauses share a subject or are two steps of
  one action ("`run()` prints the message and then calls `action`").
  The same rule is in the global `CLAUDE.md` under Writing style.
  A split also gives the second clause a subject position for its
  noun: "The helper is still a generator, and the generator that calls
  it delegates to it" (Bruce, 2026-11-15, chapter 45: 'is "it" the
  helper or the generator') became "The helper is still a generator.
  The calling generator delegates to the helper."
  When the two clauses are the short sides of a contrast, the
  connective can replace the "and" in place of a period: "whereas",
  with subjects of one kind on both sides (R65, the cohesion pass).
  R67 in `bruce_edit_db.md`. `[AND]` in
  `tip sentence-shapes ARGS=--survey` lists the wider shape, and the
  author's own rewrites fire it, so read each hit with the test above
  (the two clauses are about different things, and neither explains
  the other) and never split on the list alone.
- **A colon standing in for a conjunction** (2026-10-15).
  "Python supplies `self` only when the lookup finds the function on
  the class: a function stored there is a descriptor, and reading it
  through an instance binds that instance" puts a second claim, the
  reason for the first, after a colon, so the reader who expects the
  first half to be completed starts a new sentence instead.
  A colon is a pointer: the words before it announce something
  unfinished (a count, "this shape:", "the error is:") and the words
  after it deliver it (the items, the example, the quoted text).
  Insertion test: "namely" or "that is" after the colon keeps the
  meaning, so the colon stays; "because", "so", "and", or "but" fits
  instead, so the colon becomes a period or that conjunction.
  Deletion test: cover the first half, and if the second half makes
  its own claim as a full sentence, it takes a period.
  Weight: a colon delivers one thing, so two clauses joined by "and"
  after it mean the first claim gets a period.
  Fix: "Python supplies `self` only when the lookup finds the function
  on the class. A function stored there is a descriptor, and reading it
  through an instance binds that instance."
  The same rule is in the global `CLAUDE.md` under Writing style.
- **A phrasal verb split around a noun phrase** (2026-11-04, Bruce:
  "general style: carries out the request").
  "waits while the driver carries the request out" is the verb held
  open: the particle carries the verb's meaning ("carry" is transport,
  "carry out" is perform), and the reader finishes "carries the
  request" before "out" arrives and revises it.
  Put the particle beside its verb whenever the object is a noun
  phrase: "carries out the request", "looks up the name", "turns off
  the sensor", "shuts down the generator".
  A pronoun or a one-word code span stays before the particle
  ("carries it out", "looks `name` up"), since English puts it there.
  Leave a particle that opens a path or a measure ("leaves the amount
  up to you", "stops one level up"), and a verb whose joined form has
  another meaning or none ("pass the error up", "lets zero through").
  `tip sentence-shapes` lists the shape as `[PRT]`, a default rule
  with a baseline of judged keeps; R56 in `bruce_edit_db.md` has the
  sightings, and a heading with the shape takes one verb instead.
- **Two pictures across one comparison** (2026-10-28, Bruce on chapter
  45: "asking the reader to hold two things at once").
  "`drive()`, imported unchanged, answers a request yielded two
  generators deep the same way it answers one from `interview()`'s own
  body" makes the reader build one picture, hold it, build a second,
  and then compare the two, all inside one clause.
  A comparator ("the same way", "the same X as", "as X as", "like",
  "unlike", "rather than", "instead of") with a verb-bearing term on
  each side is the shape.
  Drop a modifier the context already supplies, or make the second
  term a name the reader has, or give each picture its own sentence:
  the new thing, then the mechanism, then the relation.
  "`drive()` is imported unchanged. The requests now come from
  `ask()`, one generator below `interview()`, and `yield from` passes
  each one up to the driver, so `drive()` sees the same `Question`s it
  saw in `interview_generator.py`."
  Keep two bare verb phrases around "rather than" or "instead of",
  terms short enough to read as names, a comparison of two things the
  section just showed, and the idioms ("as soon as", "like any other").
  `tip sentence-shapes CH=NN ARGS=--survey` lists the shape as `[TWO]`.
  Since 2026-11-09 it prints only the hits nobody has judged; after
  reading them, record the keeps with `ARGS=--survey-accept`, which
  takes in every unjudged hit in the chapter and its Solutions file.
  R51 in `bruce_edit_db.md` has the sightings.
- **A relative clause with its object in front.**
  "A machine whose states a test must enumerate belongs in chapter
  31's table" (Bruce, 2026-11-12: "??").
  Three noun phrases arrive before a verb ("a machine", "whose
  states", "a test"), and "states" can be read as a verb on the way.
  The subject is only six words from its verb, so `tip subject-gap`
  is quiet.
  The relative clause is a condition on the subject: write it as one,
  in subject-verb-object order, and give the main clause what is left:
  "If a test must enumerate a machine's states, use chapter 31's
  `Enum` design."
  Keep a clause whose subject is a pronoun or one short code span with
  the verb right after it ("the value it sends").
  Grep the scope for `whose`. C69 in `bruce_edit_db.md`.
  "One" is the same stand-in (Bruce, 2026-11-17, chapter 46: "weird
  wording, confusing"): "The `Console` in `greeter.py` is one this
  chapter defines" sets "one" and "this chapter" side by side before
  "defines". Name the thing and give the sentence its real actor and
  news: "Stateless provides three dependencies, one of them named
  `Console` like the class in `greeter.py`".
  Grep the scope for `(is|are) (the )?ones? `.
  The form with no pronoun, at the end of a sentence, the same day:
  "A *Memento* belongs to the enum designs, which keep the state in a
  value a record can hold" (Bruce: "awkward confusing").
  "A value a record" is two noun phrases with no verb between them,
  and both are stand-ins: the value is an `Enum` member and the
  record is the *Memento*.
  Name them, and the clause turns into subject-verb-object:
  "In the enum designs, the current state is an `Enum` member, which
  a *Memento* can store in a field."
  No grep finds this form; read for a noun followed directly by "a"
  or "the" and a second noun.
- **An argument that skips a step** (2026-11-13, Bruce on chapter 45:
  "make this paragraph easier to understand").
  Every sentence can be short and true while the paragraph leaves out
  the steps between them:
  "One of the two must call the other. If the consumer calls the
  producer, the consumer keeps its loop. Without generators, the
  producer starts at its first line on every call, so you cannot
  write the producer as a loop. You write it as a state machine:
  variables that hold the loop's locals and its position, and code
  that reads them on every call to find where to continue."
  In a paragraph that argues, find each "must", "cannot", and "so",
  and ask what fact licenses it and whether that fact is on the page.
  A "must" with no reason becomes the fact and its cases
  ("Either the consumer calls the producer to get each value, or the
  producer calls the consumer to deliver it").
  A "cannot" becomes the failure the reader can picture
  ("As the called function, the producer starts at its first line on
  every call, so a loop in the producer starts over each time").
  A term comes after the sentences that say what it consists of
  ("To continue where the previous call stopped, the producer keeps
  that loop's position and locals in variables that outlive a call.
  Each call begins by reading those variables. A function written
  that way is a state machine"), never before them with a colon.
  The scenario states every condition the argument uses.
  This one needed three: "Consider two ordinary functions in a single
  thread: a producer that computes a series of values, and a consumer
  that uses each value before the producer computes the next".
  Each answers a counterexample, so probe each step with one before
  writing it: a producer that returns a list is called once and keeps
  its loop, and two threads with a queue keep both loops.
  The repair adds sentences, so the paragraph splits where the
  argument turns (R29): the situation, the case walked, the resolution.
  Keep a step the chapter has taught by name.
  The writer of an argument knows its missing steps, so a reread by
  the writer confirms it; walk the "must"s instead.
  After a second flag on one paragraph, stop repairing phrases and
  read the paragraph as an argument.
  C34 in `bruce_edit_db.md`.
  The same holds for a paragraph that describes (2026-11-16, chapter
  46): "Besides its result, an Effect's type declares two things: the
  dependencies the Effect needs and the ways it can fail. Both go out
  on the yield channel that every generator has." drew three flags
  in a row, "Besides its result,", "go out on", and "every generator
  has.", each one "awkward".
  Say what the paragraph is for (what the type declares, and how the
  generator carries each part), then give each part its sentence and
  its verb: "An Effect's type declares three things: the dependencies
  the Effect needs, the ways it can fail, and the result it produces.
  The Effect yields its requests for dependencies and its failures,
  and it returns its result."
- **An opener that sets one member of a set aside.**
  "Besides its result, an Effect's type declares two things:" (Bruce,
  2026-11-16, chapter 46: "awkward")
  The reader holds the exception before the set exists.
  "Its" points forward to a noun that has not arrived, and "two
  things" leaves out the member the opener named: the type declares
  three.
  State the whole set in its own order, here the order of
  `Effect[A, E, R]`, then say what holds for which members.
  The chapter's other site read two ways as well: "Besides matching
  lookups, the DI registration key sets the type ..." (lookups that
  match, or the act of matching them) became "The DI registration key
  matches lookups and sets the type for which an instance answers".
  Keep an opener whose member the page has just described ("Apart
  from that hazard,", after the paragraph on the hazard).
  Grep the scope for
  `^(Besides|Apart from|Aside from|Beyond|In addition to) `.
  R71 in `bruce_edit_db.md`.
- **A claim that carries two more clauses.**
  "The Effect version separates the handling from the logic, so a
  second caller can catch the same three failures and choose
  different messages, retry the whole pipeline, or let one failure
  through to the edge, while the pipeline stays as written."
  (the reading-level pass, 2026-11-28; Bruce kept all 21 of its
  edits on the Reading-Level Rewrites page, and eight had this shape)
  A claim, then "so", "because", "while", or "and" twice more, with
  two subjects or three: the reader holds the claim while sorting out
  which clause depends on which.
  End the sentence at the claim. The consequence opens the next
  sentence and keeps its connective: "The Effect version separates
  the handling from the logic. So a second caller can ...".
  Keep a claim with one consequence that reads at one pass, three
  clauses with one subject, and a sentence the next one points at.
  `tip reading-level CH=NN ARGS="--code it --target 8 --longest 40"`
  lists the candidates: read each sentence of 30 words or more, and
  each section above grade 8.
  The grade picks the place and does not judge the sentence. Five of
  that pass's 21 repairs changed no sentence boundary: they put a
  noun where a pronoun had two candidates (R12).
  The pass over the other 41 chapters that day changed 136 passages,
  96 at this shape and 17 at a pointer.
  Where the "so" skips a step, write the step before you split:
  "..., so the return type differs from one name to the next. `Any`
  is the one annotation that fits every name".
  After a split, reread the sentence after the seam: a "there", an
  "it", or an "also" that reached past a subordinate clause now meets
  a full sentence. In Solutions 32 a split made "In this grid, ..."
  a sentence, and the next sentence's "there" then pointed at the
  grid; it now names exercise 8's version.
  A repair that adds a clause to both sides of a comparison is
  heavier than the sentence it replaces, so that sentence stays
  (chapter 36's "a one-element change copies as much as a rewrite of
  every element").
  R72 in `bruce_edit_db.md`.
