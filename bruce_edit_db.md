# Bruce-edit rule store

Editing practices induced from Bruce's own edits to `Chapters/`, written by
`/bruce-edit-capture` and consumed by `/bruce-edit-apply`. Two skills share
this one file: `.claude/skills/bruce-edit-capture/SKILL.md` mines a diff and
proposes entries, `.claude/skills/bruce-edit-apply/SKILL.md` applies the
promoted ones to a chapter or to the book.

**This file is a workbench, not a fourth style guide.** The permanent homes
for style rules are the global `~/.claude/CLAUDE.md` watch list, the
`activate` skill's "Accrued patterns", and the `deep-review` skill's accrued
notes. A rule that proves out gets filed into whichever of those fits, and its
entry here records where it went in a `Home` field. The entry stays here
afterward anyway, because being in a style guide is not the same as having
been applied to 47 existing chapters, and only this file drives that sweep.

**Promotion.** One sighting makes a candidate. A second independent sighting,
in a different chapter, promotes it to a rule. Only rules are applied. Bruce can
also promote on one chapter's evidence (R2-R9 were, on 2026-08-29); the
entry records that, and its first sighting from another chapter confirms
or narrows it.

**Retirement is permanent.** A rule or candidate Bruce rejects moves to
Retired with his reason and is never proposed again, in any wording. Without
that record, every capture round re-proposes the same rejected rule.

---

## Entry format

Both Rules and Candidates use this shape. Rules are numbered `R1, R2, ...`
and candidates `C1, C2, ...`; a promoted candidate keeps its sightings and
takes the next free `R` number. A number is used once. The next free `C`
number is one more than the highest `C` number anywhere in this file,
the "was C114" notes of promoted rules included, since a promoted
candidate's heading is gone from the Candidates section. C112 and C113
were each given out a second time on 2026-12-12 and renumbered C115 and
C116 the same day.

```
### R1. Short imperative statement of the rule

**Test.** How to decide whether the rule fires at a given site. A rule with
no usable test cannot be applied and should stay a candidate.

**Keep when.** The exception, if the evidence shows one. "None seen yet" is
an honest value here and marks the rule as needing care during a sweep.

**Sightings.** 2
- `22_Chapter` 2026-08-15, was Claude-written:
  "the count would be wrong again" -> "the count would still be wrong"
- `31_Chapter` 2026-08-20, was Bruce-written:
  "..." -> "..."

**Home.** activate (Accrued patterns) | CLAUDE.md watch list | deep-review |
this file only
```

The verbatim before/after pairs are the point of the entry, not decoration.
When a rule later looks wrong, re-read its sightings rather than arguing from
its wording; the wording is my summary, the pairs are the evidence.

A rule that adds something is worth more than a rule that cuts something, and
is rarer in a diff. Mark additive rules so a sweep can weight them: a store
made entirely of cut-this-word rules will sand the voice off the book.

---

## Rules

Promoted, two or more sightings, applied by `/bruce-edit-apply`.

### R1. Give "raises" an object

**Test.** The verb "raise"/"raises"/"raising" with no object after it:
end of sentence, a comma, or an adverb/conjunction ("raises instead",
"returns or raises"). Supply the exception's name where the text knows
it, otherwise "an exception".

**Keep when.** The object is fronted in a relative clause ("the exception
it raises", "whatever `slope()` raises", "what it re-raises"). Code and
`#:` markers are never touched.

**Sightings.** 3 (additive)
- `26_Patterns--Factory` 2026-09-01 (`6f638b05`), was Claude-written:
  "A placeholder raises only when something calls it" -> "A placeholder
  raises an exception only when something calls it"
- `24_Patterns--Template_Method` 2026-08-29, was Claude-written:
  "The `class Typo` statement raises instead of finishing" ->
  "The `class Typo` statement raises a `TypeError` instead of finishing"
- `Solutions/14_Techniques--Decorators`, `Solutions/24_Patterns--Template_Method`,
  `Solutions/47_Effects--Stateless_in_Practice` 2026-08-29, found by sweep after
  Bruce named the rule: "returns or raises." -> "returns or raises an
  exception."; "this one raises instead" -> "this one raises an exception
  instead"; "returns rather than raises" -> "returns a value rather than
  raising an exception"

**Home.** CLAUDE.md watch list (global, Writing Style) and activate
(Accrued patterns). Bruce reported the rule as one that "has been lost";
no prior record of it existed anywhere in the repo, the skills, or memory.

### R2. Cut the tally of what a technique costs

**Test.** A clause or sentence whose content is a price/cost accounting of
what a mechanism requires: "the price of", "it costs nothing", "it costs
one decorator", "one base-class method, and", "it needs nothing added".
Delete the accounting and let the mechanism's own sentence lead.

**Keep when.** A measured cost (time, memory, a benchmark) is the subject.

**Sightings.** 3 (removal), all `24_Patterns--Template_Method` 2026-08-29, was
Claude-written:
- "The empty step is the price of the `...` defaults above. They make a
  step optional," -> "The `...` defaults make a step optional,"
- "The type checker, via `@final`: one decorator, and an override of
  `run()` is reported before the program runs." -> "The type checker, via
  `@final`. Discovers an overridden `run()` before the program executes."
- "The interpreter, via `__init_subclass__()`: one base-class method, and
  the offending subclass is refused" -> "...`__init_subclass__()`. An
  offending subclass is refused"; "It needs nothing added, but it only
  works when" -> "This only works when". Bruce also objected in
  conversation to "It costs one decorator" and the list's "Each has a
  cost" framing before the rewrite.

**Home.** this file only. Promoted at Bruce's call on one chapter's
evidence ("accept all", 2026-08-29).

### R3. Don't use an identifier's word in its ordinary sense nearby

**Test.** A prose word that is also a method, function, or variable name
in the section's listings (`shape`, `field`, `module`, `kind`), used in
a different sense in the same section. Choose a synonym for the prose
sense and keep the identifier's word for the identifier. Content words
only (Bruce, 2026-10-04, Sweep Decisions page): a function word or a
common verb used as an identifier (`run`, `order`, `one`, `first`,
`times`, `group`, a capture named `only`) is a skip, since a reader
does not confuse the English word with the identifier; the earlier
sightings on `run()`/"runs" and `fix`/"fixes" stand as history.
The chapter's subject vocabulary counts like an identifier's word
(widened 2026-10-19, chapter 31): beside a chapter whose subject gives
a word a technical sense (entering and leaving states; a set of
actions; a lookup key), the ordinary sense of that word reads as the
technical one, so "the message the action left" reads as leaving a
state and "the message the action set" reads as a set of actions.

**Keep when.** The prose word names the identifier itself ("`run()` runs
the steps" is about `run()`).

**Sightings.** 9 (additive), 6 chapters (the line read "6 (additive),
3 chapters" until 2026-12-12, two bullets behind the list)
- `26_Patterns--Factory` 2026-09-01 (`40323f50`), was Claude-written, in
  a chapter whose class is `Shape`: "the shape a factory-object design
  takes" -> "the form a factory-object design takes"
- `26_Patterns--Factory` 2026-09-12 (`4ab635e2`), was Claude-written, in
  a chapter where `kind` is the selector parameter of six listings: "a
  factory of the same kind as `factory()`" -> "a factory, of the same
  form as `factory()`"
- `24_Patterns--Template_Method` 2026-08-29, was Claude-written:
  "an override of `run()` is reported before the program runs" ->
  "Discovers an overridden `run()` before the program executes"
- "the quick fix" / "the fixed algorithm" / "What Actually Fixes the
  Algorithm" -> "the quick repair" / "the anchored algorithm" / "What
  Anchors the Algorithm" (Bruce: "the word 'fix' seems to be used in
  both senses in this chapter")
- `31_Patterns--State_Machines` 2026-10-19, Bruce's note on the
  `vending_demo` lead-in, in a chapter about entering and leaving
  states: "followed by the message the action left:" -> "then the
  `message` that the rule's action wrote:" ("set" was tried first and
  read as a set of actions)
- `31_Patterns--State_Machines` 2026-10-19, beside a dictionary's
  keys: "The engine's lookup keys on `type(event)` exactly, one
  dictionary lookup rather than an `isinstance()` test against each
  row." -> "The engine looks up rules by the exact `type(input_)`, so
  finding them takes one dictionary lookup rather than an
  `isinstance()` test against each
  rule."
- `45_Effects--Generators` 2026-11-09, was Claude-written (a same-day
  R59 repair): "That restriction calls for a driver: something must
  call `next()` and `send()`." -> "That restriction requires a
  driver: something must call `next()` and `send()`." Bruce: "'calls
  for' ... confuses with the later 'call'". The idiom's word is the
  chapter's term (a call resumes a generator), so the idiom goes.
- `46_Effects--Stateless` 2026-11-17 (`4a441c90`), in an edit of
  Bruce's the same day: "The Effect yields its dependencies, its
  failures, and its result." -> "The Effect yields its requests for
  dependencies and its failures, and it returns its result." `yield`
  is the mechanism in this chapter, and a result is returned. His
  next two questions ("does it not mention the result channel?",
  "why isn't it just 'Console'?") followed from the two words the
  edit had dropped.
- `47_Effects--Stateless_in_Practice` 2026-12-12, was Claude-written,
  found in the super-prose pass Bruce asked for over "`retry()` and a
  Flaky Database" and "`repeat()` and `memoize()`" (the reading is
  Claude's; Bruce has not ruled on it):
  - "A repeat call with the same argument gets that object back from
    the cache." -> "A later call with the same argument gets that
    object back from the cache." The subsection is titled "`repeat()`
    and `memoize()`", and two paragraphs up `repeat()` makes three
    calls, so "a repeat call" reads as one of those. "Repeat" is a
    common verb, which the content-word limit above skips. The limit
    fits a word whose identifier is elsewhere in the chapter, and
    here the identifier is the section's subject.
  - "`spaced()` yields the same interval forever, and `recurs()`
    stops it after `n` yields." -> "`spaced()` returns a schedule
    that yields the same interval forever, and `recurs()` keeps the
    first `n` intervals of that schedule." In a Part whose mechanism
    is `yield`, "`spaced()` yields" says `spaced()` is a generator
    function. `stateless/schedule.py` 0.6.1 has it return a
    `Schedule`, and the schedule's iterator yields.

**Home.** this file only. Promoted at Bruce's call (2026-08-29).

### R4. Front an already-established cause with "Because"

**Test.** "X, so Y" where X restates something the reader already has
(a fact the chapter established, a listing just shown) and Y is the
sentence's claim. Rewrite as "Because X, Y". Narrowed 2026-10-04
(Bruce, Sweep Decisions page, after the book-wide report found 160
sites and the agents said it fires on almost every "X, so Y" that
explains the listing just shown): X must have been *stated in an
earlier sentence of the same passage*, not merely visible in the
listing; the evidential "so" ("the output shows X, so ...") is never
a site; and a sweep applies only the sites rated high confidence.

**Keep when.** X is new information. Bruce's own "no subclass exists, so
nothing can replace the loop" keeps "so": the absence of a subclass is the
point being made. Chapter 26 confirmed this boundary from the other side.
Bruce fronted "Every assignment after `__init__()` reaches the
implementation, so ..." with "Because", then later rewrote the same
sentence back to "so" once he had added "Now" and "via the new
`__setattr__()`", which turned the clause into new information. The revert
is evidence for the exception, not against the rule.

**Sightings.** 6 (3 chapters), plus one keep-when
- `26_Patterns--Factory` 2026-09-01 (`40323f50`), was Claude-written,
  three: "A `class` statement is executable code, so every call would
  define fresh ... classes" -> "Because a `class` statement is
  executable code, every call ..."; "`deepcopy()` copies everything it
  can reach, so a prototype holding ..." -> "Because `deepcopy()` copies
  everything it can reach, a prototype ..."; "`interact_with()`
  dispatches on the character's type, and `obstacle.action()` dispatches
  again on the obstacle's, so the pair of calls" -> "Because
  `interact_with()` dispatches ... the pair of calls". The keep-when from
  the same commit: "Because the registry keys on `cls.__name__` alone,
  two classes ... overwrite" -> "The registry keys on `cls.__name__`
  alone, so two classes ...", where the keying is new information.
- `24_Patterns--Template_Method` 2026-08-29, was Claude-written:
  "`run()` calls methods the subclass supplies, so the subclass must
  finish its own setup" -> "Because `run()` calls methods the subclass
  supplies, the subclass must finish its own setup"
- `24_Patterns--Template_Method` 2026-08-29, was Claude-written:
  "Python functions are first-class, so you can also pass the steps" ->
  "Because Python functions are first-class, you can also pass the steps"
- `25_Patterns--Surrogate` 2026-08-31, was Claude-written:
  "*GoF Design Patterns* gives *Proxy* and *State* different structures
  and so treats them as unrelated" -> "Because *GoF Design Patterns*
  gives *Proxy* and *State* different structures, it treats them as
  unrelated"

**Home.** this file only. Promoted at Bruce's call (2026-08-29); first
independent-chapter sighting 2026-08-31.

### R5. In a labeled list, end the label with a period and explain in sentences

**Test.** A bullet whose lead-in ends with a colon followed by a lowercase
clause, typically starting "it" ("The type checker, via `@final`: it
reports an override."). End the label with a period and write the
explanation as full sentences; a following sentence that refers back to
the label starts "This".

**Keep when.** None seen yet. A colon introducing a listing or a literal
value is not a label.

**Sightings.** 4, one list in `24_Patterns--Template_Method` 2026-08-29, was
Claude-written:
- "Structure, in `template_function.py`: no subclass exists, so nothing
  can replace the loop." -> "Structure, in `template_function.py`. There
  is no subclass, so nothing can replace the loop."
- "Discipline, via the Liskov Substitution Principle: it governs whether
  each step is a faithful substitute" -> "Discipline, via the Liskov
  Substitution Principle. This governs the semantics of whether each step
  is a faithful substitute"
- the `@final` and `__init_subclass__()` items likewise (see R2).

**Home.** this file only. Promoted at Bruce's call (2026-08-29).

### R6. "is required to" becomes "must"

**Test.** "is/are required to VERB" (and "was/were required to"). Replace
with "must VERB" ("had to VERB" in the past).

**Keep when.** A requirement is the subject and named as such ("the
requirement is that..."); a passive reporting who requires it ("the
caller is required by the protocol to...") loses the agent if changed
blindly.

**Sightings.** 1, `24_Patterns--Template_Method` 2026-08-29 (`19b2b1e3`), was
Claude-written:
- "If every subclass is required to supply a step" -> "If every subclass
  must supply a step"

**Home.** CLAUDE.md watch list (global, Writing Style). Promoted at Bruce's
call (2026-08-29).

### R7. Cut the sentence that only points at the next listing

**Test.** A sentence whose only content is a pointer to an adjacent
listing or example ("The example below shows why.", "The following
listing demonstrates this.") with no claim of its own. Delete it; the
listing follows anyway. The same holds for a forward pointer to the next
example or to the rest of the chapter ("The rest of this chapter
replaces call sites like these with ...", "The next example,
`registry.py`, cannot take the same fix. Its whole point is that ...")
where the paragraph that follows makes the claim on its own. The same
holds for a sentence that only announces a list that follows.

**Keep when.** The pointer carries a claim the listing does not make on
its own ("The next listing shows the same trap in a generator").

**Sightings.** 6 (removal), 3 chapters
- `26_Patterns--Factory` 2026-09-01 (`0b7ff81d`), was Claude-written:
  "The next step gives each of those operations its own object." ->
  deleted, ahead of "A *factory object* defines a single `create()`
  method"; "No factory method and no factory class. The `dict` is the
  factory:" -> "No factory method and no factory class:"
- `26_Patterns--Factory` 2026-09-12 (`a03658af`), was Claude-written:
  "The rest of this chapter replaces call sites like these with a
  single place that knows about every shape." -> deleted; the next
  paragraph opens "The solution is to encapsulate object creation."
- `26_Patterns--Factory` 2026-09-12 (`a9731125`), was Claude-written:
  "The next example, `registry.py`, cannot take the same fix. Its whole
  point is that a new `Shape` subclass registers itself" -> "It would
  be even nicer if a new `Shape` subclass would register itself"
- `24_Patterns--Template_Method` 2026-08-29, was Claude-written:
  "The example below shows why." -> deleted
- `27_Patterns--Function_Objects` 2026-09-16, was Claude-written, a list rather than a
  listing: "The alternatives this chapter showed form one list. Go down
  it and stop at the first form that supports what you need:" -> "Stop
  at the first form that supports what you need:"
- `29_Patterns--Changing_the_Interface` 2026-09-16 (`8f94e3f7`), was
  Claude-written, a pointer to a later section: "[Telling the Wrappers
  Apart](#telling-the-wrappers-apart) sorts the four apart." -> deleted
  from the chapter opening
- `46_Effects--Stateless` 2026-11-17 (`4a441c90`), two pointers to a
  later place. Bruce's hand, the opening: "[Stateless in Practice]
  builds examples that combine dependencies and failures." ->
  deleted. And Bruce on the `Need[Console]` example ("the link
  doesn't mention Need"): "[Nothing Runs Yet] explains why that
  request must be a value of its own." -> deleted, with the reason
  given in place (R76, sighting 2).
- The same chapter and day, Bruce: "second sentence is very weird,
  maybe just say something about teaching purposes or something brief
  rather than forward linking which I thought we had a rule about":
  "This chapter builds its own `Console` rather than using the one
  Stateless provides. [Built-in Dependencies](#builtin-dependencies),
  below, says why." -> "`greeter.py` defines its own `Console`,
  rather than using the one Stateless provides, to show that a
  dependency is an ordinary class."
  A pointer that says a later section "says why" or "explains why"
  stands where the reason goes. Write the reason in a clause. The
  keep above ("the pointer carries a claim") does not cover it: the
  claim was in the sentence before, and the pointer carried a
  promise. Claude read this pair as a keep an hour before the flag,
  for that reason. The target section's reason was two words, "for
  illustration", in a sentence that restated the fact a third time;
  that sentence went, and the section's opening recap with it (R19).
  Grep the scope for `(says|explains|shows) why`. One other site in
  the book: `41_Functional--Toolkits`, "[Recursion](#recursion)
  explains why `fib()` keeps its recursive form."
- `44_Effects--Effect_Management` 2026-11-19 (`6c2c2c72`), Bruce's
  hand: "[ZIO] is a library Effect system for Scala. Here is the
  greeting program again. In ZIO it is a description first and a run
  second:" -> "... In ZIO the greeting program is a description first
  and a run second:". "Here is X again." only pointed, and its noun
  went into the sentence that makes the claim. The pointer was
  Claude-written and had stood through every pass; the ZIO heading
  added that hour put it second under a heading, where it showed.

**Home.** activate (Accrued patterns), which already cuts metadiscourse;
this sighting is the concrete pair for it. Promoted at Bruce's call
(2026-08-29).

### R8. Cut a list item's capstone that ranks it against its siblings

**Test.** The last sentence of a list item or paragraph that restates the
item's point as superiority over the others ("It reaches what the other
three cannot: ...", "Only this one catches ...") and adds no mechanism.
Delete it.

**Keep when.** The comparison is the mechanism (the sentence says what the
others miss and why).

**Sightings.** 1 (removal), `24_Patterns--Template_Method` 2026-08-29, was
Claude-written:
- "It reaches what the other three cannot: what the steps do once the flow
  itself is safe." -> deleted

**Home.** this file only. The weakest test in the store; apply with care.
Promoted at Bruce's call (2026-08-29).

### R9. Name the concrete thing instead of a vague adverb or a negation

**Test.** "directly", "potentially", "possibly", a description by what
does not happen ("an attribute nothing reads"), or a vague "other" /
"the only other" whose excluded item can be named, where the concrete
means, frequency, kind, or item can be named ("as arguments",
"sometimes", "a type-checking attribute", "apart from the new
subclass"). Also a bare `only X` whose excluded item the context can
name: write the item ("catches only `AttributeError`" -> "catches
`AttributeError` and lets every other exception propagate"). State
the item's fate positively where a positive exists; "and not Y" is the
fallback (Bruce, 2026-10-04: a negative statement costs the reader the
effort of turning it into what it means). For "directly" and the other
vague adverbs (87 sites in the book-wide report, most of them
"directly"), Bruce's ruling of the same day: write the concrete word
where the listing supports one, and delete the adverb where no concrete
word exists; "directly" rarely changes a sentence's meaning.

**Keep when.** The concrete word is unknown or would be wrong; a hedge
that is the claim ("potentially unbounded") stays. An `only X` whose
alternative is unbounded ("accepts only keyword arguments") stays.

**Sightings.** 7 (additive), 2 chapters, plus about 55 `only X` sites in
roughly 25 files from 2026-10-04 (`c06fecc2`), the `only` sweep applying Bruce's rulings on the Only Shapes page:
- `25_Patterns--Surrogate`: "`hasattr()` catches only `AttributeError`"
  -> "`hasattr()` catches `AttributeError` and lets every other
  exception propagate"
- `46_Effects--Stateless`: "a double that overrides only `print()`" ->
  "a double that overrides `print()` and inherits `input()`"
- `26_Patterns--Factory`: "it lists only direct subclasses" -> "it lists
  direct subclasses and misses their descendants"; "adding a new type
  only changes the factory" -> "changes the factory and no call site"
- `Solutions/46_Effects--Stateless`: "the handler answers only
  `Need[Console]`" -> "answers `Need[Console]` and not `Need[Clock]`"
- Widened to cover `only X` on 2026-10-04, at Bruce's approval.
- `26_Patterns--Factory` 2026-09-01 (`2b18eed8`), was Bruce-written
  (older draft): "you will likely extend your program" -> "you often
  extend that program"; "first use polymorphism to create a common
  interface" -> "first create a base type as a common interface"
- `26_Patterns--Factory` 2026-08-31 (`2b18eed8`), was Bruce-written
  (older draft): "`factory()` is now the only other code that changes"
  -> "Apart from the new subclass itself, `factory()` is the only code
  that changes"; and, Claude-written, "and rules span the steps" ->
  "and some rules apply across several steps"
- `24_Patterns--Template_Method` 2026-08-29, was Claude-written:
  "pass the steps in directly" -> "pass the steps as arguments"
- "an attribute nothing reads" -> "a type-checking attribute"
- "code written later, potentially years later" -> "code written later,
  sometimes years later"
- `29_Patterns--Changing_the_Interface` 2026-09-16 (`144c546f`), was
  Claude-written: "The variations above are Java habits." -> "All three
  approaches carry one Java habit: the adapter inherits from `WhatIWant`
  so that `op()` accepts it."

- `44_Effects--Effect_Management` 2026-10-21 (the edit-start-44 pass, approved on the fault-review page), three:
  "One call up, the side effect is invisible" -> "In the caller, the side
  effect is invisible"; "a caller sees the same thing from each" -> "a
  caller receives `None` from each"; "perform Effects their signatures
  leave out" -> "perform Effects, and their signatures show only the
  arguments and the return type"

**Home.** this file only. Promoted at Bruce's call (2026-08-29).

### R10. Replace a judgment or figure about a mechanism with the mechanism

**Test.** A phrase that evaluates or characterizes rather than describes
("costs nothing", "satisfies", "is the exception", "they expect"), or a
scare-quoted idiom, where the sentence can state what actually happens.
Ask what the reader would observe; if the phrase does not say, replace it.

**Keep when.** The judgment is the claim being made and the mechanism is
already stated nearby, as in a summary sentence that closes a section.

**Sightings.** 18 (3 chapters)
- `25_Patterns--Surrogate` 2026-08-31, was Claude-written, five:
- "puts the check where it costs nothing" -> "puts the check where it
  does not restrict the surrogate"
- "The guard also satisfies `copy` and `pickle`" -> "The guard also makes
  the proxy work with `copy` and `pickle`"
- "both get the `AttributeError` they expect" -> "both get an
  `AttributeError`, which those modules handle"
- "Inheritance is the exception:" -> "Inheritance satisfies both."
- "As long as `Proxy` "speaks for" the class it forwards method calls to"
  -> "As long as code calls `Proxy` in place of the class that `Proxy`
  forwards method calls to"
- `26_Patterns--Factory` 2026-09-01, was Claude-written, three:
  "The registry also never forgets:" -> "The registry also never
  removes an entry:"; "The chained call in `__main__` hides the problem
  by throwing the builder away on the same line that creates it" ->
  "never shows the problem, because it keeps no reference to the
  builder after `build()` returns"; "each implementation picks a side"
  -> "chooses one behavior or the other"
- `26_Patterns--Factory` 2026-08-31 (`40323f50`, `2b18eed8`), five
  more, logged 2026-09-15: "hands `cls.__name__` straight to
  `factory()`" -> "passes `cls.__name__` unchanged to `factory()`"; "A
  *factory object* carries a single `create()` method" -> "defines a
  single `create()` method"; "choosing which object to ask" ->
  "choosing which factory object to call"; "calls it right away" ->
  "calls its `create()` immediately"; and, in Bruce's own older draft,
  "the most sensible first step is to use polymorphism" -> "first use
  polymorphism"
- `27_Patterns--Function_Objects` 2026-09-16, was Claude-written, four, three of
  them flagged by Bruce as a pasted phrase: "bisection declines by
  returning `None`" -> "bisection fails by returning `None`"; "the
  strategy keeps reading those settings after the outer function
  returns" -> "those settings stay available to the strategy after the
  outer function returns"; "because the languages behind those forms
  have no entries above it" -> "The C++ of that book had no lighter
  form that could carry state: a function pointer carried none, and
  closures did not exist yet"; "a `dict` from each event type to the
  functions subscribed to that type" -> "a `dict` keyed by event type.
  Each key maps to a list of handlers, and `subscribe()` appends a
  handler to the list under the event type it handles"
- `29_Patterns--Changing_the_Interface` 2026-09-16, four: "That interface
  makes a library or bundle of resources more comfortable to use" ->
  "The caller sees one entry point and never learns how those classes
  are built and wired together, so the wiring can change without
  affecting the caller" (`1f73cfad`, Bruce's older draft); "When you've
  got "this", and you need "that", *Adapter* solves the problem. The
  adapter needs only to produce a "that"." -> "An adapter's only job is
  to produce the interface you need from the one you have." (`2c5dbf6f`,
  Bruce's older draft, scare quotes gone); "Marking the old interface
  makes the risk visible on a schedule; without the mark, the risk
  surfaces when you delete something." -> "Marking it deprecated keeps
  it working while it tells each caller what to use instead; without
  the mark, nothing tells them."; "someone decided to retire this" ->
  "this should no longer be called" (both `f5a7b213`, Claude-written)

- `31_Patterns--State_Machines` 2026-10-18, Bruce's note "garbled,
  incomprehensible": "so data a state keeps for one machine has nowhere
  to go" -> "so a value stored on a member is shared by every machine
  too"; Solutions 47 the same day: "the request has nowhere to carry
  the range" -> "the request has no field to carry the range"

- `44_Effects--Effect_Management` 2026-10-21 (the edit-start-44 pass, approved on the fault-review page), five:
  "the check moves out of `slope()` and into the type" -> "the type's
  `__post_init__()` runs the check instead of `slope()`"; "escaping
  `slope()` as an exception" -> "reaching `slope()`'s caller as an
  exception"; "instead of touching every call site" -> "modifying";
  "checking the ones you left out takes the language" -> "Only a language
  with native Effects can find the ones you left out, because only its
  compiler reads every call in the body"; "one read of that function
  settles the question" -> "tells you what's happening"

- `45_Effects--Generators` 2026-10-22, Bruce's note "vague" on "states
  the arrangement", then "check and fix the rest of the chapter" and
  "the rest of the book": "so the annotation states the arrangement
  and a type checker enforces it" -> "so the annotation says which
  kind of value each channel carries, and a type checker rejects a
  value on the wrong channel"; "`next()` and `send()` do that work"
  -> "run the body"; "the same shape of trace" -> "the trace gains
  one more `request` line and one more `ask()` line". Fifteen more in
  that chapter, and a book-wide sweep the same day (one Opus agent per
  chapter, about 150 edits). The shape is now the `literal` skill's
  "Vague descriptions" section and the deep-review prose pass's
  "Vague" lens.

- `45_Effects--Generators` 2026-11-01, three sites, Bruce: "vague",
  "sounds like it does the same involving a GeneratorExit", "'lets the
  exception through' is vague": "The exception channel runs the other
  way as well." -> "`throw()` and `close()` deliver an exception from
  the driver into the generator. An exception can travel the opposite
  direction too, from the generator into the driver."; "`close()` does
  the same with a `GeneratorExit` exception." -> "`close()` resumes the
  generator and raises `GeneratorExit` at that `yield`."; "The body lets
  the exception through" -> "`pause()`'s `try` has a `finally` clause
  and no `except`, so Python runs the `finally` block ... and the
  `ValueError` propagates out of the generator."
- `45_Effects--Generators` 2026-11-14, was Claude-written (a repair
  made an hour before), Bruce: "vague, unclear, confusing": "The
  consumer of such a producer has state of its own. It needs local
  variables and loops to track what it has seen, and it may stop
  early." -> "The consumer of such a producer is usually a loop. That
  loop keeps its variables, such as a running total, from one value to
  the next, and it stops when it has enough values, whether or not the
  producer has more." Three abstractions each became the thing a
  reader can picture: "has state of its own" is what the consumer is
  (a loop) and what it keeps, "to track what it has seen" is one
  instance (a running total), and "may stop early" is the condition
  under which it stops.
- `46_Effects--Stateless` 2026-11-17, was Claude-written
  (`9b30696b`, 2026-09-25), Bruce on "That signature is incomplete.":
  "no, it's standard python". The verdict was false as the reader
  takes it: `def greet(name: str) -> None` is a complete signature.
  The mechanism was in the third sentence, which now stands alone:
  "The body writes to standard output, a side effect the signature
  leaves out." A verdict on code ("incomplete", "wrong", "broken") is
  tested by reading it as a plain statement about the code.
- `44_Effects--Effect_Management` 2026-11-26, was Claude-written,
  proposed on the Framing Proposals page and approved by Bruce: "The
  hidden Effects make code hard to understand. A reader who sees only
  the signature must ask:" -> "The hidden Effects make a function
  unpredictable to a reader who sees only its signature. That reader
  must ask:". "Hard to understand" was a verdict over four questions
  that each ask whether a reader can say in advance what a call does.
- `47_Effects--Stateless_in_Practice` 2026-11-28, the session's
  repair inside the reading-level pass, approved on the Reading-Level
  Rewrites page: "`catch_all()` absorbs it into the result union, so
  the guard must be code that reads the result: an annotation ..., or
  a `match` that ends with `assert_never()`. Without such a guard,
  ..." -> "`catch_all()` absorbs it into the result union. The type
  checker then reports an error only in code that reads the result:
  ... Without such code, ...". "The guard" was a role with no earlier
  mention, standing where the passage could say what the type checker
  does. The `catch()` half of the paragraph says it that way ("the
  type checker reports an error at the `yield from`"), Solutions
  exercise 11 shows the report for the annotation, and a `ty` probe
  showed it for the `match`.
- `47_Effects--Stateless_in_Practice` 2026-12-12, was Claude-written
  (Opus 5.5, `84ccf19f`), found by the super-prose pass Bruce asked
  for over "What Retry Cannot Judge". Three figures stood in a
  passage that explains how `retry()` classifies an attempt:
  "To keep a deterministic failure away from `retry()`" -> "To end
  the retry at a deterministic failure"; "so `retry()` treats it as a
  fresh failure" -> "so `retry()` counts all three attempts as
  failed"; "`retry()` sees a success and stops after one fetch" ->
  "`retry()` counts a `str` as a success and stops after one fetch".
  A fourth sentence was a frame around two more, "The mismatch comes
  from the way `retry()` reads an attempt.", and it was cut: the
  paragraph reads the same from its second sentence.
  The paragraph had given the mechanism its verb ("counts any
  returned `Exception` as a failed attempt"), so each repair is that
  verb again (C77). "Sees" for a function that receives values is a
  keep elsewhere ("`drive()` sees the same `Question`s"). Here the
  sentence stood at the step the passage exists to explain, a test of
  the returned value's type, and the perception verb hid that test.
  The vague half of the rule fired in the same passage: "return an
  ordinary value in its place" -> "return a value that is not an
  exception", and in the chapter's closing section "convert it to an
  ordinary value before `retry()` sees it" -> "convert that failure
  to a value that is not an exception". `retry()` tests
  `case Exception()`, and this chapter calls a caught exception a
  value, so "ordinary" excluded nothing the reader could name. The
  book's other four "ordinary value"s (chapters 40, 43, 44, 45) set a
  value against a failure, a bottom, or special syntax, and stay.
  The one sibling, in Solutions 47 exercise 7 (Opus, `11473a0e`),
  took the same repair.
- `47_Effects--Stateless_in_Practice` and its Solutions file
  2026-12-12, was Claude-written, found by the reader's read Bruce
  asked for with "do the suggestions" (the readings are Claude's):
  "The library leaves one gap here. `RetryError` declares an `errors`
  attribute, but ..." -> the first sentence cut. It rated what the
  next sentence states, with a figure ("gap") and a count no reader
  can check.
  Solutions 47 exercise 7: "In Stateless, a selective retry means
  narrowing the channel first." -> "To retry selectively in
  Stateless, write a function that catches the deterministic failures
  and converts each one to a value that is not an exception", and
  "That narrowing takes more machinery than a predicate" -> "A
  function like `screened()` is more code than a predicate". No
  statement in `screened()` narrows a channel: the function catches
  two failures and converts them.
- `47_Effects--Stateless_in_Practice` 2026-12-12, "`repeat()` and
  `memoize()`", was Claude-written, found in the super-prose pass
  Bruce asked for (the reading is Claude's): "That wrapper exists
  because a generator runs once. For the same reason, `retry()`
  decorates the function." -> "If you apply `functools.lru_cache` to
  `save_user()` directly, a later call gets the exhausted generator
  back, so `run()` produces `None`." The reason was a property of
  generators, and the reader had to work out what goes wrong without
  the wrapper. The repair shows that design and its result, under a
  frame (R57), after a probe: with `lru_cache` on `save_user()`, the
  second `run()` printed `None`. The second sentence restated the
  `retry()` paragraph 190 lines up and went (R19).

**Home.** literal (Accrued patterns and the "Vague descriptions"
section), the pass that owns figures; deep-review (prose pass, "Vague").
Promoted 2026-09-01 on the second chapter's sightings (C3 -> R10).

### R11. Cut a scope phrase the book already supplies

**Test.** "In Python", "in Python code", "in your code", "in the system",
"in this design" introducing or qualifying a claim that the chapter
already scopes that way. Delete the phrase.

**Keep when.** The phrase contrasts with another language or another
system ("in Python, unlike Java"), which is the usual reason it was
written.

**Sightings.** 4 (3 chapters)
- `25_Patterns--Surrogate` 2026-08-31, was Claude-written:
  "In Python both are the same few lines of `__getattr__()` delegation"
  -> "Both are the same few lines of `__getattr__()` delegation"
- `26_Patterns--Factory` 2026-09-01, was Claude-written:
  "every place in your code that names a concrete type" -> "every place
  that names a concrete type"
- `26_Patterns--Factory` 2026-09-01, was Bruce-written (older draft):
  "the only other code in the system that needs to change" -> "the only
  other code that changes"
- `46_Effects--Stateless` 2026-11-28, Bruce's hand (`37269623`), on
  a lead-in Claude had written an hour earlier to replace a phrase he
  flagged: "[Generators] covers three topics you need here:" ->
  "[Generators] covers:". "You need here" scoped the list to the
  chapter the reader is in, and the sentence before it ("Stateless
  implements Effects using generators") says why the list is there.
  Claude had kept a restriction because "covers three topics:" alone
  would bound chapter 45 at three. He cut the count as well, and with
  no count the bound is gone. The test for a list's lead-in: delete
  everything after the verb, and if the colon still points at the
  items, the rest was scaffolding. A flagged phrase is tried as a
  deletion, with the words it props up, before it is replaced.

**Home.** CLAUDE.md watch list (global, Writing Style). Promoted
2026-09-01 (C5 -> R11, widened from "In Python" to the family).

### R12. Name a pointer's antecedent only where a competitor exists

**Test.** A pronoun, a clause-level "which", a "there", or a bare "the
class" with a competing candidate in reach gets its noun; one whose
subject just appeared unopposed keeps the pronoun. A refinement of the
`/antecedents` pass rather than a new sweep: that pass fires on
ambiguity, not on pronouns.

**Keep when.** This *is* the keep-when for `/antecedents`. The reverse
sighting from chapter 26 below is the point of the entry: a sweep that
reads the others as "prefer the noun" will overshoot.

**Sightings.** 36 (7 chapters)
- `26_Patterns--Factory` 2026-08-31 (`40323f50`), was Claude-written,
  six: "It covers only the first level of inheritance" ->
  "`__subclasses__()` covers only the first level of inheritance"; "It
  registers itself" -> "`Triangle` registers itself"; "They fail at
  call time" -> "Those bodies fail at call time"; "There the table
  holds classes" -> "In `registry.py` the table holds classes"; "which
  puts the creation method on a class" -> ": that pattern puts the
  creation method on a class"; "which is worse than unnecessary" ->
  "and that dispatch is worse than unnecessary"
- `26_Patterns--Factory` 2026-09-14 (`7ec15c2e`), was Claude-written:
  "the class solves a problem Python does not have" -> "the builder
  class solves a problem Python does not have" (competitor: `Pizza`)
- `25_Patterns--Surrogate` 2026-08-31, was Claude-written, eleven. Ten
  resolved a pointer that had a competitor:
  - "it calls that method in the implementing class" -> "the surrogate
    calls that method in the implementing class"
  - "the class it forwards method calls to" -> "the class that `Proxy`
    forwards method calls to"
  - "constructing it raises a `TypeError`" -> "constructing a `Partial`
    raises a `TypeError`"
  - "the type checker verifies its `f()` and `g()`" -> "the type checker
    verifies the `Proxy`'s `f()` and `g()`"
  - "the lookup on `type(p)` finds that one" -> "the lookup on `type(p)`
    finds `object`'s `__str__()`"
  - "For example, it can count the references" -> "For example, a smart
    reference can count the references"
  - "Give it a `__len__()` that forwards" -> "Give that `Proxy` a
    `__len__()` that forwards"
  - "instead of running attribute lookup, and never calls
    `__getattr__()`" -> "instead of running attribute lookup. That
    function never calls `__getattr__()`"
  - "It also ties this surrogate to one Protocol" -> "That annotation
    also ties the surrogate to one Protocol"
  - "which is what the generic surrogate exists to avoid" -> "and that
    tie is what the generic surrogate exists to avoid"

  One went the other way, where the subject had just appeared unopposed:
  - "because `Proxy` names no methods in `Implementation`, the proxy
    keeps working" -> "because `Proxy` names no methods in
    `Implementation`, it keeps working"
- `29_Patterns--Changing_the_Interface` 2026-09-16, was Claude-written:
  "Because `WhatIUse` calls `f()` and `WhatIHave` has none" -> "and
  `WhatIHave` has no `f()`"

- `44_Effects--Effect_Management` 2026-10-21 (the edit-start-44 pass, approved on the fault-review page), five:
  "every exception it raises" -> "every exception `slope()` raises";
  "Setting the wrong one ... in whatever frame reads it" -> "the wrong
  `ContextVar` ... in the frame that reads the `ContextVar`"; "the way
  `async def` already declares one" -> "declares `async`"; "you find
  them by inspection" -> "find Effects"; "A system that does so is" ->
  "That type system is"

- `45_Effects--Generators` 2026-11-01, Bruce: "this?": "Why does the
  driver need a method for this, when Python already has `raise`?" ->
  "Why does the driver need methods to raise exceptions inside the
  generator, when Python has a `raise` statement?"

- `45_Effects--Generators` 2026-11-15, was Claude-written, nine sites
  in The Suspended Frame and The Restriction Behind the Driver. Two
  were Bruce's questions and seven came from the antecedents pass he
  then asked for on each subsection (`4944b211`, `22617a24`,
  `86298ad0`, `46841ec0`).
  - Bruce: 'is "it" the helper or the generator': "The helper is still
    a generator, and the generator that calls it delegates to it." ->
    "The helper is still a generator. The calling generator delegates
    to the helper." (R67 has the split.)
  - Bruce: "it: await or yield from?": "`await` uses the
    implementation of `yield from`, so the second restriction holds
    for it." -> "holds for `await` too."
  - A kind noun with "the" where the section names several of the
    kind. The two subsections cite PEPs 255, 342, 380, and 492, so
    "the PEP" has four candidates unless the sentence before it names
    one: "The PEP cites" (opening a paragraph) -> "PEP 255 cites";
    "two years before the PEP" -> "before PEP 255"; "kept that
    restriction" (stated two paragraphs up) -> "kept PEP 255's
    restriction"; "The PEP's answer is `yield from`" (opening a
    paragraph after R29's break) -> "PEP 380's answer". Two kept the
    pointer, each one sentence after "PEP 342": "The PEP calls
    coroutines" and "The PEP's trampoline".
  - "A generator cannot specify its driver, so you write it." -> "so
    you write the driver."; "It describes a function by what it
    requests and writes those requests into its return type." ->
    "Stateless describes a function by the requests it makes and
    writes those requests into the function's return type."; "In CLU a
    `yield` calls the loop body, which returns to the iterator when it
    finishes." -> "which runs to its end and returns to the iterator."

- Book `[HEAD]` read 2026-11-16, the 136 hits outside chapters 44 to
  47 (four Opus agents by Part, the session reading every hit beside
  them): ten sentences, each in a passage with a second thing of the
  kind in play.
  - Chapter 19, a `for` loop and the event loop a paragraph apart:
    "so the loop after the block can read each outcome" -> "so the
    loop over `tasks.items()` can read each outcome" (two `for` loops
    follow the block); "The loop runs every timer due at one instant"
    -> "The event loop runs".
  - A listing with several kinds of block: Solutions 19, "when the
    block exits" -> "when the `async with` block exits" (beside `try`
    and `except*`; "the group's block" would have met the listing's
    `except* ValueError as group`), and "A `TaskGroup` guarantees
    ... when the block exits" -> "when its block exits", two
    paragraphs after "the `except` block".
  - "The checker" with a second checker: appendix A beside the
    hypothetical tool ("outside the checker" -> "outside the type
    checker"; "one more object the checker ignores" -> "the type
    checker ignores"), and a Solutions 12 step label under a listing
    that defines `check()`.
  - Chapter 16, "inlines the test and the expression" -> "the output
    expression"; chapter 8, "the comment gives the diagnostic" three
    words after "`# type: ignore`" -> "the `# ty:` comment".
  - Solutions 30, "In that form" -> "With `Broadcasting`": the file's
    term is "the load-time form", and the sentence is false of it.
  The 125 keeps are this entry's keep-when at work: 56 "the checker"
  where the one checker is the type checker, a full term in the
  sentence before, a paragraph about one of the file's terms, a
  listing with one such construct.
- `46_Effects--Stateless` 2026-11-17, Bruce: "what does 'it' refer
  to? Didn't we already create a rule about this?": "A `Need` is a
  request for an instance, and code outside the requesting function
  answers it." -> "... answers the `Need`." The pointer ended its
  clause, four nouns after the one it stood for: "a request", "an
  instance", and "the requesting function" each sat nearer, and
  "answers" takes two of them. `tip pointers` lists an "it" that
  opens a sentence, so no tool listed this one. The test for a
  clause-final "it": when the nearest noun the verb could take is
  another thing, write the noun. Grep the scope for ` it[.,;:]`.
  The chapter had 47 such sites. Three more were rewritten ("the
  type checker rejects it" -> "rejects that `return`", after "where
  the signature expects an `R`"; "so the type checker can verify it"
  -> "verify the dependency", after "in the signature"; "the union
  without it" -> "without `Never`"), and 43 kept, where the nearest
  such noun is the referent.
- `44_Effects--Effect_Management` 2026-11-19, a possessive on a bare
  noun, Bruce: "the list of exceptions? something better than 'its
  lists'". "C++11 deprecated its lists and added the `noexcept`
  keyword ... C++17 abandoned the lists altogether." -> "C++11
  deprecated the list of exceptions ... C++17 abandoned the list
  altogether." The paragraph's first sentence had "a list the
  programmer writes on each function", eight sentences up, and
  "signature", "specification", "implementation details", and "them"
  had come between. "Its" had two owners, C++ and the C++11 just
  named, and the plural was new: every other sentence says "the
  list". Claude wrote "its lists" that day in the C100 repair, which
  moved the history to the paragraph's end and so moved the noun
  away from the sentence that says what it lists. A sentence a repair
  moves is read again for each noun whose identifying phrase stayed
  behind. The test for "its N" or "the N": when the phrase that says
  what N holds is more than a few sentences up, write it again
  ("of exceptions"), in the number the paragraph uses. 35 sightings,
  6 chapters.
- `46_Effects--Stateless` 2026-11-19, a pronoun in a heading, Bruce:
  'awkward and "it" unclear'. "## Effects Propagate, and the Type
  Checker Verifies It" -> "## Effects Propagate". "It" had no noun to
  stand for: the heading's first half is a clause, and the section's
  own sentence says the checker verifies "the declaration", a word
  the heading lacks. The short form matches "### Errors Propagate"
  later in the chapter, and the checker's part is the section's
  second half ("the type checker verifies the declaration"). Three
  links took the new anchor, `#effects-propagate` (chapter 46,
  appendix A, Solutions 46). The test for a heading: a pronoun in it
  stands for a noun that is also in the heading ("Visitor, and Why
  Python Skips It"), and a heading of two clauses joined by ", and"
  is two headings or one claim. A grep of the chapters' headings for
  it, them, this, and that found 21 others; "### Watching It Happen"
  in chapter 38 is the one whose "it" has no noun in the heading,
  left for Bruce. 36 sightings, 7 chapters.
- Reading-level pass 2026-11-28, chapter 44: four pointers in
  sentences the survey listed for their length, each approved on the
  Reading-Level Rewrites page.
  - "Tracking supplies that knowledge. With it you know what a
    function does: whether it is safe to run in parallel with
    another, and what it does when you call it twice in a row." ->
    "With tracking, you know what a function does: ...". The first
    "it" had "tracking" and "that knowledge" as candidates, and the
    next three "it"s mean the function. The comma is the session's:
    "With tracking you know" read "tracking you" as a verb and its
    object, so a noun put in for a pronoun is reread as a new
    sentence.
  - "`Unit` is what it produces on success." -> "`Unit` is what
    `greet` produces on success." The nearest noun was "each console
    layer".
  - "To delay the binding of `ask` to an implementation, it must
    delay the call itself, so it builds a description now and runs it
    later." -> "... the library must delay the call itself, so it
    builds a description now and runs that description later." Three
    "it"s, two referents.
  - "..., and the compiler's ordinary type checking tracks it from
    there." -> "The compiler's ordinary type checking tracks that
    information from there." (R67 has the split.)
  40 sightings.
- `47_Effects--Stateless_in_Practice` 2026-11-28, the nine unjudged
  `[HEAD]` hits for "the channel", Bruce: 'Write "the error channel"
  or "the Ability channel" where a reader could pick the other one,
  and record the keeps.' Five rewritten and four kept. A reader could
  pick the other channel where the passage had it in play.
  - The opening list used the bare term for both channels, two
    bullets apart: "read and write through the channel" -> "through
    the Ability channel"; "A failure that enters the channel as a
    value" -> "enters the error channel as a value". "The whole
    channel" later in that item stays, after its full term.
  - "the decorator lifts what they raise into the channel" -> "into
    the error channel", one sentence before "so it declares no
    Ability". The chapter's earlier sentence has the full term:
    "`@throws` lifts the `Drained` it raises into the error channel."
  - "`catch_all()` takes what the channel declares:" -> "what the
    error channel declares:", the first sentence under a heading
    that says "the Whole Channel", in a subsection that goes on to
    "The orders differ in the Ability channel".
  - "`report()`'s named `catch()` leaves it in the channel" -> "in
    the error channel", ten lines after that Ability channel
    sentence.
  The keeps: "takes all three from the channel's declaration", one
  sentence after "all three errors"; "the failures `@throws` lifted
  into the channel", with "failures" in the sentence and the error
  channel named in the paragraph before; "what the channel holds at
  the point of decoration", two sentences after "stays in the error
  channel"; and "The channel carries only what you put into it",
  which is true of both channels, in a section that makes the point
  for both sides.
- `47_Effects--Stateless_in_Practice` 2026-12-12, was Claude-written
  (Opus 5.5, `84ccf19f`), two sites found by the super-prose pass
  Bruce asked for over "What Retry Cannot Judge".
  "To keep a deterministic failure away from `retry()`, `catch()` it
  inside a function of your own" -> "catch that failure inside a
  function of your own". "It" followed `retry()`, and the listing
  under the sentence wraps the retried function in a `catch()` too,
  so both candidates fit the verb.
  "`catch()` also returns the `NotInteresting` it takes out, so
  `retry()` treats it as a fresh failure" had two "it"s with two
  referents, `catch()` and the `NotInteresting`. The rewrite names
  both: "each attempt returns the `NotInteresting` that `catch()`
  catches, so `retry()` counts all three attempts as failed".
- `47_Effects--Stateless_in_Practice` 2026-12-12, was Claude-written
  (older passes), two sites found by the reader's read of "What Retry
  Does to the Signature" that Bruce asked for with "do the
  suggestions".
  "`RetryError` declares an `errors` attribute, but `retry()` builds
  one as `RetryError(tuple(errors))`" -> "builds the exception as".
  The nearest noun "one" could stand for was the attribute.
  "after the `match` narrows `outcome` from `str | RetryError` to the
  error" -> "to `RetryError`", one sentence after "`outcome.errors`
  raises `AttributeError`".
  49 sightings, 8 chapters.

**Home.** the `antecedents` skill, as a keep-when (its "zero ambiguous
pointers, not zero pronouns" line). Not a separate sweep. Promoted
2026-09-15 on chapter 27's sightings (C6 -> R12). Since 2026-11-15
`[HEAD]` in `tip sentence-shapes ARGS=--survey` lists one shape of
it, a compound term shortened to its head noun ("the channel" beside
"the Ability channel" and "the error channel").

### R13. Next to a cross-reference link, cut the sentence that restates the target's content

**Test.** A sentence or trailing clause beside a link whose claim the
linked section states (read the target to confirm), where the
paragraph's argument stands without it. Delete the sentence, keep the
link.

**Keep when.** The paragraph's next step needs the fact and the reader
should not have to follow the link to get it. The contrast reading C4
started with ("how this differs from the previous section's subject")
is not the rule; the chapter that owns a comparison carries it.

**Sightings.** 4 (removal), 2 chapters
- `25_Patterns--Surrogate` 2026-08-31, was Claude-written: "That refusal
  separates a *Proxy* from a *Decorator*: a decorator adds behavior
  around a call it always makes. This proxy decides whether to forward
  the call." -> "`Guarded` requires `admin` privileges to call
  `erase()`." The Proxy/Decorator comparison lives in
  `29_Patterns--Changing_the_Interface`'s table.
- `25_Patterns--Surrogate` 2026-08-31, was Claude-written: "A *Smart
  reference* proxy adds behavior around each access without refusing
  any." -> "A *Smart reference* proxy adds behavior around each
  access." A contrast cut with no link beside it; the narrowing sets
  this sighting aside rather than claiming it.
- `26_Patterns--Factory` 2026-08-31 (`d6144479`), was Claude-written:
  "a convention rather than concealment, and the convention is all
  Python provides ([Singleton](...) makes the same case)" -> "a
  convention rather than concealment ([Singleton](...) makes the same
  case)". Chapter 24's linked section says "Privacy in Python is advice,
  not enforcement."
- `26_Patterns--Factory` 2026-09-15 (`a9ca27eb`), was Claude-written:
  "`copy.replace()` is the general form of the same operation, working
  on any object that defines `__replace__()`, shown in [The General
  Form of `replace()`](...). A data class defines that method for you."
  -> "`copy.replace()` is the [general form of the operation](...), and
  works on any object that defines `__replace__()`." Chapter 12's
  linked section says `copy.replace()` works on a frozen data class and
  anything else that defines `__replace__()`.

**Home.** this file only. Promoted 2026-09-15, narrowed from C4's
contrast reading (C4 -> R13).

### R15. Make the mechanism the subject where the sentence describes how a design behaves

**Test.** An imperative ("make a common factory create every object")
or a "you can VERB" ("you can remove that line by letting each subclass
register itself") whose content is how the design works rather than
advice to the reader. Put the mechanism in subject position with an
indicative verb: "A common factory creates every object"; "Letting each
subclass register itself removes that line".

**Keep when.** The sentence is advice or an exercise instruction ("Use a
`set` for membership tests"), or "you can" where the option's existence
is the news (the `activate` skill's existing keep, "You can supply a
different `Console` in a test").

**Sightings.** 5 (additive), 2 chapters:
- 2026-08-31 (`40323f50`), was Claude-written: "You can remove that
  line too, so the factory never needs editing when you add a type, by
  letting each subclass register itself through `__init_subclass__()`"
  -> "Letting each subclass register itself through
  `__init_subclass__()` removes that line too, so the factory never
  needs editing when you add a type"
- 2026-08-31 (`2b18eed8`), was Bruce-written (older draft): "Thus you
  can isolate, in one place, the effect of changing from one GUI to
  another." -> "The change from one GUI to another then touches one
  place in your code."
- 2026-09-12 (`a03658af`), was Bruce-written (older draft): "The
  solution is to encapsulate object creation: make a common *factory*
  create every object" -> "The solution is to encapsulate object
  creation. A common *factory* creates every object"; "so you change
  only the factory when you add a new type" -> "so adding a new type
  only changes the factory"

- `27_Patterns--Function_Objects` 2026-09-16, was Claude-written: "You provide a
  function that decides how to compare." -> "That argument determines
  how comparison works."

- `44_Effects--Effect_Management` 2026-10-21 (the edit-start-44 pass, approved on the fault-review page), three, Bruce's hand:
  "If you call a function that writes to an audit log, your function
  writes to an audit log" -> "If your function calls a function that
  writes to an audit log, your function writes to an audit log" (and the
  clock and `ValueError` sentences beside it)

**Home.** activate (Accrued patterns), beside its "you can" keep.
Promoted 2026-09-16 on the second chapter's sighting (C15 -> R15).

### R16. Carry the cross-reference on the term, not in a citation after it

**Test.** A term followed by a parenthetical "(see [Chapter](...#anchor))"
or a trailing ", shown in [Section](...)", where the term or phrase
could carry the link; or a bare term with a defining section elsewhere
in the book ("the MRO") that could be linked on first use in the
chapter.

**Keep when.** The citation points somewhere other than the term's
definition, or the term is already a link to something else.

Widened 2026-10-04 (Bruce, Sweep Decisions page) to the standalone
pointer sentence ("[Modules and Packages](...) covers the import
system.", about six in chapter 02) when the sentence before it already
names the term: fold the link onto that term and delete the pointer.
Keep a pointer sentence that is the paragraph's whole job, such as a
where-to-read-more sentence closing a section.

**Sightings.** 4, 2 chapters, was Claude-written:
- 2026-08-31 (`d6144479`): "I have also used a *generator* (see
  [Iterators](22_Patterns--Iterators.md#generators))." -> "I have also
  used a [*generator*](22_Patterns--Iterators.md#generators)."
- 2026-08-31 (`0b7ff81d`): "`cls.registry` resolves through the MRO" ->
  "resolves through the [MRO](07_Foundations--Classes.md#inheritance)"
- 2026-09-15 (`a9ca27eb`): "`copy.replace()` is the general form of the
  same operation, working on any object that defines `__replace__()`,
  shown in [The General Form of `replace()`](...)." -> "`copy.replace()`
  is the [general form of the operation](...), and works on any object
  that defines `__replace__()`."
- `27_Patterns--Function_Objects` 2026-09-16: "It is a *closure* ([Functional
  Foundations](40_Functional--Foundations.md#closures)):" -> "use a
  [*closure*](40_Functional--Foundations.md#closures)."
- `46_Effects--Stateless` 2026-11-17, Bruce: "Do we introduce
  dependency injection somewhere? this should link to that":
  "Stateless does dependency injection with `Need`." -> "Stateless
  does [dependency injection](11_Techniques--Testing.md#random-numbers)
  with `Need`." Chapter 11 defines the term there, in italics. This
  is the test's second half: a bare term with a defining section
  elsewhere, linked on first use in the chapter.
- `44_Effects--Effect_Management` 2026-11-19, Bruce on Effect
  Management for Python: "do we have something to link to here? If
  not something in the book, the python docs". "The annotation syntax
  can carry the Effect row." -> "The [annotation syntax] can carry
  the Effect row.", linked to appendix A's "A Row Inside `Annotated`"
  (`#a-row-inside-annotated`), the section that writes a row in
  `Annotated` metadata. The sentence claimed a capability and showed
  nothing, and the appendix link two paragraphs down was on the
  appendix's title. A sentence that says a feature "can" do a thing
  the book demonstrates links the feature to the demonstration. The
  book came first: chapter 8 has `Annotated` only as a table row, and
  the Python docs would have been the third choice.
- `47_Effects--Stateless_in_Practice` 2026-12-12, was Claude-written,
  found by the reader's read Bruce asked for with "do the
  suggestions": "applied to a cross-cutting concern." -> "applied to
  a [cross-cutting concern](14_Techniques--Decorators.md)." Chapter
  14 defines the term in its first paragraph, with retrying among its
  examples, and no chapter between 14 and 47 uses it.

**Home.** this file only: a linking convention rather than a prose
register. Promoted 2026-09-16 on the second chapter's sighting (C12 -> R16).

### R17. A reader's experiment is "If you X, Y", not "X, and Y"

**Test.** An imperative whose only purpose is to set up a hypothetical
for the clause after it ("Uncomment the line, and the checker
reports ..."; "Define a factory class and stop there: creating an
instance still succeeds"). Rewrite as "If you X, Y".

**Keep when.** The imperative is an instruction to follow, as in an
exercise.

**Sightings.** 3, 2 chapters, was Claude-written:
- `26_Patterns--Factory` 2026-09-01 (`6f638b05`): "Uncomment the line
  that passes a `BrokenFactory` to `GameEnvironment`, and the checker
  reports" -> "If you uncomment the line ..., the checker reports"
- `26_Patterns--Factory` 2026-09-01, in conversation: "Define a factory
  class with `make_character()` and stop there: creating an instance of
  it still succeeds" flagged as "still hard to follow"; rewritten with
  Python as the actor
- `29_Patterns--Changing_the_Interface` 2026-09-16 (`974e6f15`):
  "Uncomment the commented-out signature in `adapter_variations.py`,
  `what_i_have: WhatIHave`, and the checker reports:" -> "If you use
  that signature in place of the union, a type checker rejects the
  override"

**Home.** CLAUDE.md (global, Writing Style), which already states it as
"No imperative-plus-consequence sentences"; this entry holds the pairs.
Promoted 2026-09-17 on the second chapter's sighting (C9 -> R17).

### R18. Cut the sentence that says what the output demonstrates when the output is on the page

**Test.** A sentence after a listing whose subject is the output and
whose predicate is a verdict on it ("is the point", "produce the same
three lines", "is deliberately monotonous"). Cut it; the markers show
the output.

**Keep when.** The sentence states a consequence the output does not
show on its own (why the lines match, what a difference would mean).

**Sightings.** 3 (removal), 2 chapters, was Claude-written:
- `27_Patterns--Function_Objects` 2026-09-16: "Three identical lines are
  the point: the algorithm changes and the caller stays the same." ->
  deleted
- `27_Patterns--Function_Objects` 2026-09-16: "Those five classes
  produce the same three lines that one function argument produced."
  -> deleted
- `29_Patterns--Changing_the_Interface` 2026-09-16 (`44ec1a58`): "The
  output is deliberately monotonous." -> deleted, after
  `adapter_variations.py`'s six identical marker lines

**Home.** this file only. Promoted 2026-09-17 on the second chapter's
sighting (C20 -> R18).

### R19. Cut the sentence that restates the one before it, or the chapter's opening

**Test.** Two consecutive sentences where the second says the first
again at a different altitude (abstract after concrete, or a claim
after its example); or a section's first sentence that restates the
chapter's opening claim, or (2026-11-13) cites it ("The chapter's
opening treats a function's position in its body as state"), which is
the same recap with a pointer in front; or (widened 2026-10-11) a
paragraph or a closing section whose every sentence restates what a
listing on the page or an earlier paragraph already established. Keep
the concrete one, or the opening; cut the recap. When the abstract
sentence of a pair holds one noun the concrete sentence lacks, move
the noun into the concrete sentence and cut the abstract one.

**Keep when.** The second sentence, or the recap, adds a consequence or
a mechanism the earlier text did not state. A contrast drawn across
several listings that no one listing shows is such a consequence.

**Sightings.** 14, 5 chapters
- `46_Effects--Stateless` 2026-11-18 (`db9ab067`), Bruce's hand, on a
  sentence Claude wrote the day before (`4a441c90`), the
  paragraph-closing shape: "If you forget to declare an Effect, the
  check fails. If you forget to supply a dependency, the check fails.
  Those two checks enforce the Effect tracking and the delayed binding
  of a full EMS. The type checker ensures that you declare each Effect
  and supply each dependency." -> the last sentence deleted. It said
  the two "If you forget" sentences again as one rule. The
  `/super-prose 46` pass of the same day (`847fb746`) kept it, and
  the `[VERB+OBJ]` repair (`b74b5d67`) had used it as the rule
  sentence that fixed the noun in the two above it. A rule sentence
  that closes a paragraph is tested against the paragraph's cases: if
  the cases already state each half of it, the rule is the recap.
- `45_Effects--Generators` 2026-11-13, was Claude-written, both found
  while joining two paragraphs at Bruce's request (C80). The
  section-opening shape in its citation form: "The chapter's opening
  treats a function's position in its body as state. Halfway through
  a loop, a function has done part of its work. Its position
  determines what it does next." -> deleted from the opening of "Half
  a Coroutine by Design". The 2026-11-06 repair (`f4669e3e`) had
  changed a restatement of the chapter's first sentence into this
  citation and kept the two sentences that argue for it. The
  consecutive-sentence shape: "A call preserves the caller's position
  and locals. The caller waits in the middle of its body and continues
  from that point when the call returns." -> "the caller waits in the
  middle of its body. When the called function returns, the caller
  continues from that position, with its local variables intact." The
  keep for a mechanism had held the pair. The abstract sentence's one
  extra noun, the locals, went into the concrete sentence. A grep of
  the book for a sentence whose subject is the chapter's opening
  found no other section that starts this way.
- `26_Patterns--Factory` 2026-09-15 (`a9ca27eb`), was Claude-written:
  "Builder chains have a second use, starting from an existing
  configuration and varying it, covered by `dataclasses.replace()`."
  -> "A second use for builder chains is to vary an existing
  configuration." (the next sentence names `replace()`); "Each stage
  relies on what the previous stage established." -> "Each stage relies
  on the previous stage."
- `26_Patterns--Factory` (`2b18eed8`), was Bruce-written (older draft):
  "You must still find and edit every place that names a concrete type.
  Creation names the type. Use does not, because polymorphism handles
  use. The effect is the same: adding a new type means edits scattered
  through the code." -> "adding a type means finding and editing every
  place that names a concrete type."
- `26_Patterns--Factory` (`0b7ff81d`), was Claude-written: "No factory
  method and no factory class. The `dict` is the factory:" -> "No
  factory method and no factory class:"; "The next step gives each of
  those operations its own object. A *factory object* defines a single
  `create()` method" -> the second sentence alone
- `29_Patterns--Changing_the_Interface` 2026-09-16 (`f99192e5`), was
  Bruce-written (older draft), the section-opening shape: "When you've
  got "this", and you need "that", *Adapter* solves the problem." ->
  deleted from the Adapter section's opening; the chapter's first
  sentence already says "I don't have the interface I need."
- `30_Patterns--Observer` 2026-10-11 (the pass 2e61b3e7..HEAD), Bruce's
  hand, the recap shape: the "Four Scenarios, One Shape" section
  deleted whole; the binding-times advice paragraph at the chapter's
  end cut; two MVC paragraphs marked "[[just recapitulates the code]]"
  and then cut.
- `45_Effects--Generators` 2026-11-14, was Claude-written, Bruce's
  hand: "The callback needs a variable that survives from one call to
  the next, to hold the running `total`. `summing()` returns the
  callback, `consume()`, which captures `total` as a closure variable,
  so `total` outlives `summing()`'s call." -> "`summing()` returns the
  callback, `consume()`, which captures the running `total` as a
  closure variable, so `total` survives from one call to the next."
  The first sentence stated the need and the second met it. The
  need's words ("running", "survives from one call to the next") moved
  into the sentence that shows the mechanism.
- `45_Effects--Generators` 2026-11-14, Bruce's hand, on a sentence
  Claude's super-prose pass wrote earlier that day to map a
  comparison's terms (C74): "A generator and its driver can pass values in both
  directions. The pair resembles threads that pass items through a
  queue" -> "The generator-driver pair resembles threads that pass
  items through a queue". The chapter has shown values passing both
  ways since its second section, so the setup sentence was a recap,
  and the next sentence's subject can name the pair.

**Home.** this file only. Promoted 2026-09-17 on the second chapter's
sighting, widened from consecutive sentences to the section-opening
restatement (C8 -> R19); widened 2026-10-11 to the recap paragraph and
section, approved on the fault-review page.

### R20. Say when the earlier state held instead of "used to"

**Test.** Past-habitual "used to" ("a metaclass used to handle", "This
used to be a Windows concern"). Say when the earlier state held
("before 3.14", "before those hooks existed", "before the change") or
state the present. The purpose sense ("is used to preserve") is a
different phrase, and House.WeakVerb reports it.

**Keep when.** None seen yet.

**Sightings.** 7 (additive), 7 files, 2026-09-17 (`cacb544f`), all
Claude-written; Bruce named the rule ("'that used to' is generally
mushy") on chapter 29's sentence:
- `29_Patterns--Changing_the_Interface`: "A function that used to take a
  string and now takes a `Path` can then warn only the string callers."
  -> "A function that now takes a `Path` in place of a string can then
  warn only the callers still passing a string."
- `17_Techniques--Metaprogramming`: "every case a metaclass used to
  handle" -> "every case a metaclass handled before those hooks existed"
- `19_Techniques--Concurrency`: "This used to be a Windows and macOS
  concern only" -> "Before 3.14 this was a Windows and macOS concern
  only"
- `40_Functional--Foundations`: "fixing the third argument used to mean
  fixing the first two" -> "before 3.14, fixing the third argument
  meant fixing the first two"
- `Solutions/28`: "a bus where `BigDeposit` used to reach only `on_big`
  now reaches" -> "a `BigDeposit` that reached only `on_big` before the
  change now reaches"
- `Solutions/46`: "That change buys a diagnostic where a coin flip used
  to be." -> "That change turns the coin flip into a diagnostic."
- `Solutions/47`: "the evening hours the battery used to cover" -> "the
  evening hours the battery covered before it was added"

**Home.** `styles/House/UsedTo.yml` (a vale warning, in place
2026-09-17) and the CLAUDE.md watch list (global, "Consider rewriting"
tier). Promoted at Bruce's call (2026-09-17, "accept all").

### R21. A colon that joins a claim to its explanation becomes a sentence break

**Test.** A prose colon whose right side is a full clause explaining,
justifying, or expanding the claim on its left ("Subscriptions are
strong references: an observable that outlives its observers keeps
alive ..."). End the claim with a period and let the explanation stand
as its own sentence, capitalized; where the right side is the cause of
the left, reorder so the cause comes first and join with a comma or
"so". Two such colons in adjacent sentences ("X is one use: ... Y is
another: ...") are the strongest signal; recast both ("In X, ... In Y,
..."). Adjacent to a code span containing a colon (`always: 1`), the
prose colon goes even when it is the only one.

**Keep when.** The colon introduces a listing, a bulleted or numbered
list, or a run of parts ("has three parts: an `Observer` interface, a
`Subject` base class, and a `notify()`"); defines a term ("defines only
the communication: a list of callables and the argument it passes
them"); or supplies a direct answer to what the left side sets up ("GoF
leaves one choice open: who calls `notify()`"). R5 covers the colon
after a bullet's label.

Bruce's ruling on the 2026-10-04 book-wide report, where R21 had 501
sites and only 157 rated high-confidence: "Lean towards splitting
sentences at colons." So a medium-confidence site is applied; the
keep-whens above hold where they clearly apply, and a split that
leaves a fragment is the one other reason to keep the colon.

Extended to semicolons on 2026-10-04, after Bruce approved chapter 30:
"Go through the book looking for sentences that can be split into
smaller sentences at ':' or ';'." A semicolon joining two independent
clauses is a site under the same test; the style guide's "tightly
linked" exception and a semicolon separating comma-bearing items are
the keeps.

**Sightings.** 3 rounds, 21 chapters. Bruce named the rule on chapter
30 (2026-09-17, "There are colons that could be removed in favor of
separate sentences"):
- `30_Patterns--Observer` 2026-09-17 (`15f58a2d`), twelve colons, all
  Claude-written: "Subscriptions are strong references: an observable
  that outlives its observers keeps alive the instance" -> "Subscriptions
  are strong references. An observable that outlives its observers keeps
  alive the instance"; "Event handling is one use: a widget keeps a list
  of handlers ... The model-view split is another: the data keeps a list
  of views" -> "In event handling, a widget keeps a list of handlers ...
  In the model-view split, the data keeps a list of views"; "Without the
  copy, `always: 1` would be missing: `once`'s self-removal would skip
  `always`." -> "Without the copy, `once`'s self-removal would skip
  `always`, and `always: 1` would be missing."; "but not here: it cancels
  a failing task's siblings" -> "but not here. A `TaskGroup` cancels a
  failing task's siblings"
- `26_Patterns--Factory` 2026-09-12 (`571d9ec2`): "Both are static
  methods of the type: each takes data and returns an instance" -> "Both
  are static methods within the type. Each takes data and returns an
  instance"; "`of()` needs no `match`, because the `Enum` already holds
  every member it could return: it indexes `list(Month)`" -> "`of()`
  needs no `match`. The `Enum` already holds every member it could
  return, so `of()` indexes `list(Month)`"
- 19 chapters 2026-09-12 (`19f80f40`, "Fewer colons in 26 prose
  paragraphs"), the per-paragraph density sweep (three or more colons
  in one paragraph): `34_Patterns--Composite_and_Interpreter`: "One
  practical limit applies: every function here recurses once per level
  of tree" -> "One practical limit applies. Every function here recurses
  once per level of tree"
- `45_Effects--Generators` 2026-11-15 (`8c183f7f`), the keep, made in
  the other direction by Bruce's hand: "Go 1.23 reverses the protocol.
  The loop body becomes a `yield` function that the iterator calls
  once per value, so the iterator keeps its frame on the call stack
  while the body runs." -> "Go 1.23 reverses the protocol: the loop
  body becomes a `yield` function ...". A period became a colon.
  "Reverses the protocol" announces a change and leaves its content
  open, and the second sentence is that content, the "direct answer to
  what the left side sets up" of the keep above. "Namely" fits after
  the colon and "because" does not. Claude's sentence in the same
  commit has the same form: "PEP 255's generator keeps the coroutine's
  suspended frame and restricts the transfer: each `yield` hands
  control back to the caller of `next()` or `send()`." A sweep that
  splits at colons reads the left side first: an abstract verb whose
  content the right side supplies keeps its colon, and two sentences
  of that form can take one.
- `44_Effects--Effect_Management` 2026-11-28 (the reading-level
  pass, the session's repair, approved on the Reading-Level Rewrites
  page): "Even `greet()` grows: it cannot call `ask` and then `tell`,
  because each call produces a description, not a value, so a `for`
  comprehension chains the two descriptions into one." -> "Even
  `greet()` grows. It cannot call `ask` and then `tell`, because each
  call produces a description, not a value. So a `for` comprehension
  chains the two descriptions into one." "Because" fits after the
  colon, and three clauses followed it, which is the weight tell.
  R72 has the chain.

**Home.** this file only; the 2026-09-12 sweep is recorded in project
memory `colon-splice-audit-completed`. Promoted at Bruce's call
(2026-09-17).

### R22. In Solutions/, label each step paragraph with what its lines accomplish

**Test.** In a `Solutions/*/README.md` file, inside a solution's
"Solution" step, a discussion paragraph that follows a listing and
explains one group of that listing's lines, with no opening label. Open
it with a bold label ending in a period inside the bold: a verb phrase
of two to six words naming what the group accomplishes,
context-independent, the kind of phrase that fits any implementation of
the same design ("Collect the responders.", "Keep the loop going past a
failure.", "Return the descriptor on class access."). Name the function
of the step, not its content: "Append to the list." is content and is
wrong; "Collect the responders." is function and is right. Labels follow
listing order, three to six per solution; split a paragraph that covers
two groups, merge two short paragraphs that cover one. The explanation
after the label is full sentences, as R5 requires. This is an additive
rule: it adds a label where the paragraph had none. A literature report
on exercise and solution design (`reports/Exercise and solution design
for learning.md`) found subgoal labels on worked examples carry a medium
learning effect (Morrison, Margulieux, and Decker: d = .59 on far
transfer, half the withdrawals).

**Keep when.** A paragraph that is not about a group of lines gets no
label: a closing comparison of two versions, a remark on running the
demo, a paragraph about a test file that explains no step, the "If you
..." contrast paragraph that opens a solution, and the `Hint:`
paragraph. A one-paragraph discussion of a short listing may carry one
label or none.

**Sightings.** 3
- `Solutions/28_Patterns--Data_Transfer_Objects` 2026-10-02, the three
  labeled paragraphs "**The configuration bag is a `SimpleNamespace`.**",
  "**The grid coordinate is a `NamedTuple`.**", and "**The JSON record
  is a `@dataclass`.**" These name a thing rather than a step, so they
  are the form's precedent rather than a full match.
- `Solutions/30_Patterns--Observer` 2026-10-03 (`93ad36e0`), was
  Claude-written at Bruce's request, 33 labels over 11 solutions:
  - "Like `broadcaster.py`, this solution has no separate `Observer`
    class ..." -> "**Collect the responders.** Like `broadcaster.py`,
    this solution has no separate `Observer` class ..."
  - "`ExceptionGroup` is the right container because more than one
    responder ..." -> "**Report every failure together.**
    `ExceptionGroup` is the right container because more than one
    responder ..."
  - "The results come back in argument order, so the list is a record
    of ..." -> "**Pick out the failures.** The results come back in
    argument order, so the list is a record of ..."
- `Solutions/` sweep 2026-10-03 (`85f6ce4d`): 523 labels across the
  other 44 Solutions files, three to six per solution where the
  discussion walks the listing, none on closing comparisons, test-file
  remarks, or prediction exercises. One pair from Solutions 31:
  - "Each state decides its own successor. `Happy.next()` answers
    `Annoy` ..." -> "**Let each state pick its successor.** Each state
    decides its own successor. `Happy.next()` answers `Annoy` ..."

**Home.** this file only. Promoted at Bruce's call (2026-10-03) on one
file's evidence, as R2-R9 were; the 2026-10-03 sweep over the other 44
Solutions files (the third sighting) confirmed it.

### R23. Open a solution with the wrong approach the reader likely took

**Test.** A solution in `Solutions/*/README.md` whose exercise has a
specific wrong approach that the chapter demonstrates failing, that the
exercise or hint rules out by name, or that is the direct simplification
of the solution dropping one part (one keyword, one `list(...)` copy,
one `return fn`). Open the "Solution" step, before the listing, with one
paragraph beginning "If you ..." that names the approach, states its
observable consequence, and says why the solution takes the other path.
Two to four sentences. Every stated consequence is reproduced by running
the wrong variant before it is written. This is additive: the paragraph
contrasts the reader's likely attempt with the canonical solution, the
device Loibl and Rummel (2014) tested, from the same report as R22.

**Keep when.** No qualifying wrong approach exists; do not invent one.
In Solutions 30, four of eleven solutions (1, 5, 7, 8) have none.

**Sightings.** 2
- `Solutions/30_Patterns--Observer` 2026-10-03 (`93ad36e0`), was
  Claude-written at Bruce's request: seven paragraphs.
  - Exercise 3, inserted before the listing: "If you catch each exception
    and move on without keeping it, every responder runs, but `announce()`
    returns normally. The demo's `except*` block does not run, so the
    script prints nothing, and the test's `pytest.raises(ExceptionGroup)`
    fails with "DID NOT RAISE". The solution keeps each exception in a
    list and raises the list as one `ExceptionGroup` once the loop ends."
- `Solutions/` sweep 2026-10-03 (`85f6ce4d`), was Claude-written at
  Bruce's request: 128 "If you ..." paragraphs across 40 of the other 44
  Solutions files, each consequence reproduced by running the wrong
  variant. One, from Solutions 23 exercise 3:
  - "If you slice the generator the way you would a list,
    `fibonacci(1_000_000)[:10]` raises a `TypeError`, because a generator
    defines no `__getitem__()`. The type checker rejects the slice before
    the program runs, and `ty` reports it as `not-subscriptable`.
    `islice()` slices an iterator by pulling from it, as [Reusable
    Algorithms](../../Chapters/22_Patterns--Iterators.md#reusable-algorithms)
    notes."

**Home.** this file only. Promoted 2026-10-03 on the second sighting, per
the preamble's rule.

---

### R24. `only`: keep it, delete it, or fix the words around it

**Test.** Three outcomes, in order. *Keep* when the restriction is the
claim and the sentence reads cleanly; six whole shapes were ruled fine
as a class (sentence-initial "Only", "the only X", "only when/if", "only
the/a X", "only in/for/at", clause-final "only"). *Delete* when the
sentence already bounds: a count or "once" followed by a bounding clause,
a following "not" clause, or a next sentence that carries the exclusion.
*Rewrite* when the words around `only` are the problem: R25-R28, C28,
C29 name the shapes. A rewrite that names the excluded item states
its fate positively where a positive exists ("inherits `input()`",
"leaves `Need[Clock]` open"), since a "not Y" is a negative too
(Bruce, 2026-10-04). Bruce's ruling (2026-10-04): "In many cases, 'only'
is fine. In some 'only' can be removed. In other cases, it's not
necessarily the 'only' but the wording around it that makes it awkward
and confusing."

**Keep when.** The restriction is the claim. A compound (`read-only`,
`keyword-only`), a quotation, a diagnostic, a heading echoed in link
text.

**Sightings.** 154 sites in 60 files, 2026-10-04 (`c06fecc2`), the `only` sweep applying Bruce's rulings on the Only Shapes page:
37 deletions, 117 rewrites. Deletions:
- `Solutions/18_Techniques--Performance`: "The `"computing noisy(3)"`
  message prints only once, on the first call." -> "prints once, on the
  first call."
- `Solutions/38_Patterns--Simulation`: "`Robot.__init__()` needs only one
  new line, `self.coins = 0`" -> "needs one new line, `self.coins = 0`"
- `06_Foundations--Modules_and_Packages`: "so the set tracks only names
  still waiting, not names your program ever deferred" -> "tracks names
  still waiting, not names your program ever deferred"
- `17_Techniques--Metaprogramming`: "At runtime the decorator only marks
  the class, setting `__final__ = True`" -> "the decorator marks the
  class, setting `__final__ = True`"
- `46_Effects--Stateless`: "Failures never vanish. They only relocate."
  -> "They relocate."
- `30_Patterns--Observer` 2026-10-11, was Bruce-written (4841947b,
  2026-10-05): "`announce()` runs only once, for the original
  assignment." -> "runs once, for the original assignment." Raised as
  a conflict at the pass's capture, since the `only` had read as
  marking the contrast with the re-entrant run; Bruce's ruling: "'on
  the first call' is enough to imply 'only' in this case," so the
  delete shape stands and the sentence followed it.

**Home.** CLAUDE.md watch list (global, Writing Style), a dedicated
bullet beside the "nothing else" family, written 2026-10-04. The
baseline `tools/data/watch_words_baseline.txt` holds the 688 keeps.

### R25. Put `only` beside the phrase it restricts

**Test.** `only` sits before the verb while a later "when"/"if" clause or
the verb's object carries the restriction. Move it in front of that
phrase.

**Keep when.** The verb is the restricted element; there the choice is
between keeping and deleting (R24), not moving.

**Sightings.** 5, 3 files, 2026-10-04 (`c06fecc2`), the `only` sweep applying Bruce's rulings on the Only Shapes page:
- `18_Techniques--Performance`: "The comparison only holds when the input
  order gives neither side an advantage." -> "The comparison holds only
  when ..."
- `19_Techniques--Concurrency`: "**More cores only speed up the parallel
  fraction of the work.**" -> "**More cores speed up only the parallel
  fraction of the work.**"; "**A shared lock only prevents deadlock if
  every user agrees on the order.**" -> "prevents deadlock only if ...";
  "it has only touched the surface" -> "it has touched only the surface"
- `Solutions/34_Patterns--Composite_and_Interpreter`: "A child only gets
  parentheses when its own operator binds more loosely" -> "A child gets
  parentheses only when ..."

**Home.** CLAUDE.md watch list, inside the `only` bullet (R24).

### R26. "X is the one Y that ..." for an exclusive member

**Test.** `only` before a code span, where the point is that one member
of a known set has the property ("only `depth` appears", "calls only
`f()`", "adds only `accept()`"). Make the member the subject: "X is the
one Y that ...", "whose one Y is X", "leave X as the one open Y".

**Keep when.** The set is open, so "one" would overclaim.

**Sightings.** 6, 5 files (additive), 2026-10-04 (`c06fecc2`), the `only` sweep applying Bruce's rulings on the Only Shapes page:
- `12_Techniques--Data_Classes_as_Types`: "of the three fields only
  `depth` appears as an attribute, because it has an initialization
  value." -> "`depth` is the one field of the three that appears as an
  attribute, because it has an initialization value; `name` and `number`
  have none."
- `29_Patterns--Changing_the_Interface`: "Because at runtime
  `WhatIUse.op()` calls only `f()`," -> "Because `f()` is the one method
  `WhatIUse.op()` calls at runtime,"; "an object that has only
  `next_chunk()`" -> "an object whose one method is `next_chunk()`"
- `33_Patterns--Visitor`: "so it adds only `accept()` to the primary
  hierarchy" -> "so `accept()` is the one method it adds to the primary
  hierarchy"
- `Solutions/12_Techniques--Data_Classes_as_Types`: "`dataclasses.fields()`
  reports only `number`, and the generated signature takes only `number`."
  -> "`number` is the one field that `dataclasses.fields()` reports and
  the one parameter that the generated signature takes."
- `Solutions/24_Patterns--Template_Method`: "and leave only `process()`
  open" -> "and leave `process()` as the one open step"

**Home.** CLAUDE.md watch list, inside the `only` bullet (R24).

### R27. "X alone" where `only` restricts a verb's object

**Test.** `only` after the verb and before its object or a possessive
("concepts only `Maze` uses", "the type of only one of them", "with only
`Need[Butter]`"). Write "X alone".

**Keep when.** An "alone" already sits nearby, or the object is a count
(R24 decides). "Alone" also means "unaided", and that sense wins when
the sentence has a helper in it: "`AsyncIterator` supplies an
`__aiter__()` that returns `self`, so `Countdown` defines `__anext__()`
alone" (Bruce, 2026-11-13, chapter 45: "not sure what 'alone' means
here") reads as `Countdown` working without help, in a sentence about
the help it gets. There, name the excluded item's fate (R9): "`Countdown`
inherits that method and defines `__anext__()`." The test: put "by
itself" after the subject; if the sentence still parses and means
something else, "alone" has two readings.

**Sightings.** 5, 5 files, 2026-10-04 (`c06fecc2`), the `only` sweep applying Bruce's rulings on the Only Shapes page:
- `38_Patterns--Simulation`: "it names concepts only `Maze` uses" -> "it
  names concepts that `Maze` alone uses"
- `32_Patterns--Multiple_Dispatching`: "a method call resolves the type of
  only one of them, its receiver" -> "a method call resolves its
  receiver's type alone"
- `45_Effects--Generators`: "generators that only yield" -> "generators
  that use the yield channel alone"
- `47_Effects--Stateless_in_Practice`: "with only `Need[Butter]` first" ->
  "with `Need[Butter]` alone first"
- `Solutions/04_Foundations--Control_Flow`: "and only `from` fills that one
  in" -> "and `from` alone fills that one in"

**Home.** CLAUDE.md watch list, inside the `only` bullet (R24); the
"nothing but" bullet already recommends "alone".

### R28. "can only X" states the obligation or names the missing ability

**Test.** "can only", "may only", "can only ever" before a verb. Where X
is required, write "must X"; where the sentence is about a ceiling, name
what lies past it ("X, and cannot Y").

**Keep when.** The ceiling is the claim and no alternative is nameable.
A quoted diagnostic ("can only be used with @runtime_checkable
protocols") stays.

**Sightings.** 6, 6 files (additive), 2026-10-04 (`c06fecc2`), the `only` sweep applying Bruce's rulings on the Only Shapes page:
- `05_Foundations--Functions`: "`a` can only arrive positionally, `c` can
  only arrive by name," -> "`a` must arrive positionally, `c` must arrive
  by name,"
- `14_Techniques--Decorators`: "You may only use them together, as the
  `*args` and `**kwargs`" -> "They must appear together, as the `*args`
  and `**kwargs`"
- `47_Effects--Stateless_in_Practice`: "A library can only check the ones
  you wrote down." -> "A library checks the Effects you wrote down and
  cannot see any others."
- `Solutions/12_Techniques--Data_Classes_as_Types`: "The chapter's factory
  function can only advise against that call." -> "The chapter's factory
  function cannot stop that call, since a caller can construct `Stars`
  directly."
- `Solutions/17_Techniques--Metaprogramming`: "`__init__()` can only modify
  the completed class object" -> "`__init__()` receives the completed
  class object and can change it in place"
- `Solutions/19_Techniques--Concurrency`: "A task can only wait on a lock
  that comes later in the order than every lock it holds" -> "Every lock
  a task waits for comes later in the order than every lock it holds"

**Home.** CLAUDE.md watch list, inside the `only` bullet (R24).

### R29. One primary concept to a paragraph; split at the seam

**Test.** Say in one sentence what the paragraph explains. If that
sentence needs "and" to join two explanations, the paragraph holds two
primary concepts: put a paragraph break at the seam between them. The
subjects can stay on one noun the whole way (the cohesion pass's
topic-string test passes such a paragraph), so read for what is being
explained, not for who the subject is. Usual seams: a design reason
beside a mechanism, a construct's explanation beside a walkthrough of
the listing's run, what the code does beside when to use it, one
listing's discussion beside the next listing's, one run of a listing
beside its next run (a second object, a second driver sequence, the
success case after the failure case). A second seam test needs no
summary: find the paragraph's concluding sentence, the one that says
what the walk showed ("The nesting of the `try` blocks is the undo
stack."). A sentence after it belongs to the next paragraph, since
the reader takes the conclusion as the end and reads what follows as
more of the same walk. A pronoun or "This"
that opens the new paragraph gets its noun. The break is often not
the whole fix (Bruce, 2026-10-30: "sometimes this requires rewriting
both paragraphs"): a half that leaned on the other, through an
opening "though", "also", or "the same way", a pointer, or a last
sentence that was a lead-in to the other half, is reworded so that
each paragraph opens on its own claim with its noun written out and
closes on its own point. A tangled sentence at the seam, one that
joins the two concepts with "so ... where ...", is split with the
paragraph. Run the test on every paragraph you touch in any pass,
not only in a paragraph sweep.

**Keep when.** The halves need each other: a claim and its reason, the
two halves of a contrast, the steps of one walkthrough, a rule and the
one-sentence exception that qualifies it. A paragraph of three sentences
or fewer rarely splits. Neither keep covers a sentence that follows
the paragraph's conclusion or walks another run: it gets its own
paragraph even when it is one sentence long. Never split inside a
list item, a block quote, a footnote, or an exercise statement.

**Sightings.** 1 chapter (additive: adds a break, cuts nothing).
Promoted by Bruce on that evidence, 2026-10-05: "a paragraph will hold
multiple primary concepts, and this makes it confusing."
- `30_Patterns--Observer` 2026-10-05, was Claude-written: the paragraph
  after `weak_responder.py` ran "Because a `Broadcaster` holds a strong
  reference ... `WeakMethod` stores the instance and the function
  separately ... While `plot` is alive, `weak` forwards the reading to
  it ..." as one block. It became three paragraphs, opening "A
  `Broadcaster` holds a strong reference to whatever you `connect()`,"
  (where the weak reference goes), "An ordinary
  `weakref.ref(plot.redraw)` is dead the moment it is created." (why
  `WeakMethod`), and "The first `announce()` runs while `plot` is
  alive:" (the listing's run). Claude made the second break during a
  rewrite; Bruce made the first by hand and named the rule.
- Book sweep 2026-10-05, 48 files (every chapter and appendix but 30,
  left for its open editing pass): 265 breaks, one Opus agent per
  chapter, each told to add blank lines and change no wording. Most
  chapters took 3 to 8; chapters 17, 18, and 19 took 10 to 13, and 39
  and appendix A took one each. Three samples:
  `03_Foundations--Containers` broke "A `set` computes one hash and
  looks in one place." from "`timeit()` runs a callable `number`
  times" (why the lookup is fast, then how the listing times it);
  `20_Patterns--Rethinking_Objects` broke the Liskov definition from
  "A statically typed compiler can check that an override's signature
  stays compatible."; `44_Effects--Effect_Management` broke the
  propagation problem from "No PEP proposes Effect tracking today."
  Nine new paragraphs opened on a pointer and got the noun ("That
  backstop" -> "The diagnostic backstop", "Both exist on `Ok` alone"
  -> "`unwrap()` and the `answer` field exist on `Ok` alone", "has a
  real one" -> "has a real adapter"). One break was undone in review:
  chapter 23's "The two wrappers' inputs differ, though." leans on the
  sentence before it.

- Solutions sweep 2026-10-05, 44 files (all but Solutions 30): 63
  breaks in 38 files, six files unchanged, most files one or two. The
  solutions split far less than the chapters because R22 had already
  given each step its own labeled paragraph. A split of a labeled
  paragraph gave the second half its own label when it covers another
  group of lines (7 new labels, such as "**Look up handlers
  read-only.**" in Solutions 28) and no label when it is a remark, a
  comparison, or what the type checker reports. Six pointer repairs
  ("Length is not what separates them." -> "... separates the two
  versions."). Two samples: Solutions 19 exercise 2 broke "This version
  takes their sum ... because the waits run one after another." from
  "The list comprehension is not the problem."; Solutions 41 exercise 5
  broke the tuple-as-cache-key explanation from "Purity is a second,
  separate requirement."

- `45_Effects--Generators` 2026-10-30, Claude-written, during the
  structural pass: "Chapter 31's `Enum` makes the states a closed set.
  Here the set is open: any function that returns a `Machine` is a
  state, so a test reaches a state by driving the machine to it, where
  `test_trap_states.py` iterates over `TrapState` and checks every
  state against every move. A machine designed as a diagram still
  belongs in chapter 31's table." One paragraph held the open set, the
  two test designs, and a verdict, with the middle two tangled in one
  sentence. The rewrite: "Here the set is open: any function that
  returns a `Machine` is a state. `test_trap_states.py` iterates over
  `TrapState` and checks every state against every move; a test of the
  generator design reaches a state by driving the machine to it. A
  machine whose states a test must enumerate belongs in chapter 31's
  table." followed by a new paragraph for the copying limit ("The
  generator design has a second limit. `copy.deepcopy()` and `pickle`
  both refuse a suspended generator, ..."). A blank line alone would
  have left the tangled sentence and the unexplained verdict. Bruce,
  the same day: "I have regularly noticed paragraphs in the book that
  confusingly combine more than one topic and should be split
  (sometimes this requires rewriting both paragraphs)."
- Book sweep 2026-10-30, every chapter, appendix, and Solutions file:
  one Opus agent per chapter with its Solutions file, reading every
  paragraph with the rewrite clause in force (see the sweep log in
  project memory `paragraph-sweep-2026-10-30`).
- `45_Effects--Generators` 2026-11-12, Claude-written, Bruce added the
  break by hand: under `saga.py` the walkthrough of the failed booking
  ended "Each `except` prints its compensation and raises `Failed`
  again, hotel before flight. The nesting of the `try` blocks is the
  undo stack." and ran on with "The second booking receives no
  `throw()`, so `list()` runs it to its end and no `except` clause
  runs." The last sentence was written when `print(list(book()))`
  joined the listing, and it was appended to the paragraph that was
  there. It walks another generator, and it sat after the paragraph's
  conclusion. The keeps had argued for leaving it: a one-sentence
  half, "the steps of one walkthrough". Both were narrowed that day.
  When a listing gains a statement, the sentence about it is placed by
  this rule, not by where the old paragraph happens to end.
- `45_Effects--Generators` 2026-11-15, two breaks in the history
  subsections. Bruce's hand (`8c183f7f`): the paragraph that opens
  "Many languages now have generators." ran from which languages have
  them into where each one keeps the suspended frame, and his break
  went before "The languages differ in where the suspended frame
  lives." Claude (`944eb10a`): the second restriction and PEP 380's
  description of its consequence ran on into "The PEP's answer is
  `yield from`", and the answer got a paragraph. Each new paragraph
  then opened on a definite noun phrase whose referent sat across the
  break. "The languages" pointed at JavaScript, TypeScript, PHP, and
  Dart, and the paragraph it opens describes Python, C#, Kotlin, Ruby,
  Go, and CLU, so it became "Languages differ" (R44). "The PEP's
  answer" became "PEP 380's answer" (R12). The test's "a pronoun or
  'This' that opens the new paragraph gets its noun" covers an article
  too: after a break, read the new paragraph's first noun phrase for a
  "the" that points back across it.
- `47_Effects--Stateless_in_Practice` 2026-12-12, was Claude-written
  (Opus 5.5, `84ccf19f`), found by the super-prose pass Bruce asked
  for over "What Retry Cannot Judge". The commit added
  `retry_screened.py` and wrote its lead-in onto the end of the
  paragraph above: "Retry what can change between attempts. To keep a
  deterministic failure away from `retry()`, `catch()` it inside a
  function of your own and return an ordinary value in its place:".
  "Retry what can change between attempts." is that paragraph's
  concluding sentence, the moral of the `WEATHER` example. The
  lead-in opens the remedy, so it got a paragraph. A lead-in written
  for a listing the section gained is placed by this test like any
  other sentence.

**Sweep notes.** A seam whose next sentence carries "though", "also",
"the same way", or a mid-sentence "it"/"one" still leans on the
paragraph before; the agents' rule covered the opening word alone, so
read the whole first sentence of each new paragraph. The agents' "close
calls left whole" lists (about 300 across the book) are the cases this
rule keeps: a claim with its reason, a contrast, a one-sentence half.

**Home.** CLAUDE.md (global, "One primary concept per paragraph"),
cohesion (Accrued patterns), deep-review (prose pass, "Overloaded").

### R30. "Iterate" takes "over"

**Test.** A form of "iterate" ("iterates", "iterating", "iterated")
with no "over" (or "through") after it. Where the sentence names what
the iteration covers, write "iterates over X". Where the object is left
out ("until you iterate", "while iterating"), supply it ("until you
iterate over it", "while iterating over `items`"). Listing comments
count as prose.

**Keep when.** "over" would end the clause on a stranded preposition
("a generator that nothing iterates over"): restructure instead ("a
generator, and nothing iterates over it"). A subject that does not
perform the iteration gets its real verb: a `dict` view "yields" its
values. A string a program prints stays as written when its `#:` marker
and the 60-column limit hold it (Solutions 18's "array is slower to
iterate").

**Sightings.** Rule stated by Bruce 2026-10-05 ("don't say something
'iterates' by itself as in 'it iterates'; instead it should be 'it
iterates over'"), after he changed chapter 30's "The copy that
`announce()` iterates" to "iterates over". Swept the same day: 36 sites
in 17 files (additive).
- `03_Foundations--Containers`: "Iterating the `dict` iterates
  `keys()`" -> "Iterating over the `dict` iterates over `keys()`"; "A
  `dict` iterates in insertion order" -> "Iterating over a `dict`
  follows insertion order"
- `22_Patterns--Iterators`: "computes nothing until you iterate," ->
  "computes nothing until you iterate over it,"; "When a function
  iterates more than once" -> "When a function iterates over its
  argument more than once"
- `Solutions/26_Patterns--Factory`: "builds a generator that nothing
  iterates." -> "builds a generator and nothing iterates over it."
- `Solutions/44_Effects--Effect_Management`: "which `sum()` cannot
  iterate." -> "and `sum()` cannot iterate over it."

**Home.** this file only.

### R31. Point at the adjacent listing with a leading "Here,"

**Test.** A sentence that introduces the listing directly below it and
points at that listing with "X below" ("`Repeat` below is ..."), with a
demonstrative subject ("This thermometer announces ..."), or with a
purpose clause ("To break the cycle, the setter returns early"), or
names the listing by its filename ("In `x.py`, ...", "`x.py` gathers
..."), which reads as a reference to some other listing (Bruce,
chapter 45, 2026-11-09). Write "Here, X ...", or name the thing ("One
module", "this solution", "the view"); the filename is on the
listing's first line. `tip positional ARGS=--survey` lists the
filename form as `survey self-name`.

**Keep when.** The sentence states a general property rather than one
of the adjacent listing (C16); "Here," belongs on a claim about that
listing only. A filename the reader already has stays: a module a
test needs before it is supplied (chapter 11's `palindrome.py`), a
chapter file a solution revises (Solutions 26's `registry_demo.py`),
a `(continued)` part ("complete `items.py`:"), and a generic name
(`__init__.py`, `conftest.py`).

**Sightings.** 10 (additive), 6 chapters
- `45_Effects--Generators`, `32_Patterns--Multiple_Dispatching`,
  `42_Functional--Error_Handling`, `38_Patterns--Simulation`,
  `Solutions/35_Patterns--Flyweight` 2026-11-09 (`7177b735`), Bruce's
  reading of chapter 45, six: "In `yield_from_nested.py`, a `yield
  from` in `survey()` receives that `Result`:" -> "Here, a `yield
  from` in `survey()` receives that `Result`:"; "`squasher_switch.py`
  is that subroutine as an iterator class," -> "Here is that
  subroutine as an iterator class,"; "In `radd_dispatch.py`, a
  `Meters` record implements `__add__()` and `__radd__()`." -> "Here,
  a `Meters` record implements `__add__()` and `__radd__()`.";
  "`steps.py` gathers the three steps the rest of the chapter chains,
  so a listing imports all three from one module." -> "One module
  gathers the three steps the rest of the chapter chains, so a listing
  imports all three from one place."; "The imports point one way, from
  `maze_view.py` into the model's modules." -> "The imports point one
  way, from the view into the model's modules."; "so `exercise_3.py`
  defines `MutableTile`," -> "so this solution defines
  `MutableTile`,". The book-wide scan kept eight, listed under Keep
  when.
- `27_Patterns--Function_Objects` 2026-09-16, was Claude-written:
  "`Repeat` below is a frozen data class" -> "Here, `Repeat` is a
  frozen data class"; "`Handler` below names their signature, not an
  interface:" -> "Here, `Handler` names their signature, not an
  interface:"
- `30_Patterns--Observer` 2026-10-11, Bruce's hand: "This thermometer
  announces a reading only when it differs from the reading before it
  by at least `_delta`:" -> "Here, the thermometer announces a reading
  only when it differs from the reading before it by at least
  `_delta`:"; "To break the cycle, the setter returns early" -> "Here,
  the setter returns early"
- `44_Effects--Effect_Management` 2026-11-19 (`272fc9e5`), Bruce's
  hand, the filename as the subject of a walkthrough sentence, below
  its listing: "`slope_catch.py` puts `validate()` directly above
  `slope()`, so the uncaught `ValueError` is easy to spot." ->
  "Because `validate()` appears directly above `slope()`, the
  uncaught `ValueError` is easy to spot." The file "puts" nothing:
  the function is where it is. The thing became the subject, with
  the cause in front. `survey self-name` reads lead-ins, and this
  sentence follows its listing, so no tool listed it.
- `44_Effects--Effect_Management` 2026-11-19, Bruce's hand, typed
  while a session commit was being made and committed inside it
  (`c01e0ce9`): "Koka's `main()` reads a line with `readline()`. The
  `ConsoleAsk` layer must open Node's `readline` interface" ->
  "... Here, the `ConsoleAsk` layer must open ...". The sentence
  before is about the Koka listing, sixty lines up, and "Here,"
  says the next one is back on the listing above it. After a
  sentence about another listing, the sentence that returns to the
  listing on the page opens with "Here,".

**Home.** this file only. Promoted 2026-10-11 on the second chapter's
sighting (C22 -> R31), widened from the trailing "below" to the
demonstrative subject and the purpose clause; approved on the
fault-review page.

### Rulings of 2026-10-04 (Sweep Decisions page)

Bruce decided the book-wide apply report's open questions on https://claude.ai/artifact/HjHyafWs5EDXQkoPmhV9g9:
R4 narrowed, R3 content words only, R16 widened, R9's "directly"
ruling (all recorded on their entries), R14 retired (X2), and R1, R6,
R20, R28 kept as guards although no site remained for them. Scope:
the Solutions files get their own report-and-apply round after the
chapters. Cadence: chapters 31 to 33 one at a time with his diff
between, then one commit per Part. Of the 26 conflicts between a
rule and a standing record, he applied the rule at 14 sites (chapters
08, 11, 18, 20 x2, 22 x2, 27 x2, 28, 35, 42, 46, 47) and kept 12; the
retired keeps are noted in `readability_db.md` and `deep_review_db.md`
beside the records they override.

### R32. Give a trailing participle tag its own clause

**Test.** A sentence ends with a comma and a past participle plus a
measure or a place ("belongs in that state's row, written once";
"contain the loop that iterates over the data, written once"). The tag
is a second claim (how many times, where), and the reader cannot tell
which noun it modifies: the action, the row, or the loop. Give the
claim a subject and a verb ("so the action appears once"), or fold it
into the main verb ("`bind()` is one copy of the sequence that
`composing.py` repeats").

**Keep when.** The participle describes the noun it follows ("a
parameter typed `TrapState`"), or two parallel tags set up a contrast
("one state's transitions, gathered in that state's function, or the
whole machine's, gathered in one table").

**Sightings.** 3 (3 chapters). Promoted by Bruce on the first,
2026-10-18 ("capture grammatical descriptions of the problems ...
and apply those descriptions to a sweep of the book").
- `31_Patterns--State_Machines` 2026-10-18, Bruce's note "awkward,
  unclear": "An action that must run on every entry into a state
  belongs in that state's row, written once." -> "A state's row holds
  its action, so an action that must run on every entry into that
  state appears once."
- `40_Functional--Foundations` 2026-10-18, the sweep: "`map()`,
  `filter()`, and `sorted()` each contain the loop that iterates over
  the data, written once." -> "... each contain the loop that iterates
  over the data, so that loop is written once, inside the function."
- `42_Functional--Error_Handling` 2026-10-18, the sweep: "`bind()` is
  the sequence `composing.py` repeats at every step, written once." ->
  "`bind()` is one copy of the sequence that `composing.py` repeats at
  every step."
- `44_Effects--Effect_Management` 2026-11-28 (the reading-level
  pass, approved on the Reading-Level Rewrites page): "A native
  system's standard library declares its Effects in its own
  signatures, written once, so no second copy exists." -> "...
  declares its Effects once, in its own signatures, so no second copy
  exists." The fourth "written once", and the lightest repair: the
  measure moves beside its verb.

**Home.** straighten (Accrued patterns).

### R33. In a contrast, the reason states a difference

**Test.** A passage compares two designs, tools, or forms, and a
sentence in it reads "X is P, so Y" where P holds of the other side as
well. The consequence then follows from nothing the reader can see,
and Bruce's note was "states are Enums in the other design too". State
the property the other side lacks: not "a state is an `Enum` member, a
label, so the action must go in the table" but "a member is a bare
name with no fields, so every action sits on a rule", set against "a
member is also a `State` record with an `action` field".
The sentence that says what the chosen design does, after a list of
the alternatives, is the same contrast with each item of the list
(widened 2026-11-14). Read each alternative on the page for the
property the sentence claims. If one has it, the sentence does not say
what the chosen design adds, so write what is false of every
alternative: what the construct does that none of them does.

**Keep when.** The sentence is not drawing the contrast: a shared
property stated for its own sake, in a paragraph about one side alone.

**Sightings.** 2 chapters. Promoted by Bruce on the first,
2026-10-18.
- `45_Effects--Generators` 2026-11-14, in the chapter since 2026-10-26
  (1065b886), Bruce on the
  lead-in to `fibonacci_generator.py`: "I don't find this particularly
  illuminating". "With a generator, the producer and the consumer each
  keep their own loop:" stood four lines below the bullet "The list
  keeps both loops but runs the producer's loop to completion before
  the consumer's loop starts", so the property it claimed for the
  generator was one the list has. -> "A generator has that ability. The
  producer's loop pauses at each `yield` while the consumer's loop uses
  the value:", which is false of the callback (the consumer has no
  loop), the list (the producer's loop runs to completion), and the
  iterator class (the producer has no loop). Bruce then joined the
  two sentences: "But with a generator, the producer's loop pauses at
  each `yield` while the consumer's loop uses the value:".
- Why the passes missed it: the super-prose pass over that section the
  same day kept the phrase, since the section's opening defines "keeps
  its loop". A defined phrase still fails here: no pass compared the
  sentence with the bullets above it.
- `31_Patterns--State_Machines` 2026-10-18: "In the table-driven design
  a state is an `Enum` member, a label, so an action that runs on every
  entry into one state must go in the table." -> "In the first design a
  member is also a `State` record with an `action` field. In the
  table-driven design a member is a bare name with no fields, so every
  action sits on a rule, and an action that must run on every entry
  into a state sits on every rule that leads there."

**Home.** deep-review (editing pass), super-prose (pass 8), this file.

### R34. Cut an "or" alternative that restates the first option

**Test.** "X, or Y" offers two ways to do one thing, and Y is X by
another name: "repeat the action on every rule that leads to that
state, or write a helper that those rules call", where a rule's action
is the helper. The reader hunts for the difference between the options
and finds none. Keep the one option and give it the chapter's concrete
instance ("`refund()` runs on every transition into `QUIESCENT`, so
each of the four `Quit` rules carries it").

**Keep when.** The options differ in what the reader would observe or
write: two mechanisms, two syntaxes, two places in the file.

**Sightings.** 1 chapter. Promoted by Bruce on that evidence,
2026-10-18 (his note: "garbled").
- `31_Patterns--State_Machines` 2026-10-18: "You repeat the action on
  every rule that leads to that state, or write a helper that those
  rules call." -> "`refund()` runs on every transition into
  `QUIESCENT`, so each of the four `Quit` rules carries it, from one
  comprehension."

**Home.** this file.

### R35. Replace a transactional connective with the contrast it stands for

**Test.** "In return", "in exchange", "as a trade", "the trade-off
is", "what you get back", or "on the plus side" opens a sentence that
sets an advantage against a drawback just stated. The connective
treats the two as an exchange and says nothing about either; next to
code, "In return" also reads as the `return` statement, which is what
Bruce asked ("in the return value?"). Write the advantage as a clause
with its mechanism, and name what the other side does instead: "A
rule's action reads the input that caused the transition, where a
state's `action` takes no arguments." R2 covers the commerce nouns
(cost, price, pay); this rule covers the connective.

**Keep when.** The sentence names a real exchange or a named
trade-off that is the subject (the expression problem in chapters 13
and 20).

**Sightings.** 1 chapter. Promoted by Bruce on that evidence,
2026-10-18. The 2026-10-18 grep found no second "in return" in the
book; the three "trade-off" hits all name the expression problem.
- `31_Patterns--State_Machines` 2026-10-18: "In return, the action can
  read the input that caused the transition." -> "A rule's action reads
  the input that caused the transition, where a state's `action` takes
  no arguments: `add_money()` reads the coin's `value`."

**Home.** CLAUDE.md watch list (with the commerce family), this file.

### R36. A capability describes its use

**Test.** A sentence states what a construct permits ("`list(TrapState)`
enumerates every state", "a parameter typed `TrapState` accepts a
member and rejects anything else") and neither it nor its neighbors say
what the chapter does with that. The reader asks "and?" (Bruce: "why is
this important?", "is that an essential here?"). Name the use in the
chapter's own listings (the test that iterates over the enum, the
comprehension that builds rules from it), or cut the capability.

**Keep when.** The capability is the claim, in a section that teaches
the construct, and the use is in the listing under discussion.

**Sightings.** 1 chapter. Promoted by Bruce on that evidence,
2026-10-18.
- `31_Patterns--State_Machines` 2026-10-18: "`list(TrapState)`
  enumerates every state, and a parameter typed `TrapState` accepts a
  member and rejects anything else." -> "Iterating over the enum
  reaches every member of that set: `test_trap_states.py` checks each
  state against each move, and `VendingMachine` builds its `Quit` and
  `Row` rules from a comprehension over `State`."

**Home.** deep-review (teaching pass), this file.

### R37. Cut a sentence whose antecedent the chapter no longer sets up

**Test.** "Such a X", "those two methods", "that class", or a claim
about the chapter's own code names a construct that no listing in the
chapter holds, because a listing rewrite moved on and the sentence
stayed: "Such a state is a class with a `run()` and a `next()` of its
own. To drive both a class and a record, an engine annotates its
parameter with a Protocol naming those two methods", in a chapter
whose states are enum rows and whose engine takes `State[I]`. Cut it,
or re-anchor it to the current listing. Check: the construct named
appears in a fenced block of the chapter.

**Keep when.** The antecedent is in the paragraph, or the construct is
in a listing the sentence names. R12 covers a pointer with two live
candidates; this rule covers a pointer with none.

**Sightings.** 1 chapter. Promoted by Bruce on that evidence,
2026-10-18 (his notes: "no idea what this is supposed to be saying",
"what?").
- `31_Patterns--State_Machines` 2026-10-18: the two sentences above
  were cut; the per-machine data point they trailed became "Data that
  belongs to one machine lives on the machine, as `VendingMachine`'s
  `amount` and `row` do."

**Home.** deep-review (editing pass), the claims sweeps.

### R38. Open an example given in words with "Consider"

**Test.** A sentence introduces an example or scenario whose material is
the sentence (no listing follows yet, or the listing follows the
description) and opens with "Here's", "Here is", or "Here are". Write
"Consider a ...", drop a flourish adjective on the example ("a fancy
mousetrap"), and do not add an aside saying that the material is
described rather than listed.

**Keep when.** None seen yet.

**Sightings.** 2, 2 chapters. Promoted 2026-10-19 on the second
chapter's sighting (C25 -> R38).
- `29_Patterns--Changing_the_Interface` 2026-09-17, was Claude-written,
  Bruce's own edit: "Here are three wrappers: one logs each call ..." ->
  (Claude) "Consider three wrappers, described in words rather than
  code: one logs each call ..." -> (Bruce) "Consider three wrappers: one
  logs each call ..."
- `31_Patterns--State_Machines` 2026-10-19: "As an example, here's a
  fancy mousetrap that can move through several states while trapping a
  mouse." -> "As an example, consider a mousetrap that can move through
  several states while trapping a mouse."

**Home.** this file only.

### R39. Name a type by its members and a design by its section title, never by a coined phrase

**Test.** A hyphenated compound or a quoted paraphrase stands as the
name of a design, a choice, or a type's shape ("One-table",
"each-state-decides", "the construction-starts-the-engine choice", "a
name for 'callable, plus `undo()`'"), and the book has a section title
or a member list for it. Write the members the type has. Name a design
by its section title, linked, or by a clause that says what it does
("so constructing the machine starts the engine").

**Keep when.** A compound the book defines as a term ("table-driven",
"read-only").

**Sightings.** 5 (additive), 2 chapters. Widened from a type's shape
to a design's name and promoted 2026-10-19 on the second chapter's
sightings (C19 -> R39).
- `27_Patterns--Function_Objects` 2026-09-16, was Claude-written: "a
  list of commands that also undo needs a name for "callable, plus
  `undo()`". That name is a `Protocol` with both members." -> "an
  undoable list of commands needs a type with two members,
  `__call__()` and `undo()`, and that type is a `Protocol`."
- `27_Patterns--Function_Objects` Solutions, same day: "needs a name
  for "callable, plus `undo()`", and in Python that name is a `Protocol`
  declaring both members." -> "needs a type with two members,
  `__call__()` and `undo()`, and in Python that type is a `Protocol`."
- `31_Patterns--State_Machines` 2026-10-19: "One-table suits a machine
  you build from a diagram, whose inputs carry data, or whose
  transitions need conditions." -> "The second design, the
  [Table-Driven *State Machine*](#table-driven-state-machine), suits a
  machine you build from a diagram, whose inputs carry data, or whose
  transitions need conditions."
- `31_Patterns--State_Machines` 2026-10-19: "The each-state-decides
  design keeps each state's transitions with that state, in its
  `next()` or in its table." -> "The first design, [Each State
  Decides](#each-state-decides), keeps each state's transitions with
  that state, in its `next` function."
- `31_Patterns--State_Machines` 2026-10-19: "`StateMachine`'s
  constructor runs the initial state, the construction-starts-the-engine
  choice that [*Template Method* discourages](...)." ->
  "`StateMachine`'s constructor runs the initial state, so constructing
  the machine starts the engine."

**Home.** this file only.

### R40. "if" or "when" for a condition, "once" for a step in time

**Test.** "once X" where X is a standing property or a condition ("the
machine needs more than a page of code", "the hierarchy belongs to
someone else", "more than one thread is borrowing"), so the sentence
reads as a point in time when it states a condition. Write "if" for a
condition and "when" for a recurring circumstance; keep "once" for a
step that follows another in time.

**Keep when.** X is an event with a before and an after: "Once the code
works", "Once you discover a hot spot", "once you decide you want one"
(a decision is an event; Bruce restored that "once" where the proposal
said "after you have decided"). The adverb "once" meaning one time
("a pair used once, in one place") is a different word and stays.

**Sightings.** 23, 19 chapters. Promoted 2026-10-19 on the fix-triage
page's decisions (C37 -> R40).
- `45_Effects--Generators` 2026-11-13, Bruce: "would 'if' be better
  than 'when' here?", the rule's "when" side: "When a coroutine
  awaits a `Future` that has its result, ... When the `Future` is
  still waiting for its result, ..." -> "If ... If ...". Two
  alternative branches are conditions, and the paragraph's next
  sentence is a real time ("When the result arrives"). The test
  reads "once" only, so a pass applying R40 never looked at a
  "when": for a pair of sentences that give the two branches of one
  test, write "if" on both and keep "when" for an event later in the
  run. Claude wrote the pair an hour earlier.
- `31_Patterns--State_Machines` 2026-10-19, Bruce's hand: "Choose a
  library once the machine needs more than a page of code." -> "Choose
  a library if the machine needs more than a page of code."
- The 2026-10-19 page searched that pair over the book: of 24 hits
  Bruce applied 21, six of them ones the proposing agent had doubted as
  events, and kept three (the two events and the adverb above). Among
  the applied: `15_Techniques--Context_Managers` "Write a manager once
  you want the `with` syntax at the call site, or once several places
  need the same setup and teardown" -> "when ... or when";
  `36_Patterns--Memento` "Switch to *Command* once the `O(k^2)` pointer
  total ... grows too large to hold" -> "if"; `20_Patterns--
  Rethinking_Objects` "A subclass becomes instantiable once it defines
  `area()`" -> "when".

**Home.** the global `CLAUDE.md` watch list (consider rewriting, with
the test under the tiers), since 2026-10-19; this file.

### R41. "names" takes an identifier; "describes" takes a thing with parts

**Test.** "X names Y" where Y is something the sentence could not put
in a code span or write as a proper noun: a limitation, a problem, a
shape, a condition, a kind of work, a consequence, an axis, or a clause
("what the retry would have to know"). The subject lays Y out rather
than refers to Y by its name, so "names" understates what it does and
"describes" says it. The usual subjects are a chapter, a section link,
a sentence, a record, a protocol, or a diagnostic line that spells Y
out. Where a more specific verb fits, use it: a line that quotes Y
"states" it, a record "holds" its fields, a pair of tests
"distinguishes" three states.

**Keep when.** Y is a name: an identifier, a type, a parameter, a
member, a key, a file, an exception, an Ability ("a call that names
its arguments", "the message names `Tally`", "`Need` names what the
function requires"); where the subject selects or declares Y, an
`except` clause and its exceptions or an annotation and its type, R42
turns "names" into "specifies". Keep
it too when the subject gives Y its name (an alias "names the shape"
`dict[type[Trash], list[Trash]]`; "Responder" names the action) or
picks Y out by name from alternatives ("the type checker names each
place that needs changing"). "name" as the reader's act of identifying
("name what separates your attempt from this one", "name its
drawbacks") stays.

**Sightings.** 1 chapter, Bruce's hand. Promoted by Bruce on that
evidence, 2026-10-19 ("you often say 'names' rather than 'describes',
when the latter is clearer").
- `44_Effects--Effect_Management` 2026-10-19, was Claude-written:
  "[Error Handling](...#turning-exceptions-into-results) names the same
  limitation." -> "describes the same limitation."
- The sweep that day read 497 verb uses of "name" over `Chapters/` and
  `Solutions/` and changed 21, among them
  `20_Patterns--Rethinking_Objects` "Each protocol names only the shape
  it needs" -> "describes"; `21_Patterns--Design_Patterns` "That names
  the problem the pattern exists to solve" -> "describes";
  `43_Functional--Confidence` "A comprehension names the result" ->
  "describes"; `17_Techniques--Metaprogramming` "that line names the
  fix" -> "states"; `19_Techniques--Concurrency` "Each `Fetch` record
  names an item, its delay, and whether it fails" -> "holds". The 476
  keeps are identifiers, aliases, and diagnostics that print a name.

**Home.** the global `CLAUDE.md` style rules (the line landed there on
2026-10-20, with R42; the 2026-10-19 entry recorded it before it was
written); `tip watch-words` Tier 1 (`names` before a wh-word or an abstract noun,
the 30 keeps baselined the same day); this file.

### R42. "names" where the subject selects or declares takes "specifies"

**Test.** "X names Y" where X picks Y out of alternatives or states Y
as a requirement, and Y is a concrete thing the reader could write in
code: an `except` clause and the exceptions it catches, a mapping
pattern and its keys, an import and what it brings in, a `with` and
its managers, an annotation, a signature, a `Protocol`, or a
`TypedDict` and the types or methods it states, a factory method and
its product, a client and the concrete class it leaves open. "names"
says only that Y is mentioned; "specifies" says X made the choice.
Where Y is several things in a row, "lists" ("a union lists the closed
set of alternatives", "`INTERESTING_DUNDERS` lists the four"). Where X
is a signature stating what it requires, "declares" ("`greet_all()`
still declares `Need[Log]` in its type"). Where the plain verb is the
mechanism, use it: a body "requests" or "calls", a `match` "covers",
`@safe` "catches" `Exception`.

The dependency sense Design Patterns builds on is this shape too,
positive or negative: a construct that commits to a particular class,
implementation, or driver, or leaves it open, "specifies" it or
"specifies no" one ("the client specifies the target interface",
"`Report` specifies no writer", "generators that do not specify their
driver", "without specifying any material in the sorting loop"; Bruce,
2026-10-20, on "a generator that does not name its driver": "it seems
like 'specify' would work in cases like this"). A class line that
carries a base "lists" it.

**Keep when.** X gives Y its name (a parameter named `self`, "name the
result `words`", an alias that names a shape, `checkpoint` names a past
`Drawing`). X contains Y's name, and the sentence is about the text
("renaming or moving the interface means editing every file that names
it", "two `import` statements name it", "the broadcaster names every
responder, and *Observer* replaces those names"). X is a message or a
report that prints Y ("the error names the key", "the type checker names the
`Effect`"). The reader's own act ("name its drawbacks", "name the
substitution"). A call that passes keyword arguments literally names
them ("a call that names its arguments", "a caller must name them").

**Sightings.** 1, Bruce's remark of 2026-10-20: "In many places (not
all) in the book, the word name or names is used where I think a word
like specify or specifies would often work better." Promoted on that
remark. The sweep that day read 296 verb uses of "name" in `Chapters/`
and 587 in `Solutions/` and changed 96 and 18; the rest are the keeps
above.
- `44_Effects--Effect_Management` 2026-10-20, was Claude-written:
  "an `except` clause catches the exceptions it names" ->
  "the exceptions it specifies"
- `08_Foundations--Static_Types` 2026-10-20:
  "A tuple annotation names one type per position" ->
  "specifies one type per position"
- `26_Patterns--Factory` 2026-10-20:
  "each subclass overrides that method to name a concrete product" ->
  "to specify a concrete product"
- `29_Patterns--Changing_the_Interface` 2026-10-20:
  "create the subsystem's objects without naming their concrete
  classes" -> "without specifying their concrete classes"
- `42_Functional--Error_Handling` 2026-10-20:
  "`-> int` names no failure, where `-> Result[int, str]` names one" ->
  "specifies no failure ... specifies one"
- `34_Patterns--Composite_and_Interpreter` 2026-10-20:
  "a union names the closed set of alternatives" -> "lists"

- `44_Effects--Effect_Management` 2026-10-21 (the edit-start-44 pass, approved on the fault-review page), four:
  "names the kinds of impurity" -> "specifies the kinds of impurity"
  (twice); "each name both parameters" -> "declare"; "the `Log` they
  name" -> "declare"

**Home.** the global `CLAUDE.md` style rules, in one line with R41,
since 2026-10-20; this file. Not yet in `tip watch-words`: the shape's
objects (a type, an exception, a key, a class) are also the objects of
the keeps, so a word rule would list every keep as a hit.

### R43. Standing behavior under a stated condition takes the present tense, not "would"

**Test.** The main verb carries a modal ("would", "can") and the
condition is in the sentence: a subject with a restrictive clause ("A
`list` there"), an "If" clause, a "With" or "Without" phrase. Drop the
modal and put the condition in the present ("If `host` has a default,
`name` follows it with none"); the claim about the listing is unchanged.
`tools/past_tense.py` skips modals, so no check covers this.

**Keep when.** A hedge about the reader's own choice ("the lambda you
would write"); "would otherwise"; an exercise prompt; a tool or design
that does not exist (appendix A's checker); "as though more money would
sell a sold-out item"; advice ("In real code `Weight` would be a
`@dataclass`").

**Sightings.** 3 shown, and a book-wide sweep. Promoted 2026-10-21 (P1
on the chapter 44 page) on Bruce's direction that day ("this could be
'breaks'. Search the book for similar present-tense transformations"):
106 sentences in 33 chapters and 20 Solutions files, commit ba516387.
- `44_Effects--Effect_Management` 2026-10-21 (the edit-start-44 pass, approved on the fault-review page):
  "Generated code that rebinds an implementation would break that
  guarantee" -> "breaks that guarantee"
- `44_Effects--Effect_Management` 2026-10-21, Bruce's hand:
  "A type system that verified purity would do that reading for you" ->
  "A type system that verifies purity does the work for you"
- `34_Patterns--Composite_and_Interpreter` 2026-10-21 (ba516387):
  "A `list` there would leave the tree mutable" -> "leaves the tree
  mutable"

**Home.** this file; the activate skill's accrued patterns (a register
rule).

### R44. A generic plural with a restrictive clause drops its article

**Test.** "the <plural> that/who <verb>" in a general claim about every
member of that kind ("The languages that track Effects today are
young"). Drop "the". If the sentence then reads as about a specific set
the text has set up, the article was definite and stays.

**Keep when.** A definite set: "the steps that vary" in a Template
Method's own sequence, "the imports that ran", "the records that inherit
from it", "the cells that need code" in a specific grid, "the ones that
return a pooled instance" ("ones" needs the article). A set phrase:
"separate the things that change from the things that stay the same".

**Sightings.** 3 shown, and a book-wide read. Promoted 2026-10-21 (P2 on
the chapter 44 page) on Bruce's direction ("Both 'the' can be removed.
Look through the book for other opportunities"): of 96 "the Xs that"
phrases, eight generic ones lost the article in chapters 01, 11, 17, 21,
39, 42, 44, 46 (commit 93cb0163) and 88 definite ones kept it.
- `44_Effects--Effect_Management` 2026-10-21 (the edit-start-44 pass, approved on the fault-review page):
  "The languages that track Effects today are young, and the libraries
  that retrofit Effect tracking are demanding" -> "Languages that track
  Effects today are young, and libraries that retrofit Effect tracking
  are demanding"
- `44_Effects--Effect_Management` 2026-10-21:
  "can drop the conveniences that help a person read code" -> "can drop
  conveniences that help people write and read code"
- `21_Patterns--Design_Patterns` 2026-10-21 (93cb0163):
  "The programmers who arrive next learn it as syntax" -> "Programmers
  who arrive next learn it as syntax"
- `45_Effects--Generators` 2026-11-15 (`46841ec0`), was Claude-written,
  a generic plural with no restrictive clause: "The languages differ in
  where the suspended frame lives." -> "Languages differ in where the
  suspended frame lives." The sentence opens a paragraph, the paragraph
  before it lists four languages, and "The" made the plural those four,
  while the sentences below it describe six others. This is the test
  read the other way: with the article the sentence is about a set the
  text has set up, and that set is the wrong one. R29's 2026-11-15
  sighting has the paragraph break that exposed it.

**Home.** this file.

### R45. An enumeration of clause-length items becomes a list

**Test.** One sentence holds three or more parallel items joined by
commas and "that" or "and", and each item is a clause with its own
verb ("confirms that X, that Y, and that Z"; "First, ... Second, ...
Third, ..." across sentences). Write the lead-in with a colon and one
item per bullet, numbered when the order matters.

**Keep when.** The items are short phrases rather than clauses: "has
three jobs: it measures, it decides which changes to announce, and it
notifies the responders" stayed inline.

**Sightings.** 9, four chapters. Promoted 2026-10-21 (P3 on the chapter 44 page). First 4, one chapter (`30_Patterns--Observer`, the pass
2e61b3e7..HEAD, approved on the fault-review page 2026-10-11)
- Bruce's hand, twice: "Testing confirms that X, that Y, that Z." ->
  "The test file confirms that:" with one bullet per clause
- Bruce's hand: the paragraph listing the extraction designs -> bullets
- "less precise ... in three ways. First, ... Second, ... Third, ..."
  -> a numbered list, the compared things named in the lead-in

- `44_Effects--Effect_Management` 2026-10-21 (the edit-start-44 pass, approved on the fault-review page), three, two of them Bruce's own requests ("rewrite using
  bullet points for clarity", "make these bullets"): the EMS
  paragraph -> "does three things:" with one bullet each; the
  four-language survey sentence -> a lead-in and two bullets; the
  `returns` library's four containers -> "provides four containers:"
  and one bullet each

- `45_Effects--Generators` 2026-11-01, Bruce: "make bullets": two
  sentences describing `throw(exc)` and `close()` in parallel -> a
  two-item list under a colon.

- `46_Effects--Stateless` 2026-11-28, Bruce's choice between two
  proposed versions, three sentences or a list: "[Generators] covers
  the three-parameter `Generator` annotation, a driver that answers a
  generator's requests one `send()` at a time, and `yield from`,
  which composes generators and evaluates to the inner generator's
  return value." -> "[Generators] covers three topics you need here:"
  and one bullet for each. The items are noun phrases, and two of
  them carry a clause, which is the weight this rule's test asks for.
  The three-sentence version needed a subject for each sentence, and
  the chapter was the one subject available, so two sentences opened
  by pointing back at it. A count in the lead-in bounds the set:
  "covers three topics" alone would say chapter 45 has three, so the
  lead-in keeps a restriction ("you need here"). R74 has the first
  form of that restriction, which Bruce flagged. The opening's grade
  under `tip reading-level ARGS="--code it"` went from 9.5 to 8.4.
  Bruce then cut the lead-in by hand to "[Generators] covers:"
  (`37269623`). With no count there is no bound to protect, and a
  verb and a colon are a whole lead-in (R11 has the test).

**Home.** this file; the deep-review skill (structural).

### R46. "raises `X`", not "raises the `X`"

**Test.** A form of "raise" or "re-raise" followed by "the" and an
exception class in a code span ("Python raises the `StopIteration`").
Drop the "the": "Python raises `StopIteration`".

**Keep when.** "the" belongs to a different noun: a generic noun ("re-raises
the exception with a bare `raise`") or a possessive ("the `Enum`'s
`ValueError`", which the sweep rewrote as "makes `Month()` raise
`ValueError`"). "raises a `TypeError`" (R1's form) is untouched; the ruling
is about "the".

**Sightings.** Bruce's ruling 2026-10-23, on
`45_Effects--Generators` ("don't say 'the' when you're talking about
raising an exception. just say 'raises StopIteration'"):
- "Python raises the `StopIteration` on the generator's behalf." ->
  "Python raises `StopIteration` on the generator's behalf."
- The sweep that followed fixed 23 sites in chapters 05, 12, 30, 32, 47
  and Solutions 05, 09, 12, 19, 26, 32, 33, 34, 38, 41, 43, e.g. `30`
  "`announce()` raises the `ValueError` from `gather()`" -> "raises
  `ValueError` from `gather()`"; Solutions `33` "raises the
  `AttributeError` above" -> "raises `AttributeError`, as the `#:` line
  shows"

- `45_Effects--Generators` 2026-11-01, was Claude-written (same day,
  twice; Bruce: no "the"): "its `yield` raises the `ValueError`" -> "its
  `yield` raises `ValueError`"; "raises the `ValueError` at `yield
  \"ready\"`" -> "raises `ValueError` at ...". `RAISE-THE` in
  `tools/prose_lint.py` gates the shape since that day.

**Home.** CLAUDE.md watch list (global, the "Raise" bullet), beside R1.

### R47. A sentence beside a listing goes if the listing or its markers already show it

**Test.** Read a sentence that follows (or introduces) a listing and ask
what the reader learns from it that the code and its `#:` markers do not
state. Three shapes answer "nothing": a line-by-line narration of what the
code does ("`next(conversation)` starts the generator and produces a
`Question`"), an annotation read aloud ("`Question` fills the `YieldType`
position, `Answer` the `SendType`"), and a control-flow paraphrase of a
clause that is on the page ("`worker()` catches the exception, prints the
message, and yields again"). Cut those. A cut that would orphan a `[n]`
tag keeps the reference in a surviving sentence; the listing is not
edited.

**Keep when.** The sentence states what the code cannot: where an
exception lands ("`g.throw()` raises that exception at the suspended
`yield "ready"`"), why two output lines sit together (one `send()` ends
one inner generator and prompts the next), which way a value travels
through a chain (yielded items go to the driver, the return value to the
delegating generator), what would happen without a line (without `[3]`,
`send(4)` raises `StopIteration`), why an annotation is what it is
(`yield from` passes both channels through, so the types match), what a
design must do (a driver must prime with `next()`), or a forward
reference that looks wrong until explained (`watch()` names `watched`
before the module binds it). R18 is the special case of a verdict on
output that is on the page; R7 the sentence that only points at the
next listing.

**Sightings.** 3 rounds and the later ones listed, 4 chapters (45, 46,
44, 47), first 2026-10-25, Bruce's ruling on two
pasted passages ("Most of this seems to reiterate what's in the code.
Strip it down to the essential observations.") and then "look through
the rest of the chapter for similar issues"; 15 passages cut in
`45_Effects--Generators` (`457761fe`, `9bee1fcb`, `64c1c4c8`):
- "`g.send(1)` becomes `first` inside `collect("alpha")` with no
  forwarding code in `both()`." -> deleted
- "`ask()` uses `Answer` in two of the three positions, in two different
  roles. As the `SendType`, `Answer` types each value the driver sends,
  which arrives as the value of the `yield` expression and binds to
  `answer`. As the `ReturnType`, `Answer` types the value `ask()`
  returns when it finishes. That value becomes the value of the whole
  `yield from` expression, so each of `interview()`'s three assignments
  binds an `Answer`." -> "`Answer` fills two of `ask()`'s three
  positions, in two roles. As the `SendType` it is the value of the
  `yield` inside `ask()`, sent by the driver. As the `ReturnType` it is
  the value of the whole `yield from` expression in `interview()`."
- "`task_runner()` gives the front job one `next()` per turn. When a
  job yields, the runner appends it to the back of the queue. When a
  job finishes, `next()` raises `StopIteration`, and the runner drops
  the job." -> deleted; kept "Each `yield` suspends its job and returns
  control to `task_runner()`, which then runs the next job. The output
  interleaves the two jobs in a single thread, although neither names
  the other."
- "`stubborn()` answers `GeneratorExit` with another `yield`, so
  `close()` raises `RuntimeError: generator ignored GeneratorExit`." ->
  deleted; kept "`close()` requires the generator to finish."
- Kept on the test: "`GEN_CREATED` shows that calling `interview()`
  created the generator and ran none of its body." (what the marker
  means); "`watch()` names `watched` before the module binds it."

- `45_Effects--Generators` 2026-11-01, Bruce: "Instead of restating the
  code, put [1] and [2] markers in the code and refer to those": "The
  first run calls `throw()`." / "The second run calls `close()`." ->
  tags on the two lines and "At `[1]`, ..." / "At `[2]`, ...".
- `45_Effects--Generators` 2026-11-12, Bruce: "it simply said what was
  in the code": "`g` is `outer()`'s generator." -> deleted, under a
  listing with `g = outer()`. The sentence was Claude's C59 repair of
  the day before. A repair from another rule that swaps a description
  for the listing's own name uses the name and stops. A sentence that
  introduces the name reads an assignment aloud, the first shape in the
  test above. Reread every sentence a repair adds beside a listing
  against this rule.
- `45_Effects--Generators` 2026-11-14, Bruce's hand: the walkthrough
  under `fibonacci_class.py` cut whole ("Each `__next__()` call
  computes one value, as one pass of the `for` loop in
  `fibonacci_callback.py` does. In that listing, `fibonacci()`'s stack
  frame holds the locals `a` and `b` ... The count of values is the
  attribute `remaining`, which `__next__()` tests on every call and
  decrements for each value it returns."). The bullet below the
  listing says it in one line ("The iterator class turns the producer
  inside out: the body of its loop becomes `__next__()`"), and
  [Iterators] walks the identical class. Claude's super-prose pass
  had straightened that paragraph earlier that day, sentence by
  sentence, and never asked this rule's question of the paragraph as
  a whole. Ask it before repairing a walkthrough: what does the
  paragraph tell the reader that the listing, a summary beside it, or
  an earlier chapter's walk of the same code does not?
- `45_Effects--Generators` 2026-11-14 (`6570dd83`), a listing changed
  so that a sentence could go, Claude's suggestion, Bruce: "do both".
  Under `fibonacci_generator.py`: "The consumer stops when it has
  enough values, whether or not the producer has more." -> deleted.
  All four consumers in Three Ways to Write the Producer had read
  every value, so no trace showed a consumer stopping, and the
  sentence claimed a behavior the page did not have. Each loop
  consumer gained `if total > 10: break`, and the callback's
  `consume()` returns at once from then on. The four traces now differ
  in one line, `computed 8`: last in the callback version, in the
  first block of the list version, and absent from the class and
  generator versions. The sentence that stayed, "The producer computes
  a value only when the consumer loop asks for one", is the reason
  that line is missing. When a sentence beside a listing claims a
  behavior that no line of the trace shows, try the repair in the
  listing first (listing-design's fourth question, a trace that shows
  the chapter's subject). The sentence then falls to this rule.
- `46_Effects--Stateless` 2026-11-17, two annotations read aloud that
  the 2026-10-25 sweep and the 2026-11-15 super-prose pass both left:
  "`-> None` describes the return value." (Bruce: "the reader knows
  how to read a return value") -> cut; "The first parameter is
  `Need[Console]` rather than `Console`." (Bruce: "states the obvious
  but nothing explains that") -> the reason in its place (R76,
  sighting 2). A sentence that survived an earlier sweep of this rule
  is read again like any other.
- `44_Effects--Effect_Management` 2026-11-19, the lead-in shape,
  Bruce: "this restates the code that follows". "A `NonZero` that
  holds 2 passes to `slope()`, while building one that holds 0 raises
  a `ValueError`:" above `slope_nonzero.py`, whose two calls are
  `slope(10, NonZero(2))` and `NonZero(0)` with their markers -> "A
  caller builds the `NonZero` before it calls `slope()`:". The
  lead-in gave each call's literal argument and its result, so the
  reader read the listing twice. The tell is a literal from the
  listing (2, 0) in the lead-in. The replacement says what the design
  asks of a caller, a Keep-when above. A lead-in that states the rule
  a listing demonstrates stays ("Calling `unwrap()` on an `Err`
  raises an `AttributeError`:", chapter 42): it names no call the
  listing makes. The 2026-10-25 sweep's keep, "a one-sentence lead-in
  above a test listing stays", had covered this one. A grep of
  `Chapters/` for a lead-in that ends on a result ("raises a ...:",
  "returns ...:", "fails:") found 21 others, each the rule form.
  Second chapter for the rule.
- `47_Effects--Stateless_in_Practice` 2026-12-12, was Claude-written
  (Opus 5.5, `84ccf19f`), found by the super-prose pass Bruce asked
  for over "What Retry Cannot Judge". "At runtime three attempts
  fetch the headline." stood under `retry_screened.py`, whose first
  run carries three `#: feed: fetching` markers, and it echoed a
  sentence above the listing ("Three attempts fetch the headline
  three times"). -> "At runtime `retry()` behaves as it does without
  `catch(NotInteresting)`." The replacement says what the markers
  mean beside the run the paragraph above describes: the `catch()`
  under `retry()` changes the type and leaves the run as it was. A
  probe ran `retry(three)(research)` and `naive` under four pairs of
  feed and library, and each pair printed the same lines.

**Home.** CLAUDE.md (global, the "Prose beside a listing" bullet);
deep-review (prose pass, "Restating"). Promoted on Bruce's ruling, the
way R46 was. The 2026-10-25 book sweep that followed (one Opus agent
per file, 93 files, brief in `build/restate-2026-10-25/`) cut about
1,700 lines of prose across 88 files, 1,949 deletions against 248
insertions, and is the second sighting. Three keeps the sweep settled:
a one-sentence lead-in above a test listing stays (it introduces the
listing); a bold R22 step label stays with one reason sentence rather
than going with its narration; and a cut that takes the only prose
mention of a class name draws an `internal-names` hit, so the agent
restores a sentence or the name joins that baseline. Four cuts took a
reason along (chapters 04, 19, 30, 34, commit `73b3a3e9`), the shape
to reread for: a narration whose last clause was the mechanism.

### R48. A bullet item starts with a capital and ends with a period only when it is a sentence

**Test.** Read each item of a list on its own. It starts with a capital
letter whatever it is. If it is a sentence, it ends with a period. If it
is a fragment, it ends with nothing; the test for a fragment is whether
the items could be separated from one another with commas ("Functions,
classes, objects, and inheritance", "`Maybe`, for a value that might be
absent"). An imperative clause is a sentence ("React to each new
subclass: `__init_subclass__()`."). A list where one item carries a
second, full sentence keeps its periods throughout (chapter 21's
principles, chapter 19's bold rules). An item that passes both tests, a
clause that could also ride in a comma list, takes the comma reading
and no period. Numbered exercise lists are sentences and always take
periods.

**Keep when.** A bold or italic label that R5 governs ends with a
period, and its explanation is sentences. A `Hint:` or `Done when:`
paragraph is prose, not a list item.

**Sightings.** 3 rounds, 9 files, 2026-10-28, all on Bruce's rulings:
- `45_Effects--Generators` (`8bd2f662`), "capitalize each, remove the
  punctuation at the end of each", on a list he had just asked for:
  "- values go out through `yield`," / "- values come in through
  `send()`," / "- one value goes out through `return`." -> "- Values go
  out through `yield`" / "- Values come in through `send()`" / "- One
  value goes out through `return`"
- the book survey that followed ("check bullet points throughout the
  book"; 147 lists, 783 items, 44 changed in `fc5aa9a2`): `01_Introduction`
  "Functions, classes, objects, and inheritance." -> "Functions, classes,
  objects, and inheritance"; `46_Effects--Stateless`, three built-in
  dependencies written as one sentence over bullets, "`Files` in
  `stateless.files` that reads a whole file," -> "`Files` in
  `stateless.files` that reads a whole file" and the last item's period
  gone; Solutions `21_Patterns--Design_Patterns` "an interface,
  `ShippingStrategy`, declaring one method, `cost()`" -> "An interface,
  `ShippingStrategy`, declaring one method, `cost()`"; the same in
  chapters 16, 44, 47 and appendix B
- `17_Techniques--Metaprogramming` (`33f2daf3`), after Bruce stated the
  rule in words ("If a bullet point is an actual sentence, it should end
  with a period"): "React to each new subclass: `__init_subclass__()`" ->
  "React to each new subclass: `__init_subclass__()`." (the sweep had
  read the need-and-tool pairs as fragments; an imperative clause is a
  sentence)
- the tie-breaker, same day, on the chapter 45 list whose items are
  clauses and comma-separable both: "Leave them off. I see the
  conundrum, because they could either be separated by commas or stand
  alone as sentences."

**Home.** CLAUDE.md (global, the "Bullet items" bullet); this file.
Promoted on Bruce's ruling, the way R46 and R47 were. The survey found
the book nearly uniform before the sweep (about 670 sentence items with
periods, 29 fragment items without), so a new list is the place to
apply it, and `scratchpad/bullets_scan.py` from that session is the
shape of a checker if the rule ever needs one.

### R49. An additive adverb after a change of subject names what it adds

**Test.** "also", "too", "as well", and "likewise" say that something
joins a set the previous sentence set up, and the reader must decide
which constituent is the new member. When the sentence's subject differs
from the previous sentence's subject, the subject is the reader's first
candidate ("the generator, too, keeps its place"), so a sentence that
meant to add to its predicate is misread. Read each such sentence twice,
once with the adverb on the subject and once on the object or
complement. If the subject reading is false or beside the point, name
the thing added ("as well as X", "along with X", "X and Y") or let
another word carry the addition ("that last change", "a second guard").
A pronoun subject ("It also ...") carries the previous subject on and
is quiet, and so is a sentence where the subject reading is the one
meant ("Pyright accepts the read too").

**Keep when.** The subject reading is the claim: "Tuples and
dictionaries can carry them too", "A slice of CODE holds the export open
too", "Python also calls CODE on a live generator when it reclaims the
generator's memory" (the driver calls it, and Python does as well).
Where both readings are true, the sentence stands.

**Sightings.** 17 in 15 files, 2026-10-28, from Bruce's note on a
sentence the session had just written in `45_Effects--Generators`
("'as well' could read as 'the same way a closure does'. Analyze the
problem grammatically and apply that analysis across the book"); the
book-wide read had 178 candidates (`tip sentence-shapes ARGS=--survey`,
rule `[ADD]`):
- `45_Effects--Generators` (`7143c244`): "A closure keeps its captured
  variables between calls, but each call runs its body from the top.
  The generator keeps its place as well," -> "The generator keeps its
  locals and its place in the body,"
- `02_Foundations--Tour` (`4e378773`): "The copy shares the outer list's
  inner objects. The standard library's `copy.deepcopy()` duplicates the
  inner objects as well." -> "duplicates the inner objects as well as
  the outer list."
- `20_Patterns--Rethinking_Objects` (`23260e24`): "A fully defensive
  class must copy on the way in as well." -> "must copy on the way in as
  well as on the way out."
- `44_Effects--Effect_Management` (`32e4070b`): "A library checks the
  Effects you wrote down. A language with native Effects also finds the
  ones you left out," -> "A language with native Effects checks those
  and finds the ones you left out,"
- `21_Patterns--Design_Patterns` (`1aadacc7`): "A registry factory
  removes that last change too," -> "removes that last change," ("last"
  carries the addition)
- `36_Patterns--Memento` (`fecb80d5`): "The `strokes` tuple is immutable
  on its own. The record makes the attribute that holds it read-only
  too." -> "The record adds a second guard by making the attribute that
  holds it read-only."
- the rest in chapters 06, 12 (two), 15, 18, 22, 26, 47 and Solutions
  04, 17, 21, each the same shape and repair.

A reread on 2026-11-09 covered the 153 hits then standing, before
they were recorded as judged in the survey baseline (one Opus agent,
brief in `build/shapes-reread-2026-11-09/`; the session read a sample
of its keeps and decided its close calls): 4 rewritten, 149 kept.
- `Solutions/06_Foundations--Modules_and_Packages`: "the shell and the
  editor accept `bpackage` as well, but Python's import check compares
  case and rejects `bpackage`" -> "accept `bpackage` as well as
  `bPackage`," (the subject reading put the shell and the editor
  beside Python, which the same sentence says rejects the name)
- `Solutions/12_Techniques--Data_Classes_as_Types`: "`count("@") == 1`
  also rejects two-`@` strings like `"b@@x.com"`." -> "rejects both a
  string with no `@` and a two-`@` string like `"b@@x.com"`." (the
  sentence before says the original check accepts any number of them)
- `Solutions/38_Patterns--Simulation`: "Too small a kick keeps the step
  small in a loud region too," -> "in a loud region as well as near a
  nodal line,"
- `Solutions/34_Patterns--Composite_and_Interpreter`, an adverb with
  nothing on the page to add to: "`(2 * x + 1).right` also resolves
  for a caller." -> "resolves for a caller."

**Home.** CLAUDE.md (project, the `tip sentence-shapes` paragraph:
`[ADD]` is a survey rule there, since 161 of the 178 hits were keeps,
with its read keeps in `tools/data/sentence_shapes_survey_baseline.txt`
since 2026-11-09, each entry holding the sentence and the one before
it, so an edit to either brings the hit back); the `cohesion` skill's
Accrued patterns; this file.
Promoted on Bruce's ruling, the way R46 to R48 were.

### R50. A verb cancelled by its object says what happens instead

**Test.** A verb that promises an action or a possession, followed by an
object that cancels it: `no X`, `none`, `none of`, `nothing` ("runs none
of the function body", "raises no exception", "has no `__slots__`",
"needs no lock", "prints nothing"). Bruce's name for the fault is a
*reversal of expectation*: "'runs' makes the reader think something will
happen and 'none of' reverses that expectation." Say what does happen,
plainly, in the sentence's own terms: when the body runs, what Python
does instead, who supplies the thing, what stays as it was. The rewrite
must read as the natural way to say it. Two forms Bruce rejected the same
day are the trap on the other side, "with its body still to run" and
"leaves its body for the driver": they avoid the word and give the reader
nothing to picture. If the only positive form is a contortion, keep the
negative.

**Keep when.** The absence is the claim and has no positive term ("a
class with no `__slots__`" where the missing declaration is the lesson,
"Python has no labeled `break`", "`object` defines no `__len__()`" as
the reason a check fails); half of a real contrast ("`Strategy` has
none. ... `Observer` has one"); a quoted diagnostic's wording ("has no
attribute 'add'"); an exercise statement or a Done-when criterion that
tests an absence; a hint whose clue is the missing thing.

**Sightings.** 1 round, 48 files, 2026-10-28, from Bruce's note on
chapter 45 and the book sweep that followed ("That's the general pattern
(reversal of expectation) we want to fix throughout the book"); 593
hits read, about 350 rewritten, 251 kept (the `tip watch-words`
baseline holds them):
- `45_Effects--Generators` (`125a2f2c`): "Calling `interview()` returns a
  generator object and runs none of the function body." -> "Calling
  `interview()` returns that object. `next()` and `send()` run the body,
  one `yield` at a time."
- `06_Foundations--Modules_and_Packages` (`e90231b6`): "Python raises no
  exception, and the table ends up one row short." -> "Python
  continues, and the table ends up one row short."
- `22_Patterns--Iterators` (`8a4ed56d`): "so a new source needs no change
  to `total()`" -> "so `total()` stays the same for every new source"
- `19_Techniques--Concurrency` (`8ba96052`): "finds no idle worker" ->
  "finds every worker busy"; "shares no state" -> "keeps its state
  private"
- `30_Patterns--Observer` (`89811688`): "`Thermometer` declares its
  fields and writes no method" -> "consists of its field declarations"
- `44_Effects--Effect_Management` (`f95b3aee`): "The function's
  signature answers none of these questions" -> "leaves all four
  questions open"
- `04_Foundations--Control_Flow` (session follow-up): "It runs when the
  loop hits no `break`." -> "It runs when the loop exhausts its
  iterable."
- the rejected contortions, same day: "runs none of its body" -> "with
  its body still to run" and "leaves its body for the driver", both
  replaced by "The body runs later, one `yield` at a time, when the
  driver calls `next()` or `send()`."
- the shape turned around, a negated subject, same day: `45` (`05d56eea`)
  "The runtime enforces that pairing, though no annotation expresses
  it." -> "The annotation describes the three channels; the runtime
  enforces the pairing."; then a second sweep of 90 `no <noun> <verb>`
  sites, 45 rewritten and 45 kept: `26` "No tool reports the missing
  case at edit time" -> "At edit time, the type checker accepts both
  functions"; Solutions `46` "No greeting prints" -> "The log entries
  are the whole output"; `43` "so no call affects another" -> "so the
  calls are independent"; `20` "No signature records that dependence,
  and no type checker reports it" -> "The dependence sits in `list`'s
  implementation, below the signatures the type checker reads". The
  keeps were half the hits: "No lock protects the cell", "No type
  reports the race", "No tool reads the behavior behind the
  signature", where the absence is the lesson.
- `45_Effects--Generators` 2026-11-13, Claude-written the same hour,
  Bruce: "another 'negative' piece of prose which makes it confusing.
  Analyze why this wasn't caught": "The first `next()` call in
  `__next__()` passes no second argument. When `chars` ends there,
  `StopIteration` leaves `__next__()`" -> "When `chars` ends at
  `char = next(self.chars)`, `StopIteration` leaves `__next__()`". The
  reader has to recall the argument the other call has and subtract
  it, and "the first `next()` call" also made them count. Naming the
  statement removed both.
- Why it was not caught: `tip watch-words` listed it (`passes no`,
  Tier 2), and no step ran `tip watch-words`. The sentence was written
  in the session as part of the C83 repair, outside any prose pass,
  and `tip verify-ch` ran before the commit and runs no report-only
  prose check. It is the third such sentence in two days (C61's
  "receives no `throw()`" and "Nothing calls `throw()`"), and C61's
  remedy was a reminder to test "a sentence written during a listing
  change", which this sentence, written during a prose change, fell
  outside. The remedy is now a check: `tools/watch_words.py --changed`
  reads the clauses on lines that differ from HEAD, and `tip
  verify-ch` fails on a NEW Tier 2 or 3 hit among them.
- `45_Effects--Generators` 2026-11-14, was Claude-written
  (2026-11-10), four `tip watch-words` hits left unjudged for four
  days: "`close()` changes that generator's state from `GEN_CREATED`
  to `GEN_CLOSED`, and the body never starts. Closing `readings()`
  before its first `next()` prints nothing: the sensor never turns on,
  and execution never enters the `try` statement whose `finally`
  clause turns it off." -> "..., so the body never starts. The body of
  `readings()` starts by turning on the sensor and entering the `try`
  statement whose `finally` clause turns it off. Closing `readings()`
  before its first `next()` therefore prints nothing." One absence was
  stated four ways. The two that are the claim stay, one for every
  generator and one for this listing's output. The two that restated
  them became the positive event they deny: what the body does when
  it starts. When a paragraph repeats an absence, keep it once at each
  level the reader needs and give the rest to the event that would
  have happened.

**Home.** CLAUDE.md (global, the `<verb> nothing` paragraph of the watch
list, widened to `no X` and `none of`, and to the negated subject);
`tip watch-words` (`NO_VERBS` in `tools/watch_words.py`, Tier 2, and
`NO_SUBJECT`, a Tier 1 survey, since the subject shape keeps as often
as it rewrites); this file. Promoted on Bruce's
ruling, the way R46 to R49 were. The `positive` skill's test is the
general case; this rule is its sharpest shape, where the verb itself
raises the expectation that the object cancels.

### R51. One picture per clause

**Test.** A clause relates two terms through a comparator ("the same
way", "the same X as", "as X as", "like", "unlike", "rather than",
"instead of", "compared with", "differs from"), and each term is a
picture the reader has to build before the relation can land: a noun
with a participle, a relative clause, or a clause under it. Bruce's
name for the fault is "asking the reader to hold two things at once"
(chapter 45, 2026-10-28): "`drive()`, imported unchanged, answers a
request yielded two generators deep the same way it answers one from
`interview()`'s own body." The reader builds the deep request, holds
it, builds the request from the body, then applies "the same way",
while the verb between them carries content of its own. Repair: give
each picture its own sentence, in the order the reader needs them,
the new thing first, then the mechanism, then the relation, so the
relation sentence compares two things already on the page. Or make
the second term a name the reader already has (a listing, a term the
paragraph introduced), or drop a modifier the context already
supplies. The test for the rewrite is one read at speed: the relation
lands on the first pass, and no added sentence repeats a term without
adding anything.

**Keep when.** Both terms are already on the page (the comparison
names two listings or classes the section just showed); the terms
are short enough to read as names even with a verb in them; "rather
than" or "instead of" joins two bare verb phrases ("return a
description rather than raise an exception", two actions, not two
pictures); an exercise statement, a Done-when criterion, or a hint;
an idiom the scan cannot tell from a comparison ("as soon as", "as
long as", "like any other", "looks like").

**Sightings.** 1 round, 2026-10-28, from Bruce's note on chapter 45
and the book sweep that followed (`[TWO]` in `tip sentence-shapes
ARGS=--survey`, 102 hits in 38 chapters, 21 Opus agents, 18
rewrites, 84 keeps, 17 commits):
- `45_Effects--Generators` (`ac20c972`): the sentence above ->
  "`drive()` is imported unchanged. The requests now come from `ask()`,
  one generator below `interview()`, and `yield from` passes each one
  up to the driver, so `drive()` sees the same `Question`s it saw in
  `interview_generator.py`."
- the sweep's keeps were the majority, because most comparators in the
  book join two short terms or two bare verb phrases, and the scan
  weighs words, not familiarity.
- a reread on 2026-11-09 covered the 84 hits then standing, before
  they were recorded as judged in the survey baseline
  (`tools/data/sentence_shapes_survey_baseline.txt`), and rewrote
  none: 62 comparisons that read once and 22 not the shape (an idiom,
  or "like" meaning "such as"). Fifteen of the 237 `[TWO]` and `[ADD]`
  lines had changed since the 2026-10-28 reads, and none of those
  failed.

**Home.** CLAUDE.md (global, "One picture per clause"); `tip
sentence-shapes` (`[TWO]`, `SURVEY_RULES` in `tools/sentence_shapes.py`,
`comparator()`, `heavy_side()`, `two_terms()`, with its read keeps in
the survey baseline since 2026-11-09); the deep-review skill's prose
pass; the `straighten` skill's Accrued patterns; this file. Promoted on Bruce's ruling, the way R46 to R50
were. It is a cousin of the `straighten` skill's "subject held open":
there the reader holds a subject across a long modifier, here two
modified terms across a comparator.

### R52. Name the thing, not its role

**Test.** A noun phrase identifies something by its place in the
machinery, through a chain of two or more "of"/"in" phrases or a
relative clause with a verb of its own, when the page already gives
that thing a name: an identifier in a code span, a term the section
introduced, a listing. Bruce's word for the fault is "convoluted"
(chapter 45, 2026-10-29). "`yield from` makes the `Result` the value
of the expression in the enclosing generator, after which that
generator keeps running" makes the reader climb `Result` -> value ->
expression -> generator and then attach a tail clause to the last
rung. "`survey()` names the generators it delegates to in its body"
describes `interview()` and `ask()` by their role when both names are
on the page three lines up. A second tell is the tail: "after which",
"at which point", or a trailing "in its body" that could attach to
more than one thing in front of it. Repair: write the name; make the
verb the action between the two named parties (hands X to Y, writes X
into Z, passes X up to W); let the tail say what the recipient does
next, in the paragraph's own terms, so a contrast sentence beside it
keeps the same shape. Delete a role phrase the paragraph already
stated ("the value of the expression" two paragraphs up).

- "`yield from` makes the `Result` the value of the expression in the
  enclosing generator, after which that generator keeps running." ->
  "`yield from` hands the `Result` to the enclosing generator, which
  continues the conversation." (beside "`drive()` returns the `Result`
  to its caller, ending the conversation")
- "`survey()` names the generators it delegates to in its body." ->
  "`survey()` delegates to `interview()` and `ask(...)`." (two
  earlier rewrites failed: "writes its two `yield from` targets ...
  into its body" read as editing source, and "both named in its
  body" restated what the listing shows; once the names are in the
  sentence, the role phrase goes entirely)

**Keep when.** The role is the only handle the page has (no name
exists yet, or the sentence is the definition that introduces the
name); the chain is a type or a path the reader must see as written
("the `ReturnType` position of `Generator`", "the `__dict__` of the
instance"); a quoted diagnostic; an exercise statement or a Done-when
criterion that must stay abstract so as not to give the answer away.

**Sightings.** 3. The third, chapter 45 on 2026-11-13, is a short
role phrase with no "of" chain: "so you write the called side as a
loop too" (Bruce: "the called side is confusing"), in a paragraph
that had named a producer and a consumer three sentences up. The
phrase was abstract because the paragraph left open which of the two
is called. Pick the case and use the names: "Consider a consumer
that calls the producer. The consumer keeps its loop. Without
generators, the producer restarts at its first line on every call
... so a producer written as a generator is a loop too", with one
sentence for the reverse case. Claude's repair of "its loop" two
edits earlier had put the phrase in, taking it from the paragraph
above; a role phrase that stands in for "whichever of the two" is
this rule's shape whatever its length. The first
2, both Bruce's flags on chapter 45 on 2026-10-29
(`ca045294`, `4a5d14ea`), promoted on his request to apply it across
the book. The sweep the same day (brief `build/role-2026-10-29/`,
21 Opus agents over 422 regex candidates in 49 chapters) rewrote 13
sentences and kept the rest: the shape is rare outside chapter 45,
and the keeps were short relative clauses that are the claim, a role
that is the only handle before the listing names the thing, a
general rule a name would narrow, and exercise or Done-when wording. Candidates for a scan: "the value of the", "the X of the Y
in the Z", a relative clause ending on a preposition ("the generators
it delegates to"), "after which", "at which point"; a parse rule would
flag an object noun phrase with two or more nested prepositional
phrases or a relative clause when the paragraph holds a code span the
phrase could stand for.

**Home.** This file; the deep-review skill's prose pass (vague
descriptions, since 2026-10-22, is the neighbor: there a verdict or an
abstract noun stands where the mechanism should be, here a description
of the mechanism stands where its name should be).

### R53. "Can" for a standing capability, "could" for a condition or a past

**Test.** A "could" or "could not" in prose about what code, a type, a
construct, or the reader is able to do. Put the sentence in the present
with no condition attached: if it stays true, the modal is "can"
("cannot"). "Could" is the past of "can" and the modal of a
counterfactual, so a reader looks for the condition or the past event
it depends on, and a sentence with neither makes a standing capability
read as hypothetical. Bruce's flag (chapter 45, 2026-10-30): "`drive()`
accepts either, and `survey()` could delegate to either with `yield
from`" states what the shared annotation permits, so "can". The perfect
form is the same fault: "explain why `__getattr__()` could not have
supplied it" gives a standing reason, so "cannot supply it".

- `45_Generators` 2026-10-30, was Claude-written: "`survey()` could
  delegate to either with `yield from`" -> "can delegate to either"
- `25_Surrogate` 2026-10-30: "Then explain why `__getattr__()` could
  not have supplied it." -> "cannot supply it."
- `14_Decorators` 2026-10-30: "The wrapper's own `__dict__` could hold
  the count as well," -> "can hold the count as well,"
- `19_Concurrency` 2026-10-30: "since a preemptive switch could occur
  between them." -> "can occur between them."
- `A_Effect_Tracking` 2026-10-30: "The tool could run in three
  places." -> "The tool can run in three places."

**Keep when.** A narrated past ("I decided to see what the Claude AI
could do with it"; "Before Python 3.15 ... the manager closed any
resource it opened before the body could use it"); a counterfactual
whose condition is on the page ("If Python had always supported
coroutines, you could expect every library to conform"; "If one
`Signal` member lacked a `case`, `act()` could reach its end"); a
speculation about the future ("asks what Python could adopt", "A
future CPython could add another"); "could have" ("any one of them
could have caused the bug"); the idiom "could not be more different";
a report of one run's outcome ("a row that reads `Unknown` says the
checker could not resolve a call").

**Sightings.** 1 flag, promoted on Bruce's request to a book sweep the
same day (2026-10-30): 69 sites in `Chapters/` and `Solutions/`, 48
rewritten plus 4 generated exercise quotes that followed their
chapters, 17 kept. Scan: `could` is a Tier 2 entry in `tools/watch_words.py`
since the same day, with the 17 keeps in its baseline (Tier 1 has
no per-word baseline, so the keeps could not be recorded there).

**Home.** CLAUDE.md writing style (the "can"/"could" bullet beside
"Present tense for standing behavior") | this file.

### R54. "whichever" is "the X that", or the independence stated plainly

**Test.** The sentence has "whichever". If it picks out one thing by a
property ("whichever call resumed it", "whichever class receives the
call", "keeps whichever finished last"), write the definite noun phrase:
"the call that resumed it", "the class that receives the call", "keeps
the result that finished last", supplying the noun when "whichever"
stood alone. If the sentence's claim is that the outcome is the same
across a choice ("the same elements, whichever code holds it",
"Whichever form you choose, the borrower's side has two lines"), state
the independence in plain words: "no matter which code holds it", "In
all four forms", "for every input", "under either executor", or name
the two options ("Whether `__init__()` or `__enter__()` acquires the
resource"). A choice offered to the reader ("Use whichever name reads
better") is "the name that reads better".

**Keep when.** None seen yet. The 2026-11-01 sweep read all 45 sites in
`Chapters/` and `Solutions/` and kept none; the two generated exercise
quotes in `Solutions/` followed their chapters.

**Sightings.** 1 flag, promoted on Bruce's request to a book sweep the
same day (2026-11-01, "kind of a vague word. Here it seems like it could
be 'the'"): 45 sites, 44 rewritten by three Opus agents plus the
session, one in `Solutions/45` left for the session to finish.
- `45_Effects--Generators` 2026-11-01, was Claude-written (same day):
  "leaves the generator through whichever call resumed it" -> "leaves
  the generator through the call that resumed it"
- `45_Effects--Generators`: "up through `next()`, `send()`, or
  `throw()`, whichever the driver called" -> "up through the driver's
  call, whether that was `next()`, `send()`, or `throw()`"
- `26_Patterns--Factory`: "`cls` is whichever class receives the call"
  -> "`cls` is the class that receives the call"
- `03_Foundations--Containers`: "keeps the same elements, whichever code
  holds it" -> "keeps the same elements no matter which code holds it"
- `10_Foundations--Cleanup`: "Whichever method acquires the resource,"
  -> "Whether `__init__()` or `__enter__()` acquires the resource,"

**Home.** CLAUDE.md watch list (Tier 2, "whichever") | this file.

### R55. Name the actor for a language mechanism

**Test.** A language feature or an exception sits in subject position
under a verb it cannot perform on its own: a hook "fires", a lookup
"sees", a call "asks", a checker "wants", an exception "runs" a block.
Name the actor that performs it (Python, the type checker, the caller)
and use the verb that actor performs; the feature or the exception
becomes the object or the reason.

**Keep when.** The mechanism really is the actor. A function that returns
or raises does so itself, and "`__getattr__()` returns a value" needs no
rewriting. An exception "propagates" and "arrives": those are its own
verbs, and so is "runs" for a block or a statement. The actor to name is
the construct with its own verb before it is "Python": "the `finally`
block runs on the way out of the `try`", not "Python runs the `finally`
block" (Bruce, 2026-11-01: "as we know in this book we are using
Python"). Name Python where Python does something the construct does
not do on its own: "Python raises `StopIteration` on the generator's
behalf", "Python converts it into a `RuntimeError`", and where the
contrast is with another tool ("Python runs the program either way",
against the type checker).

**Sightings.** 4, two chapters (promoted 2026-11-01).
- "`__getattr__()` fires for any name the proxy and its class lack" ->
  "Python calls `__getattr__()` for any name the proxy and its class
  lack"
- "`__getattr__()` never sees a special method, never sees an assignment"
  -> "Python never calls `__getattr__()` for a special-method lookup or
  for an assignment"
- "`len(p)` asks `type(p)` for `__len__()` without consulting the
  instance" -> "`len(p)` looks up `__len__()` on `type(p)`, skips the
  instance"
- `45_Effects--Generators` 2026-11-01, was Claude-written, Bruce: "is
  that how it works?": "so the `ValueError` runs the `finally` block and
  propagates out of the generator" -> "so Python runs the `finally`
  block on its way out of the `try` statement and the `ValueError`
  propagates out of the generator"

- `45_Effects--Generators` 2026-11-01, was Claude-written (same day,
  the over-correction of the sighting above), Bruce: 'This could be
  "the finally block runs"': "so Python runs the `finally` block on
  its way out of the `try` statement" -> "so the `finally` block runs
  on the way out of the `try` statement"
- `22_Patterns--Iterators` 2026-12-17, was Claude-written, Bruce's
  wording, the same over-correction: "A generator is an iterator, and
  Python supplies both `__iter__()` and `__next__()`." -> "A generator
  is an iterator that supplies both `__iter__()` and `__next__()`."
  The generator has the methods, so it is the actor. The clause also
  set "Python" between "generator" and the next sentence's "Its
  `__next__()`", which means the generator's. The repair earlier that
  day (R66) named the two methods and left the actor alone. A grep of
  both trees for "and Python" before a verb lists 16 other lines, none
  in chapter 22. They were read as a list and not in context.

**Home.** activate (Accrued patterns) | this file.

### R56. Keep a phrasal verb's particle beside its verb

**Test.** A two-word verb whose particle sits after a noun-phrase
object: "carries the request out", "looks the name up", "turns the
sensor off", "shuts the generator down". The particle holds the verb's
meaning ("carry" is transport, "carry out" is perform), so the reader
finishes "carries the request" and then revises it when "out" arrives.
Move the particle next to the verb: "carries out the request", "looks
up the name", "turns off the sensor", "shuts down the generator". In a
heading, the same shape takes one verb instead ("Telling the Wrappers
Apart" -> "Distinguishing the Wrappers"). `tip sentence-shapes` lists
the prose shape as `[PRT]` (`tools/sentence_shapes.py`, 2026-11-04).

**Keep when.** The object is a pronoun or a one-word code span, which
English puts before the particle ("carries it out", "looks `name` up";
from the 2026-11-06 read of the rule's 58 sites: "leave the `Time()`
out" in chapter 47, and "turns N806 off" in chapter 13, where the rule
code is the one-word object).
The particle opens a path or a measure and is not the verb's meaning
("leaves the amount up to you", "sends a request up to the event loop",
"stops one level up", "passes the `Question` up and the answer down").
The joined form has another meaning ("pass the error up", since "pass
up" declines; "pass the tuple on"; "start the work over"; from the
2026-11-06 read: "leaves the decorator off" in chapter 15, "leave the
annotation off" in chapter 47, and "Ruff leaves those rules off by
default" in Solutions 02, since "leave off" is to stop; "hands the
dependency in" in Solutions 11, since "hand in" is to submit; "play a
pair off" in chapter 32, since "play off" is a tiebreaker) or no joined
form ("lets zero through", "leaves one student over"). That read moved
51 of the 58 sites and kept these seven, which are the baseline's first
`[PRT]` keeps.

**Sightings.** 2, two chapters (promoted 2026-11-04; the heading
sighting was C26).
- `29_Patterns--Changing_the_Interface` 2026-09-17 (`cacb544f`), was
  Claude-written, Bruce's own edit:
  "## Telling the Wrappers Apart" -> "## Distinguishing the Wrappers"
- `45_Effects--Generators` 2026-11-04, was Claude-written, Bruce:
  'general style: carries out the request':
  "waits while the driver carries the request out" -> "waits while
  the driver carries out the request"

**Home.** straighten (Accrued patterns) | CLAUDE.md watch list |
`tools/sentence_shapes.py` `[PRT]` | this file.

### R57. An alternative inside a walkthrough says it is the road not taken

**Test.** A paragraph that narrates a listing (its run, its output,
its design) holds a sentence about a construct, call, or design the
listing lacks, in the plain present, with nothing marking it: "A
`for` loop treats `StopIteration` as the normal end of the loop, so it
discards the exception" under a listing whose driver is a `try`
statement. The reader takes it as the next step of the run and has to
back up when it fails to match the listing. The second and later
sentences of an alternative are the common site: the opener carries a
frame ("Writing the fix as `type(self).total += 1`", "An `__init__()`
that assigns `_value_`") and the continuation drops it ("`C().show()`
then runs `B`'s version", "The lookup table then stays keyed by the
tuples, so `Tile(".")` raises a `ValueError`"), and the continuation
often contradicts the listing's own `#:` output. Frame it with the
lightest marker that carries over: name what it replaces ("With a
`return` at the match in place of the `break` at `[1]`"), a condition
("If `__init__()` assigns `_value_`"), a frame for the continuation
("In that version", "In that order"), a gerund subject ("Adding an
`as` clause to the `with` line"), a tie to the listing's choice
("because a `for` loop would discard the exception"), or a colon that
attaches the consequence to the thing that produces it. Check the
alternative's claim against a probe before framing it; a framed
misdescription is worse than an unframed one. `tip positional
ARGS=--survey` lists the opener shape as `survey alternative`
(`tools/positional_refs.py`, 2026-11-08); the continuation shape is
read by hand.

**Keep when.** A general fact that holds for the listing too, in a
paragraph that explains rather than narrates ("A `for` loop makes one
`iter()` call, then calls `next()`" in the section that introduces
`for`); an alternative an earlier sentence of the paragraph introduces
as one ("The real mistake is catching too much. A bare `except:` ...
catches the cancellation"), including a continuation under a
conditional opener in a Solutions step ("If you leave out `return
cls`, `announce` returns `None`. Python then binds `None` to
`Point`"); a comparison paragraph whose subject is the difference;
advice; a `Done when:` paragraph about the reader's own run.

**Sightings.** 3 chapters the day it was named (promoted 2026-11-08);
the book-wide read that day (Opus agents, brief in
`build/alt-2026-11-08/`) reworded more, most of them continuations.
- `45_Effects--Generators` 2026-11-08, was Claude-written, Bruce:
  "this seems like it's continuing to describe what happens in the
  code, but it's actually describing an alternative -- that's not
  clear. I have regularly seen this pattern of describing an
  alternative in the same place where the description of what's
  actually happening is described, and I would like to fix this
  everywhere":
  "A `for` loop treats `StopIteration` as the normal end of the loop,
  so it discards the exception and loses the return value." -> "The
  listing catches `StopIteration` in a `try` statement because a
  `for` loop would discard the exception. A `for` loop treats
  `StopIteration` as the normal end of the loop and drops the `Result`
  along with the exception."
- `35_Patterns--Flyweight` 2026-11-08, was Claude-written, the
  session's scan: "An `__init__()` that assigns `_value_` runs too
  late. The lookup table behind `Tile(".")` then stays keyed by the
  tuples, so `Tile(".")` raises a `ValueError`." -> "If `__init__()`
  assigns `_value_`, the assignment comes too late. In that version
  the lookup table behind `Tile(".")` keeps the tuples as its keys, so
  `Tile(".")` raises a `ValueError`."
- `07_Foundations--Classes` 2026-11-08, was Claude-written, an Opus
  agent, the continuation shape: "`C().show()` then runs `B`'s
  version." -> "In that order, `C().show()` runs `B`'s version."
- `45_Effects--Generators` 2026-11-12, was Claude-written, Bruce:
  "very confusing because our waiting() has none of that, maybe this
  isn't necessary": "`trap_states.py`'s `waiting()` returns
  `TrapState.WAITING` from its `case _`, and `state_machine.py`
  re-enters the state and prints its message again." -> cut. The
  sentence after it had the same fault and was turned to face the
  listing: "`TrapState.HOLDING`'s `chime` is a third field in its row;
  here `holding()`'s entry code prints it after the message." ->
  "`holding()`'s entry action is two `print()` calls, the message and
  the chime. In chapter 31's `trap_states.py`, the chime is a third
  element in `TrapState.HOLDING`'s row."
  Why the passes missed it: the Keep-when below let "prose that names
  another listing by file name" stand, and a filename possessive
  counted as that name. Two things made it no frame here. The listing
  on the page defines a `waiting()` too, so the reader took the
  sentence for a claim about it and found no `TrapState` and no
  `case _`. And `trap_states.py` is another chapter's file, last
  mentioned 80 lines up. `survey alternative` was quiet for the
  filename, and `survey absent-subject` for `waiting()`, which the
  listing names. The tests added that day: (1) a file name frames an
  alternative only when the name it qualifies is absent from the
  listing on the page, and when both listings define the name the
  sentence opens "In chapter NN's `file.py`,"; (2) a comparison with
  another chapter's listing, inside the walkthrough of this one, is
  first tested for need: if the walkthrough reads complete without it,
  or a comparison paragraph further on covers the point, cut it; (3)
  a comparison that stays opens on this listing's thing and says the
  other design second.
- `45_Effects--Generators` 2026-11-12, the same section, was
  Claude-written, Bruce: "I don't see this in the example under
  discussion": "A generator state keeps such a value in a local and
  passes it to the next state as an argument, `return
  selecting(amount)`, so each state receives the data it needs and the
  machine object disappears." -> "... passes it to the next state as
  an argument. In a vending machine with one generator per state, the
  state that takes the money ends with `return selecting(amount)`, and
  `selecting()` receives the amount as a parameter. In that design,
  parameters and locals hold the data that `VendingMachine` keeps in
  attributes."
  `selecting()` is defined in no listing in the book: the span was
  invented code, set in apposition to a general claim, so it read as a
  quotation from the listing above. Why the passes missed it:
  `survey absent-name` reads a lead-in's colon sentence, `survey
  absent-subject` reads a span that opens a sentence, and this span
  sat mid-sentence, five paragraphs below its listing; `survey
  alternative` looks for a construct the listing lacks and the
  sentence's constructs (`return`, an argument) are all in the
  listing. The test added: a statement in a code span (`return ...`,
  `yield ...`, `raise ...`, `name = ...`) is searched for in the
  chapter's listings, and one found in none is hypothetical code. It
  gets the design it belongs to as a condition ("In a vending machine
  with one generator per state,") and the sentences that continue it
  get "In that design". A scratch scan that day found 9 such spans in
  chapter 45 and 115 in `Chapters/`; the other 8 in chapter 45 were
  framed ("If `outer()` wrote `yield one()`", "with `values.append(a)`
  in place of `yield a`", an exercise statement).
- `44_Effects--Effect_Management` 2026-11-26, was Claude-written,
  proposed on the Framing Proposals page and approved by Bruce:
  "Instead of calling the built-in `input()` and `print()`, `greet()`
  declares what it needs:" -> "If `greet()` calls the built-in
  `input()` and `print()` in its body, `greet()` picks the console for
  every caller, a test included. Here, `greet()` declares what it
  needs:". The lead-in compared its listing with a `greet()` the
  chapter does not show. The condition frames that version and says
  what it decides.
- Solutions `47_Effects--Stateless_in_Practice` 2026-12-12, was
  Claude-written (Opus 5.5, `11473a0e`), found as a sibling of the
  super-prose pass over chapter 47's "What Retry Cannot Judge". The
  shape here is a recipe, not a listing walkthrough: "`catch()` the
  failures that retrying cannot help, and convert each one to an
  ordinary value, as `screened()` does ... `retry()` counts any
  returned `Exception` as a failed attempt, so it retries the
  `NotInteresting` that `catch()` returns. Then apply `retry()` to
  what remains." The middle sentence says what happens under
  `catch()` with no conversion, the version the commit was written to
  warn against, and it stood unmarked between two steps of the
  version that works. -> "so without the conversion it retries the
  `NotInteresting` that `catch()` returns". A probe of
  `retry(three)(catch(NotInteresting)(research))` under the `WEATHER`
  feed confirms the claim: three fetches and a `RetryError` that
  holds three `NotInteresting` errors. A sentence that gives the
  reason for a step often describes the run without the step, so
  read each reason inside a recipe for which version it is true of.
  The paragraph was rewritten later that day (Bruce's "do the
  suggestions"). Both steps now come first ("write a function that
  catches the deterministic failures and converts each one ... Then
  apply `retry()` to that function"), and the framed reason follows
  them: "Without the conversion, `retry()` retries the
  `NotInteresting` that `catch()` returns, because it counts any
  returned `Exception` as a failed attempt."

**Home.** alternative (its own pass, `.claude/skills/alternative/SKILL.md`)
| ambiguity (catalog and Accrued shapes) |
`tools/positional_refs.py` `survey alternative` | this file.

### R58. A concessive "however" states the independence instead

**Test.** "however" followed by a quantity, degree, or manner word:
"however many `next()` calls that takes", "however large `n` gets",
"however the block finished", "However deeply the delegations nest".
The reader meets the contrastive adverb ("However, ...") far more
often, so a "however" after a comma or at a sentence start announces
a contrast, and only the next word says it is the quantifier "no
matter how". The clause is also R54's shape with "how" in place of
"which": a universal claim that the outcome is the same across every
count or manner. Repairs, in order of preference. Drop the clause
where the verb already says the thing holds still: "stays the same
however large `n` gets" is "stays the same as `n` grows", and "takes
O(log n) each time, however many times you repeat it" is "every
removal takes O(log n)". Name the range: "whether you then take 100
items or one", "whether it covers one byte of the buffer or all of
it", "slow or fast". State the independence: "at any depth of
delegation", "on a map of any size", "in every interleaving of the
tasks", "on every request". Name the options for the manner sense:
"whether the block completed or raised an exception", "under either
scheduling of the producers", "built by comprehension or by
`append()`". Or say what the universal amounts to in the listing:
"each cell goes to the first rat that reaches it", "every transition
into that state shares it". "no matter how many" is the fallback, and
still a universal.

**Keep when.** The contrastive adverb, "However," and ", however,", is
a different word and takes a comma; `tools/watch_words.py` skips a
"however" followed by a comma or a period. No keep of the concessive
sense yet: the 2026-11-08 sweep read all 39 sites in `Chapters/` and
`Solutions/` and rewrote every one, and the two generated exercise
quotes in `Solutions/` followed their chapters.

**Sightings.** 1 flag, promoted on Bruce's request to a book sweep the
same day (2026-11-08, "unclear usage of 'however'"): 39 sites, all
rewritten in session.
- `45_Effects--Generators` 2026-11-08, was Claude-written: "each
  `yield from` stays with its target until that generator finishes,
  however many `next()` calls that takes" -> "each `yield from` stays
  with its target, through every `next()` call, until that generator
  finishes"
- `45_Effects--Generators`: "However deeply the delegations nest, the
  program has one driver." -> "At any depth of delegation, the program
  has one driver."
- `03_Foundations--Containers`: "work that stays the same however
  large `n` gets" -> "work that stays the same as `n` grows"
- `15_Techniques--Context_Managers`: "Call the manager's `__exit__()`,
  however the block finished." -> "Call the manager's `__exit__()`,
  whether the block completed or raised an exception."
- `38_Patterns--Simulation`: "so each cell goes to one rat, however
  many reach it" -> "so each cell goes to the first rat that reaches
  it"
- `18_Techniques--Performance`: "A view's own size stays fixed however
  much of the buffer it covers" -> "A view's own size stays the same
  whether it covers one byte of the buffer or all of it" (the
  hold-constant "fixed" went with it)

**Home.** CLAUDE.md watch list (Tier 2, "however") | ambiguity
(catalog, "A connective with two senses", and Accrued shapes) |
`tools/watch_words.py` | this file.

### R59. "X is how Y" hides X's verb; write what X does

**Test.** A sentence whose subject names a thing (a call, a type, a
construct, a mechanism, or a nominalized action: "`close()`", "`Need`",
"Assignment", "The reflected call", "That release") and whose predicate
is "is how", "is where", "is when", or "is why" plus a clause. The
copula and the wh-word stand in for the verb that relates the thing to
the clause, so the sentence says the thing's role and leaves the
mechanism out: "`close()` is how a driver ends a generator early" says
that `close()` is involved and lets the reader supply the rest. Bruce
(2026-11-09, chapter 45): "I don't like the hand-waviness of 'is how'.
Is the mechanism, is the tool for, or something else that is more
precise." Repair: lead with the purpose and make the action the verb (R60), or
make the clause the main clause and put the thing in a phrase that
states its part ("To end a generator early, a driver calls `close()`"; "Most programs meet an exception group in a
`TaskGroup`"; "A new duplicate goes at `right`"), or give the thing its
own verb ("`E` is its failure type"; "An assignment makes a name local
to the function"; "Because the GIL is released during a wait, a thread
pool helps with I/O-bound work").

**Keep when.** The subject is an abstraction whose content the
wh-clause is: "the question is when a hint is worth the words", "The
difference is how many places you edit", "The cause is where the
factory searches", "What changes is where you define the operation".
There the clause is an embedded question and no verb is hidden. A
pronoun subject that points at the clause before ("That is why
`doubled_ok()` uses `for`", "which is why the run still prints a
message", "which is how `list[int]` works at runtime") is a connective,
read by the antecedents pass, and stays unless "so" says the same.

**Sightings.** 1 flag, promoted on Bruce's request to a book sweep the
same day (2026-11-09): 80 sites of "is/are how|where|when|why" in
`Chapters/` and `Solutions/`, 50 rewritten (three Opus agents by chapter
band, chapter 45 by hand), 30 kept. The keeps split by the two shapes
above: nine abstractions whose content the clause is, accepted into
the watch-words baseline, and the pronoun connectives, which the check
skips; two "which is where" sites stayed because "so" did not fit.
- `45_Effects--Generators` 2026-11-09, was Claude-written: "`close()`
  is how a driver ends a generator early." -> "To end a generator
  early, a driver calls `close()`." (R60's form)
- `46_Effects--Stateless`: "`Need` is how Stateless does dependency
  injection." -> "Stateless does dependency injection with `Need`.";
  "`E` is how it can fail." -> "`E` is its failure type."
- `19_Techniques--Concurrency`: "`TaskGroup` is where most programs
  meet an exception group" -> "Most programs meet an exception group
  in a `TaskGroup`"; "A thread waiting on I/O releases the GIL. That
  release is why a thread pool helps with I/O-bound work." -> "A
  thread waiting on I/O releases the GIL, so a thread pool helps with
  I/O-bound work."
- `32_Patterns--Multiple_Dispatching`: "The reflected call is how a
  type written decades after `int` can sit to the right of an `int` in
  a sum." -> "The reflected call lets a type written decades after
  `int` sit to the right of an `int` in a sum."
- `Solutions/40_Functional--Foundations`: "Assignment is how Python
  decides a name is local." -> "Python decides that a name is local
  when the function body assigns it."
- `Solutions/18_Techniques--Performance`: "`right` is where a new
  duplicate goes, after the existing ones, and it is the wrong index
  to read." -> "A new duplicate goes at `right`, after the existing
  ones, but `right` is the wrong index to read."
- Twenty-two "which is why" or "That <noun> is why" connectives became
  "so" across the book, where "so" read the same.

**Home.** CLAUDE.md watch list (Tier 2, "is how") | literal (Accrued
patterns) | `tools/watch_words.py` | this file.

### R60. Lead with the purpose; make the action the verb

**Test.** The main verb names an outcome, and a "by <gerund>" phrase
names the action the subject takes to reach it: "A driver ends a
generator early by calling `close()`". The action is the one event
the reader can picture and the outcome is its purpose, yet the
sentence subordinates the action into a gerund, states the outcome as
the verb, and opens on the actor. Bruce's rewrite (2026-11-09, chapter
45): "To end a generator early, a driver calls `close()`". "Notice
that mine is more active and it also starts with the most important
thing (ending a generator early rather than 'a driver')." Repair: open
with the purpose as an infinitive and make the action the main clause:
"To end a generator early, a driver calls `close()`"; "To isolate a
database, a test passes a fake"; "To skip a value, the loop
continues". For a mechanism as subject, where a purpose does not fit,
give it the action as its verb and the outcome as a result clause:
"`@cache` stores each result, so a repeated call returns at once".
R59's first repair follows this rule.

**Keep when.** The "by" phrase names an instrument, a criterion, or an
agent rather than an action the subject takes ("sorts the list by
key", "finds the item by index", "is built by the decorator"). The
outcome is the sentence's news and the next sentence builds on it, so
the method is incidental. The sentence narrates a run on the page
("the test caught it by asserting on stdout") rather than a standing
method.

**Sightings.** 1, promoted at Bruce's call (2026-11-09), then a book
sweep the same day: 190 "by <gerund>" sites in `Chapters/` and
`Solutions/`, 64 rewritten (three Opus agents by chapter band, chapter
45 by hand), 126 kept. The keeps, by the agents' labels: a mechanism's
manner ("CPython frees most objects by counting references",
"`supply()` resolves at runtime by scanning its arguments"), an
instrument or criterion ("check by reading", "sorts by key"), the
outcome as the news the next sentence builds on, a narrated run,
exercise statements, and the sequence idioms ("opens by", "ends by",
"starts by").
- `45_Effects--Generators` 2026-11-09, Bruce's hand on a Claude
  rewrite: "A driver ends a generator early by calling `close()`."
  -> "To end a generator early, a driver calls `close()`."
- `11_Techniques--Testing`: "Run the test suite by typing `pytest` in
  the project directory." -> "To run the test suite, type `pytest`
  in the project directory."
- `19_Techniques--Concurrency`: "The programmer minimizes context
  switches by choosing where the code yields control." -> "To
  minimize context switches, the programmer chooses where the code
  yields control."
- `38_Patterns--Simulation`: "`landing()` decides whether a door is
  passable by testing the occupant's type with `isinstance()`." ->
  "To decide whether a door is passable, `landing()` tests the
  occupant's type with `isinstance()`."
- `29_Patterns--Changing_the_Interface`: "An adapter implements `f()`
  by calling `g()` and `h()`." -> "To implement `f()`, an adapter
  calls `g()` and `h()`."
- `12_Techniques--Data_Classes_as_Types`, a hazard keeps a gerund
  subject: "A caller can skip the check by calling the type instead
  of the factory:" -> "Calling the type instead of the factory skips
  the check:"
- `20_Patterns--Rethinking_Objects`, the purpose reads better last:
  "Java encouraged reusing code by inheriting implementation." ->
  "Java encouraged inheriting implementation to reuse code."
- `33_Patterns--Visitor` 2026-11-28 (the reading-level pass on
  chapters 25 and 33), a gerund subject twelve words long: "Printing
  the qualified name of the method to which each dispatch resolves
  makes both dispatches visible:" -> "To make both dispatches
  visible, you can print the qualified name of the method to which
  each dispatch resolves:". The agent's form had "the next listing
  prints", which points at the listing by position (R31), so the
  session gave the action to the reader.

**Home.** CLAUDE.md (dedicated bullet after "X is how Y") | activate
(Accrued patterns) | this file.

### R61. A causative demotes the actor; put the actor in the subject

**Test.** A causative verb (requires, lets, allows, makes, forces,
enables, causes, permits, needs, gets) whose object is the thing that
acts and whose infinitive is the real event: "`close()` requires the
generator to finish", "the decorator lets the caller skip the check",
"`slots=True` makes `dataclass()` build a new class". The sentence is
active in form, but the actor sits in object position and its action
hangs off it as an infinitive, so the reader builds the causer's
clause first and meets the event second. Bruce (2026-11-09, on
chapter 45's heading "`close()` Requires the Generator to Finish"):
"see how passive that is? Maybe something like: '`close()`: the
generator must finish'." Repair: make the actor the subject with its
own verb or modal, and attach the causer as a condition, a phrase, or
a colon lead-in: "`close()`: the generator must finish"; "the caller
can skip the check"; "under `slots=True`, `dataclass()` builds a new
class"; "when the exception arrives, the driver stops".

**Keep when.** The causer is the claim and the actor is incidental
("`@record` makes every field read-only" has an adjective complement
and no demoted actor). A passive causative ("is required to") is the
passive rule's. "need" with a noun object and no event ("needs a
lock"). A causative whose object is not an agent and whose infinitive
is the point ("lets the type checker see the mismatch" names what the
checker does; test whether "the type checker sees the mismatch" with
the causer as a phrase reads better, and keep when it does not).
`tip sentence-shapes ARGS=--survey` lists the shape as `[CAUS]`, a
survey rule, since the parse cannot tell a demoted actor from an
incidental object.

**Sightings.** 2 flags, promoted at Bruce's call (2026-11-09), then a
book sweep the same day over the `[CAUS]` list: 308 sites, 112
rewritten (four Opus agents by chapter band, chapter 45 by hand), 196
kept. The keeps, by the agents' labels: a stative complement ("makes
instances unhashable", "depend on the schedule"), a causer that is the
claim with the type checker or Python as the object ("`@final` makes
the type checker report a subclass", a gerund edit that makes `ty`
report), an imperative or a step label ("Let the type checker infer
the rest"), a title, "need" or "want" with a purpose infinitive, an
exercise statement, and "make" as a light verb ("makes the same
calls"). Rewrites that worked: a condition or phrase for the causer
("Under `slots=True`, `dataclass()` builds a new class"; "With a
closure, a function carries state"), a modal for the actor ("Callers
must pass the fields after `KW_ONLY` by keyword"), the event as the
verb ("`throw(exc)` raises `exc` at the `yield`"), and a split where
the causative joined two claims ("gives each cast a narrator. Each
cast chooses its actors.").
- `45_Effects--Generators` 2026-11-09, heading, was Claude-written:
  "`close()` Requires the Generator to Finish" -> "`close()`: The
  Generator Must Finish"
- `45_Effects--Generators` 2026-11-09, same section, was Claude-written
  (Bruce: "weird and passive, the passivity makes it more complicated"):
  "A generator written for others to drive therefore lets
  `GeneratorExit` end it." -> "A generator for a driver must therefore
  finish when `GeneratorExit` arrives: it cleans up and returns."
- A second read the same day, before the 197 hits then standing were
  recorded as judged in the survey baseline (two Opus agents by
  chapter band, the session sampling their keeps and deciding their
  close calls), rewrote one more and kept 196.
  `26_Patterns--Factory`, a section title as the causer, where "the
  causer is the claim" cannot hold: "[Explicit Registration with a
  Protocol] makes the checker report a class that lacks `draw()` at
  the line that registers it." -> "In [Explicit Registration with a
  Protocol], the checker reports a class that lacks `draw()` at the
  line that registers it." Kept after a close look: a body that
  chooses to step aside ("It can handle the exception and yield
  again, clean up, or let the exception end the generator:", chapter
  45), a run of settings each stated first ("`random.seed(42)` makes
  the hand-written loop draw the same strings"), and the type
  checker's enforcement as the claim ("The type checker makes a
  caller tell the two apart").

**Home.** activate (Accrued patterns) | `tools/sentence_shapes.py`
(`[CAUS]`, with its read keeps in
`tools/data/sentence_shapes_survey_baseline.txt`) | this file.

### R62. Code does not "draw" an exception or a diagnostic; its actor raises or reports it

**Test.** "draws" (draw, drew, drawn) whose object is an exception, a
diagnostic name, or a noun for one (a diagnostic, a finding, a type
error, a warning): "A `yield` inside a `finally` clause draws the same
`RuntimeError`", "passing it draws `invalid-argument-type`", "`fetch()`
draws a finding". Bruce (2026-11-09, chapter 45): "'draws' is confusing
-- produces?" Three faults sit in the one word. It is a figure: "draw"
here means "attract", as in "draw criticism", while the reader's first
sense is "sketch", and the book has about 400 literal sites of that
sense (`draw()` on the shapes of chapters 08, 26, 32, and 36). It makes
the offending code the subject and leaves the actor out: a `yield`
raises no `RuntimeError`, `close()` does, and an assignment reports
nothing, the type checker does (R55). And it replaces the verb the book
has taught for the event: an exception is raised, a diagnostic is
reported. A different verb makes the reader ask whether a different
event is meant. Repair: name the actor and give it the taught verb,
with the offending code as a condition, a place, or a gerund subject of
its own clause: "If a generator yields inside a `finally` clause,
`close()` raises a `RuntimeError` with the message shown for `stubborn()`"; "so the type checker reports
`invalid-argument-type` when you pass it"; "the type checker reports
`invalid-assignment` on that line". "Produces" is not the repair. It
keeps the wrong subject, and in a chapter about generators a `yield`
that "produces" a `RuntimeError` reads as yielding one. Where the code
is the natural subject and the actor is obvious, "is" plus the
diagnostic works: "A call that leaves out `width` is a
`missing-argument` error".

**Keep when.** The literal sense: a shape draws, a method draws a
line, a figure is drawn. "Draws on" meaning uses. The idioms "draws a
distinction", "draws a conclusion", and "draws the line", which the
literal pass judges by its own test and which carry no hidden actor.
None seen yet for the flagged sense.

**Sightings.** 1 flag, made a rule at Bruce's call (2026-11-09), then
a book sweep the same day (six Opus agents by chapter band, brief in
`build/same-draws-2026-11-09/`, chapter 45 by hand): about 30 sites
rewritten in 22 files, nearly all a type-checker diagnostic, and no
figurative site kept. Six literal hits the scan matches ("draws `n`
random pairs", "To draw the `Room`", "draws from `SHAPES`") are in the
watch-words baseline. The forms that worked: "the type checker reports
X" with the code as an "If you" condition or a "when" clause, "is an X
error" where the call is the natural subject, and `ty` kept where the
sentence or the one before names it. A "Done when" criterion takes the
"If you" form.
- `08_Foundations--Static_Types`: "A call that leaves out `width`
  draws `missing-argument`." -> "A call that leaves out `width` is a
  `missing-argument` error."
- `Solutions/30_Patterns--Observer`: "Making that change in the first
  version draws `invalid-argument-type` at `t.attach()`." -> "If you
  make that change in the first version, the type checker reports
  `invalid-argument-type` at `t.attach()`."
- `B_An_Effect_Checker`: "so `fetch()` draws a finding." -> "so the
  checker reports a finding for `fetch()`."
- `45_Effects--Generators` 2026-11-09, was Claude-written: "A `yield`
  inside a `finally` clause draws the same `RuntimeError`, `generator
  ignored GeneratorExit`." -> "If a generator yields inside a
  `finally` clause, `close()` raises a `RuntimeError` with the message
  shown for `stubborn()`, `generator ignored GeneratorExit`."

**Home.** CLAUDE.md watch list (Tier 2, "draws") | literal (Accrued
patterns) | `tools/watch_words.py` | this file.

### R63. "The same X" has a second term the reader can name

**Test.** At each "the same X", ask "same as what?" and answer as a
reader who has this sentence, the sentence before it, and the adjacent
listing. "Same" is a comparison, and the reader goes looking for its
second term. The sentence fails when the search has more than one
result or none: (1) two candidates fit, since the page holds two
errors, two listings, two calls, or two classes; (2) the second term is
more than a sentence or an adjacent listing away; (3) a phrase after
the noun, an appositive, a quoted message, or a code span, reads as the
second term and is not; (4) the sentence opens a paragraph or follows a
listing that has several X; (5) nothing is compared, C55's shape, where
"same" is a pointer; (6) the noun after "same" was never introduced
("the same separation", "the same hazard", "the same machinery"), so
the reader has no first term to match; (7) the two things are not the
same. "Same" is a claim, so check it against the listing: "the same
`Queue`" beside a listing that uses a `PriorityQueue`, "the same guard"
where the two tests differ, "small in the same way" as a thing that is
absent. Bruce (2026-11-09, chapter 45, on "raises the
same `RuntimeError`, `generator ignored GeneratorExit`"): "same as
what". Repair: name the second term with words the passage has ("the
message shown for `stubborn()`", "the `TypeError` that `parse()`
raised", "as in `registry.py`", "as `bump()` does"), or, where identity
is not the claim, write the pointer ("that", "its", "the"). Where the
thing is no longer than the pointer, write the thing ("with
`metaclass=Singleton`", "the block's `ValueError`", "raises
`Tripwire`"). Where the second term is the sentence's own "each" or
"every", put it before an appositive ("makes the same call on each
element, `element.accept(visitor)`").

**Keep when.** The second term is in the sentence ("the same X as Y",
"both use the same X", "the same X in both"). It is the one candidate
in the previous sentence or the adjacent listing. The idioms ("the same
way" after the way is described, "at the same time", "stays the same").
Identity against a possible copy ("returns the same `cls` it
received"), and an unchanged input against a changed output ("the same
command now reports:"). Exercise statements and quoted diagnostics.

**Sightings.** 1 flag, made a rule at Bruce's call (2026-11-09), with
C55's sightings as shape 5. The book sweep the same day (six Opus
agents by chapter band, brief in `build/same-draws-2026-11-09/`) read
all 1,370 "same" sites and rewrote about 30, one in 45. By shape: a
second term in another section or several sentences back (the most
common), two candidates on the page, an appositive posing as the term,
and nothing compared. The keeps: a term in the sentence, one adjacent
candidate, and the idioms. The agents listed 42 close-call keeps, and
Bruce had the session answer "same as what?" on each (the Same Keeps
page, 2026-11-09, the answers recorded on its cards): 22 rewritten, 19
kept, and one gone with its sentence. That read found shapes 6 and 7.
The 19 keeps: the term in the sentence or in the sentence before, a
count that identifies the set ("the same four lines", "the same 36
answers"), "same" set against a stated difference ("runs the same
search with inputs it chooses"), and "the same way" straight after the
way. Test 6 became the `[SAME+NEW]` survey rule in
`tools/sentence_shapes.py` the same day (a "same" whose noun has no
cognate in the 30 source lines above). Its first book-wide run had
117 hits, and the session's read rewrote 20. Most were a second noun
for a thing the passage had named one sentence earlier, so the repair
was the passage's noun; three were untrue or stated their term only
afterward. The 96 keeps are a summary noun for the sentence before
("Gradual typing faced the same problem", "uses the same technique")
and "same" set against a stated difference ("the same answer by a
different algorithm"). They are the first entries of the rule's own
baseline, `tools/data/sentence_shapes_survey_baseline.txt`, so the
survey prints only a hit not yet judged. `[SAME]` joined that
baseline the same day, after the session reread its 143 standing hits
with their passages: 139 kept, 4 rewritten (the four sightings marked
"reread" below). Three were test 6 where `[SAME+NEW]` is quiet by
design, a command and a cognate in another sense inside its 30 lines,
so the read still applies test 6 by hand. One was test 7.
- `44_Effects--Effect_Management`, one sentence after "this design":
  "Flix expresses the same model with different notation." -> "the
  same design"
- `36_Patterns--Memento`, a role for a named thing (R52): "the same
  generic caretaker holds mementos of the mutable `Sketch`" ->
  "`History` holds mementos of the mutable `Sketch`"
- `43_Functional--Confidence`, the section's own term: "The same
  substitution serves your reasoning" -> "Referential transparency
  serves your reasoning"
- `42_Functional--Error_Handling`, untrue, since the lead-in two
  sentences later says "both limits": "The caller's side has the same
  limit." -> "The caller's side has a limit too."
- `Solutions/47_Effects--Stateless_in_Practice`, a term stated only
  afterward: "Exercise 2 draws the same distinction from the other
  side." moved below the two sentences that state the distinction, as
  "Exercise 2 draws that distinction from the other side."
- `Solutions/19_Techniques--Concurrency`, a figure on a new noun:
  "`InterpreterPoolExecutor` wins the same benchmark" -> "With
  `InterpreterPoolExecutor` that comparison is `True`"
- `02_Foundations--Tour`, a noun never introduced: "`safe()` uses the
  same separation to check each value." -> "`safe()` checks each value
  while it is still separate from the literal text."
- `19_Techniques--Concurrency`, not the same thing (the listing uses a
  `PriorityQueue`): "uses the same `Queue` as a throttle" -> "uses a
  `Queue`'s blocking `get()` as a throttle"
- `47_Effects--Stateless_in_Practice`, a comparison that does not hold:
  "The operator set is small in the same way." -> "The operator set is
  small."
- `Solutions/17_Techniques--Metaprogramming`, the thing is shorter than
  the pointer: "with the same `metaclass=` argument" -> "with
  `metaclass=Singleton`"
- `33_Patterns--Visitor`, "each" before the appositive: "makes the
  same call, `element.accept(visitor)`, on each element" -> "makes the
  same call on each element, `element.accept(visitor)`"
- `Solutions/11_Techniques--Testing`, a term stated only afterward:
  "Exercise 4 draws the same lesson from the environment variable." ->
  "In exercise 4, the patched test depends on the name of an
  environment variable."
- `24_Patterns--Template_Method`, three `TypeError`s in the listing:
  "raises the same `TypeError`." -> "raises a `TypeError` with the
  message shown for `Hijack`, `overrides a @final method`."
- `Solutions/47_Effects--Stateless_in_Practice`, two traces: "prints
  the same trace" -> "prints the `short` trace"
- `Solutions/44_Effects--Effect_Management`, nothing compared: "The
  same value always passes `validate()`" -> "A value of 1 or more
  always passes `validate()`"
- `Solutions/18_Techniques--Performance`, two readings (equal times,
  or the work counted again): "Every caller on the path accumulates
  the same time." -> "Every caller on the path counts that work
  again."
- `41_Functional--Toolkits`, a section opener: "The same dispatch,
  written as a method" -> "The same dispatch as `singledispatch()`,
  written as a method"
- `45_Effects--Generators` 2026-11-09, was Claude-written: "`close()`
  raises the same `RuntimeError`, `generator ignored GeneratorExit`."
  -> "`close()` raises a `RuntimeError` with the message shown for
  `stubborn()`, `generator ignored GeneratorExit`."
- `15_Techniques--Context_Managers` (reread), a noun the chapter had
  used once, as a verb, 650 lines up, one sentence after "one setup,
  one teardown": "Add `ContextDecorator` only when the same bracket
  should also wrap whole functions." -> "the same setup and teardown"
- `21_Patterns--Design_Patterns` (reread), a noun for what the passage
  said with a verb ("It describes what a caller needs"), under an
  unrelated "Declaring that a design": "[Stateless] moves the same
  declaration into a function's signature" -> "moves that description
  into a function's signature"
- `29_Patterns--Changing_the_Interface` (reread), a nominalization
  under a quoted "Liskov Substitution Principle": "[*Surrogate*] makes
  the same substitution for a proxy's implementation." -> "does the
  same for a proxy's implementation."
- `Solutions/32_Patterns--Multiple_Dispatching` (reread), not the
  same thing: "The weapon ranking is a cycle. ... The same cycle
  appears at the group level." -> "A second cycle appears at the
  group level."
- `45_Effects--Generators` 2026-11-15 (`1ecfa4c4`), test 7 over a
  list, was Claude-written, Bruce: "verify the Dart and PHP claim and
  fix it": "PHP and Dart follow the same design, with delegation as
  `yield from` and `yield*`." -> "PHP's `Generator` has `send()` and
  `throw()`, with `yield from` for delegation. A Dart generator
  produces values in one direction, through an `Iterator` that has
  `moveNext()` and `current`, and delegates with `yield*`." "The same
  design" was JavaScript's, with `send()`, `throw()`, and `close()`,
  and it holds for PHP alone. A Dart generator has no send channel
  (the PHP manual's `Generator` and the Dart API's `Iterator`, read
  that day). Bruce had just added "respectively" by hand to pair the
  two languages with the two keywords. Writing a sentence for each
  language put each claim beside its reference. "The same X" said of
  several things is one claim for each of them: check every member,
  and give a member that differs a sentence of its own.
- `47_Effects--Stateless_in_Practice` 2026-12-12, a second term two
  listings up, found in the super-prose pass Bruce asked for over
  "`repeat()` and `memoize()`" (the reading is Claude's): "The same
  schedule that governed three attempts now governs three repetitions
  of `save_user()`, and the tuple holds every result in order." ->
  "Under the schedule that limits `retry()` to three attempts,
  `repeat()` calls `save_user()` three times. The tuple holds every
  result in order." Three listings define `three` with one
  expression, and two walkthroughs above say "three attempts",
  `retrying.py`'s and `retry_screened.py`'s (C115, sighting 2). The
  repair names the schedule by what it does to `retry()`, which is
  true in each of those listings, and gives each function its own
  verb, so the sentence points at no run. "Governed" was a past for a
  run on the page, and "governs" was a figure for the count that the
  schedule sets.

**Home.** CLAUDE.md (the "same" bullet) | ambiguity (the comparison
entry and Accrued shapes) | `[SAME]` (shape 5) and `[SAME+NEW]`
(shape 6), with a shared baseline of judged keeps, in
`tools/sentence_shapes.py` | this file.

### R64. "Can" where the sentence reports what happens is the plain present

**Test.** A modal "can" on a verb whose subject is a thing, in a
sentence that reports what that thing does in the case on the page:
the test the next sentence shows catching the failure, the handler the
run shows reaching the state. The reader takes "can" as possibility, so
the modal hedges a fact. Write the plain present: "A test can catch the
broken contract" is "A test catches the broken contract". Ask: is the
sentence about whether the thing is able to, or about what it does
here? The same holds where the passage has stated the behavior as a
fact ("it stops when it has enough values") and a later sentence
restates it with "can". The style guide's "can" bullet keeps "can"
for a standing capability, and this rule is its other half.

**Keep when.** The capability is the claim ("a `set` can hold any
hashable object", "`survey()` can delegate to either"); the subject is
a person and the "can" is a choice or a permission ("you can skim");
a condition sits on the page ("if you remove the guard, a subclass can
take the slots back"); the modal is negated ("cannot").

**Sightings.** 2 chapters, with a book sweep between them. Promoted by
Bruce 2026-11-14 on the second chapter; was C49. The first, Bruce
2026-10-30 on `20_Patterns--Rethinking_Objects`:
"A test can catch the broken contract." (my rewrite of "No tool catches
the broken contract, but a test can.") -> "A test catches the broken
contract." Bruce: "note that this could be 'catches' rather than 'can
catch'. What kind of rule can you create to discover and fix things like
this." `[CAN]` in `tip sentence-shapes ARGS=--survey` lists the
candidates since that day (`can_event()` in `tools/sentence_shapes.py`):
a main-clause "can" on a lexical verb, a thing as subject, no negation,
no "also"/"still"/"even"/"always", and no condition or option word in
the sentence. The book has about 800 prose lines with "can"; the rule
is a survey because the parse cannot tell a capability stated as a fact
from a hedged event.
- Book sweep 2026-10-30, the same day: 23 Opus agents read the 298
  `[CAN]` hits (one to three chapters each, with their Solutions files)
  and rewrote 21, keeping 277. The rewrites all had the chapter 20
  shape, a generic or definite subject followed by the listing that
  shows the event: "A test can check the model with no window" ->
  "checks" (38, `test_robot.py` below it), "A decorator can capture
  that pattern" -> "captures" (42, `@safe` follows), "a test can bind
  to `Recorder`" -> "binds" (46, `test_greeter.py` follows), "`yield
  from` can take over that job:" -> "takes over" (45, lead-in to
  `yield_from_nested.py`), "so the listing can print `f.closed`" ->
  "prints" (04). The keeps, by the agents' labels: a hazard or race
  ("can fail", "can each run the constructor"), what a construct
  permits in general ("a comprehension can use `:=`"), one option
  among several ("A `__getattr__()` proxy can annotate it `Service`"),
  a contrast with an inability ("can build the registry, but it stops
  at direct subclasses"), a purpose clause ("so the listing can show
  the runtime failure"), and an exercise or hint. The agents'
  closest calls were sentences true of the listing but phrased as the
  reason the design works ("Because the machine is deterministic, a
  test can drive it"); they kept those. Bruce read every close call
  in `build/can-2026-10-30/LEFTOVERS.md` the same day and kept them
  all, so a "can" that gives the reason a design works, with the
  listing as its evidence, is a keep, as is a "can" paired with a
  "cannot" or set against a sibling option. Yield 7%, so the shape
  is rare in this book; the rule stays a survey for new drafts.
- Reread 2026-11-09, before the hits were recorded as judged in the
  survey baseline: two Opus agents read the 278 hits then standing
  (259 of them sentences the first sweep had read, 19 written since)
  and rewrote none; the session read the 19 new ones and a
  one-in-eight sample of the rest. A lead-in keeps its "can" when its
  subject is generic ("A generator can wrap an iterator and check
  each item, in fewer lines:", where the plain present would say that
  every generator does) or when it sets one design beside a sibling
  ("`slope()` can catch `ZeroDivisionError` ... instead of
  introducing a new type:"). The first sweep's rewrites had a
  specific subject and no sibling ("`yield from` can take over that
  job:").
- `45_Effects--Generators` 2026-11-14, was Claude-written an hour
  before, Bruce's hand: "The producer computes a value each time the
  consumer's loop asks for one, so the consumer can stop when it has
  enough values, whether or not the producer has more." -> "The
  producer computes a value only when the consumer loop asks for one.
  The consumer stops when it has enough values, whether or not the
  producer has more." The section's second paragraph says the
  consumer "stops when it has enough values", and "can" turned that
  statement into an option. The second chapter, after chapter 20.
  (The sentence was cut later that day, when each consumer in the
  section's listings gained a `break` that shows it.)

**Home.** CLAUDE.md (global, the "can"/"could" bullet);
`tools/sentence_shapes.py` (`[CAN]`, with its read keeps in
`tools/data/sentence_shapes_survey_baseline.txt` since 2026-11-09);
the `activate` skill's Accrued patterns; this file.

### R65. Join the two sides of a contrast with "whereas" or "while", and give them subjects of one kind

**Test.** Two adjacent sentences, or two halves of a semicolon, with
the same frame and opposite predicates and no connective ("A factory
takes information telling it what to build. A generator object does the
opposite:"; "In `registry.py` the table holds classes. In
`prototype_registry.py` the table holds instances."). Join them:
"Whereas a factory ..., a generator object does the opposite:"; "that
table holds classes ..., while `prototype_registry.py`'s holds
instances". The two sides take subjects of one kind, two things or
two roles: "a suspended generator keeps ..., whereas an ordinary
function discards ...", where the earlier second side had the
contrasted thing in a possessive ("Python discards a function's
stack frame"). A clause that stands between the two sides moves
after them or goes. R67's substitution test finds the same
sentences from the other direction: an "and" where "whereas" fits
is a contrast.

**Keep when.** The two sentences are a deliberate two-beat ("Failures
never vanish. They only relocate."). No sighting yet has two sides
that each carry a modifier of their own. R51 (one picture per clause)
would keep those as two sentences with parallel subjects; that is
Claude's reading, 2026-11-15, until a sighting decides it.

**Sightings.** 4 (additive), 2 chapters. Promoted by Bruce 2026-11-15
on the second chapter (his "do the suggestions", the first of which
was this promotion); was C10. The first three are
`26_Patterns--Factory`, was Claude-written:
- 2026-08-31: "Where" in `40323f50`, corrected to "Whereas" in
  `d6144479`
- 2026-08-31 (`2b18eed8`): "Compare `spawn()` with `make()` in
  `registry.py`. In `registry.py` the table holds classes and calls a
  constructor. In `prototype_registry.py` the table holds instances and
  copies them." -> "Compare `spawn()` with `make()` in `registry.py`:
  that table holds classes and calls a constructor, while
  `prototype_registry.py`'s holds instances and copies them."
- 2026-09-12 (`a9731125`): "A closed set of names suits `Literal`; an
  open set, growing by subclassing, does not:" -> "A closed set of names
  suits `Literal`, while an open set does not:"
- `45_Effects--Generators` 2026-11-15 (`8c183f7f`), Bruce's hand, the
  second chapter: "The useful part is that a suspended generator keeps
  its execution frame alive, and a later call resumes it. Python
  discards a function's stack frame when the function returns." ->
  "The useful part is that a suspended generator keeps its execution
  frame alive, whereas an ordinary function discards its stack frame
  when the function returns." His edit made two changes beyond the
  connective. The second side took a subject of the first side's kind:
  "an ordinary function discards", where "Python discards a function's
  stack frame" had the contrasted thing in a possessive (C80 asks the
  same of a contrast's two sentences). And the clause that stood
  between the sides, "and a later call resumes it", went. The
  paragraph's last sentence says it: "Resuming the generator links
  that frame back into the call stack."

**Home.** cohesion (Accrued patterns) | super-prose (pass 4) | this
file.

### R66. A count of items named somewhere else names the items where the count appears

**Test.** A sentence says "one X and another", "of the two", "the three
channels", or "three things" and names the items only in a later
sentence, far above, or not at all, so the reader has to find them.
Name them in the same sentence, or introduce them with a colon. Where
the sentence sets the items beside something the reader must match
them against, a type's parameters or a listing's lines, the names
stand in that order.

**Keep when.** The count introduces the items in the same sentence, as
"gives up three things that ... keeps:" does.

**Sightings.** 3, 2 chapters. Promoted by Bruce 2026-11-15 on the
second chapter (his "do the suggestions"); was C33. The first two are
`30_Patterns--Observer`, 2026-10-11:
- Bruce: "vague". "*Observer* removes one coupling and keeps another."
  -> "*Observer* decouples the thermometer from its responders and
  leaves the responders coupled to the thermometer."
- "Of the two additions, only the telling moves out" -> the sentence
  names the two additions, the comparison and the announcement, and
  which one moves
- `45_Effects--Generators` 2026-11-15 (`46841ec0`), was Claude-written,
  the second chapter, from the antecedents pass Bruce asked for on The
  Suspended Frame: "TypeScript types the three channels as
  `Generator<T, TReturn, TNext>`." -> "TypeScript types the yielded,
  returned, and sent values as `Generator<T, TReturn, TNext>`." The
  chapter names its three channels 2,300 lines above, as yield, send,
  and return. The type beside the count lists them in another order,
  so the reader had to recall the three items and then match each one
  to a parameter. The names now stand in the order of the parameters
  beside them.
- `46_Effects--Stateless` 2026-11-16, was Claude-written, Bruce on
  "An Effect yields both kinds of value": "weird". The two kinds were
  the Abilities and the failures of the sentence before, which had
  called neither one a value, so "both kinds of value" counted items
  under a noun the passage had not given them. -> "An Effect yields
  an Ability to ask for what it needs, and it yields an exception to
  report a failure." Each item is named with what the yield is for,
  and the sentence that names the two channels follows as its own
  sentence, with the "so" that joined them gone.
- `46_Effects--Stateless` 2026-11-17 (`4a441c90`), Bruce's hand:
  "Some of the examples in these two chapters derive from that book."
  -> "in this chapter and the next".
- `47_Effects--Stateless_in_Practice`, the same commit: "establishes
  the two channels an `Effect[A, E, R]` carries" -> "names two
  channels in an `Effect[A, E, R]`: the Ability channel in `A` and
  the error channel in `E`". The count stood beside a type with three
  parameters (R75, sighting 2).
- `46_Effects--Stateless` 2026-11-18, the super-prose pass, was
  Claude-written: "The substitution poses two questions, one for the
  type checker and one for the runtime check." -> "The substitution
  must satisfy two checks, one by the type checker and one at
  runtime." The sentence counted two questions and stated neither.
  It named who answers each. A later sentence then pointed at "the
  runtime question", and it was cut.
- The same pass: "A full EMS does [three things], and the second is
  to separate each Effect's interface from its implementation." ->
  "A full EMS [separates each Effect's interface from its
  implementation]." A count of three with one member named, and the
  link on the count. The link now sits on the member (R16).
- `44_Effects--Effect_Management` 2026-11-19 (`86e668db`), Bruce's
  hand, a count standing as a noun: "None of the three makes the
  failure disappear." -> "None of the three approaches makes ...";
  "The three differ in how many functions" -> "The three approaches
  differ in". The paragraph above had said "All three approaches",
  one paragraph up. A bare "the three" as a subject takes its noun
  again in each paragraph that uses it.
- `22_Patterns--Iterators` 2026-12-17, was Claude-written, Bruce's
  wording: "A generator is an iterator, and Python supplies both
  methods." -> "supplies both `__iter__()` and `__next__()`." The
  paragraph's first sentence names the two methods, and the three
  sentences between define a generator function and a generator. A
  grep of both trees for "both", "either", "neither", or "the two"
  before a noun such as "methods" or "calls" lists about 110 other
  lines. Eight were read in context, and each has its items in the
  listing or the sentences beside it.

**Home.** antecedents (Accrued patterns, the unnamed-items bullet) |
super-prose (pass 5) | this file; a cousin of R9 (name the concrete
thing).

### R67. An "and" joining two clauses with different subjects, where neither explains the other, becomes two sentences

**Test.** A main-clause "and" whose two clauses have different subjects,
and the second is neither a consequence of the first (then it takes
"so") nor a parallel action by the same actor. `tools/sentence_shapes.py`
lists the wider shape under `ARGS=--survey` as `[AND]`, and its
calibration found the author's own rewrites fire it, so this is the
narrower case: the two clauses are about different things. A
`/bruce-edit-apply` sweep reads the `[AND]` list with this test and
never splits a sentence on the list alone.

**Keep when.** Two actions by one actor ("reads the file and prints
it"); a consequence, which takes "so"; a deliberate pairing of two
parallel facts ("X is young, and Y is demanding").

**Sightings.** 7, 5 chapters. Promoted by Bruce 2026-11-15 (his "do
the suggestions"); was C42. The global CLAUDE.md bullet and the
straighten pass had the rule in force before that, and the promotion
adds it to `/bruce-edit-apply`. The first two were approved as P6 on
the chapter 44 page, 2026-10-21:
- `44_Effects--Effect_Management` 2026-10-21 (the edit-start-44 pass, approved on the fault-review page):
  "Calling `greet()` builds a coroutine object, a description of work,
  and `ran` stays empty." -> "... a description of work. The body waits,
  so `ran` is still `[]`."
- "Effect tracking will look obvious in hindsight, and future
  programmers will regard ..." -> two sentences
- `31_Patterns--State_Machines` 2026-10-15, the pair that the global
  CLAUDE.md bullet ("Split an 'and' that joins two clauses with
  different subjects") and the straighten skill's Accrued patterns
  both cite, recorded there at the time and not listed here until
  now: "`action` defaults to a function that does nothing, and a state
  with more to do supplies an `action` as the third constructor
  argument" -> two sentences.
- `45_Effects--Generators` 2026-11-15 (`4944b211`), was Claude-written,
  Bruce: 'is "it" the helper or the generator': "The helper is still a
  generator, and the generator that calls it delegates to it." -> "The
  helper is still a generator. The calling generator delegates to the
  helper." The first clause is about the helper and the second about
  its caller, and the second clause's two pronouns had both nouns as
  candidates (R12). The split gave the second clause a subject
  position for "The calling generator" and room for the noun.
- Reading-level pass 2026-11-28, two, each approved on the
  Reading-Level Rewrites page:
  - `44_Effects--Effect_Management`: "..., so the library encodes
    Effect information into the return type of every function, and
    the compiler's ordinary type checking tracks it from there." ->
    "... of every function. The compiler's ordinary type checking
    tracks that information from there."
  - `47_Effects--Stateless_in_Practice`: "You can skip the accessor
    and write `yield from Ask(...)` inside `greet()`, and both the
    program and the type checker still work, because ..." -> "...
    inside `greet()`. Both the program and the type checker still
    work, because ...". The subject changes from "you" to the program
    and the type checker, and a reason hangs on the second clause.
- `25_Patterns--Surrogate` 2026-11-28 (the reading-level pass on
  chapters 25 and 33): "When other people write the implementations,
  that base states which methods an implementation must supply, and
  Python refuses to construct one that lacks any of them." -> "...
  must supply. Python refuses to construct an implementation that
  lacks any of them." The split also gave "one" its noun (R12).

**Home.** CLAUDE.md (global, the "and" bullet) | straighten (Accrued
patterns) | `[AND]` and `[AND+REL]` in `tools/sentence_shapes.py` |
this file.

### R68. A "frame" says which kind it is: a generator's execution frame, a call's stack frame

**Test.** A bare "frame" (or "frames") in a passage about generators,
coroutines, or tasks. Chapter 5 defines the two terms. An *execution
frame* is the object Python creates for a call, holding its local
variables and its position in the body. A *stack frame* is that object
while it is an entry on the call stack. A generator's execution frame
is stored in the generator object and is linked into the call stack
while the body runs, so a reader who meets "frame" alone takes it for
a stack frame, which Python discards when its function returns. Write
"execution frame" for the generator's and "stack frame" for one on the
call stack wherever both kinds are in the passage. Where the sentence
is about what a suspended generator preserves and the frame is not its
subject, say that ("its position in the body and its local
variables"), or name the generator ("every generator in the chain",
"three generators rather than two"). A time word on where the frame
is stored gets C70's probe: the execution frame is in the generator
object from the generator's creation, so "after which the execution
frame lives on the heap" reported a move that does not occur.

**Keep when.** "The frame" or "that frame" within a sentence of the
full term, with one kind of frame in the passage ("links that frame
back into the call stack"); the frame object an API returns
(`f_locals`, `sys._getframe()`); a panel of a figure or a frame of an
animation.

**Sightings.** 4 rounds. Promoted by Bruce 2026-11-15 (his "do the
suggestions"); was C45. The first form of this entry (2026-10-23,
'A suspended generator or coroutine has no "frame"; say what it
preserves') took the word away from a suspended generator altogether.
The book defined the two terms three days later, and since then the
rule is to name the kind. Bruce's ruling 2026-10-23 ("we need to
consider a different word than 'frame' because that suggests stack
frame"), applied
in `ce27e8ec` and `4cd0d107` to sixteen sites in chapters 19, 44, 45 and
Solutions 45:
- `45_Effects--Generators`: "A suspended generator holds its frame: the
  position in the body and every local variable. ... The frame holds
  them, and the frame is the generator's state." -> "A suspended
  generator preserves two things: its position in the body and every
  local variable. The generator object stores both, so they outlive each
  `next()` or `send()` call that resumes the generator. ... The position
  and the locals together are the generator's state."
- `45_Effects--Generators`: "`drive()` receives a request that `ask()`
  yielded two frames down" -> "that `ask()` yielded inside
  `interview()`"; "`close()` unwinds every frame in the chain." ->
  "`close()` ends every generator in the chain."
- `44_Effects--Effect_Management`: "nothing can copy a generator's paused
  frame" -> "nothing can copy a paused generator's position and local
  variables"
- `19_Techniques--Concurrency`: "A suspended task is a paused frame that
  runs no bytecode" -> "A suspended task runs no bytecode" (the sentence
  before already says the task saves its position)
- 2026-10-26 (`bb31283d`, `d3ff6ba0`, `8161af83`), the two terms. About
  thirty bare "frame"s in ten chapters and five Solutions files became
  "stack frame" where the frame is on the call stack (tracebacks,
  recursion limits, profilers, callers, `ContextVar` lookups) and
  "execution frame" for a generator's. The definition went to chapter
  5's Names Inside a Function, where locals are first explained, with
  links from chapter 45 and Solutions 31.
- `45_Effects--Generators` 2026-11-08 (`9c5f9e2f`), Bruce: "which
  frame? stack frame?": "Python releases the frame at `return`, and
  the locals with it." -> "At `return`, Python discards the
  generator's [execution frame], the object that holds the body's
  locals, and the locals go with it."
- `45_Effects--Generators` 2026-11-15 (`944eb10a`), Bruce, on the
  paragraph about the second restriction: "clarify what kind of frame
  this paragraph references": "A `yield` suspends one frame, the frame
  of the function that contains the `yield`. A function that the
  generator calls runs in a frame of its own and cannot suspend the
  generator's frame," -> "A `yield` suspends one execution frame, the
  frame of the generator whose body contains the `yield`. A function
  that the generator calls runs in a stack frame of its own and cannot
  suspend the generator's execution frame,". Four bare "frame"s of two
  kinds in two sentences. The one left bare follows its full term
  inside the sentence.
- The same day (`8c183f7f`, `d1f568e5`), Bruce's hand and then his
  request, 'review "The Suspended Frame" subsection to make sure I
  didn't make anything incorrect with my edits': "At a `yield`, Python
  unlinks the generator's execution frame from the call stack, after
  which the execution frame lives on the heap inside the generator
  object, with its locals and position intact." -> "... from the call
  stack. The execution frame lives on the heap inside the generator
  object, so it stays there with its locals and position intact."
  C70's third sighting has the probe.

**Home.** ambiguity (Accrued shapes, and its head-noun grep for
compound terms) | super-prose (pass 6) | `[HEAD]` in
`tools/sentence_shapes.py` since 2026-11-15, which lists a bare
"the frame" where a file's "frame" mentions are mostly "execution
frame" and "stack frame" | this file.

### R69. "Whatever" names its thing, its options, or its range, or the phrase goes

**Test.** The sentence has "whatever". Two shapes. The concessive
("whatever the driver's reason", "whatever its base classes") claims
the outcome holds across every case of something, which is either a
universal the sentence has not earned (the overclaim shape, test it as
`tip overclaims` would) or a set the sentence need not mention at all,
in which case cut the phrase. The free relative ("whatever the caller
supplies", "whatever holds `self.close`") is R54's shape with a thing
instead of a choice: write the definite noun phrase ("the value the
caller supplies", "the object that holds `self.close`"), or name the
set when the independence is the claim ("any object with that shape").
`tip watch-words` lists the word as Tier 2 (2026-11-04).
The 2026-11-16 read settled the repairs, in order of preference.
Cut the phrase when the sentence or its neighbor says the same. A
free relative takes the definite noun phrase, and the name when the
passage has one. A concessive names its options or its range, and
"regardless of" and "no matter which" are the fallback. A universal
is tested against the listing before it is restated.

**Keep when.** None seen yet. The chapter 45 pass the same day read
its seven sites and rewrote all seven: the free relatives became "the
code that calls `next()`", "the value the generator returned", "the
code that resumed it", "every resource its body opened" (a list of
them follows); the concessives became "no matter what answers it
receives", "from either driver" (the two options named), "when the
questions arrive in any order". The book read of 2026-11-16 covered
the 54 sites then standing and rewrote all 54, so the rule has met
every site in the book and kept none. The last site, chapter 15's
epigraph, became "Everything you acquire must be released" the same
day.

**Sightings.** 2 rounds, 36 files. Promoted by Bruce 2026-11-16 (his
"do the suggestions" on the read proposed that day); was C56. The
first, `45_Effects--Generators` 2026-11-04, was
Claude-written (same day), Bruce's own edit, "the use of 'whatever'
should be considered circumspect in general":
- "so the exception carries one meaning, finish, whatever the driver's
  reason." -> "so the exception carries one meaning, finish."

Book read 2026-11-16 (Bruce's "do the suggestions" on the read
proposed that day; four Opus agents by Part, the session's own repair
for each site written first, was Claude-written throughout): 54
sites in 34 files, all rewritten, in four forms.
- Cut, 10, where the sentence or its neighbor says the same: "a list
  holding any type ... match the list's element type, whatever that
  type is" -> "element type."; "picks the field by name, whatever its
  position" -> "by name." (after "Unpacking assigns by position");
  "unavoidably serial, whatever else runs on more cores" ->
  "unavoidably serial."
- A definite noun phrase for a free relative, 19: "whatever holds
  `self.close` holds `Leaky` through it" -> "the registry holds
  `Leaky` through `self.close`" (the passage names the holder);
  "whatever code turns out to be hot" -> "the code that turns out to
  be hot"; "the area of whatever it receives" -> "the shape it
  receives"; "wraps whatever arrives" -> "wraps `other`"; "accepts
  whatever a `cast()` asserts" -> "accepts the type a `cast()`
  asserts, true or false".
- The options named, 9: "whatever its base classes" -> "with or
  without a `Drawable` base class" (and "with or without `WhatIWant`
  among its bases", "with or without `Visitor` among its bases");
  "whatever its first character" -> "with or without a leading
  underscore"; "whatever runs underneath: a coroutine, a thread, or a
  process" -> "whether a coroutine, a thread, or a process runs
  underneath"; "whatever its kind" -> "file or directory".
- The range or the independence stated, 16: "whatever the field
  order" -> "in any field order"; "whatever `y` is" -> "for every
  `y`"; "stays constant whatever the size of the source" -> "as the
  source grows"; "whatever the two sides carry" -> "when both sides
  carry a `str`" (the hard case the section opened with); "returns
  the same string whatever `x` and `y` hold" -> "returns `"point"`
  for every `Point`".
One universal failed its test. Solutions 34 said `repr()` or `hash()`
on a million-level tree "raises a `RecursionError` that reports a
stack overflow, whatever the limit says". At the default limit both
raise the ordinary "maximum recursion depth exceeded", and the stack
overflow appears once the limit is raised (probed at 1,000 and at
`10**9`), so the sentence now says "despite the raised limit". Three
shapes to watch in a repair:
a cut that leaves two sentences meeting on one clause ("stays what
you last read. Because a deeply immutable value stays what you last
read" took its phrase back as "no matter which code ran in
between"), a noun that does not fit the verb ("undo the rows"), and
a second "whether" directly after one. An exercise statement with
the word was rewritten in its chapter, as in R54's and R58's sweeps.

`44_Effects--Effect_Management` 2026-11-19, the plain "what" form of
the free relative, Bruce: "a little awkward". Claude-written:
- "The compiler infers the row from what the body calls" -> "The
  compiler infers a function's row from the calls in its body". A
  preposition, "what", and a clause ("from what the body calls")
  leave unnamed a thing the verb's noun names: the calls.
- The paragraph said it twice. Four lines down stood "Since the
  compiler computes each row from the calls in the body, you rarely
  write a row yourself", with the noun the first sentence lacked. The
  clause went, and the sentence is "You therefore rarely write a row
  yourself." A flagged phrase sends the pass to the rest of its
  paragraph for the same claim in better words.
- Sibling, chapter 47: "No diagnostic connects the decorator's list
  to what the body raises." -> "... to the exceptions the body
  raises."
- The test: a preposition before "what" and a clause whose verb has a
  noun (calls, raises, returns, yields, holds). Write the noun. "What
  X does" stays, since "does" has no noun. A grep of both trees for
  that shape found ten lines: these two, five "what X does", and
  three with "holds" or "needs" left as they are (chapters 10 and 46,
  Solutions 36), where the sentence is about a difference in content.
  No tool lists the shape; grep
  `(from|of|to|on) what \S+ \S+ (calls|raises|returns|yields|performs)`.

Solutions `47_Effects--Stateless_in_Practice` 2026-12-12, exercise 7,
was Claude-written (Opus 5.5, `11473a0e`), found in the pass Bruce
asked for with "do the suggestions":
- "Then apply `retry()` to what remains." -> "Then apply `retry()` to
  that function." The sentence before had told the reader to write
  the function, so the thing had a noun. The grep above misses "what
  remains", which has no subject between "what" and its verb: add
  `to what (remains|is left|follows)` to the read.

**Home.** the global CLAUDE.md watch list (Tier 2, "whatever", with
its paragraph, since 2026-11-16) | the project CLAUDE.md |
`super-prose`
pass 5 (the free relative) and pass 6 (the concessive), with the
Accrued sections of the antecedents and ambiguity skills | this file.

### R70. "Builds on" names no relation: say implements using, extends, or assumes

**Test.** "X builds on Y", "built on", "building on", with a library,
a listing, a design, or a chapter as X. The phrase is a figure of
construction and leaves the relation for the reader to work out. Ask
which relation the passage means, and write its verb. A library and
its mechanism: "implements ... using", "uses". A listing or a class
that adds to an earlier one: "extends", "adds ... to". A chapter or a
section that needs an earlier one: "uses", "assumes".

**Keep when.** None seen yet. The verb "build" with an object is a
different word ("building one that holds 0").

**Sightings.** 2 rounds, 16 files. Promoted by Bruce 2026-11-16 on
the strength of that day's book read ("applied in more than a dozen
files, which is the store's bar for a rule"); was C90. The first,
`46_Effects--Stateless` 2026-11-16, Bruce:
"'builds on' is awkward; 'implemented using' or something like that":
- "Stateless builds on generators." -> "Stateless implements Effects
  with generators."
- The chapter's other site, the same day: "and frameworks such as
  FastAPI's `Depends` build on it" -> "use it".
- The book read, the same day (Bruce's "do the suggestions"): the 23
  other sites in 15 files, and one split form, "a library that builds
  Effect tracking on generators". All 24 rewritten, none kept. The
  relation decided the verb:
  - implemented with, or uses, 13: "Stateless builds on generators,
    as TypeScript Effect's `function*` does" -> "Stateless implements
    Effects with generators, as Effect in TypeScript does with
    `function*`"; "`ProcessPoolExecutor` builds on `multiprocessing`"
    -> "uses `multiprocessing` for its worker processes"; "An Effect
    system builds on a generator" -> "uses a generator"; "A tool built
    on the `Annotated` design" -> "that uses"; "every expression built
    on that value" -> "that uses that value"; "built on the operating
    system's I/O completion ports" -> "which uses".
  - needs what an earlier part taught, 5: "later chapters build on
    `ClassVar`" -> "use"; "The last two build on the chapters before
    them" -> "depend on"; "Everything else in these chapters builds on
    purity" -> "depends on"; "[Decorators] builds on that forwarding"
    -> "uses".
  - adds to, 3: "*State Machine* builds on *State*" -> "extends";
    "[Rethinking Objects] builds on this" -> "develops that idea";
    "override `report()` to build on `super().report()`" -> "so that
    it calls `super().report()`".
  - runs on, applies, or depends on, 3: "built on Erlang's BEAM
    virtual machine" -> "runs on"; "two different disciplines built
    on this same idea" -> "that apply this idea"; "If the steps ...
    build on each other" -> "depend on each other".
  One repair needed a second try. "Every singleton built on module
  state" became "every singleton that keeps its state in a module",
  which set a relative clause between the subject and its verb; the
  chapter's own term fits: "the module form of a singleton".
  Chapter 25's epigraph was a site too ("are both built on that
  stand-in" -> "both use that stand-in").
- `46_Effects--Stateless` 2026-11-17 (`4a441c90`), Bruce's hand on the
  first sighting's repair: "Stateless implements Effects with
  generators." -> "Stateless implements Effects using generators."
  "With" after a noun can attach to the noun ("Effects with
  generators"), and "using" attaches to the verb. It is also the word
  he gave on the first day. The test above now says "using". Two
  sites of the same sentence stand as they were: `01_Introduction`
  ("implements Effect tracking with generators") and
  `44_Effects--Effect_Management` ("Stateless implements Effects with
  generators").

**Home.** `super-prose` pass 1 and the `literal` skill's Accrued
patterns | `tip watch-words` (Tier 2, "builds on", since the
promotion; the book had no site left, so the baseline holds no
entry and a hit is a sentence written since) | the project
CLAUDE.md | this file.

### R71. An opener that sets one member aside comes after the set: state the whole list in its order

**Test.** A sentence opens on "Besides X,", "Apart from X,", or
"In addition to X," and its main clause then counts or lists the
other members of a set X belongs to ("Besides its result, an Effect's
type declares two things:"). The reader holds the exception before
the set exists. Two more tells, either one enough: the opener has a
pronoun whose noun comes later ("its result", before "an Effect"),
and the count leaves X out (two things, of the type's three). State
the whole set in its own order, then say what holds for which
members.

**Keep when.** X is on the page already and the sentence turns to
the rest ("Apart from that hazard, the builder class solves a
problem Python does not have", after the paragraph that describes
the hazard), or X
is a single contrast with no set behind it.

**Sightings.** 2 rounds, 15 files. Promoted by Bruce 2026-11-16 on
the strength of that day's book read; was C91. The first,
`46_Effects--Stateless` 2026-11-16, was
Claude-written, Bruce on "Besides its result,": "awkward":
- "Besides its result, an Effect's type declares two things: the
  dependencies the Effect needs and the ways it can fail." -> "An
  Effect's type declares three things: the dependencies the Effect
  needs, the ways it can fail, and the result it produces." The order
  is the order of `Effect[A, E, R]`, which the next section defines.
- The chapter's other site, the same day: "Besides matching lookups,
  the DI registration key sets the type for which an instance
  answers" -> "The DI registration key matches lookups and sets the
  type for which an instance answers". Its opener also read two ways,
  lookups that match or the act of matching them.
- The book read, the same day (Bruce's "do the suggestions"): the 15
  other openers in 14 files. Seven rewritten, eight kept.
  - Rewritten, a forward pronoun: "Apart from its return type,
    `trampoline()` has a state's annotation" -> "`trampoline()` has a
    state's yield type and send type"; "Apart from their lengths, the
    two runs differ only in the order of the tuple" -> "The two runs
    differ in their lengths and in the order of the tuple"; "Beyond
    how they read, a comprehension and `map()` return different
    things" -> "A comprehension and `map()` read differently, and they
    return different things"; "Apart from the line it prints, the
    listing is `singleton_cached_race.py` plus the priming call" ->
    "The listing is `singleton_cached_race.py` with two changes: the
    priming call, and a `print()` of the count in place of the
    comparison".
  - Rewritten, a count that left the member out: "Apart from the new
    subclass, `factory()` is the only code that changes" -> "Adding a
    new type of `Shape` changes two places: the new subclass and
    `factory()`"; "Apart from the function's name, the `finally` is
    the one difference" -> "The two listings differ in the function's
    name and in the `finally`".
  - Rewritten, the exception moved behind its claim: "Apart from
    `__slots__`, which comes up below, no syntax in a Python class
    body allocates a per-object field" -> "No syntax ... allocates a
    per-object field, apart from `__slots__`, which comes up below."
  - Kept, eight, all the keep-when: the member is on the page and the
    sentence turns to the rest ("Beyond those three, the output
    holds", "Beyond that,", "Apart from that hazard,", "Apart from
    `bind()`," four lines after "Ignore `bind()` for the moment",
    "Besides a built-in like `tuple` or `str`,", "Apart from those
    lines and the `pieces` and `bins` names they read,", "Beyond
    `__iter__()`,"), and "Beyond the standard library," which is a
    place, with no set behind it.

**Home.** `super-prose` pass 3 and the `straighten` skill's Accrued
patterns | this file. No tool lists the shape: eight of the fifteen
openers are keeps, so the pass greps for it.

### R72. A claim that carries two more clauses ends at the claim

**Test.** One sentence of about 30 words or more holds a claim and
then two more clauses on "so", "because", "while", or "and", with at
least two subjects among the three. The reader holds the claim while
sorting out which clause depends on which. End the sentence at the
claim. The consequence opens the next sentence and keeps its
connective ("So a second caller can ...", "`run()` then returns
`None`, so ..."), or the fact stands alone and its condition leads
the next sentence ("Under the wider `SendType`, ...").

**Keep when.** A claim and one consequence that read at one pass ("X,
so Y"): the pass kept "If you fork and wait inside a single loop,
each `wait()` blocks on the task the same iteration just created, so
the sleeps run one after another ...". Three clauses with one
subject. A sentence the next one points at ("in that sentence"). A
colon that introduces a list.

**Sightings.** 10 quoted from five chapters, and 96 more in the
41-chapter pass listed last. Promoted by Bruce 2026-11-28 (his
"do the first two suggestions"); was C114. The first eight are from the
reading-level pass of 2026-11-28 (three Opus agents and the
session), each approved by Bruce on the Reading-Level Rewrites page:
- `44_Effects--Effect_Management`: "That makes a suspended generator
  a continuation you can resume once or discard, but not resume
  twice, because a paused generator holds the one copy of its
  position and local variables." -> "... resume once or discard. You
  cannot resume it twice, because ...". Also "Even `greet()` grows:
  ..." (R21 has the pair).
- `45_Effects--Generators`: "..., the driver calls `throw()` with the
  exception the attempt raises, so the generator learns which failure
  occurred and chooses what to do about it." -> "... the attempt
  raises. From that exception, the generator learns which failure
  occurred and chooses what to do about it." In Solutions:
  "`interview()` binds each received value to a local annotated
  `Answer`, so under the wider `SendType` the type checker rejects
  all three assignments as `invalid-assignment`, and the generator
  would need a `None` test at each `yield`." -> "... annotated
  `Answer`. Under the wider `SendType`, the type checker rejects
  ...".
- `47_Effects--Stateless_in_Practice`: "The Effect version separates
  the handling from the logic, so a second caller can catch the same
  three failures and choose different messages, retry the whole
  pipeline, or let one failure through to the edge, while the
  pipeline stays as written." -> "The Effect version separates the
  handling from the logic. So a second caller can ...". Also the
  fourth-error sentence ("When ..., ..., so ... and ...") and, in
  Solutions, the `retry()` sentence (a participle, "because", and
  "while") and the `StopIteration` sentence (an appositive, "so", and
  "and").
- How a pass finds it: `tip reading-level CH=NN ARGS="--code it
  --target 8 --longest 40"` lists each file's longest sentences. The
  worklists for chapters 44, 45, and 47 held 41 sentences of 30 words
  or more and 12 sections above grade 8, with exercise statements,
  hints, done-when criteria, and the author's own lines set aside,
  and eight repairs had this shape. The book has 487 sentences of 30
  words or more, 288 in chapters and 199 in Solutions files, before
  anything is set aside.
- Reading-level pass 2026-11-28 on chapters 25 and 33 (Bruce: "make
  the fixes directly; do not ask me about them"), two more.
  `25_Patterns--Surrogate`: "Normal lookup finds `guest._doc`, so
  Python skips `__getattr__()` and its check, and
  `guest._doc.erase()` reaches the document." -> "... and its check.
  `guest._doc.erase()` therefore reaches the document."
  Solutions `33_Patterns--Visitor`: "Because `register` works from
  any module, `singledispatch` can also keep a new type's
  registrations beside its class, and each operation's cases then sit
  in several modules." -> "... beside its class. Each operation's
  cases then sit in several modules."
  Neither sentence reached 30 words. Both sat in a section above
  grade 8, so the length in the test says where to look and is not a
  condition.
- Reading-level pass 2026-11-28 on the other 41 chapters (Bruce: "Go
  ahead and make the fixes directly, do not ask me about them"; one
  Opus agent per chapter, and the session read every change in its
  context). 136 passages changed in 38 chapters, 96 of them a chain
  or a split of this shape, 17 a pointer with two candidates (R12).
  `03_Foundations--Containers`: "Each `remove()` shifts the following
  elements one place to the left, and the loop then advances its
  index, so it steps over the element that moved into the vacated
  slot." -> "... one place to the left. The loop then advances its
  index, so ...". `19_Techniques--Concurrency`: "A blocking call
  freezes an event loop, while a thread pool gives each blocking call
  its own thread, so the calls wait side by side." -> "A blocking
  call freezes an event loop. A thread pool gives ...".
  Solutions `38_Patterns--Simulation`: "..., so `next()` raises a
  `StopIteration` inside the coroutine, and Python turns it into a
  `RuntimeError` ..." -> "... inside the coroutine. Python turns that
  `StopIteration` into a `RuntimeError` ...".
- In that pass a "so" that skipped a step got the step, which is a
  second repair for this shape. `23_Patterns--Singleton`: "... the
  attribute the inner object holds under each name, so `Any` is the
  one annotation that fits every name ..." -> "... under each name,
  so the return type differs from one name to the next. `Any` is the
  one annotation ...". `08_Foundations--Static_Types`: "An
  `__init__()` must return `None`, so every `__init__()` in this
  chapter's listings carries that annotation."
- Three chains in that pass hid a wrong claim, and the split exposed
  it. Chapter 15's "so a borrower facing an empty pool gets a
  `queue.Empty` exception" followed three refinements and belongs to
  the third, the timeout. Chapter 14's trailing participle said
  `count_calls` prints around the call, which `trace` does. Chapter
  30's "the list of responders that every subclass shares" read as
  one shared list, and `broadcasting.py` keeps a list per instance.

**After the split.** Reread the sentence after the seam. A pointer
there ("there", "it", "also") that reached past a subordinate clause
now meets a full sentence. Solutions 32, in the 41-chapter pass:
"... so a weapon whose result depends on its state fits there, while
this grid needs exercise 9's callable cells." became two sentences,
the second "In this grid, that weapon needs ...", and the next
sentence's "can also override one combination there" then followed
"this grid". It is now "In exercise 8's version, a subclass of one
weapon can also override one combination and inherit the rest." My
observation, from repairing an agent's split: the first split was
right, and the fault was one sentence later.

**Home.** `straighten` (Accrued patterns, "The overloaded sentence") |
`super-prose` pass 3 | `tip reading-level`, which lists the long
sentences | this file.

### R73. A language that "intercepts an Effect where it runs" transfers execution to a handler: say that

**Test.** "Intercept" with an Effect as its object and a place for
the Effect to "run" ("intercepts an Effect where it runs", "cannot
intercept an Effect at the point where it runs"). The reader has to
work out who intercepts what, and the handler performs the Effect
after the event the sentence describes. Say what the language does
with the call: it transfers execution from the line that requests the
Effect to a handler. For a library, say what an ordinary call does:
it runs the function it names, at the line where you wrote it.

**Keep when.** The sentence sets up the `except` analogy and the
transfer is stated beside it (chapter 44: "An `except` block
intercepts exceptions ... A handler intercepts an Effect and decides
what it means", with the transfer in the next paragraph). A special
method that intercepts attribute access or construction keeps the
reference's own verb (`__getattribute__()`, a metaclass's
`__call__()`). Appendix A defines its "interception" where it uses
the word.

**Sightings.** 2, two chapters. Promoted by Bruce 2026-11-28 (his
"do the first two suggestions"); was C112. Both Claude-written,
proposed on the Framing Proposals page 2026-11-26 and approved by
Bruce:
- `44_Effects--Effect_Management`: "The machinery exists because
  Scala cannot intercept an Effect at the point where it runs, the
  way a native handler does." -> "The machinery exists because a
  Scala call runs the function it names, at the line where you wrote
  it. A library cannot send that call to a handler, the way a native
  language does."
- `46_Effects--Stateless`: "A language with built-in Effects
  intercepts an Effect where it runs." -> "A language with built-in
  Effects transfers execution from the line that requests an Effect
  to a handler."
- Chapter 44 gained the transfer as a paragraph of its own in the
  Handlers section the same day ("When `greet()` reaches `ask(...)`,
  execution leaves `greet()` and enters the `with fun ask(prompt)`
  handler in `main()`"), and "When an Effect runs, the handler
  receives a *continuation*" became "When a function requests an
  Effect, the function pauses, and the handler receives a
  *continuation*".
- The grep that day (`intercept`, both trees) found 19 lines: these
  two, the keeps above, and one exercise statement in chapter 47 with
  its solution.

**Home.** `literal` (Accrued patterns) | `super-prose` pass 1 | this
file.

### R74. A relative clause with no "that" does not open on a phrase that reads as a time or a place

**Test.** After an object noun, a relative clause drops "that" and
opens with "this", "each", or "every" and a noun that also names a
time or a place: chapter, section, call, run, time. Cover the
sentence from the clause's verb on. If what is left is a complete
sentence ("[Generators] covers three topics this chapter", as in
"covers three topics this week"), the reader has taken the phrase as
an adverbial, and the verb arrives with no subject. Write "that", or
give the clause a subject that cannot be an adverbial ("you"). Check
the verb against the noun as well: a chapter does not "use" a topic.

**Keep when.** The clause sits in the subject, before any main verb
("The vocabulary this chapter builds,"). The noun is definite and
needs its clause ("the part this chapter replaces"). The clause opens
on a pronoun or a name ("the value it returns").

**Sightings.** 5, four chapters. Promoted by Bruce 2026-11-28 (his
"do both suggestions"); was C113.
- `46_Effects--Stateless` 2026-11-28, Claude-written, the lead-in of
  the list Bruce chose for the opening (R45). Bruce: 'fix " this
  chapter uses" which is awkward'. "[Generators] covers three topics
  this chapter uses:" -> "[Generators] covers three topics you need
  here:". He did not say what made it awkward. The test above is my
  reading: the adverbial, and the verb's fit. He then cut that
  lead-in by hand to "[Generators] covers:" (`37269623`; R11 has the
  lesson), so the replacement clause was more than the list needed.
- The grep that day (a noun, then "this", "each", "every", or "that",
  then one of those nouns and a verb, both trees) found 26 lines, and
  three had the shape. Bruce asked for them the same day ("Fix the
  three C113 sibling sites", its number then, from the suggestion that said the fix
  would confirm the reading above). Each takes "that", since its verb
  fits its noun:
  - `30_Patterns--Observer`: "covers the mechanics this section
    uses:" -> "covers the mechanics that this section uses:"
  - `12_Techniques--Data_Classes_as_Types`: "lets in the illegal
    values this chapter exists to keep out" -> "the illegal values
    that this chapter exists to keep out"
  - Solutions `42_Functional--Error_Handling`: "take the type
    parameters each call needs" -> "the type parameters that each
    call needs"
- `35_Patterns--Flyweight`, a neighbor fixed with them: "The CPython
  build this book uses caches up to 1024," -> "In the CPython build
  that this book uses, the cache reaches 1024,". The clause's verb
  and the main verb met, and "uses caches" read as a verb and its
  object. The repair moves the clause into an opening phrase and
  gives the main clause the paragraph's noun, "the cache".

**Home.** `ambiguity` (Accrued shapes) | `super-prose` pass 6 | this
file. No tool lists the shape, so the pass greps for it.

### R75. After a list, every member is accounted for: say what the one left out does

**Test.** The passage gives the reader a set to count, and the
sentences after it speak of some of its members. The reader counts
the members spoken of against the set and asks about the one left
out. Probe that member and state the result in the next sentence,
with its consequence: "It is not an iterator, so `next()` on a
coroutine object raises a `TypeError`, and each `asyncio` task
starts and resumes one coroutine with `send(None)`." After every
list, table, and signature union in the scope, count the members the
next sentences speak of. Four forms so far:
- A sentence lists the members two things have in common ("A
  coroutine object has `send()`, `throw()`, and `close()`, as a
  generator does") and the chapter has taught one more member of the
  first thing (`next()`, used in every listing).
- A sentence names or classifies some members of a list the passage
  has just given ("This chapter calls `A` the *Ability channel* and
  `E` the *error channel*", under a list of `A`, `E`, and `R`).
- A union in a listing's signature is a list. The listing's argument
  sorts the union's members (worth another attempt or not), and the
  listing and its walkthrough account for some of them (`research()`
  declares three failures, and `retry_screened.py` converted one).
- An equation with a tool the reader knows ("`memoize()` is
  `@cache` for a function that returns an Effect") is a list of that
  tool's behaviors, unwritten. The section accounts for some
  (hashable arguments, `maxsize`), and the reader assumes the rest
  (a call that raises an exception runs again).

**Keep when.** The list is complete for what the chapter has taught,
or the sentence says "among others" and the difference plays no part
in what follows.

**Sightings.** 4, three chapters. Promoted by Bruce 2026-12-12 (his
"do the suggestions", on the suggestion that named the three
chapters); was C75.
- `45_Effects--Generators` 2026-11-13, Bruce: "but no next()?":
  - "A coroutine object has `send()`, `throw()`, and `close()`, as a
    generator does, and each `asyncio` task resumes one coroutine
    with `send()`." -> the list sentence, then the two clauses quoted
    in the test.
  - Why the passes missed it: the list is true, and every pass that
    checks a claim checks the members listed. `tip overclaims` reads
    a bound ("only", "three") and this list states none. C70 covers a
    modifier that implies other cases differ; a short list implies it
    the same way, and here the implication was true and unstated.
- `46_Effects--Stateless` 2026-11-17 (`4a441c90`), the second
  chapter, was Claude-written, Bruce: "does it not mention the result
  channel?":
  - "This chapter calls `A` the *Ability channel* and `E` the *error
    channel*." stood under a list of three parameters, `A`, `E`, and
    `R`, and gave no word to `R`. -> two sentences after it: "Both
    are parts of the Effect's [yield channel]. The Effect returns its
    result, of type `R`, on its return channel."
  - The set the reader counted against was on the page, five lines
    up, and chapter 45 had given the word "channel" to all three
    parts of a generator. So the test widens: the list may be one the
    passage just gave, and the sentence may name or classify its
    members where the first sighting listed them.
  - The facts: `Effect` is `Generator[A | E, Any, R]`, so `A` and `E`
    share chapter 45's yield channel and `R` is on its return
    channel. Neither chapter says "result channel".
  - An edit of Bruce's in the same pass had the opening say the
    Effect "yields its dependencies, its failures, and its result",
    and the question followed from it (R3 has that sighting).
  - The sibling, `47_Effects--Stateless_in_Practice`: "the two
    channels an `Effect[A, E, R]` carries" now names both (R66).
- `47_Effects--Stateless_in_Practice` 2026-12-12, was Claude-written
  (Opus 5.5, `84ccf19f`): the list is a union in a listing's
  signature. Reported by the super-prose pass over "What Retry Cannot
  Judge" and applied at Bruce's "do the suggestions".
  - `research()` declares three failures. `screened()` in
    `retry_screened.py` converted `NotInteresting`, the walkthrough
    said why, and no sentence said what became of `NoArticle`, a
    failure as deterministic as the one the listing converts
    (exercise 7 asks about retrying "`Unavailable` alone"). A probe
    under `uv run` and `ty` showed that a `screened()` that converts
    both runs and types cleanly (`RetryError[Unavailable]`), so the
    listing converts both, and each of the three failures has a
    sentence: "A missing article stays missing between attempts, so
    `screened()` catches `NoArticle` along with `NotInteresting`", "A
    feed that is offline on one attempt can be online on the next, so
    `screened()` leaves `Unavailable` in its error channel".
  - The test for a pass: a union in a signature is a list. When a
    listing's argument sorts its members (worth another attempt or
    not), count the members the listing and its walkthrough account
    for.
- `47_Effects--Stateless_in_Practice` 2026-12-13, the same chapter,
  was Claude-written: the list is unwritten, the behaviors of a tool
  the section equates with its own. Claude's find, from a read of
  `memoize()`'s source, reported as a suggestion and applied at
  Bruce's "do the suggestions".
  - "`memoize()` is [`@cache`] for a function that returns an
    Effect" opens the section's `memoize()` half. The section
    accounted for hashable arguments, `maxsize`, and the cache key,
    and each of its two listings made a first run that succeeds. A
    reader who knows `@cache` knows one more behavior: a call that
    raises an exception stays out of the cache, and a later call
    runs the function again. The equation told that reader
    `memoize()` does the same.
  - The probes (`tools/data/stateless_probes/memoize_after_failure.py`
    and a scratch read of the generator's state, Stateless 0.6.1):
    `memoize()` caches its recording object before the Effect runs,
    and the object records a result when the Effect returns one.
    After a failed first run under `catch()`, `save_user()` is
    `GEN_SUSPENDED` at its `yield from store(db, user)`, a later
    call resumes it, and `run()` produces `None` where `ty` infers
    `str | Crashed`. With `catch()` applied before `memoize()`, the
    object records the `Crashed` and replays it.
  - -> a lead-in, `memoize_failure.py` with four tagged runs, four
    paragraphs, and a rule: "Memoize a function after you supply its
    dependencies and catch its failures." The mechanism paragraph
    opens on the left-out member: "`@cache` stores a result when the
    function returns one. If a call raises an exception, a later
    call with that argument runs the function again." The Toolkit's
    caveats gained "`memoize` caches by argument and records a
    result when the Effect returns one, so supply and catch first,
    then memoize" ("Three rows carry a caveat" is "Four").
  - The advice the section held, "Memoize a function when every call
    to it runs under one scenario", went: `save_user()` can fail
    under one scenario too.
  - The test for a pass: an equation with a known tool ("X is Y for
    Z") is a list of Y's behaviors. Write the list (a hit, a new
    argument, an unhashable one, an exception) and probe X for each
    member the section leaves out.
  - Siblings, grepped in both trees: this equation alone has the
    form "is `Y` for a". Five pairings ("the async counterpart of
    `closing()`", "the asynchronous counterpart of
    `StopIteration`", "`throw()` is the counterpart of `success()`",
    "the runtime equivalent of `send(None)`", "the equivalent of
    `__exit__()` returning `True`") were read and kept: each states
    the one behavior the pair shares.
  - Chapter 46 says `memoize()` "hands back that same result on a
    second `run()`", and Solutions 46 says a `memoize()` Effect
    "hands a second `run()` its cached result". Both hold after a
    first run that returns, and both are left for `/edit-done 46`.

**Home.** `ambiguity` (Accrued shapes) | `super-prose` pass 6 and the
reader's-read list | this file. No tool lists the shape: `tip
overclaims` reads a bound, and these lists state none.

### R76. A code-span name's first mention says what it is

**Test.** For each code-span name in an example, a lead-in, or a
walkthrough (a dunder, a library name, a class, a type expansion),
and for each name a new listing uses, find its first mention in the
chapter, and in the book for a name an earlier chapter could have
taught. That first mention says what the name is and, for a method,
what calls it and when. Three faults so far:
- The first mention is inside an example of something else:
  `Effect[Need[Console], KeyError, None]`, shown for the three type
  parameters before any sentence had said what `Need` is. Introduce
  the name in the sentence before the example, with what it is and a
  link on the name to the section that teaches it, and give the
  reason for a form the definition above did not lead the reader to
  expect ("why isn't it just `Console`?"). A sentence that reads the
  form aloud (R47) is not the reason, and neither is a link to a
  later section (R7).
- A walkthrough names a method that no sentence in the book has
  introduced (`__aiter__()`). Introduce it where the construct that
  calls it is first explained, against the counterpart an earlier
  chapter taught: "In place of `__iter__()` it calls `__aiter__()`
  once ... In place of `__next__()` it awaits `__anext__()` on each
  pass."
- A form stands above the definition or the section it follows from:
  a type expansion 220 lines above the union it is computed from, a
  listing that uses `RetryError[...]` one section above the section
  that explains it. Move the expansion under the definition, or give
  the one fact the sentence needs. When the sentence that explains a
  listing's names is below the listing, the listing or the section
  moves.

**Keep when.** None seen yet: every site read so far needed its
introduction. Two cases are outside the test. A name the listing on
the page defines needs no sentence, since its `def` or `class` line
introduces it. A term an earlier chapter defined takes a link at its
first use in the chapter (R16) and no second definition.

**Sightings.** 5, three chapters. Promoted by Bruce 2026-12-12 (his
"do the suggestions"). These were sightings 2 to 4 of C79 and the
second of its two 2026-12-12 sightings. C79's Promotion line had
proposed them "as a rule of its own", for the three chapters here.
C79's own rule and its other two sightings are R77.
- `45_Effects--Generators` 2026-11-13, a name with no introduction,
  Bruce: "have we talked about `__aiter__()`? not clear why it's
  mentioned here otherwise":
  - "`AsyncIterator` supplies an `__aiter__()` that returns `self`."
    stood under the second listing, and no sentence in the book had
    said what `__aiter__()` is. The first listing's walkthrough said
    only "on each pass it awaits the generator's `__anext__()`". ->
    that walkthrough now gives the protocol by its taught
    counterpart: "`async for` follows the `for` loop's protocol from
    [Iterators] with two other methods. In place of `__iter__()` it
    calls `__aiter__()` once ... In place of `__next__()` it awaits
    `__anext__()` on each pass."
  - The repair is R77's: chapter 22 taught `__iter__()` and
    `__next__()`, so the new pair is named against that pair. The
    test that finds the fault is a grep: for each dunder or library
    name in a walkthrough, find its first mention in the book, and
    check that the first mention says what calls it and when.
    Straighten's "a term used before it is introduced" covers prose
    terms and was never applied to a code span. Claude's 2026-11-13
    pass made it worse by naming `__aiter__()` a second time ("Python
    supplies the generator's `__aiter__()` and `__anext__()`")
    without asking where it was introduced.
- `46_Effects--Stateless` 2026-11-17 (`4a441c90`), the second
  chapter, was Claude-written, Bruce: "This is the first time we see
  'Need' and it is unexpected", "the reader will wonder 'why isn't it
  just Console?'", and "the first sentence states the obvious but
  nothing explains that, the link doesn't mention Need":
  - "For example: `Effect[Need[Console], KeyError, None]` ... The
    first parameter is `Need[Console]` rather than `Console`. ...
    [Nothing Runs Yet] explains why that request must be a value of
    its own." -> a paragraph ahead of the example: "The Ability that
    asks for a dependency is [`Need`](#declaring-a-dependency). An
    Effect that uses a `Console` yields a `Need[Console]` to request
    one, and `supply()` answers that request with a `Console`. `A` is
    the type of the request, `Need[Console]`:"
  - Three faults in one passage. The example for one thing (the
    three parameters) held a name the chapter had not introduced. The
    sentence after it read the annotation aloud (R47) where the
    reader wanted the reason. The reason was left to a later section
    through a link whose text does not say `Need` (R7).
  - The test for a pass: for each code-span name in an example or a
    lead-in, find its first mention in the chapter. If that is the
    example, introduce the name in the sentence before it, with what
    it is and a link to the section that teaches it, and give the
    reason for a form the definition above did not lead the reader to
    expect.
  - Probe, `ty` 0.0.104: `Effect[Console, KeyError, None]` draws
    `invalid-type-arguments`, "Type `Console` is not assignable to
    upper bound `Ability[Any]` of type variable `A`".
- `46_Effects--Stateless` 2026-11-18, the super-prose pass, a form
  used before the definition it follows from, was Claude-written
  (2026-11-17):
  - "A union with `Never` is therefore the same type as the union
    without `Never`." stood in The Effect Type, 220 lines above the
    `A | E` union in The Effect Definition, so the reader asked which
    union. -> moved under the definition, with the case that uses it:
    "`Depend[Need[Console], None]`, whose `E` is `Never`, is
    therefore `Generator[Need[Console], Any, None]`", the type `ty`
    reveals for `greet` 150 lines later.
  - "so its instances satisfy `Success[int]`, the alias for
    `Generator[Never, Any, int]`" stood in The Simplest Effect, where
    the one expansion on the page was the table's
    `Effect[Never, Never, R]`. -> "and [`Effect` is an alias for a
    `Generator`](#the-effect-definition), so a `SuccessEffect`
    satisfies `Success[int]`". The reason is in the clause and the
    link is on the claim.
  - The test for a pass: for each type expansion in the prose, find
    the definition it is computed from. If the definition comes
    later, move the expansion to it, or give the one fact the
    sentence needs.
- `47_Effects--Stateless_in_Practice` 2026-12-12, in the work Bruce
  asked for with "do the suggestions" (the reading is Claude's), a
  listing ahead of its explanation:
  - `retry_screened.py` (`84ccf19f`) used `RetryError[...]`,
    `outcome.args[0]`, and the `Time()` in `supply()` one section
    above "What Retry Does to the Signature", which explains all
    three. That section moved up, above "What Retry Cannot Judge"
    (C115 has what the move did to the pointers).
  - The test for a pass: when a listing is added, list the names it
    uses that an earlier listing showed and no sentence has
    explained, and find the sentence that explains each. If that
    sentence is below the listing, in its section or the next, the
    listing or the section moves.
- `47_Effects--Stateless_in_Practice` 2026-12-12, after the
  promotion, in the super-prose pass Bruce asked for over "`retry()`
  and a Flaky Database" (the reading is Claude's), a class named in a
  quoted signature and described nowhere:
  - The lead-in of `retrying.py` quotes
    `retry(schedule: Schedule[A])`, and the walkthrough said "`three`
    comes from the only two schedule combinators the library has."
    Chapter 46 says twice that `retry()` "takes a schedule", and no
    sentence in either chapter said what a `Schedule` is. -> "`three`
    is a `Schedule`, a series of intervals, built with the library's
    two schedule functions. `spaced()` returns a schedule that yields
    the same interval forever, and `recurs()` keeps the first `n`
    intervals of that schedule."
  - Read from `stateless/schedule.py` 0.6.1 first: a `Schedule` wraps
    a function whose Effect returns an iterator of `timedelta`s,
    `spaced()` builds that iterator with `itertools.repeat`, and
    `recurs()` cuts it with `itertools.islice`.
  - The test for a pass: a name inside a signature that the lead-in
    quotes is a first mention like any other. The first walkthrough
    sentence that uses the listing's instance of it says what it is.

**Home.** `cohesion` (Accrued patterns) | `super-prose` pass 4 and
the reader's-read list | this file. No tool lists the shape: the pass
greps for each name's first mention.

### R77. A thing the book taught under a name is called by that name when it returns

**Test.** A sentence describes behavior in general words ("Each
request passes through every awaiting caller on its way to the event
loop"), or gives a thing a label of its own ("the thesis of both
chapters"), and the chapter or the Part has taught that thing under a
name, with a vocabulary (`yield from`: "delegates to an inner
generator", "every request the inner generator yields passes out to
the driver", "evaluates to the inner generator's return value"; the
Part's term, Effect tracking). The reader recognizes it and has to
ask whether it is the same thing. Probe that it is, then say so with
the taught name and its words: "An `await` on a coroutine delegates
to that coroutine, as `yield from` delegates to an inner generator,
and it evaluates to the coroutine's return value."

**Keep when.** The likeness is partial and the difference would need
a paragraph, or the taught section is in a later chapter.

**Sightings.** 5, four chapters. Promoted by Bruce 2026-12-12 (his
"do the suggestions"); was C79, whose other four sightings are R76.
The second sighting is Claude's reading, reported to Bruce the same
day.
- `45_Effects--Generators` 2026-11-13, Bruce: "is this like 'yield
  from'?":
  - "Each request passes through every awaiting caller on its way to
    the event loop," -> the delegation sentence quoted in the test,
    in front of "Each request the inner coroutine yields passes
    through every awaiting caller on its way to the event loop,".
  - Why the passes missed it: the sentence is true and literal. C74
    tests an analogy that is on the page for its mapping, and nothing
    tests for an analogy that is missing. The section 400 lines later
    says "`await` uses the implementation of `yield from`", so the
    chapter had the fact and stated it after the place the reader
    needed it.
- `47_Effects--Stateless_in_Practice` 2026-12-12, in the work Bruce
  asked for with "do the suggestions" (the reading is Claude's), a
  label for a thing the Part taught under a name:
  - "The added `Need[Time]` is the thesis of both chapters applied to
    a cross-cutting concern." -> "The added `Need[Time]` is Effect
    tracking applied to a
    [cross-cutting concern](14_Techniques--Decorators.md)." No
    sentence in chapter 46 or 47 calls anything a thesis. The phrase
    dates from the split of one chapter into two (`da9df2ba`), and
    the paragraph's next sentence already says "In a system with
    untracked Effects".
- `47_Effects--Stateless_in_Practice` 2026-12-12, after the
  promotion, in the super-prose pass Bruce asked for over "`retry()`
  and a Flaky Database" and "`repeat()` and `memoize()`" (the reading
  is Claude's), a second word for a state the book taught under one:
  - "shows for a spent Effect" -> "shows for an exhausted Effect";
    "The Effect is a generator, one `run()` spends it" -> "so one
    `run()` exhausts it"; "instead of driving its spent generator" ->
    "its exhausted generator"; and "`memoize()` solves the
    spent-generator problem:" went with its lead-in.
  - The first of the four sits beside a link to chapter 46's An
    Effect Runs Once, which says "The `run()` at `[1]` exhausts the
    generator. The `run()` at `[2]` drives that exhausted generator".
    Chapter 22 teaches the state under the heading "An Exhausted
    Generator Is Silently Empty", and chapter 45 says "an exhausted
    iterator". A reader who follows the link finds another word and
    has to decide that it is the same state.
  - "The spent-generator problem" was also a coined name (R39) for a
    thing the book has a section title for.
  - The test for a pass: for each word the scope gives an object's
    state after use (spent, used up, consumed, drained, finished),
    open the section the sentence links, or the chapter that taught
    the state, and write that section's word.
  - A grep of both trees for `spent` and `spends?` in this sense, the
    sites outside chapter 47 left as written: chapter 22 says "the
    spent generator" once in prose under that heading and once in a
    listing comment, and "a half-spent generator" once, which is a
    different state, partly consumed. Solutions 22 titles exercise 4
    "Two fixes for a spent generator". Solutions 46 says "a spent
    Effect" twice, and chapter 46 has an editing pass open. Chapter
    15's "a spent manager" is a context manager.
- `22_Patterns--Iterators` 2026-12-16, in the consistency check Bruce
  asked for (the reading is Claude's), the sites the last sighting
  left in that chapter:
  - "so the `(3, 0)` comes from the spent generator" -> "the exhausted
    generator", the Solutions title -> "Two fixes for an exhausted
    generator", and the listing comment, reworded (C119).
  - "A half-spent generator" became "a half-spent iterator" and keeps
    its word, for a state between new and exhausted.
  - Left: "a spent Effect", twice in Solutions 46.
- `46_Effects--Stateless` 2026-12-21, in the super-prose pass Bruce
  asked for (the reading is Claude's), the sites the last two
  sightings left, and a second verb for the act:
  - Solutions 46, exercise 8: "shows a spent Effect returning `None`"
    -> "an exhausted Effect"; "for a spent Effect" -> "for an
    exhausted Effect"; "Resuming a finished generator raises
    `StopIteration`" -> "an exhausted generator"; "a generator, which
    `run()` consumes once" -> "which one `run()` exhausts".
  - The chapter's own section: "because it is a generator, and
    driving a generator consumes it:" -> "and one `run()` exhausts a
    generator:". The walkthrough under that listing says "The `run()`
    at `[1]` exhausts the generator", so the lead-in and the
    walkthrough had two verbs for one act.
  - The verb is found the way the adjective is: for each verb the
    scope gives the act that ends an object's use (consumes, spends,
    uses up, drains), write the verb of the section that taught the
    state.
  - A grep of both trees for `spent` in this sense now finds chapter
    15's "a spent manager", a context manager, and chapter 22's "a
    half-spent iterator".

**Home.** `cohesion` (Accrued patterns) | `super-prose` pass 4 | this
file. No tool lists the shape: for each sentence that describes a
relay, a delegation, a suspension, or a cleanup in general words, the
pass checks the chapter's headings for the section that taught it.

### R78. Take out the magic wand: "Python supplies X" says what has X, performs it, or produces it

**Test.** "Python" or "the language" is the subject of a verb of
delivery (supplies, provides, gives, delivers, does), or a sentence
ends on "automatically", "for you", or "on your behalf", and nothing
in the sentence says how the result comes about. Name the construct
that has it or performs it, or state the step. Cut the sentence when
the next one states the step, and cut the adverb when it is the only
wand.

**Keep when.** The sentence sets Python against another language or
against code the reader writes by hand; the verb is the step itself
("Python calls `__set_name__()`"); or a library has the named tool.

**Sightings.** 1, book-wide. Promoted by Bruce 2026-12-17 ("promote
C121 to a rule"); was C121. Bruce, the same day, after the chapter 22
sentence in R55: "watch out for places where it says 'Python supplies'
or similar, and see if you can take out the magic wand". The sweep
made 36 edits in 15 chapters and 4 Solutions files, Claude's choices.
Samples:
- `45`: "Python gives every asynchronous generator an `__aiter__()`
  and an `__anext__()`" -> "Every asynchronous generator has".
- `31`: "Python passes `self` automatically as the first argument.
  However, Python supplies `self` only when the lookup finds the
  function on the class." -> "the lookup finds a function on the class
  and binds it to the instance, which the call then passes as `self`."
- `22`: "The language calls both on your behalf." -> "A `for` loop
  calls both."
- `17`: "Python delivers that name automatically." cut, since the next
  sentence gives the `__set_name__()` call.
- `44`: "The language does the bookkeeping." -> "because two modules
  can define the same name without a conflict."
- Kept: `44` "A type system that verifies purity does the work for
  you" (approved wording, R43); `03` "Python builds its containers into
  the grammar", with the literals in the next sentence; `20` "what
  Python delivers", of OOP's promises; `35` "CPython interns
  identifier-like string constants automatically", beside
  `sys.intern()`; and the availability sentences ("Python provides
  three queue classes", "The standard library supplies whole modules").

**Home.** activate (Accrued patterns) | super-prose (pass 7) | this
file; R55 names the actor, and this entry shows the step.

## Candidates

One sighting each. Logged, not applied. A second sighting in a different
chapter promotes one; several capture rounds with no second sighting mean it
was a one-off, and it can be retired at Bruce's call.

### C1. Drop the universal form where the indefinite carries it

**Test.** "any X" or "whatever a X" where "a X" / "what the X" means the
same, because the sentence already quantifies ("an instance of any
subclass must work" -> "an instance of a subclass must work").

**Keep when.** The universality is the claim ("any exception, not only
`ValueError`").

**Sightings.** 2, both `24_Patterns--Template_Method` 2026-08-29, was
Claude-written (same chapter, so not yet independent):
- "an instance of any subclass must work in its place" -> "an instance of
  a subclass must work in its place"
- "trusting that whatever a subclass supplies still fits" -> "trusting
  that what the subclass supplies fits"

### C7. Give a bare comparative its noun

**Test.** "looks/seems/is [comparative]" ("looks stronger", "is
simpler") with the compared quality unnamed. Supply the noun the
comparative modifies.

**Keep when.** The noun is the previous sentence's subject and repeating
it would be padding.

**Sightings.** 1 (additive), `26_Patterns--Factory` 2026-09-01
(`40323f50`), was Claude-written:
- "Nesting the classes inside `factory()` looks stronger and is worse"
  -> "looks like stronger enforcement and is worse"

### C11. Cut "need(s) to" where the sentence describes rather than obliges

**Test.** "needs to VERB" / "need to VERB" describing what happens or
what is the case, not an obligation on the reader. Use the plain verb.

**Keep when.** The obligation is the claim ("every subclass must
supply a step", which R6 covers).

**Sightings.** 2, both `26_Patterns--Factory` 2026-09-01 (`40323f50`),
was Bruce-written (older draft) and Claude-written respectively:
- "the only other code in the system that needs to change" -> "the
  only other code that changes"
- "that's the only place you need to change the code" -> "that method
  is the only code you change"

### C13. Name a listing by its filename, not "the listing" or "this listing"

**Test.** "the listing" / "this listing" / "the example" as the subject
of a claim about a listing that has a `# name.py` header, where another
listing sits in the same section. Write the filename in code font.

**Keep when.** The filename was the previous sentence's subject, so
repeating it would be padding.

**Sightings.** 2, both `26_Patterns--Factory` 2026-08-31, was
Claude-written (same chapter, so not yet independent):
- (`d6144479`) "The listing keeps the plain names because" ->
  "`shape_factory1.py` keeps the plain names because"
- (`0b7ff81d`) "This listing keeps it because that is the form a
  factory-object design takes" -> "`shape_factory2.py` uses it to show
  the form a factory-object design takes"

### C16. Cut a sentence-opening locator on a sentence stating a general property

**Test.** "Here,", "In this example,", "As an example," opening a
sentence whose claim is about the pattern or design in general, not
about the adjacent listing ("Here, the steps must come in order, later
steps depend on earlier ones" is a claim about Builder). Delete the
locator, or move "here" to the end when the sentence does describe the
listing.

**Keep when.** The locator points at a fact of the adjacent listing.
Bruce kept four such openers in the same chapter ("Here `Triangle` has
just joined the hierarchy", "Here that argument is a string", "Here it
is a `Protocol`", "Here the table holds instances") and wrote a fifth
("Here, we create one factory object per `Shape` subtype:"). The
keep-when is the larger set; a sweep reads the sentence, not the word.
`27_Patterns--Function_Objects` 2026-09-16 adds one more keep: Bruce split "In
Python the action is a function, and a 'macro' is a list of actions"
into "In Python the action is a function. In this example, a 'macro'
is a list of actions:", a locator on the listing-specific claim only.

**Sightings.** 3, all `26_Patterns--Factory` (same chapter, so not yet
independent):
- 2026-08-31 (`2b18eed8`), was Bruce-written (older draft): "In this
  example, the setup and play are simple, but" -> "Setup and play are
  simple here, but"
- 2026-09-12 (`3e631333`), was Claude-written: "As an example, revisit
  the `Shape` hierarchy" -> "Consider the `Shape` hierarchy"
- 2026-09-15 (`a9ca27eb`), was Claude-written: "Here, the steps must
  come in order" -> "The steps must come in order"

### C17. In a decision list, state each condition as "When ..., action"

**Test.** A bulleted list whose items are shaped "condition: action"
with the condition a bare clause ("The choice is which arguments to
pass, not which class: write an alternative constructor"). Write "When
the choice is which arguments to pass, not which class, write an
alternative constructor."

**Keep when.** The item's lead is a label naming a thing rather than a
condition; R5 governs those.

**Sightings.** 1 (one list of six items), `26_Patterns--Factory`
2026-09-15 (`a9ca27eb`), was Claude-written:
- "A name maps to a class: use a dictionary." -> "When a name maps to a
  class: use a dictionary." (the colon survived on this item alone)
- "The choice is which arguments to pass, not which class: write an
  alternative constructor" -> "When the choice is which arguments to
  pass, not which class, write an alternative constructor"
- "You must choose several products together as a matched set: use
  Abstract Factory" -> "When you must choose several products together
  as a matched set, use Abstract Factory"
- likewise "Construction takes real work", "The interesting part of an
  object", "Construction is a genuine process"

### C18. A premise that is new information stands as its own statement, then "so" or "Thus"

**Test.** "If X, Y", "Since X, Y", or "Because X, Y" where X is the
first time the reader meets the fact. Write X as a statement and attach
Y with "so", or as its own sentence followed by "Thus, Y". The mirror of
R4, which fronts an already-established X with "Because".

**Keep when.** X was established earlier, so R4 applies. Narrowed
2026-10-11 (Bruce, at chapter 30's capture): when the claim's subject
is the paragraph's topic, the claim leads and the premise follows
with "because", even though the premise is new information.

**Sightings.** 4, 2 chapters (the second a narrowing rather than a
match, so not yet promoted):
- `30_Patterns--Observer` 2026-09-27 (`5d98cbbf`), from Bruce's
  paragraph note, the narrowing: "Iterating over an enum produces its
  members in definition order, so `list(Color)` is the cycle of
  colors." -> "`list(Color)` is the cycle of colors, because iterating
  over an enum produces its members in definition order." The
  paragraph is about `Color`'s cycle, so the claim leads.
- `26_Patterns--Factory` 2026-08-31, three (same chapter, so not yet
  independent):
- (`2b18eed8`), was Bruce-written (older draft): "If your program must
  call this factory whenever it needs one of your objects, then you
  change only the factory" -> "Your program must call this factory
  whenever it needs one of your objects, so you change only the
  factory"
- (`2b18eed8`), was Bruce-written (older draft): "Since every
  object-oriented program creates objects, and since you will likely
  extend your program by adding new types, Factory might be the most
  common design pattern." -> "Every object-oriented program creates
  objects, and you often extend that program by adding new types. Thus,
  *Factory* might be the most common design pattern."
- (`40323f50`), was Claude-written, R4's recorded keep-when: "Because
  the registry keys on `cls.__name__` alone, two classes that share a
  name ... overwrite each other" -> "The registry keys on `cls.__name__`
  alone, so two classes that share a name ... overwrite each other"

### C21. Cut the chapter roadmap paragraph; each sentence goes where its content is

**Test.** An opening paragraph whose sentences each say what a later
section will show ("*Command* appears first as a function, then as the
classic class-based form. ... A closing section keys the chain's
handlers by event type"). Delete it, and make sure each section states
the claim itself.

**Keep when.** None seen yet.

**Sightings.** 1 (removal), `27_Patterns--Function_Objects` 2026-09-16, was
Claude-written:
- the seven-sentence roadmap after the opening ("*Command* appears
  first as a function, then as the classic class-based form.
  *Strategy*'s function form gets the same fuller listing. ... and the
  list becomes an *event bus*.") -> deleted

2, `46_Effects--Stateless` 2026-11-17 (`4a441c90`), the second
chapter, the sentence-sized form, two sentences in The Simplest
Effect and one in the opening:
- Bruce: "awkward". "The work the Effect describes waits for a call to
  `run()`." -> cut. It previewed Nothing Runs Yet under a listing
  that does not show it: in `simplest_effect.py`, `n * 2` runs when
  `double(21)` is called, before `run()`.
- Bruce: "why are we introducing 'synchronous' here?" "A synchronous
  program calls it once, at the outermost edge." -> cut. It previewed
  Where to Call `run()`, which quoted it back ("That is the cost
  behind [\"a synchronous program calls it once ...\"]") and now
  states the rule itself: "Each `run()` call takes that time, so you
  call `run()` once, at the outermost edge of a program."
- Bruce's hand, the opening: "Stateless supplies the vocabulary for
  the requests and the driver that answers them." -> cut.
- The test, widened from the roadmap paragraph: a sentence that
  states a later section's point where the listing beside it cannot
  show it. Ask what on the page supports the sentence. If the support
  is in a later section, the sentence goes, and a later sentence that
  quotes it states the claim itself. Grep the scope for a link whose
  text is a quotation, `\["`.

**Promotion.** Proposed: two chapters.

### C23. Factor a property shared by two parallel sentences into one clause before them

**Test.** Consecutive sentences about parallel items that each restate
the same property ("`@event` makes a class a frozen data class and
...", "`@handler` makes a class a frozen data class too, ..."). State
the shared property once, in a clause introducing the pair, and let
each sentence carry only what differs.

**Keep when.** None seen yet.

**Sightings.** 1 (structural), `27_Patterns--Function_Objects` 2026-09-16, was
Claude-written:
- "A second version gives each side a decorator. `@event` makes a class
  a frozen data class and records it in `EVENTS`. `@handler` makes a
  class a frozen data class too, a function object whose fields are its
  configuration, and records in `HANDLES` ..." -> "A second version
  gives each side a decorator, both producing frozen data classes.
  `@event` records its class in `EVENTS`. `@handler` makes a function
  object whose fields are its configuration, and records in `HANDLES`
  ..."

### C24. A reader's action reads "To X, you Y", not "X-ing means Y-ing"

**Test.** A gerund subject with "means" and a second gerund, where the
subject is something the reader does ("Adding, removing, or reordering
handlers means editing a list."). Write "To add, remove, or reorder
the handlers you edit the `chain` list." The mirror of R15, which
takes "you" off a sentence about how the design behaves.

**Keep when.** None seen yet.

**Sightings.** 1, `27_Patterns--Function_Objects` 2026-09-16, was Claude-written:
- "Adding, removing, or reordering handlers means editing a list." ->
  "To add, remove, or reorder the handlers you edit the `chain` list."

### C27. Call an operation by the name its mechanism uses

**Test.** A synonym standing in for a term the section's API spells
("retire" for `warnings.deprecated()`'s deprecate). Use the API's word.
The inverse of R3, which keeps an identifier's word out of its ordinary
sense nearby.

**Keep when.** The synonym names a different act. The same edit
separated *replacing* an interface (the unsafe move) from *deprecating*
it (the mark that makes it safe).

**Sightings.** 1, `29_Patterns--Changing_the_Interface` 2026-09-16
(`f5a7b213`), was Claude-written:
- "## Retiring the Old Interface" -> "## Deprecating the Old Interface";
  "Retiring an interface is the unsafe move." -> "Replacing an
  interface you own is the unsafe move, because every caller was
  written against the old one."; "someone decided to retire this" ->
  "this should no longer be called"

---

### C28. "one X at a time", not "only one X ... at a time"

**Test.** "only one" and "at a time" in one clause with words between
them. Bruce (Only Shapes page): "'only one' is too far away from 'at a
time'." Drop `only` and move "at a time" next to "one".

**Keep when.** None seen yet.

**Sightings.** 5, all `19_Techniques--Concurrency`, 2026-10-04
(`c06fecc2`), the `only` sweep applying Bruce's rulings on the Only
Shapes page (one chapter, so not yet independent):
- "the interpreter-wide lock that lets only one thread run Python bytecode
  at a time" -> "that lets one thread at a time run Python bytecode"
- "so only one task holds it at a time" -> "so one task at a time holds
  it"
- "whose authors assumed that only one thread runs at a time" -> "whose
  authors assumed that threads run one at a time"
- "the event loop lets only one coroutine touch it at a time" -> "lets one
  coroutine at a time touch it"

### C29. "not only X but also Y" takes parallel halves, or "both X and Y"

**Test.** "not only X but also Y" where X and Y differ in kind (a noun
against a clause, a phrase against a sentence). Make the halves the same
kind, or write "both X and Y". Bruce marked the chapter 28 sentence
"garbled".

**Keep when.** The halves already match; most "not only ... but" pairs in
the book were kept.

**Sightings.** 2 (chapters 25 and 28), 2026-10-04 (`c06fecc2`), the `only` sweep applying Bruce's rulings on the Only Shapes page; thin, so held as a
candidate at the capture's suggestion:
- `27_Patterns--Function_Objects`: "The tests can then assert not only the
  root but also which finders ran." -> "The tests can then assert both the
  root and the names of the finders that ran."
- `24_Patterns--Template_Method`: "should expect to rename an occasional
  legitimate method, not only to catch misspellings" -> "should expect to
  catch typos and also to rename an occasional legitimate method"

### C31. Show the code the prose describes (additive)

**Test.** A sentence describes code in words ("becomes an awaitable
method", "the generated constructor takes the fields", "clears the
canvas") when the actual call or signature fits in a code span. Write
the code span: "a caller writes `await t.set_celsius(value)`".

**Keep when.** The code is longer than a line, or the listing holding
it sits directly beside the sentence.

**Sightings.** 3, one chapter (`30_Patterns--Observer`, 2026-10-11)
- "becomes an awaitable method" -> "a caller writes
  `await t.set_celsius(value)`"
- "the generated constructor takes the fields" -> "the generated
  `__init__(self, celsius: float)`"
- Bruce's hand: "clears the canvas" -> "calls `canvas.delete(\"all\")`"

4, `46_Effects--Stateless` 2026-11-17 (`4a441c90`), the second
chapter, the listing-sized form, Bruce: "that's surprising, the code
makes it look like it returns a Success. Maybe we need a second
example that expands this, showing the insides of SuccessEffect
somehow":
- "`success()` returns a `SuccessEffect`, a small class that
  implements that protocol with its own `send()` and `throw()`
  methods." stood under `simplest_effect.py`, whose only type is
  `Success[int]`. -> a new listing, `success_effect.py`, prints the
  object (`SuccessEffect(value=42)`), checks it against `Generator`,
  and drives it one step. The prose says why the annotation holds:
  `SuccessEffect` inherits from `Generator`.
- The test: a sentence that names a class or a method the listing
  beside it never shows, in a claim the listing's own annotation
  seems to contradict. `tip positional ARGS=--survey` lists the shape
  when the sentence opens on the name (`absent-subject`); this one
  held the name after the verb.

5, `44_Effects--Effect_Management` 2026-11-19, the third chapter, the
listing-sized form, Bruce: "perhaps we should show the example
instead of describing it":
- "The production version uses objects that read with `input()` and
  write with `print()`. Passing those objects instead changes what
  `greet()` does" stood under `greet_demo.py`, and no listing in the
  chapter held those objects. -> a new listing, `greet_console.py`,
  with a `Console` class and `greet(Scripted(), Console())`, then a
  text block with the interactive run of `greet(Console(),
  Console())`.
- The code the sentence described was exercise 1 ("Write the
  production bindings for `ask_tell.py`"), and its solution held the
  listing. Before a description becomes a listing, grep the chapter's
  Exercises and its Solutions file for the code: a listing that
  answers an exercise takes the exercise's place. Bruce chose to
  replace it, and exercise 1 is now a tracing layer written for
  `greet_console.py` (`Traced`), so exercises 2 to 5 keep their
  numbers.
- A listing that calls `input()` cannot run in the gate. The first
  form bent the listing to the gate: it bound `tell` to the `Console`
  and kept `Scripted` for `ask`, which gave it a `#:` marker, and the
  prose said why ("keeps `Scripted` for `ask`, because the book's
  listings run with no keyboard attached"). Bruce, the same day:
  "this is confusing". The reader had been promised the production
  binding and got half of it, with a reason from the book's build.
  The listing now ends `greet(Console(), Console())`, is listed in
  `tools/data/norun.txt`, and carries no marker. A text block shows
  the run, under "The program waits for you to type a name, here
  `Alice`:". A listing is what its lead-in says it is. When the gate
  cannot run it, the listing goes in `norun.txt` with its run as a
  text block, and no sentence tells the reader how the book is
  built. The one sibling, Solutions 46's "because the book's build
  runs its listings, and a call to `input()` in that run has no
  terminal from which to read", became "so it runs without waiting
  at the keyboard".
- The test for the listing-sized form: a sentence says what "the
  production version", "the real implementation", or "the other
  version" does, and the page has no listing of it.

6, `47_Effects--Stateless_in_Practice` 2026-12-12, the exercise-sized
form. A find of Claude's in the reader's read of "What Retry Cannot
Judge" (the report of `d50d5321`), run at Bruce's "do the
suggestions", and not counted toward promotion:
- "A missing article stays missing between attempts, so `screened()`
  catches `NoArticle` along with `NotInteresting`" and "`retry()`
  tries again after an `Unavailable`, until the schedule runs out"
  stood under `retry_screened.py`, which runs `screened()` under the
  `WEATHER` feed alone. No listing in the chapter and no exercise ran
  either case. -> exercise 15 runs `retry(three)(screened)` under
  `STOCKS` with `EMPTY` and under `DeadWire`, and the second claim
  carries "(see exercise 15)".
- The test for the exercise-sized form: a walkthrough sentence says
  what the listing's function does with an input the listing never
  passes. Grep the chapter's listings, its Exercises, and its
  Solutions file for a call that passes that input. When none does
  and the section's argument needs the output on the page, the repair
  is the listing (sightings 4 and 5). Otherwise it is an exercise at
  the end of the chapter's list, so that no exercise number moves,
  with "(see exercise n)" on the claim.
- Probe the run before writing the exercise. Its outputs become the
  solution's `#:` markers and its "Done when" (here one `feed:
  fetching` line and `no article on that topic`, and a `RetryError`
  that holds three `Unavailable` errors).
- A solution cannot import a chapter listing whose demo code runs at
  import, so `exercise_15.py` copies `screened()`, and its hint tells
  the reader to copy the function and why.

7, `45_Effects--Generators` 2026-12-17, both forms at once. Bruce's
outline for a talk on generators listed "examples using the same
generator and different drivers: a dictionary, input(), a test", and
the book had the first. He asked for listings of the other two, "and
consider where they might fit in the book", and approved both places.
Claude chose the places, so it is not counted toward promotion:
- "Swapping `drive()`'s dictionary for a database, or for `input()`,
  changes `drive()` and leaves `interview()` as it is." was
  Claude-written. The chapter had a listing of neither driver, and it
  had no test. -> a new section, "A Test Is a Driver", whose
  `test_interview.py` calls `next()` and `send()` itself, and an
  `input()` driver as the third part of exercise 2, with "(see
  exercise 2)" on the sentence.
- Which version goes on the page: the one that adds a fact. The test
  does, since it takes `drive()`'s place. The `input()` driver repeats
  `drive()` with one line changed, so it went to the exercise where
  that line is the lesson. Exercise 2 is about a `StopIteration` that
  can come from the answers or from the conversation, and `input()`
  raises an `EOFError`.
- An exercise that gains a part gains it in its hint and its "Done
  when" too. The trial run had changed the statement and the solution
  alone, and every gate passed.
- Scale: a grep of both trees for "swap", and of the chapters for
  "production version", read as a list with eight read in context,
  finds one sibling, in `42_Functional--Error_Handling`: "A production
  version takes the exception types to catch as an argument and lets
  the rest propagate." Exercise 4 there builds that version, and the
  sentence carried no pointer to it. Reported to Bruce, who approved
  the repair the same day: "(see exercise 4)" on the sentence. The
  chapter's one mention of the exercise had come 200 lines later, in
  The returns Library.

**Promotion.** Proposed: three chapters.

**Home.** this file; the deep-review skill (teaching) if promoted;
cohesion (Accrued patterns) and super-prose (pass 4) for the
listing-sized form.

### C32. An untaken design alternative is conditional, and its downstream exception is cut

**Test.** A sentence describes a design the listing on the page does
not take, in the indicative ("has no list of listeners", "can hold a
`Broadcaster`"), or follows a hypothetical failure past its first
consequence to the exception that then fires ("and `attach()` raises
an `AttributeError`"). Write "would" or "could", and end at the first
consequence.

**Keep when.** The exception is the point: the sentence exists to show
which error the reader sees.

**Sightings.** 3, one chapter (`30_Patterns--Observer`, 2026-10-11)
- Bruce's hand: "A `@dataclass` `Thermometer` has no list of listeners,
  and `subscribe()` raises an `AttributeError`" -> "A `@dataclass`
  `Thermometer` would have no list of responders"
- Bruce's hand: "can hold a `Broadcaster`" -> "could use composition"
- "If you remove that call, ..., and `attach()` raises" -> the second
  half cut

**Home.** this file.

### C34. Lay out a compressed consequence as steps (additive)

**Test.** A sentence carries a situation, what it would require, and
what follows, in one chain ("so one call to several responders could
produce several answers, or none"), or states an obligation as a lapse
("a caller can forget to make the call"). Write the situation, then
what it requires, then what follows until that is met. The paragraph
form (2026-11-13): a paragraph argues from a situation to a
consequence, every sentence in it is short and true, and the steps
between the sentences are missing. Find each "must", "cannot", and
"so", and ask what fact licenses it and whether that fact is on the
page. A "must" with no reason becomes the fact and its cases. A
"cannot" becomes the failure the reader can picture. A term comes
after the sentences that say what it consists of, never before them
with a colon. The scenario states every condition the argument uses.
Probe each step with a counterexample before writing it.

**Keep when.** The consequence is one step, and the sentence states it.
A step the chapter has taught by name needs no second telling.

**Sightings.** 4, two chapters. The second chapter makes this a
proposed promotion, which is Bruce's call.
- `45_Effects--Generators` 2026-11-13, was Claude-written, Bruce:
  "make this paragraph easier to understand", the paragraph form.
  The argument skipped four steps:
  - "One of the two must call the other." A "must" with no reason and
    no count. -> "Either the consumer calls the producer to get each
    value, or the producer calls the consumer to deliver it." The
    scenario gained the three conditions the argument rests on:
    "Consider two ordinary functions in a single thread: a producer
    that computes a series of values, and a consumer that uses each
    value before the producer computes the next", in place of "a
    consumer that uses them one at a time". Each condition answers a
    counterexample. A producer that returns a list is called once and
    keeps its loop. Two threads and a queue keep both loops, and so
    do two `asyncio` tasks. With the scenario scoped, "Without
    generators" came off the case sentence.
  - "the producer starts at its first line on every call, so you
    cannot write the producer as a loop." A "cannot" with no picture
    of the failure. -> "As the called function, the producer starts
    at its first line on every call, so a loop in the producer starts
    over each time."
  - "You write it as a state machine: variables that hold the loop's
    locals and its position, and code that reads them on every call
    to find where to continue." The term came first and its content
    followed in a colon list. -> "To continue where the previous call
    stopped, the producer keeps that loop's position and locals in
    variables that outlive a call. Each call begins by reading those
    variables. A function written that way is a state machine."
  - "so a producer written as a generator is a loop too." The reader
    had to recall which case and which other loop. -> "When the
    consumer calls a producer written as a generator, both keep their
    loops."
  "As the caller" and "As the called function" give the consumer and
  the producer the role nouns of the paragraph above. One paragraph of nine
  sentences became three paragraphs of three, seven, and two (R29:
  the situation, the case walked, the resolution).
- Why the passes missed it: every sentence was short, active, and
  literal, and every inference was true once the missing steps were
  supplied. No pass in super-prose walks an argument and asks what
  licenses each "must", "cannot", and "so". The clarity agent's brief
  lists "compressed reasoning that skips a step", and that agent is
  no part of super-prose. Whoever wrote the argument knows the
  missing steps, so a reread by the writer confirms it. The paragraph
  had drawn five flags from Bruce in one day ("its loop", "the called
  side", "'each' vague", "'each' and 'its'", "what difference"), and
  each repair changed the flagged phrase. After a second flag on one
  paragraph, read the paragraph as an argument and rewrite it whole.
- Bruce's hand: "so one call to several responders could produce
  several answers, or none" -> three sentences: the situation, the
  rule a return value would require, and what returning `None` removes
- "a caller can forget to make the call" -> the obligation (the client
  must call `announce()`) and "Until it does, the responders hold
  stale data."
- Bruce's hand: the `fields()` paragraph laid out runtime first, then
  the checker's view
- `46_Effects--Stateless` 2026-11-16, three flags on one paragraph of
  the chapter's opening within minutes ("Besides its result,": "awkward";
  "go out on": "awkward"; "every generator has.": "awkward"). After
  the second, the paragraph was read whole, as this entry says to:
  "Besides its result, an Effect's type declares two things: the
  dependencies the Effect needs and the ways it can fail. Both go out
  on the yield channel that every generator has. [Stateless in
  Practice] builds examples with both." -> "An Effect's type declares
  three things: the dependencies the Effect needs, the ways it can
  fail, and the result it produces. The Effect yields its requests for
  dependencies and its failures, and it returns its result. [Stateless
  in Practice] builds examples that combine dependencies and
  failures." The paragraph was a description, with no "must" to walk,
  and the same reading applied: say what the paragraph is for (what
  the type declares, and how the generator carries each part), then
  give each part its sentence and its verb. The opener is R71. "Go
  out on the yield channel" is chapter 45's phrase for a channel's
  direction, set against "comes back", and it stays there; here the
  Effect had no verb, and "yields" and "returns" are the verbs the
  reader was taught. "That every generator has" restated chapter 45
  and went with the sentence.

**Home.** straighten (Accrued patterns) | super-prose (pass 3) | this
file; the deep-review skill (teaching) if promoted.

### C35. A concrete instance in parentheses beside an abstract noun (additive)

**Test.** An example sentence uses an abstract noun ("a widget", "its
event") with no concrete instance in the sentence. Add one in
parentheses: "a widget (like a button)".

**Keep when.** The noun is a term the chapter defines, so the reader
already has its instances.

**Sightings.** 1 (`30_Patterns--Observer`, 2026-10-11, Bruce's hand;
thin): "a widget keeps a list of handlers and calls each one when its
event arrives" -> "a widget (like a button) keeps a list of handlers
and calls each one when its event (a button press) arrives"

**Home.** this file.

### C36. Cut a trailing restatement of the clause's own contrast

**Test.** The sentence ends on "instead", "too", or an "as the X"
comparison, and deleting it leaves the meaning unchanged because an
earlier clause already carries the contrast: a closing "instead" after
an "If you swap" clause, a trailing analogy "as the `else` for the rows
above it" after "belongs last in its group". Kin to R32's trailing tag,
which gets its own clause; this one is a repeat and is cut.

**Keep when.** The tag carries the contrast on its own, with no earlier
clause stating it.

**Sightings.** 2, one chapter (`31_Patterns--State_Machines`,
2026-10-19)
- "If you swap the row order, the same input reports `UNAVAILABLE`
  instead." -> "If you swap the rule order, the same input reports
  `UNAVAILABLE`."
- "A row whose condition is `None` matches every time, so it belongs
  last in its group, as the `else` for the rows above it." -> "A rule
  whose condition is `None` matches every time, so it belongs last in
  its group."

**Home.** this file.

### C38. Name and link the rule a sentence applies (additive)

**Test.** A sentence states a consequence that holds only because of a
rule the chapter stated in an earlier section ("the first rule whose
condition passes wins"), and nothing in the sentence points at that
rule. Open with the rule's name, linked to the section that states it.

**Keep when.** The rule was stated in the paragraph just above.

**Sightings.** 1 (`31_Patterns--State_Machines`, 2026-10-19): "The
first row whose condition passes wins, whether or not a lower row
matters more." -> "By the engine's [ordering rule](#the-engine), the
first rule whose condition passes wins, whether or not a later rule
matters more."

**Home.** this file.

### C39. An effect names which way it cuts

**Test.** A sentence reports a change in what a tool or program does
("The `invalid-argument-type` report above disappears"), and a reader
cannot tell from the paragraph whether the change is wanted (Bruce: "is
this a good thing or not? unclear"). Say whether it is the gain or the
loss by naming the consequence. Kin to R36, where a capability describes
its use.

**Keep when.** The paragraph's next sentence states the consequence.

**Sightings.** 1 (`31_Patterns--State_Machines`, 2026-10-19, A Vending
Machine): "The `invalid-argument-type` report above disappears." ->
"The `Column`/`choose_row()` mismatch above then passes the checker. At
runtime `choose_row()` stores a `Column` in `self.row`, so the machine
carries on with a wrong selection."

**Home.** this file.

### C40. Give an elided noun its noun back

**Test.** A stand-in for a noun ("one", "others", "the third", "any of
them", "every callee") whose noun is in an earlier sentence, in a
sentence that makes a claim the reader must check against that noun.
Repeat the noun. Differs from R12, which fires only where a competitor
exists; here the stand-in is unambiguous but still makes the reader
reconstruct it.

**Keep when.** The noun is the subject of the sentence just before and
repeating it would be padding (R12's keep); "one" as a count ("one
Effect").

**Sightings.** 4, one chapter, Bruce's hand (approved as P4 on the
chapter 44 page, 2026-10-21)
- `44_Effects--Effect_Management` 2026-10-21 (the edit-start-44 pass, approved on the fault-review page):
  "One reading stops being enough as soon as the function calls others"
  -> "Reading a single function stops working when that function calls
  other functions"
- "A test installs one that returns a known name, and the same
  `greet()` runs" -> "A test installs a handler that returns a known
  name, so `greet()` produces the same result for each test run"
- "Knowing every one of them means reading every callee" -> "reading
  the code for every callee"
- "The third is an exception" -> "The third kind of Effect is an
  exception"

**Home.** this file.

### C41. A colon that names an item follows its noun directly

**Test.** "<noun phrase promising an item>, and <clause>: <item>". Move
the clause out to its own sentence; the colon now follows the noun.

**Keep when.** None seen yet.

**Sightings.** 1 (approved as P5 on the chapter 44 page, 2026-10-21)
- `44_Effects--Effect_Management` 2026-10-21 (the edit-start-44 pass, approved on the fault-review page):
  "Python tracks one Effect in function signatures, and enforces that
  tracking on every caller: `async`." -> "Python tracks one Effect in
  function signatures: `async`." with the enforcement as its own
  sentence after

**Home.** this file.

### C43. When the prose explains one of a listing's parallel parts, name each of them (additive)

**Test.** The prose says what one member of a parallel pair in the
listing above does ("the `ask` handler says that `ask` means ...") and
the listing has a sibling of the same shape the prose never names.

**Keep when.** The siblings are identical in all but name and the
paragraph says so ("each of the three layers wraps its call the same
way").

**Sightings.** 1 (additive), Bruce's request "name the other handler as
well" (approved as P7 on the chapter 44 page, 2026-10-21)
- `44_Effects--Effect_Management` 2026-10-21 (the edit-start-44 pass, approved on the fault-review page):
  "In `main()`, the `with fun ask(prompt)` handler decides that `ask`
  means ..." -> "... says that `ask` means ..., and the `with fun
  tell(message)` handler says that `tell` means \"print the message.\""

**Home.** this file; the deep-review skill's teaching pass if promoted.

### C44. Before stating a loss, state what persists (additive)

**Test.** A main clause "X can no longer Y" or "X cannot Y" that closes
a comparison with an earlier design, where the earlier design's cost
(the bookkeeping, the parameter threading) is still paid under the new
one and the paragraph does not say so.

**Keep when.** The persisting cost is in the previous sentence; the
loss is the whole point and nothing persists.

**Sightings.** 1 (additive), Bruce's hand (approved as P8 on the chapter
44 page, 2026-10-21)
- `44_Effects--Effect_Management` 2026-10-21 (the edit-start-44 pass, approved on the fault-review page):
  "The type checker can no longer verify it." -> "You must still do the
  bookkeeping, but the type checker can no longer verify it."

**Home.** this file.

---

### C46. State that survives a suspension or a call boundary is "preserved", not "held"

**Test.** "holds" (or "keeps") has state as its object, and the
sentence's point is that the state lasts across a gap: a suspension, a
return, a later call ("A suspended generator holds its frame"). Write
"preserves". "Holds" reads as containment at one moment and leaves the
lasting to inference.

**Keep when.** The sentence is about containment, not duration ("the
table holds classes", "a record holds its fields").

**Sightings.** 1, `45_Effects--Generators` 2026-10-23 (`ce27e8ec`),
Bruce chose the word ("or 'preserves'", over "retains") and confirmed it
("preserves says it better"):
- "A suspended generator holds its frame:" -> "A suspended generator
  preserves its frame:" (later "preserves two things:", see R68)

**Home.** this file only.

### C47. Close a pair word's phrase before the next clause starts

**Test.** A word that promises a pair ("between X", "both X", "either
X", "neither X") whose own phrase holds no "and"/"or"/"nor", followed
by that conjunction with no punctuation or verb between, and then a
noun phrase that is the next clause's subject. The reader takes the
noun phrase as the pair's second half and backs up at its verb:
"keeps state between values and the consumer has a loop of its own".
Repair by closing the phrase before the conjunction ("from one value
to the next while the consumer has"), by a comma plus "so"/"while"
that states the relation, or by repeating the pair word ("between
machines and between Python builds"). `tools/sentence_shapes.py`'s
`[PAIR]` rule finds the shape (`tip sentence-shapes`, in `tip prose`).

**Keep when.** A verb sits between the pair noun and the conjunction
("both forms keep the result and the name": "keep" has settled "both"
as a determiner), or a verb follows the conjunction at once ("leaves
both loops in one step and skips `else`"): the misreading never forms,
or ends within a word. A complete pair that happens to be a subject
("neither the class nor the instance holds") is the ordinary
construction.

**Sightings.** 1 marked by Bruce, `45_Effects--Generators` 2026-10-26
(`33d228b9`), was Claude-written ("kind of jumbles together"):
- "The problem appears whenever the producer keeps state between
  values and the consumer has a loop of its own." -> "The problem
  appears whenever the producer keeps state from one value to the next
  while the consumer has a loop of its own."

The same-day book sweep (`d957111a` and the `[PAIR]` commit) found
and fixed seven more, which count as the detector's sightings rather
than Bruce's: `47_Effects--Stateless_in_Practice` ("both appliances are
a `HeatSource` and ZIO must report" -> ", so ZIO must report"),
Solutions 04 ("for both strings and `int()` returns" -> ", while
`int()` returns"; "satisfies both conditions and the two blocks do" ->
"while the two blocks do"), Solutions 22 ("between machines and
Python builds" -> "between machines and between Python builds"),
Solutions 35 ("to both and leave `tile()` alone" -> "to `Symbol` and
`SPECS`, leaving `tile()` alone"), Solutions 45 ("under both drivers
and each returns" -> ", and each driver returns"), Solutions 47
("accepts both factories and `ty` passes" -> ", `ty` passes,").

**Home.** this file only | `tools/sentence_shapes.py` `[PAIR]`.

### C48. Don't name the listing in the sentence that introduces it

**Test.** A paragraph that ends directly above a listing names that
listing's file in a code span ("`color_count.py` walks a nested
dictionary of plants", "In `framework.py`, `run()` is the template
method"), and the listing's own path line repeats the name one or two
lines later. Drop the name and let the subject be the thing the
sentence describes: the function ("`run()` is the template method"),
"This example", "the solution", "one module". A rule of the R7 family:
R7 cuts the sentence that only points, R31 points with "Here,", and
this one cuts the name from a sentence that otherwise stays.

**Keep when.** The name is the claim: the file does not exist yet
("At this point `palindrome.py` does not exist"), the name is a
convention ("A directory has at most one `conftest.py`"), the sentence
names the chapter's file and the listing below is a changed copy
("The chapter's `research.py` and the doubles ... appear here",
"`registry_demo.py` imports `Shape` ... The unchanged demo therefore
prints `[]`"), the name matches a harness entry (`norun.txt`), or the
module name is what later listings import from ("`steps.py` gathers
the three steps the rest of the chapter chains").

**Sightings.** 1 marked by Bruce, `45_Effects--Generators` 2026-10-27
(`1ce4fce1`), was Claude-written ("gives the name before the listing
of the same name"):
- "`color_count.py` walks a nested dictionary of plants, yields the
  path to each plant, and returns a count of each color:" -> "This
  example walks a nested dictionary of plants, ..." (Bruce's wording;
  my first pass wrote "This one")

The same-day sweep read the 19 paragraphs of that shape in both trees
and changed 13 in ten files, keeping the six listed above: chapters
07, 18, 19, 22 (two), 24 (three), 42, 44, Solutions 15, 18, and 38
(two). The sweep's edits count as the detector's sightings, not
Bruce's.

**Home.** this file only.

---

### C50. A part noun names its owner when a second owner is on the page

**Test.** "the body", "the loop", "the call", "the result" stands for a
part of one thing while a second thing with the same kind of part is in
the paragraph: a driver function beside a generator, an ordinary
function beside a generator function, two generators. Name the owner:
"the generator body", "`watch()`'s body", "`luring()`'s body", "the
innermost body". The pointer cousin is R12. A heading has no previous
sentence to supply the owner, so there the owner itself stands in for
the part: "An Exception Raised in the Generator", not "in the Body".

**Keep when.** The previous sentence names the owner and nothing else
with a body is on the page; "its body" with one candidate; "the body of
its loop".

**Sightings.** 1 (nine sites in one chapter), `45_Effects--Generators`
2026-11-01 and 2026-11-04, Bruce: "which body?", "look through the
chapter to find places where 'generator body' would be more
illuminating", and on a heading, "'Body' is vague":
- heading (2026-11-04, `f55d274f`): "### An Exception Raised in the
  Body" -> "### An Exception Raised in the Generator"
- "In both `[1]` and `[2]`, the body ends at the `yield`" -> "the
  generator body ends at the `yield`"
- "It starts the body with `next()`" (a paragraph opening "A driver
  function runs the generator") -> "It starts the generator body with
  `next()`"
- "`next()` runs the body after `watched = watch()` has bound the name"
  (after a sentence about functions in general) -> "`next()` runs
  `watch()`'s body after ..."
- "The exception belongs at the point where the body stopped" (two
  generators paused) -> "where the innermost body stopped"

2, the same chapter 2026-11-15 (`46841ec0`), was Claude-written, from
the antecedents pass on The Suspended Frame, a paragraph with a
generator's body and a loop's body:
- "C# and Kotlin compile the body into a state-machine class" ->
  "compile the generator's body into a state-machine class"
- "so the iterator keeps its frame on the call stack while the body
  runs" (one clause after "the loop body becomes a `yield` function")
  -> "while the loop body runs"
- The same subsection, Bruce's hand (`8c183f7f`), the owner of a
  construct: "ES2015 made generators standard, with `yield*` for
  `yield from`." -> "with `yield*` for Python's `yield from`
  behavior." The paragraph is about JavaScript and sets a Python
  keyword beside JavaScript's, and PHP, two sentences on, has a
  `yield from` of its own. A construct set beside its counterpart in
  another language takes the language's name, as a part takes its
  owner's.

**Home.** antecedents | this file.

### C51. A statement whose output shows only that execution continued is replaced by one that shows the effect (listing)

**Test.** A listing ends a demonstration with a `print()` of a constant
("closed", "done", "after") whose only information is that the program
reached that line. Replace it with a read of the state the operation
changed (`inspect.getgeneratorstate(g)`), a `finally` that prints when
it runs, or the operation's return value, so the output shows what the
operation did.

**Keep when.** Reaching the line is the claim: a listing showing that a
call returns at all, or that an exception was caught before this point,
and the prose says so.

**Sightings.** 1, `45_Effects--Generators` 2026-11-01, Bruce: "this seems
meaningless. Is there some better way to demonstrate close()?":
- `g.close()` / `print("closed")` / `#: closed` -> `g.close()` /
  `print(inspect.getgeneratorstate(g))` / `#: GEN_CLOSED`, and a
  `finally: print("finished")` in the generator so both runs show the
  exception passing through the body.

**Home.** listing-design (a seventh question) | this file.

### C52. Parallel runs in one listing start with the same statements (listing)

**Test.** A listing shows two or more runs that differ in one operation,
and the statements before that operation differ in a second way
(`print(next(g))` in one run, bare `next(g)` in the other), so the
output differs for a reason the listing is not about. Write the shared
part identically, dropping the output the point does not need.

**Keep when.** The difference in the setup is part of the point and the
prose names it.

**Sightings.** 1, `45_Effects--Generators` 2026-11-01, Bruce: "why does
this output two lines ... And the same thing later only one":
- run 1 `print(next(g))` with `#: started` `#: paused`, run 2 `next(g)`
  with `#: started` -> both runs `next(g)` with `#: started`; the
  yielded string then went unused and became a bare `yield` with
  `Generator[None]`.

**Home.** listing-design | this file.

### C53. The colon that introduces a listing sits on the sentence that says what the listing shows

**Test.** Two sentences lead into a listing, and the colon is on the
first, which states a claim, while the second describes the mechanism
the listing demonstrates. Give the claim a period and end the mechanism
sentence with the colon, so the colon points at what follows it. A
cousin of R21 (a colon joining a claim to its explanation) and R31
(pointing at the adjacent listing).

**Keep when.** One sentence leads in.

**Sightings.** 1, `45_Effects--Generators` 2026-11-01, Bruce: "This should
be two sentences, with the colon at the end of the last one":
- "An exception can travel the opposite direction too, from the
  generator into the driver: a `raise` in the generator body leaves the
  generator through whichever call resumed it." -> "An exception can
  travel the opposite direction too, from the generator into the
  driver. A `raise` in the generator body leaves the generator through
  the call that resumed it:"

**Home.** this file only.

### C54. A trailing "instead" goes where the sentence already names the alternative

**Test.** The sentence ends on "instead" (not "instead of"). Delete the
word and reread with the sentence before it. If the reader still knows
this option replaces the earlier one, the word was repeating what the
structure says. The usual carriers: a condition parallel to the previous
sentence's ("When the driver has the answer, it calls `send()`. When the
driver has a failure, it calls `throw()`"), an "In `a.py` ... In `b.py`"
pair, a "not" or "rather than" in reach, a listing after the colon that
shows the replacement, a verb that means replacement ("skip", "shadow",
"discards" against "raises").

**Keep when.** A "rather than" clause that is the one place the
passage states the alternative, most often a clause set against a
clause of the same form ("what the system does rather than how to
build it"). "instead" is the only word saying a substitution
happened, so that without it the new thing reads as an addition:
"`@dataclass` sets `__hash__` to `None` instead" (a reader would
otherwise think it also inherits the default), "so a named constant in a
`case` silently captures instead". A sentence-opening "Instead," that
joins two paragraphs whose contrast is otherwise unmarked. An exercise
statement. When deletion leaves the sentence ambiguous, name the
contrast: "If a `StopIteration` propagates out of the body instead" ->
"If the body raises a `StopIteration` of its own".

**Sightings.** 1 flag, then a book sweep the same day (2026-11-01,
Bruce: "is this necessary? Sweep the book for similar usages"): 104
bare "instead" sites read, 39 deleted, 1 rewritten, about 35 kept, 28
exercise statements left. Keeps were the majority outside the
parallel-condition shape.
- `45_Effects--Generators` 2026-11-01, was Claude-written (same day):
  "When the driver has a failure instead, it calls `throw()` with the
  exception" -> "When the driver has a failure, it calls `throw()` with
  the exception"
- `45_Effects--Generators`: "In `yield_from_nested.py`, a `yield from`
  in `survey()` receives that `Result` instead:" -> "... receives that
  `Result`:"
- `22_Patterns--Iterators`: "so the list habit `odd_squares[:5]` raises
  a `TypeError` instead." -> "raises a `TypeError`." ("defines no
  `__getitem__()`" carries the contrast)
- `19_Techniques--Concurrency`: "but not to the OS. Instead, control
  goes to the *event loop*" -> "Control goes to the *event loop*"
- `46_Effects--Stateless` 2026-11-16, was Claude-written, Bruce on
  "rather than how the body reads.": "awkward". The same tag with
  "rather than" and a clause: "The annotation describes that returned
  object rather than how the body reads." -> "The annotation
  describes that returned object." The paragraph had made the
  contrast three sentences up ("Python decides generator-function
  status from the body alone"), so the deletion test passed. The tag
  also set a noun phrase against a clause, and its "reads" is a
  figure for what the body contains.
- The book read, the same day: the 6 other "rather than
  how/what/when/whether ..." clauses in 5 files. None rewritten, six
  kept. In each the tag is the one place the passage states the
  alternative, so the deletion test fails, and four of the six set a
  clause against a clause of the same form:
  - `21_Patterns--Design_Patterns`: "describing what the system
    does rather than how to build it" (analysis against design is
    the sentence's claim).
  - `38_Patterns--Simulation`: "when the room enters the queue,
    rather than when it leaves, so each room enters the queue once"
    (the "so" clause follows from the choice between the two).
  - `14_Techniques--Decorators`: "it asks what kind of value arrived
    rather than whether one arrived" (the next sentence is the
    failure that difference causes).
  - Solutions 18: "it says what the result is rather than how the
    parts accumulate" (`join()` against the `+=` loop).
  - `07_Foundations--Classes`: "the method runs at the first read
    rather than when the constructor runs". Without the tag the
    clause repeats "created on first use"; the constructor is the
    new information. It sets a phrase against a clause, the one
    close call of the six.
  - `21_Patterns--Design_Patterns`: Alan Kay's sentence, a
    quotation.

**Home.** CLAUDE.md (a bullet before "Prefer the positive statement",
2026-11-01) | `super-prose` pass 2 and the `positive` skill's Accrued
patterns (since 2026-11-16) | this file. Not a watch word: a bare scan
would list 400 "instead of"s, and the shape is a per-sentence judgment.

### C55. "same" with nothing to compare against is a pointer; write the pointer

**Test.** The sentence has "the same X" (or "this same X"). Ask what
second thing "same" compares X with. If there is none, because X has one
referent on the page and the sentence makes no identity claim, "same"
is standing in for "the", "that", or "its" and saying "the one I just
mentioned". Write that pointer, or the noun's owner: "At `[2]`, the
same `yield` raises `GeneratorExit`" -> "its `yield`" (one `yield` in
`pause()`); "The same directory reaches pytest" -> "That directory";
"uses this same self-registration" -> "uses this self-registration".

**Keep when.** "same" carries a claim, which is most of the time:
identity against a possible copy or second instance ("returns the same
`cls` it received", "reads the same list"), a comparison whose second
term is implied but real ("for the same reason `bump()` does", "the
same figure the CPU-bound version produces", "The same approach isolates
a database"), an unchanged input against a changed output ("the same
command reports:", "The same call works from outside the class"), a
relation between two things in the sentence ("a package of the same
name", "in the same file"), the idioms ("the same way", "stays the
same", "at the same time"), a quotation, an exercise statement.

**Sightings.** 1 flag, then a book sweep the same day (2026-11-01,
Bruce: "I think 'same' is redundant here. I'm pointing this out because
I'd like you to learn from it and apply that learning throughout the
book."). Of about 1339 "same" lines, 194 had no comparison word or
idiom in the sentence; four Opus agents and the session read those 194
and changed 6, keeping 183 and leaving 5 exercise or quote sites. The
fault is rare and specific; the sweep's filter (no "as", "that",
"than", "both", "each", "two", "and" in the sentence) is in the
session's `same_survey2.py` and is the shape a survey rule would use.
- `45_Effects--Generators` 2026-11-01, was Claude-written (same day):
  "At `[2]`, the same `yield` raises `GeneratorExit`." -> "At `[2]`,
  its `yield` raises `GeneratorExit`."
- `26_Patterns--Factory`: "[Pattern Refactoring] uses this same
  self-registration." -> "uses this self-registration."
- `14_Techniques--Decorators`: "The same `__get__()` makes them work on
  methods" -> "That `__get__()` makes them work on methods"
- `17_Techniques--Metaprogramming`: "The same directory reaches pytest
  through `pythonpath`" -> "That directory reaches pytest ..."
- `Solutions/43_Functional--Confidence`: "The same `[]`-returning
  function passes it too." -> "The `[]`-returning function passes it
  too." ("too" compares)
- `45_Effects--Generators` 2026-11-09, Bruce on "the same
  `RuntimeError`, `generator ignored GeneratorExit`": "same as what".
  A second shape: the comparand exists (the run of `stubborn()` in the
  listing above) but the sentence leaves it unnamed, and an appositive
  after the noun reads as the second term. Repair: name the comparand.
  "`close()` raises the same `RuntimeError`, `generator ignored
  GeneratorExit`." -> "`close()` raises a `RuntimeError` with the
  message shown for `stubborn()`, `generator ignored GeneratorExit`."

**Home.** CLAUDE.md (a bullet before "Prefer the positive statement",
2026-11-01) | `[SAME]` survey rule in `tools/sentence_shapes.py` (same
day) | antecedents (a pointer word in disguise) | this file.

### C57. A present perfect in a time clause is the simple present

**Test.** "has" or "have" plus a participle inside a clause opened by
"before", "after", "when", "once", "until", or "whenever": "before the
generator has yielded its last value", "when every generator beneath it
has finished", "after `watched = watch()` has bound the name". The
subordinator already orders the two events, and present narration keeps
one tense, so write "yields", "finishes", "binds". `tip past-tense
ARGS=--survey` lists the shape as `[PERFECT]` (`tools/past_tense.py`,
2026-11-04); the book had 41 sites that day. The activate skill's tense
category has the pattern.

**Keep when.** The perfect carries a completed state the present loses
("reads `counter` after the previous lock holder has written it", where
the completed write is the point). A perfect outside a time clause ("the
answers it has received", "has entered no `try` statement") is judged by
the standing-behavior test instead.

**Sightings.** 1, `45_Effects--Generators` 2026-11-04, was
Claude-written, Bruce: "'has yielded' can just be 'yields'. I thought we
had captured this kind of thing somewhere in super-prose":
- "before the generator has yielded its last value" -> "before the
  generator yields its last value"
- same pass: "when every generator beneath it has finished" -> "when
  every generator beneath it finishes"; "after `watched = watch()` has
  bound the name" -> "after `watched = watch()` binds the name"; and
  outside a time clause, "A generator that returns from a `case` has
  moved to a new state" -> "moves to a new state"

**Home.** activate (Accrued patterns) | `tools/past_tense.py`
`[PERFECT]` | this file.

### C58. A state verb says where the thing stopped or what it waits for

**Test.** A clause whose verb names a state of rest ("is waiting",
"waits", "is pending", "is idle", "sits", "is suspended", "is paused")
and ends on that verb: "to the generator that is waiting", "the `yield`
that is waiting". The verb reports that the thing does nothing and stops
before the one fact the reader can picture, which is where it stopped or
which event resumes it. Ask "waiting where, or for what?" and write the
answer, with the state verb the chapter taught: "the generator paused at
the innermost `yield`", "the `yield` where the inner generator waits",
"waits for the third answer". Bruce reads the bare form as passive: the
clause is active in grammar and has no action in it. No tool lists the
shape: `tip passive` needs a passive auxiliary, and the activate skill's
relative-clause and progressive rules both exempt a clause with a real
actor in a state that is mid-flight.

**Keep when.** The place or the awaited event follows the verb ("waits
at a `yield`", "is waiting to receive a value", "waits while the driver
carries out the request"), or the previous sentence supplies it and an
additive links to it ("Both tasks wait forever ... the one task that can
wake each of them is waiting too").

**Sightings.** 1, `45_Effects--Generators` 2026-11-11, was
Claude-written (88d89eff), Bruce: "passive":
- "A `yield from` forwards `throw()` and `close()` to the generator
  that is waiting:" -> "to the generator paused at the innermost
  `yield`:"
- same pass, found by grep: "passes back down to the `yield` that is
  waiting" -> "passes back down to the `yield` where the inner generator
  waits"
- `45_Effects--Generators` 2026-11-12, was Claude-written, Bruce:
  "unclear": "The listing's second run shows a state that stays.
  `waiting()` matches `Mouse.APPEARS` alone, so `Mouse.ESCAPES` leaves
  the machine in `Waiting`, and the entry message prints once." ->
  "At `[5]`, `run_all()` sends `Mouse.ESCAPES` to a machine in
  `Waiting`. `waiting()`'s one `case` matches `Mouse.APPEARS`, so its
  loop yields `Waiting` again, and the trace line ends `-> Waiting`.
  The entry message prints once."
  "Stays" is a verb of rest with no place after it, and it has the
  wrong subject as well: the machine stays in a state, and a state
  does not stay. The sentence was a topic sentence in the form "X
  shows Y", which names a verdict about the run and leaves out what
  the run sends and what it prints. Three additions to the test from
  this sighting: (1) `stays`, `remains`, and `holds` join the verbs of
  rest; (2) ask "who rests?" as well as "where?", and give the verb
  to the thing that rests; (3) a walkthrough sentence of the form
  "the run shows a NOUN that VERBs" is replaced by the call, its
  input, and the output line, with a tag on the call when the listing
  has more than one.
  Why the passes missed it: the grep list for this candidate had six
  verbs and "stays" was outside it; the literal pass reads "shows" as
  a plain verb, and its vague-description test looks for an abstract
  noun or a pointer phrase, where "a state that stays" is concrete
  words in a relation the listing does not have; `tip positional` was
  quiet for "The listing's second run".

**Home.** activate (Accrued patterns) | super-prose (pass 7) | this
file.

### C59. A relative clause's verb does not sit beside "and" and the main clause's next verb

**Test.** A relative or complement clause with its own noun or code-span
subject ends on its verb, and a conjunction and a second verb follow at
once: "holds the generator `outer()` returned and calls `throw()` on
it". The reader joins the two verbs under the clause's subject
("`outer()` returned and calls") and backs up when the object makes that
impossible. A dropped "that" and a code-span subject make it worse,
since nothing marks where the clause starts. Give the second verb its
own sentence, move the relative clause to the end of its sentence
("declares the keys and describes the `dict` that `json.loads()`
returns"), or replace the clause with a shorter name for the thing ("the
class body's fields", "`g`"). `tip sentence-shapes ARGS=--survey` lists
the shape as `[REL+AND]` (`tools/sentence_shapes.py`, 2026-11-11); the
book had 19 hits that day.

**Keep when.** Both verbs belong to the clause's subject ("one value
that every instance reads and writes", "the Effects the function
performs and leaves out of its declared row", "whether the read succeeds
or raises an exception"). A pronoun subject that is the main subject
again ("the keys it specifies and ignores the rest") and a second verb
whose number disagrees with the clause's subject read once, and the
survey skips them.

**Sightings.** 1, `45_Effects--Generators` 2026-11-11, was
Claude-written (88d89eff), Bruce: "jumbled":
- "The driver holds the generator `outer()` returned and calls `throw()`
  on it, but `inner()` prints the `caught` line." -> "`g` is `outer()`'s
  generator. The driver calls `g.throw()`, but `inner()` prints the
  `caught` line."
  Bruce deleted "`g` is `outer()`'s generator." the next day: the
  listing's `g = outer()` says it, so the added sentence broke R47. The
  repair is the name alone, "The driver calls `g.throw()`".
- same day, from the survey: "The body reads the value that `send()`
  delivered and chooses what to do next" -> "From the value that
  `send()` delivered, the body chooses what to do next"; nine more in
  chapters 08, 43, 44 and Solutions 12, 14, 28, 29, 45
- Solutions `45_Effects--Generators` 2026-11-28 (the reading-level
  pass, approved on the Reading-Level Rewrites page): "`yield from
  inner` relays every request `inner` yields up to `drive()` and
  passes every answer back down" -> "relays every request from
  `inner` up to `drive()` and passes every answer back down". The
  clause's verb took the main clause's particle as well ("yields
  up"). A preposition phrase in place of the clause leaves one
  subject for both verbs.
- `47_Effects--Stateless_in_Practice` 2026-12-12, was Claude-written
  (Opus 5.5, `84ccf19f`), found by the super-prose pass Bruce asked
  for over "What Retry Cannot Judge". A variant `[REL+AND]` cannot
  see: the clause is a "which" clause between commas, it ends on a
  noun, and "and then" follows. "Its body runs each attempt through
  `catch_all()`, which turns every failure into a return value, and
  then counts any returned `Exception` as a failed attempt." -> "`retry()`
  runs each attempt through `catch_all()`, which turns every failure
  into a return value. `retry()` then counts any returned `Exception`
  as a failed attempt." The comma pair gives "counts" to "Its body",
  but "then" continues the action the clause has just described, so
  the reader gives the count to `catch_all()`. Which function counts
  is the fact the paragraph exists to state, so each verb got its
  subject. A scan of both trees with semantic line breaks joined
  (`, which ..., and` and a verb in "-s") found nine other
  sentences, none with "then". All nine were read and kept: three
  are a series or a second subject, one disagrees in number, and in
  the other five a short clause closes on its comma.

**Home.** ambiguity (coordination entry, Accrued shapes) |
`tools/sentence_shapes.py` `[REL+AND]` | this file.

### C60. A verb that reads with or without an object keeps its object beside it

**Test.** A verb that makes a complete statement with no object (stops,
starts, ends, runs, closes, opens, resumes, returns, finishes, moves,
changes, fails) sits directly before "and", "or", or "then" and a second
verb, and the object both verbs share comes after the second verb: "A
driver that holds the outermost generator stops and cleans up every
generator beneath it". Cover the sentence from the conjunction on and
read what is left. If it is a complete sentence ("A driver ... stops"),
the reader has already taken it as the claim, and the shared object
arrives too late to turn the verb around. The chapter 45 sentence has
three more faults that the same repair removes. Its relative clause puts
a noun directly before the verb, so "the outermost generator stops"
reads as a clause too. "Beneath it" has the driver and the generator as
candidates. The actor, the `close()` call, sits in a trailing "with one
call". Repair: give the first verb its object at once, and make the
thing that acts the subject ("One `close()` call on the outermost
generator stops that generator and every generator beneath it"). The
second verb then gets its own clause with its own subject ("and each one
runs its cleanup").

**Keep when.** The first verb is meant with no object ("the script runs
and prints the same output", "the first task finishes and releases both
locks"). The two verbs are a set pair with the object directly after
the second ("opens and closes a file", "loads and saves itself", "close
or swallow that second splice"), where the covered reading ("the class
opens") is no claim the passage could make.

**Sightings.** 1, `45_Effects--Generators` 2026-11-12, was
Claude-written, Bruce: "it sounds like the driver stops":
- "A driver that holds the outermost generator stops and cleans up every
  generator beneath it with one call." -> "One `close()` call on the
  outermost generator stops that generator and every generator beneath
  it, and each one runs its cleanup."
- same day, a grep of both trees for these verbs before a conjunction
  and a second verb: about 55 lines, this the one site. The rest are the
  first verb with no object, and three set pairs.

**Home.** ambiguity (coordination entry, Accrued shapes) | super-prose
(pass 6 and its grep) | this file.

### C61. "Nothing" and "nobody" do not act: say who acts and what they do

**Test.** `Nothing`, `nobody`, or `no one` as the subject of a verb:
"Nothing calls `throw()` on the first booking". The sentence gives the
action an actor, and the actor does not exist, so the reader looks for
the thing that is calling and then cancels the call. It is the
cancelled-object shape ("receives no `throw()`") with the cancellation
moved to the subject, and a rewrite of one into the other fixes
nothing. Ask what does run, and write that with its real actor:
"`list(book())` drives the steps with `next()`." A second
negative in the same sentence ("and no `except` clause runs") gets the
same question: "Each `yield from` finishes normally, and every step
runs to its end." `tip watch-words` lists the shape as Tier 2 since
2026-11-12 (`NOBODY_SUBJECT` in `tools/watch_words.py`); the book had
26 sites that day.

**Keep when.** The absence is the claim and no actor could be written
("a class in a module nobody imports stays out of the registry"), or
the words are a heading's title in link text ("Nothing Runs Yet").

**Sightings.** 1, `45_Effects--Generators` 2026-11-12, Claude-written
the same day, Bruce: "what is this 'Nothing' that is calling throw()? I
feel like this issue keeps arising, the confusing negativity":
- "Nothing calls `throw()` on the first booking, so `list()` runs it to
  its end and no `except` clause runs." -> "`list(book())` drives the
  steps with `next()` alone. Each `yield from` finishes normally, and
  every step runs to its end." Bruce cut "alone" the same day (C62).
- Book read 2026-11-12, the 25 other sites `NOBODY_SUBJECT` listed: 17
  rewritten ("Nothing objects: not the annotation, not the type
  checker, not the running program." -> "The annotation, the type
  checker, and the running program all accept it."; "a coroutine that
  nothing awaits" -> "an unawaited coroutine"; "Nobody audits their
  imports" -> "Programmers stopped auditing their imports"), 8 kept:
  four link texts, and four where the absence is the claim ("If
  nothing touches the lazily imported name", "a module nobody
  imports", "a type nobody else provides", "Nothing absorbs the
  change" as the answer to an exercise that asks which part did).
- The sentence's earlier form, also Claude's, was the object shape:
  "The second booking receives no `throw()`, so ... no `except` clause
  runs." Both were written while adding to a listing, outside any prose
  pass, which is where the shape keeps coming back. A sentence written
  during a listing change gets the positive test before it is saved.

**Home.** positive (Accrued patterns) | super-prose (pass 2) |
`tools/watch_words.py` `NOBODY_SUBJECT` | this file.

### C62. A limiter on a positive sentence puts the negation back

**Test.** A positive statement ends on "alone", or carries "only",
"just", or "nothing but": "`list(book())` drives the steps with
`next()` alone." The limiter says an alternative is excluded, so the
reader looks for it, as with the negative the sentence replaced. Ask
whether the passage has named the alternative yet. If it has not, or
the next sentence names it ("To report the card's failure in the second
booking, the driver calls `throw()`"), cut the limiter: the plain
statement is true, and the contrast arrives where the passage makes it.

**Keep when.** The exclusion is the claim and the alternative is on the
page ("the first `send()` accepts only `None`", "A task's limit is heap
memory alone, because a task uses neither of the per-thread OS
resources").

**Sightings.** 1, `45_Effects--Generators` 2026-11-12, Claude-written
as the C61 repair, Bruce: "We can leave off the 'alone'":
- "`list(book())` drives the steps with `next()` alone." -> "`list(book())`
  drives the steps with `next()`."
- same chapter and day, Claude-written an hour later in the
  `saga_generators.py` walkthrough, Bruce: "Is 'only' necessary or
  useful here? Seems similar to the overuse of 'alone'": "`book()`
  creates every `undo` generator, and an `undo` body starts only at
  `[1]`." -> "... starts at `[1]`." The next sentence ("The successful
  run finishes without reaching `[1]`") already carried the contrast.
  The deletion test, added that day: read the sentence without the
  limiter, and keep the word only where the reader would otherwise
  assume the excluded case.

2, `46_Effects--Stateless` 2026-11-17 (`4a441c90`), the second
chapter, Bruce: "don't we have a rule about 'alone'?":
- "`double()` depends on its argument alone, and it cannot fail." ->
  "`double()` computes its result from its argument, and it cannot
  fail."
- The keep above let it stand: the exclusion is the claim, since the
  sentence explains "pure". The alternative, a dependency from
  outside the function, was not in the paragraph. Addition to the
  test: when the exclusion is the claim and the alternative is off
  the page, say where the whole thing comes from ("computes its
  result from its argument"), which carries the exclusion in a
  positive verb.
- The chapter's eight other "alone" sites each passed: the excluded
  item is in the same paragraph ("The parameter version then adds two
  parameters ... This version changes the table row alone").

**Promotion.** Proposed: two chapters.

**Home.** positive (Accrued patterns) | super-prose (pass 2) | this
file.

### C63. A past in a relative clause of a standing-behavior sentence is the present

**Test.** A simple past inside a relative clause ("the value that
`send()` delivered", "the answer it received", "the requests `outer()`
gave it") in a sentence whose main verb is present and states what the
machinery does on every run. Write the clause in the present and read
the sentence. If the order of the two events still reads right, because
a preposition or the main verb carries it ("From the value ... the body
chooses what to do next", "answers the requests ... gives it") or
because the two are one event, keep the present: once a sentence states
the rule, every verb in it states the rule. `tip past-tense CH=NN
ARGS=--survey` lists the shape under `[PAST-SUB]`, mixed with the
keeps.

**Keep when.** The past is the only word that orders the events, so the
present moves the clause to another time or another thing ("resumes
where it stopped": "where it stops" is the next stop). The clause
points at one run the reader watched ("the `Failed` the driver threw at
`[2]`"). The act was finished by someone else before the sentence's
scene ("hundreds it didn't write").

**Sightings.** 1, `45_Effects--Generators` 2026-11-12, was
Claude-written, Bruce: "this can be 'delivers'":
- "From the value that `send()` delivered, the body chooses what to do
  next" -> "From the value that `send()` delivers, the body chooses
  what to do next"
- Why the passes missed it, read that day. The survey listed the
  sentence (`[PAST-SUB] delivered`), one of 39 such lines for the
  chapter, printed on every run with no judged list. Three texts told
  the reader to keep all of them: `tools/past_tense.py` and `CLAUDE.md`
  called a subordinate past "an anterior reference inside present
  narration, not the drift", the activate skill's tense category
  allowed a backshift for "an act finished before now", which every
  relative-clause past satisfies, and super-prose named `[PAST-SUB]`
  with no test and no example beside `[PERFECT]`'s. C57 covered the
  present perfect in a time clause and sent a perfect in a relative
  clause to the standing-behavior test, and no line did the same for
  the simple past.

**Home.** activate (tense category and Accrued patterns) | super-prose
(pass 7 and Before the read) | this file.

### C64. Link text holds the name of the thing the target teaches

**Test.** A link to a section that teaches a named construct ("bare
`raise`", "`yield from`", a pattern), where the construct's name sits
in the sentence just outside the brackets and the link text is the
predicate alone: "The bare `raise` then [re-raises the exception the
clause caught](...#errors-and-exceptions)". A reader who looks at the
link text sees a verb phrase and cannot tell what the target is about.
Move the opening bracket so the link text starts on the name: "The
[bare `raise` re-raises the exception the clause caught](...)".

**Keep when.** The target teaches the claim and not the construct (the
sentence's subject is this chapter's own object, "`step()` [re-raises
what it caught](...)"), or the name is the whole link text already.

**Sightings.** 1, `45_Effects--Generators` 2026-11-12, was
Claude-written (2a6ffd5a), Bruce's edit in the working tree:
- "The bare `raise` then [re-raises the exception the clause
  caught](04_Foundations--Control_Flow.md#errors-and-exceptions)" ->
  "The [bare `raise` re-raises the exception the clause caught](...)"
- Why the passes missed it: no pass reads where a link's brackets sit.
  `heading_links.py` checks the anchor, `tip link-support` asks whether
  the section covers the sentence's claim, and both pass with the name
  outside the brackets. No tool lists the shape.

2, `47_Effects--Stateless_in_Practice` 2026-12-12, a link Claude wrote
and repaired in one pass, the super-prose pass Bruce asked for over
"`repeat()` and `memoize()`" (Claude's reading, not a flag of Bruce's,
so it is not counted toward promotion):
- The first repair of "`memoize()` solves the spent-generator
  problem:" was "`memoize()`
  [memoizes](41_Functional--Toolkits.md#cache) a function that
  returns an Effect:". The target teaches `@cache`, and the link text
  was a verb made from this chapter's function. -> "`memoize()` is
  [`@cache`](41_Functional--Toolkits.md#cache) for a function that
  returns an Effect:".
- A tool does see this form. `tip self-reference-report` listed the
  sentence as `SR002`, since chapter 41 never says `memoize`, and
  `tip grounding-triage` scored the first wording 0.42 against the
  gate's 0.4, a misattribution. The second scored 0.34 and passes.
  `tip verify-ch` runs neither, so the super-prose skill's "After the
  edits" now has the step.
- The name a link carries is the name the target uses for the thing.
  A verb or a noun derived from the linking chapter's identifier is
  that chapter's word, even when it is also the target's topic.

**Home.** super-prose (pass 5, and "After the edits" step 5) | this
file.

### C65. "then" goes where the sentence order already gives the order

**Test.** A "then" between subject and verb in a walkthrough that
narrates events in the order they happen ("Each `except` clause prints
its step's undo line. The bare `raise` then re-raises the exception"),
most of all when a sentence nearby already carries one ("The exception
then propagates up through the `yield from`", two sentences above).
Read the sentence without it. If the order still reads right, cut it:
the word marks every step as a step, and the reader gets no news from
it.

**Keep when.** The order is the claim, or the sentence breaks from the
order of the page: a step the reader would place elsewhere ("the
`finally` clause then runs, before the exception reaches the caller"),
a consequence after a condition ("If ..., then ..."), or the first
"then" after a pause in the action (the exception arrives, and then
propagates).

**Sightings.** 1, `45_Effects--Generators` 2026-11-12, was
Claude-written (2a6ffd5a), Bruce's edit in the working tree, same
sentence as C64:
- "The bare `raise` then re-raises the exception the clause caught" ->
  "The bare `raise` re-raises the exception the clause caught"
- Why the passes missed it: "then" is in no watch list, and the
  stutter scan reads a window of three tokens inside one sentence, so
  two "then"s two sentences apart print nothing. The cohesion skill
  tests a connective for a real relation, and sequence is a real
  relation here, so the word passed.

**Home.** super-prose (pass 4) | this file.

### C66. "X with no Y" for a thing nothing handles: say the positive case, then "any other"

**Test.** A noun defined by "with no" and a construct that sits
elsewhere in the listing and would match, handle, or receive it: "An
input with no `case`", "a request with no handler", "a key with no
entry". The phrase gives the thing a possession it lacks, when the
fact is a relation: no `case` in the `match` matches this input. The
reader must find the `match`, list its cases, and take the complement.
State the positive case first, with the construct as written in the
listing, then name the rest as "any other": "An input that matches a
`case` returns the next state, which ends the loop. After any other
input, the loop runs its `yield` again." If the sentence then reports
a behavior ("the machine stays in that state"), the construct that
produces the behavior is the subject of a sentence of its own, named as
the listing writes it ("Each state's `while True` loop keeps the
machine in that state"), and not the object of "leaves ... running"
(R61's demoted actor, with a participle where R61 has an infinitive).

**Keep when.** The absence is a property of the thing itself, seen at
the thing: "a function with no parameters", "`f()` with no arguments",
"a field with no default", "a class with no `__slots__`".

**Sightings.** 1, `45_Effects--Generators` 2026-11-12, was
Claude-written, Bruce: "'with no case' is negative and confusing. Also
we should mention that the 'while True' is what keeps it in that
state":
- "An input with no `case` leaves the state's `while` loop running, so
  the machine stays in that state." -> "Each state's `while True` loop
  keeps the machine in that state. An input that matches a `case`
  returns the next state, which ends the loop. After any other input,
  the loop runs its `yield` again and reports the state's name."
- Why the passes missed it: `tip watch-words` lists a `no` after a
  `NO_VERBS` verb or as a subject, and skips a `no` after a preposition
  by design, since most "with no" phrases are the keep above (231 sites
  in the book, nearly all "with no arguments" and its kin). `CLAUDE.md`
  records the same gap from 2026-10-28 ("with no exception" slipped past
  the scan and was fixed by hand). `tip negatives` counts the word per
  paragraph and this paragraph held one. `[CAUS]` reads an infinitive
  after its verb list, and "leaves" with a participle is outside it.

**Home.** positive (Accrued patterns) | super-prose (pass 2) | this
file.

### C67. One role, one name: a second role noun for the same thing reads as a second thing

**Test.** Two sentences close together give one function or object two
role nouns: "`trampoline()` is the engine, the loop at `[1]`. PEP 342
calls such a driver a *trampoline*". The reader takes the new noun for
a new thing and looks for it. Pick the role noun by the chapter's own
definitions and keep it. A noun the chapter has defined ("the *driver*
(the loop that runs such a conversation)", chapter 45's opening list)
is used only for a thing that fits the definition: `trampoline()`
delegates with `yield from` and `run_all()` calls `send()`, so
`run_all()` is the driver and `trampoline()` is the engine. A pointer
phrase with a role noun ("such a driver", "this handler", "that
engine") is where the second name most often enters: the noun after
"such a", "this", or "that" is one the passage has already used for
that thing ("such a loop", after "The loop at `[1]`").

**Keep when.** The sentence states that the two roles are one ("the
proxy is also a driver: it calls `next()` on `inner`"), or the second
noun is a wider class the sentence places the thing in ("`drive()` is
a function like any other").

**Sightings.** 1, `45_Effects--Generators` 2026-11-12, was
Claude-written, Bruce: "first it calls it an engine, then a driver":
- "`trampoline()` is the engine, the loop at `[1]`. PEP 342 calls such
  a driver a *trampoline*" -> "The loop at `[1]` is the whole engine.
  PEP 342 calls such a loop a *trampoline*"
- same pass, the lead-in above the listing, found by grepping the
  section for the two nouns: "`luring()`'s body runs when a driver
  delegates to it. Here, `trampoline()` is that driver:" ->
  "`luring()`'s body starts when an engine delegates to it. Here,
  `trampoline()` is the engine and `run_all()` is its driver:"
- Why the passes missed it: each sentence is clear alone, and the
  fault is between them. The antecedents pass tests a pointer for two
  candidate targets, and "such a driver" has one. `[SAME+NEW]` tests
  the noun after "same" against the passage and nothing tests the noun
  after "such a", "this", or "that". The ambiguity pass reads for one
  word with two senses, and this is the reverse, two words for one
  thing. No pass checks a defined term against its definition.

2, the same chapter 2026-11-13, the reverse case, one role noun for
two things, Bruce: "is run() or the event loop the driver?":
- "`asyncio.run()` starts the `asyncio` event loop, a driver like
  `task_runner()` in `task_runner_send.py`. ... each `asyncio` task
  drives one coroutine with `send()`." -> "`asyncio.run()` starts the
  `asyncio` event loop. The event loop is a driver like
  `task_runner()` in `task_runner_send.py`, with the work divided
  between the loop and its tasks. ... each `asyncio` task resumes one
  coroutine with `send()`."
- The trailing appositive could rename `asyncio.run()` or the loop,
  and Claude's C74 rewrite an hour earlier had added "each task
  drives", so the paragraph had three candidates for the driver. The
  appositive got its own sentence, and "drives" stays with the thing
  the section calls the driver. The appositive shape is in the
  ambiguity skill's Accrued shapes.

3, the same paragraph an hour later, Bruce: "'to its task' is
unclear; I think of yielding as to a driver. Is the task the driver
here?":
- "`await` suspends the coroutine and yields a `Future` to its task."
  -> "It drives a coroutine through a task: the task calls
  `send(None)` on the coroutine and receives what the coroutine
  yields." near the top, and at the `await`, "the task's `send(None)`
  call returns the `Future`."
- Sighting 2's repair kept "driver" for the loop by taking the verb
  "drives" away from the task, and left the task with no stated
  relation to the driver. A role noun the chapter defined ("the
  driver") gets every part of the role accounted for: when a second
  object does part of the work, one sentence says which part ("drives
  a coroutine through a task"), and a later sentence names the call
  the reader knows (`send(None)` returns the yielded value), not a
  preposition ("yields to its task").

4, the same section the same day, Bruce: "the event loop?":
- "The loop keeps a queue of the tasks that are ready to run" ->
  "The event loop keeps a queue ...", and three more bare uses in the
  section ("The loop runs the task", "the loop puts the task back",
  "on its way to that loop").
- A compound term shortened to its head noun is a second name, and
  in a chapter about generators "the loop" is first a `for` or a
  `while`. The full term goes on every mention. Two of the four were
  written by Claude's super-prose pass over this section, which had
  fixed the clash at one sentence ("The loop ends" -> "The `async
  for` ends") and not looked for the word's other uses.
- `45_Effects--Generators` 2026-11-14, Bruce's hand: "- The class
  turns the producer inside out:" -> "- The iterator class turns the
  producer inside out:". The lead-in above the listing calls it "an
  iterator class", and the bullet had shortened the term to its head
  noun. The same day's super-prose pass changed "Each approach" and
  "All three approaches" to "way" and "ways", the section's noun
  since "you have three ways", and left this one.

5, the same chapter 2026-11-15 (`944eb10a`), one noun for two things
in adjacent sentences, in the paragraph Bruce asked about ("clarify
what kind of frame this paragraph references"):
- "the frame of the function that contains the `yield`. A function
  that the generator calls runs in a frame of its own" -> "the frame
  of the generator whose body contains the `yield`. A function that
  the generator calls runs in a stack frame of its own". The first
  "function" was the generator and the second an ordinary function it
  calls, and the paragraph is about how the two differ. The chapter's
  name for a function with a `yield` is "generator". R68 has the two
  kinds of frame in the same pair.

6, `46_Effects--Stateless` 2026-11-17 (`4a441c90`), Bruce's hand, two
edits to the chapter's opening:
- "The type checker verifies that every caller either handles each
  Effect or declares it" -> "every function". The sentence before
  says "the function's type", and no callee was on the page for
  "caller" to stand against.
- "`E` is its failure type." -> "`E` is its failure (error) type.",
  and "`R` is what it produces." -> "`R` is what it produces, its
  result." The chapter's terms are "the error channel" and "the
  result", and the list had glossed the letters with other words. A
  letter's gloss holds the word the letter stands for and the word
  the chapter uses for it afterward.

7, `47_Effects--Stateless_in_Practice` 2026-12-12, was Claude-written
(Opus 5.5, `84ccf19f`), found by the super-prose pass Bruce asked for
over "What Retry Cannot Judge":
- "`ty` reports the retried error as `RetryError[Unavailable |
  NoArticle]`, with `NotInteresting` moved into the result" -> "`ty`
  reports its error channel as `RetryError[Unavailable |
  NoArticle]`". The chapter's name for that part of an Effect's type
  is "the error channel", and "the retried error" was a new name for
  it. The participle was also on the wrong noun: `retry()` retries a
  function, and the error is what ends an attempt. The other half of
  the sentence had the chapter's term, "the result".

8, `22_Patterns--Iterators` 2026-12-16, the reverse case, one noun for
three things, Bruce: "the terminology in this section is confusing
because it is talking about iterators but calling them generators":
- "You rarely write `__iter__()` and `__next__()` yourself. A
  *generator* writes them. A function with a `yield` statement returns
  an iterator that produces each yielded value in turn." -> "You
  rarely write an iterator's `__iter__()` and `__next__()` yourself.
  Instead, you write a *generator function*, a function that contains
  `yield`. Calling it returns a *generator*. A generator is an
  iterator, and Python supplies both methods. Its `__next__()` returns
  each yielded value in turn, then raises `StopIteration` when the
  function's body ends."
- "`Countdown` is a class that becomes iterable because its
  `__iter__()` is a generator:" -> "`fibonacci()` is a generator
  function, and so is the `__iter__()` that makes `Countdown`
  iterable:"
- "Generator" stood for the function (the `Countdown` sentence), for
  the iterator the function returns ("The generator pauses after each
  value"), and for iterators in general ("A generator can be
  infinite", C70 sighting 7). No sentence said how a generator and an
  iterator are related (C118).
- The repair Claude made to the section earlier that day (C86 sighting
  2) put "generator function" above any sentence that said what one
  is.
- Python's glossary gives the word the first two senses, "depending on
  context". The section now says so, links the glossary, and keeps the
  word for the iterator to the end of the chapter: five sentences,
  exercise 1, and one Solutions sentence took "generator function".
  The definition did not fit one of the five, and the next commit
  rewrote it (C119).
- Why the passes missed it: each sentence is true in one sense of the
  word, and a reader who knows Python picks the sense without
  noticing. No pass asks what a repeated noun stands for at each use.
- Scale: at least 17 sentences elsewhere call the function a generator
  (chapters 11, 15, 26, 31, 34, 45, and 46, and three Solutions
  files). Claude left them, in the glossary's sense, and Bruce ruled
  the other way the same day (sighting 9).

9, the book, 2026-12-16, Bruce, of the sentences sighting 8 left: "use
one meaning across the book". A generator is the iterator in every
chapter and Solutions file, and the function is a generator function.
58 edits in 12 chapters and 7 Solutions files:
- "`walk()` is a generator, so traversing a composite is lazy." ->
  "`walk()` is a generator function, so ...". Most edits are this
  swap.
- "Write `tally()`, a generator that yields a prompt string, receives
  an `int` for each prompt, and returns the total once it has three."
  -> "Write a generator function `tally()`. Its generator yields a
  prompt string, receives an `int` for each prompt, and returns the
  total once it has three." The swap alone makes the sentence false
  (C119): calling `tally()` returns a generator.
- "a state machine with one generator per state" -> "one generator
  function per state", in the heading too. A mousetrap that comes back
  to `waiting()` has made two generators from one function.
- The epigraph, "A generator is a *resumable function*" -> "a
  *resumable function call*".
- Six sentences used the word for a third thing, and each got that
  thing's own name: "Both generators, `type()` and `exec()`," -> "Both
  approaches, ...", "an input generator" -> "an object that generates
  inputs", "a seeded generator" -> "a seeded random number generator".
- Stays: each compound that is a term of its own (generator
  expression, object, manager, body), and a call with arguments
  ("`fibonacci(8)` is a generator"), which is the iterator.
- Sighting 5 took "generator" as the chapter's name for a function with
  a `yield`. That no longer holds.
- Why Claude left them: each sentence is true in one of the glossary's
  senses, and the report treated a definition as belonging to the
  chapter that holds it. Chapter 22 links to chapter 45, so a reader
  met the other sense one click later.
- `GENERATOR-FN` in `tools/prose_lint.py` holds the rule. It finds 19
  of the old lines. A sentence that says a generator takes an argument,
  or that a helper must be a generator, needs a reader.
- One edit broke an index pattern ("write a generator with
  `@contextmanager`"), and the entry lost its only locator with every
  gate green. A term-by-term comparison of `build/index/index.md`
  before and after found it.

**Promotion.** Proposed: four chapters, and a ruling for the book.

**Home.** antecedents (Accrued patterns) | super-prose (passes 5 and
6) | ambiguity (Accrued shapes) | `[HEAD]` in
`tools/sentence_shapes.py` since 2026-11-15, for sighting 4's shape
where the file rarely uses the head noun alone | this file.

### C68. A part the design lacks does not "disappear": say what holds its job

**Test.** A verb of vanishing ("disappears", "vanishes", "goes away",
"is gone", "drops out", "melts away") whose subject is a class, an
object, a field, or a step that one design has and another lacks: "so
each state receives the data it needs and the machine object
disappears". Nothing on the page disappears: the design under
discussion never had the part, and the reader asks which object, and
from where. Say which construct in this design does the part's job, in
the words of both listings: "parameters and locals hold the data that
`VendingMachine` keeps in attributes".

**Keep when.** Something on the page is removed by a step the prose
narrates, and a later listing shows it gone ("Delete the `else` branch
and the second diagnostic disappears", written as "If you delete the
`else` branch, the type checker reports one diagnostic" by R9 where the
positive is available).

**Sightings.** 1, `45_Effects--Generators` 2026-11-12, was
Claude-written, Bruce: "??":
- "so each state receives the data it needs and the machine object
  disappears." -> "In that design, parameters and locals hold the data
  that `VendingMachine` keeps in attributes."
- Why the passes missed it: the literal pass reads for a figure
  standing in for a mechanism, and "disappears" is a dead metaphor
  that reads as a plain verb. The positive pass prefers it: it is the
  positive form of "needs no machine object", the kind of word a
  rewrite reaches for to remove a negative (C62 records the same
  habit for "alone" and "only"). `tip watch-words` has no entry for
  the verbs.

**Home.** literal (Accrued patterns) | super-prose (pass 1) | this
file.

### C69. A subject with a fronted-object relative clause becomes a condition

**Test.** A subject noun followed by a relative clause whose object
comes first, so two noun phrases sit side by side before any verb: "A
machine whose states a test must enumerate belongs in chapter 31's
table". The reader gets "a machine", "whose states", "a test" in a row
and has to hold all three until "must enumerate" says who does what to
which, and "states" can be read as a verb on the way. The same shape
with "that" or no pronoun: "the value that the driver the proxy wraps
sends". The relative clause is a condition on the subject, so write it
as one, in subject-verb-object order, and give the main clause what is
left: "If a test must enumerate a machine's states, use chapter 31's
`Enum` design."

**Keep when.** The relative clause's subject is a pronoun or one short
code span and the verb follows at once ("the value it sends", "the
generator `outer()` returned"), so no two noun phrases meet.

**Sightings.** 1, `45_Effects--Generators` 2026-11-12, was
Claude-written, Bruce: "??":
- "A machine whose states a test must enumerate belongs in chapter
  31's table." -> "If a test must enumerate a machine's states, use
  chapter 31's `Enum` design."
  The same edit made "chapter 31's table" into "chapter 31's `Enum`
  design": the paragraph opens on "Chapter 31's `Enum`", and "table"
  was a second name for it (C67).
- same section and day, Bruce: "awkward confusing": "A *Memento*
  belongs to the enum designs, which keep the state in a value a
  record can hold." -> "In the enum designs, the current state is an
  `Enum` member, which a *Memento* can store in a field."
  The shape sat at the end of the sentence this time, with no
  relative pronoun: "a value a record can hold" puts "a value" and "a
  record" side by side. Both nouns were also stand-ins: the value is
  an `Enum` member and the record is the *Memento*, so the repair
  names them and the clause becomes subject-verb-object with "which".
  "Belongs to" gave a verdict where the sentence could say what the
  *Memento* does (the literal pass's vague description). Additions to
  the test: the shape counts anywhere in the sentence, with or without
  "that"; and a clause built on "value", "thing", "object", or
  "record" as a stand-in gets the named thing first, which usually
  removes the clause.
- Why the passes missed it: `tip subject-gap` lists a subject nine or
  more words from its verb, and "machine" is six from "belongs". The
  straighten pass reads for a subject held open by length, and this
  one is short and dense. `[REL+AND]` needs a conjunction after the
  clause. No rule reads a relative clause for the order of its own
  subject and object.

2, `46_Effects--Stateless` 2026-11-17, the second chapter, Bruce on
"is one this chapter defines": "weird wording, confusing":
- "The `Console` in `greeter.py` is one this chapter defines.
  Stateless also provides three dependencies of its own:" ->
  "Stateless provides three dependencies, one of them named `Console`
  like the class in `greeter.py`:"
- The stand-in was "one", with a clause that puts "this chapter" in
  front of its verb, so "one" and "this chapter" meet before
  "defines". The sentence also made the chapter the actor of a
  definition that `greeter.py` holds, and it opened a section about
  the library with a recap of the chapter's own class (R19).
- The chapter's other site: "The failure the signature declares is
  the one the caller sees." -> "The caller sees the failure that the
  signature declares."
- Scale: a grep of both trees for `(is|are) (the )?ones? ` and a noun
  or a pronoun finds 17 other lines. Four more have this shape, in
  chapters 06, 20, 21, and 44 ("Every Effect you isolate is one your
  tests can control", "its exceptions are ones the caller expects
  from the base"), unread.

3, `47_Effects--Stateless_in_Practice` 2026-12-12, the third chapter,
was Claude-written (Opus 5.5, `84ccf19f`), found by the super-prose
pass Bruce asked for over "What Retry Cannot Judge":
- "The `RetryError` holds three `NotInteresting` errors, a type its
  parameter leaves out." -> "The `RetryError` holds three
  `NotInteresting` errors, whereas its type lists `Unavailable` and
  `NoArticle`."
- The no-pronoun form, as a trailing appositive: "a type its
  parameter" is two noun phrases before any verb. "A type" renames
  `NotInteresting` across a plural ("three ... errors"), "its
  parameter" is the `RetryError`'s type parameter and the reader must
  work that out, and "leaves out" makes the reader build the list
  and remove a member. It is the straighten skill's "appositive
  summary noun with a negative relative" ("a job no parameter can
  do"). The repair states the second side of the contrast with its
  own subject and a positive verb, and names what the type does
  list (R65 supplied "whereas").

**Promotion.** Proposed: three chapters.

**Home.** straighten (Accrued patterns) | super-prose (pass 3) | this
file.

### C70. A modifier that narrows a claim says the other cases differ: probe them

**Test.** A true claim carries a restricting modifier on its object or
subject: "`copy.deepcopy()` and `pickle` both raise a `TypeError` on a
suspended generator". The reader takes the modifier as the boundary of
the claim and asks about the other side (Bruce: "because a suspended
generator cannot be copied? can a generator in any state be copied?").
Run the claim with the modifier removed or reversed. If it still
holds, the modifier is the case the writer had in mind and not a
condition: state the full range ("for every generator, started or
not") and then, as a consequence, the case the passage cares about,
tied to the range by the fact that puts it there ("A machine in this
design is a generator, so a program cannot copy it or save it"). The
consequence gets the same test: it carries no modifier of its own
that the range does not need. If the other cases do differ, say how
in the same passage.

**Keep when.** The probe shows the other case behaves differently
("the first `send()` to an unstarted generator accepts `None`"), or
the passage has already defined the restricted set and the sentence is
about it by construction.

**Sightings.** 1, `45_Effects--Generators` 2026-11-12, was
Claude-written, Bruce's question above:
- "`copy.deepcopy()` and `pickle` both raise a `TypeError` on a
  suspended generator, so a *Memento* belongs to the enum designs" ->
  "`copy.deepcopy()` and `pickle.dumps()` raise a `TypeError` for
  every generator, started or not, so a program cannot copy or save a
  machine that is paused in a state. A *Memento* belongs to the enum
  designs"
- the repair above, minutes later, Bruce: "Only a Machine, or any
  generator? If it's not paused can it be copied?": "so a program
  cannot copy or save a machine that is paused in a state." -> "A
  machine in this design is a generator, so a program cannot copy it
  or save it."
  The repair moved the narrowing modifier from the first clause to
  the consequence ("that is paused in a state" for "suspended") and
  added a second narrowing, "a machine" for "a generator", with
  nothing saying a machine is a generator. Claude wrote it in the same
  edit that wrote this rule, so the rule's test goes on the repair
  before the commit, as C62 says of a limiter added to a positive
  rewrite.
  Probe, `uv run python` 3.15.1: `copy.copy()`, `copy.deepcopy()`, and
  `pickle.dumps()` each raise "TypeError: cannot pickle 'generator'
  object" for a generator that is `GEN_CREATED`, `GEN_SUSPENDED`, and
  `GEN_CLOSED` (closed and exhausted both).
- Why the passes missed it: the sentence is true, so every claim check
  passed it. `tip overclaims` lists a bound that claims too much
  ("the only", "one restriction"), and this modifier claims too
  little. C62's deletion test reads "only", "alone", and "just", not
  an adjective. No pass asks what a modifier implies about the cases
  it leaves out.

2, the same chapter 2026-11-13, the other outcome of the probe, Bruce:
"'when' -- sounds like there's another option as well?":
- "an `await` on a `Future` is a `yield` when the `Future` is still
  waiting for its result." -> "an `await` on a `Future` has two cases.
  If the `Future` has its result, the `await` expression takes that
  value and the coroutine keeps running. If the `Future` is still
  waiting for its result, the `await` is a `yield`."
- Here the other case does differ (a probe: `send(None)` on a
  coroutine awaiting a finished `Future` raises `StopIteration` with
  the result and yields nothing), so the condition stays and the
  other case gets its sentence. A "when", "if", or "unless" clause on
  a claim about what Python does is the same modifier as an
  adjective: say what the other branch does, or say that it is the
  same. The sentence came from Claude's super-prose pass, which moved
  "that has no result yet" into a "when" clause to clear a watch-word
  hit and did not apply this test to the result.

3, the same chapter 2026-11-15, a time word on a standing fact, in a
sentence from Bruce's hand, found when he asked: 'review "The
Suspended Frame" subsection to make sure I didn't make anything
incorrect with my edits':
- "At a `yield`, Python unlinks the generator's execution frame from
  the call stack, after which the execution frame lives on the heap
  inside the generator object, with its locals and position intact."
  (`8c183f7f`) -> "... from the call stack. The execution frame lives
  on the heap inside the generator object, so it stays there with its
  locals and position intact." (`d1f568e5`)
- "After which" is the narrowing modifier in time form. It says the
  frame is on the heap from the `yield` on, and so that it was
  somewhere else before. The frame is in the generator object from the
  generator's creation. The `yield` changes its link to the call stack
  and leaves it where it is. The standing fact took a sentence in the
  present with no time word, and the event stayed with the `yield`.
- His edit had joined two of Claude's sentences ("so the frame stops
  being a stack frame. The execution frame lives on the heap ..."),
  and the connective that joined them carried the new claim. A
  sentence made by joining two true sentences is probed at the join.
  The review he asked for changed this one sentence.

4, `46_Effects--Stateless` 2026-11-17 (`4a441c90`), the second
chapter, was Claude-written, Bruce: "does 'Never' also stand in with
Depend and Try?":
- "In `Success`, `Never` stands in for both `A` and `E`." stood under
  a table of three aliases. -> the table gained a "Full signature"
  column (`Effect[Never, Never, R]`, `Effect[A, Never, R]`,
  `Effect[Never, E, R]`), and the sentence became "`Never` stands in
  for each parameter an alias leaves out." with "A union with `Never`
  is therefore the same type as the union without it."
- "In `Success`" is the narrowing modifier, set on one row of a table
  the reader has just read, so the question is about the other rows.
- Probe, `ty` 0.0.104: `Depend[Need[Console], None]` and
  `Effect[Need[Console], Never, None]` both reveal as
  `Generator[Need[Console], Any, None]`, `Try[KeyError, int]` and
  `Effect[Never, KeyError, int]` as `Generator[KeyError, Any, int]`,
  and each assigns to the other. The library writes `Never` in
  `Success` alone (`Generator[Never, Any, R]`), since `A | Never` is
  `A`.

5, the same chapter and day, Bruce: "why are we introducing
'synchronous' here?":
- "A synchronous program calls it once, at the outermost edge." in
  The Simplest Effect. The other case, an asynchronous program that
  awaits `run_async()`, is in Where to Call `run()`, 1,300 lines on.
  -> cut, as a preview of that section (C21, sighting 2). When the
  other case differs and belongs to a later section, the claim
  belongs there too.

6, the same chapter 2026-11-18, the narrowing in noun form, a member
where the paragraph's rule is about the class, Bruce on the chapter's
opening: "should this be Effect rather than dependency?":
- "If you forget to declare a dependency, the check fails. If you
  forget to supply one, the check fails." -> "If you forget to declare
  an Effect, the check fails. If you forget to supply a dependency,
  the check fails."
- The sentence above says "handles each Effect or declares it", and
  the one two lines below says "declare each Effect and supply each
  dependency". Between them "declare" took "a dependency", so the
  reader asks whether an undeclared failure passes the check. A
  dependency is one kind of Effect (a `Need` in the Ability channel).
  A failure is the other kind.
- Probe, `ty` 0.0.104: `announce()` from `announce.py` with its
  signature cut to `Depend[Need[Console], None]` draws an
  `invalid-yield` at `yield from score(name)` ("expression of type
  `KeyError`, expected `Need[Console]`"). The claim holds for the
  class, so the class noun goes in.
- "One" in the second sentence pointed at "a dependency". With the
  first noun changed it would point at "an Effect", which nobody
  supplies, so that sentence got its noun in the same edit.
- Why the passes missed it: the two sentences date from 2026-08-03
  (`77571c27`), when the paragraph spoke of dependencies. The
  sentences on both sides were rewritten on 2026-11-16 and 2026-11-17
  with "Effect" as the object of "declare" (C89's repair and Bruce's
  rewording of it), and neither edit reread the paragraph for the
  verb's other object. The sentence is true (`undeclared_need.py`), so
  every claim check passed it.
- The test for a pass: when a paragraph states a rule of a class
  ("declares each Effect"), list the objects its other sentences give
  the rule's verbs. A member of the class in that list is this shape.
  Run the claim with the class noun, and write the class noun when it
  holds.
- Keep: a passage about the member alone (the section Declaring a
  Dependency, whose listing has one `Need` and no failure).
- Scale: a grep of both trees for "declare" or "undeclared" with a
  dependency as its object found this line and that section's title.
- The tool, the same day (Bruce: "what could we have done to have
  caught that?"): `[VERB+OBJ]`, a survey rule in `tip sentence-shapes`.
  A rule sentence gives a verb an object with "each", "every", "all",
  or "any", and the rule fires on another sentence of the paragraph
  that gives the verb a generic object with a different noun ("a
  dependency", a bare plural). On the chapter as it stood it prints
  one hit, this sentence. A first scan with no generic-object test
  had 51 hits over both trees, nearly all an instance ("Python
  accepts the new method") or an unrelated use of a common verb. With
  the test the book has 8: 7 keeps (a contrast, a consequence the
  passage draws, an instruction), recorded in the survey baseline,
  and chapter 44's "Its `bind effect` rebinds a handler separately
  from its use" beside "A separate `using` clause rebinds each
  implementation", left unjudged for Bruce. The rule misses a rule
  sentence with no universal word, a pronoun object ("declares it"),
  a passive, and a rule in another paragraph, so the by-hand list of
  each rule verb's objects stays in the pass.

7, `22_Patterns--Iterators` 2026-12-16, a member noun on a claim about
the class, in the section Bruce flagged (C67 sighting 8):
- "A generator can be infinite. A `while True` loop that yields
  forever, or `itertools.count()`, produces values on demand with no
  end." -> "An iterator can be infinite. A generator whose `while
  True` loop yields forever, or the iterator that `itertools.count()`
  returns, produces values on demand with no end."
- Probe: `isinstance(itertools.count(), Generator)` is `False`, so the
  second example was not one of the things the subject names. When a
  claim has examples, test each one against the subject.

**Promotion.** Proposed: three chapters.

**Home.** ambiguity (Accrued shapes) | super-prose (pass 6) | this
file.

### C71. A listing that leaves the section's running example says what question about that example it answers

**Test.** A section has followed one example (the mousetrap, the
booking) through several listings, and the next listing uses new
names that the example never had (`tick()`, `tock()`), under a
lead-in that names neither the example nor the question: "One shape
looks like a transition and is a delegation:". The reader cannot tell
whether the section has moved on. Write the lead-in from the running
example: say what that example does ("a state returns the next state
and `trampoline()` delegates to it"), state the alternative or the
question the new listing takes up ("The alternative is for each state
to delegate to the next state itself, with `return (yield from
luring())` in place of `return luring()`"), and introduce the new
names as an instance of it ("`tick()` and `tock()` are two states
written that way:"). When the section has no subsections and the new
listing opens a question of its own, it also gets a heading that
names the question ("Why a Trampoline"). The paragraph that returns
to the running example afterward starts a new paragraph and names the
example's function ("`trampoline()` keeps the chain one level deep").

**Keep when.** The new listing reuses the example's names or imports
its module, so the tie is in the code; or the previous paragraph
already posed the question the listing answers.

**Sightings.** 1, `45_Effects--Generators` 2026-11-12, was
Claude-written, Bruce: "this subsection has been about mousetraps and
so the rest of this is kind of an abrupt change; does it need it's
own subsection or some other clarification?":
- "One shape looks like a transition and is a delegation:" -> a
  heading, "### Why a Trampoline", and the three-sentence lead-in
  quoted in the test.
- Why the passes missed it: every prose pass reads sentences and
  paragraphs, and this fault is between a listing and the section
  around it. Super-prose's scope says headings stay, so no pass could
  add one. `survey self-name` and `survey absent-name` test a lead-in
  against the listing under it and never against the listings above.
  The lead-in's "One shape" is a vague subject the literal pass could
  have caught, and it would have rewritten the sentence without
  supplying the tie.

**Home.** cohesion (Accrued patterns) | super-prose (pass 4 and Scope)
| this file.

### C72. In a listing walkthrough, the code's actor gets the verb, not "I"

**Test.** A paragraph walks a listing, and a sentence makes "I" or
"we" the subject of a verb about the code: "because I typed them",
"I added a `return`", "we pass `None`". The book's "I" gives an
opinion or the author's history, so here the reader stops to ask who
is speaking and why the author appears. Give the verb to the thing on
the page ("because its annotation declares them"), or to "the
programmer" or "you" where a person must act. Check the pronouns in
the rest of the sentence while there: the cut "I" can leave an "it" or
"them" with two candidates ("reads them back without comparing them
with the calls in its body" -> "reads the annotation without comparing
it with the calls in `greet()`'s body").

**Keep when.** The sentence gives an opinion ("I find Structural and
Behavioral far less useful"), the author's history ("I wrote *Thinking
in C++*"), or a term the author coined ("what I call"); or the chapter
uses "we" for a step shared with the reader ("We can modify
`task_runner()`").

**Sightings.** 1, `A_Effect_Tracking` 2026-11-13, was Claude-written,
Bruce: "unusual use of 'I'":
- "`greet()`'s row lists `Ask` and `Tell` because I typed them, and
  `row()` reads them back without comparing them with the calls in its
  body." -> "because its annotation declares them, and `row()` reads
  the annotation without comparing it with the calls in `greet()`'s
  body."
- Why the passes missed it: the sentence is active and names an actor,
  so activate's tests pass it. `tip past-tense` skips a main-clause
  past whose subject is "I" or "we", and no other tool lists the
  pronoun. It was the one "I" in the appendix; the 16 others in
  `Chapters/` found by a grep for "I" plus a verb are opinion or
  history, in chapters 01, 20, 21, and 43.
- Sweep, 2026-11-13: every I, me, my, we, our, us, and let's outside
  code in `Chapters/` and `Solutions/`, 117 lines. No second site.
  The lines are the author's history (39 in chapter 01, the openers
  of 12, 20, 21, 38, 42, 43, and 46), quoted speech ("which build am
  I running?"), "I/O", an essay "we" (chapter 44's closing), and nine
  shared-step "we" sentences, all lead-ins or section openers, none
  inside a walkthrough: 26 (two), 30 (three), 31 (two), 45 (three,
  one of them "Here we see the typical case"). `Solutions/` has no
  authorial first person.

**Home.** activate (Accrued patterns) | super-prose (pass 7) | this
file.

### C73. An action verb needs a statement that performs it; an effect of a skipped statement is told as the skip

**Test.** A walkthrough sentence gives a clause an action verb
(drops, discards, removes, filters out, ignores) and the listing has
no statement that performs it: the clause is an `except` whose body
is `pass`, or a `continue`. The effect is real, and its cause is a
statement that did not run. Write the three facts in order: the call
that raises ("`next(job)` raises `StopIteration`"), the statement the
exception skips and why ("`next(job)` is inside the argument to
`append()`, so the exception arrives before `append()` runs"), and
the state that results ("that job stays out of `ready`"). The source
of an exception is the call that raises it, not the object the call
was made on: "`next(job)` raises", not "the `StopIteration` from a
job".

**Keep when.** A statement performs the verb (`del`, `pop()`,
`remove()`, a comprehension's `if`), or the handler has a body that
acts.

**Sightings.** 1, `45_Effects--Generators` 2026-11-13, was
Claude-written, Bruce: "the StopIteration comes from next(job), and
the sentence makes it sound like this is an active thing. I think
what happens is the append() never occurs because of the
StopIteration":
- "The `for` loop's `except` catches the `StopIteration` from a job
  that finishes before its first `yield`, and drops that job." ->
  "When a job finishes before its first `yield`, `next(job)` raises
  `StopIteration`. `next(job)` is inside the argument to `append()`,
  so the exception arrives before `append()` runs, and that job stays
  out of `ready`."
- Why the passes missed it: the sentence is active, positive, and
  names an actor, so activate (R55, R61) and positive pass it, and a
  pass that prefers a named actor and a positive verb would write it.
  Every pass checks a claim against the listing by its outcome, and
  the outcome is true: the job is not in `ready`. No pass asks which
  statement performs the verb. The next sentence in the paragraph
  already had the right form ("The `continue` then skips the
  `append`"). A grep for `except`, `pass`, or `continue` with such a
  verb found no second site in `Chapters/` or `Solutions/`.

2, the same paragraph the same day, Bruce: "I see what this is saying
but 'leaves' is a strange way to put it":
- "The `continue` then skips the `append`, and the job leaves
  `ready`." -> "`popleft()` has already removed that job from `ready`,
  and the `continue` skips the `append()` that puts a job back."
- The thing removed was the subject of its own removal, with an
  intransitive verb (leaves, exits, drops out), and the statement that
  removed it ran several lines earlier. The test is the same: find the
  statement, and give its actor the verb. Sighting 1's repair left
  this sentence alone and its analysis called it "the right form", so
  a repair under this rule reads the neighboring sentences with the
  rule too.
- The session's sweep for a thing that "leaves" a container
  (`leaves? (the (queue|list|set|pool)|a code span)`, 46 lines, all
  but four the transitive "leaves `x` as it was") rewrote three more:
  chapter 45's `task_runner.py` walkthrough ("so the finished job
  leaves the queue" -> "`[1]` has already removed that job from the
  queue, so it stays out"), chapter 06 ("`noisy` leaves the set" ->
  "Python removes `noisy` from the set"), and chapter 15 ("the item
  leaves the pool and comes back" -> "the lease takes an item from
  the pool and returns it"). These are Claude's finds, not flags of
  Bruce's, so they are not counted toward promotion.

3, `47_Effects--Stateless_in_Practice` 2026-12-12, the test's last
sentence alone, an object as the subject of "raises", found in the
super-prose pass Bruce asked for over "`repeat()` and `memoize()`"
(Claude's find, not a flag of Bruce's, so it is not counted toward
promotion):
- "An unhashable one, such as a `list`, raises a `TypeError` at the
  call." -> "A call with an unhashable argument, such as a `list`,
  raises a `TypeError`." The argument raises no exception.
  `lru_cache` hashes the arguments when the memoized function is
  called, and that call raises (probed: `TypeError: unhashable type:
  'list'`, before any `run()`). With the call as the subject, "at the
  call" had nothing left to say.
- The test for a pass: grep the scope for `raises` and read each
  subject. A value, an argument, a key, or a field gives the verb to
  the call or the statement that received it.
- This sentence of the test, the source of an exception, now has two
  chapters, and the skipped-statement test above it has one. If it is
  promoted, it is a rule of its own. C79 held two rules and was split
  at promotion into R76 and R77.

**Home.** literal (Accrued patterns) | super-prose (pass 1) | this
file.

### C74. An analogy to an earlier listing names the real system and maps the listing's terms before using them

**Test.** A paragraph says a real system is like an earlier listing
("an event loop, a driver like the one in `task_runner_send.py`") and
then describes the system in the listing's words (turn, request,
answer). Three things can be missing. The system is not named in the
sentence, so the reader asks which loop. A fact the sentence depends
on comes later in the paragraph (that a coroutine has `send()`, that
`await` yields). The listing's words are used for the system's parts
with no sentence saying which part is which. Name the system, put
each fact before the sentence that uses it, and state the mapping in
a sentence of its own ("The `Future` is the request, and its result
is the reply"). Probe the real system before writing the mapping.

**Keep when.** The paragraph only points at the likeness and says no
more about the system, or the terms are the system's own (the
documentation calls it a request).

**Sightings.** 1, `45_Effects--Generators` 2026-11-13, Bruce:
"unclear, and is this the asincio event loop? It sounds like a
generator with ansering the request":
- "`asyncio.run()` starts an event loop, a driver like the one in
  `task_runner_send.py`. The event loop gives each task a turn and
  answers the request each task yields. Like a generator, a coroutine
  object offers `send()`, `throw()`, and `close()`." -> "`asyncio.run()`
  starts the `asyncio` event loop, a driver like `task_runner()` in
  `task_runner_send.py`. A coroutine object has `send()`, `throw()`,
  and `close()`, as a generator does, and each `asyncio` task drives
  one coroutine with `send()`. The event loop keeps a queue of the
  tasks that are ready to run, as `task_runner()` keeps `ready`, and
  runs the task at the front." The `await` sentences follow, with
  "The `Future` is the request, and its result is the reply." and
  "the loop puts the task back in the queue, the task resumes the
  coroutine".
- Why the passes missed it: each sentence passes alone. It is
  active, literal, and true of `task_runner()`. The cohesion pass
  tests old-before-new on a sentence's subject, and "the event loop"
  was old; the new information the sentence leaned on ("each task
  yields") was in its object. `tip overclaims` and the survey rules
  read no cross-system claim, and no listing stands under the
  paragraph for a pass to check it against.

**Home.** cohesion (Accrued patterns) | super-prose (pass 4) | this
file.

### C76. A restatement of a cited description says how it differs from the citation

**Test.** One sentence reports how another chapter describes a
construct ("[Concurrency] describes `await` as suspending a task
until the event loop resumes it") and the next describes the same
construct with the same verb ("`await` suspends the coroutine and
yields a `Future`"). The reader sees one fact stated twice and cannot
tell which sentence is the news. Open the second with the relation
("In this chapter's terms", "Underneath", "More exactly") and give it
a predicate the citation lacks: "an `await` on a `Future` that has no
result yet is a `yield`. The coroutine pauses at the `await`, and the
task's `send(None)` call returns the `Future`."

**Keep when.** The second sentence quotes the first to disagree with
it, and says so.

**Sightings.** 1, `45_Effects--Generators` 2026-11-13, Bruce:
"describes suspending twice?":
- the pair quoted in the test.
- Why the passes missed it: `tip stutter` reads a stem repeated
  within three tokens of one sentence, and these are two sentences.
  The cohesion pass asks that a connective state a real relation and
  has no test for a missing one between a citation and its
  restatement.

**Home.** cohesion (Accrued patterns) | super-prose (pass 4) | this
file.

### C77. An expression "evaluates to" its value; keep the taught verb and the noun already used

**Test.** A sentence gives an expression a verb other than the one
the Python reference and the chapter use for it: an `await`, `yield`,
or `yield from` expression "takes", "gets", "picks up", or "receives"
a value. The reader tries the verb's ordinary senses (accepts an
argument, removes the thing) before the meant one. Write "evaluates
to". In the same sentence, the thing keeps the noun it had a clause
earlier: "has its result ... evaluates to that result", not "that
value".

**Keep when.** The sentence is about the type ("the type the `yield`
expression produces", chapters 45 and 46), or the verb is the
construct's own (`send()` delivers, a function returns).

**Sightings.** 1, `45_Effects--Generators` 2026-11-13, Bruce:
"'takes' is unclear":
- "the `await` expression takes that value and the coroutine keeps
  running" -> "evaluates to that result"; and, found by grep, "the
  `await` expression takes its value from the `Future`'s result" ->
  "evaluates to the `Future`'s result".
- Why the passes missed it: Claude's super-prose pass wrote both,
  replacing "evaluates to that result", to avoid a third "result" in
  the paragraph and to show that the reply does not arrive through
  `send()`. The stutter skill forbids a synonym for a technical term,
  and its test was not applied to a verb. The literal pass's list of
  figures has no entry for a plain verb with several plain senses.

2, `47_Effects--Stateless_in_Practice` 2026-12-12, the second
chapter, was Claude-written (Opus 5.5, `84ccf19f`), found by the
super-prose pass Bruce asked for over "What Retry Cannot Judge" (the
reading is Claude's; Bruce has not ruled on it):
- The taught verb here is one the paragraph gave its own mechanism,
  not the reference's: "counts any returned `Exception` as a failed
  attempt". The next two sentences about that test varied it: "so
  `retry()` treats it as a fresh failure" -> "so `retry()` counts all
  three attempts as failed"; "`retry()` sees a success and stops
  after one fetch" -> "`retry()` counts a `str` as a success and
  stops after one fetch".
- A reader who meets "counts", then "treats", then "sees" looks for
  three things `retry()` does, and it does one: it matches the
  returned value against `case Exception()`. With one verb, the
  passage shows the one test applied to an exception and to a `str`.
  R10 holds the figures in these sentences ("fresh", "sees").
- Scale: with line breaks joined, 107 sentences in both trees have a
  code span as the subject of "sees", "reads", or "treats" (8, 88,
  and 11). The nine in chapter 47 and its Solutions file were read
  and kept, most of them a function that reads data ("`archive()`
  reads the clock twice") or a "treats X as Y" where no other verb
  has been given for the act ("`handle()` treats the exhausted
  script as the end of the program"). The others are unread.

**Promotion.** Proposed: two chapters. The test would widen from an
expression's verb to any verb the passage has given a mechanism.

**Home.** literal (Accrued patterns) | super-prose (pass 1) | this
file.

### C78. Two cases that end alike state the shared ending once

**Test.** A paragraph walks two cases, and the walk of the second
ends on the predicate that ended the first ("the `await` expression
evaluates to that result" ... four sentences on, "and the `await`
expression evaluates to the `Future`'s result"). The reader hears the
first case again and asks whether the walk has gone back to it. Walk
the case with the steps first, give the short case one sentence, and
state the ending they share once, after both, marked as shared ("In
both cases the `await` expression evaluates to the `Future`'s
result").

**Keep when.** The repeat is the claim, a deliberate parallel set
side by side ("returns `None` ... also returns `None`"), or the two
endings differ in a word the reader needs.

**Sightings.** 1, `45_Effects--Generators` 2026-11-13, Bruce: "echoes
an earlier sentence in the paragraph so it confuses me":
- "If a coroutine awaits a `Future` that has its result, the `await`
  expression evaluates to that result and the coroutine keeps
  running. If the `Future` is still waiting ... the task calls
  `send(None)` again, and the `await` expression evaluates to the
  `Future`'s result." -> the waiting case first, ending "which
  resumes the coroutine at the `await`", then "If the `Future` has
  its result when the coroutine reaches the `await`, the coroutine
  keeps running. In both cases the `await` expression evaluates to
  the `Future`'s result."
- Why the passes missed it: the echo is Claude's, made in two steps.
  The C70 repair added the first case in front of a paragraph that
  already ended on that predicate, and the C77 repair then gave both
  sentences one verb. `tip stutter` reads a window of three tokens
  inside a sentence. A repair that adds a case to a paragraph rereads
  the whole paragraph for what the new sentence now repeats.

**Home.** cohesion (Accrued patterns) | stutter (Accrued shapes) |
super-prose (pass 4) | this file.

### C80. Two paragraphs that make one point between them become one paragraph that states it

**Test.** Say in one sentence what each paragraph tells the reader.
Two short consecutive paragraphs fail when the first's sentence is a
premise, a definition, or a recollection that the first paragraph
never uses, so the reader reaches the break and asks "so?", and the
point exists only when both are read together. A second tell is the
paragraph after them: it opens on a pointer to a relation ("That
difference matters when ...", "That asymmetry", "The distinction")
that neither paragraph stated as a relation, and the reader assembles
the relation from several sentences. This is R29 run the other way.
R29 splits one paragraph that holds two concepts, and this joins two
paragraphs that hold one. Repair: write one paragraph that states the
point. For a contrast, give each side one sentence, in concrete terms
(what each one does at the call and at the return), and give the two
sentences subjects of one kind: "the caller ... The called function
...", two roles, where the old pair set "the caller", a role, against
"An ordinary function, when called,", a kind. A qualifier both sides
need ("ordinary") goes in the sentence that sets up the pair. Cut the
premise when the chapter has already made it, and keep one statement
of each half (R19). The pointer that opens the next paragraph is part
of the fault and goes in the same edit (C82, and sighting 2 below):
the next paragraph opens on its own subject, an example with
"Consider", and its sentences reuse the claim's words.

**Keep when.** The first paragraph is a claim the second illustrates
with an example or a listing of its own. Later text uses each
paragraph separately. The premise is new to the chapter and needs its
own sentences before the claim can stand on it (C18).

**Sightings.** 1, `45_Effects--Generators` 2026-11-13, was
Claude-written, Bruce: "see if you can make this clearer and simpler,
possibly combine into one paragraph that makes the point":
- "The chapter's opening treats a function's position in its body as
  state. Halfway through a loop, a function has done part of its
  work. Its position determines what it does next." and, as a second
  paragraph, "A call preserves the caller's position and locals. The
  caller waits in the middle of its body and continues from that
  point when the call returns. An ordinary function, when called,
  starts at its first line every time and loses its position and its
  locals when it returns." -> "When an ordinary function calls
  another, the caller waits in the middle of its body. When the
  called function returns, the caller continues from that position,
  with its local variables intact. The called function starts at its
  first line on every call, with a new set of local variables." Six
  sentences in two paragraphs became three in one. The repair left
  "That difference matters when" at the head of the next paragraph
  (sighting 2).
- Why the passes missed it: every sentence passes the sentence tests
  (active, literal, positive, short), and the fault is the distance
  from the first sentence to the point. R29 and the cohesion skill
  test one paragraph for two concepts and have no test for two
  paragraphs with one concept. R29's keep says a paragraph of three
  sentences or fewer rarely splits, and no test asks whether such a
  paragraph makes a point. R19 let both of its shapes through (see
  its 2026-11-13 sighting). The last sentence had been repaired twice
  at Bruce's flags, "on the called side" on 2026-11-07 and ", when
  called," on 2026-11-13, one phrase each time, and neither repair
  reread the paragraph for the contrast the sentence closes. "Loses
  its position ... when it returns" described a function that has run
  to its end. The next paragraph uses a different fact, the first
  line on every call, and the new sentence states that one with the
  new locals beside it.
- A grep for the second tell,
  `^(That|This) (difference|distinction|contrast|asymmetry)`, finds
  three sentences in `Chapters/`. The other two are keeps. Chapter
  19's "That distinction determines which tool to use" follows two
  italic definitions, *I/O-bound* and *CPU-bound*, so the two sides
  have names. Chapter 37's "That asymmetry is the expression problem"
  follows one sentence that states both sides. "The difference is
  ..." (six more) states the relation itself and is not the tell.
  `tip overclaims`, `tip pointers`, `tip stutter`, and `tip
  sentence-shapes` print no hit on the new paragraph.

2, the same section an hour later, Bruce: "what difference":
- "That difference matters when a producer computes a series of
  values and a consumer uses them one at a time. ... Consider a
  consumer that calls the producer. The consumer keeps its loop.
  Without generators, the producer restarts at its first line on
  every call," -> "Consider a producer that computes a series of
  values and a consumer that uses them one at a time. ... If the
  consumer calls the producer, the consumer keeps its loop. Without
  generators, the producer starts at its first line on every call,".
  The second paragraph now opens on its example. Its case sentences
  carry the tie to the first paragraph: "calls" gives the roles, and
  "starts at its first line on every call" repeats the first
  paragraph's words, which is why "restarts" became "starts". The
  two cases are a pair of "If" sentences (R40). The paragraph was
  rewritten whole later the same day (C34's 2026-11-13 sighting);
  the "Consider" opener and the repeated words stayed.
- Sighting 1 named this pointer as the tell and kept it. Claude had
  just written both sides of the contrast, read "That difference"
  with the answer in mind, and reported that the two parallel
  sentences above it were enough. The rewrite had given the pointer
  less than the old text did. "Preserves ... loses" set two verbs
  against each other. The new sentences say what each function does,
  with four details that differ (waits, continues, the first line,
  the locals), and nothing calls any of them a difference. A rewrite
  of a paragraph retests every pointer in the paragraph after it,
  with the rewritten paragraph covered. C82 has the test for the
  pointer.

**Home.** cohesion (Accrued patterns) | super-prose (pass 4) | this
file.

### C81. An "each" after a plural subject leaves the sentence plural; two named items get a clause apiece

**Test.** A plural or compound subject, an "each" after the subject or
after its verb, and then a singular pronoun or possessive that points
back at the subject: "The producer and the consumer are each simplest
to write as its own loop". The verb is plural and "its" is singular,
so the reader looks for the singular noun "its" belongs to. "Each" is
singular as a determiner or as the subject ("each worker keeps its
own objects", "each of the two keeps its loop"). After a plural
subject it changes nothing: the verb and every pronoun after it stay
plural. A second tell is "each" directly before a superlative or a
predicate adjective ("are each simplest"), which the reader tries as
a unit. Repair: with two named items, give each one a clause ("The
producer is simplest to write as a loop, and so is the consumer").
With more than two, or where the pairing is the point, keep the
plural through the sentence ("each keep their own loop").

**Keep when.** The sentence is plural throughout ("An instance and
its class each have their own attribute dictionary", chapter 9;
"`Garlic`, `Olives`, and `Feta` each write their name once", chapter
14), or "each" is the determiner of a singular noun.

**Sightings.** 1, `45_Effects--Generators` 2026-11-13, was
Claude-written, Bruce: "'each' and 'its' seem odd here":
- "The producer and the consumer are each simplest to write as its
  own loop." -> "The producer is simplest to write as a loop, and so
  is the consumer."
- Why the passes missed it: Claude wrote the sentence that morning
  (`c205b2e4`) as the repair of Bruce's "'each' vague" on "and each
  is simplest to write as a loop of its own". The repair put the two
  names in front of the old predicate, changed "is" to "are", and
  kept "each ... its own" from the singular sentence. The antecedents
  skill then recorded the result as its model repair, so the next
  pass would have copied it. No tool reads agreement. A grep of both
  trees for a plural verb, "each", and a singular "its" finds this
  sentence alone, and the book's other sentences with "each" after a
  plural subject are plural throughout, chapter 45's own "the
  producer and the consumer each keep their own loop" among them.
  The general cause is a repair that changes a sentence's subject and
  leaves the rest of the sentence as it was written for the old one.
- `tip sentence-shapes ARGS=--survey` lists the new sentence under
  `[AND]`. It is a pairing of two parallel facts (R67's keep), and
  "so is" needs the first clause beside it.

**Home.** antecedents (Accrued patterns) | super-prose (pass 5) | this
file.

### C82. A demonstrative with a relation noun points at a relation the passage has stated

**Test.** A sentence opens on "That", "This", "These", or "Those" and
a noun for a relation between things: difference, distinction,
contrast, asymmetry, trade-off, gap, split, separation, overlap. The
passage above describes the things and never states the relation. No
one sentence holds both sides, and the noun has no cognate above it
("differ", "unlike", "separately"). The reader has the parts and must
decide which of their details the noun means. Bruce, on chapter 45's
"That difference matters when a producer computes a series of values
and a consumer uses them one at a time": "what difference". This is
`[SAME+NEW]` (R63) for a demonstrative: the noun after the pointer is
one the passage has not used. In that sentence the pointer, the noun,
and the verdict "matters" told the reader nothing, and the content of
"matters", which function keeps its loop, came three sentences later.
Repair: drop the frame and say what happens. A sentence that leads
from a claim into an example opens the example ("Consider a producer
that computes a series of values and a consumer that uses them one at
a time"), and the example's sentences repeat the claim's words so the
reader can match them ("The called function starts at its first line
on every call" above, "the producer starts at its first line on every
call" below). Where the bridge has to stay, put both sides in it
("The difference between X and Y").

**Keep when.** One sentence directly before the pointer states both
sides (chapter 37: "In a design where adding a type means writing one
new class, adding an operation ordinarily means editing every class.
That asymmetry is the expression problem"). The two sides are terms
the passage defined (chapter 19's *I/O-bound* and *CPU-bound*). The
phrase states its own two terms ("That separation of a request from
its fulfillment", "That split between the table and the body"). The
noun is a nominalization of the sentence before it, the form the
antecedents skill asks for ("The generator chooses what to ask next
... That choice is the conversation"; "Both move into it. That
overlap breaks the invariant").

**Sightings.** 1, `45_Effects--Generators` 2026-11-13, was
Claude-written, Bruce: "what difference":
- the pair quoted in C80's second sighting.
- Why the passes missed it: the antecedents skill said to keep a
  "this" that carries its noun, and `tip pointers` lists a
  demonstrative pronoun and skips a demonstrative with a noun.
  `[SAME+NEW]` reads "same" alone. C67 tests the noun after "such a",
  "this", or "that" when it is a role noun for a function. The
  literal pass reads for a verdict in place of a mechanism and passed
  "matters", since the sentence's when-clause has content. The
  sentence stood from 2026-11-05 with "preserves ... loses" above it,
  and Bruce flagged it the hour that paragraph was rewritten (C80).
- Scale, measured the same day. 231 sentences in `Chapters/` open on
  a demonstrative and a noun, and in 100 of them the noun's first
  five letters are absent from the 12 lines above. Most of the 100
  are the kept nominalization ("That sharing", "That guarantee",
  "That ordering"), so the wide shape is no survey rule. The relation
  nouns are few:
  `^(That|This|These|Those) (difference|distinction|contrast|asymmetry|trade-off|gap|split|separation|overlap)`
  finds 12 sentences in both trees after this repair, and all 12 were
  read. Eleven are keeps under the four conditions above. One is a
  possible second sighting, left for Bruce:
  `20_Patterns--Rethinking_Objects` "This trade-off is the expression
  problem", where the two sides are in the paragraph before and "The
  OOP approach assumes ... That assumption often fails." stands
  between them and the pointer.

**Home.** antecedents (Accrued patterns, and the keep for "this" with
its noun) | super-prose (pass 5) | this file.

### C83. A sentence that says a call is given an argument says what the call then does

**Test.** A walkthrough sentence explains a line by naming an argument
or option the call carries ("takes a default of `""`", "passes
`strict=True`", "with a timeout") and stops there. The reader who does
not know the API has the name of the argument and must supply its
effect, and the effect is the explanation. Bruce, on chapter 45's "A
Python iterator ends, so the `next()` call in the `match` statement
takes a default of `""`": "which means it returns "" instead of
StopIterator?" The "so" also skipped a step: an iterator that ends is
no reason for a default until the sentence says what `next()` does at
the end. Repair: state what the call does without the argument, then
what it does with it ("`next()` on an iterator with no more items
raises `StopIteration`. The `next()` call in the `match` statement
passes `""` as a second argument, and `next()` returns that default
when `chars` has no more characters"). Where the listing holds the
same call without the argument, say what happens at that one too.

**Keep when.** The chapter taught the argument's effect earlier under
that name and the sentence cites it, or the next sentence states the
effect.

**Sightings.** 1, `45_Effects--Generators` 2026-11-13, was
Claude-written, Bruce's question quoted above:
- Why the passes missed it: "default" is the documented term, so the
  literal pass's first test passed it, and the vague-description read
  looks for an abstract noun or a verdict, not an argument named in
  place of its effect. The next sentence ("`case "":` matches that
  default") used the default and so read as the explanation. The
  argument walk in super-prose pass 3 tests a "so" for its licensing
  fact outside a listing walkthrough, and this "so" is inside one.
- Scale: a grep of both trees for `takes (a|an|the) (default|second|
  third|optional|keyword|flag)` and `with a default of` found no
  second site of the shape, so there is no tool and no sweep.

**Home.** literal (Accrued patterns) | super-prose (pass 1) | this
file.

### C84. A sentence that reports what an unseen source shows, to confirm the listing, is cut

**Test.** After a listing and its walkthrough, a sentence says that a
figure, flowchart, or table in a cited source has the same parts
("Conway's flowchart of the coroutine version has those two steps in a
row: a write of the asterisk, then a write of the character after
it"). The page does not show that source, and the listing has already
made the point, so the sentence asks the reader to picture an artifact
in order to learn nothing new. Bruce: "not sure if this is necessary,
we don't see or want to look at the flowchart". Cut it. A reference
that only places a fact in the source names the source without its
artifact ("In Conway's flowchart the cards keep coming" -> "In
Conway's version").

**Keep when.** The sentence quotes the source's words, the source's
artifact is reproduced on the page, or it reports a fact about the
source that the listing does not show (how it differs from the
listing, a date, a name the source coined).

**Sightings.** 1, `45_Effects--Generators` 2026-11-13, Claude-written:
- the two sites quoted above, one cut and one reworded.
- Why the passes missed it: the sentence is true, literal, positive,
  and sourced, and every pass tests how a sentence says its claim. No
  pass asks whether the reader can see the thing the sentence
  describes or whether the listing already made the point. It was
  written to tie the generator back to Conway's paper, a goal the
  quotations above it already meet.
- Scale: a grep of both trees for `flowchart` and for a possessive
  before `diagram`, `figure`, `table`, or `pseudocode` found no other
  site (the four other hits are the book's own figures and tables).

**Home.** super-prose (pass 4) | this file.

### C85. A second example says it is one

**Test.** Two adjacent sentences each give an instance of one point,
and the second opens on an indefinite subject in the plain present,
with no word that marks it as another instance ("The PEP's motivating
example is the standard library's `tokenize()`, which keeps its place
in the source text from one token to the next. A recursive tree walk
keeps a whole recursion in progress between one node and the next.").
The reader cannot tell whether the second sentence continues the first
example, describes a part of it, or starts a new one. Open it as an
example, in one sentence that holds the marker, the thing, and what it
does: "Another example is a recursive tree walk that keeps a whole
recursion in progress between one node and the next." Additive: the
repair adds the marker and cuts nothing.

**Keep when.** None seen yet. The likely ones: a list whose lead-in
counts the examples, and a sentence that already carries "also", "for
example", or "such as".

**Sightings.** 1, `45_Effects--Generators` 2026-11-14, was
Claude-written (53eed859), Bruce on the page: "Is this talking about
the tokenize() example or something else?"
- the pair quoted above.
- Claude's first repair classified the thing in one sentence and gave
  its action in a second: "A recursive tree walk is a second producer
  of this kind. It keeps a whole recursion in progress between one
  node and the next." Bruce: 'Say "another example is a recursive
  tree walk that keeps a whole recursion ..."'. His form uses the
  plain marker and keeps the action in a relative clause, so the
  sentence needs no pronoun to carry it.
- Why the passes missed it: `alternative` (R57) reads a walkthrough
  for a sentence about code the listing lacks, and `antecedents`
  reads pointers. No pass asks whether two adjacent sentences are one
  example or two. The first sentence also gave "such a producer", two
  sentences down, nothing to point at, which is why the repair made
  `tokenize()` "a producer that keeps its place".
- Scale: this is the book's one "Another example"; no tool lists the
  shape.

**Home.** cohesion (candidate) | this file.

### C86. A sentence that says what a design keeps or leaves out of its source first says what the source has

**Test.** A sentence describes one thing as a cut-down form of another
with a verb of keeping or removing ("kept X and left out Y", "drops",
"omits", "without the"), and Y, the part removed, enters the passage
as that verb's object, often as a possessive nominalization ("left out
a coroutine's ability to hand control to any other coroutine"). The
reader has not been told that the source can do Y, so one phrase
gives the source's capability and its removal, and "left out" has
nothing to subtract from. Bruce: "left out from where?" X has the
same gap when the sentence does not say X is the source's ("kept the
suspended frame", with nothing to say the frame is a coroutine's).
Repair: state the source's capability in a sentence of its own, with
the source as subject and "can" ("A coroutine can hand control to any
other coroutine."). Then say what the design keeps, with its owner
("keeps the coroutine's suspended frame"), and say what the design
does where the source had the missing part, in a positive verb with
the content after a colon ("restricts the transfer: each `yield`
hands control back to the caller of `next()` or `send()`"). The
design is the subject, in the present, where the old sentence had the
document that proposed it and the past ("PEP 255 kept ... and left
out" -> "PEP 255's generator keeps ... and restricts").
A second form, from the second sighting: the members at hand are the
cut-down thing, their kind is the source, and "without" and a
participle denies them an ability of the kind ("The generators in this
chapter produce values without receiving any"). State what the reader
needs about the members first, with no denial, then give the ability a
sentence of its own.

**Keep when.** The passage has stated the source's capability within
a few sentences, or the omitted thing is an item the reader can see
in a listing or in the sentence ("`sets.py` leaves out a few
operators", "the short form leaves out `run-one`"), or an act the
reader knows ("returns `SHAPES[kind]` without calling it").

**Sightings.** 1, `45_Effects--Generators` 2026-11-15 (`8c183f7f`),
was Claude-written, Bruce's question quoted above, on «and left out»:
- "PEP 255 kept the suspended frame and left out a coroutine's ability
  to hand control to any other coroutine. Each `yield` hands control
  back to the caller of `next()` or `send()`." -> "A coroutine can
  hand control to any other coroutine. PEP 255's generator keeps the
  coroutine's suspended frame and restricts the transfer: each `yield`
  hands control back to the caller of `next()` or `send()`."
- Why the passes missed it: the sentence opens a subsection. The
  nearest description of a coroutine is Conway's quotation 280 lines
  above, in another subsection, and the paragraph before the sentence
  is about CLU. The positive pass reads "left out" as a verb
  that means "did not" and looks for a positive form of the clause,
  with no test for whether the passage has stated the thing removed.
  The cohesion pass reads old before new by subject, and the new fact
  sat in an object. C18 tests a premise under "If", "Since", or
  "Because", and this premise was a noun phrase.
- Scale: `left out|leaves? out|leaving out` has about 65 lines in
  both trees. Read as a list, each one names an item of a thing the
  page shows (a parameter, a line, a `case`, a file path), which is
  the keep above. No second sentence describes a design by what it
  lacks of a source the passage has not described, so there is no
  tool and no sweep.

2, `22_Patterns--Iterators` 2026-12-16, the second chapter, was
Claude-written, Bruce on the first sentence: "confusing":
- "The generators in this chapter produce values without receiving
  any, so `Iterator[T]` annotates them. That annotation is the short
  form of a three-part type that also describes what a generator
  receives and what it returns. [Generators] covers the full form,
  which an Effect system needs." -> "Each generator function in this
  chapter declares `-> Iterator[T]`, where `T` is the type of the
  yielded values. A generator can do more than yield values. It can
  receive a value through its `send()` method, and return a result
  when it finishes. [Generators] covers both, and the longer
  annotation they need."
- The chapter had not said that a generator can receive a value. The
  sentence that implies it came second, after the "so" that rests on
  it. Chapters 8, 15, and 16 mention the ability, each in a pointer to
  chapter 45.
- "Receiving" also reads as taking an argument, and then the sentence
  is false: `fibonacci(n: int)`, ten lines down, receives `n`.
  "Through its `send()` method" leaves one reading.
- "Which an Effect system needs" went too. The book defines the term
  in chapter 44, and the pointer is complete without it.
- The first draft of the repair read "A generator can also receive a
  value", an "also" after a change of subject (R49). `[ADD]` in the
  survey listed it, and "can do more than yield values" says what the
  ability adds to.
- Probe, `ty` 1.4.0: the 12 generator functions in the chapter's
  listings all declare `Iterator[...]`. Under that annotation `ty`
  reports `missing-attribute` for `send(3)` and
  `invalid-explicit-return` for `return 5`, so both abilities need the
  longer annotation.
- Why the passes missed it: the sentence began as a figure, "The
  generators in this chapter travel one way" (2026-07-27), and the
  clarity pass of 2026-09-06 (`8e7851e8`) wrote out what the figure
  stood for. That fact was the one the chapter lacked. No pass asked,
  of a figure it replaced, whether the page states the fact behind
  it. The `positive` pass keeps a negative that carries the claim.
- Scale: 107 other lines in both trees hold `without [a-z]+ing`, with
  the exercise copies in Solutions left out of the count. Read as a
  list, each denies an act the reader knows or the page describes.
  One sentence makes the same claim with a limiter, chapter 15's
  "`trace()` produces values alone, the shape that [Iterators]
  annotates `Iterator[T]`", left for Bruce.

**Promotion.** Proposed: two chapters.

**Home.** cohesion (Accrued patterns) | literal (Accrued patterns, the
check on a replaced figure) | super-prose (passes 1 and 4) | this
file.

### C87. A feature does not "reach" a version: the version adopts it, or a PEP adds it

**Test.** "Reached" or "reaches" with a language feature as its
subject and a release as its object ("`yield from`, which reached
Python 3.3 in 2012"). The verb is a figure of travel, the family of
"ships" and "lands" on the global CLAUDE.md's don't-use list, and it
has no actor. Write the adoption: "adopted in Python 3.3 (2012)", or
give the PEP the verb ("PEP 492 added `async`/`await` to Python 3.5
in 2015").

**Keep when.** A value reaches a number ("`counter` reaches 400"), or
execution reaches a line.

**Sightings.** 1, `45_Effects--Generators` 2026-11-15, Bruce's hand
(his working-tree edit, committed with `4944b211`; no edit call in
that session's transcript holds the new wording):
- "PEP 380's answer is `yield from`, which reached Python 3.3 in
  2012." -> "PEP 380's answer is `yield from`, adopted in Python 3.3
  (2012)."
- Scale: a grep of both trees for `reach(ed|es)? (Python|[0-9])` and
  `which reached` found one more site, two paragraphs above his in
  the same subsection: "added the send channel, which reached Python
  2.5 in 2006." It took his form in the commit that closed the pass,
  "added the send channel, adopted in Python 2.5 (2006)." The book has
  no other site, so there is no tool.

**Home.** literal (Accrued patterns) | the CLAUDE.md watch list,
beside "ships" and "lands", if promoted | this file.

### C88. A statement keyword that names one occurrence takes an article

**Test.** A preposition and a bare statement keyword in a code span,
standing for the moment the statement runs ("At `yield`, Python
unlinks the generator's execution frame"). The book treats the
keyword as a countable noun everywhere else ("a `yield`", "the
`return`", "each `yield`"), and a code span has no article of its own
to open a noun phrase, the gap that `tip pointers`' `[SUB]` rule
reads for after a subordinator. Write the article: "At a `yield`".

**Keep when.** The keyword is a verb ("the rule is to `await`"), or
the span is a piece of the code being read aloud ("`Num(0)` after
`return` is a constructor call").

**Sightings.** 1, `45_Effects--Generators` 2026-11-15 (`8c183f7f`),
Bruce's hand:
- "At `yield`, Python unlinks the generator's execution frame from the
  call stack" -> "At a `yield`, Python unlinks ..."
- Scale: a grep of both trees for a preposition before a bare
  `yield`, `return`, `raise`, `await`, `break`, or `continue` span
  found one more site of the shape, in the same chapter, "At `return`,
  Python discards the generator's execution frame", written by Claude
  on 2026-11-08. It became "At a `return`" in the commit that closed
  the pass. The other two hits are the keeps above.

**Home.** this file.

### C89. A check is not the act it checks: the checker verifies, and the act keeps its actor

**Test.** A sentence equates a check, a test, or a verification with
the property or the act it checks ("Those two checks are the Effect
tracking and delayed binding of a full EMS"), or credits the checker
with the act ("the type checker performs both"). Put the checker in
front of the act's own verb: "the type checker binds the dependency".
When that sentence is false, the original said it. Give the check
"enforces", "verifies", or "reports", and give the act its actor and
its verb in the same passage.

**Keep when.** The check is the whole of the thing: a test that is
the specification, a property that consists of a type check. A
checker that performs what the sentence names ("type inference, which
the type checker performs on every run").

**Sightings.** 1, `46_Effects--Stateless` 2026-11-16, was
Claude-written (`ac16ccdf`, 2026-09-25), Bruce on the chapter's
opening: "Does the type checker perform delayed binding?"
- "Those two checks are the Effect tracking and delayed binding of a
  full EMS. In Stateless, the type checker performs both." -> "Those
  two checks enforce the Effect tracking and the delayed binding of a
  full EMS. You declare each Effect, and you supply each dependency
  later. The type checker verifies both."
- The facts: chapter 44 defines delayed binding as "A caller or
  context supplies the implementation at some point after the
  function's definition". In Stateless the caller does that with
  `supply()`, and `run()` takes an `Effect[Async, Exception, R]`, so
  the type checker reports an Effect that still carries a `Need` (an
  `invalid-argument-type` on the `run()` call in `unsupplied.py`).
- A second fault rode on the first: "both" had two pairs to point
  at, the two checks and the two parts of an EMS (R66's shape). The
  repair's "both" follows a sentence with two verbs, declare and
  supply.
- Why the passes missed it: each claim check asks whether the
  outcome holds, and both checks do fail in the type checker. No
  pass asked who performs the act the check is named after. C73 asks
  that question of a statement in a listing; this is the same
  question asked of a tool.
- Scale: a grep of both trees for `checks? (is|are) the` and for
  `checker (performs|does|provides|supplies|binds)` found no other
  site. Appendix A's "type inference, which the type checker performs
  on every run" is the keep above.

2, the same sentences 2026-11-17 (`4a441c90`), Bruce's hand on the
repair:
- "You declare each Effect, and you supply each dependency later. The
  type checker verifies both." -> "The type checker ensures that you
  declare each Effect and supply each dependency."
- One sentence, with the checker as the subject of "ensures that" and
  the reader as the actor of both acts. "Later" and "both" went. The
  repair form is now: the checker "ensures that" the actor performs
  the act.

**Home.** `super-prose` pass 1 and the `literal` skill's Accrued
patterns | this file.

### C92. A "re-" verb claims an earlier time: write the plain verb until that time is on the page

**Test.** "Reuses", "redefines", "restates", or another "re-" verb
whose first occurrence the reader cannot name from the sentence and
the one before it ("Stateless reuses the word Effect for the whole
description a function returns", where the earlier use arrives in the
next sentence). Ask "used before by whom, for what?" If the answer is
not yet on the page, write the plain verb and let the sentence that
holds the earlier use make the comparison. It is the activate skill's
"again" pattern in a prefix: a word that implies a history where the
sentence states a standing relation.

**Keep when.** The first use is in the sentence or the one before
(chapter 7's "You therefore inherit an implementation, to reuse the
code from the base class", where the base class is the first user),
or in the listing above it, a sentence that names the one thing and
its several users together ("Every visitor reuses that one loop"),
"reuse" and "reusable" as a term (the OOP promise, a reusable
context manager), and a "re-" verb that is the operation's name
("re-raises").

**Sightings.** 1, `46_Effects--Stateless` 2026-11-16, was
Claude-written, Bruce on "reuses": "reuses or uses?":
- "Stateless reuses the word Effect for the whole description a
  function returns." -> "Stateless uses the word Effect for the whole
  description a function returns."
- The sentence after it drew the next flag, "The Effects of [Effect
  Management] are what that description declares" ("awkward"). The
  possessive joined a noun to a chapter title that contains the same
  word, so it read as the effects of managing effects, and the
  sentence opened on the far term and ended on the near one. -> "That
  description declares the Effects that [Effect Management] defines:
  the function's Abilities in `A` and its failures in `E`." The
  given term, "That description", now comes first, and the chapter
  link has a verb.
- The book read, the same day: the other "reuse" sites, 56 prose
  lines in 34 files once listings, anchors, link text, and the
  generated exercise quotes are set aside. Two rewritten, the rest
  kept.
  - Rewritten, no earlier user on the page:
    `24_Patterns--Template_Method`, "you reuse its existing classes
    and override methods" -> "you use its existing classes"
    ("existing" already says the classes came first);
    `23_Patterns--Singleton`, "*Borg* is a base class that any
    class reuses through inheritance" -> "uses through
    inheritance".
  - Kept, the first use is in the sentence or the one before, the
    largest group: "runs a module's top-level code once ... every
    later import reuses the loaded module"; "name a value in its
    `if` clause and reuse it in the result"; "builds the fixture
    once and reuses it"; "reuses the generator's implementation"
    (the generator is the first user); "reuses the caller's stack
    frame"; "`run_async()` reuses the running loop"; "the consumer
    reuses one of them", after the three producers; "`FloodGame`
    reuses `new_grid()` from `grid_observer.py`"; "[Confidence]
    reuses `withdraw()`", after the chapter that uses it first.
  - Kept, the first user is in the listing above: "A new `Visitor`
    subclass such as `Fly` reuses an existing operation" (`Bee`
    has it), "Every visitor reuses that one loop".
  - Kept, one thing and several users named together: "reuses a
    pool of workers instead of spawning one process per call",
    "Reusing `_` for every registration", "Several exercises below
    reuse the book's generic table-driven engine".
  - Kept, the word is the term: "reuse through inheritance" as the
    OOP promise in chapter 20, "reusable" for a context manager
    that can be entered twice (the documentation's word) and for an
    iterable, the Pattern Catalog's one-line definitions of *Thread
    Pool*, *Object Pool*, and *Mixin*, and the Solutions step labels
    ("**Reuse the chapter's model.**") whose next sentence names
    the source.

**Home.** `super-prose` pass 7 and the `activate` skill's Accrued
patterns | this file.

### C93. A claim about two names' spelling has "the names" as its subject

**Test.** A sentence compares two code spans that look alike
("`success()` and `Success` differ only in case") with the things as
its subject. The claim is true of the names and false of the things:
one is a function and the other is a type. Read the sentence with
each span replaced by what it denotes ("a function and a type alias
differ only in case"). If that is false, make the names the subject
("the names `success` and `Success` differ in the case of one
letter"), or cut the sentence and let the next ones say what each
thing is.

**Keep when.** The things do differ in that one respect ("The four
runs of one program differ only in what you supply").

**Sightings.** 1, `46_Effects--Stateless` 2026-11-17 (`4a441c90`),
Bruce: "not really, one is callable and the other is a type.
rewrite", then "or remove":
- "`success()` and `Success` differ only in case. `success()` is a
  function that builds an Effect. `Success` is the alias from the
  table, the type of that Effect." -> the first sentence cut.
- Why the passes missed it: the 2026-10-26 `tip overclaims` read
  tested each "only" by asking for a second member, and under the
  reading "the names" the bound holds. No pass read the subject for
  whether it was the name or the thing.
- Scale: a grep of both trees for `differ only in` found three other
  sites, each about the things, the keep above.

**Home.** ambiguity (Accrued shapes) | super-prose (pass 6) | this
file.

### C94. Under a listing that introduces several names, each name's facts sit in one paragraph, in the listing's order

**Test.** A listing introduces several names (`Success`, `success()`,
`run()`), and the paragraphs under it return to each name more than
once: what a thing is in one paragraph, what it is for four
paragraphs on, how it works in between. List the paragraphs under the
listing by the name each one is about. A name that appears at two
places in that list, with other names between, fails. Gather each
name's sentences into one paragraph (what it is, what it is for, how
it works), and order the paragraphs as the listing's lines show the
names: the signature, the body, the call.

**Keep when.** A later paragraph uses the name to explain a second
listing (the `SuccessEffect` walkthrough ends on `run()`).

**Sightings.** 1, `46_Effects--Stateless` 2026-11-17, The Simplest
Effect, Bruce: "seems like this sentence is introductory and belongs
with: 'success() is a function that builds an Effect ...'", then
"this whole section seems to just be a jumble and doesn't have a
good pedagogical sequence":
- The paragraphs ran `Success[int]`, `run()`, `success()` and
  `Success`, `double()`, `SuccessEffect`, `success()` again ("exists
  for yield-free functions like `double()`"), `double()` again. ->
  `Success` and what `Success[int]` says; `success()`, what it is
  for, and `double()` as an ordinary function that returns its
  Effect; the generator-function case; `run()`; `SuccessEffect`; the
  bridge to the next section.
- How it came about: each prose pass and each flag added or moved one
  sentence, and no pass read the section's paragraphs as a list of
  topics. Eight flags in this section and the one before it, the same
  day, were symptoms.

**Home.** cohesion (Accrued patterns) | super-prose (pass 4) | the
deep-review skill's teaching pass, which owns the order of a section
| this file.

### C95. "Leaves open" says a thing is undecided: say who decides it, or cut the clause

**Test.** "X leaves open what supplies that instance", "leaves open
which Abilities", "leaves open how". The phrase is a figure, and its
object is a free relative ("what supplies") that names nothing (R69's
shape with "what"). Ask who decides the open thing and whether the
passage has said so. If the sentence before says it ("code outside
the requesting function answers the `Need`"), the clause restates
that sentence and goes (R19). If nothing has, state the decision with
its actor ("the caller chooses the keywords").

**Keep when.** A file or a stream left open, the literal sense.

**Sightings.** 1, `46_Effects--Stateless` 2026-11-17, Bruce on
"leaves open what supplies": "awkward":
- "`need(SomeClass)` is an Effect that produces an instance of
  `SomeClass` and leaves open what supplies that instance:" ->
  "`need(SomeClass)` is an Effect that produces an instance of
  `SomeClass`:". The sentence before already says code outside the
  requesting function answers the `Need`.
- The chapter's other site: "The type records which Abilities each
  layer leaves open." -> "After each layer, the type lists the
  Abilities still to supply."
- Scale: a grep of both trees for `leaves? open` finds seven more
  sites in six files (chapters 08, 09, 21, 30 and Solutions 43 and 45
  twice), unread.

**Home.** literal (Accrued patterns) | super-prose (pass 1) | this
file.

### C96. A comparison listing gives its version of the running function a name of its own (listing)

**Test.** A listing shown for comparison defines a function with the
name the running example already uses (`greet()` in `greeter.py`,
then `greet()` in `untyped_greet.py`), and the prose then has to say
"the version that calls the built-in `print()`". Give the comparison
version its own name, and use the name in the lead-in: "Compare
`greeter.py`'s `greet()` to `plain_greet()`, which calls the built-in
`print()`:".

**Keep when.** The listing is the next step of the running example
and replaces the earlier version (`default_console.py`, `greet_all.py`,
and `console_protocol.py` each define the chapter's `greet()` again).

**Sightings.** 1, `46_Effects--Stateless` 2026-11-17, Bruce on
`def greet(name: str) -> None:` in `untyped_greet.py`: "give this a
different name so it isn't confused with the previous one":
- `greet()` -> `plain_greet()`, in the listing, its lead-in, and the
  sentence in Dependency Injection that refers back to it. That
  sentence said of both functions "neither names the `Console` it
  uses". The `print()` version uses none, and the sentence now reads
  "neither shows where the output goes".
- Scale: `dependency_injection.py` in the same chapter also defines a
  `greet()` for comparison, and its prose tells the two apart by file
  name ("`greet()`'s body matches `greeter.py`'s `greet()` line for
  line"). Left as it is, for Bruce's call.

2, `22_Patterns--Iterators` 2026-12-16, in the consistency check Bruce
asked for (the reading is Claude's), where an exercise names the
function and no file:
- `squares()` -> `checked_squares()` in `eager_validation.py` and the
  two sentences about it. `generator_lifecycle.py`, the section's
  running example, defines a generator function `squares()`, and this
  one is the plain function set against `lazy_squares()`. Exercise 4
  says "convert `squares()` into a `Countdown`-style iterable class",
  so the name had two candidates.
- Scale: a scan of `Examples/` finds 43 function names that two listings of one
  chapter define with different bodies, in 21 chapters, with test
  files and `main()` left out. None was read for this entry, and the
  Keep covers the next step of a running example.

**Promotion.** Proposed: two chapters.

**Home.** this file; the listing-design skill if promoted; the
reader's read in super-prose lists the question.

### C97. A concept's first example is not its trivial case alone: say it is the trivial case, then show each kind at its smallest (listing, additive)

**Test.** A section introduces a concept with one listing, and the
listing is the concept's trivial case: an Effect with zero Effects
(`double()` returning `Success[int]`). Say what the concept manages,
then look for it in the listing's output. If a plain function would
print the same line (`42`), the reader has seen the frame and nothing
in it. Say in the listing's lead-in that it is the trivial case, and
follow the section with one minimal listing for each kind of thing the
concept manages, each doing one thing, before the sections that teach
the machinery.

**Keep when.** The trivial case opens a graded series in its own
section (chapter 12's "`A` is the simplest case", chapter 45's "In the
simplest case", each followed at once by the next case).

**Sightings.** 1, `46_Effects--Stateless` 2026-11-17, Bruce on The
Simplest Effect: "the example here is the trivial case of a pure
function, and I don't think it gives enough context. What I'd like to
do is add minimal examples which each do only one thing: one that has
a single side cause, one that has a side effect, one that has an
error. This way the reader can see each one in isolation. Also
emphasize that the first example is the trivial case of a pure
function":
- "`success()` wraps a value in an Effect, and `run()` executes it:"
  over `simplest_effect.py`, the one example before Declaring a
  Dependency -> "The simplest Effect is the trivial case: the Effect
  that a [pure function] returns." in front of that lead-in, and a
  new section, One Effect at a Time, with `side_cause.py` (`roll()`
  reads a number from a `Need[random.Random]`), `side_effect.py`
  (`display()` writes to a `Need[Console]`), and `failure.py`
  (`inverse()` under `@throws(ZeroDivisionError)`).
- The bridge "`double()` takes everything it uses as its argument, so
  its Effect type has no dependency to declare. ..." went. Its
  definition, "uses an object created elsewhere", now sits under
  `side_cause.py`, where the first dependency is.
- How the three stay minimal: each dependency is a class a library
  provides, so each listing holds one function. Each construct the
  later sections teach (`need()`, `supply()`, `@throws`) gets one
  sentence the listing supports, with the link on its name (R16), and
  no sentence says a later section explains it (R7, C21).
- The three kinds map onto two channels, and the listings show it: a
  side cause and a side effect are each a `Need` in the Ability
  channel, and the exception is in the error channel.
- Why the reviews missed it: the deep-review skill's "Escalating
  difficulty" asks for "the smallest thing that makes the point", and
  four reviews and a reader's read took `double()` for it. The trivial
  case makes no point about Effects: no request, no failure, and the
  output a plain function prints.
- Scale: no tool or grep lists the shape. The book's two other
  "simplest case" sentences (chapters 12 and 45) are the Keep-when.

**Home.** this file; the deep-review skill's teaching pass (accrued
note, 2026-11-17), which owns a missing listing; the reader's read in
super-prose lists the question; the listing-design skill if promoted.

### C98. A reason given for a line that fails is tested on the line beside it that passes

**Test.** A sentence explains why one line of a listing fails a check
by saying what the checker does not do ("Structural matching decides
what `isinstance()` accepts, not what the type checker accepts").
Find a line in the same listing that passes the check, and ask
whether it passes because of the thing the sentence denies. If it
does, the reason is false and the failing line has another cause.
Write what the two lines share, then the cause that belongs to the
failing line.

**Keep when.** The passing line does not depend on the capability the
sentence denies.

**Sightings.** 1, `46_Effects--Stateless` 2026-11-18, found in the
`/super-prose 46` pass by the reader's read (the verdict question),
was Claude-written:
- "Structural matching decides what `isinstance()` accepts, not what
  the type checker accepts. `supply(Terminal())` still builds a
  handler for `Need[Terminal]`, which leaves `greet()`'s
  `Need[Console]` in place." -> "`Terminal` satisfies `Console` by
  structure, for the type checker as for `isinstance()`. The bare
  `supply(Terminal())` line fails the type check because `supply()`
  builds its handler from the static type of its argument. That
  handler answers `Need[Terminal]` and leaves `greet()`'s
  `Need[Console]` in place."
- The listing: the second line of `protocol_supply.py`,
  `supply(as_type(Console)(Terminal()))`, carries no
  `# type: ignore`. `as_type(Console)` returns a function annotated
  `(Console) -> Console`, and the type checker accepts a `Terminal`
  as its argument by structure.
- Why the passes missed it: each claim check asked whether the first
  line fails the type check, and it does. No pass tested the stated
  reason on the line that passes.
- Scale: no tool or grep lists the shape. Read each sentence that
  follows a quoted diagnostic and gives its reason.

**Home.** super-prose (the reader's read, the verdict question) |
this file.

### C99. A capability credited to a mechanism is searched for in the designs the book says lack the mechanism

**Test.** A sentence says a mechanism is how a system does a named
thing ("A handler can even invoke the continuation several times,
which is how native systems express retries and backtracking").
Grep the Part for the capability's word. If a design the book says
lacks the mechanism has the capability under that name (`retry()` in
Stateless, `retry` in ZIO, both without a continuation the handler
can invoke twice), the reader takes the two for one thing and asks
how the second design does it. Keep the capabilities that need the
mechanism and cut the one that does not, or say how the two differ.

**Keep when.** The capability appears nowhere else in the book, or
the sentence already states the sense that needs the mechanism.

**Sightings.** 1, `44_Effects--Effect_Management` and
`45_Effects--Generators` 2026-11-19, Bruce's question: "zio is a
library effect system, yet it is able to do things that native effect
systems achieve using continuations, like retries? Does Scala have
continuations?" Both sentences were Claude-written:
- "which is how native systems express retries and backtracking as
  ordinary handlers" -> "which is how native systems express a
  backtracking search as an ordinary handler" (chapter 44).
- "or resume it several times for a retry or a backtracking search"
  -> "or resume it several times for a backtracking search" (chapter
  45).
- The two senses: resuming a continuation a second time runs the rest
  of the computation again from the point of the Effect. `retry()` in
  Stateless and `retry` in ZIO run the whole computation again from
  its start, which needs a function to call again or a description to
  interpret again, and no continuation. Chapter 47 says so of
  Stateless ("a generator runs once. For the same reason, `retry()`
  decorates the function").
- The other repair, "say how the two differ", went into chapter 44's
  ZIO section the same day at Bruce's "add it": "A description is a
  value, so the runtime can interpret it more than once. When a
  description fails, ZIO's `retry` interprets it again from its
  start. A native handler that invokes the continuation a second time
  runs only the rest of the computation, from the point of the Effect
  forward."
- Chapter 47's limitation 3 already read "Invoking it repeatedly
  gives you backtracking and search", with no "retry", in a chapter
  whose operator list has `retry()`.
- Why the passes missed it: each sentence is true in the sense it
  meant, and the ambiguity pass reads a word's senses inside one
  passage. The second sense is two chapters on.
- Scale: the only other "which is how" in either tree is chapter 17's
  "which is how `list[int]` works at runtime", a keep.

**Home.** `ambiguity` (a word with two senses, read across the Part) |
super-prose (The order, 6) | this file.

### C100. A thing's dated history sits at one place in its paragraph, in date order

**Test.** List the dated steps in a paragraph: a version number, a
year, or a PEP with a verb of change (added, deprecated, removed).
Steps about one thing that sit at two places fail, and so do steps
out of date order. First ask which steps the paragraph's argument
uses. In an aside about another language that is usually the outcome
alone, so state where the thing ended up and by when, in one
sentence, and cut the steps between. Steps the argument does use are
gathered where the paragraph ends, in date order, each with what it
did. Write the description above them in one tense.

**Keep when.** The paragraph is itself a history told in order, or a
single dated step sits beside the one fact it dates ("adopted in
Python 3.3 (2012)").

**Sightings.** 1, `44_Effects--Effect_Management` 2026-11-19, Bruce
on Catch the Exception You Expect, flagging both fragments: "Can we
combine this C++ evolution at the end of the paragraph". Both
sentences were Claude-written:
- "Java's compiler checks the list (...), while C++, before C++17
  removed them, checked it at runtime" and, seven sentences on,
  "C++11 reduced its version to a single bit: whether a function can
  throw an exception." -> "while C++ checked its list at runtime" and
  "C++11 deprecated its lists and put a single bit in their place:
  whether a function can throw an exception. C++17 abandoned the
  lists altogether."
- The last sentence first read "C++17 removed the lists." Bruce, the
  same hour: "can we say 'abandoned exception specifications
  altogether'?" The verb and "altogether" are his. The object stayed
  "the lists": `noexcept` is an exception specification in the C++
  standard's terms, and the sentence before says it took the lists'
  place, so "exception specifications altogether" would say the bit
  went too. Local wording, no rule.
- The 2017 step came before the 2011 step, inside a clause that
  split "C++" from "checked". "Reduced its version to a single bit"
  said the lists were gone in C++11, which left C++17 nothing to
  remove. C++11 deprecated them and added `noexcept` beside them.
- Why the passes missed it: each sentence is true and reads alone.
  The straighten pass tests a subject held open at nine words, and
  this clause is four. No pass listed a paragraph's dates.
- Scale: a grep of both trees for a version between commas after
  "before" found this site alone.

- Revised the same day under C101: "put a single bit in their place:
  whether a function can throw an exception" -> "added the `noexcept`
  keyword, which states whether a function can throw an exception".
- Bruce's fourth flag on the two sentences, the same day: "let's
  instead skip the intermediate step, and say 'by the time C++
  reached version 17, it had eliminated the list of exceptions in
  favor of a single noexcept keyword indicating ...' or similar
  wording". "C++11 deprecated the list of exceptions and added the
  `noexcept` keyword, which states whether a function can throw an
  exception. C++17 abandoned the list altogether." -> "By C++17, the
  language had eliminated the list of exceptions in favor of a single
  `noexcept` keyword, which states whether a function can throw an
  exception." The paragraph argues that exception specifications
  failed. The outcome supports that, and the deprecation in C++11
  does not add to it. The repair that gathered the steps had asked
  where they go and in which order, and had not asked whether the
  paragraph needs each one. The test above now asks that first.
  "By C++17" stands for his "by the time C++ reached version 17",
  the same words with the version as the date (C87 keeps "reach" off
  a version).

**Home.** `cohesion` (order; Accrued patterns) | super-prose (The
order, 4) | this file.

### C101. A language construct is called by its keyword, not by a measure of what it holds

**Test.** A sentence describes a feature of a language by how much it
says or by what it amounts to ("a single bit", and by extension "a
flag", "a marker", "a switch") when the feature has a keyword or a
name. Write the name in a code span, then what it states. The reader
can look up a name.

**Keep when.** The word is literal: a boolean in a listing, a
command-line option, a bit in a bit pattern.

**Sightings.** 1, `44_Effects--Effect_Management` 2026-11-19, Bruce
on Catch the Exception You Expect: "'a single bit' is confusing and
less clear than using 'noexcept'". Claude-written, both the original
("C++11 reduced its version to a single bit") and the C100 repair an
hour earlier, which kept the phrase:
- "C++11 deprecated its lists and put a single bit in their place:
  whether a function can throw an exception." -> "C++11 deprecated
  its lists and added the `noexcept` keyword, which states whether a
  function can throw an exception."
- Why the repair kept it: the C100 edit moved and reordered the
  sentences and tested each for its facts. It did not ask the literal
  pass's question of a phrase it carried over. A repair reads the
  whole sentence it touches under every pass, the words it keeps
  included.
- Scale: a grep of both trees for bit, flag, switch, and toggle after
  an article found 23 other lines, each a real flag or bit (a
  command-line option, a boolean, a bit pattern) or a quotation.

**Home.** `literal` (a description standing where the construct's
name goes; Accrued patterns) | super-prose (The order, 1) | this
file.

### C102. An appeal to practice is a claim about what programmers do: support it, or say what the design does

**Test.** A sentence gives a design its standing by saying who uses
it: "Standard practice combines", "the standard answer is", "the
accepted answer", "the usual fix". Ask whose practice, and whether a
reader in that community would agree. If the answer is "the book
recommends it", the phrase goes, and the sentence says what the
design does or where it applies.

**Keep when.** The practice is established in the field the sentence
is about and a reference would confirm it (a thread-safe queue
between a producer and a consumer; iterating a dataflow rule to a
fixed point).

**Sightings.** 1, `44_Effects--Effect_Management` 2026-11-19, Bruce
on Combine the First and Third: "is it?" Claude-written:
- "Standard practice combines the first and third, the `Result` and
  the `NonZero` type." -> "The first and third approaches, the
  `Result` and the `NonZero` type, combine where input enters the
  program."
- It is not standard practice in Python, where most code that
  validates input raises an exception. Parsing at the edge into a
  narrow type and returning the failure as a value is the idiom of
  typed functional languages, and it is what this book teaches in
  chapters 12 and 42. The sentence presented the book's
  recommendation as a fact about the profession.
- Why the passes missed it: no pass asks for the evidence behind a
  claim about practice, and no listing can disprove one.
- Scale: a grep of both trees for standard, common, usual, accepted,
  or typical before practice, approach, way, solution, answer, or fix
  found five other claims of this kind. Three name a practice the
  field does hold (chapter 19's thread-safe queue and its
  symmetry-breaking fix for a livelock, appendix B's fixed-point
  iteration). Two are left for Bruce: chapter 11's "`time-machine` is
  the standard answer for code built around `datetime`" and chapter
  12's "The accepted answer is a validating setter".

**Home.** `literal` (a verdict standing where the sentence could say
what the design does) | super-prose (The order, 1, and the reader's
read) | this file.

### C103. The clause before "because" states the thing the reason explains

**Test.** Read a "because" or "since" clause and ask what it is a
reason for. Then read the main clause for that word. "`slope()`
divides at once, because `NonZero` guarantees that `run.value` is
nonzero": the guarantee is a reason the division succeeds, and the
main clause says when it happens. Write the word the reason explains
("succeeds"). The usual stand-in is an adverb of time or manner ("at
once", "directly", "simply") where the claim is that a step cannot
fail or needs no check.

**Keep when.** The adverb is what the reason explains: "loops over
the tuple directly, since the tuple holds the same responders for the
whole loop" (no copy is needed); "returns `True` at once", where the
point is that later code does not run.

**Sightings.** 1, `44_Effects--Effect_Management` 2026-11-19, Bruce
on Combine the First and Third: '"succeeds"?' Claude-written:
- "When the `match` unpacks an `Ok`, `slope()` divides at once,
  because `NonZero` guarantees that `run.value` is nonzero." ->
  "... `slope()` succeeds, because ...".
- "At once" stood for "with no check and no failure". The reader
  takes it for "immediately" and asks what the delay would have
  been. "Divides" read the listing's `rise / run.value` aloud (R47).
- Why the passes missed it: the claim is true, and each pass read the
  two clauses for their own faults. No pass matched the reason to the
  clause it supports.
- Scale: a grep of both trees for "at once", "immediately", or
  "directly" before "because" or "since" found three other sites
  (chapters 30, 40, 47), each a Keep-when. The book has 88 "at once"
  sites in all, most of them the plain time sense, unread here.

**Home.** `cohesion` (a connective states a real relation; Accrued
patterns) | super-prose (The order, 4) | this file.

### C104. "The test" is a test file: a script that demonstrates gets its own noun

**Test.** Prose beside a listing calls it "the test", "this test", or
says it "checks" or "asserts". Read the listing's first line and its
body. If the file is not `test_*.py` and holds no `assert`, it is a
script that prints. Give the verb to what acts in it ("the call to
`greet()` binds", "the script prints"), and say "runs" or "prints"
for "checks".

**Keep when.** "Test" in its other sense, a condition ("the test
sits between the `pop()` and the addition"); a hypothetical test the
chapter talks about in general ("A test binds an in-memory store");
prose that leads to a `test_*.py` listing; an exercise whose own
statement says "test".

**Sightings.** 1, `44_Effects--Effect_Management` 2026-11-19, Bruce
on Effects by Hand: "let's not call it the test, as that is usually
reserved for actual test files". Claude-written:
- "Here, the test binds the Effects to `Scripted` and `Capture`, so
  it checks the greeting without using the console:" above
  `greet_demo.py`, which calls `greet()` and prints
  `captured.messages` -> "Here, the call to `greet()` binds the
  Effects to `Scripted` and `Capture`, so `greet()` runs without the
  console:".
- Why the passes missed it: the chapter says "a test binds", "a test
  swaps", and "a test installs" eight times of tests in general, and
  the lead-in carried the word onto a demo script. No pass compared
  the noun with the filename under it.
- Scale: a script listed every "the/this/that test" in the paragraph
  above or below a listing that is not `test_*.py` and holds no
  `assert`: 33 lines in both trees. This is the one demo script
  called a test. The others are the condition sense, a lead-in to a
  `test_*.py` listing that follows, or Solutions 47's exercise 4,
  whose statement says "Use it to test".

**Home.** `antecedents` (a stand-in noun of the wrong kind; Accrued
patterns) | super-prose (The order, 5) | this file.

### C105. A list whose order matters says "in order", and the sentence that places one item goes

**Test.** A sentence gives a list, and the next sentence says where
one of its items sits ("The row sits between the other two"). Write
the list in the order that matters, put "in order" in front of its
colon, and cut the second sentence.

**Keep when.** The position is news the list's order cannot carry: a
position in a listing or a call sequence, with a reason ("so the test
sits between the `pop()` and the addition").

**Sightings.** 1, `44_Effects--Effect_Management` 2026-11-19, Bruce
on Native Effect Management: 'perhaps "three parameter types, in
order:" to eliminate the second sentence'. Claude-written:
- "A Koka function type has three parts: the parameter types, the
  Effect row, and the result type. The row sits between the other
  two." -> "A Koka function type has three parts, in order: the
  parameter types, the Effect row, and the result type."
- The noun stayed "parts". His "three parameter types" would call the
  row and the result parameter types.
- Why the passes missed it: the second sentence adds a fact, that the
  list's order is the type's order, so the restating rule (R19) kept
  it. Two words on the first sentence carry that fact.
- Scale: a grep of both trees for "sits between", "comes first", "in
  that order", and their kin found 12 other lines, each a position in
  a listing or a sequence of calls.

**Home.** `cohesion` (Accrued patterns) | super-prose (The order, 4)
| this file.

### C106. A run of paragraphs that defines a term inside a long section gets a subsection heading

**Test.** Inside a section with no subsections, several consecutive
paragraphs take up one term the section introduces in italics
("A *handler* fulfills an Effect." and the three paragraphs after
it). List each paragraph of the section by its topic. Where the topic
changes to a term the reader will come back for, add a heading one
level down that is the term, and give every later run its own heading
so that no run sits under a title that does not describe it.

**Keep when.** The section is short enough to read at one sitting, or
the term gets a single paragraph.

**Sightings.** 1, `44_Effects--Effect_Management` 2026-11-19, Bruce
on Native Effect Management: "this block of paragraphs seems like it
should be a subsection about handlers -- can we organize the
sectioning for that?":
- The section ran 160 lines under one `###` heading: an introduction,
  the Koka listing and its Effect row, handlers, continuations, the
  Flix listing. It now has three `####` headings: "Handlers" (a
  handler fulfills an Effect, handling discharges it, request apart
  from fulfillment), "Continuations" (what a handler receives, and
  the name *algebraic effects*), and "Flix". The introduction and the
  Koka listing stay directly under the `###` heading, as chapter 20's
  Protocols section does above its two `####` headings.
- One heading alone would have put the Flix listing under
  "Handlers", so each later run got its own.
- Three term links that pointed at the whole section now point at
  the subsection that defines the term: chapter 45's "[handler]" and
  chapter 47's "[continuation]" to `#continuations`, chapter 46's
  "[handler]" to `#handlers`. A link whose text is the section's
  title keeps `#native-effect-management`.
- The site's chapter contents list stops at `###` and the EPUB's at
  `##`, so the new headings appear in the text and in no contents
  list.
- Bruce, the next message: "Perhaps Native Effect Management and
  Library Effect Management should be promoted one level? See if
  that works". It does. The two became `##` sections, the three new
  headings became `###`, and "Custom AI Languages with Effects" went
  to `##` with them, since as a `###` it would have sat under
  Library. No slug changed, so every link held, and the anchor and
  self-reference checks pass. "Effect Management Systems" had run 585
  lines, more than half the chapter, and now holds Tracking and
  Management and Effects by Hand. The three headings are in the
  site's contents list, and the three promoted sections in the
  EPUB's.
- A subsection that needs `####` is a sign to look one level up. The
  book has two `####` headings, both in chapter 20. Before adding a
  third, measure the parent `##` section, and when it is most of the
  chapter, promote the `###` that needs subsections, with each
  sibling that would land under the wrong parent.
- On his "do both", the same day: "Koka" before the Koka listing, and
  five headings in Library Effect Management ("ZIO", "Effect for
  TypeScript", "Wrapping the Standard Library", "The
  Description/Execution Split" with the id
  `description-execution-split`, and a closing one), with a closing
  one for Native to match. "[ZIO] is such a library, for Scala"
  pointed across the new "ZIO" heading and became "[ZIO] is a library
  Effect system for Scala". Four links in chapters 46 and 47 now land
  on `#zio` or `#description-execution-split`.
- The two closing headings first read "Languages in This Family" and
  "Libraries in This Family", each lifted from the first words of the
  sentence under it. Bruce pasted the pair: "LANGUAGES IN THIS FAMILY
  / Languages in this family". They are "The Native Family" and "The
  Library Family", over "Languages with native Effects include ..."
  and "Library Effect systems include ...". A heading is a noun
  phrase for the topic, written before reading the first sentence
  under it, and it holds no pointer word ("this"). The book's
  term-and-definition pairs stay ("## Lazy Evaluation" over "*Lazy
  evaluation* computes a value only when something needs it"): a
  script over both trees listed 18 headings whose first sentence
  opens with the heading's words, each a term and its definition.
- Why the passes missed it: super-prose adds a heading only for a
  listing that leaves the running example (C71), and no pass lists a
  section's paragraphs by topic.

**Home.** `cohesion` (a paragraph's topic; Accrued patterns) |
super-prose (the heading note under The order) | deep-review
(teaching pass, structure) if promoted | this file.

### C107. "X is the name for this design" gives the naming to those who named it

**Test.** A sentence that introduces a term with the term as subject
and "is the name for", "is the term for", or "is the word for" and a
pointer ("*Algebraic effects* is the name for this design:"). The
frame is a passive in meaning: someone named the design, and the
sentence leaves them out. Make them the subject and "call" the verb,
with the term last before the colon or the period, where a definition
puts its news.

**Keep when.** Nobody in particular named it, and "is called" reads
plainly ("is called *Multiton*", a keep in the passive baseline).

**Sightings.** 1, `44_Effects--Effect_Management` 2026-11-19, Bruce:
"passive awkward". Claude-written:
- "*Algebraic effects* is the name for this design: Effects declared
  as an interface, plus handlers that receive the continuation." ->
  "Language designers call this design *algebraic effects*: Effects
  declared as an interface, plus handlers that receive the
  continuation."
- Why the passes missed it: `tip passive` reads the parse for a
  passive auxiliary, and this sentence has a copula and a noun. The
  term also opened the sentence, ahead of the design it names, which
  the previous paragraph had just described.
- Scale: a grep of both trees for "is the name/term/word for" and
  "the name for this" found this site alone. Chapter 12's "often goes
  by the name *parse, don't validate*" is active and stays.

**Home.** `activate` (an empty frame; Accrued patterns) | super-prose
(The order, 7) | this file.

### C108. Three small repairs from one hand pass: an adjective term takes its noun, "the N" after "a different N" is "that N", and a set with a rest takes "only"

**Test.** Three shapes, each one sighting, kept together until one
recurs. (a) A term of art that is an adjective stands alone as a
complement ("`slope()` becomes total"): write it with its noun ("a
total function"), the form the chapter defined. (b) A sentence
introduces a noun with "a different" or "another" ("each handles it
in a different place"), and the next sentences say "the place":
write "that place", which ties each one to the place just raised.
(c) A clause states what a construct takes and a second clause says
what happens to the rest ("catches the exceptions it specifies and
lets the rest propagate"): the first clause takes "only".

**Keep when.** (a) The adjective is predicated in a sentence that
defines it. (c) No second clause speaks of the rest.

**Sightings.** 1 each, `44_Effects--Effect_Management` 2026-11-19,
Bruce's hand (`272fc9e5`, `86e668db`), all on Claude-written
sentences:
- "`slope()` becomes total." -> "`slope()` becomes a total function."
- "With a `Result`, the place is every call site," and two more ->
  "that place is", three times.
- "an `except` clause catches the exceptions it specifies and lets
  the rest propagate" -> "catches only the exceptions it specifies".
  This "only" is the claim, a keep under the watch-word rule for
  "only".
- Also in that pass, local: "The question has two answers:" -> "Two
  perspectives produce two different answers:" (the list under it is
  two points of view), and "// The Effects' interfaces" -> "// The
  Effect interfaces" in the ZIO listing. The TypeScript listing's
  comment had the same possessive and was changed to match.

**Home.** `antecedents` for (a) and (b), `ambiguity` for (c) | this
file. No skill entry until a second sighting.

### C109. Two small repairs from one hand pass: an obligation that holds for each member takes "every", and a resistance that later ends is "initial"

**Test.** Two shapes, each one sighting, kept together until one
recurs. (a) A sentence states an obligation with "must" on an
indefinite object ("you must wrap a third-party library"), and the
passage's point is how far the obligation reaches: "a" reads as one
library, so write "every". This runs against C1, which drops the
universal where the indefinite carries it. The difference is the
claim: here the count of libraries is the burden the paragraph
describes, so the indefinite does not carry it. (b) A sentence walks
a thing through stages in order ("meets resistance ..., then wins
adoption, then fades"): the first stage takes the word that says it
is a stage ("initial resistance"), so the reader knows before "then"
that the resistance ends.

**Keep when.** (a) The sentence is about one instance, or the reach
is stated beside it. (b) The stage's end is already in its clause.

**Sightings.** 1 each, `44_Effects--Effect_Management` 2026-11-19,
Bruce's hand (`69911c79`):
- "and you must wrap a third-party library to make it conform" ->
  "you must wrap every third-party library".
- "Each meets resistance as unnecessary overhead, then wins
  adoption," -> "Each meets initial resistance".
- Also in that pass, local: "drop conveniences that help people" ->
  "drop the affordances that help people" (a word choice), "the Zen
  of Python celebrates it" -> "Tim Peters' Zen of Python" (an
  attribution), and a rewrapped line.

**Home.** `ambiguity` for (a), `cohesion` for (b) | this file. No
skill entry until a second sighting.

### C110. A clause that repeats a noun to give it one standing property becomes a modifier on the noun

**Test.** A sentence introduces a noun and then adds ", and that N
<verb>s", and the whole content of the second clause is a property N
has all the time ("keeps changing"): no event, no object, and no
claim the next sentence builds on. One adjective or participle before
the noun says the same, so the sentence is one clause and N appears
once. The repeated noun is the tell.

**Keep when.** The second clause chains a new fact onto the noun, old
before new: an event or an object ("a value, and that value becomes
the result of the `yield` expression"), an identity ("and that buffer
is `data`"), a contrast ("and that object stays as mutable as it
was"), or a limit with a phrase of its own ("and that size holds for
the life of the thread").

**Sightings.** 1
- `HighLevel.md` (the repo-root overview, not a chapter) 2026-11-26,
  was Claude-written, Bruce's hand (`3a8aa557`):
  "Others depend on the world outside your program, and that world
  keeps changing." -> "Others depend on the ever-changing world
  outside your program."
- The grep that day (a noun, then ", and that|this|the" and the same
  noun, in one sentence, both trees) found 46 sentences, and 45 of
  them are the keeps above. One is close to the test and stands
  unedited: Solutions 45, "a generator object, and that object sits
  suspended before its first line".

**Home.** `stutter` (Accrued shapes; the echo is what a pass can
find) | this file. The one sighting is outside `Chapters/`, so a
`Promotion` line waits for a sighting in a chapter.

### C111. "Unpredictable from X" names no one who predicts: write the clause

**Test.** An adjective for what cannot be known in advance
("unpredictable", "unknown", "invisible") carries a bare "from"
phrase for the evidence ("unpredictable from its arguments"). The
phrase also reads as the cause, and the sentence names no one who
predicts. Say what stays the same and what differs, in a clause the
listing can confirm ("the same call returns different results"), or
name the reader ("unpredictable to a reader who sees only its
signature"). Check the phrase against the listing too: `roll()` in
chapter 46 takes no arguments.

**Keep when.** A "to" phrase names who cannot tell ("unpredictable to
a reader who sees only its signature"), or the "from" phrase names a
place and the adjective a relation to it ("reachable from the root",
"indistinguishable from an empty program").

**Sightings.** 1
- `46_Effects--Stateless` 2026-11-26, a Claude-written proposal on
  the Framing Proposals page, Bruce's note on its card:
  "'unpredictable from its arguments' is unclear; fix that."
  "A side cause makes a function unpredictable from its arguments." ->
  "A side cause makes a function unpredictable: the same call returns
  different results."
- The grep that day (an "-able" word, then "from" or "to", then
  "its", "the", or "a", then argument, signature, caller, or reader,
  both trees) found one site, the kept form in chapter 44.

**Home.** `ambiguity` (Accrued shapes) | this file.

### C115. A listing inserted above a walkthrough takes its positional pointers: name the file

**Test.** A commit adds a listing between an earlier listing and
prose that reads the earlier one by position ("the third run", "the
last call") or by a construct both listings hold ("the `match`",
`outcome`). The prose is unchanged, so until 2026-12-12 every check
stayed quiet: a judged keep in
`tools/data/positional_refs_baseline.txt` was keyed by its sentence,
and the sentence was the same. Each pointer now has the new listing
as its nearest candidate. After adding a listing, or moving a
section, read the prose from the new listing down to the next listing
for an ordinal, a count, or a definite construct, and give each one
its file: "the third run of `retrying.py`".
Since 2026-12-12 the baseline key holds the nearest named listing
above the hit as a fourth field (Bruce's "do the suggestions"), so
`uv run tip positional CH=NN` prints each keep below an inserted or
moved listing as `NEW`, beside a `stale` line that names the old
listing. A bare name that both listings define is outside the
check's patterns and is still read by hand. So is a pointer in a
later listing's walkthrough that reaches back past the new listing
(sighting 2): its nearest listing is its own, before the insertion
and after it.

**Keep when.** The pointer is a name the new listing lacks
("`retried` is:", under a listing with no `retried`), so one
candidate remains.

**Sightings.** 1, `47_Effects--Stateless_in_Practice` 2026-12-12,
was Claude-written (Opus 5.5, `84ccf19f`), found by the super-prose
pass Bruce asked for over "What Retry Cannot Judge" (the reading is
Claude's; Bruce has not ruled on it):
- `84ccf19f` added `retry_screened.py` to "What Retry Cannot Judge".
  The next section, "What Retry Does to the Signature", reads
  `retrying.py`, which the commit left one listing further up: "so
  the third run catches `RetryError` rather than `Crashed`" -> "so
  the third run of `retrying.py` catches `RetryError` rather than
  `Crashed`"; "The third run counts them there, after the `match`
  narrows `outcome`" -> "The third run of `retrying.py` counts them
  there, ...". `retry_screened.py` has two runs, and an `outcome`, a
  `match`, and a `RetryError` of its own.
- Why the checks were quiet: both sentences were `count+unit` keeps
  in the positional baseline, and the commit changed neither. It
  added two entries to that baseline for its own sentences, so the
  check ran and printed nothing about these.
- The commit also put the new listing ahead of the section that
  explains `RetryError[...]`, the `Time()` in `supply()`, and
  `outcome.args[0]`, all of which the new listing uses. Section order
  is a teaching-pass matter and went into the report.
- Later that day, at Bruce's "do the suggestions", the signature
  section moved above "What Retry Cannot Judge", back under
  `retrying.py`. The two anchors came off ("the third run of
  `retrying.py`" -> "the third run"), and the file name went to the
  opener of the section the move left further from the listing:
  "Read the trace before you use `retry()` on real code." -> "Read
  the trace of `retrying.py` before you use `retry()` on real code."
  A move changes the nearest listing of two sections, the one that
  moved and the one it passed, so the pointers of both are reread.
- The check's first firing: under the key of `4d547ae9`,
  `tip positional CH=47` printed both keeps as `NEW` with
  `(retrying.py)`, beside `stale` lines with `(retry_screened.py)`.
  The opener's pointer, "the trace", is outside the check's patterns
  and was found by the reread.

2, the same chapter the same day, a pointer that reaches past its own
listing, found in the super-prose pass Bruce asked for over "`repeat()`
and `memoize()`" (the reading is Claude's; Bruce has not ruled on it):
- "The same schedule that governed three attempts now governs three
  repetitions of `save_user()`" stood under `repeating.py` and
  pointed at `retrying.py`, whose second and third runs make three
  attempts each. Since `84ccf19f`,
  `retry_screened.py` sits between the two, with a `three` of its own
  and a walkthrough that says "Three attempts fetch the headline
  three times". R63 has the repair.
- The listing key did not fire, and cannot. The sentence's nearest
  listing is `repeating.py` before the insertion and after it, so
  `tip positional CH=47` printed nothing for its `count+unit` keep on
  "three attempts". The key covers a pointer at the listing a
  sentence sits under.
- The test for a pass: after a listing is added or a section moves,
  read every sentence from there to the end of the `##` section for
  a pointer at an earlier listing: `same`, `again`, `earlier`,
  `above`, `before`, and a past tense for a run further up.

**Home.** antecedents (Accrued patterns) | super-prose (pass 5) |
`tools/PROSE_CHECKS.md` (`tip positional`) | this file.

**Number.** Logged as C112 on 2026-12-12, and commits `d50d5321`,
`4d547ae9`, and `863873cf` call it that. Renumbered C115 the same
day: the C112 of 2026-11-26 had become R73, and a number is used
once.

### C116. A function's code span, parentheses and all, is a noun: give the sentence a verb

**Test.** A function's name in a code span, with its call
parentheses, stands where the sentence needs a verb: "`catch()` the
failures that retrying cannot help". Code font and `()` say "a
function", the grammar asks for an action, and the sentence parses on
the second read. Write the verb in prose and keep the code span as a
noun ("write a function that catches the deterministic failures"), or
write the call the reader makes ("and then with
`catch(RetryError)`").

**Keep when.** A keyword with no parentheses that Python programmers
use as a verb, as the book does ("the caller must `await` a call to
any of the three").

**Sightings.** 1, Solutions `47_Effects--Stateless_in_Practice`
2026-12-12, exercise 7, was Claude-written (Opus 5.5, `11473a0e`, and
a hint from `c6271a94`), found in the pass Bruce asked for with "do
the suggestions" (the reading is Claude's; Bruce has not ruled on
it):
- "`catch()` the failures that retrying cannot help, and convert each
  one to a value that is not an exception" -> "write a function that
  catches the deterministic failures and converts each one to a value
  that is not an exception".
- The hint: "Wrap `research()` with `retry()`, `catch()` the
  `RetryError`, and supply a `Time()`" -> "Wrap `research()` with
  `retry()` and then with `catch(RetryError)`, and supply a
  `Time()`".
- The chapter had a third, repaired earlier that day under R12 for
  its pronoun: "`catch()` it inside a function of your own" -> "catch
  that failure inside a function of your own".
- A grep of both trees for a code span with parentheses before "the",
  "a", "an", "each", "every", "that", or "it" found no other site.
  All three were written about one function.

**Home.** stutter (Accrued shapes; no pass owns the shape, and the
stutter test comes closest: a code span doing a prose word's job) |
super-prose (pass 11) | this file.

**Number.** Logged as C113 on 2026-12-12, and commit `863873cf`
calls it that. Renumbered C116 the same day: the C113 of 2026-11-28
had become R74, and a number is used once.

### C117. A term of art the book defines nowhere becomes the noun the passage already has

**Test.** A noun from functional programming, type theory, or a
library's documentation ("combinator") names a thing in a walkthrough
of the book's own code, and no sentence in the book sets the term in
italics or says what it means. R16 covers a term the book defines in
another chapter, which takes a link at its first use. This term has
no sentence to link, so the reader has to bring it from outside.
Write the noun the passage already uses for the thing ("function",
"decorator", "operator"), or define the term where it first appears.
Check that the term fits each thing it is said of: `spaced()`
combines nothing.

**Keep when.** The book defines the term in any chapter (then R16
applies). The sentence is about another system whose documentation
uses the word, and the next sentence shows an instance.

**Sightings.** 1, `47_Effects--Stateless_in_Practice` 2026-12-12,
was Claude-written, found in the super-prose pass Bruce asked for
over "`retry()` and a Flaky Database" (the reading is Claude's;
Bruce has not ruled on it):
- "`three` comes from the only two schedule combinators the library
  has." -> "`three` is a `Schedule`, a series of intervals, built
  with the library's two schedule functions."
  `stateless/schedule.py` 0.6.1 defines `spaced()` and `recurs()` and
  no other function that returns a `Schedule`, so the count stays and
  its "only" goes (R24).
- The sibling in the chapter: "Stateless provides no timeout,
  `race`, fallback combinator, or finalizer." -> "fallback operator",
  the noun of that paragraph's opening sentence, "The operator set is
  small" (C67).
- A grep of both trees for `combinator` found one more site, in
  chapter 46: "so the combinators in those libraries are operations
  on that value", said of ZIO and Effect-TS, with a ZIO example in
  the next sentence. It meets the keep.

**Home.** antecedents (Accrued patterns) | super-prose (pass 5) |
this file. No tool lists the shape: for each term of art in the
scope, grep the book for the sentence that defines it.

### C118. A term for one kind of a thing the chapter has defined says "an X is a Y" where it enters (additive)

**Test.** A sentence sets a term in italics, and the term is one kind
of a thing the chapter has already defined (a generator, in a chapter
on iterators). The sentence says what the term does and not what it is
("A *generator* writes them"), so the reader carries two nouns through
the section and asks whether they are one thing. Give the relation a
sentence of its own with the chapter's noun in it ("A generator is an
iterator"), and tie it to what the chapter requires of that noun
("that supplies both `__iter__()` and `__next__()`"). When the reverse
is false, say so
above the first example that shows it ("An iterator need not be a
generator", above a class with a written-out `__next__()`).

**Keep when.** The term's name holds the kind ("a *data class*"), or
the sentence defines a thing by its function and the chapter has no
wider noun for it ("A *lock* grants exclusive access to a shared
resource").

**Sightings.** 1, `22_Patterns--Iterators` 2026-12-16, Bruce: "it is
talking about iterators but calling them generators". C67 sighting 8
has the before and after.
- Scale: 32 sentences in `Chapters/` introduce an italic term as the
  subject of an action verb. Read as a list, with seven read in
  context, none leaves the reader with two nouns for one thing.

**Home.** ambiguity (Accrued shapes) | super-prose (pass 6) | this
file.

### C119. A chapter's claims are read against its own definitions, listings, and later sentences

**Test.** A sentence is true as it reads alone, and another place in
the same chapter disproves it. Four lists find the pairs:
- Each term the chapter defines, with every sentence that uses it. Put
  the definition in the term's place and test the verb.
- Each claim with "every", "no", "nothing", or "any", and each reason
  after "because". Look through the chapter's listings, the later ones
  included, for the one that breaks it.
- Each lead-in that gives two behaviors one cause. Look for the
  sentence that separates the causes.
- Each heading, read as a sentence, against the section under it.

A repair goes through the same lists before the commit.

**Keep when.** The second place limits the first on purpose and says
so: the opening's "an iterator works anywhere code expects an
iterable", which the section on a second pass then limits.

**Sightings.** 1, `22_Patterns--Iterators` 2026-12-16, Bruce, after the
repair to its definitions (C67 sighting 8): "check the rest of the
chapter for consistency". The place that disproved each sentence
follows it:
- "Laziness has two surprising consequences, and both are silent:" ->
  "A generator has two surprising behaviors, and both are silent:".
  The same section says "Laziness and single use are separate
  properties", and the second surprise comes from single use.
- "Nothing in this chapter looks like that." -> "Nothing in the
  chapter so far looks like that." The next listing,
  `gof_iterator.py`, defines the four methods.
- "Either wrapper works with every function that takes an iterator,
  because every such function calls `iter()` and `next()`" -> "Either
  wrapper works wherever an iterator does, because both have
  `__iter__()` and `__next__()`." `doubled()` takes an iterator and
  calls `next()` alone. The first repair, "every function that takes
  an iterable", met `twice_iterable()`, which returns `(6, 0)` for
  either wrapper.
- "The two forms agree for a generator function that yields values and
  returns `None`, as `flatten()` does." -> "The two forms agree when
  the inner generator yields values and returns `None`, as it does in
  `flatten()`." Calling a generator function returns a generator.
  Claude wrote the before in the commit that defined the term
  (`40a61a5b`), by setting "generator function" where "generator" had
  stood.
- "both types require `__len__()` and `__contains__()`, which no
  generator has. The type checker therefore flags the generator" ->
  "which `Iterator[T]` lacks. The type checker therefore flags an
  iterator". The checker reads the declared type, and the diagnostic
  quoted in the same paragraph says "found `Iterator[int]`".
- "every value the source can yield" -> "can produce", of
  `next(source, DONE)`, whose source is any iterator. Exercise 9's "so
  a `str` yields as one item" -> "so it yields a `str` as one item".
- "Handed a `str`, `typed()` raises a `TypeError`:" -> "When `typed()`
  reaches a `str`, it raises a `TypeError`:". The section The Body
  Waits for the First `next()` says the call runs none of the body.
- The comment "# A second pass, from a spent generator" -> "# A second
  pass, though the generator is exhausted". An exhausted generator
  answers every `next()` with `StopIteration`, and the values come
  from `seen`.
- Two headings, which Claude reported and Bruce had renamed ("rename
  both headings"): "What Laziness Hides" -> "What a Generator Hides",
  over a section whose second surprise comes from single use, and "The
  Protocol Answers Nothing" -> "The Protocol Answers Nothing in
  Advance", over "The protocol answers only after a pull".
- Why the passes missed it: they read one `##` section at a time and
  test a sentence against a rule, so nothing sets two sections side by
  side. The reader's read knows what the book has said so far, and a
  later place disproved four of the eight.
- Scale: a grep for "every", "no", "nothing", or "each" with "in this
  chapter" or "in the chapter" finds nine lines outside chapter 22.
  None was tested.

2, `45_Effects--Generators` 2026-12-17, two finds of Claude's while it
added "A Test Is a Driver" (C31 sighting 7), not counted toward
promotion:
- The heading list. "### Why a Generator and Not a Coroutine" opened on
  "Every answer `interview()` receives comes from its driver", a
  paragraph with no coroutine in it. The paragraph moved up into the
  new section, and the old one opens on its claim ("For managing
  Effects, a generator is more useful than a coroutine because you
  write the driver"). Read a heading against the first paragraph under
  it, and not only against the section as a whole.
- The term list. The chapter's opening defined the *driver* as "the
  loop that runs such a conversation", and The Restriction Behind the
  Driver defines it as "the code that calls `next()` and `send()`". The
  new test has no loop. -> "the code that runs such a conversation". A
  listing added to a chapter goes through the term list, as a repair
  does.

3, `46_Effects--Stateless` 2026-12-21, in the super-prose pass Bruce
asked for, at its last step, the read of the chapter against itself
(the readings are Claude's, not counted toward promotion). The place
that disproved each sentence follows it:
- "Every Effect in this chapter is such a generator." Cut. It has the
  shape of sighting 1's scale note, an "every" with "in this
  chapter". The listing `success_effect.py`, 100 lines on, prints a
  `SuccessEffect`, and An Effect Runs Once says "`success()` returns a
  `SuccessEffect` instead of a generator object". The chapter's two
  other claims of that shape held: no listing makes a request with a
  bare `yield`, and no listing defines an Ability.
- "Dependencies are one half of the `Effect` type. The other half is
  failure." -> "The Ability channel is one half of an Effect's yield
  channel. The other half is the error channel." The opening gives
  `Effect` three type parameters, and it says of `A` and `E` that
  "Both are parts of the Effect's yield channel".
- "the type checker rejects a `run()` call whose Effect still declares
  an Ability" -> "still declares a `Need`". The sentence above the
  list says the Effect passed to `run()` "can still declare `Async`",
  and Waiting on a Coroutine says "`Async` is an Ability".
- "A bare `supply(recorder)` answers `Need[Recorder]`" -> "To the type
  checker, a bare `supply(recorder)` answers `Need[Recorder]`". The
  next sentence says that at runtime `supply()` matches the request
  with `isinstance()`, which accepts `recorder` for a `Need[Console]`.
- Two of the pass's own repairs failed the term list, and a reread of
  the committed diff found them (`520a46c6`, repaired in the next
  commit). "so today the inheritance has one effect:" put a lowercase
  "effect" in a chapter where the word is otherwise the term or "side
  effect" -> "has one consequence:". In Solutions 46, "so
  `all_handled()`'s return type is a bare `str`" stood nine lines
  under "`all_handled()`'s return type" said of `Success[str]` ->
  "`all_handled()`'s return channel carries a bare `str`", the noun
  of the sentence between them ("They differ in the return channel").
  For a chapter in the Effects Part, the term list includes "effect"
  in lowercase, and a Solutions file is read with its chapter.

**Home.** super-prose (the reader's read, its last part, and pass 6) |
ambiguity (Accrued shapes) | this file.

### C120. Describe the thing in known words, then name it

**Test.** A sentence tells the reader to do something, its object is
an italic term the book has not defined, and the definition trails the
term as an appositive ("you write a *generator function*, a function
that contains `yield`"). Put the definition in the term's place, and
name the thing in a short sentence after it.

**Keep when.** The sentence's subject is something the reader can see
in a listing, and the term classifies it ("`amaze.txt` is a *perfect
maze*, one with no loop").

**Sightings.** 1, `22_Patterns--Iterators` 2026-12-17, Bruce's
wording, on a sentence Claude wrote the day before (`40a61a5b`):
- "Instead, you write a *generator function*, a function that contains
  `yield`." -> "Instead, you write a function containing `yield`. This
  is a *generator function*."
- Why the passes missed it: the appositive is short and correct, and
  `straighten` keeps a short appositive. The fault is the order.
- C107 also puts a term last, for the frame "X is the name for".
- Scale: a grep of both trees for an italic term followed by ", a",
  ", an", ", the", or ", one" finds six other sites, in chapters 05,
  09, 19 (two), 38, and 44. None tells the reader to do something.
  They are left as written.

**Home.** cohesion (old before new; Accrued patterns) | super-prose
(pass 4) | this file.

## Retired

Rejected by Bruce, or promoted and later withdrawn. Never propose these
again. Record the reason: a bare "rejected" tells a future round nothing and
invites a reworded re-proposal.

### X1. Do not activate a passive that names an arrangement

Proposed 2026-09-01 as a contradiction: `26_Patterns--Factory` had
"If the code that creates objects appears throughout your application"
(Claude-written) and Bruce changed it to "is distributed throughout",
which vale flags. Bruce: "keep 'distributed'". The passive describes
where the code sits, with no agent worth naming. Recorded as a keep-when
in the `activate` skill (Step 2, passives). Do not propose "appears" or
any active rewrite for this shape again.

Retired 2026-10-04 at Bruce's ruling (Sweep Decisions page, "Let
activate win, retire R14"). The activate pass had rewritten the
lead-ins in chapters 20 and 24 (7d5576d0) to "A test confirms that" and
"The first test below confirms", and chapter 37 reads "The tests confirm
that"; those stay as activate wrote them, and the "Testing confirms
that" form is no longer applied anywhere. The lead-in-only layout note
(explanation after the listing) is still good practice. Entry as it
stood:

### X2. (was R14) Introduce a test listing with "Testing confirms that ..."

**Test.** A sentence introducing a test listing whose subject is "The
tests", "The test", "Tests", "A test", or "another" ("A test confirms
X, and another shows Y:"). Write "Testing confirms that X, and Y:".

**Keep when.** The sentence names a specific test function.

The lead-in is the only prose before the listing. A paragraph that
explains how the tests work (a helper they share, what they assert)
goes after the listing, not before it.

**Sightings.** 3, `26_Patterns--Factory` and `27_Patterns--Function_Objects`,
was Claude-written; plus the 2026-09-15 sweep
- 2026-08-31 (`0b7ff81d`): "The tests confirm that every subclass
  registers itself" -> "Testing confirms that every subclass registers
  itself"
- 2026-09-15 (`a9ca27eb`): "A test confirms the two forms produce the
  same pizza, and another shows the single-use hazard:" -> "Testing
  confirms that the two forms produce the same pizza, and the
  single-use hazard:"
- 2026-09-15 sweep after promotion, seven sites in six chapters, all
  Claude-written: `17` "Tests confirm the `@final` marker is present,"
  ; `20` "The test confirms the defensive copy holds."; `24` "The test
  confirms the objects differ but share one set of state."; `28`, `37`,
  and `42` (twice) "The tests confirm that ..." -> each "Testing
  confirms that ...". Before the sweep the book had three "Testing
  confirms" (17, 26, 27) against those seven.
- `27_Patterns--Function_Objects` 2026-09-16, was Claude-written, the ordering
  note: "The first two tests wrap each finder in `watched()`, which
  records the finder's name as it runs. The tests can then assert not
  just the root but *which* finders ran." moved from before
  `test_chain.py` to after it, leaving "Testing confirms that ..." as
  the only sentence before the listing

**Home.** this file only. Promoted at Bruce's call on one chapter's
evidence (2026-09-15, C14 -> R14).
