# Prose checks

The report-only prose tools: what each rule matches, its repair, its
keeps, and the record of each sweep. This text stood in the root
`CLAUDE.md` until 2026-11-30, under "The verify loop after editing a
chapter". The wording is as it stood there, and the `##` headings are
new. The root file keeps a table of the tasks and the rules that hold
in every session.

The root file and the prose-pass skills send a session here when it
needs a check. Read the section for a task before you run the task,
judge its hits, or accept them. `tools/protected_lines.py` reads this
file as one of its sources of the author's recorded rulings.

## `tip stranded` and `tip watch-words`

Thirteen report-only
prose checks run in `tip prose`, never in a gate, each with a baseline
of judged keeps in `tools/data/` so only new hits print (since
2026-10-03): `tip stranded` (`tools/stranded_prepositions.py`, a clause
ending on a preposition whose object moved) and `tip watch-words`
(`tools/watch_words.py`, the style guide's don't-use and avoid tiers).
Since 2026-11-04 "whatever" is a Tier 2 watch word (rule R69 in
`bruce_edit_db.md`, promoted 2026-11-16 from C56; Bruce: "should be
considered circumspect in general"): a concessive "whatever the driver's reason" is a universal
to test or a phrase to cut, and a free relative "whatever the caller
supplies" is "the value the caller supplies". The chapter 45 pass
rewrote its seven sites that day. The 2026-11-16 read (four Opus
agents by Part, brief in `build/whatever-2026-11-16/`, the session's
own repair for each site written down before the reports came in)
rewrote the 54 sites then standing and kept none: 10 phrases cut
where the sentence said the same without them, 19 free relatives
made a definite noun phrase ("the registry", "the code that turns out
to be hot"), 9 concessives given their options ("with or without a
`Drawable` base class", "file or directory"), and 16 given their
range ("in any field order", "for every `y`"). One universal was
wider than the facts: Solutions 34 said `repr()` on a million-level
tree reports a stack overflow "whatever the limit says", and a probe
showed the ordinary "maximum recursion depth exceeded" at the default
limit, so the sentence now says "despite the raised limit". The
agents' wording
stands at 50 sites, and where the two reads differed theirs was
usually the more specific, because they opened the listing for the
name (`Drawable`, `"point"`, the occupant). The session changed
four: a cut that left two sentences meeting on one clause, "undo the
rows", a second "whether" in a row, and "sets into the next". No
site is NEW and the baseline holds no "whatever" entry; six sites
that two scoped accepts had recorded unread were read with the rest.
The last site was chapter 15's epigraph, a block quote the check
skips, which became "Everything you acquire must be released" when
the candidate was promoted that day.
Since 2026-11-16 `builds on` is Tier 2 (rule R70, promoted that day
from C90; Bruce: "'builds on' is awkward; 'implemented using' or
something like that"): the phrase leaves the relation to the reader,
so the repair is the relation's verb ("Stateless implements Effects
using generators", "extends", "depends on"; "using" is his word,
2026-11-17, since "with" can attach to the noun before it). The read that day rewrote
all 24 sites, so the baseline holds no entry and a hit is a sentence
written since.
Since 2026-11-08 `however` is Tier 2 too (rule R58, Bruce: "unclear
usage of 'however'" on chapter 45's "however many `next()` calls
that takes"): the concessive sense reads first as the contrastive
adverb, and it is R54's universal with "how" in place of "which",
so the repair states the independence or names the range ("as `n`
grows", "at any depth of delegation", "whether the block completed
or raised an exception") or drops the clause where the verb already
says the thing holds still. The sweep that day rewrote all 39 sites;
the contrastive "However," with its comma is skipped by the check.
Since 2026-11-09 `is how` is Tier 2 (rule R59, Bruce: "I don't like
the hand-waviness of 'is how'" on chapter 45's "`close()` is how a
driver ends a generator early"): a thing as subject with "is how",
"is where", "is when", or "is why" and a clause hides the verb that
relates them, so the repair makes the clause the main clause and
states the thing's part ("To end a generator early, a driver calls `close()`") or gives the thing its verb. An abstraction whose content
the clause is ("The difference is how many places you edit") is a
keep, and the check skips a `which`, `that`, `this`, `it`, or `what`
before the copula, the connective forms.
Since 2026-11-09 `draws` is Tier 2 as well (rule R62, Bruce: "'draws'
is confusing" on chapter 45's "A `yield` inside a `finally` clause
draws the same `RuntimeError`"), for one shape: draw, draws, drew, or
drawn with a code span or a diagnostic noun as its object. The repair
names the actor with the verb the book taught ("`close()` raises",
"the type checker reports"). The sweep that day rewrote the book's
30 or so sites, and the baseline holds six literal hits ("draws `n`
random pairs"). The same sweep read all 1,370 "same" sites for rule
R63 ("the same X" has a second term the reader can name, Bruce: "same
as what") and rewrote about 30; no tool lists that shape, so the
`ambiguity` pass reads every "same" in its scope. The agents' 42
close-call keeps went on the Same Keeps page, and the session answered
each one the same day: 22 more rewritten, 19 kept. That read added two
tests to R63: the noun after "same" is one the passage has used, and
the two things are in fact the same. The first test is now the
`[SAME+NEW]` survey rule in `tip sentence-shapes`.
Since 2026-10-28 `tip watch-words` also lists a verb cancelled by its
object, `no X`, `none`, or `none of` ("runs none of the body", "raises
no exception", "has no `__slots__`"), Bruce's "reversal of
expectation": the verb promises an action or a possession and the
quantifier takes it back. The 2026-10-28 sweep (48 Opus agents, one
per chapter with its Solutions file, brief in
`build/reversal-2026-10-28/`) read all 593 hits, rewrote about 350 to
say what happens instead, and the 251 keeps are in the baseline: an
absence that is the claim, half of a contrast, a quoted diagnostic's
wording, an exercise statement. The scan reads a fixed verb list, so
"hits no `break`" and "with no exception" slipped past it and were
fixed by hand; `NO_VERBS` in `tools/watch_words.py` is where a missed
verb goes.
Since 2026-11-12 a negative pronoun as the subject of a verb is Tier 2
(`NOBODY_SUBJECT`, C61 in `bruce_edit_db.md`): "Nothing calls `throw()`
on the first booking" (Bruce: "what is this 'Nothing' that is calling
throw()? I feel like this issue keeps arising, the confusing
negativity"). The repair says who acts and what they do ("`list(book())`
drives the steps with `next()`", and no "alone" on the end,
which puts the negation back, C62). Both forms of that
sentence were Claude's, written while changing a listing and outside
any prose pass, so a sentence added with a listing change gets the
positive test before the commit. Since 2026-11-13 `tip verify-ch`
makes that test for any sentence: it runs `tools/watch_words.py
--changed`, which reads the clauses on lines that differ from HEAD and
fails on a NEW Tier 2 or 3 watch word among them (the third such
sentence, "passes no second argument", was written in a prose repair
and committed with `tip watch-words` never run). A keep is accepted
with `tip watch-words-accept CH=NN`, after the chapter's other NEW
hits are read. The read of its 25 other sites that day rewrote 17 and
kept 8, which went into the baseline: four link texts and four absences
that are the claim.
The 2026-10-28 sweep also added a Tier 1 survey rule for the shape turned
around, a negated subject (`NO_SUBJECT`: "no annotation expresses
it", "No tool checks the step"), printed only under `--all` or
`--tier 1`, where a hit with no baseline entry is marked `NEW` and
counted in the summary. A default run and `--fail` leave the rule
out, since most such sentences are the absence as the claim; a `no`
after a preposition or after a `NO_VERBS` verb is skipped. The second sweep that day (36 Opus
agents, brief in `build/nosubject-2026-10-28/`) read its 90 hits,
rewrote 45, and kept 45, so a chapter pass reads the Tier 1 list
for this shape by hand rather than through a baseline.

## `tip possessives`

`tip possessives` (`tools/stranded_possessives.py`, 2026-10-14) lists a
possessive whose head noun is elided ("not the base's"), the possessive
cousin of the stranded preposition; the sweeps that day fixed 83 and the
baseline holds the judged keeps.

## `tip internal-names`

`tip internal-names` (`tools/internal_names.py`, 2026-10-07) lists each
public class name, in code under `Examples/` and `Solutions/`, that no
code outside its class and no prose code span uses, a candidate for a
leading underscore; its baseline holds the judged keeps (stored
constructor data, table-driven names, double-dispatch legs,
introspection demos), and record fields are skipped by design.

## `tip positional`

`tip positional` (`tools/positional_refs.py`, 2026-10-07) lists prose
after a listing that points at a line by position ("the second
`print()`", "the last line", "line 3") or by a construct the listing
holds more than once ("the `for` loop" with two `for`s), the shapes
the tag convention replaces; a sentence that already cites a `[n]`
tag is skipped. Its baseline was seeded from the 2026-10-07 tag sweep,
which read every hit, so a new hit is a pointer to tag or a false
positive to accept (an ordinal naming an argument, a version, a
runtime call, output, or data).
Since 2026-11-08 `tip positional ARGS=--survey` also lists `survey
alternative`: a sentence in a walkthrough paragraph that describes
a construct the listing lacks, in the plain present and with no
marker word ("A `for` loop treats `StopIteration` as the normal end
of the loop" under chapter 45's `try`-driven `drive_by_hand.py`;
Bruce: "describing an alternative in the same place where the
description of what's actually happening is described"). The
repair frames it ("With a `return` at the match in place of the
`break` at `[1]`", "If `__init__()` assigns `_value_`", "In that
version"); rule R57 in `bruce_edit_db.md`. The scan sees the
opener; the book-wide read that day (Opus agents, brief in
`build/alt-2026-11-08/`) found most hits in the second sentence of
an alternative, a framed opener and a bare continuation
("`C().show()` then runs `B`'s version"), which the `ambiguity`
skill reads for by hand; since the same day the `alternative` pass
(`.claude/skills/alternative/SKILL.md`, the tenth of `super-prose`
and a default `tip rewrite` pass) owns that read.
Since 2026-11-09 `--survey` also lists `survey self-name`: a lead-in
paragraph, the prose directly above a listing, that names that
listing's own file in a code span ("In `yield_from_nested.py`, a
`yield from` in `survey()` receives that `Result`:"; Bruce: "it sounds
like it's referring to some other listing"). The repair is "Here," or
the thing's name; the filename is on the listing's first line. A
`(continued)` part and the generic names `__init__.py` and
`conftest.py` are quiet. The first run (7177b735) rewrote six and
kept eight, a file the reader already has: a module a test needs
before it is supplied, a chapter file a solution revises. R31 in
`bruce_edit_db.md` holds the rule. Its sibling the same day is
`survey absent-name`: a lead-in's colon sentence names a function or
class, in a code span, that the listing under it never mentions
("and `survey()` can delegate to either with `yield from`:" above
`answering_proxy.py`, which never calls `survey()`; Bruce: "I don't
see survey() in answering_proxy.py"). A lead-in's claim belongs to
the listing under it, so the clause is cut. Method calls count as
present (`d.pop(` answers `pop()`), builtins and a bare lowercase
span are skipped. The first run had 68 hits and 3 rewrites; the
keeps are a contrast with the previous listing, a name inside an
imported module, a generated dunder, a type or placeholder, a
cross-reference, and an absence that is the claim. `survey
absent-subject`, the same day, reads the walkthrough below a
listing for a sentence that opens on a call or CapWords span the
listing, its lead-in, and the earlier walkthrough never name
("`sequence()` with no steps returns before it yields anything"
under `answering_proxy.py`; Bruce: "I don't see sequence() in the
listing under discussion"). The repair adds the source
("`sequence()` in `yield_from_arguments.py`", "`History.do()`",
"`GameBuilder`, in `game.py` below"). The first run had 123 hits
and 9 rewrites; the keeps are a library name as a known thing, a
source the sentence already gives, a test named by name, a pipeline
walkthrough naming its stages, and a Solutions paragraph reading
across its exercise's listings.
Since 2026-12-12 a judged keep is keyed by its sentence and by the
name of the nearest named listing above it, so a listing added above
a kept pointer reopens the keep. The reason is chapter 47: "so the
third run catches `RetryError` rather than `Crashed`" was a keep
written under `retrying.py`, and commit `84ccf19f` put
`retry_screened.py`, which has runs of its own, between the two with
the sentence unchanged. Under a key of the sentence alone, the keep
stayed accepted and the run printed nothing. An entry is now
`path<TAB>phrase<TAB>sentence<TAB>listing`, and the listing is the
`# path.py` first line of the nearest block that opens above the hit
(a `//` path line for a non-Python listing), or `-` when none does.
An unnamed block (output, a quoted diagnostic) and a heading do not
stop the search, and a `(continued)` part carries its file's name.
An edit to the sentence reopens the keep, and so does a named
listing inserted or moved above it, a rename of that listing, or the
sentence moving under a different listing. Each case prints a NEW
line and a stale line:

    NEW      Chapters/x.md:12: [count+unit] 'third run' (retry_screened.py) :: ...
    stale    Chapters/x.md: 'third run' (retrying.py) :: ...

When the sentence is the same in both lines, read the new listing for
a second candidate for the pointer (runs, calls, or lines of its
own). If it has one, name the file in the sentence ("the third run of
`retrying.py`") or cite a tag, then run the scoped accept. If it has
none, accept. A legacy three-field line matches no hit, prints as
stale with `(?)` for the listing, and `--accept` drops it. The key
covers the pointers the check has a pattern for. A bare name that
both listings define (`outcome`, "the `match`") is still read by
hand, from the new listing down to the next one. C115 in
`bruce_edit_db.md`.
The migration that day carried all 280 entries over with their
listings (284 accepted hits before and after, none new, none stale).
Two reads looked for a keep older than its listing. Of the 274
accepted hits with a named listing, none sits on a line that `git
blame` dates before the listing's oldest line. Two were judged
before their listing was added, by the date of their baseline line,
both in chapter 46 under listings added on 2026-11-17
(`effect_runs_once.py`, `except_vs_catch.py`). Both stay: "returns
`None` on the second run" is a runtime order, and "the inner
`except`" has one candidate in the listing above it.
The key's first firing came the same day. Chapter 47's "What Retry
Does to the Signature" moved above "What Retry Cannot Judge", back
under `retrying.py`, and the run printed both "third run" keeps as
`NEW` with `(retrying.py)` beside `stale` lines with
`(retry_screened.py)`. A moved section changes the nearest listing
of the section it passes too, and that section's pointer ("Read the
trace") matched no pattern, so the first sentence of each section a
move touches is still read by hand.
The key cannot see a pointer that reaches past its own listing. That
day "The same schedule that governed three attempts now governs three
repetitions of `save_user()`" stood under `repeating.py` and pointed
at `retrying.py`, with `retry_screened.py` newly between them. The
sentence's nearest listing was `repeating.py` before the insertion
and after it, so its `count+unit` keep on "three attempts" stayed
accepted and the run printed nothing. After a listing is added or a
section moves, read every sentence from there to the end of the `##`
section for a pointer at an earlier listing: `same`, `again`,
`earlier`, `above`, `before`, and a past tense for a run further up
(C115, sighting 2).

## `tip trailing`

`tip trailing` (`tools/trailing_tags.py`, 2026-10-18) lists two shapes
Bruce marked in chapter 31, rules R32 and R35 in `bruce_edit_db.md`: a
clause that ends on a comma, a participle, and a measure or place
("belongs in that state's row, written once"), and a transactional
connective ("in return", "the trade-off", "the cost of"). Its baseline
holds the judged keeps (a participle that describes the noun it
follows, a measured cost, a named trade-off).

## `tip subject-gap`

`tip subject-gap` (`tools/subject_gap.py`, 2026-10-18) lists a
sentence whose subject head sits nine or more words from its verb
behind a relative clause, a participle, a "such as" phrase, or a
parenthetical ("an action that must run on every entry into that
state appears once", the chapter 31 sentence Bruce marked), the
`straighten` skill's "subject held open". It was the first check to
need a parser, and seven checks read the parse now (the docstring of
`tools/parse_check.py` names them). spaCy has no wheel for the pinned
Python, so
`tools/spacy_parse.py` runs under `uv run --no-project
--python 3.12 --with spacy`, an environment uv caches after the
first run, and the check exits 0 with a message when that
environment cannot start. `tools/parsed_prose.py` starts that
parser, caches each file's parse under `build/parses/`, and hands
the token table to the rules, so a whole-book parse (about 24
seconds) happens once and a repeat run takes about a second. The sweep that day read 181 hits, fixed
37 (commit 0fc6e04d), and the baseline holds the keeps: coordinated
subjects, a short appositive, a relative clause that is the claim
and reads once, a parser error.

## `tip sentence-shapes`

`tip sentence-shapes` (`tools/sentence_shapes.py`, 2026-10-18) uses the
same shared parse for shapes from the style rules. It had five rules
that day and has sixteen on 2026-11-30, five default and eleven
survey. The default
rules have a baseline: `[IMP]`, a command plus its consequence
("Remove `frozen=True` and the pattern fails"), `[COLON+AND]`, a
colon followed by a clause that joins a second clause with "and", and
`[PAIR]` (2026-10-26), a pair word ("between", "both", "either",
"neither") whose own phrase holds no conjunction and whose "and" or
"or" then arrives from the next clause followed by a noun phrase
("keeps state between values and the consumer has a loop": the reader
joins "the consumer" to "values" until the verb). A verb between the
phrase and the conjunction, or right after it, is quiet by design;
the book-wide read that day had 52 raw hits and 6 real ones. The
fourth default rule is `[AND+REL]` (2026-10-26): the `[AND]` shape
where the first clause already carries a relative clause or a
parenthetical before the ", and" brings in a second subject ("which
produces `start`, …, and so on without end, and `toolz` has an
`iterate()` of the same shape"), the "weight" tell of the style
rule's "and" bullet; 11 of that day's 927 `[AND]` hits had it, 5
were split, and the keeps are Done-when criteria. A
colon after a count or a demonstrative ("three parts:", "this
shape:") is skipped. The survey rules print only under `ARGS=--survey`
and never enter that baseline: `[AND]`, an "and" that joins two clauses
with different subjects, `[COLON]`, a colon followed by an
independent clause, and `[ADD]` (2026-10-28), an additive adverb
("also", "too", "as well", "likewise") in the root clause of a
sentence whose subject differs from the previous sentence's. The
adverb says something joins a set the previous sentence set up, and
a new subject is the reader's first candidate, so a writer who meant
the predicate is misread: "A closure keeps its captured variables
between calls. The generator keeps its place as well" said the
closure keeps its place; the repair names the thing added ("keeps
its locals and its place"). The book-wide read that day had 178
hits and 17 rewrites, since most such adverbs do mean the subject
("Pyright accepts the read too"), which is why it is a survey rule.
Since 2026-11-09 its hits are judged against the survey baseline
described under `[SAME+NEW]` below. The reread that day (one Opus
agent, brief in `build/shapes-reread-2026-11-09/`, the session
checking a sample of its keeps and deciding its close calls) covered
the 153 standing hits: 4 rewritten, 149 kept. A kept `[ADD]` sentence
depends on the sentence before it, so the hit prints both
(`[ADD] sentence | after: previous sentence`) and the baseline entry
holds both: an edit to either sentence retires the entry and the hit
prints again for a read.
The fourth survey rule is `[TWO]` (2026-10-28), a comparison whose
two terms each carry a verb of their own ("answers a request
yielded two generators deep the same way it answers one from
`interview()`'s own body"), Bruce's "asking the reader to hold two
things at once"; the first term runs from the root verb to the
comparator, the second from the comparator to the end, and each
must hold four content words and a verb. The repair gives each
picture its own sentence and then states the relation. The
book-wide read that day had 102 hits, 18 rewrites, and 84
keeps (idioms the scan cannot tell from comparisons, "as soon
as" and "like any other"; two bare verb phrases around "rather
than"; exercise statements), so it stays a survey rule. Since
2026-11-09 its hits are judged against the same survey baseline: the
reread that day covered the 84 standing hits and rewrote none (62
comparisons that read once, 22 not the shape).
The fifth survey rule is `[CAN]` (2026-10-30), a modal "can" on a
main-clause verb with a thing as its subject, no negation, and no
condition or option word in the sentence ("A test can catch the
broken contract", Bruce: "this could be 'catches'"); the repair is
the plain present when the sentence reports what the thing on the
page does, and the keep is a real capability ("a `set` can hold
any hashable object"), which the parse cannot tell apart, so it
is a survey rule. The 2026-10-30 sweep read its 298 hits and rewrote
21, and Bruce kept every close call. Since 2026-11-09 its hits are
judged against the survey baseline described under `[SAME+NEW]`
below: a second read of the 278 then standing (two Opus agents by
chapter band with `[CAUS]`, brief in
`build/can-caus-reread-2026-11-09/`) rewrote none. Only 19 of the 278
were sentences written since the first sweep.
The sixth survey rule is `[SAME]` (2026-11-01), a "same" after a
determiner or possessive in a sentence with no comparison or count
word and no idiom ("At `[2]`, the same `yield` raises
`GeneratorExit`", Bruce: `pause()` has one `yield`, so "same"
compared the thing with itself). "Same" says two things are one or
alike; with one referent and nothing compared it is a pointer, and
the repair is "its `yield`" or "that directory". The parse cannot
tell an implied second term ("for the same reason `bump()` does")
from none, so it is a survey rule: the book-wide read had 194
candidates and 6 rewrites. Since 2026-11-09 it shares `[SAME+NEW]`'s
judged baseline, described below. The R63 sweep that day read every
"same" in the book, and the session reread the 143 `[SAME]` hits then
standing, each with its passage, before recording them: 4 rewritten,
139 kept. Three of the 4 were a noun the passage had not used, which
`[SAME+NEW]` missed by design: "the same bracket" beside "one setup,
one teardown" sat in a command, and "the same declaration" and "the
same substitution" each had a cognate in another sense inside the
30-line window ("Declaring that a design", "Liskov Substitution
Principle"). The fourth was a "same" said of two different things
("The same cycle appears at the group level", now "A second cycle").
The seventh survey rule is `[CAUS]` (2026-11-09), a causative verb
(requires, lets, allows, makes, forces, enables, causes, permits,
needs, wants) whose object is a noun or code span and whose
complement is a verb ("`close()` requires the generator to finish",
Bruce on the chapter 45 heading: "see how passive that is?"): the
actor sits in object position and its event hangs off it as an
infinitive, so the repair puts the actor in the subject with its own
verb or modal ("`close()`: the generator must finish"); rule R61 in
`bruce_edit_db.md`. The parse cannot tell a demoted actor from an
incidental object ("makes the type checker report"), and the first
run had 308 hits, so it is a survey rule the activate pass reads.
The sweep that day rewrote 112 of the 308. A second read of the 197
left standing rewrote one more (a section title as the causer:
"[Explicit Registration with a Protocol] makes the checker report"
is "In [Explicit Registration with a Protocol], the checker
reports"), and the 196 keeps are judged against the survey baseline
described under `[SAME+NEW]` below.
The eighth survey rule is `[SAME+NEW]` (2026-11-09), a "same" on a
noun the passage has not used ("`safe()` uses the same separation",
where nothing above says "separation" or "separate"; rule R63's
sixth test, from Bruce's "same as what"). It finds the noun "same"
modifies in the parse and fires when no cognate of it appears in the
30 source lines above, listings and headings included, or earlier in
its own paragraph. A command, a code-span noun, the idiom and
property nouns (way, time, reason, name), "in the same file", a
second term attached to the noun ("as", a relative clause), a plural
or counted subject, and a "same" spread over repeats ("every time",
"on each element") are quiet by design. The hit names the noun
(`[SAME+NEW] separation: ...`). The repair says what the thing is or
uses the noun the passage used ("this design" before, so "the same
design", not "the same model"). The first book-wide run had 117 hits
and 20 rewrites; the keeps are a summary noun for the sentence before
("faced the same problem"). Since the same day six survey rules,
`[ADD]`, `[CAN]`, `[CAUS]`, `[SAME]`, `[SAME+NEW]`, and `[TWO]`
(`JUDGED_SURVEY_RULES`), share a baseline of their own,
`tools/data/sentence_shapes_survey_baseline.txt`,
as `[LEAD]` has one in `tip overclaims`: `--survey` prints the hits
of those rules not yet judged and ends on `K survey, J judged`,
and `tip sentence-shapes CH=NN ARGS=--survey-accept` adds them after
a read and drops stale entries, scoped by `CH=` like the other
accepts. It held 943 keeps that day, each read in context (96
`[SAME+NEW]`, 140 `[SAME]`, 149 `[ADD]`, 84 `[TWO]`, 278 `[CAN]`,
196 `[CAUS]`), and it holds 1,073 on 2026-11-30 with `[HEAD]` and
`[VERB+OBJ]` added, so a chapter pass reads only a sentence written
or edited since. A rule joins the
set after a reread of its standing hits under the rule's tests as
they are that day, never on the strength of an older sweep. The
accept takes in
every unjudged hit in the chapter and its Solutions file, so a pass
over one section reads the rest of that list before accepting, or
records one rule at a time with `ARGS="--survey-accept --rule HEAD"`
(since 2026-11-16), which leaves the other rules' unjudged hits for
their own read. An
entry is keyed by its sentence, and an `[ADD]` entry by its sentence
and the one before it. For the other rules an edit to the passage
above a kept sentence leaves the entry in place, and
`ARGS="--survey --all"` lists the judged ones, marked `judged`, for a
reread after a passage is restructured. Three survey rules have no
judged list and print every hit on every run. `[AND]` and `[COLON]`
had 1,203 hits over the book that day; they are judgments made per
sentence in a chapter pass, so a judged list would record style
choices, not keeps. `[REL+AND]`, described next, is the third.
The ninth survey rule is `[REL+AND]` (2026-11-11), a relative or
complement clause that ends on its verb directly before a conjunction
and a second verb ("The driver holds the generator `outer()` returned
and calls `throw()` on it", Bruce: "jumbled"): the reader joins the two
verbs under the clause's subject. The parser makes the same mistake on
that sentence, so the rule reads positions, and it is quiet for a
pronoun or relative-pronoun subject, an auxiliary, and a second verb
whose number disagrees. The repair gives the second verb its own
sentence, moves the relative clause to the end, or names the thing
("The driver calls `g.throw()`", and no sentence to introduce `g`,
which the listing's `g = outer()` already does, R47); C59 in
`bruce_edit_db.md`. The first run had 19 hits and 10 rewrites; the
keeps are a real coordination inside the clause ("one value that every
instance reads and writes"). It has no judged list, so its keeps
print on every survey run (nine that day, eight on 2026-11-30), and
the `ambiguity` pass reads them.
The tenth survey rule is `[HEAD]` (2026-11-15), a compound term
shortened to its head noun: "Here all three delegations request
`Async`, so the channel stays at `Async`", in a file whose terms are
"the Ability channel" and "the error channel". The antecedents and
ambiguity skills had told a pass to grep for each term's head noun,
and a grep found chapter 46's six bare "the channel" sites that
morning. A term is a noun with a compound modifier that the file uses
at least twice, and a noun is a term head when its terms make up at
least half of its mentions in the file, so the file rarely uses the
noun alone. The rule fires on "the", "this", or "that" directly
before a singular term head with no other modifier. It is quiet for a
mention the sentence identifies after the noun ("the frame of the
generator"), for a noun the sentence has already introduced ("a type
that excludes zero, the type's `__post_init__()`"), and for a mention
within a sentence of its full term when the paragraph has used one
term of that head. The repair writes the full term. A noun the file
mostly uses alone is never a term head, so chapter 45's "the loop"
beside "the event loop" is outside the rule, and the ambiguity
skill's grep still covers it. The first book-wide run had 160 hits in
50 files, 75 of them "the checker", a keep wherever the file's one
checker is the type checker. The read of chapters 44 to 47 that day
rewrote 4 of 24: "the channel", "the frame" beside "the C stack",
"the system" in a chapter with a type system and an Effect system,
and "the split" for a separation in a chapter whose term is "the
description/execution split". `[HEAD]` is the seventh rule in
`JUDGED_SURVEY_RULES`: those four chapters' 20 keeps went into the
survey baseline that day. The other 136 hits were read on 2026-11-16
(four Opus agents by Part, brief in `build/head-2026-11-16/`, with
the session reading every hit beside them and deciding the seven the
agents marked unsure): 9 rewritten, 2 made quiet by a neighboring
repair, and 125 kept, 56 of them "the checker", so a chapter pass
sees only a sentence written or edited since. A rewrite's second
candidate was seldom another of the file's terms. It was a second
sense of the noun in the passage: chapter 19's "the loop" for a `for`
loop one paragraph and for the event loop the next, "the block" under
a listing with `try`, `async with`, and `except*` blocks, "the
checker" in appendix A beside the tool and in a Solutions 12 exercise
whose listing defines `check()`. Solutions 30's "In that form" was
false of the file's own term, "the load-time form". The two reads
agreed on one rewrite. Five of the agents' six were hits the
session's own read had kept, and the session's four were three hits
the agents marked unsure and one sentence off the list that an agent
reported. The session wrote the rule's spec from a
prototype and a Sonnet agent built it (`shortened_terms()` in
`tools/sentence_shapes.py`); rules R12 and R68 in `bruce_edit_db.md`.
The eleventh survey rule is `[VERB+OBJ]` (2026-11-18), a rule's verb
with a second, generic object: "If you forget to declare a
dependency, the check fails", in a paragraph of chapter 46 whose last
sentence says "declare each Effect and supply each dependency"
(Bruce: "should this be Effect rather than dependency?"). A rule
sentence gives a verb an object with "each", "every", "all", or
"any", and the rule fires on another sentence of the same paragraph
that gives that verb a different noun with "a" or "an", or as a bare
plural. The reader takes the second noun for the range of the rule
and asks whether the rule holds outside it. The repair writes the
rule's noun when a probe shows the claim holds for it (an undeclared
failure draws an `invalid-yield` too); C70 in `bruce_edit_db.md`,
sighting 6. A definite object ("Python accepts the new method"), a
counted plural, a code span, and "one" are quiet by design, since a
definite object is an instance on the page. The hit prints the verb,
both nouns, and the rule sentence (`[VERB+OBJ] declare: dependency /
Effect: ... | rule: ...`), and its baseline entry holds both
sentences, as an `[ADD]` entry does. The two sentences had stood
since August through four deep reviews, a whole-chapter super-prose
pass, and a reader's read, because the sentence is true and no pass
compared a verb's objects across a paragraph. It is the eighth rule
in `JUDGED_SURVEY_RULES`. The first book-wide run had 8 hits after
the chapter 46 repair: 7 keeps in the survey baseline (a contrast, a
consequence the passage draws, an instruction), and chapter 44's "Its
`bind effect` rebinds a handler separately from its use" beside
"rebinds each implementation", left unjudged for Bruce. The rule
sees a rule only through its universal word, and misses a pronoun
object ("declares it"), a passive, and a rule in another paragraph,
so the ambiguity pass still lists each rule verb's objects by hand.
The fifth default rule is `[PRT]` (2026-11-04), a phrasal verb split
around a noun-phrase object ("the driver carries the request out",
Bruce: "general style: carries out the request"); the particle holds
the verb's meaning, so the reader finishes "carries the request" and
revises it when "out" arrives. The repair moves the particle beside
its verb, and R56 in `bruce_edit_db.md` has the rule. A pronoun or
one-word code-span object ("carries it out", "looks `name` up"), a
measure ("one level up"), a path ("up to you"), and "through" or
"over" are quiet by design; the baseline holds the keeps: a joined
form with another meaning ("pass the error up"), a directional pair,
a parser misread ("up front").
The author's own rewrites fire `[AND]` six times in
the calibration, so the shape is a judgment made per sentence. Use
`tip sentence-shapes CH=31 ARGS=--survey` at the start of a chapter
pass. `ARGS=--calibrate` runs every rule over
`tools/data/edit_pairs.json` and the style rules' own examples.

## `tip passive`

`tip passive` (`tools/passive_voice.py`, 2026-10-19) reads the same
parse for passive clauses: a verb with a passive auxiliary and a passive
subject. `[PASSIVE]` names no actor, and `[PASSIVE+BY]` writes the actor
out in a by-phrase, the form most often worth turning around. Vale's
write-good `Passive` rule matched by word pattern and flagged an adjective
after "be" ("is unchanged"), which the parse skips, so `.vale.ini` turns
it off since 2026-10-19: of its 29 alerts the parse confirmed 19 and the
other 10 were adjectives, and the parse found 50 passives Vale missed.
The 2026-10-19 read fixed 13 and the baseline holds the keeps: a passive
whose actor is unknown ("Java is statically compiled"), a quoted
diagnostic, a naming convention ("is called *Multiton*"), a state
adjective, and a parser misread of a compound or a possessive.
`ARGS=--calibrate` compares the two rules over the book and lists the
hits that both flag, that only Vale flags, and that only the parse flags.

## `tip past-tense`

`tip past-tense` (`tools/past_tense.py`, 2026-10-19) enforces the style
rule that standing behavior takes the present tense. It reads the same
parse for a simple-past verb or a participle with a past auxiliary ("was
built", "had loaded"). The default rules, held to a baseline, are
`[PAST]`, the past verb of a main clause ("One design served three jobs
in this chapter"), and `[PAST-HEADING]`, a past verb in a heading ("What
Stayed Constant"), which the check reads from the document's own heading
lines. The first run found 1283 hits, nearly all in subordinate clauses
("the function the caller passed"), which refer back inside present
narration and are not the drift. `[PAST-SUB]` therefore prints only under
`ARGS=--survey`, for the activate pass, and is never baselined.
Since 2026-11-12 that list is not a list of keeps (Bruce on chapter
45's "From the value that `send()` delivered, the body chooses": "this
can be 'delivers'"; C63 in `bruce_edit_db.md`): a relative-clause past
in a sentence about standing behavior takes the present unless the
past alone orders the events ("resumes where it stopped") or points at
one run, and the activate pass tests each hit by substitution. The
second survey rule is `[PERFECT]` (2026-11-04, Bruce: "'has yielded'
can just be 'yields'"), a present perfect heading a time clause
("before the generator has yielded its last value", "when every
generator beneath it has finished"): the subordinator already orders
the events, so the repair is the simple present, and the keep is a
completed state the present loses ("after the previous lock holder
has written it"); 41 sites that day, C57 in `bruce_edit_db.md`. Skips
print nothing: a sentence with a year, a version number, or a PEP number
(a dated event), a sentence with a modal (would, could, might, should), a
verb inside double quotes, a `Hint:` or `Done when:` paragraph, the
text of a ladder's "Where to look" and "Done when" steps, a
main-clause past whose subject is "I" or "we", and an "If" or "When"
sentence with "were". The baseline holds the keeps: a narrated run, a
measurement, and history without a year.

The ladder skip dates from 2026-12-13. `tip steps` replaces the
`Hint:` and `Done when:` prefixes with `<summary>` lines, and
`parse_check.skipped()` tests for the prefix, so until that day the
skip matched in no laddered file and each criterion's "you wrote" went
into the baseline. `ladder_lines()` in `past_tense.py` skips the text
under `<summary>Where to look</summary>` and
`<summary>Done when</summary>`, up to the next `<details>`,
`</details>`, or `<summary>` line, and the check still reads the
"Solution" step. The change retired 39 keeps. Of the 27 in criteria,
17 were a past about the reader's finished work or its run ("you wrote
your prediction before running", "no calling code changed") and 10
were misreads (seven participles, two "found" in a quoted diagnostic,
one perfect). All 12 in hints were misreads: nine imperatives of
"put", "read", and "split", a participle, a section title, and a
plural present "read". A real past in a hint ("the chapter showed") is
skipped with them. `tip subject-gap`, `tip sentence-shapes`,
`tip passive`, and `tip expletives` call `skipped()` alone, so they
still read both steps of a ladder.

## `tip expletives`

`tip expletives` (`tools/expletives.py`, 2026-10-19) enforces the style
rule of no "there is" and no empty "it is" frame, from the same parse.
`[THERE]` is the existential "there" (a token with dep `expl` whose verb
has no subject of its own), including the negated "there is no X".
`[IT-IS]` is the extraposed "it is easy to add" or "it is true that"
frame. There is no cleft rule, because the parse cannot tell "it is X
that" from "it is a NOUN that" with an antecedent. Vale's write-good `ThereIs` rule matches "There is/are" by word
pattern; `ARGS=--calibrate` compares it with the `[THERE]` hits, lists the
ones that both flag, that only Vale flags, and that only the parse flags,
and runs the built-in examples. The baseline holds the keeps: a quotation
the quote count missed, and an `[IT-IS]` "it" with a real antecedent.

## `tip pointers`

`tip pointers` (`tools/pointer_words.py`, 2026-10-19) is a survey tool
that runs outside `tip prose`, reads the same parse, and keeps no
baseline. `[THIS]` is a sentence-opening demonstrative pronoun ("This is
the fast path"). `[IT]` is an opening "it" or "they" whose previous
sentence holds two or more nouns of the matching number (subjects,
objects, or complements), listed on the line as the candidates, or that
opens its paragraph. The calibration found it fires on the author's
rewrites about as often as on his originals ([THIS] 1 before-only, 0
both, 2 after-only; [IT] 1, 0, 1, of 72 pairs). The `antecedents` skill
reads its list per chapter (`tip pointers CH=NN`), and each hit is a
judgment that pass makes. `[SUB]` (2026-11-09) is a subordinator, a
demonstrative determiner, a code span, and a verb ("Before that
`send(2)` returns,", Bruce: "hard to parse"): the reader closes
"Before that" as a phrase and meets "`send(2)` returns" as a stray
clause, since a code span carries no article or capital to open a noun
phrase. The repair is "the", "its", or the noun ("the `next()` on the
answers"); the book-wide run that day found three beyond chapter 45's
and all four were rewritten, so there is no keep yet. A possessive
span counts too ("once this `Counter`'s owner stops"; the book has
no site of that form). A span followed by a noun ("this
`NotInteresting` failure") is quiet by design.

## `tip negatives`

`tip negatives` (`tools/negation_density.py`, 2026-10-19) is a second
survey tool outside `tip prose`, with no baseline.
It counts, per paragraph, the style rule's family of negatives: the
parse's `neg` dependency, no/none/nothing/never/without/unless, verbs
like omit, lack, and fail, un-/non- and -less words, with the
restrictive `only` shown apart.
A paragraph at three or more (`--threshold N`) prints as `[NEG n +k only]
word, word x2: text`, and a per-file table of negatives per 1000 words
and the line `N paragraphs at >= 3 in F files` follow;
`--top N` keeps the N densest paragraphs.
The `positive` skill reads it per chapter (`tip negatives CH=NN`), and a
listed paragraph is a candidate for that skill's test, not a fault.

## `tip stutter`

`tip stutter` (`tools/word_stutter.py`, 2026-11-07) is a third survey
tool outside `tip prose`, with no baseline and no parse. It lists a
prose word within three tokens of a code span holding the same
identifier (`[CODE!]` adjacent or one token away, `[CODE]` further: "The next `next()`",
"without a `return` returns `None`") and a stem repeated within three
tokens in one sentence (`[STEM~]` two inflections, "returns ...
returned"; `[STEM=]` one form, "the generator ... the generator").
Bruce flagged the shape in chapter 45 that day ("The next `next()`
links that frame back", now "Resuming the generator links", his
wording since 2026-11-15), and the book-wide sweep read 1,311
candidates in 93 files and
reworded 56, so a hit is a judgment, not a fault: the keeps are the
topic noun named again (his antecedents rule prefers it to a pronoun),
a deliberate parallel, a function whose name is the verb it performs
("`tg.cancel()` cancels every task"), a definition ("an empty set is
`set()`"), and a plural beside its singular. The `stutter` skill
(`.claude/skills/stutter/SKILL.md`) is the pass, the eleventh in
`super-prose`; it reads `tip stutter CH=NN` and rewords with words the
passage already has, never a synonym for a technical term.
`ARGS="--window 4"` widens the gap by one token, about a third more
candidates. A fifth label, `[MIXED]` (the same day), lists one
spelling used as a prose word and as a lowercase code span anywhere
in one paragraph, the chapter 45 `job` shape the window cannot see,
once per paragraph; Python keywords are skipped (`class` beside "the
class" is how the book talks), builtins a variable can shadow are
not. Its first survey read 177 and found five, each a verb beside a
variable of that spelling ("`announce()` calls every responder ...
`calls` shows that both assignments called"), so it is read in the
same keep-biased frame; `MIXED_NOTES` in the tool has the list.

## `tip reading-level`, `tip protected`, and `tip reading-pass-*`

`tip reading-level` (`tools/reading_level.py`, 2026-11-26) is a fourth
survey tool outside `tip prose`, with no baseline and no parse. Per
file and per `##` section it prints words, sentences, words per
sentence, syllables per word, and three grades (Flesch-Kincaid, SMOG,
Coleman-Liau), then the file's longest sentences. `DOCS=HighLevel.md`
reads any Markdown path, `ARGS="--target 8"` marks each row above a
grade, and `ARGS=--summary` prints one row per file, hardest first.
It reads the prose `tip stutter` reads, with link text counted, and
takes its sentences from `reflow_prose.split_sentences()`. A code span
counts as its identifiers (`StopIteration` is one word of five
syllables), and `ARGS="--code it"` counts each span as the word "it".
The gap between the two runs is the part of a grade that comes from
names: chapter 46 reads 8.3 with them and 6.9 without. Syllables come
from `HAND` in the tool, then `tools/data/syllable_overrides.txt`,
then a heuristic. The table holds the 453 book words where the
heuristic and the CMU Pronouncing Dictionary disagree, and
`ARGS="--calibrate --write"` updates it through
`tools/syllable_dict.py`, which runs in a throwaway `uv run
--no-project --with cmudict` environment, as the spaCy parser does.
That day the book read Flesch-Kincaid 8.3 over 94 files, from 6.9
(chapter 38) to 10.0 (chapters 25 and 33), and `HighLevel.md`, written
for grade 8, read 5.4. The formulas count sentence length and word
length, so a grade measures the sentences, not the ideas in them.
The first clarity passes driven by it ran on 2026-11-26 (chapter 46)
and 2026-11-28 (chapters 44, 45, and 47, one `prose-clarity-opus`
agent per chapter, with the brief and the scripts in
`build/reading-2026-11-28/`). A worklist is each section above grade
8 under `--code it`, plus each sentence of 30 words or more outside
those sections. Exercise statements, hints, and done-when criteria
stay as written, and so does a protected line: one that `git blame`
gives to a commit with no `Co-Authored-By` trailer dated 2026-09-01
or later (before September Bruce committed assisted work himself, so
a missing trailer says nothing there), or one that shares a run of
seven words with `bruce_edit_db.md`, a CLAUDE.md, or a skill. The
second pass read 41 long sentences and 12 sections and changed 21
passages, which Bruce read on the Reading-Level Rewrites page and
kept. Eight repairs ended a sentence at its claim (R72 in
`bruce_edit_db.md`), and five put a noun where a pronoun had two
candidates. Sections above grade 8 went from 12 of 75 to 10, so the
grade picks the places and the sentence test decides. A record
script proved the page complete: with whitespace collapsed, HEAD
plus the cards equals the working file. The book had 487 sentences
of 30 words or more at that point.
Since the same day two tasks build a pass's inputs. `tip
reading-level CH=NN ARGS=--worklist` prints the worklist, with the
long sentences it sets aside and the reason for each, and `tip
protected CH=NN` (`tools/protected_lines.py`) lists the protected
lines as `hand`, `approved`, or `recorded`.
`tools/data/approved_commits.txt` names session commits whose wording
Bruce approved card by card, and `tools/data/reading_level_brief.md`
is the brief each chapter's agent reads. The pass on chapters 25 and
33 that day, the two that graded highest, changed six passages, which
Bruce asked to have committed without a review page.
The pass then ran on the other 41 chapters (Bruce: "make the fixes
directly, do not ask me about them"), one `prose-clarity-opus` agent
per chapter, 20 at a time with each slot refilled as a report
arrived. It changed 136 passages in 38 chapters, 96 in chapters and
40 in Solutions files, and left chapters 05, 24, and 39 as they were.
96 repairs were a chain or a split (R72), 17 a pointer with two
candidates, and three chains hid a wrong claim that the split exposed
(chapter 14's `count_calls`, chapter 15's `queue.Empty`, chapter 30's
list of responders). Sections above grade 8 went from 153 to 137,
and the long sentences on those worklists from 266 to 192; the book
still reads 8.3. Each agent wrote its changes to a record, and
`check_changes.py` rebuilt the working file from HEAD plus the
record, so the session read 136 before-and-after pairs in place of 54
diffs. It reworded four of them and put one back, for the faults the
brief now lists as 5 to 8. The first is new: a split that promotes a
subordinate clause strands a pointer in the sentence after it, so
that sentence gets a reread. Two things to expect after such a pass.
A split re-keys every baselined keep in its sentence (20 overclaims
entries that day), which the scoped accepts take in after a read. An
edit can also turn a keep far from it into a survey hit: Solutions
34's new "The quotient rule produces" made "rule" a term head, and
`[HEAD]` then listed "The rule" two exercises earlier.
Since that evening the pass's driver is a tracked tool,
`tools/reading_pass.py`, with four tasks. `tip reading-pass-prep
CH="02-10" ARGS=--direct` writes each chapter's inputs and its prompt
into `build/reading-pass` (`DIR=` names another folder), and it skips
a chapter that has an open `edit-start-NN` tag. `tip
reading-pass-check` rebuilds each working file from HEAD plus its
`changesNN.json` and prints the before-and-after pairs;
`ARGS="--base REV"` checks a pass that is committed, and
`ARGS=--stats` prints the totals. `tip reading-pass-fix` applies the
session's repairs from `DIR/fixes.json` and keeps the records true.
`tip reading-pass-commit MODEL="..."` writes one commit message per
chapter, and `ARGS=--commit` commits. The notes each prompt carries,
by part and by chapter, are in `tools/data/reading_pass_notes.toml`.
An Opus agent built the tool from the five scratch scripts of that
day's pass (`build/reading-rest-2026-11-28/`, gitignored), and its
smoke test checked that pass's 41 records against `bafe6a3f`: 136
changes, every chapter OK. The four tasks are in
`verify_targets.EXCLUDED`, since each needs a pass in progress.

## `tip italics`

`tip italics` (`tools/italics.py`, 2026-10-23) lists italics that break
the introduce-once rule: `[EMPHASIS]` a span of function words ("*is*",
"defers *how*"), `[REPEAT]` a term italicized again in the same file,
and `[EARLIER]` a term italicized after the file's prose already used
it. Pattern names and capitalized titles are skipped. Run over the 15
chapters as they stood before that day's hand sweep (cd9c4045), it
flagged 32 of the 38 lines the sweep changed; a verb or adjective
stressed at its first use ("*suppresses*") is beyond it. The baseline
holds the judged keeps: a defining sentence for a term the earlier
prose used loosely, and a principle or pattern name (*Subtraction*,
*Reactor*) italic on every mention.

## `tip overclaims`

`tip overclaims` (`tools/overclaims.py`, 2026-10-26) lists a clause
that bounds a set with a count or an exclusivity word, `[BOUND]`: "one
restriction", "the only way", "a single X", "two jobs", "X alone", "no
other", "nothing else", "everything else", "the rest is", "all it
does". The test is whether you can point at the second member. If you
can, the bound is false and the sentence needs rewording. If you
cannot, the hit is a keep. The shape came from chapter 45, which said
"PEP 255's generator is a coroutine with one restriction" while the
same paragraph called the send channel "the other half". The sweep
that day (280ead51) had 49 Opus agents read the 1506 candidates and
reword 75; the second member was usually in the same section, a
paragraph away, or in the listing (`_make()` beside `_replace()`, the
`@cache` store as a third step), or a Python fact (`next(it,
default)`, `zip()` with any number of iterables). The baseline holds
the judged keeps: a count followed by a list of that length, an idiom
("one at a time"), a thesis sentence, an "X alone" whose contrast is
the claim, and a bound the next sentence qualifies. The agents' "unsure"
items, about 140 hits, were left NEW that day for a read. The session
decided them on 2026-10-29 (b1062506): 11 reworded where a second
member was in sight, and 129 kept in the baseline. A hit that is NEW
today is a sentence written or edited since.
Since 2026-11-07 `tip overclaims ARGS=--survey` adds `[LEAD]`, a
survey rule: a list lead-in whose last sentence bounds every item
with a universal ("Each approach gives up one side's loop:") above
an item holding an exemption word ("The list keeps both loops",
"still", "except", "unchanged"), the chapter 45 contradiction the
2026-11-06 super-prose pass found by hand and no tool had flagged.
Under an exercise's own lead-in only its nested items count. The
scan sees the shape and the reader judges the contradiction, so
`[LEAD]` keeps a baseline of its own,
`tools/data/overclaims_lead_baseline.txt`, apart from `[BOUND]`'s:
`--survey` prints the lead-ins not yet judged and ends on
`K survey, J judged`, and `ARGS=--survey-accept` adds them after a
read and drops stale entries, scoped by `CH=` like the other
accepts. The first run over the book had eight hits and no
contradiction, and all eight were judged that day. The list holds six
on 2026-11-30, so a chapter pass sees only a lead-in written since.

## Accepting hits into a baseline

`tip stranded-accept`, `tip possessives-accept`, `tip watch-words-accept`,
`tip internal-names-accept`, `tip positional-accept`,
`tip trailing-accept`, `tip subject-gap-accept`,
`tip sentence-shapes-accept`, `tip passive-accept`,
`tip past-tense-accept`, `tip expletives-accept`, `tip italics-accept`,
and `tip overclaims-accept` add the current
new hits to the baseline after a human read; `ARGS=--all`
lists every hit.
`CH=NN` scopes an accept the way it scopes the report (since
2026-10-23): it adds and drops entries for that chapter and its
Solutions file and leaves every other file's entries alone, so one
chapter's accept never takes in another chapter's unread hits.
Within a chapter, two options narrow a run to what was read (since
2026-11-16). `tip watch-words-accept CH=NN ARGS="--only could"` adds
and drops the entries of that flagged word and leaves every other
entry as it was, and `tip sentence-shapes-accept CH=NN ARGS="--rule
PRT"` does the same for one rule, as does `ARGS="--survey-accept
--rule HEAD"` for the survey list. Both options are repeatable, and
both narrow the report the same way, so `tip watch-words
ARGS="--only could"` lists one word's sites. A phrase takes quotes
inside the value, `ARGS='--only "has no"'`; `tip` keeps a quoted part
of any `NAME=value` as one word since that day. Twice that week a
script had to strip unread hits out of a baseline after an accept,
which is what the options replace.
`tip internal-names-accept` reads code, not prose, and takes no `CH=`.
A baseline entry is keyed by the sentence, so an edit to a line that
holds an accepted keep re-keys it: the check then prints the sentence
as `NEW` and the old wording as `stale`, with the flagged word itself
unchanged. After a sweep, read each such pair, confirm the flagged
word is untouched, and run the scoped `-accept`; a parallel agent
cannot do this, since every accept rewrites the shared baseline file,
so briefs tell agents to list the pair and the session accepts it
before the commit (2026-11-01).
The 2026-10-03 sweeps read every hit: 87 strandings fixed and 84
accepted, 610 watch words fixed and 220 accepted (a `want` with a
human subject, an arithmetic `even`, a `never` that is the claim, a
heading echoed in link text).
