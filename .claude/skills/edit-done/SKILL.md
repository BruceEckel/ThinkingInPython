---
name: edit-done
description: Close an editing pass opened by `/edit-start`. Diffs the chapter from its `edit-start-NN` tag to the working tree, runs `/bruce-edit-capture` over that diff, runs the verify loop, lists new positional pointers, commits what it changes, then deletes the tag. Use when Bruce says he is done, finished, or through editing a chapter. The argument names the chapter by number or name; with no argument, the single open tag is used.
---

# Closing an editing pass on a chapter

`/edit-start` placed a tag `edit-start-NN` where Bruce began editing.
Everything from that tag to the working tree is his pass:
the commits he made along the way and whatever is still uncommitted.
This skill turns that pass into editing practice, checks that the
chapter still builds, and removes the tag.

## Step 1: find the pass

```
git tag -l 'edit-start-*'
```

- An argument names the chapter: use `edit-start-NN`. If it does not
  exist, look for the chapter's last capture before stopping:
  `git log -5 --format='%h %ad %s' -- bruce_edit_db.md`, and the
  store's newest sightings, name it. When captures ran on this
  chapter, the pass is real and was captured as it went (see "A pass
  captured as it went" below): close it from the last capture commit,
  using that commit wherever these steps say `edit-start-NN`, skip
  Step 5, and say in the report that no tag existed. When no capture
  names the chapter, stop and say the pass was never opened, and offer
  `/bruce-edit-capture NN` on his recent commits instead.
- No argument and one tag: use it, and say which chapter it is.
- No argument and several tags: ask which chapter, listing them.
- No tag at all: say so and stop.

Resolve the chapter files as `/edit-start` does:
`Chapters/NN_*.md` and, if present, `Solutions/NN_*/README.md`.

## Step 2: establish the diff

One diff covers the whole pass, committed and not:

```
git diff --word-diff=porcelain --ignore-all-space edit-start-NN -- Chapters/NN_*.md Solutions/NN_*/README.md
```

That diff is the pass, whoever made each change: Bruce's editor
edits, chapter editor rounds, and my rewrites count alike, since a pass
is judged by whether the chapter got better (Bruce, 2026-09-28). The
word diff already drops what is not an edit (a reflow's rewrapped
lines), and the capture skill sets aside code and `#:` markers.

If the diff is empty, say so, delete the tag (Step 5), and stop.

## Step 3: capture

Invoke the `bruce-edit-capture` skill with the range
`edit-start-NN..HEAD` and tell it that the working tree is part of the
pass, so it uses the diff from Step 2 rather than `HEAD` alone.
That skill owns the rest of this step: it classifies the edits,
proposes at most eight entries, and writes `bruce_edit_db.md` only after
Bruce approves. Do not shortcut its report.

## Step 3b: search the book for the same faults

Bruce approves fault lines on a page, not in the transcript
(`fault_review.html` beside this file; `tools/fault_review.py`'s
docstring has the mechanics). While the tag still exists:

1. Run `tip edit-patterns ARGS=--dry-run`. It lists every sentence
   the pass rewrote, from one before/after diff, and records each pair in
   `tools/data/edit_pairs.json`. Two filters keep the list to real
   sentence edits. It drops each rewrite below the 0.6 similarity floor
   and prints the count (`ARGS="--min-similarity 0.5"` lowers the floor
   for one run). It also collapses each rename, a word that the pass
   replaced by another in three or more sentences, and prints
   `rename: "row" -> "rule" in 7 sentences`. Chapter 31's pass made 185
   pairs before the filters: 128 at 0.3 to 0.5 were spurious, and eleven
   of the real ones were one word moving. A seed repeats the same
   filters.
2. For each edit the capture step judged generalizable, propose a
   one-line fault: what the before-sentence got wrong, stated so it
   picks out that fault and not a shared word or shared punctuation
   ("Metadiscourse: a clause announces what the text itself is doing",
   not "ends in a colon"). Name what the edit changed, not a nearby
   property: chapter 30's "generated" line first said "in a passage
   that does not name the mechanism" when Bruce's own sentence named
   it. Propose a line for every pair. For an edit you judge local
   (an exercise renumbering, a fact correction), give
   `{"fault": "...", "local": true}`, with the reason it is local as
   the `fault`. The seed applies that judgment: it makes no card, marks
   the pair local, and the page shows the local edits in one collapsed
   row with a Disagree button on each, so Bruce pulls one back only
   when he disagrees. Every other pair becomes a card, and a card with
   no line cannot be approved (on chapter 30's first page the four
   left blank read as broken). Write the proposals to
   `build/fault_review/proposals.json` as a JSON object from pair key
   to fault line (or that object).
   The capture step's rule proposals (at most eight) go on the same
   page, not in the transcript (since 2026-10-11, at Bruce's request).
   Write them to `build/fault_review/rules.json` as a JSON list of
   objects with the fields `label` ("P1"), `kind` ("Promotion",
   "Widening", "New candidate", or "New candidate, additive"),
   `title`, `rule`, `test`, `keep`, `home`, and `evidence`. An
   evidence item has a `where` and either `before` and `after` (a
   sentence pair) or `text` (a description).
3. Run `uv run python -m tools.fault_review seed --since
   edit-start-NN --proposals build/fault_review/proposals.json
   --rules build/fault_review/rules.json`. It prints the dropped and
   renamed counts, then `N cards, M local edits applied, K rule
   proposals`. The page holds the generalizable cards and the
   proposals, a header line with the floor and the renames, and the
   one row of local edits.
4. Copy `.claude/skills/edit-done/fault_review.html` to
   `build/fault_review/fault_review_NN.html` and publish the copy, with
   no `url`, `capabilities: {"db": {}}`, and icon `edit`. Each pass
   gets its own page and database this way; republishing a path a
   session already published would update that earlier page instead.
   Load each `build/fault_review/batch*.json` with one `ArtifactData`
   `batch`, give Bruce the link, and wait for him to say he is done.
5. Read the cards back with `ArtifactData` `list` on `cards`,
   `query.limit` 1000, `out_dir` `build/fault_review/read`, then run
   `uv run python -m tools.fault_review apply
   build/fault_review/read/cards --rules-dir
   build/fault_review/read/proposals`. It writes each approved line
   (edited or not) into `edit_pairs.json`, clears the ones marked
   Local edit, and lists the undecided. A card that Bruce made with
   Disagree is read like any other; its decision replaces the
   session's local mark.
   Read the rule proposals back the same way, with `ArtifactData`
   `list` on `proposals` and the same `out_dir`. The command prints
   one line per proposal with Bruce's decision and note. It never
   writes `bruce_edit_db.md`. Write that file yourself from the
   printed decisions: an approval as proposed, a narrowing as
   narrowed in his note, and a rejection to Retired with his note as
   the reason.
6. Run `tip edit-patterns` (needs `TYPESAFE_API_KEY`; about five
   minutes). A plain run diffs from the tag, so when the capture read
   a later range (a capture already ran mid-pass, as chapter 30's did
   on 2026-09-27), the tag diff records a pile of unmatched pairs
   marked "needs fault" and searches none of the approved ones; run
   `tip edit-patterns ARGS="--pair KEY --pair KEY ..."` with the
   approved pairs' keys instead, and drop any "needs fault" pairs a
   plain run added. Report each searched pair's hit count and its strongest
   few hits from `build/edit_patterns.md`, and each `unclear` pair,
   whose fault line needs rewording before it can be searched. The
   hits are a worklist for Bruce; do not apply them. A long list is
   itself a review batch: offer a fix-triage page
   (`fix_triage.html` beside this file, `tools/fix_triage.py`, whose
   docstring has the steps). The session proposes a rewrite, a
   deletion, or "not this fault" for each hit (parallel agents, one per
   run of chapters, worked for 197 hits), Bruce decides on the page,
   and `fix_triage apply` edits the chapters; run `tip verify-ch` for
   each chapter it touched and commit per chapter.
   Tell the proposing agents what Bruce decided on the first page
   (2026-09-27, the metadiscourse fault): he cut 85 of the 132
   sentences the agents had marked "not this fault" and treated 175 of
   183 hits as real. So for metadiscourse, a chapter or section
   roadmap ("This chapter covers...", "The rest of this chapter..."),
   a sentence that only introduces the listing below it (his rule R7),
   and a "the next section..." pointer are the fault, and the usual
   fix is the cut: propose `{"delete": true}`, not `not_fault`, unless
   the sentence carries a fact nothing else states. Two cases still
   need a rewrite, not a cut: a sentence in a chapter's opening
   blockquote, whose epigraph gate needs two to four lines, and a
   sentence that is the only lead-in to a bulleted list or a table.
   Proposing agents are cautious by default; "when unsure, prefer
   not_fault" was the wrong instruction for this fault.
   The second page (2026-10-11, the chapter 30 round: 117 hits across
   18 faults) settled it for every fault: of the 41 cards the agents
   marked "not this fault", he deleted 13 and skipped 28 and kept
   none as a non-fault, and he applied 72 of the 74 proposed rewrites
   unchanged. So a proposing agent never marks `not_fault`: it
   proposes a rewrite or a deletion for every hit and puts its doubt
   in the note, and a brief that says "expect many `not_fault`" for
   a fault is wrong. Skip, a sentence that has the fault and stays,
   is his call alone. After `apply`, read the sentence after each
   deletion: seven of the 16 lost their antecedent ("In that case",
   "that assignment", "For example"), and those seams are repaired
   in the chapter's commit, not put back on the page.
   The third page (2026-10-12, the narrowed signature-paraphrase
   fault, 25 hits at 0.70 to 0.85) went the same way: he applied all
   25 and edited two, so a hit below 0.8 is as real as one above it,
   and a pair's `floor` is raised only when a page shows the lower
   band skipped.
   A pair marked `"direct": true` in `edit_pairs.json` (set, with a
   `direct_basis`, after a page where Bruce applied the proposals
   wholesale) skips the page. Run `export`, have the agents write
   `proposals.json` as usual, then run
   `uv run python -m tools.fix_triage direct --commit --trailer
   "Co-Authored-By: ..."` with the session's attribution line. It
   gates each chapter with `tip verify-ch` and commits one chapter
   per commit. Read the deletions it lists, repair any seam
   yourself, and report the commits so Bruce reviews the diff.

## A pass captured as it went

Since 2026-11-16 this is how every pass arrives here: Bruce's
standing instruction is that each edit he makes or asks for is
learned from in the same turn (the `super-prose` skill, "Every edit
feeds this skill"), so the store and the skills already hold the
lessons of the flagged sentences, and the close reads the edits in
between.

Chapter 45's pass (2026-10-21 to 2026-11-15, 499 commits) had no tag
at its close and no fault-review page. Each commit that repaired a
flagged sentence wrote its own store entry, with a grep of both trees
for the shape's other sites, and periodic captures read the commits
in between (`74b9165d` is one). For such a pass Steps 3 and 3b become:

1. The range is the last capture commit to `HEAD`. Read each commit's
   message and word diff; the messages carry the reasons.
2. Bruce's own words are in the session transcripts,
   `~/.claude/projects/C--git-ThinkingInPython/*.jsonl`. His typed
   messages (entries with `"type":"user"` and `"promptSource":"typed"`)
   give the quote for each sighting, and a new wording that appears in
   no `Edit` call's `new_string` is his hand. Quote him from there;
   never infer provenance from a commit message alone.
3. Write the store directly: sightings, new candidates, and a
   `**Promotion.** Proposed` line on a candidate that gains a second
   chapter. Promotions stay proposed for Bruce's call.
4. File each lesson in its `Home` the same day: the skill's Accrued
   section and the matching pass in `super-prose`. Check that a
   `Home` the store names holds the entry; C50's did not until
   this close.
5. For each new candidate, grep both trees for the shape, apply the
   sibling sites in the chapter being closed, and record the count in
   the entry's Scale line. No pairs go into `edit_pairs.json` and
   `tip edit-patterns` does not run.

## Step 4: verify and commit

Bruce's edits can leave a stale `#:` marker, a paragraph that needs
reflow, or a listing that no longer checks. Run the chapter-scoped
loop, which is the same fixers and gates as `tip verify` narrowed to
this chapter and its Solutions file, in a few seconds:

```
tip verify-ch CH=NN
```

Use the whole-book loop instead, `tip verify`, when the pass reached
outside the chapter. Two signs, both read from the diff in Step 2 with
its path filter removed (`git diff --stat edit-start-NN`): a changed
file under `Chapters/` or `Solutions/` that is not this chapter's, or
a change inside this chapter that other chapters depend on, such as a
renamed listing, a heading another chapter links to, or a `utils/`
helper. `verify-ch` says so itself when it fails, and it never writes
the gate stamp.

Then read `git diff --stat`. If the loop changed files (a reflow, a
marker refresh, a synced `Examples/` copy), commit them together with
any of Bruce's uncommitted edits to the same files, in one commit,
with the attribution trailer. His uncommitted edits are not split out
or flagged; project memory `bruces-working-tree-edits-commit-together`
records that decision. Never push.

A failure `verify` cannot self-heal (a listing that no longer runs, a
marker the prose contradicts) is reported with its output, and the fix
is proposed, not applied, unless Bruce asks. His edits are the
authority on what the chapter should say.

## Step 4b: positional pointers

Prose that walks a listing points at a line with a `[n]` tag, never with
a position or an ordinal ("the first `announce()`", "the last four
lines", "the `for` loop" when the listing has two). `tip positional`
(`tools/positional_refs.py`, report-only, never in a gate) lists the new
hits, so a pointer Bruce or I wrote during the pass is caught here,
before the pass closes. The `tip positional` section of
`tools/PROSE_CHECKS.md` describes the shapes it lists and its judged
keeps. Run it after the verify loop and read the lines
for this chapter and its Solutions file:

```
tip positional
```

For each NEW hit in those two files: if the sentence points at a line of
the listing above it, replace the pointer with the construct itself when
the listing has one of it (`announce(30.0)` for "the second
`announce()`"), or add a `# [n]` tag to the code line and cite it as
`` `[n]` `` for an ordered walk (the "Listing tags" section of `CLAUDE.md`
has the rules and `tip listing-tags` gates them). If the ordinal names
something other than a line (an argument, a version, a runtime call,
output, data), it is a false positive: `tip positional-accept` adds the
current new hits to the baseline, so run it only after every real hit is
fixed and the remaining ones have been read. The fixes join the Step 4
commit, so rerun `tip verify-ch CH=NN` after them. The 2026-10-07 review
of chapter 30 found six such pointers written during its pass, which is
why this step exists.

## Step 5: delete the tag

Only after the capture round is complete (the store written, or Bruce
has said there is nothing to keep) and the verify result is reported:

```
git tag -d edit-start-NN
```

If Bruce wants to keep editing after all, leave the tag and say so;
the next `/edit-done` will start from the same place.

## Step 6: report

- the pass: chapter, number of commits, whether the tree was dirty;
- the capture's counts and what was written to `bruce_edit_db.md`;
- the verify result and the commit made, if any;
- the positional hits: how many were fixed and how many accepted;
- that the tag is gone, or why it stayed.
