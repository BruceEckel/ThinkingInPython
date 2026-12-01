---
name: deep-review
description: Deep-review a book chapter as both editor and teacher: a correctness/editing pass, a teaching pass (misconceptions, lookalike pairs, mechanism vs. outcome, near-miss code, plus chapter-level pedagogical structure and whether the material is in the right order), a house-style audit of listings, and a prose pass for confusing, odd, or out-of-character wording. Fixes and additions you are confident in get implemented; the rest are reported. Use whenever asked to deep review, thoroughly review, or audit a chapter.
---

# Deep-reviewing a chapter: four passes, not one

A request to "deep review" a chapter puts you in two roles at once,
editor and teacher. The editor fixes what is wrong. The teacher supplies
what is absent. A review that does only the first is a proofread.

The editing pass is correctness: verify every technical
claim (web-search anything post-cutoff or version-dependent), run the
chapter's gates, execute the extracted scripts directly and compare
against their `#:` markers — repeatedly for timing-comparison booleans,
since the self-healing gate would silently flip a flaky `True` to
`False` — and fix outright errors in prose or code.

The teaching pass asks what's *missing*, which a correctness pass never
surfaces. Read as a first-time reader and apply these lenses:

- **Misconceptions:** what would a reader still misunderstand after each
  section? What question does it raise but not answer?
- **Lookalike pairs:** list every pair of similar constructs the chapter
  uses (`asyncio.sleep()`/`time.sleep()` was the canonical miss); is the
  difference taught, or just assumed?
- **Mechanism vs. outcome:** does each example show *how* the machinery
  works, or only the final result? The test: could a reader narrate the
  mechanism from the output alone? Tracing output (start/resume lines)
  often teaches more than a summary number.
- **Near-miss code:** what would a reader plausibly write instead of the
  shown idiom (`[await c for c in coros]` instead of `gather()`), and
  does the chapter warn them it behaves differently?

Those four lenses work section by section. The teaching pass has a
second altitude: a chapter can pass all four and still be hard to learn
from, because the difficulty is in the order and the pacing rather than
in any one passage. Read the chapter again, front to back, as someone
meeting the topic for the first time, and ask:

- **One claim, one arc.** State the chapter's claim in a sentence. Then
  check that each section moves that claim forward. A section that could
  be cut with nothing downstream noticing should be cut, or the claim is
  bigger than the sentence admits and needs restating.
- **Motivation before mechanism.** Does the reader know why they need
  this before being shown how it works? A section that opens with
  machinery makes them decode syntax with no reason to care, and the
  reason is usually sitting a page later where it does no good.
- **One new thing per listing.** Each listing should introduce a single
  unfamiliar element. A listing that teaches the chapter's topic and an
  unrelated construct at once splits the reader's attention and teaches
  neither. Move the unrelated part into its own listing.
- **Nothing used before it is taught.** Every term is defined at first
  use, and no listing depends on a construct introduced later in the
  book. The reverse direction matters too: when a chapter leans on
  earlier material, it should say which chapter, and a named link
  (`[Iterators](22_Patterns--Iterators.md)`) beats "as you saw earlier", which
  goes stale silently when chapters are split or renumbered.
- **Escalating difficulty.** The first listing in a section should be
  the smallest thing that makes the point, with complications added one
  at a time afterward. A section that opens at full complexity and then
  simplifies is inverted.
- **Order is a choice, not a given.** The previous bullets check each
  section against its neighbors. This one checks the sequence. Write
  one line per section naming what it assumes and what it introduces,
  then read the two columns down the page. Nothing later should appear
  in an earlier "assumes" column, and a concept introduced far from its
  first use is a candidate to move. A chapter often sits in the order it
  was drafted, which is the order the author worked things out rather
  than the order a reader needs.
- **Where the question arises, where it is answered.** Mark the point a
  reader first wants an explanation, and the point it arrives. A long
  gap means moving the answer up or saying plainly that it is coming.
  Two tells: a section that opens by re-establishing context from three
  sections back, and an aside that exists to hold the reader off.
- **Justify each transition.** For each section, say in one sentence why
  it follows the one before. "It is also about this topic" is not a
  reason, and a run of such answers means the chapter is a list of
  sections rather than an argument. Sections that could be shuffled
  freely usually should be merged or cut.
- **Front-load the payoff.** If the most convincing listing is the last
  one, consider a stripped-down version near the opening as motivation,
  with the full version staying where it is. A reader who sees what the
  chapter buys them decodes the machinery with a reason to care.
- **Price the rearrangement.** A move is not free. Check what it
  breaks: terms the moved section defines, listings that build on its
  code, cross-references from other chapters that name a section title.
  Paying that price is part of making the move, so fix everything the
  move touches in the same change; a move whose price you cannot settle
  (because only the author knows what a dependent passage should now
  say) is one of the few findings that stays a block.
- **Exercises earn their place.** Each exercise should be answerable
  from this chapter, and the set should cover the chapter's main claims
  instead of clustering on whichever section was most fun to write.
- **The reader can do something new.** By the end, name the capability
  the reader gained. If the honest answer is "understands a concept",
  the chapter probably needs a listing they could adapt to their own
  code. The conclusion carries part of this load: it is titled for its
  content and adds an insight rather than rehashing the chapter.

A third, mechanical pass audits each listing against the house style
in `thinking-in-python-skill.md`: the book's listings must practice
what its chapters preach. The trigger is an *unexplained* deviation.
`interned_color.py` hand-rolls what a dataclass generates and the
prose says why, which is fine; chapter 19's `Meter` carried a
hand-written field-assigning `__init__` for no reason, which is the
drift this pass exists to catch. `grep "def __init__(self" Chapters/`
is a cheap sweep for the most common case.

A fourth pass reads the prose for language rather than content. Hunt for
any word or phrasing that is confusing, odd, or out-of-character. The
target the whole time is a simple, plain, clear explanation: short
sentences that drop unnecessary words without going terse, no
flourishes, nothing that obscures the point.

- **Confusing:** a sentence that needs a second reading. The cause is
  usually a buried subject, a pronoun with two possible referents, or a
  clause order that gives the consequence before the condition.
- **Odd:** a word that is technically correct but not the word this book
  would use. A metaphor standing in for a literal statement is the
  common case: "the check lands before the loop" means it runs before
  the loop, and "the annotation's spelling" means how it is written.
- **Out-of-character:** vocabulary or rhythm that doesn't match the
  surrounding chapters. Newly drafted prose is the usual source, showing
  up as inflated diction, a throat-clearing opener, or five clipped
  sentences in a row.
- **Overloaded:** a paragraph that explains two things. Say in one
  sentence what the paragraph explains; if that sentence needs "and"
  to join two explanations, break the paragraph at the seam, then
  reread both halves and rewrite what leaned across the break (an
  opening "though" or "also", a pointer, a lead-in sentence, a
  sentence that tangles both concepts) so each paragraph opens on its
  own claim and closes on its own point. Bruce, 2026-10-30: "sometimes
  this requires rewriting both paragraphs." Keep together a claim
  and its reason, a contrast's two halves, and one walkthrough's
  steps. Run this on every paragraph the review touches; it is rule
  R29 in `bruce_edit_db.md`, with chapter 45's trap paragraph as the
  before/after.
- **Obscuring:** prose that sounds explanatory but leaves out the reason
  or the consequence. Cutting words is right only when the meaning
  survives the cut, so restore the missing half instead of trimming
  further.
- **Vague:** an abstract noun, a pointer phrase, or a verdict standing
  where the sentence could say what the machinery does: "the annotation
  states the arrangement", "`next()` and `send()` do that work", "the
  same shape of trace", "reads better". The reader asks which
  arrangement, what work, better how, and the sentence does not answer.
  Write what the reader would observe (the value, the call, the frame,
  the output line, the diagnostic, the field) and check it against the
  listing before writing it. A term the chapter defines and a judgment
  that sits beside its mechanism stay. The `literal` skill's "Vague
  descriptions" section has the test and the calibration pairs (Bruce,
  2026-10-22, from chapter 45 and the book-wide sweep that followed).
- **Restating:** a sentence beside a listing that says what the listing
  or its `#:` markers already show: a line narrated ("`next(conversation)`
  starts the generator and produces a `Question`"), an annotation read
  aloud, a clause paraphrased ("`worker()` catches the exception, prints
  the message, and yields again"). A sentence goes if the code already
  shows it, and stays if it tells the reader something the code cannot:
  where an exception lands, why two output lines sit together, which way
  a value travels through a chain, what would happen without a line, why
  an annotation is what it is, what a driver must do. Rule R47 in
  `bruce_edit_db.md` has the test and the chapter 45 pairs (Bruce,
  2026-10-25). A cut must not orphan a `[n]` tag. A lead-in is read
  the same way (Bruce, 2026-11-19, chapter 44: "this restates the code
  that follows"): one that gives each call's literal argument and its
  result ("A `NonZero` that holds 2 passes to `slope()`, while
  building one that holds 0 raises a `ValueError`:") narrates the
  listing below it, and one that states the rule the listing
  demonstrates stays.
- **List punctuation:** every bullet item starts with a capital. An
  item that is a sentence ends with a period; one that is a fragment
  ends with nothing, the test being whether the items could be
  separated from one another with commas. An imperative clause is a
  sentence ("React to each new subclass: `__init_subclass__()`."), a
  list where one item carries a second, full sentence keeps its
  periods throughout, and an item that is a clause and comma-separable
  both takes no period. Numbered exercise lists are sentences. Rule
  R48 in `bruce_edit_db.md` has the pairs (Bruce, 2026-10-28).
- **Additive adverb after a change of subject:** "also", "too",
  "as well", or "likewise" in a sentence whose subject differs from
  the previous sentence's. The adverb adds a member to a set the
  previous sentence set up, and a new subject is the reader's first
  candidate, so a sentence that meant to add to its predicate is
  misread: "A closure keeps its captured variables between calls.
  The generator keeps its place as well" said the closure keeps its
  place. Read the sentence both ways; if the subject reading is
  false, name the thing added ("keeps its locals and its place",
  "copies on the way in as well as on the way out") or let another
  word carry it ("removes that last change"). A subject reading that
  is the claim stays ("Pyright accepts the read too"). `tip
  sentence-shapes CH=NN ARGS=--survey` lists the candidates nobody
  has judged as `[ADD]`; rule R49 in `bruce_edit_db.md` has the
  pairs (Bruce, 2026-10-28).
- **One picture per clause:** a comparison ("the same way", "as X
  as", "like", "rather than", "instead of") whose two terms each
  carry a participle, a relative clause, or a clause, so the reader
  builds two pictures and then compares them inside one clause
  ("answers a request yielded two generators deep the same way it
  answers one from `interview()`'s own body"). Give each picture
  its own sentence, the new thing first, then the mechanism, then
  the relation, or make the second term a name the reader already
  has. Keep two bare verb phrases around "rather than", terms
  short enough to read as names, and idioms ("as soon as").
  `tip sentence-shapes CH=NN ARGS=--survey` lists the ones nobody
  has judged as `[TWO]`; rule R51 in `bruce_edit_db.md` (Bruce,
  2026-10-28). A read keep of either rule goes into the survey
  baseline with `ARGS=--survey-accept`.
- **Reversal of expectation:** a verb that promises an action or a
  possession, then an object that cancels it: "runs none of the
  body", "raises no exception", "has no `__slots__`", "prints
  nothing". The reader builds the action and takes it back. Say what
  happens instead ("the body runs later, when the driver calls
  `next()`", "Python continues"), and keep the negative where the
  absence is the claim, half of a contrast, or a diagnostic's wording.
  A rewrite that avoids the word and gives the reader nothing to
  picture ("with its body still to run") is worse than the negative.
  The shape turned around, a negated subject ("no annotation
  expresses it", "No tool checks the step"), gets the same test;
  `tip watch-words CH=NN ARGS=--tier 1` lists it as advisory, and
  about half such sentences are the absence as the lesson.
  `tip watch-words CH=NN` lists the candidates; rule R50 in
  `bruce_edit_db.md` has the pairs (Bruce, 2026-10-28).

Before you run one of the report-only checks this skill names
(`tip sentence-shapes`, `tip watch-words`, `tip overclaims`), read its
section in `tools/PROSE_CHECKS.md`: what the rule matches, its repair,
and its judged keeps. Read "Accepting hits into a baseline" there
before any `-accept`.

The style rules and watch list in the global `~/.claude/CLAUDE.md` are
the standard for this pass. `banned_phrases.py` gates a handful of them;
the rest are found by reading, and a word on the watch list is a prompt
to reread the sentence rather than an automatic deletion. Rewriting
usually beats deleting: a sentence that needed "actually" or "only"
often had a vague subject or a buried contrast, and fixing that removes
the word on its own.

Person is part of the same standard. The book addresses the reader
as "you", and prose you write uses "you" unless "we" clearly reads
better in that sentence. A "we" Bruce wrote is his choice, like his
em-dashes: leave it, and do not report it as a finding.

When a chapter documents a third-party library, read that library's
source before asserting anything about it. Its exports and docstrings
are not enough. Reading `stateless`'s `functions.py` and `effect.py`
overturned two claims I had already given the author: that `retry` had
no equivalent (it exists, and its signature explains why it decorates a
function rather than an Effect), and that `catch()` missing a raised
exception was a library bug (it is correct behavior, since `catch()`
matches yielded values). `.venv/Lib/site-packages/<pkg>/` is right there.
Probe with `reveal_type()` for types and a scratch script for runtime.

Split the findings by confidence, not by kind. Implement everything you
are confident in, including the teaching additions: a lookalike pair that
needs contrasting, a near-miss the reader would write, a mechanism the
listing shows only by its outcome. Report the rest, and say what you
would do and why so the author can decide in one reading rather than
asking you what you meant.

The review file is a decision queue, and every block in it costs Bruce a
decision, so hold reporting to a high bar: a block that has only one
sensible answer wastes the attention the hard blocks need. Most findings
have only one sensible answer. When in doubt, write the block's case in
your head: if it takes one sentence and no reasonable reader answers
"well, it depends," implement it and record it in the applied-directly
list instead. Err toward implementing. A wrong small edit costs Bruce one
line of `git diff`; a needless block spends the attention the real
questions need.

Confidence here means you know the fix is right, not that the fix is
small, and no category of finding is off-limits to implementing.
Listing placement, section cuts, voice and pacing changes,
claim-strength adjustments, taste choices between defensible fixes, and
changes that touch a heading or drag another file along are all yours to
make when you can decide them. Decide them the way the author would:
pick the fix you would defend, make it, and record it in the
applied-directly list with the alternative noted in a few words when one
was close. The structural ones carry mechanical follow-through, and
doing the change means doing all of it: a moved or cut section takes its
cross-references and defined terms with it (the "price the
rearrangement" check is work you do, not a cost you report); a changed
heading updates every link to its anchor, gated by `heading_links.py`;
renumbered exercises renumber `Solutions/NN_name/README.md` in the same change,
gated by `check_solutions.py`; and any of these ends with the full
verify loop.

A block is reserved for the two cases you cannot close yourself:

- The answer needs something only Bruce has: whether a silence is
  deliberate, what he intends a section to claim, a fact or number the
  chapter does not contain.
- You tried to decide and genuinely could not: the defensible fixes
  change the chapter's meaning in different directions, and nothing in
  the book settles which one it wants.

A finding that is real but that you judge should not be acted on goes
under a "Considered and declined" heading, not into a live block, so it
is recorded without costing a decision.

Any new listing follows the full verify loop in `CLAUDE.md` (fenced
block with `# slug.py` first line, deterministic markers or wide-margin
threshold booleans, sync, gates, `tip reflow CH=NN` on the new prose).

Accrued note from chapter 46's fourth review (2026-11-17, Bruce: "this
whole section seems to just be a jumble", then "What can I ask you to
do with this chapter so that it isn't so jumbled and confusing?"):

- Three earlier reviews of that chapter checked every claim against
  the library's source and reported no structural finding. The order
  pass then found six moves in one sitting. Run the "Order is a
  choice" table on every review, including one asked for as a
  correctness check, and put it first: it is cheap, and its findings
  change which sentences the other passes read.
- Four shapes the table found, each worth looking for by name. A
  catalog section (the library's built-in dependencies) set between a
  concept's declaration and its first use. A hazard paragraph that
  reasons about a function whose listing is in the next section. A
  subsection that uses a construct (`catch()`) one section before the
  section that teaches it. A section that shows the mechanism and
  then the problem it solves (`greeter.py` before `plain_greet()`).
- For each function, class, or library name a paragraph mentions,
  check that a listing or a sentence above it has shown that name.
  The check is mechanical, and it found three of the six moves.
- A moved section is cheap when the chapter links by anchor and
  listings import by file name: the moves changed no anchor and no
  listing. The price was in sentences written against the old order
  (a pointer "below", a preview of the section that used to follow),
  so read every seam, the lines above and below each heading, after
  the moves.
- Section order is this skill's to fix. `super-prose` reads sentences
  and paragraphs, and its "reader's read" reports an order finding
  here.

Accrued note from chapter 46, later the same day (Bruce on The
Simplest Effect: "the example here is the trivial case of a pure
function, and I don't think it gives enough context. What I'd like to
do is add minimal examples which each do only one thing ... This way
the reader can see each one in isolation"):

- "Escalating difficulty" asks for the smallest thing that makes the
  point, and four reviews took `double()`, an Effect with zero
  Effects, for it. A concept's trivial case makes no point about the
  concept. The test for a section's first listing: say what the
  concept manages, then look for it in the listing's output. If a
  plain function would print the same line (`42`), the listing is the
  trivial case.
- The trivial case can stay first. Its lead-in says it is the trivial
  case, and one minimal listing follows for each kind of thing the
  concept manages (a side cause, a side effect, a failure), each
  doing one thing, before the sections that teach the machinery. This
  is "Front-load the payoff" at the size of a section.
- A minimal listing uses constructs its section has not taught
  (`need()`, `supply()`, `@throws`). Give each construct one sentence
  the listing supports, with the link to its section on the name
  (R16), and no sentence that says a later section explains it (R7,
  C21). Keep the listing to one definition: a dependency that the
  standard library or the library provides (`random.Random`,
  Stateless's `Console`) needs no class of its own.
- Check each example for a second thing of the kind it isolates
  before calling it minimal: a sentence that said a `Need` declares
  "which of the two kinds" was false of a `Console` a function reads
  and writes, and `tip overclaims` listed it.
- C97 in `bruce_edit_db.md` has the sighting.

Accrued notes from the chapters 18-38 review sweep:

- "reach for" sits in `tools/data/banned_phrases.txt` and is an easy tic to
  type when drafting new prose; the gate catches it, but check drafts
  for it before running the gate.
- "promise" as a metaphor has no gate and cannot get one: the book has
  ~30 deliberate uses (chapter 20's four "OOP promise" section themes,
  9/12's promise-rather-than-placeholder contrast, 39's Future/Promise
  catalog row, `Effect.runPromise` inside a TypeScript listing), so a
  literal `banned_phrases.txt` entry would fail the build on all of
  them. Check it by reading. A `Promise` is a concrete object in
  JavaScript and Python readers map it onto `Future`, so the metaphor
  misreads as the concurrency construct, worst in 19/44/45/46/47.
  Say what the thing does: an annotation *declares*, *states*, or
  *requires*; a checker *enforces*. Watch for the metaphor shifting
  mid-sentence, one thing promising and another keeping the promise.
- Cross-chapter threads now exist whose ends must stay consistent when
  either end is edited: reflected operators and `NotImplemented` are
  taught in 32 (`radd_dispatch.py`) and applied in 34 (`expr.py`, plus
  its exercise 6); exact-type dict dispatch starts in 27 (the event bus's
  `type(event)`) and is noted again in 31 (engine), 32 (OUTCOME table),
  and 37 (`bins[type(piece)]`); the registry factory's caveats
  (import-time registration, `__name__` collision, `cls.registry` via a
  classmethod) live in 26's Hazards of Self Registration, which 14
  (`register.py`), 17 (`init_subclass.py`), and 37 (`Trash.registry`)
  point at; frozen-is-shallow is demonstrated in 20
  (`frozen_leaky.py`) and assumed by 22's `NamedTuple`-vs-frozen
  contrast and 35/36's immutability arguments; the load-bearing-`Any`
  bargain runs 22 → 33; the constructor-starts-the-engine trap runs
  24 (`premature_engine.py`) → 31 (StateMachine's `__init__`); 29's
  Distinguishing the Wrappers section (the Proxy/Decorator/Adapter/
  Façade map) leans on 25 and 14; 21's dissolves-into-the-language
  thesis (Norvig footnote, #when-a-pattern-dissolves) is what 22, 23,
  26, and 27 cash in by linking it; 21's "Design the communication, not
  the parts" principle (Alan Kay) is the stated reason for the openings
  of 22, 27, and 30, and points back to 20's Protocols Generalize,
  Composition Adapts and forward to 46's `Need`. This list was last verified
  against the book on 2026-10-22, after the 2026-10-16 renumbering
  had left six of its chapter numbers one too high.

## Review-file workflow

The findings you report rather than implement go into a review file on disk,
so Bruce can vet them before any change lands.

All review files live in a directory called `deep_review`.
When you first create that directory, add a file named `!Notes.md`.
That file is for Bruce's own use; never assume it holds instructions for you,
and do not act on its contents.

Each review file has the same name as the chapter it reviewed, so
`deep_review/12_Techniques--Data_Classes_as_Types.md` reviews
`Chapters/12_Techniques--Data_Classes_as_Types.md`.
Create the `deep_review/` directory if it does not exist;
a completed round is distilled into `deep_review_db.md` and then deleted,
so an absent directory is the normal starting state.
It holds the reported findings for Bruce to check and modify.
Write each finding as a self-contained block that stands or falls on its own:
the section or line it applies to, what is wrong or missing, and the proposed
change with its reasoning.

**The applied-directly list.** The changes you implemented during the
review also get a record in the same file: after the rename instruction
and the review's opening paragraph, a section titled `## Applied
directly`, one line per change naming the place, the fix, and the reason
in a few words. It is a record, not a request, so no checkbox; Bruce
reverts anything he dislikes from the `git diff`, and a later review
reads the list so it does not re-propose what is already in the chapter.
Leave the section out when a run implements nothing.

Order the blocks by decreasing importance, not by position in the chapter.
Importance means how much the finding needs Bruce's judgment: first the
questions where the answer changes what the chapter says or how it reads,
then the smaller calls where either answer is defensible. Bruce reads the
top of the file with full attention, so a finding placed too low gets
less scrutiny than it deserves. Nothing in the file should be a change
you could have made yourself: those went in the applied-directly list.
A file with two blocks in it is a good outcome, not a thin review.

End every block with a reject checkbox on its own line, after the finding it
governs:

> `[] Reject`

Putting it last means Bruce reads the case before the verdict, so the checkbox
sits where the decision gets made rather than before he knows what it is about.

An empty `[]` means the change is live and will be applied.
Bruce rejects a change by putting an `X` in the box, `[X] Reject`, instead of
deleting the block. The rejected block stays in the file as a record, so a later
review can see the suggestion was already considered and declined.

Before writing findings, check for a completed review of the same chapter: the
most recent `~`-prefixed file for it (see Successive reviews below).
Any block marked `[X] Reject` there is a suggestion Bruce already declined, so
do not raise it again. Carry those rejections forward, so a new review does not
re-propose what a past one settled.
Read that file's applied-directly list and its "Considered and declined"
section the same way: the first records edits already in the chapter, the
second records findings a past run judged not worth acting on.

When no `~`-prefixed file exists for the chapter, read `deep_review_db.md` in
the repo root instead. It is the distillate of the previous review round, kept
when `deep_review/` was cleared for a clean-slate pass. It holds the rejections
Bruce made, the standing exemptions (deliberate choices that look like rule
violations, so they keep drawing findings), and one open question never settled.
All of it binds exactly as a `~` file's contents would. Read it even when a `~`
file does exist, since it carries decisions older than that file.

Begin the review file with this instruction, verbatim, so it travels with the
file:

> When this file has been applied, change this file's name so it has a leading
> `~` to indicate completion.

When Bruce finishes editing, he hands the file back with an instruction like
`do deep_review/12_Techniques--Data_Classes_as_Types.md`. Then:

1. Read the review file. Apply every block whose checkbox is empty (`[]`).
   Skip every block marked `[X] Reject`; it is a declined suggestion kept as a
   record, not a change to make. Leave the rejected blocks in the file.
   The applied-directly list and the "Considered and declined" section are
   records of the review run, already settled. Do not re-apply either.
2. Apply the live changes to `Chapters/NN_name.md`, following the same
   verify loop any new listing or prose edit follows in `CLAUDE.md`.
3. Rename the review file to the next name in the completed-review series (see
   Successive reviews), which adds the leading `~` the file's own instruction
   calls for. Use `git mv` when the file is tracked. The `~` marks it done.
4. Remind Bruce to run `tip verify`.

**Which variant to apply.** A live block that offers several fixes gets the
one the block recommends, unless Bruce says otherwise. He annotates a choice
inline, in double brackets (`[[do this]]`, `[[cut the parenthetical]]`), and
that annotation outranks the recommendation.

**A block that argues against itself is declined.** When the recommendation is
not "which fix" but "do not make this change at all" (`I lean toward not doing
this`, `I would not do it`, `I do not recommend this`), leave the chapter
alone even though the checkbox is empty, and say in the report that the block
was skipped for that reason. An empty checkbox means Bruce did not veto it; it
does not mean he asked for a change the block itself argues against. Only an
explicit annotation turns such a block back on.

The cleaner move is to avoid the collision when writing the review: a finding
worth recording but not worth making belongs under a heading that marks it as
considered and declined, not in a live block.

A `~`-prefixed file in `deep_review/` is a completed review.
Leave it alone unless Bruce asks.

**Successive reviews.**
The active review is always the unprefixed `deep_review/NN_name.md`, and there
is at most one at a time. When a chapter is reviewed more than once, keep every
completed review as history by numbering them.
The first completed review is `deep_review/~12_Techniques--Data_Classes_as_Types.md`,
the second `deep_review/~12_Techniques--Data_Classes_as_Types.r2.md`,
the third `...r3.md`, and so on.
On completion, rename the active file to the next free number in that series.
The carry-forward step reads the most recent completed review, the
highest-numbered one, which already accumulates every earlier review's
`[X]` rejections.
