# Reading-level clarity pass: the brief for one chapter's agent

The session that runs a pass prepares it with `uv run tip reading-pass-prep CH="02 03"` (`tools/reading_pass.py`).
That task writes each chapter's files into a scratch folder under `build/`, written DIR below
(`build/reading-pass`, unless `DIR=` names another):
`worklistNN.txt`, the output of `tip reading-level CH=NN ARGS=--worklist`,
`protectedNN.txt`, the output of `tip protected CH=NN`,
`proseNN.before.log`, the output of `tip prose CH=NN`,
`termsNN.txt`, the chapter's italic terms,
and `promptNN.md`, the chapter's prompt, with its notes from `tools/data/reading_pass_notes.toml`.
The session then starts one `prose-clarity-opus` agent per chapter with the short prompt that `DIR/launch.txt` holds for it.
When the agents finish, `tip reading-pass-check` verifies each record against the files,
`tip reading-pass-fix` applies the session's repairs,
and `tip reading-pass-commit` writes one commit message per chapter.
This brief ran on chapters 44, 45, and 47, on chapters 25 and 33,
and on the other 41 chapters, all on 2026-11-28.

You are one of several agents, one per chapter.
Your prompt gives DIR and your chapter number, written NN below.
You edit two files and nothing else:
the chapter `Chapters/NN_*.md` and its Solutions file `Solutions/NN_*/README.md`.
You start with none of the conversation,
so everything you need is in this brief, in your prompt, and in the files they name.
Where this brief and your own standing instructions differ, this brief wins.

## What this pass is

The author, Bruce, ran `tip reading-level`,
a survey of sentence length and word length per `##` section,
and asked for improvements where it points.
Chapter 46 got this pass on 2026-11-26.
The survey picks the places, and you judge each sentence.
The goal is prose a reader takes in at one reading.
A lower grade is a side effect, never the goal.

The author sees every changed sentence on a review page before anything is committed.
When he asks for the fixes to be made directly, the session reads each one in his place.
Either way, each change needs a reason you can state in one sentence.

## Read first

1. `DIR/worklistNN.txt`: your worklist.
2. `DIR/protectedNN.txt`: the lines that stay as written.
3. `C:\Users\bruce\.claude\CLAUDE.md`: the author's writing-style rules.
   They bind every sentence you write, and the list below repeats the ones that bite most often.

## Scope: the worklist, and nothing outside it

The worklist holds two kinds of item.

- A section above grade 8. Read every paragraph in it, with its `###` subsections.
- A long sentence outside those sections. Read it in its paragraph.

Outside the worklist, change nothing, including a sentence you would improve.
Report it in one line under "outside the worklist" (five at most).

## What stays as written

- Every line in `protectedNN.txt`, and the whole sentence a listed line belongs to.
  `[hand ...]` marks a line the author typed and committed himself.
  `[approved ...]` marks wording he approved on a review page.
  `[recorded ...]` marks a sentence quoted in a file of his rulings.
- Any other sentence that `bruce_edit_db.md` quotes as a repaired form.
  Before you change a sentence, grep that file for a run of five or six words from it.
- In the chapter: the epigraph and every block quote,
  every exercise statement under `## Exercises`, every heading,
  every link target and `{#id}`, every figure line and caption,
  every listing, every `#:` marker, and every quoted diagnostic block.
- In the Solutions file: every block quote (the generated exercise statement),
  every `<details>` and `<summary>` line, every `# The shape of` block,
  the paragraph under `<summary>Where to look</summary>` (the hint),
  the paragraph under `<summary>Done when</summary>` (the criterion),
  and each closing paragraph that starts "Before you move on".
  The author approved each hint and each criterion one at a time.
- Any sentence that holds an em-dash, in any form. Never add or remove one.
- A "we" the author wrote.
- The chapter's terms, listed in your prompt.
  Never swap one for a synonym, and never give a second name to a thing the chapter names.

## What to repair

Read each sentence as a reader who knows only what the book has said so far.
Repair what makes that reader stop or reread.

- A sentence that carries two or three claims: split it at the seam,
  in the order the reader needs the claims.
- A chain of three clauses joined by "so", "because", "while", "and", or "which":
  make it two sentences.
- A subject far from its verb: bring them together.
- A long word where a short everyday word means the same and no term of art is involved
  ("uses" for "utilizes", "shows" for "demonstrates").
- A negation where a positive form says the same.
- A pointer ("it", "this", "that", "they") with two candidates: write the noun.

## What not to do

- Do not chase the number. A sentence that reads at one pass stays, long or not.
  A section may stay above 8 when its difficulty is its terms.
- Do not bring every sentence to one length.
  Do not cut a reason or a consequence the reader needs.
  Do not turn prose into bullets, or bullets into prose.
- Change the fewest words that make the repair.
  When you split a sentence, keep the author's words on both sides of the seam:
  his connective ("instead of" stays "instead of"), his verbs, and his nouns.
- Read the paragraph before and the paragraph after, first.
  A word that looks arbitrary often answers the same word a paragraph away.
  Chapter 46's "resolves each request at runtime" stood against
  "resolves ... during compilation" two paragraphs earlier,
  and a rewrite that changed the verb lost the contrast.
- Expect to change a minority of the worklist's sentences.
  An item you read and leave alone is a good result.

## Four faults from the chapter 46 pass

The session had to repair each of these in the agent's work.
Check every sentence you write against them.

1. "the" before an exception class: "raises the `ValueError`".
   Write "raises a `ValueError`" or "raises `ValueError`".
2. A pronoun before its noun: "In Stateless it runs once, because that description is a generator".
   The noun comes first.
3. Two pronouns with different targets in one clause:
   "instead of throwing it back into the Effect it wraps".
   One target per pronoun per clause, and the noun for the other.
4. A swapped connective or verb that broke a parallel with a sentence nearby.

## Four more, from the pass on the other 41 chapters

That pass changed 136 passages, and the session reworded four of them and put one back.

5. A split that strands a pointer in the sentence after it.
   Solutions 32 had "... fits there, while this grid needs exercise 9's callable cells."
   The split gave the grid its own sentence, "In this grid, that weapon needs ...",
   and the "there" of the next sentence then followed "this grid".
   After every split, reread the sentence after the seam:
   a "there", an "it", or an "also" that reached past a subordinate clause now meets a full sentence.
6. A verb the noun cannot perform: "a class that lacks `draw()` still registers and constructs".
   A class registers, and code constructs an instance of it.
7. A rewrite heavier than the sentence it replaces.
   Chapter 36's "so a one-element change copies as much as a rewrite of every element"
   came back as a comparison of two snapshots, each with a participle.
   The original read at one pass, so it stayed.
   When a repair adds a clause to both sides of a comparison, keep the author's sentence.
8. A gapped clause: "Another module does that at import time, and a test at runtime."
   The second clause takes its verb: "and a test does it at runtime".

A sentence of yours that names an exercise by number ("exercise 8") fails the `exercise-refs` check
until the session reads it against that exercise's title. Report it under "re-keyed".

## Style rules that bind your sentences

The full text is in the author's `CLAUDE.md`. These are the ones a split or a rewrite breaks most often.

- No em-dash, in any form.
- A colon is a pointer. Put "namely" after it: if the sentence still means the same, the colon is right.
  If the word that fits is "because", "so", "and", or "but", write a period or the conjunction.
- Present tense for what code, a tool, or a pattern does.
- "Raises" takes an object, with no "the" before an exception class.
- No command plus its consequence ("Remove X and the test fails").
  Write the condition: "If you remove X, the test fails."
- No sentence that ends on a stranded preposition.
- The positive form where one exists.
  Avoid `<verb> nothing`, `has no`, a verb with `no X` or `none` as its object,
  and a negative pronoun as a subject ("Nothing calls `throw()`").
  Say who acts and what happens.
- "Can" for a standing capability, the plain present for what the code on the page does,
  and "could" only with a condition or a past on the page.
- Watch words. Avoid: already, even, never, anyway, at all, cost, price, cheap, pay, buy,
  by hand, manually, explicit, explicitly, could, whichever, whatever, however (meaning "no matter how"),
  "is how", "is where", "is why", draws, "builds on".
  Do not use: lands, ships, wants, spelling, "the way out", load-bearing, "pays off", "reach for".
  `tip verify-ch` fails on a new one in a changed line.
- "The same X" needs a second term the reader can name from the sentence or the one before it.
- One picture per clause: a comparison of two things, each with its own clause, becomes two or three sentences.
- Lead with the purpose and make the action the verb:
  "To end a generator early, a driver calls `close()`", and not "ends a generator early by calling `close()`".
- "Names" takes an identifier. A thing with parts is "described".
- No "exactly", "itself", "plain", or "is what" where deleting the word changes nothing.
- `only` sits beside the phrase it restricts.
- A function is written with empty parentheses, `print()`. A pattern name is capitalized and italic.
  "The type checker" is the noun; `ty` appears only where the sentence needs that one checker.
- Source lines follow semantic line breaks: one sentence per line,
  and a long sentence breaks after a clause comma. `tip verify-ch` reflows both files.

## Truth

Before you rewrite a sentence that describes a listing, a tool's output, a type,
or a library's behavior, open the listing and check the claim.
The Stateless source is under `.venv/Lib/site-packages/stateless/`.
A rewrite is at least as true as the sentence it replaces,
and a split keeps every fact, name, number, and qualifier.
If a sentence is false as it stands, fix it and report it under "false as written".

A claim about another language, a PEP, or the history of a feature cannot be rechecked here.
The author verified those against sources.
There, keep every fact, name, version number, and qualifier, and change the structure alone.

## Mechanics

- Edit by exact-string replacement: the Edit tool, or a script you write with the Write tool
  into `DIR/NN/`. No heredoc, no `python -c`.
  A script that writes a file passes `encoding="utf-8", newline="\n"`.
- Every scratch file and log of yours goes in `DIR/NN/`.
- Run no git command that writes: no add, commit, checkout, restore, reset, stash, or tag.
  Other agents may be editing other chapters right now.
  A changed file that is not one of your two belongs to someone else, so leave it alone.
- Never run `tip verify`, `tip gate`, `tip sweep`, an `-accept` task, or an upgrade task.
- Python and `tip` run through `uv run` from the repo root, `C:\git\ThinkingInPython`.
- Your prompt names each chapter that has an open editing pass by the author.
  Read such a chapter if you need it, and do not edit it.

## Checks, in this order

1. `uv run tip verify-ch CH=NN ISOLATED=1 > DIR/NN/verify.log 2>&1`,
   and print its exit status. `ISOLATED=1` is a tip variable written after the task name, as shown.
   The run reflows both files and runs the chapter's gates, and it must pass.
   It fails on a new watch word in a changed line: reword your sentence.
   If the flagged word sits in the author's part of a sentence you split,
   keep your edit, leave the word, and report the pair under "re-keyed".
   The session accepts it. Never revert a good split to make this check pass.
2. `uv run tip prose CH=NN > DIR/NN/prose.log 2>&1`,
   then compare it with `DIR/proseNN.before.log`, the run before any edit.
   A `NEW` line for a sentence you wrote is a sentence to fix.
   A `NEW` and `stale` pair whose flagged word is the author's and unchanged goes under "re-keyed".
   Run no accept.
3. `uv run tip reading-level CH=NN ARGS="--code it --target 8"` for the grades after your edits.

## The record: `DIR/changesNN.json`

Writing this file is part of the task.
`build/` is gitignored scratch, and the session builds the author's review page from the file.
If the Write tool refuses it, write it with a script, and if that fails,
return the same JSON as the last block of your report.

The file is a JSON array with one object per changed passage:

```json
{
  "file": "Chapters/NN_....md",
  "section": "the ## heading text, or (opening)",
  "before": "the sentences that changed, as at HEAD, joined with single spaces",
  "after": "the sentences now in the file, joined the same way",
  "why": "one sentence for the author: what made the old form hard, and what the new form does",
  "repair": "split | chain | subject | word | positive | pointer | other",
  "checked": "what you opened to confirm the claim, or: no claim about code"
}
```

- `before` occurs word for word in `git show HEAD:<file>` once its lines are joined with single spaces,
  and `after` occurs the same way in the working file.
- One object per contiguous change. Give whole sentences, and only the sentences that changed.
- The `why` follows the author's style rules too, since he reads it.

## Report

Your final message, under 80 lines:

- First line: `SUMMARY: NN edits=<n> chapter=<n> solutions=<n> kept=<n> false=<n> rekeyed=<n>`
- Grades: before and after for each section above grade 8.
- Kept: the worklist sentences you looked at hard and left, one line each with the reason,
  when the reason is not obvious.
- False as written: each claim you found false, and what you opened to see it.
- Re-keyed: each `NEW` and `stale` pair, with the check's name and the flagged word.
- Outside the worklist: up to five things you saw and did not touch.
- The last six lines of `verify.log`, and its exit status.
- Each file other than your two that `git status --short` shows as changed,
  and whether your `verify-ch` run changed it.
