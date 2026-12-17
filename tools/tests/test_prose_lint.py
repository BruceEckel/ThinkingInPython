"""Tests for tools/prose_lint.py, mostly the quoted-literal exception.

The other checks are single regexes; QUOTE-PUNCT is the one that has
to tell quoted prose from a quoted literal, so it carries the cases.
"""

import pytest

from tools.prose_lint import lint_text


def codes(text: str) -> list[str]:
    return [code for _, _, code, _ in lint_text(text)]


# ── QUOTE-PUNCT: quoted prose keeps the mark inside ───────────────────────────

def test_comma_after_quoted_prose_is_reported() -> None:
    assert codes('He called it "a shape of solution", and moved on.') == [
        "QUOTE-PUNCT"]

def test_period_after_quoted_prose_is_reported() -> None:
    assert codes('The docs call this "structural pattern matching".') == [
        "QUOTE-PUNCT"]

def test_mark_inside_a_quotation_is_clean() -> None:
    assert codes('The rule is "ask forgiveness, not permission," in short.') \
        == []


# ── QUOTE-PUNCT: a quoted literal keeps the mark outside ──────────────────────

def test_single_token_quote_named_in_a_code_span_is_a_literal() -> None:
    assert codes('`pytest -k overdraft` runs names that contain "overdraft", '
                 'and no others.') == []

def test_single_token_quote_with_no_code_span_is_prose() -> None:
    text = 'When you have "this", and you need "that", it applies.'
    assert codes(text) == ["QUOTE-PUNCT", "QUOTE-PUNCT"]
    text = 'nothing distinguishes "deliberately empty" from "forgotten".'
    assert codes(text) == ["QUOTE-PUNCT"]

def test_single_token_quote_needs_the_span_on_its_own_line() -> None:
    text = 'A `label` is set.\nThe display reads "label", then clears.'
    assert codes(text) == ["QUOTE-PUNCT"]

def test_quote_holding_a_code_span_is_a_literal() -> None:
    assert codes('It needs a name for "callable, plus `undo()`".') == []

def test_multi_word_quote_without_code_is_still_prose() -> None:
    assert codes('A traceback labeled "Exception ignored", but nothing more.') \
        == ["QUOTE-PUNCT"]

def test_literal_exception_does_not_leak_to_the_next_quote() -> None:
    text = 'Given `-k this` and "this", the docs say "a shape of solution".'
    assert codes(text) == ["QUOTE-PUNCT"]

def test_unpaired_quote_falls_back_to_reporting() -> None:
    # An odd number of quotes leaves the last one unpaired and shifts the
    # pairing, so no quote can be shown to be a literal. The check reports
    # instead of skipping: a false positive is visible, a miss is not.
    assert codes('The 12" ruler, and "a shape of solution".') == [
        "QUOTE-PUNCT"]


# ── HTML comments ─────────────────────────────────────────────────────────────

def test_comment_continuation_line_is_not_prose() -> None:
    assert codes("<!-- TODO: this line has  two spaces\n"
                 "and this  one does too. -->\n") == []

def test_prose_after_a_closed_comment_is_still_checked() -> None:
    assert codes("<!-- a note -->\nOne  two.\n") == ["MULTI-SPACE"]


# ── the checks that do not depend on quoting ──────────────────────────────────

def test_double_space_between_words() -> None:
    assert codes("One  two.") == ["MULTI-SPACE"]

def test_space_before_punctuation() -> None:
    assert codes("One , two.") == ["SPACE-BEFORE"]

def test_ellipsis_is_not_a_misplaced_period() -> None:
    assert codes("It works ... or so it seems.") == []

def test_code_span_is_skipped() -> None:
    assert codes('Write `x = "a".` and move on.') == []


# ── SET-FIX: "fix" meaning "set" reads as "repair" ────────────────────────────

SET_SENSE = [
    'Constructing `Box("gift")` fixes `T` to `str` for that instance.',
    "`membership.py` fixes `target` at the worst case.",
    "`Iterator` fixes the `ReturnType` at `None`.",
    "A *Template Method* fixes the sequence.",
    "It fixes the flow and leaves the steps open.",
    "The formula fixes its shape.",
    "Creating the thread fixes its maximum size.",
    "The type code fixes one type for every element.",
    "Its type parameter fixes the type of each notification.",
    "Fixing the third argument meant more work.",
    "Partial application fixes some of a function's arguments.",
    "A factory that fixes one argument returns a function.",
    "`percent` fixes the bounds and leaves the middle open.",
    "The call fixes the moment of collection.",
    "Because `gather()` fixes its argument list then.",
    "It lets you fix a later positional argument.",
]

REPAIR_SENSE = [
    "Fix the algorithm and the data structures.",
    "Step 4, fixing the algorithm, is usually the biggest win.",
    "Then fix the class so the shared counter moves.",
    "Fix the loop three ways.",
    "Fix the caller two ways.",
    "The weak reference fixes the leak.",
    "A `__post_init__()` fixes that.",
    "One change fixes both problems at once.",
    "Then fix `flatten()` so a `str` yields as one item.",
    "Then fix `WhatIUse2.op()` without restoring the `/`.",
    "It reads a fixed-length record.",
    "A machine has a fixed set of states.",
    "## Rows to a Fixed Point",
    "The fix is a lock.",
    "Two fixes for a spent generator.",
    "Three fixes for late binding.",
]

@pytest.mark.parametrize("text", SET_SENSE)
def test_set_sense_is_reported(text: str) -> None:
    assert codes(text).count("SET-FIX") == 1

@pytest.mark.parametrize("text", REPAIR_SENSE)
def test_repair_sense_and_adjective_are_clean(text: str) -> None:
    assert "SET-FIX" not in codes(text)

def test_set_fix_column_points_at_the_verb() -> None:
    [(_, col, _, _)] = lint_text("- It fixes the sequence.")
    assert col == len("- It ") + 1

def test_set_fix_in_a_fenced_block_is_skipped() -> None:
    text = "```python\n# This fixes the type of `x` to `int`.\n```\n"
    assert codes(text) == []


# ── BARE-RAISE: "raises" takes an object ──────────────────────────────────────

BARE_RAISE = [
    "A `NonZero` raises in `__post_init__()`, before the value reaches it.",
    "The function returns or raises.",
    "It raises instead.",
    "`slope()` raises when `run` is zero.",
    "The call raises, and the caller catches.",
    "Python raises on the next line.",
    "- `check()` raises instead of returning.",
]

OBJECT_PRESENT = [
    "It raises a `TypeError`.",
    "`slope()` raises `ZeroDivisionError` when `run` is zero.",
    "The constructor raises an exception on a bad value.",
    "Add a line that tries `t[0] = 1` and catch the exception it raises.",
    "Catch the `TypeError` that assigning to one of its entries raises.",
    "It prints the exception that call raises.",
    "Predict what a call raises before running it.",
    "One whose `step()` raises an exception the base does not raise, and one",
    "Nothing reports an exception the orphan raises.",
    "`run()` raises the same `KeyError` a missing key raises.",
    "The base class is the one type that covers whatever those functions raise.",
    "Catching by hand covers the exceptions you know a callee can raise.",
    "Both channels are empty, with no failure for `f()` to raise.",
    "`lift` lifts what ordinary code raises, and `catch` takes errors out.",
    "Not exceptions the body raises, so a failure goes past it untouched.",
    "The same error `f()` raises in `g()`: a mismatch.",
    "The loop stops with an `Overrun`, which `drive()` raises when the call returns.",
    "So its code cannot list the exceptions they raise.",
    "Reread the problems the runtime sections raise after that section.",
    "The total is the `value` of the `StopIteration` that `next()` raises.",
    "Catch the `SyntaxError` the final lookup raises",
    "She got a raise.",
    "The `raise` statement rethrows it.",
    "Code is raised to the handler.",
]

@pytest.mark.parametrize("text", BARE_RAISE)
def test_bare_raise_is_reported(text: str) -> None:
    assert codes(text).count("BARE-RAISE") == 1

@pytest.mark.parametrize("text", OBJECT_PRESENT)
def test_raise_with_an_object_is_clean(text: str) -> None:
    assert "BARE-RAISE" not in codes(text)

def test_bare_raise_column_points_at_the_verb() -> None:
    [(_, col, _, _)] = lint_text("- It raises instead.")
    assert col == len("- It ") + 1

def test_bare_raise_in_a_fenced_block_is_skipped() -> None:
    assert codes("```python\n# This raises instead.\n```\n") == []


# ── RAISE-THE: no "the" before an exception class (R46) ───────────────────────

RAISE_THE = [
    "Its `yield` raises the `ValueError` instead of returning a value.",
    '`g.throw(ValueError("bad input"))` raises the `ValueError` at '
    '`yield "ready"`.',
    "the last attempt raises the `TypeError` to the caller.",
    "Hashing the `Recipe` hashes the `steps` list, which raises the "
    "`TypeError`.",
    "Raise the `KeyError` yourself.",
    "The driver then re-raises the `Failed`.",
    "A later call raised the `StopIteration` again.",
]

RAISE_THE_CLEAN = [
    "It raises a `TypeError`.",
    "Python raises `StopIteration` on the generator's behalf.",
    "`run()` raises the same `KeyError` a missing key raises.",
    "The constructor raises the exception it was given.",
    'It raises the `Failed("card declined")` instance.',
    "The `raise` statement rethrows it.",
    "the `TypeError` the earlier run raised",
    "Catch the `TypeError` that assigning raises.",
]

@pytest.mark.parametrize("text", RAISE_THE)
def test_raise_the_class_is_reported(text: str) -> None:
    assert codes(text).count("RAISE-THE") == 1

@pytest.mark.parametrize("text", RAISE_THE_CLEAN)
def test_raise_without_the_before_a_class_is_clean(text: str) -> None:
    assert "RAISE-THE" not in codes(text)

def test_raise_the_column_points_at_the_verb() -> None:
    [(_, col, code, _)] = lint_text("- It raises the `TypeError`.")
    assert code == "RAISE-THE"
    assert col == len("- It ") + 1

def test_raise_the_in_a_fenced_block_is_skipped() -> None:
    text = "```python\n# This raises the `TypeError`.\n```\n"
    assert codes(text) == []


# ── GENERATOR-FN: "generator" means the iterator ──────────────────────────────

GENERATOR_FN = [
    "`walk()` is a generator, so traversing a composite is lazy.",
    "`shape_name()` is a [*generator*](22_Patterns--Iterators.md#generators).",
    "because `proxy()` is still a generator,",
    "1.  Write `tally()`, a generator that yields a prompt string,",
    "Write a recursive generator `all_subclasses()` that yields each one.",
    "Every `@contextmanager` generator in this book carries `Generator`.",
    "Otherwise write a generator with `@contextmanager`,",
    "Exercise 8 writes the vending machine as one generator,",
    "Written as a generator,",
    "shows that mechanism written out as a generator:",
    "a recursive generator can combine results on the way back up a tree.",
    "Decorating a generator with `banner` shows when the context opens.",
]

GENERATOR_FN_CLEAN = [
    "`walk()` is a generator function, so traversing a composite is lazy.",
    "`shape_name()` is a [generator function](22_Patterns--Iterators.md#generators).",
    "`fibonacci(8)` is a generator.",
    "Calling `rows()` returns a generator.",
    "`next()` starts the generator `rows()` returned.",
    "Programmers often call the function a generator,",
    "Write a driver for a generator that receives values.",
    "Write a test that passes the result on as a generator.",
    "Otherwise write a generator function with `@contextmanager`,",
    "a recursive generator function can combine results.",
    "A generator manager handles one setup and one teardown.",
    "After the third `send()`, the generator finishes.",
    "`random.seed(0)` seeds the random number generator.",
    "The requests now come from `ask()`, one generator below `interview()`,",
]

@pytest.mark.parametrize("text", GENERATOR_FN)
def test_generator_for_the_function_is_reported(text: str) -> None:
    assert codes(text) == ["GENERATOR-FN"]

@pytest.mark.parametrize("text", GENERATOR_FN_CLEAN)
def test_generator_for_the_iterator_is_clean(text: str) -> None:
    assert "GENERATOR-FN" not in codes(text)

def test_generator_fn_column_points_at_the_word() -> None:
    [(_, col, code, _)] = lint_text("- `walk()` is a generator, so it is lazy.")
    assert code == "GENERATOR-FN"
    assert col == len("- `walk()` is a ") + 1

def test_generator_fn_in_a_fenced_block_is_skipped() -> None:
    text = "```python\n# Written as a generator\n```\n"
    assert codes(text) == []
