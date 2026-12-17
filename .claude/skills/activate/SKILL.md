---
name: activate
description: Rewrite prose into the active, in-the-moment register: clear the passive-voice, there-is, weak-verb, and nominalization warnings from `tip prose`, and fix what Vale cannot see (abstract subjects, tense drift, padded verb phrases, metadiscourse, empty frames). Use when asked to activate a chapter (or the whole book). The argument names chapters by number or name; no argument means all of Chapters/.
---

# Activating prose: characters as subjects, actions as verbs

The book's register is active, concrete, and present:
the reader watches the machinery run, now,
with a real actor in every subject and a real action in every verb.
"Active voice" names the grammar-level slice of that register,
but the principle is wider (Williams' *Style* states it as
"make characters your subjects and their actions your verbs"),
and a sentence can pass the grammar test and still be dead:
the action hiding in a noun, the subject an abstraction,
the tense pushed into a distancing "will."
This skill is the cleanup pass for the whole register.
It has two sources of findings:
the mechanical warnings `tip prose` reports,
and a read-through for the constructions no linter catches.
The pass edits `Chapters/NN_*.md` prose only;
code blocks, `#:` output markers, and quoted material stay untouched.

Before you run one of the report-only checks this skill names (`tip passive`, `tip expletives`, `tip past-tense`, `tip sentence-shapes`), read its section in `tools/PROSE_CHECKS.md`: what the rule matches, its repair, and its judged keeps.
Read "Accepting hits into a baseline" there before any `-accept`.

## Step 1: collect the mechanical findings

Run `tip prose CH=NN` (one chapter) or `tip prose` (whole book);
it needs the standalone `vale` binary.
Collect the `tip passive` hits (`[PASSIVE]` and `[PASSIVE+BY]`, from the
dependency parse; Vale's `write-good.Passive` is off since 2026-10-19,
since it flagged adjectives and missed most passives), the
`write-good.ThereIs` hits, and the `tip expletives` hits
(`[THERE]` for a mid-sentence existential Vale's sentence-initial
pattern misses, `[IT-IS]` for an "it is easy to" frame),
plus the three House rules this skill added:
`House.WeakVerb` (is used to, serves to, is responsible for, acts as),
`House.Nominalization` (weak verb + article + a curated noun list,
plus "takes place"), and `House.InOrderTo`.
`tip prose` is not part of any gate,
so a clean `tip verify` says nothing about these warnings.

## Step 2: read for what Vale misses

Vale flags "to be + participle", sentence-initial "There is/are",
and the House patterns above,
but the House rules are deliberately partial:
Vale's regex engine has no lookahead,
so `House.Nominalization` matches a curated noun list
rather than a suffix pattern
(a `-tion` suffix rule would flag "function" and every other
domain noun that merely ends that way),
and a hit can still be a substring artifact
("makes the composition case for it" is about a case, not a composition).
Vale also does not flag an abstract subject,
a "will" where the present belongs,
a nominalization whose noun is not on the list,
metadiscourse, an empty frame,
or an expletive buried mid-sentence.
Read the chapter for the categories below.
They group into three questions:
where did the action go, what frames the point,
and is the reader watching it now.

## Where the action went

**Passive voice.**
The test: is there a real agent, present in the discussion,
that the sentence demoted or dropped?
If so, promote it to the subject:

- "a `test_*.py` file is run by `pytest`" becomes "`pytest` runs each `test_*.py` file"
- "The `{}` literal was taken by `dict` first" becomes "`dict` claimed the `{}` literal first"
- "where they are worked in pairs" becomes "where pairs work through them"

When no agent is on stage, swap the verb instead of inventing one:

- "The text is licensed CC BY-NC-ND" becomes "The text carries a CC BY-NC-ND license"
- "The book is organized into five parts" becomes "The book has five parts"
- "At most one target can be starred" becomes "At most one target can carry the star"
- "the new value is stored" becomes "its result goes into the dictionary"

Keep a passive when both moves fail:
when the natural rewrite needs a fabricated subject
("the system", "one", "the programmer")
or when cohesion wins (see Boundaries).
Keep it too when the verb names an arrangement rather than an act,
and no agent is worth naming:
"the code that creates objects is distributed throughout your application"
describes where the code sits, and Bruce chose it over
"appears throughout" (chapter 26, 2026-09-01).
Vale still flags it; the recorded reason is what makes the warning
acceptable.
A kept passive is a judgment call, not a defeat;
note it in the report so the warning's persistence has a recorded reason.

**Nominalizations.**
The action turned into a noun, leaving a weak verb to hold the grammar.
The tell is a noun in *-tion/-ment/-ance/-sion*
propped up by *make, do, perform, provide, occur, take place, happen*.
Put the action back in the verb, and its agent back in the subject:

- "The evaluation of the default happens once, at definition time"
  becomes "Python evaluates the default once, when it defines the function"
- "performs a lookup in the instance dictionary"
  becomes "looks up the name in the instance dictionary"
- "The conversion to bytes takes place before the write"
  becomes "The stream encodes the text before writing it"

The watch list already bans "happen";
a nominalized sentence is usually why the word appeared,
an action left with no agent to do it.
Fixing the nominalization removes the banned word for free.

**Relative clauses with no actor.**
A "that"/"which" clause whose verb has no character behind it
usually collapses into a participle or an adjective:

- "`list` internals that no reading of `CountingList` reveals"
  becomes "`list` internals hidden in `CountingList`"
- "a default that is shared by every call"
  becomes "a default shared by every call"

The first was a nominalization in disguise:
"no reading of X reveals" invents an abstract actor
so the clause has something to negate.
"Hidden" states the property and drops the machinery.
Leave the clause alone when its verb has a real actor
("the list that `extend()` mutates").

**Weak-verb frames.**
No nominalization needed; the verb slot is occupied by filler
while the real verb sits inside an infinitive or a complement.
*is used to, serves to, is responsible for, acts as, functions as, works to.*
The real verb takes over:

- "`functools.wraps` is used to preserve the metadata"
  becomes "`functools.wraps` preserves the metadata"
- "The decorator serves to register the class"
  becomes "The decorator registers the class"
- "`__slots__` is responsible for blocking new attributes"
  becomes "`__slots__` blocks new attributes"
- "The property acts as a guard on assignment"
  becomes "The property guards assignment"

**Abstract subjects.**
Grammatically active, but the subject is not a character:
"this approach", "the design", "the process", "the fact that".
The book has a real cast available in nearly every sentence:
Python, the interpreter, the checker, `pytest`, ruff,
the garbage collector, the event loop,
the caller, the reader,
and the named constructs themselves
(the decorator, the registry, the `finally` block, `__init__()`).
Name the concrete actor:

- "This approach allows callers to skip the check"
  becomes "The registry lets callers skip the check"
- "The design guarantees that cleanup runs"
  becomes "The `finally` block guarantees the cleanup runs"

When no cast member fits, the abstraction may be the honest subject
(a paragraph genuinely about a trade-off can say "the trade-off");
the target is the reflexive "this approach/this design" opener,
not every abstract noun.

**Expletive constructions.**
"There is / there are / it is ... that" frames.
The content nouns become the subject:

- "There are three cases that matter" becomes "Three cases matter"
- "It is the factory that builds the default" becomes "The factory builds the default"

The "is what" cleft is the same disease
(a delayed verb behind a dummy frame)
and already has its own rule in the global style guide;
apply that rule's deletion test during this pass.

## What frames the point

**Metadiscourse.**
Writing about the writing or the reader:
"note that", "you can see that", "it is worth mentioning",
"as we saw", "keep in mind that".
Usually pure deletion:
"You can see that the loop never runs" becomes "The loop never runs".
State advice as an imperative and facts as a declarative.
Keep "you can" when the option's existence is the news:
"You can supply a different `Console` in a test"
is about the option, and flattening it changes the meaning.

**Empty frames.**
A clause that delays the point without adding one:
"The thing to understand is that X" becomes "X";
"What this means is that Y" becomes "So Y" or just "Y".
The test is deletion: if the sentence means the same without the frame,
the frame was scaffolding.

A whole sentence can be the frame,
and then deletion is the entire fix.
An evaluative opener rates what the next sentence delivers:
"The cost is visible and finite. You forward every operation by hand"
loses nothing when the first sentence goes,
since the second shows the cost and lets the reader rate it.
The tell is an abstract subject plus an adjective
("The cost is visible and finite", "The difference is subtle",
"The benefit is twofold") standing alone ahead of the concrete case.
A frame keeping its payload in the same sentence survives:
"The difference is where the bug lives: in the class you read"
answers its own opener.

## Is the reader watching it now

**Tense: present for program behavior.**
Timeless behavior gets the present tense;
"will" pushes the action into a distanced future it does not occupy:

- "If the key is missing, a `KeyError` will be raised"
  becomes "A missing key raises a `KeyError`"
  (the passive and the tense were the same problem)
- "The checker will flag the call" becomes "The checker flags the call"
- "the second call will find the cache warm"
  becomes "the second call finds the cache warm"

Reserve "will" for a genuine future event
(a scheduled deprecation, a release that has not shipped)
and "would" for a genuine counterfactual
("without the guard, the setter would call the setter").
The house style's imperative-plus-consequence rule
already produces present-tense conditionals
("If you remove `frozen=True`, the pattern fails");
this category extends the same tense discipline to every sentence.

**Tense: past only for what the reader watched.**
Future drift announces itself with "will";
past drift has no marker,
because a past verb reads as reportage rather than as distance.
Decide it one verb at a time, with a single test:
can you point at the run, the listing, or the release where this happened?
If not, the verb reports standing behavior, and standing behavior takes the present:

- "the subclass inherited hundreds it never wrote"
  becomes "the subclass inherits hundreds it didn't write"
- "A frozen dataclass rejected assignment to every field"
  becomes "A frozen dataclass rejects assignment to every field"

A generic subject settles most cases.
"The subclass", "a caller", "the checker" names a category,
so the verb names what always happens;
the past re-scopes the claim to one occasion
and sends the reader looking for the occasion.
Next to a present-tense clause it also invents a chronology:
"You forward every operation by hand,
where the subclass inherited hundreds"
reads as a sequence, when the two are competing alternatives.

One exception: a verb still backshifts inside a present-tense sentence
when it reports an act finished before now,
so "hundreds it didn't write" is correct, since someone else wrote them earlier.
The exception is narrow.
A relative clause about what the machinery does on every run
is not an act finished before now, even though its event comes first:
"From the value that `send()` delivered, the body chooses what to do next"
is "From the value that `send()` delivers" (Bruce, 2026-11-12, C63).
Write the clause in the present and read the sentence.
Keep the past only when it is the one word that orders the events
("resumes where it stopped", where "where it stops" is the next stop),
or when the clause points at a run the reader watched.
Otherwise a general statement stays generic throughout.
That same sentence ended "and got one wrong" in a draft,
pointing at the failure the reader watched in the `CountingList` listing.
Defensible in isolation, wrong there:
the sentence states a rule about two designs, not an incident,
and once a sentence states the rule, every verb in it states the rule.
Reserve the past for sentences that point at the listing.

A closing section is where this goes wrong most often,
because retrospection pulls every verb into the past.
Chapter 30's closing section read
"What Stayed Constant. One design served three jobs in this chapter...
In every case the observer was a callable",
and Bruce corrected all of it to the present on 2026-09-19:
a closing section states what the pattern is, not what the chapter did.
The heading goes with it, so "What Stayed Constant" is "What Stays Constant".
The same test still decides each verb:
a sentence pointing at one run keeps the past,
a sentence stating standing behavior takes the present,
whatever section it sits in.

**One word in the present indicative.**
The future and past rules are two cases of a wider one:
a present-tense verb should be one word
unless the extra words carry meaning.
Two more padded forms recur.

*Modal plus infinitive where the fact is categorical.*
"Can" under a negative is the usual shape,
stating impossibility through a permission verb:

- "nothing can slip past the counter" becomes "nothing slips past the counter"
- "the checker can report the mismatch" becomes "the checker reports the mismatch"

Keep the modal where the possibility is the point
("a subclass can override this, and most do not").

*Progressive where the simple present says it.*
"Is/are" plus *-ing* frames a timeless fact as an activity underway:

- "in the class you are reading" becomes "in the class you read"
- "the loop is iterating over a copy" becomes "the loop iterates over a copy"

Keep the progressive for something genuinely mid-flight,
usually set against a second event
("the generator is still suspended when the caller returns").

The watch list already flags "never".
A past-tense absolute is often why the word appeared,
so fixing the tense removes it for free,
the way fixing a nominalization removes "happen".
Check the same sentence for a partitive that restates its own antecedent:
"got one of them wrong" is "got one wrong".

**Narrated mechanism.**
The prose-level twin of the deep-review skill's
mechanism-vs-outcome lens:
an outcome sentence reports a result,
an in-the-moment sentence lets the reader watch it unfold.
When prose walks a listing,
narrate the execution in order, in the present tense,
tracking state as it changes:

- Outcome: "Caching makes the second call fast."
- In the moment: "The first call misses the cache and computes the value;
  the second finds the entry and returns it without computing anything."

Sequence markers ("then", "now", "at this point the list holds three items")
keep the reader's position in the run explicit.
This category adds sentences rather than trimming them,
so apply it where the surrounding prose already walks the code
and the walk skips a step;
inventing a full walkthrough where none exists
is a teaching addition for a deep review, not this pass.

## Boundaries

- **Bruce's em-dashes stay.** Rewriting a sentence around one is fine;
  deleting or replacing the dash is not.
- **Bruce's "we" stays.**
  The book addresses the reader as "you", and new prose uses "you"
  unless "we" clearly reads better in that sentence.
  A "we" already in the chapter is Bruce's choice, like his em-dashes:
  do not change it to "you", however the sentence is otherwise rewritten.
- **Check the exemption records first.**
  `readability_db.md` and `deep_review_db.md` in the repo root
  carry standing exemptions: prose that reads as a violation on purpose.
  A construction recorded there is settled; leave it.
- **Cohesion can outrank activation.**
  Williams pairs characters-and-actions with given-before-new:
  old information in the subject, news at the end.
  A passive that keeps the running topic in subject position is correct:
  "the interpreter compiles the source to bytecode;
  the bytecode is then executed on a stack machine"
  keeps "bytecode" as the topic,
  and fronting the interpreter again would derail the paragraph.
  The end of the sentence is the stress position,
  which is also why a stranded preposition reads badly:
  it spends the emphasis on a function word.
  When activation and cohesion conflict, cohesion wins;
  record the kept passive in the report.
- **Parallel structure can call for a passive.**
  Cohesion is one reason to keep one, matching subjects across a contrast another.
  "You forward every operation callers need by hand,
  where the subclass inherited hundreds it never wrote"
  became "Every operation is forwarded by hand,
  the subclass inherits hundreds it didn't write".
  The passive demotes a generic "you" who is no character in that paragraph,
  and puts a count of methods in subject position on both sides,
  so the sentence weighs "every operation" against "hundreds"
  instead of weighing a person against a class.
  Dropping the connective "where" belongs to the same move:
  two short parallel clauses carry a contrast by juxtaposition,
  and the connective only announces what the parallelism shows.
  This is a reason to write a passive, so it needs a real contrast to justify it,
  not a preference for the shorter sentence.
- **Definitions keep their "is."**
  "A closure is a function that captures variables from its enclosing scope"
  is an identity statement, and stative "is" is its verb.
  Do not force a dynamic verb into a definition.
- **An active verb must be literal.**
  The verb names what the machinery does:
  looks up, copies, binds, evaluates, raises an exception.
  Never trade a passive for a watch-list metaphor;
  "the check lands before the loop" is not an activation,
  it is a new violation.
- **Headings have their own rule** (see the
  `heading-style-infinitive-over-modal` project memory):
  infinitive or noun phrase, not a modal clause,
  so "A Value You Must Check Everywhere" became "A Value to Check Everywhere".
  A renamed heading changes its pandoc anchor;
  grep all of `Chapters/` for the old slug and update every cross-reference.
  `heading_links.py` (in `tip verify`) catches a missed one.
- **Meaning outranks activeness.**
  If the active rewrite says more than the original claimed
  (a hedged "can cause" that really is conditional, for example),
  keep the original.

## Verify and report

Touched prose gets `tip reflow CH=NN` (Semantic Line Breaks),
then `tip verify`, then read `git diff Chapters/`:
a changed `#:` marker means an edit strayed into code, so investigate it.
Re-run `tip prose CH=NN` and confirm the `tip passive` and ThereIs counts dropped;
list any warning deliberately kept, with its reason.
Bruce reviews the diff and commits himself.

## Accrued patterns

Phrasings Bruce has flagged, usually as passive-feeling or padded,
that the categories above do not name yet. When he identifies a new one,
add it here as a bullet with a before/after pair,
and it becomes part of every future pass.

- "Stateless reuses the word Effect for the whole description a
  function returns" becomes "Stateless uses the word Effect ..."
  (Bruce, 2026-11-16, chapter 46: "reuses or uses?").
  A "re-" verb claims an earlier time, as "again" does in the next
  entry. The earlier use of the word came one sentence later, so the
  reader met a history with nothing in it yet.
  Ask "used before by whom, for what?" with the sentence and the one
  before it in view. When the page has no answer yet, write the plain
  verb, and let the sentence that holds the earlier use make the
  comparison.
  Keep a first use in the same sentence ("inherit an implementation,
  to reuse the code from the base class") and a verb that is the
  operation's name ("re-raises").
  Keep a first user that the listing above shows ("Every visitor
  reuses that one loop") and "reuse" as a term ("reuse through
  inheritance", a reusable context manager).
  The book read that day rewrote 2 of the 56 other lines, each with no
  earlier user on the page ("you reuse its existing classes" is "you
  use its existing classes").
  C92 in `bruce_edit_db.md`.
- "the count would be wrong again" becomes "the count would still be wrong".
  "Again" implies a history (wrong, fixed, wrong once more);
  "still" makes the logical claim, that the fix left the condition in place.
  Prefer the word naming the relation over the word implying a timeline.
- "rather than in `list` internals" becomes "not in `list` internals".
  Where a colon or a preceding clause already marks the contrast,
  "rather than" is a three-syllable "not".
- "every operation callers need" becomes "every operation".
  A restrictive qualifier the reader supplies anyway
  costs two words and narrows nothing.
- "What Stayed Constant" becomes "What Stays Constant", with its section.
  A heading naming standing behavior takes the present,
  and a retrospective heading pulls the section's verbs into the past behind it.
  Check the section under every past-tense heading.
- "the `class` statement raises instead of finishing" becomes
  "the `class` statement raises a `TypeError` instead of finishing".
  "Raises" always takes an object: name the exception,
  or at least "an exception".
  A naked "raises" ("returns or raises", "this one raises instead")
  leaves the verb dangling.
  A relative clause with the object in front ("the exception it raises",
  "whatever `slope()` raises") is already complete.
- "A responder that the program has stopped using but left connected is a
  *lapsed listener*" becomes "A responder the program stops using but leaves
  connected creates a *lapsed listener*".
  A present perfect inside a relative clause reads as passive,
  and so does the "is a" that follows it.
  Put the clause's verbs in the present and give the main clause a verb that acts.
  Keep the sentence's subject:
  when Bruce flags a sentence as passive, change its verbs first,
  and restructure around a new subject only if the verbs cannot carry it.
- "before the generator has yielded its last value" becomes
  "before the generator yields its last value" (2026-11-04, Bruce:
  "'has yielded' can just be 'yields'").
  A present perfect in a time clause ("before", "after", "when", "once",
  "until") says completed-before-now twice: the subordinator already
  orders the two events, and present narration keeps one tense.
  Write the simple present: "when every generator beneath it finishes",
  "after `watched = watch()` binds the name".
  `tip past-tense CH=NN ARGS=--survey` lists the shape as `[PERFECT]`,
  a survey rule, since the perfect sometimes carries a completed state
  the present loses ("reads `counter` after the previous lock holder
  has written it"), and the pass decides per sentence.
  A perfect in a main clause or a relative clause ("the answers it has
  received") is a different question: ask whether the sentence reports
  standing behavior, and if so write the present ("moves to a new
  state", not "has moved").
- "From the value that `send()` delivered, the body chooses what to do
  next" becomes "From the value that `send()` delivers, the body
  chooses what to do next" (2026-11-12, Bruce: "this can be
  'delivers'"; C63).
  A simple past in a relative clause of a sentence that states standing
  behavior takes the present when the sentence still orders the two
  events without it: here "From" and "what to do next" put the delivery
  before the choice.
  `tip past-tense CH=NN ARGS=--survey` lists the shape as `[PAST-SUB]`
  with the keeps mixed in, and the pass substitutes the present in
  each relative-clause hit and reads the result.
  The past stays when it alone orders the events ("resumes where it
  stopped", "the code that resumed it" beside a later resumption), when
  the clause points at one run ("the `Failed` the driver threw at
  `[2]`"), and for an act someone else finished earlier ("hundreds it
  didn't write").
  The passes missed this sentence because every text about `[PAST-SUB]`
  said a subordinate past refers back and is not the drift, so the
  list was read as keeps.
- "A driver ends a generator early by calling `close()`" becomes
  "To end a generator early, a driver calls `close()`" (Bruce,
  2026-11-09: "mine is more active and it also starts with the most
  important thing"). A main verb that names an outcome with a "by
  <gerund>" phrase for the action buries the one event the reader can
  picture. Open with the purpose as an infinitive and make the action
  the main clause; for a mechanism as subject, give it the action as
  its verb and the outcome as a result clause ("`@cache` stores each
  result, so a repeated call returns at once"). Keep a "by" phrase
  that names an instrument, a criterion, or an agent ("sorts by key",
  "is built by the decorator"). R60 in `bruce_edit_db.md`.
- "`close()` Requires the Generator to Finish" becomes "`close()`:
  The Generator Must Finish" (Bruce, 2026-11-09: "see how passive that
  is?"). A causative verb (requires, lets, allows, makes, forces,
  enables, needs) whose object is the thing that acts and whose
  infinitive is the real event is active in form and demotes the actor
  all the same. Put the actor in the subject with its own verb or
  modal, and attach the causer as a condition, a phrase, or a colon
  lead-in: "the caller can skip the check", "under `slots=True`,
  `dataclass()` builds a new class". Keep an adjective complement
  ("makes every field read-only") and a causer that is the claim.
  `tip sentence-shapes CH=NN ARGS=--survey` lists the shape as
  `[CAUS]`. R61 in `bruce_edit_db.md`.
  Since 2026-11-09 the survey prints only the `[CAUS]` hits nobody
  has judged, and the same holds for `[CAN]`, a "can" where the
  sentence reports what the page shows ("A test can catch the broken
  contract" is "catches"; R64 in `bruce_edit_db.md`).
  After reading a chapter's hits, record the keeps with
  `tip sentence-shapes CH=NN ARGS=--survey-accept`, which takes in
  every unjudged hit in the chapter and its Solutions file.
- "forwards `throw()` and `close()` to the generator that is waiting"
  becomes "to the generator paused at the innermost `yield`" (Bruce,
  2026-11-11: "passive"). A clause that ends on a verb of rest (is
  waiting, waits, is pending, is idle, sits, is suspended, is paused)
  is active in grammar and holds no action: it reports that the thing
  does nothing and omits where it stopped or which event resumes it.
  Ask "waiting where, or for what?" and write the answer with the state
  verb the chapter taught ("paused at its `yield`", "waits for the third
  answer", "the `yield` where the inner generator waits").
  The two rules above that come nearest both exempt this clause.
  "Relative clauses with no actor" leaves a clause alone when its verb
  has a real actor, and the generator is one. "Progressive where the
  simple present says it" keeps a progressive for a state mid-flight,
  and a suspended generator is one. Neither exemption covers a state
  verb with nothing after it. No tool lists the shape, so grep the scope
  for the verbs of rest (`wait`, `pending`, `idle`, `suspended`,
  `paused`, `sits`) and read each for its place or its event.
  Keep one that has it ("waits at a `yield`", "is waiting to receive a
  value"), or whose previous sentence supplies it ("Both tasks wait
  forever ... the one task that can wake each of them is waiting too").
  C58 in `bruce_edit_db.md`.
  `stays`, `remains`, and `holds` are verbs of rest too (2026-11-12,
  Bruce: "unclear" on "The listing's second run shows a state that
  stays"). Ask "who rests?" as well as "where?": the machine stays in
  a state, and a state does not stay, so the verb had the wrong
  subject. A walkthrough sentence of the form "the run shows a NOUN
  that VERBs" gives a verdict about the run; write the call, its
  input, and the output line ("At `[5]`, `run_all()` sends
  `Mouse.ESCAPES` to a machine in `Waiting` ... its loop yields
  `Waiting` again, and the trace line ends `-> Waiting`"), with a tag
  on the call when the listing has more than one.
- **The author as the actor in a walkthrough** (2026-11-13, Bruce:
  "unusual use of 'I'" on Appendix A's "`greet()`'s row lists `Ask`
  and `Tell` because I typed them"). The book's "I" gives an opinion
  or the author's history ("I find Structural and Behavioral far less
  useful", "what I call"). In a paragraph that walks a listing, "I" or
  "we" as the subject of a verb about the code (typed, wrote, added,
  passed, chose) puts a person where the code's own actor belongs, and
  the reader stops to ask who is speaking. Give the verb to the thing
  on the page: "because its annotation declares them". Where a person
  must act, write "the programmer" or "you", as the chapter does
  elsewhere. `tip past-tense` skips a main-clause past with an "I" or
  "we" subject, and no other tool lists the pronoun, so grep the scope
  for `\bI\b` and `\b[Ww]e\b` outside code spans. Keep an opinion, the
  author's history, and a chapter's established "we" for a shared step
  ("We can modify `task_runner()`"). C72 in `bruce_edit_db.md`.
- **"X is the name for this design."**
  "*Algebraic effects* is the name for this design: Effects declared
  as an interface, plus handlers that receive the continuation."
  (Bruce, 2026-11-19, chapter 44: "passive awkward").
  The sentence has a copula and no passive auxiliary, so `tip passive`
  is quiet, but it is a passive in meaning: someone named the design.
  Make them the subject, "call" the verb, and put the term last, where
  a definition puts its news: "Language designers call this design
  *algebraic effects*: ...".
  Grep the scope for `is the (name|term|word) for`.
  Keep "is called" where nobody in particular did the naming.
  C107 in `bruce_edit_db.md`.
- **"Python" as the actor where the construct acts for itself.**
  "A generator is an iterator, and Python supplies both `__iter__()`
  and `__next__()`" (chapter 22, 2026-12-17) became "A generator is an
  iterator that supplies both `__iter__()` and `__next__()`".
  The generator has the methods, so the sentence keeps one subject,
  and the next sentence's "Its `__next__()`" has one candidate.
  Name Python for what the construct does not do itself ("Python
  raises `StopIteration` on the generator's behalf").
  Grep the scope for `and Python`.
  R55 in `bruce_edit_db.md`.
- **The magic wand: "Python supplies X", with no step shown.**
  Bruce, 2026-12-17: "watch out for places where it says 'Python
  supplies' or similar, and see if you can take out the magic wand".
  The sentence says a result arrives and not what produces it. The
  forms are "Python" or "the language" with `supplies`, `provides`,
  `gives`, `delivers`, or `does`, and any sentence that ends on
  "automatically", "for you", or "on your behalf".
  Take the first repair that fits:
  - The construct has it: "Python gives every asynchronous generator
    an `__aiter__()`" -> "Every asynchronous generator has an
    `__aiter__()`".
  - A construct performs it: "The language calls both on your behalf"
    -> "A `for` loop calls both".
  - A step produces it: "Python passes `self` automatically" -> "the
    lookup finds a function on the class and binds it to the instance,
    which the call then passes as `self`".
  - The next sentence gives the step: cut the wand ("Python delivers
    that name automatically", above the `__set_name__()` call).
  - Only "automatically" or "for you" is the wand: cut the phrase.
  Keep a contrast with code the reader writes by hand or with another
  language ("C++ and Java call the base-class constructor
  automatically"), a verb that is the step ("Python calls
  `__set_name__()`"), and a library that has the named tool ("The
  standard library provides ... `contextlib.suppress`").
  C121 in `bruce_edit_db.md`.
