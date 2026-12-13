# Chapter 47, "`repeat()` and `memoize()`": memoize() caches its
# recording object at the first call and records a result when the
# Effect returns one. After a first run that fails, a later call with
# the same argument resumes the used generator and gets None.
# The chapter's memoize_failure.py runs the two catch() orders. These
# are three orders no listing runs, with the types ty infers.
from datetime import timedelta
from typing import reveal_type
from flaky import Crashed, Database, save_user
from stateless import catch, memoize, retry, run, supply
from stateless.functions import RetryError
from stateless.schedule import recurs, spaced
from stateless.time import Time

three = recurs(3, spaced(timedelta(milliseconds=1)))
uncaught = supply(Database(failures=1))(memoize(save_user))
retried = retry(three)(memoize(save_user))
gives_up = catch(RetryError)(memoize(retry(three)(save_user)))
caught_first = memoize(catch(Crashed)(save_user))
between = supply(Database(failures=9))(caught_first)
if __name__ == "__main__":
    reveal_type(uncaught)
    reveal_type(retried)
    reveal_type(caught_first)
    reveal_type(between)
    try:
        run(uncaught("Morty"))
    except Crashed as e:
        print("first run raised:", type(e).__name__)
    print("second run:", run(uncaught("Morty")))
    env = supply(Database(failures=2), Time())
    print("retry over memoize:", run(env(retried)("Morty")))
    env = supply(Database(failures=9), Time())
    first = run(env(gives_up)("Morty"))
    second = run(env(gives_up)("Morty"))
    print("memoize over retry:", type(first).__name__, second)
