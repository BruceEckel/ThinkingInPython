# Chapter 47, "`repeat()` and `memoize()`": a failure inside
# repeat() propagates unchanged, not as a RetryError.
from datetime import timedelta
from typing import reveal_type
from flaky import Crashed, Database, save_user
from stateless import repeat, run, supply
from stateless.schedule import recurs, spaced
from stateless.time import Time

three = recurs(3, spaced(timedelta(milliseconds=1)))
repeated = repeat(three)(save_user)
if __name__ == "__main__":
    reveal_type(repeated)
    try:
        print(run(supply(Database(failures=2), Time())(repeated)("Morty")))
    except Exception as e:
        print("escaped:", type(e).__name__, e)
