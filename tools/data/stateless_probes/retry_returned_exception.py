# The upstream bug behind chapter 47's retry_screened.py: retry()
# retries an exception that catch() returned as a value.
# Filed as https://github.com/suned/stateless/issues/22
from datetime import timedelta
from typing import reveal_type

from stateless import Depend, Need, catch, need, retry, run, supply, throws
from stateless.schedule import recurs, spaced
from stateless.time import Time


class Permanent(Exception):
    pass


@throws(Permanent)
def attempt() -> Depend[Need[Time], str]:
    yield from need(Time)
    print("attempt")
    raise Permanent("bad input")


handled = catch(Permanent)(attempt)
retried = retry(recurs(3, spaced(timedelta(0))))(handled)
reveal_type(retried)
print(run(supply(Time())(retried)()))
